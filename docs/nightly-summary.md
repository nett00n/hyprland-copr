# Nightly log analysis summary

## Upstream version refresh

_Generated 2026-12-06 07:02:30 UTC by `make update-versions`._

1 failure(s):

### pin

- `LukashonakV/cava`: pinned by libcava-v0 (pinned-tag with no auto_update.tag); leaving the checkout untouched

- Packages analyzed: 81
- Clean: 77
- With issues: 2
- No logs found: 2
- Copr submission not settled-success: 1

## Copr submission

Rows below have a build-report.db `copr` state that isn't `success`/`skipped` -- includes a genuine build failure as well as a submission still pending/unresolved (e.g. a watch that hit `CMD_TIMEOUT`, see #BUG-0107); check the build_id link before treating one as a real failure.

| Package | Target | Version | State | Build | Reason |
|:--------|:-------|:--------|:------|:------|:-------|
| quickshell | fedora-44-x86_64 | 0.3.2-3.fc44 | unknown | [#11442171](https://copr.fedorainfracloud.org/coprs/build/11442171/) | — |

## Issues

### hyprgraphics (`/work/logs/runs/592/fedora-46-x86_64/hyprgraphics`)

```

█▓▒░ Mock build issues:
  - failed during build (%build) — CMake Error at /usr/share/cmake/Modules/FindPackageHandleStandardArgs.cmake:290 (message):
    /work/logs/runs/592/fedora-46-x86_64/hyprgraphics/21-mock-build.log:138: error: Bad exit status from /var/tmp/rpm-tmp.dxfvXQ (%build)
```

### wlhc (`/work/logs/runs/592/fedora-46-x86_64/wlhc`)

```

█▓▒░ Mock build issues:
  - compilation error (line 405): Cannot ignore error here
    /work/logs/runs/592/fedora-46-x86_64/wlhc/21-mock-build.log:96: main.ha:405:28: error: Cannot ignore error here
  - compilation error (line 433): Cannot ignore error here
    /work/logs/runs/592/fedora-46-x86_64/wlhc/21-mock-build.log:99: main.ha:433:28: error: Cannot ignore error here
  - failed during build (%build) — main.ha:433:28: error: Cannot ignore error here
    /work/logs/runs/592/fedora-46-x86_64/wlhc/21-mock-build.log:104: error: Bad exit status from /var/tmp/rpm-tmp.5VyWPH (%build)
```

## No logs found

- bare
- hyprland-plugins

