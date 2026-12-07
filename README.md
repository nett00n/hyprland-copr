# Hyprland Copr automation bundle for Fedora Linux


![logo](https://cdn.statically.io/gh/nett00n/hyprland-copr@main/assets/logo/hyprland-copr-x4.png)

![Fedora 43 Ready](https://img.shields.io/badge/Fedora-43-ready?style=for-the-badge&logo=fedora&logoColor=33CCFF&labelColor=1F1F1F&color=33CCFF) ![Fedora 44 Ready](https://img.shields.io/badge/Fedora-44-ready?style=for-the-badge&logo=fedora&logoColor=33CCFF&labelColor=1F1F1F&color=33CCFF) ![Fedora 45 Ready](https://img.shields.io/badge/Fedora-45-ready?style=for-the-badge&logo=fedora&logoColor=33CCFF&labelColor=1F1F1F&color=33CCFF) ![Fedora 46 Ready](https://img.shields.io/badge/Fedora-46-ready?style=for-the-badge&logo=fedora&logoColor=33CCFF&labelColor=1F1F1F&color=33CCFF)

![x86_64](https://img.shields.io/badge/arch-x86__64-supported?style=for-the-badge&logo=linux&logoColor=eceff4&labelColor=1F1F1F&color=a3be8c) ![aarch64](https://img.shields.io/badge/arch-aarch64-supported?style=for-the-badge&logo=arm&logoColor=eceff4&labelColor=1F1F1F&color=ebcb8b)

This repo provides automations for managing COPR repo `nett00n/hyprland`

`nett00n/hyprland` COPR repo provides both official and non-official
but useful packages to running Hyprland on your Fedora system

[📎 Officially recommended](https://wiki.hypr.land/Getting-Started/Installation/#packages) repo `solopasha/hyprland` ([📎 Git](https://github.com/solopasha/hyprlandRPM/tree/master), [📎 solopasha/hyprland COPR](https://copr.fedorainfracloud.org/coprs/solopasha/hyprland/)) seems to be abandoned

This repository is created with reproduced builds and future support convenience in mind

Feel free to reuse automation from this repository for your own copr-projects

- [📎 Check my hyprland repo on COPR](https://copr.fedorainfracloud.org/coprs/nett00n/hyprland/)
- [📎 Check my hyprland repo on GitHub](https://Github.com/nett00n/hyprland-copr/)


## News

### 2026-12-06

Fixed Packages:

- hyprgraphics - 0.8.0 needs giflib at build time (added `giflib-devel`), builds again
- hyprlock - 0.9.7 builds against hyprgraphics 0.8.0 again (backported upstream's removal of `using namespace Hyprgraphics`, which made `CImage` ambiguous)
- wlhc - builds against hare-ev 0.26.3 again (handles the new error from `ev::timer_configure`)

A package whose rebuild breaks a package depending on it is no longer published to Copr until the dependent builds again, so a dependency update can't leave users with an unbuildable set.

### 2026-11-26

Added Packages:

- 5mdt-playerctl - 5mdt fork (made by me) of playerctl (MPRIS media player controller), tracks the fork's own v2.x tags; drop-in replacement for Fedora's playerctl

### 2026-11-25

Fedora 45 is out and Fedora 46 is the new rawhide: packages are now built for Fedora 43, 44, 45 and 46 (rawhide).
All packages has been built successfully locally, but copr yet has not enabled 46 chroot.

Updated Packages:

- OpenLogi - unpinned from 0.8.15 and moved to 0.9.0; Fedora 45 now ships rustc 1.100, which the newer releases need

### 2026-11-24

Added Packages:

- bluemancz-hyprmod - Native GTK4/libadwaita settings app for Hyprland: live preview, Bezier curve editor, monitor layout, keybinds, window rules
- bluemancz-hyprland-config, bluemancz-hyprland-monitors, bluemancz-hyprland-schema, bluemancz-hyprland-socket, bluemancz-hyprland-state - Python libraries hyprmod depends on, prefixed with their GitHub owner since they are not first-party Hyprland projects

### 2026-11-17

Added Packages:

- waycorner - Hot corners for Wayland: run a command when the pointer hits a screen corner or edge

Fixed Packages:

- waylock - pinned to 1.6.0: 1.7.0 needs a newer Zig than Fedora ships and failed on every Fedora version
- Hyprland - `Hyprland --version` now also shows the build date, branch (the release tag), commit message and commit count instead of `unknown`/`0`

[📝 More posts on GitHub](https://github.com/nett00n/hyprland-copr/blob/main/docs/NEWS.md)



## Packages


### Hyprland new user starter-pack

- `hypridle` — An idle management daemon for Hyprland
- `hyprland` — A Modern C++ Wayland Compositor
- `hyprland-guiutils` — Hyprland GUI utilities
- `hyprlock` — A gpu-accelerated screen lock for Hyprland
- `hyprpaper` — A blazing fast Wayland wallpaper utility
- `hyprshot` — Utility to easily take screenshots in Hyprland using your mouse
- `swaync` — A simple GTK based notification daemon for any Wayland compositor
- `waybar` — Highly customizable Wayland bar for Sway and Wlroots based compositors
- `wofi` — Wofi is a launcher/menu program for wlroots based wayland compositors such as sway

### Hyprland main packages

![Hyprland](https://img.shields.io/badge/Hyprland-33CCFF?logo=hyprland&logoColor=black&style=for-the-badge)

- `hypridle` — An idle management daemon for Hyprland
- `hyprland` — A Modern C++ Wayland Compositor
- `hyprland-guiutils` — Hyprland GUI utilities
- `hyprland-plugins` — Official plugins for Hyprland
- `hyprland-qt-support` — A qml style provider for hypr* qt apps
- `hyprlauncher` — A multipurpose and versatile launcher / picker for Hyprland
- `hyprlock` — A gpu-accelerated screen lock for Hyprland
- `hyprpaper` — A blazing fast Wayland wallpaper utility
- `hyprpicker` — A wlroots-compatible Wayland color picker that does not suck
- `hyprpolkitagent` — A polkit authentication agent written with hyprtoolkit
- `hyprpwcenter` — Volume management center for Hyprland
- `hyprqt6engine` — QT6 Theme Provider for Hyprland
- `hyprshot` — Utility to easily take screenshots in Hyprland using your mouse
- `hyprshutdown` — A graceful shutdown utility for Hyprland
- `hyprsunset` — An application to enable a blue-light filter on Hyprland
- `hyprsysteminfo` — System info utility for Hyprland
- `xdg-desktop-portal-hyprland` — An XDG-Destop-Portal backend for Hyprland (and wlroots)

### Hyprland dependencies

![Hyprland](https://img.shields.io/badge/Hyprland-33CCFF?logo=hyprland&logoColor=black&style=for-the-badge)

- `aquamarine` — A very light linux rendering backend library
- `hyprcursor` — A library and toolkit for the Hyprland cursor format
- `hyprgraphics` — Small C++ library for graphics utilities across the Hypr ecosystem
- `hyprland-protocols` — Wayland protocol extensions for Hyprland
- `hyprland-qt-support` — A qml style provider for hypr* qt apps
- `hyprlang` — The hypr configuration language library
- `hyprtoolkit` — A modern C++ Wayland-native GUI toolkit
- `hyprutils` — Small C++ library for utilities used across the Hypr ecosystem
- `hyprwayland-scanner` — A Wayland scanner replacement for Hypr projects
- `hyprwire` — A fast and consistent wire protocol for IPC

### Useful apps

- `5mdt-playerctl` — MPRIS media player command-line controller (5mdt fork)
- `bare` — Lightweight vertical bar for Wayland compositors
- `bemenu` — Dynamic menu library and client program inspired by dmenu
- `bluemancz-hyprmod` — A native GTK4/libadwaita settings app for Hyprland
- `chayang` — Gradually dim the screen on wlroots-based compositors
- `cliphist` — Wayland clipboard manager with support for multimedia
- `clipman` — A simple clipboard manager for Wayland
- `copyq` — CopyQ is an advanced clipboard manager with powerful editing and scripting features.
- `eww` — Elkowars Wacky Widgets is a standalone widget system made in Rust that allows you to implement your own, custom widgets in any window manager
- `fuzzel` — App launcher and fuzzy finder for Wayland, inspired by rofi and dmenu
- `gammastep` — Adjust the color temperature of your screen according to your surroundings. This may help your eyes hurt less if you are working in front of the screen at night.
- `greyline` — Live world-time desktop wallpaper with a day/night terminator
- `hellwal` — Fast, extensible color palette generator
- `hyprland-per-window-layout` — Per-window keyboard layout daemon for Hyprland
- `imv` — Image viewer for X11 and Wayland
- `ironbar` — Customisable Wayland GTK4 bar written in Rust
- `lambdock` — Wayland desktop dock customizable with GNU Guile Scheme
- `lavalauncher` — lavalauncher is a simple launcher for Wayland
- `matugen` — A Material You and base16 color generation tool with templates
- `mpvpaper` — A video wallpaper program for wlroots based wayland compositors.
- `neowall` — GPU-accelerated live wallpaper engine using GLSL shaders
- `network-manager-applet` — Tray applet and an advanced network connection editor
- `nnn` — n³ The unorthodox terminal file manager
- `nwg-launchers` — GTK-based launchers for sway and other window managers
- `openlogi` — Local-first alternative to Logitech Options+ for HID++ devices
- `pyprland` — Scratchpads & many goodies for Hyprland
- `pywal` — Generate and change color-schemes on the fly
- `pywal16` — Generate and change color-schemes on the fly (maintained pywal fork)
- `quickshell` — Flexible QtQuick based desktop shell toolkit
- `ranger` — A VIM-inspired filemanager for the console
- `rumno` — Media notification OSD for volume, brightness and music
- `rustlock` — Wayland screen locker with effects, a Rust port of swaylock-effects
- `satty` — Satty - Modern Screenshot Annotation
- `snappy-switcher` — alt-tab switch window for wayland compositor
- `swaybg` — Great utility if all you want is one simple static wallpaper
- `swayimg` — Lightweight image viewer for Wayland display servers
- `swaylock` — Screen locker for Wayland
- `swaylock-effects` — Swaylock fork with fancy effects (blur, clock, fade-in)
- `swaylock-plugin` — Swaylock fork that can use a Wayland client as lock screen background
- `swayosd` — A GTK based on screen display for keyboard shortcuts like caps-lock and volume
- `udiskie` — udiskie is a udisks2 front-end that allows to manage removable media such as CDs or flash drives for userspace
- `ulauncher` — Feature rich application Launcher for Linux
- `usbtree` — Live USB device tree in your terminal
- `uwsm` — Universal Wayland Session Manager
- `vimiv-qt` — An image viewer with vim-like keybindings
- `waybar` — Highly customizable Wayland bar for Sway and Wlroots based compositors
- `waycorner` — Hot corners for Wayland
- `waylock` — Small screenlocker for Wayland compositors
- `waypaper` — GUI wallpaper manager for Wayland and Xorg Linux systems
- `wl-clip-persist` — Keep Wayland clipboard even after programs close
- `wlhc` — Execute a command when the pointer touches a screen corner
- `wpgtk` — GTK+ theme/wallpaper manager which uses pywal as its core

### Other dependencies

- `aylurs-gtk-shell` — Scaffolding CLI for Astal+Gnim
- `bluemancz-hyprland-config` — Round-trip parser and editor for Hyprland configuration files
- `bluemancz-hyprland-monitors` — Monitor management utilities for Hyprland
- `bluemancz-hyprland-schema` — Typed Python schema for every Hyprland configuration option
- `bluemancz-hyprland-socket` — Typed Python library for Hyprland IPC via Unix sockets
- `bluemancz-hyprland-state` — Live state interface for Hyprland — options, animations, monitors, binds, and devices
- `cpptrace` — Simple, portable, and self-contained stacktrace library for C++11 and newer
- `glaze` — Extremely fast, in memory, JSON and reflection library for modern C++.
- `glaze-v7` — Compat build of glaze 7.x for consumers pinned below 8.0
- `gtk4-layer-shell` — A library to create panels and other desktop components for Wayland using the Layer Shell protocol and GTK4
- `hare` — Hare programming language driver and standard library
- `hare-ev` — Event loop library for Hare
- `hare-wayland` — Wayland client bindings and protocol scanner for Hare
- `hare-xml` — XML parser library for Hare
- `harec` — Hare compiler
- `imageio-ffmpeg` — FFMPEG wrapper for Python
- `libcava` — Fork of cava providing it as a shared library
- `libcava-v0` — cava built as a shared library
- `libdwarf-code` — Library to access DWARF debugging information
- `screeninfo` — Fetch location and size of physical screens
- `sndio` — Portable version of OpenBSD's lightweight audio & MIDI sub-system
> *\** - not provided by this repo, exists in fedora's


---

## Docs

- [Contributing](https://github.com/nett00n/hyprland-copr/blob/main/docs/CONTRIBUTING.md) — add a package, PR checklist
- [Operations](https://github.com/nett00n/hyprland-copr/blob/main/docs/operations.md) — maintainer runbook
- [Packaging reference](https://github.com/nett00n/hyprland-copr/blob/main/docs/packaging.md) — packages.yaml schema
- [Changelog](https://github.com/nett00n/hyprland-copr/blob/main/docs/CHANGELOG.md)
- [Monitor builds on COPR](https://copr.fedorainfracloud.org/coprs/nett00n/hyprland/monitor/)

---

## Support

[📎 Support me on Ko-fi ☕](https://ko-fi.com/nett00n)


---

## License

[GPLv3](https://github.com/nett00n/hyprland-copr/blob/main/LICENSE)

**TL;DR** — You are free to use, modify, and distribute this software
If you distribute a modified version, you must release it under GPLv3
as well and make the source available. No warranty is provided


---

## People

### Authors

- [nett00n](https://github.com/nett00n)

### Maintainers

- [nett00n](https://github.com/nett00n)

### Contributors

- Vladimir nett00n Budylnikov
- [github-actions[bot]](https://github.com/github-actions[bot])
- Vladimir Budylnikov

---

## Additional Information

There is an [📎 lionheartp/Hyprland COPR](https://copr.fedorainfracloud.org/coprs/lionheartp/Hyprland/)

It looks more like original `solopasha/hyprland` repo but with no ARM support



