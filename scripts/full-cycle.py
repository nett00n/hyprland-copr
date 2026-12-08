#!/usr/bin/env python3
"""Full build cycle orchestrator: spec → srpm → mock → copr.

Delegates each stage to the appropriate stage-*.py script, then
prints a summary table. All state is recorded in build-report.db.

Must be run inside the rpm toolbox container (invoked via Makefile).

Environment variables:
  FEDORA_VERSION             Fedora version to target (default: 45)
  MOCK_CHROOT                Override mock chroot (default: fedora-{FEDORA_VERSION}-x86_64)
  COPR_REPO                  Copr repo slug, e.g. nett00n/hyprland (optional)
  PACKAGE                    Build only this package (optional, comma-separated)
  SKIP_PACKAGES              Skip these packages (optional, comma-separated)
  PROCEED_BUILD              If 'true', skip stages already succeeded; preserve prior state
  FORCE_REBUILD              If '1'/'true', ignore the cache and re-run every stage
                              (spec through copr) for the requested PACKAGE(s) -- or every
                              package if PACKAGE is unset. Wins over PROCEED_BUILD for the
                              affected packages. Deps pulled in transitively still respect
                              the cache; use `make build-pop` for a mock/copr-only force.
  SKIP_MOCK                  If 'true', skip mock build stage
  SKIP_COPR                  If 'true', skip copr submission stage
  SKIP_RELEASE_BUMP          If 'true', skip the pre-build release auto-increment step
                              (set by full-cycle-matrix for every non-canonical chroot,
                              so a matrix run bumps each package's release once, not once
                              per chroot -- see docs/BUGS.md BUG-0049)
  SYNCHRONOUS_COPR_BUILD     If 'true', wait for COPR builds; default is async (--nowait)
  REQUIRE_CHROOT_COVERAGE    If 'true', block Copr submission instead of warning when a
                             chroot has no verified local mock build (see docs/BUGS.md
                             BUG-0018). Default: warn and submit anyway.
  LOG_LEVEL                  Logging level: DEBUG, INFO (default), WARNING, ERROR
"""

import importlib
import os
import sys
import time

from lib import build_db
from lib.cache import compute_input_hashes, stale_advisories
from lib.config import env_flag
from lib.copr import (
    copr_blocked_packages,
    dep_regression_holds,
    in_flight_builds,
    published_builds,
    mock_failed_packages,
    poll_copr_status,
    preflight,
    print_chroot_coverage,
)
from lib.deps import effective_deps, ordered_packages
from lib.log_analysis import (
    report_copr_failures,
    report_mock_failures,
    report_srpm_failures,
)
from lib.pipeline import (
    compute_forced_stages,
    is_cached,
    cache_miss_reason,
    vendor_decision,
)
from lib.log_retention import prune_run_logs, refresh_latest_link, retention_from_env
from lib.paths import (
    DEFAULT_FEDORA_VERSION,
    ARCH,
    DISTRO,
    get_run_log_dir,
    local_repo,
    resolve_target,
)
from lib.reporting import event, print_summary
from lib.source_lock import missing_entries
from lib.upstream import fetch_mirror, list_upstreams, mirror_path
from lib.version import VERSION_STAGE_PRECEDENCE, nvr, recorded_version, versions_for
from lib.yaml_utils import (
    STAGES,
    SUPPORTED_FEDORA_VERSIONS,
    get_packages,
    update_package_releases,
)

PYTHON = sys.executable

# Import stage scripts using importlib (dashes in names)
_stage = {
    name: importlib.import_module(name)
    for name in [
        "stage-validate",
        "stage-show-plan",
        "stage-spec",
        "stage-vendor",
        "stage-srpm",
        "stage-mock",
        "stage-copr",
        "refresh-checksums",
    ]
}


def cached_reason(pkg: str, stage: str, target: str, new_hashes: dict) -> str:
    """#BUG-0057, #BUG-0058: the `reason` for a cache-hit stage row, annotated
    with any stale advisory input -- "cached" normally, or
    "cached (stale-template)"/"cached (stale-generator)"/"cached (stale-template,
    stale-generator)" when spec.j2 or the generator itself changed since this
    stage last actually ran. Still a cache hit either way -- see
    lib.reporting.print_summary()/build_totals_line(), which treat any reason
    starting with "cached" as one.
    """
    prior_entry = build_db.get_stage(pkg, stage, target)
    if prior_entry is None:
        return "cached"
    stale = stale_advisories(prior_entry, new_hashes)
    return f"cached ({', '.join(stale)})" if stale else "cached"


