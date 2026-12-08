# COPR-0009. Analyze build logs and surface actionable errors

**Tags:** #build #diagnostics

## User Story

As a maintainer with a failed build, I want the log scanned for the actual cause, so
that I don't have to read a multi-thousand-line mock/rpmbuild log by hand.

## Behavior

`make stage-log-analyze PACKAGE=<name>` reports missing dependencies, incompatible
plugins, missing source files, compile errors with line references, unsatisfiable
buildroot transactions, CMake `FetchContent` network-fallback failures, gmake "No rule
to make target" errors, and (for Copr) which chroots failed vs. succeeded — instead of
the generic "Bad exit status" every unrecognized failure would otherwise print.

At the end of a `full-cycle` run, `finalize_report()` also prints that analysis inline
for every package whose `srpm` or `mock` stage failed (and, in synchronous Copr mode,
whose `copr` stage failed), each header carrying the package's NVR.

`likely_cause(messages, reason)` turns analyzer messages plus a stage `reason` into one
human hint, used by [COPR-0028](COPR-0028-last-build-stats.md); it never calls `dnf` and
returns `""` when nothing matches:

| Messages contain | `reason` | Hint |
| --- | --- | --- |
| `missing … package/dependency: "X"` | any | missing BuildRequires for X — add it to `build_requires` (autoheal found no provider) |
| `compilation error` or `failed during build` with a compiler error | `forced (dep rebuilt: X, …)` | likely API change in dependency X, …: fix with `build.prep` or wait for upstream |
| `file declared in packages.yaml but not found` | any | `files:` list out of date — remove the entry |

## Implementation

- `lib/log_analysis.py` (regex-driven rule set; `likely_cause()`), `scripts/pkg-log-analysis.py`
  (multi-package CLI, also run automatically by `update-daily` after `readme`).
- `lib.log_analysis.report_srpm_failures()`/`report_mock_failures()`/`report_copr_failures()`,
  called from `scripts/full-cycle.py`'s `finalize_report()`.

## Quirks & Decisions

- `File not found by glob: …` (rpm's message for a glob entry in `%files`) is matched like
  `File not found`, and `lib/log_analysis.py` exposes `missing_files()` /
  `unpackaged_files()` returning plain absolute-path lists, because the issue tuples carry
  only a message and [COPR-0029](COPR-0029-build-deps-autoheal.md) needs every path.
- The suggested providers are no longer advice only for pkgconfig/CMake dependencies:
  [COPR-0029](COPR-0029-build-deps-autoheal.md) consumes the same issues to edit
  `packages.yaml` and rebuild. That needs one issue per missing package, constraints
  stripped (`hyprtoolkit>=0.6.0` → `hyprtoolkit`), and CMake config-package issues tagged
  with method `cmake` rather than `pkgconfig`; the `pkg_check_modules` branch used to report
  only the first package.
- Quirk: 1257 lines of ~41 copy-pasted `if m: issues.append(...); continue` blocks
  from hand-written regexes.
  Proposed: a data table of `(regex, formatter)` pairs would cut it by half or more.
  Well covered by existing tests, making this an unusually safe refactor. (BUG-0083)
- Quirk: `scripts/pkg-log-analysis.py` imports eight underscore-prefixed "private"
  functions directly from `lib.log_analysis`, and redefines `HIGHLIGHT_PREFIX` locally
  as a third copy of that constant.
  Proposed: make the functions public API, or move this script's logic into `lib/` —
  best done together with the regex-table refactor above, since it changes these
  function boundaries anyway. (BUG-0087)
- Quirk: analysis output only goes to whatever captures `update-daily`'s stdout (cron
  mail, if configured) — no durable nightly summary artifact.
  Proposed: see [COPR-0022](COPR-0022-run-scoped-logs-and-summary.md) (Planned).

- Quirk: `finalize_report()` stopped calling `report_srpm_failures()` in de411db4
  (2026-03-21), so SRPM failures got no inline analysis while mock/copr did; restored,
  covered by `tests/integration/test_make_targets.py`.

## Testing

### Unit

- `tests/test_log_analysis.py`, `tests/test_log_analysis_gaps.py`,
  `tests/test_pkg_log_analysis.py`.

## Status

Implemented
