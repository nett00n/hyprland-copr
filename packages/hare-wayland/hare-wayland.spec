%global debug_package %{nil}
%global commit fe6ad0e7098f121a4d5abc97e58879564b4fd09e
%global shortcommit %(c=%{commit}; echo ${c:0:7})
%global commitdate 20261126
%global upstream_commit_subject Do not crash when receiving event for deleted object
%global upstream_commits 110

Name:           hare-wayland
Version:        0^20261126gitfe6ad0e
Release:        1%{?dist}
Summary:        Wayland client bindings and protocol scanner for Hare
License:        MPL-2.0
URL:            https://git.sr.ht/~sircmpwn/hare-wayland
Source0:        https://git.sr.ht/~sircmpwn/hare-wayland/archive/fe6ad0e7098f121a4d5abc97e58879564b4fd09e.tar.gz

BuildRequires:  hare
BuildRequires:  hare-xml
BuildRequires:  make
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-protocols)

Requires:       hare
Requires:       hare-xml



%description
hare-wayland provides Wayland client bindings for Hare and hare-wlscanner, which generates Hare bindings from Wayland protocol XML files.

Maintainer info:

Source repository: https://github.com/nett00n/hyprland-copr

COPR repository:   https://copr.fedorainfracloud.org/coprs/nett00n/hyprland/

Package info:
Commit:            fe6ad0e7098f121a4d5abc97e58879564b4fd09e

%prep
%autosetup -p1 -n %{name}-%{commit}

%build
make PREFIX=%{_prefix}

%install
make install DESTDIR=%{buildroot} PREFIX=%{_prefix}

%files
%doc README.md
%license COPYING
%{_bindir}/hare-wlscanner
%{_prefix}/src/hare/third-party/wayland

%package devel
Summary:        Development files for Wayland client bindings and protocol scanner for Hare
Requires:       %{name} = %{version}-%{release}

%description devel
Development files for hare-wayland.

%files devel

%changelog
* Wed Nov 25 2026 nett00n <copr@nett00n.org> - 0^20261126gitfe6ad0e-1

- Do not crash when receiving event for deleted object
- Hari produces this because we delete a wl_buffer when resizing it at
- its first roundtrip. Am not sure we want to keep a trace of deleted
- objects, so let's just swallow this event here.
- Signed-off-by: Willow Barraco <contact@willowbarraco.fr>
