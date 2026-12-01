%global debug_package %{nil}
%global upstream_commit_subject bump patch
%global upstream_commits 123

Name:           imageio-ffmpeg
Version:        0.8.2
Release:        1%{?dist}
Summary:        FFMPEG wrapper for Python
BuildArch:      noarch
License:        BSD-2-Clause
URL:            https://github.com/imageio/imageio-ffmpeg
Source0:        https://github.com/imageio/imageio-ffmpeg/archive/refs/tags/v0.8.2.tar.gz#/imageio-ffmpeg-0.8.2.tar.gz

BuildRequires:  pyproject-rpm-macros
BuildRequires:  python3-devel
BuildRequires:  python3-pip
BuildRequires:  python3-setuptools

Requires:       ffmpeg-free



%description
FFMPEG wrapper for Python. Uses the system ffmpeg binary rather than the platform-specific binary that upstream normally bundles into its wheels.

Maintainer info:

Source repository: https://github.com/nett00n/hyprland-copr

COPR repository:   https://copr.fedorainfracloud.org/coprs/nett00n/hyprland/

Package info:
Tag:               v0.8.2
Commit:            06bfcb1c45363066dea2c02ab0dda2999642d5a3

%prep
%autosetup -p1

%build
%pyproject_wheel

%install
%pyproject_install
%pyproject_save_files -L -a imageio_ffmpeg

%files -f %{pyproject_files}
%doc README.md
%license LICENSE

%changelog
* Thu Nov 26 2026 nett00n <copr@nett00n.org> - 0.8.2-1

- bump patch
