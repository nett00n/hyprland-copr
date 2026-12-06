%global upstream_commit_subject Fixing indents and removing trailing whitespace. modified:   src/bin/dwarfdump/print_rnglists.c modified:   src/lib/libdwarf/dwarf_elf_load_headers.c modified:   src/lib/libdwarf/dwarf_elf_rel_detector.c modified:   src/lib/libdwarf/dwarf_error.c modified:   src/lib/libdwarf/dwarf_error.h modified:   src/lib/libdwarf/dwarf_init_finish.c modified:   src/lib/libdwarf/dwarf_macro5.c modified:   src/lib/libdwarf/dwarf_util.c modified:   src/lib/libdwarf/dwarf_xu_index.c
%global upstream_commits 5526

Name:           libdwarf-code
Version:        2.3.4
Release:        1%{?dist}
Summary:        Library to access DWARF debugging information
License:        LGPL 2.1
URL:            https://github.com/davea42/libdwarf-code
Source0:        https://github.com/davea42/libdwarf-code/archive/refs/tags/v2.3.4.tar.gz#/libdwarf-code-2.3.4.tar.gz

BuildRequires:  cmake
BuildRequires:  gcc-c++
BuildRequires:  ninja-build




%description
Libdwarf has been focused for years on both providing access to DWARF2 through DWARF5 data in a portable way while also detecting and reporting if the DWARF is corrupted and avoiding run-time crashes or memory leakage regardless how corrupted the DWARF being read may be. The intent is to provide ABI independent access to DWARF data and ensure that data returned by the library is meaningful.

When the DWARF6 standard is released by the DWARF committee support will be added (as soon as reasonably possible) to libdwarf for all changes/additions while continuing to support previous versions.

Libdwarf reads files from disk, it does not read running programs or running shared objects.

Maintainer info:

Source repository: https://github.com/nett00n/hyprland-copr

COPR repository:   https://copr.fedorainfracloud.org/coprs/nett00n/hyprland/

Package info:
Tag:               v2.3.4
Commit:            9fe92456533379acb87f11ce6fe00ff9f7bfbe18

%prep
%autosetup -p1

%build
%cmake -DBUILD_SHARED=ON -DBUILD_NON_SHARED=OFF
%cmake_build
cmake -B build-static -DBUILD_SHARED=OFF -DBUILD_NON_SHARED=ON -DPIC_ALWAYS=ON -DCMAKE_POSITION_INDEPENDENT_CODE=ON -DBUILD_DWARFDUMP=OFF -DCMAKE_BUILD_TYPE=RelWithDebInfo
cmake --build build-static --parallel %{_smp_build_ncpus}

%install
%cmake_install
install -m 644 build-static/src/lib/libdwarf/libdwarf.a %{buildroot}%{_libdir}/

%files
%doc README.md
%{_bindir}/dwarfdump
%{_datadir}/dwarfdump/dwarfdump.conf
%{_libdir}/libdwarf.so.*
%{_mandir}/man1/dwarfdump.1.gz

%package devel
Summary:        Development files for Library to access DWARF debugging information
Requires:       %{name} = %{version}-%{release}

%description devel
Development files for libdwarf-code.

%files devel
%{_includedir}/dwarf.h
%{_includedir}/libdwarf.h
%{_libdir}/cmake/libdwarf/Findzstd.cmake
%{_libdir}/cmake/libdwarf/libdwarf-targets-noconfig.cmake
%{_libdir}/cmake/libdwarf/libdwarf-targets.cmake
%{_libdir}/cmake/libdwarf/libdwarfConfig.cmake
%{_libdir}/cmake/libdwarf/libdwarfConfigVersion.cmake
%{_libdir}/libdwarf.a
%{_libdir}/libdwarf.so
%{_libdir}/pkgconfig/libdwarf.pc

%changelog
* Fri Dec 04 2026 nett00n <copr@nett00n.org> - 2.3.4-1

- Release=2.3.4
- -----BEGIN PGP SIGNATURE-----
- iQJKBAABCgA0FiEENP8JYcUMx44Ucot6i1vmhXJeCPEFAmsTUsYWHGRhdmVhNDJA
- bGludXhtYWlsLm9yZwAKCRCLW+aFcl4I8Q8bD/9KdBQ9PyFZ5DYdN5lapn3yz3Y/
- JTKpLb3dz/tx6krFzFsHs46EcYN/tWqRlS+Cfc3G5+mpz5IKn6vVYcak/1k+1YaL
- V4QdxD0oDmgZjbwaTBJXKkTOC3vlRLdgqzeh3CcCSwk8d+7NLH/M/2yYPOCwja+n
- CS2dQLfkZyjAE4m8ReajQr2eYwcVu9rZmmcmM17ZnSYO4Q01mtv1Xoz5lsjr5liM
- 14AIIxE3jmPhDvTqoII4QfapKTsbnYrDeWDjETKff4Wh8Xl3+bMijhtZ0n0YnGZr
- uqQ9QjU8+bJeqFOJJZ6GWDXP7mDgcqSHxzHS4eslTduvaUO3Cdb6GJtPBXsVAY4J
- 1XaR33Rvk//2rmuIxeFT9dCVbkdYMx6gUFIsLBaUurGm4VW+AM9r133AOcIy3n99
- W6eWPQUmFtaK+qhtfOLyOYndGtTSIRJiDemzxZtDj01FAXG0JG59Jz+CVU5hA9cW
- U4HcJCYXnjIgmSTu9sFJYZNha7er33Brskv2Ddn7kz/rEcybEJFSEF6w6pawJT5k
- S84bWR16GEFWypu9hP+12nsTSbVoeBqgUM+vIAcp3Ox9yOgezr7oTqod3uYLNmPg
- SBzAGQ2N/wx3y+xCtJx4TYjCzvc84wkrNq1rZk8u7yQv12mb8KckYQ7oxdAljFnn
- GbSFqr1XFiVBwww5sA==
- =Q2iF
- -----END PGP SIGNATURE-----