def pause_before_proceeding(seconds: int = 5) -> None:
    """#BUG-0099: give an interactive operator a window to Ctrl+C after
    seeing the build plan, before any processing starts.

    Only pauses on a TTY -- the unattended cron flow `full-cycle` is
    documented for has no one to read the abort window, and
    `full-cycle-matrix` would otherwise pay this 3x (once per Fedora
    version).
    """
    if sys.stdout.isatty():
        print(f"  waiting {seconds} seconds before proceeding...", flush=True)
        time.sleep(seconds)


def preflight_autoheal(packages: dict) -> None:
    """Auto-fix two known "forgot a manual step" causes of pipeline failure
    before the per-package loop even starts (TODO-0072):

    - A package's upstream mirror was never fetched (fresh clone, or a deleted
      `.cache/upstream`) -- clone it now via `lib.upstream.fetch_mirror()`
      (#COPR-0004).
    - A package has a remote source with no entry in sources.lock.yaml yet
      (newly scaffolded/added package, refresh-checksums never run) -- record
      it now instead of letting stage-srpm fail closed on it (BUG-0025).

    Both are idempotent no-ops when there's nothing to fix, so this is safe to
    run unconditionally on every full-cycle invocation.
    """
    pulled = []
    for mod in list_upstreams(packages):
        if mirror_path(mod["url"]).exists():
            continue
        error = fetch_mirror(mod["url"])
        if error:
            print(f"  warning: could not fetch upstream {mod['name']}: {error}")
        else:
            pulled.append(mod["name"])
    if pulled:
        print(f"\nAuto-fetched upstream mirrors: {', '.join(pulled)}")

    stale = missing_entries(packages)
    if stale:
        print(f"\nAuto-refreshing checksums for: {', '.join(stale)}")
        stale_packages = {pkg: packages[pkg] for pkg in stale}
        if not _stage["refresh-checksums"].refresh(stale_packages, force=False):
            sys.exit("error: auto checksum refresh failed -- see output above")


def print_proceed_status(packages: dict, target: str, copr_repo: str) -> None:
    """Print per-package per-stage status when resuming with PROCEED_BUILD=true."""
    stages = STAGES if copr_repo else [s for s in STAGES if s != "copr"]
    status_label = {"success": "skip", "failed": "retry", None: "run"}
    print("\nPROCEED_BUILD=true — resuming from prior build state")
    print(
        f"  {'package':<30} "
        + "  ".join(f"{s:<8}" for s in stages)
        + f"  {'version':<14}"
    )
    print("  " + "-" * (30 + 14 + 10 * len(stages)))
    for pkg, meta in packages.items():
        row = []
        for stage in stages:
            entry = build_db.get_stage(pkg, stage, target)
            state = entry.get("state") if entry else None
            label = status_label.get(state, state or "run")
            row.append(f"{label:<8}")
        version = recorded_version(
            [build_db.get_stage(pkg, s, target) for s in VERSION_STAGE_PRECEDENCE],
            meta,
        )
        print(f"  {pkg:<30} " + "  ".join(row) + f"  {version:<14}")
    print()


def load_config() -> tuple[str, str, str, str, str, bool, bool, bool, bool, bool]:
    """Load environment variables.

    Returns (fedora_version, target, copr_repo, package_filter, skip_filter, skip_mock,
    skip_copr, synchronous_copr, force_rebuild, skip_release_bump).
    """
    fedora_version = os.environ.get("FEDORA_VERSION", DEFAULT_FEDORA_VERSION)
    if fedora_version not in SUPPORTED_FEDORA_VERSIONS:
        sys.exit(
            f"error: unsupported FEDORA_VERSION={fedora_version!r}, "
            f"expected one of {sorted(SUPPORTED_FEDORA_VERSIONS)}"
        )
    target = resolve_target(fedora_version, os.environ.get("MOCK_CHROOT", ""))
    copr_repo = os.environ.get("COPR_REPO", "")
    package_filter = os.environ.get("PACKAGE", "")
    skip_filter = os.environ.get("SKIP_PACKAGES", "")
    skip_mock = env_flag("SKIP_MOCK")
    skip_copr = env_flag("SKIP_COPR")
    synchronous_copr = env_flag("SYNCHRONOUS_COPR_BUILD")
    force_rebuild = env_flag("FORCE_REBUILD")
    skip_release_bump = env_flag("SKIP_RELEASE_BUMP")
    if force_rebuild and env_flag("PROCEED_BUILD"):
        print(
            "warning: FORCE_REBUILD=1 and PROCEED_BUILD=true both set -- "
            "FORCE_REBUILD wins for the affected package(s)",
            file=sys.stderr,
        )
    return (
        fedora_version,
        target,
        copr_repo,
        package_filter,
        skip_filter,
        skip_mock,
        skip_copr,
        synchronous_copr,
        force_rebuild,
        skip_release_bump,
    )


