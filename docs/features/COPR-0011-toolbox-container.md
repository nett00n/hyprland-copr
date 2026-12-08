# COPR-0011. Reproducible toolbox container for build automation

**Tags:** #container #reproducible

## User Story

As a maintainer, I want build/mock/copr automation to run in one reproducible,
privileged container, so that the host stays clean and every supported Fedora chroot
builds the same way regardless of what's installed locally.

## Behavior

A single, version-independent container image (pinned to the oldest supported Fedora
version) runs `mock -r` for every chroot in `SUPPORTED_FEDORA_VERSIONS` — `mock -r`
doesn't need a matching host, so one image builds every chroot. Runs `--privileged`
(required for mock namespaces). A shared `rpmbuild` podman volume persists across every
`FEDORA_VERSION` in the same container (one `~/rpmbuild`), which is what makes "one
spec, one SRPM" (COPR-0018) true by construction. Mock's own buildroot cache/root
volumes stay per-`FEDORA_VERSION`, since mock already namespaces those internally.
`make container-build` stamps the image with the label `copr.containerfile-sha` (a short
sha256 of `Containerfile` + `docker/mock-group.sh`). `check-image`, a prerequisite of every
containerized target, fails with "Container image is stale ... Run: make container-build"
when the image's label is missing or differs from the current files, so editing the
Containerfile can no longer be silently ignored by an old image. `lint`/`test` have a native `NO_CONTAINER=1` path that doesn't need the container at
all (used by CI, which can't nest privileged containers).

## Implementation

- `Containerfile`.
- `Makefile` `CONTAINER_RUN`/`container-build`/`container-enter`/`container-clean`/
  `container-volume-clean`/`check-image`.

## Quirks & Decisions

- Decision: the base image is `fedora-toolbox:45` (the newest stable release; it
  carries `mock-core-configs` that already knows `fedora-46`, and `mock -r` does not
  need the host to match the chroot, see
  [COPR-0032](COPR-0032-fedora-version-rollover.md)). It is digest-pinned
  (`fedora-toolbox:45@sha256:...`) so the
  image is reproducible; the tag stays for readability. Individual dnf packages are
  deliberately not pinned -- against a floating base that only produces resolution
  failures. Refresh the digest deliberately when the base should move
  (`podman pull` the tag, then `podman image inspect --format '{{.Digest}}'`). (BUG-0088)

- Decision: the image installs `python3-devel` (gcc already ships in the toolbox base).
  `make install-dev` pip-installs `rpmlint` into the container's `.venv`, which pulls
  `zstandard`; the base's Python (3.15 on fedora-toolbox:45) has no prebuilt wheel for
  it, so pip compiles it and fails with `Python.h: No such file or directory` without
  the headers. Rebuild the image (`make container-build`) after changing this.

- Decision: staleness is a content hash stored as an image label, not an mtime
  comparison -- a git checkout resets file mtimes. Images built before the label existed
  have none and fail `check-image` once; one `make container-build` fixes that.

## Testing

### Integration

- `tests/integration/test_make_targets.py` exercises container-dependent targets via
  `make -n` / `NO_CONTAINER=1`.

## Status

Implemented
