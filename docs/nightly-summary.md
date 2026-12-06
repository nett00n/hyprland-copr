# Nightly log analysis summary

## Upstream version refresh

_Generated 2026-12-06 10:22:52 UTC by `make update-versions`._

1 failure(s):

### pin

- `LukashonakV/cava`: pinned by libcava-v0 (pinned-tag with no auto_update.tag); leaving the checkout untouched

- Packages analyzed: 81
- Clean: 78
- With issues: 1
- No logs found: 2
- Copr submission not settled-success: 0

## Issues

### hyprlock (`/work/logs/runs/606/fedora-46-x86_64/hyprlock`)

```

█▓▒░ Mock build issues:
  - compilation error (line 12): reference to ‘CImage’ is ambiguous
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:195: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:12:1: error: reference to ‘CImage’ is ambiguous
  - compilation error (line 16): reference to ‘CImage’ is ambiguous
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:211: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:16:6: error: reference to ‘CImage’ is ambiguous
  - compilation error (line 16): template argument 1 is invalid
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:223: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:16:43: error: template argument 1 is invalid
  - compilation error (line 16): template argument 1 is invalid
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:226: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:16:43: error: template argument 1 is invalid
  - compilation error (line 16): template argument 1 is invalid
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:227: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:16:43: error: template argument 1 is invalid
  - compilation error (line 16): template argument 1 is invalid
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:228: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:16:43: error: template argument 1 is invalid
  - compilation error (line 17): invalid template-id
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:231: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/../../defines.hpp:17:13: error: invalid template-id
  - compilation error (line 16): variable or field ‘registerSelf’ declared void
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:237: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:16:6: error: variable or field ‘registerSelf’ declared void
  - compilation error (line 16): expected primary-expression before ‘const’
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:240: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:16:27: error: expected primary-expression before ‘const’
  - compilation error (line 20): template argument 1 is invalid
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:243: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:20:31: error: template argument 1 is invalid
  - compilation error (line 20): template argument 1 is invalid
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:246: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:20:31: error: template argument 1 is invalid
  - compilation error (line 20): template argument 1 is invalid
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:247: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:20:31: error: template argument 1 is invalid
  - compilation error (line 20): template argument 1 is invalid
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:248: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:20:31: error: template argument 1 is invalid
  - compilation error (line 18): invalid template-id
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:249: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/../../defines.hpp:18:13: error: invalid template-id
  - compilation error (line 20): variable or field ‘onTimer’ declared void
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:255: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:20:13: error: variable or field ‘onTimer’ declared void
  - compilation error (line 20): missing template arguments before ‘ref’
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:258: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:20:33: error: missing template arguments before ‘ref’
  - compilation error (line 27): reference to ‘CImage’ is ambiguous
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:261: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:27:6: error: reference to ‘CImage’ is ambiguous
  - compilation error (line 28): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:274: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:28:9: error: ‘m_pendingResource’ was not declared in this scope
  - compilation error (line 33): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:277: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:33:33: error: ‘path’ was not declared in this scope; did you mean ‘std::filesystem::__cxx11::path’?
  - compilation error (line 35): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:286: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:35:10: error: ‘reloadCommand’ was not declared in this scope
  - compilation error (line 50): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:289: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:50:41: error: ‘modificationTime’ was not declared in this scope
  - compilation error (line 53): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:292: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:53:9: error: ‘modificationTime’ was not declared in this scope
  - compilation error (line 55): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:295: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:55:13: error: ‘m_imageRevision’ was not declared in this scope
  - compilation error (line 57): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:298: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:57:13: error: ‘m_imageRevision’ was not declared in this scope
  - compilation error (line 64): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:301: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:64:5: error: ‘m_pendingResource’ was not declared in this scope
  - compilation error (line 66): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:304: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:66:25: error: ‘m_self’ was not declared in this scope
  - compilation error (line 67): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:307: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:67:48: error: ‘m_imageRevision’ was not declared in this scope
  - compilation error (line 70): reference to ‘CImage’ is ambiguous
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:311: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:70:6: error: reference to ‘CImage’ is ambiguous
  - compilation error (line 72): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:324: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:72:9: error: ‘reloadTime’ was not declared in this scope
  - compilation error (line 73): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:327: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:73:9: error: ‘imageTimer’ was not declared in this scope
  - compilation error (line 73): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:330: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:73:74: error: ‘m_self’ was not declared in this scope
  - compilation error (line 73): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:334: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:73:104: error: ‘REF’ was not declared in this scope [-Wtemplate-body]
  - compilation error (line 73): there are no arguments to ‘onTimer’ that depend on a template parameter, so a declaration of ‘onTimer’ must be available [-Wtemplate-body]
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:337: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:73:96: error: there are no arguments to ‘onTimer’ that depend on a template parameter, so a declaration of ‘onTimer’ must be available [-Wtemplate-body]
  - compilation error (line 73): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:361: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:73:107: error: ‘onTimer’ was not declared in this scope; did you mean ‘CTimer’?
  - compilation error (line 75): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:366: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:75:9: error: ‘imageTimer’ was not declared in this scope
  - compilation error (line 75): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:369: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:75:85: error: ‘m_self’ was not declared in this scope
  - compilation error (line 75): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:373: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:75:115: error: ‘REF’ was not declared in this scope [-Wtemplate-body]
  - compilation error (line 75): there are no arguments to ‘onTimer’ that depend on a template parameter, so a declaration of ‘onTimer’ must be available [-Wtemplate-body]
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:376: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:75:107: error: there are no arguments to ‘onTimer’ that depend on a template parameter, so a declaration of ‘onTimer’ must be available [-Wtemplate-body]
  - compilation error (line 78): reference to ‘CImage’ is ambiguous
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:380: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:78:6: error: reference to ‘CImage’ is ambiguous
  - compilation error (line 79): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:393: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:79:5: error: ‘reset’ was not declared in this scope
  - compilation error (line 81): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:396: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:81:5: error: ‘viewport’ was not declared in this scope; did you mean ‘glViewport’?
  - compilation error (line 82): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:400: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:82:5: error: ‘stringPort’ was not declared in this scope
  - compilation error (line 84): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:403: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:84:5: error: ‘shadow’ was not declared in this scope
  - compilation error (line 84): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:406: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:84:22: error: ‘m_self’ was not declared in this scope
  - compilation error (line 87): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:409: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:87:9: error: ‘size’ was not declared in this scope
  - compilation error (line 88): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:436: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:88:9: error: ‘rounding’ was not declared in this scope; did you mean ‘roundl’?
  - compilation error (line 89): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:440: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:89:9: error: ‘border’ was not declared in this scope
  - compilation error (line 90): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:443: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:90:9: error: ‘color’ was not declared in this scope
  - compilation error (line 91): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:446: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:91:9: error: ‘configPos’ was not declared in this scope; did you mean ‘configure’?
  - compilation error (line 92): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:450: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:92:9: error: ‘halign’ was not declared in this scope
  - compilation error (line 93): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:453: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:93:9: error: ‘valign’ was not declared in this scope
  - compilation error (line 94): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:456: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:94:9: error: ‘angle’ was not declared in this scope
  - compilation error (line 96): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:459: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:96:9: error: ‘path’ was not declared in this scope; did you mean ‘std::filesystem::__cxx11::path’?
  - compilation error (line 97): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:466: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:97:9: error: ‘reloadTime’ was not declared in this scope
  - compilation error (line 98): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:469: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:98:9: error: ‘reloadCommand’ was not declared in this scope
  - compilation error (line 99): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:472: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:99:9: error: ‘onclickCommand’ was not declared in this scope
  - compilation error (line 106): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:475: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:106:5: error: ‘resourceID’ was not declared in this scope; did you mean ‘ResourceID’?
  - compilation error (line 106): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:479: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:106:55: error: ‘path’ was not declared in this scope; did you mean ‘std::filesystem::__cxx11::path’?
  - compilation error (line 106): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:486: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:106:61: error: ‘m_imageRevision’ was not declared in this scope
  - compilation error (line 107): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:489: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:107:5: error: ‘angle’ was not declared in this scope
  - compilation error (line 109): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:492: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:109:9: error: ‘reloadTime’ was not declared in this scope
  - compilation error (line 111): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:495: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:111:13: error: ‘modificationTime’ was not declared in this scope
  - compilation error (line 118): reference to ‘CImage’ is ambiguous
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:499: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:118:6: error: reference to ‘CImage’ is ambiguous
  - compilation error (line 119): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:512: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:119:9: error: ‘imageTimer’ was not declared in this scope
  - compilation error (line 127): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:515: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:127:5: error: ‘imageFB’ was not declared in this scope
  - compilation error (line 129): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:518: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:129:9: error: ‘asset’ was not declared in this scope
  - compilation error (line 129): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:521: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:129:18: error: ‘reloadTime’ was not declared in this scope
  - compilation error (line 132): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:524: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:132:5: error: ‘asset’ was not declared in this scope
  - compilation error (line 133): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:527: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:133:5: error: ‘m_pendingResource’ was not declared in this scope
  - compilation error (line 134): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:530: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:134:5: error: ‘resourceID’ was not declared in this scope; did you mean ‘ResourceID’?
  - compilation error (line 137): reference to ‘CImage’ is ambiguous
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:535: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:137:6: error: reference to ‘CImage’ is ambiguous
  - compilation error (line 137): ‘SRenderData’ does not name a type
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:547: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:137:25: error: ‘SRenderData’ does not name a type
  - compilation error (line 139): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:551: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:139:9: error: ‘resourceID’ was not declared in this scope; did you mean ‘ResourceID’?
  - compilation error (line 142): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:555: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:142:10: error: ‘asset’ was not declared in this scope
  - compilation error (line 143): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:558: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:143:54: error: ‘resourceID’ was not declared in this scope; did you mean ‘ResourceID’?
  - compilation error (line 145): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:562: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:145:10: error: ‘asset’ was not declared in this scope
  - compilation error (line 148): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:565: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:148:9: error: ‘asset’ was not declared in this scope
  - compilation error (line 150): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:568: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:150:9: error: ‘resourceID’ was not declared in this scope; did you mean ‘ResourceID’?
  - compilation error (line 154): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:572: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:154:10: error: ‘imageFB’ was not declared in this scope
  - compilation error (line 156): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:575: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:156:37: error: ‘border’ was not declared in this scope
  - compilation error (line 156): could not convert ‘{<expression error>, border}’ from ‘<brace-enclosed initializer list>’ to ‘const Hyprutils::Math::Vector2D’
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:578: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:156:51: error: could not convert ‘{<expression error>, border}’ from ‘<brace-enclosed initializer list>’ to ‘const Hyprutils::Math::Vector2D’
  - compilation error (line 158): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:583: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:158:36: error: ‘asset’ was not declared in this scope
  - compilation error (line 159): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:586: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:159:36: error: ‘size’ was not declared in this scope
  - compilation error (line 163): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:599: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:163:24: error: ‘angle’ was not declared in this scope
  - compilation error (line 163): could not convert ‘{<expression error>, TEXSIZE}’ from ‘<brace-enclosed initializer list>’ to ‘Hyprutils::Math::CBox’
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:602: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:163:86: error: could not convert ‘{<expression error>, TEXSIZE}’ from ‘<brace-enclosed initializer list>’ to ‘Hyprutils::Math::CBox’
  - compilation error (line 169): could not convert ‘{<expression error>, texbox.Hyprutils::Math::CBox::size().Hyprutils::Math::Vector2D::operator+(IMAGEPOS.Hyprutils::Math::Vector2D::operator*(2.0e+0))}’ from ‘<brace-enclosed initializer list>’ to ‘Hyprutils::Math::CBox’
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:607: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:169:114: error: could not convert ‘{<expression error>, texbox.Hyprutils::Math::CBox::size().Hyprutils::Math::Vector2D::operator+(IMAGEPOS.Hyprutils::Math::Vector2D::operator*(2.0e+0))}’ from ‘<brace-enclosed initializer list>’ to ‘Hyprutils::Math::CBox’
  - compilation error (line 174): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:612: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:174:61: error: ‘rounding’ was not declared in this scope; did you mean ‘roundl’?
  - compilation error (line 174): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:616: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:174:38: error: ‘roundingForBox’ was not declared in this scope
  - compilation error (line 175): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:619: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:175:38: error: ‘roundingForBorderBox’ was not declared in this scope
  - compilation error (line 183): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:622: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:183:50: error: ‘color’ was not declared in this scope
  - compilation error (line 190): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:625: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:190:25: error: ‘imageFB’ was not declared in this scope
  - compilation error (line 193): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:628: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:193:9: error: ‘firstRender’ was not declared in this scope
  - compilation error (line 195): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:631: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:195:9: error: ‘shadow’ was not declared in this scope
  - compilation error (line 198): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:634: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:198:5: error: ‘shadow’ was not declared in this scope
  - compilation error (line 200): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:637: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:200:5: error: ‘pos’ was not declared in this scope; did you mean ‘pow’?
  - compilation error (line 200): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:641: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:200:26: error: ‘viewport’ was not declared in this scope; did you mean ‘glViewport’?
  - compilation error (line 200): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:645: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:200:50: error: ‘configPos’ was not declared in this scope; did you mean ‘configure’?
  - compilation error (line 200): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:649: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:200:61: error: ‘halign’ was not declared in this scope
  - compilation error (line 200): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:652: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:200:69: error: ‘valign’ was not declared in this scope
  - compilation error (line 200): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:655: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:200:77: error: ‘angle’ was not declared in this scope
  - compilation error (line 200): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:658: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:200:11: error: ‘posFromHVAlign’ was not declared in this scope
  - compilation error (line 207): request for member ‘opacity’ in ‘data’, which is of non-class type ‘const int’
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:661: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:207:51: error: request for member ‘opacity’ in ‘data’, which is of non-class type ‘const int’
  - compilation error (line 209): request for member ‘opacity’ in ‘data’, which is of non-class type ‘const int’
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:664: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:209:17: error: request for member ‘opacity’ in ‘data’, which is of non-class type ‘const int’
  - compilation error (line 212): reference to ‘CImage’ is ambiguous
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:668: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:212:6: error: reference to ‘CImage’ is ambiguous
  - compilation error (line 213): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:681: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:213:5: error: ‘m_pendingResource’ was not declared in this scope
  - compilation error (line 221): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:684: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:221:40: error: ‘asset’ was not declared in this scope
  - compilation error (line 222): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:687: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:222:9: error: ‘imageFB’ was not declared in this scope
  - compilation error (line 225): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:690: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:225:9: error: ‘resourceID’ was not declared in this scope; did you mean ‘ResourceID’?
  - compilation error (line 226): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:694: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:226:9: error: ‘firstRender’ was not declared in this scope
  - compilation error (line 230): reference to ‘CImage’ is ambiguous
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:698: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:230:6: error: reference to ‘CImage’ is ambiguous
  - compilation error (line 230): non-member function ‘Hyprutils::Math::CBox getBoundingBoxWl()’ cannot have cv-qualifier
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:710: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:230:33: error: non-member function ‘Hyprutils::Math::CBox getBoundingBoxWl()’ cannot have cv-qualifier
  - compilation error (line 231): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:714: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:231:10: error: ‘imageFB’ was not declared in this scope
  - compilation error (line 235): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:717: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:235:18: error: ‘pos’ was not declared in this scope; did you mean ‘pow’?
  - compilation error (line 235): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:721: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:235:25: error: ‘viewport’ was not declared in this scope; did you mean ‘glViewport’?
  - compilation error (line 235): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:725: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:235:46: error: ‘imageFB’ was not declared in this scope
  - compilation error (line 235): no matching function for call to ‘Hyprutils::Math::Vector2D::Vector2D(<brace-enclosed initializer list>)’
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:728: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:235:70: error: no matching function for call to ‘Hyprutils::Math::Vector2D::Vector2D(<brace-enclosed initializer list>)’
  - compilation error (line 237): could not convert ‘{<expression error>, <expression error>}’ from ‘<brace-enclosed initializer list>’ to ‘Hyprutils::Math::CBox’
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:755: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:237:5: error: could not convert ‘{<expression error>, <expression error>}’ from ‘<brace-enclosed initializer list>’ to ‘Hyprutils::Math::CBox’
  - compilation error (line 240): reference to ‘CImage’ is ambiguous
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:761: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:240:6: error: reference to ‘CImage’ is ambiguous
  - compilation error (line 241): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:774: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:241:18: error: ‘onclickCommand’ was not declared in this scope
  - compilation error (line 245): reference to ‘CImage’ is ambiguous
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:778: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:245:6: error: reference to ‘CImage’ is ambiguous
  - compilation error (line 246): undeclared identifier — missing header file or incorrect library version
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:791: /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:246:10: error: ‘onclickCommand’ was not declared in this scope
  - failed during build (%build) — /builddir/build/BUILD/hyprlock-0.9.7-build/hyprlock-0.9.7/src/renderer/widgets/Image.cpp:246:10: error: ‘onclickCommand’ was not declared in this scope
    /work/logs/runs/606/fedora-46-x86_64/hyprlock/21-mock-build.log:800: error: Bad exit status from /var/tmp/rpm-tmp.4sfAIe (%build)
```

## No logs found

- bare
- hyprland-plugins