def prepare_packages(package_filter: str, skip_filter: str) -> dict:
    """Load, sort, filter, and expand packages with transitive dependencies.

    Always applies topological sort to ensure correct build order (via
    lib.deps.ordered_packages, shared with stage-show-plan.py's show_plan() so
    the pre-flight plan and this real run always visit packages in the same
    order -- see docs/BUGS.md, formerly BUG-0048).
    For selective builds (PACKAGE=), also expands transitive dependencies.
    """
    all_packages = get_packages()
    packages, dep_reason = ordered_packages(all_packages, package_filter, skip_filter)

    if package_filter:
        requested = {n.strip() for n in package_filter.split(",") if n.strip()}
        print(f"\nPackage build plan ({len(packages)} total):")
        name_w = max(len(p) for p in packages) + 2
        for pkg, meta in packages.items():
            version = str(meta.get("version", ""))
            reason = (
                "" if pkg in requested else f"  (dep of {dep_reason.get(pkg, '?')})"
            )
            print(f"  {pkg:<{name_w}}{version}{reason}")

    return packages


def resolve_force_packages(
    force_rebuild: bool, package_filter: str, packages: dict
) -> set[str]:
    """Resolve which packages FORCE_REBUILD applies to.

    Scoped to the explicitly-requested packages only -- transitive deps pulled into
    the run by `prepare_packages()` still respect the cache. If PACKAGE is unset,
    every package in the run is "requested", so force applies to all of them.
    """
    if not force_rebuild:
        return set()
    if package_filter:
        requested = {n.strip() for n in package_filter.split(",") if n.strip()}
        return requested & set(packages)
    return set(packages)


def setup_run(
    packages: dict,
    target: str,
    fedora_version: str,
    copr_repo: str,
    package_filter: str,
) -> int:
    """Print resume status (if applicable) and start a new run. Returns run_id."""
    proceed = env_flag("PROCEED_BUILD")
    if proceed:
        print_proceed_status(packages, target, copr_repo)

    return build_db.start_run(
        target, DISTRO, fedora_version, ARCH, copr_repo, package_filter
    )


def rehash_after_autoheal(
    pkg: str, target: str, packages: dict, all_packages: dict
) -> dict:
    """Reload `pkg` after stage-mock healed its packages.yaml entry (#COPR-0029).

    Replaces the stale meta in `packages`/`all_packages` (dependents hash against
    it), recomputes the input hashes, and re-stamps them on the spec/vendor/srpm
    rows so the healed spec counts as cached instead of rebuilding next run.
    """
    fresh = get_packages()[pkg]
    packages[pkg] = fresh
    all_packages[pkg] = fresh
    new_hashes = compute_input_hashes(pkg, fresh, all_packages)
    for stage in ("spec", "vendor", "srpm"):
        entry = build_db.get_stage(pkg, stage, target)
        if entry:
            build_db.finalize_stage(
                pkg,
                stage,
                target,
                int(entry.get("started_at") or time.time()),
                new_hashes,
            )
    return new_hashes


