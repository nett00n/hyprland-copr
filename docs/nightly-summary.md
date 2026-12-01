# Nightly log analysis summary

## Upstream version refresh

_Generated 2026-12-01 10:42:48 UTC by `make update-versions`._

1 failure(s):

### pin

- `LukashonakV/cava`: pinned by libcava-v0 (pinned-tag with no auto_update.tag); leaving the checkout untouched

- Packages analyzed: 81
- Clean: 78
- With issues: 1
- No logs found: 2
- Copr submission not settled-success: 13

## Copr submission

Rows below have a build-report.db `copr` state that isn't `success`/`skipped` -- includes a genuine build failure as well as a submission still pending/unresolved (e.g. a watch that hit `CMD_TIMEOUT`, see #BUG-0107); check the build_id link before treating one as a real failure.

| Package | Target | Version | State | Build | Reason |
|:--------|:-------|:--------|:------|:------|:-------|
| hare-wayland | fedora-44-x86_64 | 0^20261126gitfe6ad0e-1.fc44 | unknown | [#11415729](https://copr.fedorainfracloud.org/coprs/build/11415729/) | — |
| Hyprland | fedora-44-x86_64 | 0.57.2-4.fc44 | unknown | [#11415730](https://copr.fedorainfracloud.org/coprs/build/11415730/) | — |
| hyprland-guiutils | fedora-44-x86_64 | 0.2.2-21.fc44 | unknown | [#11415733](https://copr.fedorainfracloud.org/coprs/build/11415733/) | — |
| hyprlauncher | fedora-44-x86_64 | 0.1.7-6.fc44 | unknown | [#11415740](https://copr.fedorainfracloud.org/coprs/build/11415740/) | — |
| hyprlock | fedora-44-x86_64 | 0.9.7-3.fc44 | unknown | [#11415726](https://copr.fedorainfracloud.org/coprs/build/11415726/) | — |
| hyprpaper | fedora-44-x86_64 | 0.8.5-3.fc44 | unknown | [#11415737](https://copr.fedorainfracloud.org/coprs/build/11415737/) | — |
| hyprpolkitagent | fedora-44-x86_64 | 0.2.0-11.fc44 | unknown | [#11415734](https://copr.fedorainfracloud.org/coprs/build/11415734/) | — |
| hyprpwcenter | fedora-44-x86_64 | 0.1.2-27.fc44 | unknown | [#11415731](https://copr.fedorainfracloud.org/coprs/build/11415731/) | — |
| hyprshutdown | fedora-44-x86_64 | 0.1.2-4.fc44 | unknown | [#11415735](https://copr.fedorainfracloud.org/coprs/build/11415735/) | — |
| hyprsysteminfo | fedora-44-x86_64 | 0.2.0-34.fc44 | unknown | [#11415738](https://copr.fedorainfracloud.org/coprs/build/11415738/) | — |
| hyprtoolkit | fedora-44-x86_64 | 0.7.0-1.fc44 | unknown | [#11415727](https://copr.fedorainfracloud.org/coprs/build/11415727/) | — |
| OpenLogi | fedora-44-x86_64 | 0.9.0-2.fc44 | unknown | [#11415711](https://copr.fedorainfracloud.org/coprs/build/11415711/) | — |
| xdg-desktop-portal-hyprland | fedora-44-x86_64 | 1.5.0-4.fc44 | unknown | [#11415736](https://copr.fedorainfracloud.org/coprs/build/11415736/) | — |

## Issues

### wlhc (`/work/logs/runs/587/fedora-46-x86_64/wlhc`)

```

█▓▒░ Mock build issues:
  - compilation error (line 20): Unresolvable identifier 'rt::epoll_event'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:96: ev/+linux/loop.ha:20:21: error: Unresolvable identifier 'rt::epoll_event'
  - compilation error (line 83): Unresolvable identifier 'rt::epoll_event'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:99: ev/+linux/dgram.ha:83:16: error: Unresolvable identifier 'rt::epoll_event'
  - compilation error (line 83): Unresolvable identifier 'rt::epoll_event'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:102: ev/+linux/dgram.ha:83:16: error: Unresolvable identifier 'rt::epoll_event'
  - compilation error (line 122): Unresolvable identifier 'rt::epoll_event'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:105: ev/+linux/dgram.ha:122:16: error: Unresolvable identifier 'rt::epoll_event'
  - compilation error (line 122): Unresolvable identifier 'rt::epoll_event'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:108: ev/+linux/dgram.ha:122:16: error: Unresolvable identifier 'rt::epoll_event'
  - compilation error (line 160): Unresolvable identifier 'rt::epoll_event'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:111: ev/+linux/dgram.ha:160:16: error: Unresolvable identifier 'rt::epoll_event'
  - compilation error (line 160): Unresolvable identifier 'rt::epoll_event'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:114: ev/+linux/dgram.ha:160:16: error: Unresolvable identifier 'rt::epoll_event'
  - compilation error (line 212): Unresolvable identifier 'rt::epoll_event'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:117: ev/+linux/dgram.ha:212:16: error: Unresolvable identifier 'rt::epoll_event'
  - compilation error (line 212): Unresolvable identifier 'rt::epoll_event'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:120: ev/+linux/dgram.ha:212:16: error: Unresolvable identifier 'rt::epoll_event'
  - compilation error (line 169): Unknown object 'rt::epoll_ctl'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:123: ev/+linux/file.ha:169:30: error: Unknown object 'rt::epoll_ctl'
  - compilation error (line 172): Expected array or slice
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:126: ev/+linux/file.ha:172:30: error: Expected array or slice
  - compilation error (line 195): Unknown type alias
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:129: ev/+linux/file.ha:195:34: error: Unknown type alias
  - compilation error (line 202): Unknown object 'rt::epoll_ctl'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:132: ev/+linux/file.ha:202:29: error: Unknown object 'rt::epoll_ctl'
  - compilation error (line 300): Unresolvable identifier 'rt::epoll_event'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:135: ev/+linux/file.ha:300:25: error: Unresolvable identifier 'rt::epoll_event'
  - compilation error (line 301): Unresolvable identifier 'rt::epoll_event'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:138: ev/+linux/file.ha:301:25: error: Unresolvable identifier 'rt::epoll_event'
  - compilation error (line 315): Unknown object 'rt::EPOLLONESHOT'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:141: ev/+linux/file.ha:315:38: error: Unknown object 'rt::EPOLLONESHOT'
  - compilation error (line 319): Unknown object 'rt::EPOLLIN'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:144: ev/+linux/file.ha:319:40: error: Unknown object 'rt::EPOLLIN'
  - compilation error (line 319): Unknown object 'rt::EPOLLHUP'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:147: ev/+linux/file.ha:319:53: error: Unknown object 'rt::EPOLLHUP'
  - compilation error (line 321): Unknown object 'rt::EPOLLIN'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:150: ev/+linux/file.ha:321:38: error: Unknown object 'rt::EPOLLIN'
  - compilation error (line 327): Unknown object 'rt::EPOLLOUT'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:153: ev/+linux/file.ha:327:41: error: Unknown object 'rt::EPOLLOUT'
  - compilation error (line 327): Unknown object 'rt::EPOLLHUP'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:156: ev/+linux/file.ha:327:54: error: Unknown object 'rt::EPOLLHUP'
  - compilation error (line 329): Unknown object 'rt::EPOLLOUT'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:159: ev/+linux/file.ha:329:39: error: Unknown object 'rt::EPOLLOUT'
  - compilation error (line 335): Unknown object 'rt::EPOLLIN'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:162: ev/+linux/file.ha:335:38: error: Unknown object 'rt::EPOLLIN'
  - compilation error (line 337): Unknown object 'rt::EPOLLOUT'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:165: ev/+linux/file.ha:337:39: error: Unknown object 'rt::EPOLLOUT'
  - compilation error (line 339): Unknown object 'rt::EPOLLIN'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:168: ev/+linux/file.ha:339:38: error: Unknown object 'rt::EPOLLIN'
  - compilation error (line 341): Unknown object 'rt::EPOLLONESHOT'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:171: ev/+linux/file.ha:341:44: error: Unknown object 'rt::EPOLLONESHOT'
  - compilation error (line 342): Unknown object 'rt::EPOLLIN'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:174: ev/+linux/file.ha:342:38: error: Unknown object 'rt::EPOLLIN'
  - compilation error (line 344): Unknown object 'rt::EPOLLIN'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:177: ev/+linux/file.ha:344:38: error: Unknown object 'rt::EPOLLIN'
  - compilation error (line 348): Unknown type alias
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:180: ev/+linux/file.ha:348:34: error: Unknown type alias
  - compilation error (line 357): Unknown object 'rt::epoll_ctl'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:183: ev/+linux/file.ha:357:22: error: Unknown object 'rt::epoll_ctl'
  - compilation error (line 50): Unknown object 'rt::epoll_create1'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:186: ev/+linux/loop.ha:50:44: error: Unknown object 'rt::epoll_create1'
  - compilation error (line 59): Unknown type alias
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:189: ev/+linux/loop.ha:59:49: error: Unknown type alias
  - compilation error (line 221): Unknown object 'rt::epoll_pwait'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:192: ev/+linux/loop.ha:221:45: error: Unknown object 'rt::epoll_pwait'
  - compilation error (line 240): Unresolvable identifier 'rt::epoll_event'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:195: ev/+linux/loop.ha:240:50: error: Unresolvable identifier 'rt::epoll_event'
  - compilation error (line 242): Expected array or slice
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:198: ev/+linux/loop.ha:242:36: error: Expected array or slice
  - compilation error (line 31): Unknown type alias
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:201: ev/+linux/process.ha:31:35: error: Unknown type alias
  - compilation error (line 38): Unknown object 'rt::clone3'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:204: ev/+linux/process.ha:38:38: error: Unknown object 'rt::clone3'
  - compilation error (line 92): Unresolvable identifier 'rt::errno'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:207: ev/+linux/process.ha:92:55: error: Unresolvable identifier 'rt::errno'
  - compilation error (line 74): Unknown object 'rt::WNOHANG'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:210: ev/+linux/process.ha:74:42: error: Unknown object 'rt::WNOHANG'
  - compilation error (line 75): Unresolvable identifier 'rt::errno'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:213: ev/+linux/process.ha:75:25: error: Unresolvable identifier 'rt::errno'
  - compilation error (line 76): Unknown object 'rt::EAGAIN'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:216: ev/+linux/process.ha:76:41: error: Unknown object 'rt::EAGAIN'
  - compilation error (line 93): Unknown object 'rt::WEXITED'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:219: ev/+linux/process.ha:93:39: error: Unknown object 'rt::WEXITED'
  - compilation error (line 96): Unknown type alias
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:222: ev/+linux/process.ha:96:30: error: Unknown type alias
  - compilation error (line 97): Unknown type alias
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:225: ev/+linux/process.ha:97:29: error: Unknown type alias
  - compilation error (line 98): Unknown object 'rt::waitid'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:228: ev/+linux/process.ha:98:26: error: Unknown object 'rt::waitid'
  - compilation error (line 146): Unresolvable identifier 'rt::rusage'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:231: ev/+linux/process.ha:146:37: error: Unresolvable identifier 'rt::rusage'
  - compilation error (line 129): Unresolvable identifier 'rt::epoll_event'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:234: ev/+linux/process.ha:129:35: error: Unresolvable identifier 'rt::epoll_event'
  - compilation error (line 129): Unresolvable identifier 'rt::epoll_event'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:237: ev/+linux/process.ha:129:35: error: Unresolvable identifier 'rt::epoll_event'
  - compilation error (line 138): Unresolvable identifier 'rt::errno'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:240: ev/+linux/process.ha:138:33: error: Unresolvable identifier 'rt::errno'
  - compilation error (line 140): Unknown object 'rt::EINTR'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:243: ev/+linux/process.ha:140:48: error: Unknown object 'rt::EINTR'
  - compilation error (line 146): Unresolvable identifier 'rt::rusage'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:246: ev/+linux/process.ha:146:37: error: Unresolvable identifier 'rt::rusage'
  - compilation error (line 167): Unknown object 'rt::pidfd_send_signal'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:249: ev/+linux/process.ha:167:37: error: Unknown object 'rt::pidfd_send_signal'
  - compilation error (line 30): Unknown object 'rt::signalfd'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:252: ev/+linux/signal.ha:30:39: error: Unknown object 'rt::signalfd'
  - compilation error (line 101): Unknown object 'rt::signalfd'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:255: ev/+linux/signal.ha:101:21: error: Unknown object 'rt::signalfd'
  - compilation error (line 112): Unknown object 'rt::signalfd'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:258: ev/+linux/signal.ha:112:21: error: Unknown object 'rt::signalfd'
  - compilation error (line 118): Unresolvable identifier 'rt::epoll_event'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:261: ev/+linux/signal.ha:118:37: error: Unresolvable identifier 'rt::epoll_event'
  - compilation error (line 118): Unresolvable identifier 'rt::epoll_event'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:264: ev/+linux/signal.ha:118:37: error: Unresolvable identifier 'rt::epoll_event'
  - compilation error (line 138): Unresolvable identifier 'rt::epoll_event'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:267: ev/+linux/socket.ha:138:16: error: Unresolvable identifier 'rt::epoll_event'
  - compilation error (line 138): Unresolvable identifier 'rt::epoll_event'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:270: ev/+linux/socket.ha:138:16: error: Unresolvable identifier 'rt::epoll_event'
  - compilation error (line 141): Unknown object 'rt::EPOLLOUT'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:273: ev/+linux/socket.ha:141:42: error: Unknown object 'rt::EPOLLOUT'
  - compilation error (line 150): Unknown object 'rt::getsockopt'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:276: ev/+linux/socket.ha:150:23: error: Unknown object 'rt::getsockopt'
  - compilation error (line 155): Unknown object 'rt::fcntl'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:279: ev/+linux/socket.ha:155:37: error: Unknown object 'rt::fcntl'
  - compilation error (line 156): Unknown object 'rt::fcntl'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:282: ev/+linux/socket.ha:156:26: error: Unknown object 'rt::fcntl'
  - compilation error (line 183): Unresolvable identifier 'rt::epoll_event'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:285: ev/+linux/socket.ha:183:16: error: Unresolvable identifier 'rt::epoll_event'
  - compilation error (line 183): Unresolvable identifier 'rt::epoll_event'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:288: ev/+linux/socket.ha:183:16: error: Unresolvable identifier 'rt::epoll_event'
  - compilation error (line 186): Unknown object 'rt::EPOLLOUT'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:291: ev/+linux/socket.ha:186:42: error: Unknown object 'rt::EPOLLOUT'
  - compilation error (line 195): Unknown object 'rt::getsockopt'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:294: ev/+linux/socket.ha:195:23: error: Unknown object 'rt::getsockopt'
  - compilation error (line 200): Unknown object 'rt::fcntl'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:297: ev/+linux/socket.ha:200:37: error: Unknown object 'rt::fcntl'
  - compilation error (line 201): Unknown object 'rt::fcntl'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:300: ev/+linux/socket.ha:201:26: error: Unknown object 'rt::fcntl'
  - compilation error (line 231): Unresolvable identifier 'rt::epoll_event'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:303: ev/+linux/socket.ha:231:16: error: Unresolvable identifier 'rt::epoll_event'
  - compilation error (line 231): Unresolvable identifier 'rt::epoll_event'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:306: ev/+linux/socket.ha:231:16: error: Unresolvable identifier 'rt::epoll_event'
  - compilation error (line 28): Unknown object 'rt::TFD_NONBLOCK'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:309: ev/+linux/timers.ha:28:39: error: Unknown object 'rt::TFD_NONBLOCK'
  - compilation error (line 28): Unknown object 'rt::TFD_CLOEXEC'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:312: ev/+linux/timers.ha:28:55: error: Unknown object 'rt::TFD_CLOEXEC'
  - compilation error (line 29): Unknown object 'rt::timerfd_create'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:315: ev/+linux/timers.ha:29:45: error: Unknown object 'rt::timerfd_create'
  - compilation error (line 73): Unknown type alias
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:318: ev/+linux/timers.ha:73:37: error: Unknown type alias
  - compilation error (line 78): Unknown object 'rt::timerfd_settime'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:321: ev/+linux/timers.ha:78:28: error: Unknown object 'rt::timerfd_settime'
  - compilation error (line 110): Unknown type alias
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:324: ev/+linux/timers.ha:110:35: error: Unknown type alias
  - compilation error (line 111): Unknown object 'rt::timerfd_gettime'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:327: ev/+linux/timers.ha:111:28: error: Unknown object 'rt::timerfd_gettime'
  - compilation error (line 137): Unresolvable identifier 'rt::epoll_event'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:330: ev/+linux/timers.ha:137:36: error: Unresolvable identifier 'rt::epoll_event'
  - compilation error (line 137): Unresolvable identifier 'rt::epoll_event'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:333: ev/+linux/timers.ha:137:36: error: Unresolvable identifier 'rt::epoll_event'
  - failed during build (%build) — ev/+linux/timers.ha:137:36: error: Unresolvable identifier 'rt::epoll_event'
    /work/logs/runs/587/fedora-46-x86_64/wlhc/21-mock-build.log:339: error: Bad exit status from /var/tmp/rpm-tmp.a4n53L (%build)
```

## No logs found

- bare
- hyprland-plugins

