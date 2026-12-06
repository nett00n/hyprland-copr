%global debug_package %{nil}
%global upstream_commit_subject chore: Release 0.27.3
%global upstream_commits 715

Name:           uwsm
Version:        0.27.3
Release:        1%{?dist}
Summary:        Universal Wayland Session Manager
License:        MIT
URL:            https://github.com/Vladimir-csp/uwsm
Source0:        https://github.com/Vladimir-csp/uwsm/archive/refs/tags/v0.27.3.tar.gz#/uwsm-0.27.3.tar.gz

BuildRequires:  gcc-c++
BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  python3-dbus
BuildRequires:  python3-pyxdg
BuildRequires:  scdoc
BuildRequires:  systemd-rpm-macros




%description
Universal Wayland Session Manager

Provides a set of Systemd units and helpers to set up the environment and manage standalone Wayland compositor sessions.

Aside from environment setup/cleanup, it makes Systemd do most of the work and does not require any extra daemons running in background (except for a tiny waitpid process and a simple shell signal handler in the lightest case).

This setup provides robust session management, overridable compositor- and session-aware environment management, XDG autostart, bi-directional binding with login session, clean shutdown, solutions for a set of small but annoying gotchas of systemd session management.

For compositors this is an opportunity to offload: Systemd integration, session/XDG autostart management, Systemd/DBus activation environment interaction with its caveats.

Maintainer info:

Source repository: https://github.com/nett00n/hyprland-copr

COPR repository:   https://copr.fedorainfracloud.org/coprs/nett00n/hyprland/

Package info:
Tag:               v0.27.3
Commit:            67eda20a4821b2351e0abe929480e9101e751aca

%prep
%autosetup -p1

%build
%meson
%meson_build

%install
%meson_install

%files
%doc README.md
%license LICENSE
%{_bindir}/uwsm
%{_datadir}/uwsm/modules/uwsm/
%{_datadir}/uwsm/plugins
%{_docdir}/uwsm/
%{_libexecdir}/uwsm/prepare-env.sh
%{_libexecdir}/uwsm/signal-handler.sh
%{_mandir}/man*/uwsm*.gz
%{_userunitdir}/app-graphical.slice
%{_userunitdir}/background-graphical.slice
%{_userunitdir}/session-graphical.slice
%{_userunitdir}/wayland-session-bindpid@.service
%{_userunitdir}/wayland-session-envelope@.target
%{_userunitdir}/wayland-session-pre@.target
%{_userunitdir}/wayland-session-shutdown.target
%{_userunitdir}/wayland-session-waitenv.service
%{_userunitdir}/wayland-session-xdg-autostart@.target
%{_userunitdir}/wayland-session@.target
%{_userunitdir}/wayland-wm-app-daemon.service
%{_userunitdir}/wayland-wm-env@.service
%{_userunitdir}/wayland-wm@.service

%package devel
Summary:        Development files for Universal Wayland Session Manager
Requires:       %{name} = %{version}-%{release}

%description devel
Development files for uwsm.

%files devel

%changelog
* Fri Dec 04 2026 nett00n <copr@nett00n.org> - 0.27.3-1

- chore: Release 0.27.3
- fix(signal-handler): guard kmscon DRM master handling
- fix(signal-handler): kmscon handling is needed in both kms and fb modes
- fix(signal-handler): hide printf errors trying to write into closed descriptors when session is being terminated
- fix(signal-handler): work around foreground request issues
- fix(signal-handler): better info on forked systemctl
- fix(env): logic bug when setting __LOAD_PROFILE__ (#232)