def run_build_pipeline(
    packages: dict,
    target: str,
    run_id: int,
    fedora_version: str,
    copr_repo: str,
    proceed: bool,
    skip_mock: bool = False,
    skip_copr: bool = False,
    synchronous_copr: bool = False,
    force_packages: set[str] | None = None,
) -> None:
    """Run per-package pipeline orchestration: validate→spec→vendor→srpm→mock, then copr.

    Each package goes through validate/spec/vendor/srpm/mock before moving to the
    next package. Per-package skip-on-failure enables faster feedback and independent
    tracking. Tracks rebuilt packages to cascade forced stages to dependents.
    Respects skip_mock and skip_copr flags to skip those stages entirely.

    force_packages (FORCE_REBUILD): packages in this set get every stage forced
    (compute_forced_stages(force_all=True)) and also have PROCEED_BUILD ignored for
    themselves specifically, so an explicit force always wins over a stale "already
    succeeded" resume.

    Copr submission runs as a separate pass AFTER every package has gone through
    mock. A package's own mock failure, or a mock failure anywhere in its
    transitive dependency chain, blocks that package's submission this run --
    see copr_blocked_packages(). Unrelated packages and the failed package's own
    (already-published) dependencies still submit normally.

    If synchronous_copr is False (default), COPR builds use --nowait for async submission.
    """
    force_packages = force_packages or set()
    all_packages = get_packages()
    repo_dir = local_repo(target)

    # Show plan first, before any processing
    _stage["stage-show-plan"].show_plan(
        copr_repo=copr_repo, target=target, force_packages=force_packages
    )
    pause_before_proceeding()

    # Global checks: run once before the per-package loop
    _stage["stage-validate"].run_global_checks(all_packages, target)

    mock_failed: dict[str, bool] = {}
    rebuilt_packages: set[str] = set()
    # #BUG-0113: package -> first stage that reran, so a dependent's reason can name it.
    rebuilt_at: dict[str, str] = {}

    # NOTE: no lib.yaml_utils.prepare_stage() call anywhere in this file, for
    # any stage (see docs/BUGS.md, formerly BUG-0020). `packages` here already
    # came from prepare_packages() (topo-sorted, transitive deps expanded --
    # strictly more than prepare_stage()'s filtering). prepare_stage()'s other
    # effect, build_db.clear_stage(), DELETEs the stage_results row including
    # hashes_json -- exactly what is_cached()/vendor_decision() below read to
    # decide skip vs. rerun. Calling it here would defeat the cache entirely.
    for pkg, meta in packages.items():
        # Compute input hashes once per package
        new_hashes = compute_input_hashes(pkg, meta, all_packages)

        # Resolve effective dependencies once per package
        deps = effective_deps(pkg, meta, all_packages)

        # Version for log lines below -- "" if declared version is missing/malformed,
        # matching the stage scripts' own tolerance for that case (they never reach
        # their nvr() call either, since _skip is checked first).
        pkg_ver = (
            nvr(str(meta["version"]), meta.get("release", 1), fedora_version)
            if meta.get("version")
            else ""
        )

        # FORCE_REBUILD for this package wins over a PROCEED_BUILD resume.
        pkg_proceed = proceed and pkg not in force_packages

        # Compute forced stages (from FORCE_REBUILD, force_run, or dependency cascade)
        forced_stages = compute_forced_stages(
            pkg, deps, target, rebuilt_packages, force_all=pkg in force_packages
        )

        # Validate (non-fatal, no caching)
        if not _stage["stage-validate"].run_for_package(
            pkg, meta, all_packages, fedora_version, target, run_id
        ):
            print(f"    warning: validate failed for {pkg}", file=sys.stderr)
            # non-fatal: continue to spec (matches current behaviour)

        # Spec
        if is_cached(
            "spec",
            pkg,
            target,
            new_hashes,
            forced_stages,
            expected_version=pkg_ver or None,
        ):
            reason = cached_reason(pkg, "spec", target, new_hashes)
            event("spec", target, pkg, "skip", reason=reason, ver=pkg_ver)
            build_db.update_reason(pkg, "spec", target, reason, run_id=run_id)
        else:
            rebuilt_packages.add(pkg)
            rebuilt_at.setdefault(pkg, "spec")
            started_at = int(time.time())
            prior_entry = build_db.get_stage(pkg, "spec", target)
            prior_state = prior_entry.get("state") if prior_entry else None
            is_proceed_skip = pkg_proceed and prior_state == "success"
            reason = (
                "proceed-skip"
                if is_proceed_skip
                else cache_miss_reason(
                    "spec",
                    pkg,
                    target,
                    new_hashes,
                    forced_stages,
                    deps,
                    rebuilt_packages,
                    rebuilt_at=rebuilt_at,
                    expected_version=pkg_ver or None,
                )
            )
            if not _stage["stage-spec"].run_for_package(
                pkg, meta, all_packages, fedora_version, target, run_id
            ):
                build_db.finalize_stage(
                    pkg,
                    "spec",
                    target,
                    started_at,
                    new_hashes,
                    reason=reason,
                    update_hashes=not is_proceed_skip,
                )
                # Skip downstream stages unless any are forced
                if not any(
                    s in forced_stages for s in ["vendor", "srpm", "mock", "copr"]
                ):
                    continue
            else:
                build_db.finalize_stage(
                    pkg,
                    "spec",
                    target,
                    started_at,
                    new_hashes,
                    reason=reason,
                    update_hashes=not is_proceed_skip,
                )

        # Vendor
        vendor_entry = build_db.get_stage(pkg, "vendor", target) or {}
        decision = vendor_decision(
            pkg, meta, fedora_version, target, new_hashes, forced_stages
        )
        if decision == "not-applicable":
            # No vendor stage for this package (not Go/Rust, or config: skip) --
            # let stage-vendor.py record the real reason ("not-vendored"/
            # "config: skip") every run. Never touch update_reason/finalize_stage
            # here, and never add to rebuilt_packages: doing either previously
            # made this look like a genuine cache hit and cascaded rebuilds onto
            # dependents (see docs/BUGS.md, formerly BUG-0045).
            _stage["stage-vendor"].run_for_package(
                pkg, meta, fedora_version, target, run_id, all_packages
            )
        elif decision == "cached":
            reason = cached_reason(pkg, "vendor", target, new_hashes)
            event("vendor", target, pkg, "skip", reason=reason, ver=pkg_ver)
            build_db.update_reason(pkg, "vendor", target, reason, run_id=run_id)
        else:
            rebuilt_packages.add(pkg)
            rebuilt_at.setdefault(pkg, "vendor")
            started_at = int(time.time())
            prior_state = vendor_entry.get("state") if vendor_entry else None
            is_proceed_skip = pkg_proceed and prior_state == "success"
            reason = (
                "proceed-skip"
                if is_proceed_skip
                else cache_miss_reason(
                    "vendor",
                    pkg,
                    target,
                    new_hashes,
                    forced_stages,
                    deps,
                    rebuilt_packages,
                    rebuilt_at=rebuilt_at,
                )
            )
            result = _stage["stage-vendor"].run_for_package(
                pkg, meta, fedora_version, target, run_id, all_packages
            )
            if result is False:
                build_db.finalize_stage(
                    pkg,
                    "vendor",
                    target,
                    started_at,
                    new_hashes,
                    reason=reason,
                    update_hashes=not is_proceed_skip,
                )
                # Skip downstream stages unless any are forced
                if not any(s in forced_stages for s in ["srpm", "mock", "copr"]):
                    continue
            else:
                build_db.finalize_stage(
                    pkg,
                    "vendor",
                    target,
                    started_at,
                    new_hashes,
                    reason=reason,
                    update_hashes=not is_proceed_skip,
                )

        # SRPM
        if is_cached(
            "srpm",
            pkg,
            target,
            new_hashes,
            forced_stages,
            expected_version=pkg_ver or None,
        ):
            reason = cached_reason(pkg, "srpm", target, new_hashes)
            event("srpm", target, pkg, "skip", reason=reason, ver=pkg_ver)
            build_db.update_reason(pkg, "srpm", target, reason, run_id=run_id)
        else:
            rebuilt_packages.add(pkg)
            rebuilt_at.setdefault(pkg, "srpm")
            started_at = int(time.time())
            prior_entry = build_db.get_stage(pkg, "srpm", target)
            prior_state = prior_entry.get("state") if prior_entry else None
            is_proceed_skip = pkg_proceed and prior_state == "success"
            reason = (
                "proceed-skip"
                if is_proceed_skip
                else cache_miss_reason(
                    "srpm",
                    pkg,
                    target,
                    new_hashes,
                    forced_stages,
                    deps,
                    rebuilt_packages,
                    rebuilt_at=rebuilt_at,
                    expected_version=pkg_ver or None,
                )
            )
            if not _stage["stage-srpm"].run_for_package(
                pkg, meta, fedora_version, pkg_proceed, target, run_id
            ):
                build_db.finalize_stage(
                    pkg,
                    "srpm",
                    target,
                    started_at,
                    new_hashes,
                    reason=reason,
                    update_hashes=not is_proceed_skip,
                )
                # Skip downstream stages unless any are forced
                if not any(s in forced_stages for s in ["mock", "copr"]):
                    continue
            else:
                build_db.finalize_stage(
                    pkg,
                    "srpm",
                    target,
                    started_at,
                    new_hashes,
                    reason=reason,
                    update_hashes=not is_proceed_skip,
                )

        # Mock
        if skip_mock:
            event("mock", target, pkg, "skip", reason="SKIP_MOCK=true", ver=pkg_ver)
            build_db.update_reason(pkg, "mock", target, "SKIP_MOCK", run_id=run_id)
        else:
            if is_cached(
                "mock",
                pkg,
                target,
                new_hashes,
                forced_stages,
                all_packages=all_packages,
                expected_version=pkg_ver or None,
            ):
                reason = cached_reason(pkg, "mock", target, new_hashes)
                event("mock", target, pkg, "skip", reason=reason, ver=pkg_ver)
                build_db.update_reason(pkg, "mock", target, reason, run_id=run_id)
            else:
                rebuilt_packages.add(pkg)
                rebuilt_at.setdefault(pkg, "mock")
                started_at = int(time.time())
                prior_entry = build_db.get_stage(pkg, "mock", target)
                prior_state = prior_entry.get("state") if prior_entry else None
                is_proceed_skip = pkg_proceed and prior_state == "success"
                reason = (
                    "proceed-skip"
                    if is_proceed_skip
                    else cache_miss_reason(
                        "mock",
                        pkg,
                        target,
                        new_hashes,
                        forced_stages,
                        deps,
                        rebuilt_packages,
                        all_packages=all_packages,
                        rebuilt_at=rebuilt_at,
                        expected_version=pkg_ver or None,
                    )
                )
                _stage["stage-mock"].run_for_package(
                    pkg,
                    meta,
                    fedora_version,
                    target,
                    pkg_proceed,
                    mock_failed,
                    packages,
                    run_id,
                    repo_dir,
                )
                # #COPR-0029: stage-mock may have edited packages.yaml and rebuilt;
                # keep the healed row's reason and re-stamp the cache hashes.
                mock_entry = build_db.get_stage(pkg, "mock", target) or {}
                healed_reason = str(mock_entry.get("reason") or "")
                if healed_reason.startswith("autoheal:"):
                    reason = healed_reason
                    new_hashes = rehash_after_autoheal(
                        pkg, target, packages, all_packages
                    )
                build_db.finalize_stage(
                    pkg,
                    "mock",
                    target,
                    started_at,
                    new_hashes,
                    reason=reason,
                    update_hashes=not is_proceed_skip,
                )

    # Copr: a separate pass, only after every package has gone through mock.
    # A failed package and its transitive dependents are blocked; unrelated
    # packages and the failed package's own dependencies still submit --
    # see copr_blocked_packages().
    blocked = (
        {}
        if skip_copr or not copr_repo
        else copr_blocked_packages(packages, all_packages, target)
    )
    # #COPR-0007: a dependency whose rebuild broke a dependent is not published.
    held = (
        {}
        if skip_copr or not copr_repo
        else dep_regression_holds(packages, all_packages, target)
    )
    if held:
        print(
            f"\n  ✗ holding back dependency regression(s): {', '.join(sorted(held))}",
            file=sys.stderr,
        )
    if blocked:
        failed = mock_failed_packages(packages, target)
        held_back = sorted(set(blocked) - set(failed))
        msg = f"\n  ✗ mock failed for: {', '.join(failed)}"
        if held_back:
            msg += f" -- also holding back dependent(s): {', '.join(held_back)}"
        print(msg, file=sys.stderr)

    # Pre-submission chroot coverage gate (docs/BUGS.md BUG-0018): warns by
    # default, blocks (like the mock-failure `blocked` case above) only under
    # REQUIRE_CHROOT_COVERAGE=true.
    coverage_blocked = False
    if not skip_copr and copr_repo and len(blocked) < len(packages):
        require_coverage = env_flag("REQUIRE_CHROOT_COVERAGE")
        covered = print_chroot_coverage(copr_repo, packages)
        if not covered and require_coverage:
            coverage_blocked = True
            print(
                "\n  ✗ REQUIRE_CHROOT_COVERAGE=true and some chroots lack a "
                "verified local mock build -- skipping Copr submission for "
                "all packages this run (see docs/BUGS.md BUG-0018)",
                file=sys.stderr,
            )

    # Resolve any build left "unknown" (async submission, not yet terminal)
    # from a prior run before deciding what to (re)submit below -- otherwise
    # a build that has since finished on Copr's side would still read as
    # "unknown" here and get treated as a cache miss (docs/BUGS.md BUG-0002).
    in_flight: dict[str, int] = {}
    published: dict[str, int] = {}
    if not skip_copr and copr_repo:
        poll_copr_status(target, list(packages), run_id=run_id)
        # #COPR-0007: what Copr is already queueing/building, so a package whose
        # current SRPM is in there is not submitted a second time.
        in_flight = in_flight_builds(copr_repo)
        # ... and which SRPMs it already built successfully (COPR_RESUBMIT=true opts out).
        published = {} if env_flag("COPR_RESUBMIT") else published_builds(copr_repo)

    for pkg, meta in packages.items():
        pkg_ver = (
            nvr(str(meta["version"]), meta.get("release", 1), fedora_version)
            if meta.get("version")
            else ""
        )

        if skip_copr:
            event("copr", target, pkg, "skip", reason="SKIP_COPR=true", ver=pkg_ver)
            build_db.update_reason(pkg, "copr", target, "SKIP_COPR", run_id=run_id)
            continue

        if not copr_repo:
            continue

        if pkg in blocked:
            reason = f"blocked: mock failed for {', '.join(blocked[pkg])}"
            event("copr", target, pkg, "skip", reason=reason, ver=pkg_ver)
            # state=skipped, matching every other upstream-failure skip case
            # in the pipeline (e.g. "spec failed", "srpm failed").
            build_db.set_stage(
                pkg,
                "copr",
                target,
                run_id,
                "skipped",
                reason=reason,
            )
            continue

        if pkg in held:
            event("copr", target, pkg, "skip", reason=held[pkg], ver=pkg_ver)
            build_db.set_stage(pkg, "copr", target, run_id, "skipped", reason=held[pkg])
            continue

        if coverage_blocked:
            event(
                "copr",
                target,
                pkg,
                "skip",
                reason="blocked: chroot coverage",
                ver=pkg_ver,
            )
            build_db.set_stage(
                pkg,
                "copr",
                target,
                run_id,
                "skipped",
                reason="blocked: chroot coverage",
            )
            continue

        new_hashes = compute_input_hashes(pkg, meta, all_packages)
        deps = effective_deps(pkg, meta, all_packages)
        pkg_proceed = proceed and pkg not in force_packages
        forced_stages = compute_forced_stages(
            pkg, deps, target, rebuilt_packages, force_all=pkg in force_packages
        )

        # A build still genuinely in progress on Copr (state stayed "unknown"
        # even after the poll_copr_status() call above) must not be
        # resubmitted -- is_cached() can't tell "in progress" apart from
        # "stuck", so that distinction is made here instead. Only applies
        # when nothing forces a fresh submission (force_run, or a dependency
        # rebuilt this run): those mean a new version is in play, so the old
        # build_id no longer matters (docs/BUGS.md BUG-0002).
        if "copr" not in forced_stages:
            prior_copr = build_db.get_stage(pkg, "copr", target)
            if (
                prior_copr
                and prior_copr.get("state") == "unknown"
                and prior_copr.get("build_id")
            ):
                event("copr", target, pkg, "skip", reason="in-progress", ver=pkg_ver)
                build_db.update_reason(
                    pkg, "copr", target, "in-progress", run_id=run_id
                )
                continue

        if is_cached(
            "copr",
            pkg,
            target,
            new_hashes,
            forced_stages,
            expected_version=pkg_ver or None,
        ):
            reason = cached_reason(pkg, "copr", target, new_hashes)
            event("copr", target, pkg, "skip", reason=reason, ver=pkg_ver)
            build_db.update_reason(pkg, "copr", target, reason, run_id=run_id)
        else:
            rebuilt_packages.add(pkg)
            rebuilt_at.setdefault(pkg, "copr")
            started_at = int(time.time())
            prior_entry = build_db.get_stage(pkg, "copr", target)
            prior_state = prior_entry.get("state") if prior_entry else None
            is_proceed_skip = pkg_proceed and prior_state == "success"
            reason = (
                "proceed-skip"
                if is_proceed_skip
                else cache_miss_reason(
                    "copr",
                    pkg,
                    target,
                    new_hashes,
                    forced_stages,
                    deps,
                    rebuilt_packages,
                    rebuilt_at=rebuilt_at,
                    expected_version=pkg_ver or None,
                )
            )
            success = _stage["stage-copr"].run_for_package(
                pkg,
                meta,
                fedora_version,
                copr_repo,
                pkg_proceed,
                target,
                run_id,
                synchronous_copr,
                # A forced copr stage is a deliberate resubmission.
                in_flight=None if "copr" in forced_stages else in_flight,
                published=None if "copr" in forced_stages else published,
            )
            # #COPR-0007: keep the "in-progress: build N already on Copr" reason
            # run_for_package recorded rather than the generic cache-miss one.
            copr_row = build_db.get_stage(pkg, "copr", target)
            declined_duplicate = str((copr_row or {}).get("reason") or "").startswith(
                ("in-progress", "published")
            )
            # A package that stayed `published:` was not rebuilt, so it must not
            # force its dependents' copr stage (that would resubmit them all).
            if (
                str((copr_row or {}).get("reason") or "").startswith("published")
                and rebuilt_at.get(pkg) == "copr"
            ):
                rebuilt_packages.discard(pkg)
                rebuilt_at.pop(pkg, None)
            build_db.finalize_stage(
                pkg,
                "copr",
                target,
                started_at,
                new_hashes,
                reason=None if declined_duplicate else reason,
                update_hashes=not is_proceed_skip and success,
            )


def finalize_report(
    packages: dict,
    target: str,
    run_id: int,
    copr_repo: str,
    synchronous_copr: bool = False,
) -> None:
    """Print summary, finish the run, and exit if any failed.

    When SYNCHRONOUS_COPR_BUILD=false, 'unknown' states in copr stage are valid (builds pending).
    Only fail if there are actual 'failed' states in non-copr stages or in copr when synchronous.

    Scoped to `packages` (this run's package set) -- unlike the old
    finalize_report(), which scanned the WHOLE persisted report and so one
    stale failed row from an unrelated package made every future run exit
    non-zero (see docs/BUGS.md / issue #23).
    """
    stages = build_db.stage_map(target)
    print_summary(packages, stages, copr_repo)
    versions = versions_for(packages, stages)

    any_failed = any(
        (stages.get(stage_name, {}).get(pkg) or {}).get("state") == "failed"
        for pkg in packages
        for stage_name in STAGES
        if stage_name not in ("validate", "copr")
        or (stage_name == "copr" and synchronous_copr)
    )

    build_db.finish_run(run_id, "failed" if any_failed else "ok")
    print(f"\nBuild recorded in build-report.db (run {run_id})")

    # #COPR-0009: analyze srpm failures if present
    srpm_failures = [
        pkg
        for pkg in packages
        if (stages.get("srpm", {}).get(pkg) or {}).get("state") == "failed"
    ]
    if srpm_failures:
        report_srpm_failures(packages, get_run_log_dir(run_id, target), versions)

    # Analyze mock failures if present
    mock_failures = [
        pkg
        for pkg in packages
        if (stages.get("mock", {}).get(pkg) or {}).get("state") == "failed"
    ]
    if mock_failures:
        report_mock_failures(packages, get_run_log_dir(run_id, target), versions)

    # Analyze copr failures if present. Only meaningful in synchronous mode --
    # async submissions are still "unknown"/pending here and only reach a
    # terminal "failed" state later, when copr-wait or the next run polls (see
    # lib.copr.poll_copr_status, which fetches the failed chroots' logs at
    # that point; `make stage-log-analyze` picks them up once they land).
    if synchronous_copr:
        copr_failures = [
            pkg
            for pkg in packages
            if (stages.get("copr", {}).get(pkg) or {}).get("state") == "failed"
        ]
        if copr_failures:
            report_copr_failures(packages, get_run_log_dir(run_id, target), versions)

    if any_failed:
        sys.exit(1)


def main() -> None:
    (
        fedora_version,
        target,
        copr_repo,
        package_filter,
        skip_filter,
        skip_mock,
        skip_copr,
        synchronous_copr,
        force_rebuild,
        skip_release_bump,
    ) = load_config()

    if copr_repo and not skip_copr and not preflight(copr_repo):
        sys.exit(2)

    packages = prepare_packages(package_filter, skip_filter)
    if not packages:
        sys.exit("error: no packages to build")

    preflight_autoheal(packages)

    run_id = setup_run(packages, target, fedora_version, copr_repo, package_filter)
    # #COPR-0022: each run gets its own log dir (logs/runs/<run_id>/<target>/),
    # so unlike the old logs/build/<pkg>/ layout there is nothing to clear here
    # -- a prior run's evidence is simply a different, still-intact directory.
    # Enforce the retention policy instead of destroying it outright.
    get_run_log_dir(run_id, target).mkdir(parents=True, exist_ok=True)
    refresh_latest_link(run_id)
    prune_run_logs(retention_from_env())

    # Pre-build: auto-increment/reset release values. Skipped under
    # SKIP_RELEASE_BUMP=true (set by full-cycle-matrix for every non-canonical
    # chroot): update_package_releases() reads its rebuild signal from the
    # *spec* stage's row for this run's own `target` (lib.yaml_utils.py), so
    # without this flag every chroot after the first would see no row yet,
    # call it a rebuild, and bump the release again -- up to once per matrix
    # chroot in one nightly, each rewriting the shared packages.yaml (see
    # docs/BUGS.md BUG-0049). The canonical chroot's full-cycle call is the
    # only one that runs this.
    if skip_release_bump:
        print("\nSKIP_RELEASE_BUMP=true -- release auto-increment skipped this run")
    else:
        release_updates = update_package_releases(packages, target)
        if release_updates:
            print(f"\nRelease updates: {release_updates}")
            # Reload packages to pick up updated release values
            packages = prepare_packages(package_filter, skip_filter)

    proceed = env_flag("PROCEED_BUILD")
    force_packages = resolve_force_packages(force_rebuild, package_filter, packages)
    if force_packages:
        print(f"\nFORCE_REBUILD: forcing every stage for {', '.join(force_packages)}")

    run_build_pipeline(
        packages,
        target,
        run_id,
        fedora_version,
        copr_repo,
        proceed,
        skip_mock,
        skip_copr,
        synchronous_copr,
        force_packages,
    )
    finalize_report(packages, target, run_id, copr_repo, synchronous_copr)


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nUser Interrupted.", file=sys.stderr)
        sys.exit(130)
