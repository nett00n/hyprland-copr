"""Unit tests for scripts/lib/log_analysis.py"""

import sys

import pytest
from pathlib import Path
from unittest.mock import patch, Mock

sys.path.insert(0, str(Path(__file__).parent.parent / "scripts"))

from lib.log_analysis import (
    likely_cause,
    analyze_srpm_log,
    analyze_mock_log,
    analyze_mock_build_log,
    analyze_mock_root_log,
    analyze_copr_log,
    analyze_copr_chroot_summary,
    analyze_copr_chroot_logs,
    suggest_providers,
    _dnf_whatprovides,
    _dnf_search,
    _print_stage_issues,
    report_srpm_failures,
    report_mock_failures,
    report_copr_failures,
    missing_files,
    unpackaged_files,
)


class TestAnalyzeSrpmLog:
    """Test SRPM stage log analysis."""

    def test_http_error_detection(self, tmp_path):
        """Detect HTTP download errors."""
        log_file = tmp_path / "10-srpm.log"
        log_file.write_text(
            "404 Client Error: Not Found for url: https://example.com/file.tar.gz\n"
        )
        issues = analyze_srpm_log(log_file)
        assert len(issues) == 1
        assert "HTTP 404" in issues[0][2]
        assert "https://example.com/file.tar.gz" in issues[0][2]

    def test_missing_source_file_detection(self, tmp_path):
        """Detect missing source file after failed download."""
        log_file = tmp_path / "10-srpm.log"
        log_file.write_text(
            "error: Bad file: /root/rpmbuild/SOURCES/mpvpaper-1.2.1.tar.gz: No such file or directory\n"
        )
        issues = analyze_srpm_log(log_file)
        assert len(issues) == 1
        assert "not downloaded" in issues[0][2]
        assert "mpvpaper-1.2.1.tar.gz" in issues[0][2]

    def test_multiple_http_errors(self, tmp_path):
        """Detect multiple HTTP errors in one log."""
        log_file = tmp_path / "10-srpm.log"
        log_file.write_text(
            "404 Client Error: Not Found for url: https://example.com/file1.tar.gz\n"
            "500 Client Error: Internal Server Error for url: https://example.com/file2.tar.gz\n"
        )
        issues = analyze_srpm_log(log_file)
        assert len(issues) == 2
        assert issues[0][2].startswith("HTTP 404")
        assert issues[1][2].startswith("HTTP 500")

    def test_nonexistent_log_file(self, tmp_path):
        """Nonexistent log file returns empty list."""
        log_file = tmp_path / "nonexistent.log"
        issues = analyze_srpm_log(log_file)
        assert issues == []

    def test_empty_log_file(self, tmp_path):
        """Empty log file returns empty list."""
        log_file = tmp_path / "10-srpm.log"
        log_file.write_text("")
        issues = analyze_srpm_log(log_file)
        assert issues == []

    def test_log_without_errors(self, tmp_path):
        """Log without errors returns empty list."""
        log_file = tmp_path / "10-srpm.log"
        log_file.write_text("$ spectool -g -R /work/packages/test/test.spec\n")
        issues = analyze_srpm_log(log_file)
        assert issues == []

    def test_missing_source_with_bz2(self, tmp_path):
        """Detect missing bz2 source file."""
        log_file = tmp_path / "10-srpm.log"
        log_file.write_text(
            "error: Bad file: /root/rpmbuild/SOURCES/archive-1.0.tar.bz2: No such file or directory\n"
        )
        issues = analyze_srpm_log(log_file)
        assert len(issues) == 1
        assert "archive-1.0.tar.bz2" in issues[0][2]

    def test_missing_source_with_xz(self, tmp_path):
        """Detect missing xz source file."""
        log_file = tmp_path / "10-srpm.log"
        log_file.write_text(
            "error: Bad file: /root/rpmbuild/SOURCES/archive-1.0.tar.xz: No such file or directory\n"
        )
        issues = analyze_srpm_log(log_file)
        assert len(issues) == 1
        assert "archive-1.0.tar.xz" in issues[0][2]

    def test_issue_tuple_structure(self, tmp_path):
        """Returned issue tuple has correct structure."""
        log_file = tmp_path / "10-srpm.log"
        log_file.write_text(
            "error: Bad file: /root/rpmbuild/SOURCES/test-1.0.tar.gz: No such file or directory\n"
        )
        issues = analyze_srpm_log(log_file)
        assert len(issues) == 1
        lineno, raw_line, msg, dep, method = issues[0]
        assert isinstance(lineno, int)
        assert isinstance(raw_line, str)
        assert isinstance(msg, str)
        assert isinstance(dep, str)
        assert isinstance(method, str)
        assert method == "http"  # HTTP-related errors use 'http' method

    def test_generic_error_detection(self, tmp_path):
        """Detect generic error: lines."""
        log_file = tmp_path / "10-srpm.log"
        log_file.write_text("error: Something went wrong: details here\n")
        issues = analyze_srpm_log(log_file)
        assert len(issues) == 1
        assert "SRPM error" in issues[0][2]
        assert "Something went wrong" in issues[0][2]

    def test_multiple_error_types(self, tmp_path):
        """Detect mix of different error types."""
        log_file = tmp_path / "10-srpm.log"
        log_file.write_text(
            "404 Client Error: Not Found for url: https://example.com/file.tar.gz\n"
            "error: Bad file: /root/rpmbuild/SOURCES/file.tar.gz: No such file or directory\n"
            "error: Permission denied: cannot read file\n"
        )
        issues = analyze_srpm_log(log_file)
        assert len(issues) == 3
        assert "HTTP 404" in issues[0][2]
        assert "not downloaded" in issues[1][2]
        assert "Permission denied" in issues[2][2]


class TestAnalyzeMockLog:
    """Test mock orchestration log analysis."""

    def test_missing_builddep_detection(self, tmp_path):
        """Detect missing build dependency."""
        log_file = tmp_path / "20-mock.log"
        log_file.write_text("No match for argument: sndio-libs-devel\n")
        issues = analyze_mock_log(log_file)
        assert len(issues) == 1
        assert "sndio-libs-devel" in issues[0][2]

    def test_package_conflict_detection(self, tmp_path):
        """Detect package conflicts."""
        log_file = tmp_path / "20-mock.log"
        log_file.write_text(
            "Problem: package pipewire-jack-audio-connection-kit-devel-1.4.10-1.fc43.x86_64 from updates conflicts with jack-audio-connection-kit-devel provided by jack-audio-connection-kit-devel-1.9.22-10.fc43.x86_64 from fedora\n"
        )
        issues = analyze_mock_log(log_file)
        assert len(issues) == 1
        assert "conflicts" in issues[0][2]

    def test_nonexistent_mock_log(self, tmp_path):
        """Nonexistent log file returns empty list."""
        log_file = tmp_path / "20-mock.log"
        issues = analyze_mock_log(log_file)
        assert issues == []


class TestAnalyzeMockBuildLog:
    """Test mock build log analysis."""

    def test_meson_dependency_error(self, tmp_path):
        """Detect meson missing dependency error."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            'meson.build:86:14: ERROR: Dependency "upower-glib" not found, tried pkgconfig\n'
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "upower-glib" in issues[0][2]
        assert "pkgconfig" in issues[0][2]

    def test_meson_library_error(self, tmp_path):
        """Detect meson missing library error."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "meson.build:98:20: ERROR: C++ shared or static library 'sndio' not found\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "sndio" in issues[0][2]

    def test_unexpanded_macro_error(self, tmp_path):
        """Detect unexpanded RPM macro."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text("+ %cmake\n")
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "unexpanded" in issues[0][2]
        assert "cmake" in issues[0][2]

    def test_missing_binary_error(self, tmp_path):
        """Detect missing binary error."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "/var/tmp/rpm-tmp.PsPh8C: line 47: /usr/bin/cmake: No such file or directory\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "/usr/bin/cmake" in issues[0][2]

    def test_generic_build_error(self, tmp_path):
        """Detect build phase exit status error."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "error: Bad exit status from /var/tmp/rpm-tmp.CA85tV (%build)\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "failed during build" in issues[0][2]
        assert "check previous lines" in issues[0][2]

    def test_nonexistent_mock_build_log(self, tmp_path):
        """Nonexistent log file returns empty list."""
        log_file = tmp_path / "21-mock-build.log"
        issues = analyze_mock_build_log(log_file)
        assert issues == []

    def test_fg_no_job_control_error(self, tmp_path):
        """Detect fg: no job control error from unexpanded macro."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "/var/tmp/rpm-tmp.fzFQ77: line 47: fg: no job control\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "unexpanded" in issues[0][2]
        assert "cmake" in issues[0][2]

    def test_bare_command_not_found(self, tmp_path):
        """Detect command not found error."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "/var/tmp/rpm-tmp.PsPh8C: line 47: cargo: command not found\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "cargo" in issues[0][2]
        assert "tool" in issues[0][4]

    def test_cmake_no_cmakelists(self, tmp_path):
        """Detect CMake error when CMakeLists.txt is missing."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            'CMake Error: The source directory "/builddir/build/src" does not appear to contain CMakeLists.txt\n'
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "wrong build_system" in issues[0][2]

    def test_meson_no_build_file(self, tmp_path):
        """Detect meson error when meson.build is missing from the extracted source tree."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "ERROR: Neither source directory '.' nor build directory "
            "'redhat-linux-build' contain a build file meson.build.\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "meson.build not found" in issues[0][2]

    def test_cmake_missing_pkgconfig(self, tmp_path):
        """Detect CMake missing package configuration error."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "CMake Error at CMakeLists.txt:128 (find_package):\n"
            '  Could not find a package configuration file provided by "glslang"\n'
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "glslang" in issues[0][2]
        assert issues[0][4] == "cmake"

    def test_cmake_pkg_check_modules(self, tmp_path):
        """Detect CMake missing pkgconfig packages."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "CMake Error at /usr/share/cmake/Modules/FindPkgConfig.cmake:1093 (message):\n"
            "  The following required packages were not found:\n"
            "   - lcms2\n"
            "   - libpng\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 2
        assert [i[3] for i in issues] == ["lcms2", "libpng"]
        assert all(i[4] == "pkgconfig" for i in issues)
        assert 'missing pkgconfig package: "lcms2"' in issues[0][2]

    def test_cmake_pkg_check_modules_strips_version_constraint(self, tmp_path):
        """#COPR-0029: `hyprtoolkit>=0.6.0` is reported as dep `hyprtoolkit`."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "CMake Error at /usr/share/cmake/Modules/FindPkgConfig.cmake:1093 (message):\n"
            "  The following required packages were not found:\n"
            "\n"
            "   - hyprtoolkit>=0.6.0\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert issues[0][3] == "hyprtoolkit"
        assert issues[0][2] == 'missing pkgconfig package: "hyprtoolkit"'

    @pytest.mark.parametrize("version_text", ["", " (found version \"1.2\")"])
    def test_cmake_builtin_find_module(self, tmp_path, version_text):
        log = tmp_path / "21-mock-build.log"
        log.write_text(
            "CMake Error at /usr/share/cmake/Modules/FindPackageHandleStandardArgs.cmake:290 (message):\n"
            f"  Could NOT find GIF (missing: GIF_LIBRARY GIF_INCLUDE_DIR){version_text}\n"
        )
        issues = analyze_mock_build_log(log)
        assert [(i[3], i[4]) for i in issues] == [("GIF", "cmake-find")]

    def test_cmake_optional_find_note_is_ignored(self, tmp_path):
        log = tmp_path / "21-mock-build.log"
        log.write_text("-- Could NOT find Doxygen (missing: DOXYGEN_EXECUTABLE)\n")
        assert analyze_mock_build_log(log) == []

    def test_cmake_find_package_by_name_is_cmake_method(self, tmp_path):
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            'CMake Error at CMakeLists.txt:130 (find_package):\n  By not providing "FindQt6.cmake" in CMAKE_MODULE_PATH\n'
        )
        issues = analyze_mock_build_log(log_file)
        assert issues[0][3] == "Qt6" and issues[0][4] == "cmake"

    def test_cmake_missing_source_file(self, tmp_path):
        """Detect CMake missing source file error."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "CMake Error at CMakeLists.txt:49 (add_library):\n"
            "  Cannot find source file:\n"
            "    cavacore.c\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "cavacore.c" in issues[0][2]

    def test_compiler_missing_header(self, tmp_path):
        """Detect compiler missing header error."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "/path/to/file.cpp:11:10: fatal error: hyprland/src/managers/HookSystemManager.hpp: No such file or directory\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "HookSystemManager.hpp" in issues[0][2]

    def test_compiler_missing_internal_header(self, tmp_path):
        """Detect internal/private header not found."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "/path/to/plugin.cpp:5:10: fatal error: hyprland/src/internal/InternalHeader.hpp: No such file or directory\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "plugin may be incompatible" in issues[0][2]

    def test_make_missing_tool(self, tmp_path):
        """Detect make tool not found error."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "make[1]: gcc: No such file or directory\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "gcc" in issues[0][2]

    def test_make_no_rule_to_make_target(self, tmp_path):
        """Detect make target with missing generated/source file dependency."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "gmake[2]: *** No rule to make target 'src/dbus/dbus_objectmanager.cpp', "
            "needed by 'src/dbus/dbusmenu/CMakeFiles/quickshell-dbusmenu_autogen_timestamp_deps'.  Stop.\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "src/dbus/dbus_objectmanager.cpp" in issues[0][2]
        assert "quickshell-dbusmenu_autogen_timestamp_deps" in issues[0][2]

    def test_cp_missing_file(self, tmp_path):
        """Detect cp missing file error."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "cp: cannot stat '/builddir/build/BUILD/test/README.md': No such file or directory\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "README.md" in issues[0][2]

    def test_meson_problem_error(self, tmp_path):
        """Detect meson problem encountered error."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "meson.build:78:3: ERROR: Problem encountered: iniparser library is required\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "iniparser library is required" in issues[0][2]

    def test_meson_wrap_fallback(self, tmp_path):
        """Detect meson wrap fallback missing dependency."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "Looking for a fallback subproject for the dependency libcava\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "libcava" in issues[0][2]
        assert "pkgconfig" in issues[0][4]

    def test_cmake_fetchcontent_no_git(self, tmp_path):
        """Detect CMake FetchContent falling back to git clone with no git/network."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "CMake Error at /usr/share/cmake/Modules/ExternalProject/shared_internal_commands.cmake:928 (message):\n"
            "  error: could not find git for clone of glaze\n"
        )
        issues = analyze_mock_build_log(log_file)
        matches = [i for i in issues if "FetchContent" in i[2]]
        assert len(matches) == 1
        assert "glaze" in matches[0][2]
        assert matches[0][3] == "glaze"
        assert matches[0][4] == "builddep"

    def test_cmake_fetchcontent_strips_populate_suffix(self, tmp_path):
        """CMake names the ExternalProject sub-target '<dep>-populate'; strip it."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "CMake Error at /usr/share/cmake/Modules/ExternalProject/shared_internal_commands.cmake:928 (message):\n"
            "  error: could not find git for clone of glaze-populate\n"
        )
        issues = analyze_mock_build_log(log_file)
        matches = [i for i in issues if "FetchContent" in i[2]]
        assert len(matches) == 1
        assert matches[0][3] == "glaze"

    def test_cmake_fetchcontent_captures_requested_version(self, tmp_path):
        """Message includes the version CMake tried to retrieve via FetchContent."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "-- glaze dependency not found, retrieving v7.2.0 with FetchContent\n"
            "CMake Error at /usr/share/cmake/Modules/ExternalProject/shared_internal_commands.cmake:928 (message):\n"
            "  error: could not find git for clone of glaze\n"
        )
        issues = analyze_mock_build_log(log_file)
        matches = [i for i in issues if "FetchContent" in i[2]]
        assert len(matches) == 1
        assert "v7.2.0" in matches[0][2]

    def test_cmake_fetchcontent_captures_call_site(self, tmp_path):
        """Message includes the CMakeLists.txt line that triggered FetchContent_MakeAvailable."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "CMake Error at /usr/share/cmake/Modules/ExternalProject/shared_internal_commands.cmake:928 (message):\n"
            "  error: could not find git for clone of glaze\n"
            "Call Stack (most recent call first):\n"
            "  /usr/share/cmake/Modules/FetchContent.cmake:1703 (_ep_add_download_command)\n"
            "  /usr/share/cmake/Modules/FetchContent.cmake:1620 (__FetchContent_populateDirect)\n"
            "  /usr/share/cmake/Modules/FetchContent.cmake:2158:EVAL:2 (__FetchContent_doPopulation)\n"
            "  /usr/share/cmake/Modules/FetchContent.cmake:2158 (cmake_language)\n"
            "  /usr/share/cmake/Modules/FetchContent.cmake:2399 (__FetchContent_Populate)\n"
            "  CMakeLists.txt:144 (FetchContent_MakeAvailable)\n"
        )
        issues = analyze_mock_build_log(log_file)
        matches = [i for i in issues if "FetchContent" in i[2]]
        assert len(matches) == 1
        assert "CMakeLists.txt:144" in matches[0][2]

    def test_unpackaged_files(self, tmp_path):
        """Detect unpackaged files error."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "error: Installed (but unpackaged) file(s) found:\n"
            "/usr/lib/libtest.so\n"
        )
        issues = analyze_mock_build_log(log_file)
        # Note: both line-by-line and multiline pass detect this (one for the error line, one for the block)
        assert any("unpackaged" in issue[2] for issue in issues)

    def test_cd_not_found(self, tmp_path):
        """Detect cd directory not found error."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "/var/tmp/rpm-tmp.XXX: line 5: cd: wrong-dir-name: No such file or directory\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "wrong-dir-name" in issues[0][2]

    def test_empty_debugfiles(self, tmp_path):
        """Detect empty debugsourcefiles error."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "error: Empty %files file /builddir/build/BUILD/test/debugsourcefiles.list\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "debugsourcefiles" in issues[0][2]

    def test_files_not_found(self, tmp_path):
        """Detect file not found in BUILDROOT error."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "error: File not found: /builddir/build/BUILD/test/BUILDROOT/usr/lib/test.so\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "/usr/lib/test.so" in issues[0][2]

    def test_cargo_network_error(self, tmp_path):
        """Detect cargo network error."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "error: failed to get `bitflags` as a dependency of package `cosmic-client-toolkit v0.2.0 (..)\n"
            "Caused by: [6] Could not resolve hostname (Could not resolve host: index.crates.io)\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "bitflags" in issues[0][2]

    def test_spec_file_macro(self, tmp_path):
        """Detect RPM macro not expanded in spec file."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            'error: File must begin with "/": %{_userunitdir}/app-graphical.slice\n'
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "_userunitdir" in issues[0][2]

    def test_cmake_missing_pkgconfig_by_name(self, tmp_path):
        """Detect CMake missing package by name."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "CMake Error at CMakeLists.txt:130 (find_package):\n"
            'By not providing "FindQt6.cmake" in CMAKE_MODULE_PATH\n'
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "Qt6" in issues[0][2]

    def test_multiple_cmake_packages_in_check_modules(self, tmp_path):
        """Detect multiple missing packages in cmake check modules."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "CMake Error at /usr/share/cmake/Modules/FindPkgConfig.cmake:1093 (message):\n"
            "  The following required packages were not found:\n"
            "   - lcms2\n"
            "   - libpng\n"
            "   - zlib\n"
        )
        issues = analyze_mock_build_log(log_file)
        # #COPR-0029: one issue per missing package
        assert [i[3] for i in issues] == ["lcms2", "libpng", "zlib"]

    def test_unpackaged_files_multiline_block(self, tmp_path):
        """Detect unpackaged files with multi-line block parsing."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "error: Installed (but unpackaged) file(s) found:\n"
            "/usr/lib/libtest.so\n"
            "/usr/lib/libtest.so.1\n"
            "/usr/include/test.h\n"
            "/usr/lib/pkgconfig/test.pc\n"
            "Child return code was: 1\n"
        )
        issues = analyze_mock_build_log(log_file)
        # Both line-by-line and multiline block matches occur
        assert len(issues) >= 1
        # Check that the multiline block with categorization exists
        multiline_issue = [i for i in issues if "devel.files" in i[2]]
        assert len(multiline_issue) == 1
        assert "libtest.so" in multiline_issue[0][2]
        assert "test.h" in multiline_issue[0][2]
        assert "test.pc" in multiline_issue[0][2]

    def test_unpackaged_files_ignores_debug_files(self, tmp_path):
        """Unpackaged files block ignores debug files."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "error: Installed (but unpackaged) file(s) found:\n"
            "/usr/lib/libtest.so\n"
            "/usr/lib/debug/libtest.so.debug\n"
            "Child return code was: 1\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) >= 1
        # The multiline block should detect and list the non-debug file
        multiline_blocks = [i for i in issues if "installed but unpackaged" in i[2]]
        assert len(multiline_blocks) > 0
        # Should ignore .debug files
        assert ".debug" not in str(multiline_blocks[0][2])

    def test_unpackaged_files_separate_devel_and_main(self, tmp_path):
        """Unpackaged files block separates devel from main files."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "error: Installed (but unpackaged) file(s) found:\n"
            "/usr/lib/libtest.so\n"
            "/usr/include/test.h\n"
            "/usr/lib/pkgconfig/test.pc\n"
            "Child return code was: 1\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) >= 1
        multiline_issue = [i for i in issues if "devel.files" in i[2]]
        assert len(multiline_issue) > 0
        msg = multiline_issue[0][2]
        # Should mention both devel.files and files
        assert "devel.files" in msg
        assert "files:" in msg

    def test_compiler_error_undeclared_identifier(self, tmp_path):
        """Detect compiler error for undeclared identifier."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "/path/to/file.cpp:123:45: error: 'MyClass' was not declared in this scope\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "undeclared identifier" in issues[0][2]
        assert "line 123" in issues[0][2]

    def test_compiler_error_struct_member(self, tmp_path):
        """Detect compiler error for missing struct member."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "/path/to/file.c:456:10: error: 'struct Point' has no member named 'x'\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "struct/class has no such member" in issues[0][2]
        assert "API mismatch" in issues[0][2]

    def test_compiler_error_type_mismatch(self, tmp_path):
        """Detect compiler error for type mismatch."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "/path/to/file.cpp:789:5: error: expected 'int' but got 'double'\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "type mismatch" in issues[0][2]
        assert "API change" in issues[0][2]

    def test_linker_undefined_reference(self, tmp_path):
        """Detect linker undefined reference error."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "/usr/bin/ld: /path/to/object.o: in function `main':\n"
            "(.text+0x123): undefined reference to `init_widget'\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "undefined reference" in issues[0][2]
        assert "init_widget" in issues[0][2]
        assert "missing library" in issues[0][2]

    def test_linker_undefined_symbol(self, tmp_path):
        """Detect linker undefined symbol error."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "/usr/bin/ld: undefined reference to `my_function'\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "undefined reference" in issues[0][2]
        assert "my_function" in issues[0][2]

    def test_linker_return_code_failure(self, tmp_path):
        """Detect linker exit code failure."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "/usr/bin/g++ obj1.o obj2.o -o app\n"
            "collect2: error: ld returned 1 exit status\n"
        )
        issues = analyze_mock_build_log(log_file)
        # Should detect the linker return code error
        linker_errors = [i for i in issues if "linker error" in i[2]]
        assert len(linker_errors) >= 1
        assert "linking failed" in linker_errors[0][2]

    def test_multiple_compiler_errors(self, tmp_path):
        """Detect multiple compiler errors in one log."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "/path/to/file.cpp:100:5: error: 'x' was not declared in this scope\n"
            "/path/to/file.cpp:200:10: error: expected 'int' but got 'char*'\n"
            "/path/to/file.cpp:300:15: error: 'MyFunc' has no member named 'value'\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 3
        assert all("compilation error" in i[2] for i in issues)

    def test_librpm_format_error(self, tmp_path):
        """Detect librpm format error for unknown tag."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "DEBUG util.py:461:  error: incorrect format: unknown tag: \"pkgid\"\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "librpm format error" in issues[0][2]
        assert "pkgid" in issues[0][2]

    def test_bad_exit_status_install_phase(self, tmp_path):
        """Detect RPM failure in %install phase."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "error: Bad exit status from /var/tmp/rpm-tmp.CA85tV (%install)\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "failed during installation" in issues[0][2]
        assert "check previous lines" in issues[0][2]

    def test_bad_exit_status_package_phase(self, tmp_path):
        """Detect RPM failure in %package phase."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "error: Bad exit status from /var/tmp/rpm-tmp.FGH123 (%package)\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "failed during packaging" in issues[0][2]

    def test_bad_exit_status_check_phase(self, tmp_path):
        """Detect RPM failure in %check phase."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "error: Bad exit status from /var/tmp/rpm-tmp.IJK456 (%check)\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "failed during test" in issues[0][2]

    def test_bad_exit_status_with_cmake_error_context(self, tmp_path):
        """Bad exit status includes error context extracted from previous lines."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "-- glaze dependency not found, retrieving v6.1.0\n"
            "CMake Error at /usr/share/cmake/Modules/ExternalProject/shared_internal_commands.cmake:928 (message):\n"
            "  error: could not find git for clone of glaze-populate\n"
            "-- Configuring incomplete, errors occurred!\n"
            "error: Bad exit status from /var/tmp/rpm-tmp.vmv3Hu (%build)\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) >= 1
        # Find the bad exit status issue
        bad_exit = [i for i in issues if "failed during" in i[2]]
        assert len(bad_exit) > 0
        # Should extract the actual error from previous lines
        assert "could not find git" in bad_exit[0][2]

    def test_bad_exit_status_with_generic_error_context(self, tmp_path):
        """Bad exit status includes generic error context."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "Processing some files...\n"
            "error: File not found: /some/path/file.so\n"
            "error: Bad exit status from /var/tmp/rpm-tmp.ABC123 (%install)\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) >= 1
        bad_exit = [i for i in issues if "failed during" in i[2]]
        assert len(bad_exit) > 0
        assert "File not found" in bad_exit[0][2]

    def test_bad_exit_status_with_compiler_error_context(self, tmp_path):
        """Bad exit status looks back far enough to find a compiler diagnostic.

        Regression: the lookback keyword list matched bare "error:" and
        "fatal error:" but not the mid-line "path:line:col: error: msg" shape
        gcc/g++ emit, so a %build failure caused purely by a compile error
        (no separate "gmake: ***" summary line close enough) fell through to
        the generic "check previous lines" message instead of naming the
        actual error.
        """
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "[ 43%] Building CXX object CMakeFiles/hyprland_lib.dir/src/helpers/MiscFunctions.cpp.o\n"
            "src/helpers/MiscFunctions.cpp:841:37: error: 'starts_with' is not a member of 'std::ranges'\n"
            "gmake[2]: *** [CMakeFiles/hyprland_lib.dir/build.make:2787: CMakeFiles/hyprland_lib.dir/src/helpers/MiscFunctions.cpp.o] Error 1\n"
            "gmake[1]: *** [CMakeFiles/Makefile2:1090: CMakeFiles/hyprland_lib.dir/all] Error 2\n"
            "gmake: *** [Makefile:169: all] Error 2\n"
            "error: Bad exit status from /var/tmp/rpm-tmp.kXTiCt (%build)\n"
        )
        issues = analyze_mock_build_log(log_file)
        bad_exit = [i for i in issues if "failed during build" in i[2]]
        assert len(bad_exit) == 1
        assert "'starts_with' is not a member of 'std::ranges'" in bad_exit[0][2]
        assert "check previous lines" not in bad_exit[0][2]

    def test_bad_exit_status_with_missing_tool_context(self, tmp_path):
        """Bad exit status includes missing tool context."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "Building project...\n"
            "/var/tmp/rpm-tmp.XYZ789: line 42: git: command not found\n"
            "+ exit 1\n"
            "error: Bad exit status from /var/tmp/rpm-tmp.XYZ789 (%build)\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) >= 1
        bad_exit = [i for i in issues if "failed during" in i[2]]
        assert len(bad_exit) > 0
        # Should capture the "not found" error
        assert "not found" in bad_exit[0][2].lower() or "command" in bad_exit[0][2].lower()

    def test_patch_hunk_failed_single_file(self, tmp_path):
        """Detect patch hunk failure for single file."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "+ /usr/lib/rpm/rpmuncompress /builddir/build/SOURCES/fix-build.patch\n"
            "+ /usr/bin/patch -p1 -s --fuzz=0 --no-backup-if-mismatch -f\n"
            "1 out of 1 hunk FAILED -- saving rejects to file src/config/ConfigManager.cpp.rej\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "patch" in issues[0][2].lower()
        assert "fix-build.patch" in issues[0][2]
        assert "ConfigManager.cpp" in issues[0][2]

    def test_patch_hunk_failed_multiple_files(self, tmp_path):
        """Detect patch hunk failures for multiple files."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "+ /usr/lib/rpm/rpmuncompress /builddir/build/SOURCES/rawhide-fix.patch\n"
            "+ /usr/bin/patch -p1 -s --fuzz=0 --no-backup-if-mismatch -f\n"
            "1 out of 1 hunk FAILED -- saving rejects to file src/config/ConfigManager.cpp.rej\n"
            "1 out of 1 hunk FAILED -- saving rejects to file src/finders/desktop/DesktopFinder.cpp.rej\n"
        )
        issues = analyze_mock_build_log(log_file)
        # Should detect both failures
        assert len(issues) >= 2
        assert any("ConfigManager.cpp" in i[2] for i in issues)
        assert any("DesktopFinder.cpp" in i[2] for i in issues)

    def test_patch_hunk_multiple_hunks_failed(self, tmp_path):
        """Detect patch with multiple hunks failed."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "+ /usr/lib/rpm/rpmuncompress /builddir/build/SOURCES/update.patch\n"
            "+ /usr/bin/patch -p1\n"
            "2 out of 3 hunks FAILED -- saving rejects to file file.c.rej\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) >= 1
        assert "file.c" in issues[0][2]

    def test_patch_hunk_failed_no_patch_name(self, tmp_path):
        """Detect patch failure even without finding patch filename."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "1 out of 1 hunk FAILED -- saving rejects to file some/path/file.cpp.rej\n"
        )
        issues = analyze_mock_build_log(log_file)
        assert len(issues) == 1
        assert "file.cpp" in issues[0][2]
        assert "incompatible" in issues[0][2]

    def test_bad_exit_status_prep_with_patch_failure(self, tmp_path):
        """Bad exit status in prep phase includes patch failure context."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "+ /usr/lib/rpm/rpmuncompress /builddir/build/SOURCES/exclude-plugins.patch\n"
            "+ /usr/bin/patch -p1 -s --fuzz=0 --no-backup-if-mismatch -f\n"
            "1 out of 1 hunk FAILED -- saving rejects to file CMakeLists.txt.rej\n"
            "error: Bad exit status from /var/tmp/rpm-tmp.QRjhnW (%prep)\n"
        )
        issues = analyze_mock_build_log(log_file)
        # Should have both the patch failure and the bad exit status issues
        assert len(issues) >= 2
        patch_issues = [i for i in issues if "patch failed to apply" in i[2]]
        assert len(patch_issues) > 0
        # Bad exit should reference the patch failure
        bad_exit = [i for i in issues if "failed during source preparation" in i[2]]
        assert len(bad_exit) > 0
        assert "patch failed" in bad_exit[0][2]

    def test_bad_exit_status_prep_with_no_file_to_patch(self, tmp_path):
        """Bad exit status in prep phase for 'No file to patch' error."""
        log_file = tmp_path / "21-mock-build.log"
        log_file.write_text(
            "+ /usr/lib/rpm/rpmuncompress /builddir/build/SOURCES/fix-build.patch\n"
            "+ /usr/bin/patch -p1 -s --fuzz=0 --no-backup-if-mismatch -f\n"
            "----- Patch 1 -----\n"
            "No file to patch.  Skipping patch.\n"
            "1 out of 1 hunk ignored\n"
            "error: Bad exit status from /var/tmp/rpm-tmp.FONkHT (%prep)\n"
        )
        issues = analyze_mock_build_log(log_file)
        # Should detect the "No file to patch" context
        bad_exit = [i for i in issues if "failed during source preparation" in i[2]]
        assert len(bad_exit) > 0
        assert "No file to patch" in bad_exit[0][2]


class TestSuggestProviders:
    """Test the suggest_providers function."""

    @patch("lib.log_analysis._dnf_whatprovides")
    def test_suggests_pkgconfig_method(self, mock_whatprovides):
        """Should call dnf whatprovides with pkgconfig() format."""
        mock_whatprovides.return_value = ["some-package"]
        result = suggest_providers("openssl", "pkgconfig")
        mock_whatprovides.assert_called_with("pkgconfig(openssl)")
        assert result == ["some-package"]

    @patch("lib.log_analysis._dnf_whatprovides")
    def test_suggests_cmake_method(self, mock_whatprovides):
        """#COPR-0029: CMake config packages are provided as cmake(X)."""
        mock_whatprovides.return_value = ["qt6-qtbase-devel"]
        result = suggest_providers("Qt6", "cmake")
        mock_whatprovides.assert_called_with("cmake(Qt6)")
        assert result == ["qt6-qtbase-devel"]

    @patch("lib.log_analysis._dnf_whatprovides")
    def test_suggests_cmake_method_falls_back_to_lowercase(self, mock_whatprovides):
        mock_whatprovides.side_effect = [[], ["glslang-devel"]]
        result = suggest_providers("Glslang", "cmake")
        assert [c.args[0] for c in mock_whatprovides.call_args_list] == [
            "cmake(Glslang)",
            "cmake(glslang)",
        ]
        assert result == ["glslang-devel"]

    @patch("lib.log_analysis._dnf_whatprovides")
    def test_suggests_library_method(self, mock_whatprovides):
        """Should call dnf whatprovides with lib*.so format."""
        mock_whatprovides.return_value = ["libssl-devel"]
        result = suggest_providers("ssl", "library")
        mock_whatprovides.assert_called_with("libssl.so*")
        assert result == ["libssl-devel"]

    @patch("lib.log_analysis._dnf_whatprovides")
    def test_suggests_builddep_method(self, mock_whatprovides):
        """Should try exact match first for builddep."""
        mock_whatprovides.return_value = ["missing-dep"]
        result = suggest_providers("missing-dep", "builddep")
        mock_whatprovides.assert_called_with("missing-dep")
        assert result == ["missing-dep"]

    @patch("lib.log_analysis._dnf_search")
    @patch("lib.log_analysis._dnf_whatprovides")
    def test_suggests_builddep_fallback_to_search(self, mock_whatprovides, mock_search):
        """Should fallback to search when exact match fails for builddep."""
        mock_whatprovides.return_value = []
        mock_search.return_value = ["similar-dep"]
        result = suggest_providers("missing-dep", "builddep")
        mock_search.assert_called_with("missing-dep")
        assert result == ["similar-dep"]

    @patch("lib.log_analysis._dnf_whatprovides")
    def test_suggests_rpm_macro_method(self, mock_whatprovides):
        """Should call dnf whatprovides with */macros format."""
        mock_whatprovides.return_value = ["cmake-rpm-macros"]
        result = suggest_providers("cmake", "rpm_macro")
        mock_whatprovides.assert_called_with("*/macros.cmake")
        assert result == ["cmake-rpm-macros"]

    @patch("lib.log_analysis._dnf_whatprovides")
    def test_suggests_binary_method(self, mock_whatprovides):
        """Should call dnf whatprovides with full path for binary."""
        mock_whatprovides.return_value = ["cmake"]
        result = suggest_providers("/usr/bin/cmake", "binary")
        mock_whatprovides.assert_called_with("/usr/bin/cmake")
        assert result == ["cmake"]

    @patch("lib.log_analysis._dnf_whatprovides")
    def test_suggests_tool_method(self, mock_whatprovides):
        """Should call dnf whatprovides with */bin format for tool."""
        mock_whatprovides.return_value = ["gcc"]
        result = suggest_providers("gcc", "tool")
        mock_whatprovides.assert_called_with("*/bin/gcc")
        assert result == ["gcc"]

    @patch("lib.log_analysis._dnf_search")
    def test_suggests_search_method(self, mock_search):
        """Should call dnf search for search method."""
        mock_search.return_value = ["iniparser-dev"]
        result = suggest_providers("iniparser", "search")
        mock_search.assert_called_with("iniparser")
        assert result == ["iniparser-dev"]

    def test_suggests_unknown_method_returns_empty(self):
        """Should return empty list for unknown method."""
        result = suggest_providers("anything", "unknown")
        assert result == []


class TestDnfWhatprovides:
    """Test the _dnf_whatprovides function."""

    @patch("subprocess.run")
    def test_whatprovides_returns_sorted_packages(self, mock_run):
        """Should return sorted unique package names."""
        mock_run.return_value = Mock(
            stdout="package1\npackage2\npackage1\npackage3\n",
            returncode=0,
        )
        result = _dnf_whatprovides("something")
        assert result == ["package1", "package2", "package3"]

    @patch("subprocess.run")
    def test_whatprovides_ends_qf_with_newline_and_passes_extra_args(self, mock_run):
        """#COPR-0029: dnf5 --qf adds no trailing newline, so several matches would
        be joined on one line without an explicit \\n; extra args (e.g.
        --releasever) are forwarded."""
        mock_run.return_value = Mock(stdout="a\nb\n", returncode=0)
        _dnf_whatprovides("pkgconfig(x)", extra_args=("--releasever=45",))
        cmd = mock_run.call_args.args[0]
        assert cmd[cmd.index("--qf") + 1] == "%{name}\\n"
        assert "--releasever=45" in cmd

    @patch("subprocess.run")
    def test_whatprovides_handles_exception(self, mock_run):
        """Should return empty list on exception."""
        mock_run.side_effect = Exception("Command failed")
        result = _dnf_whatprovides("something")
        assert result == []

    @patch("subprocess.run")
    def test_whatprovides_filters_empty_lines(self, mock_run):
        """Should filter out empty lines."""
        mock_run.return_value = Mock(
            stdout="package1\n\npackage2\n   \npackage3\n",
            returncode=0,
        )
        result = _dnf_whatprovides("something")
        assert result == ["package1", "package2", "package3"]


class TestDnfSearch:
    """Test the _dnf_search function."""

    @patch("subprocess.run")
    def test_search_strips_devel_suffix(self, mock_run):
        """Should strip -devel suffix from search."""
        mock_run.return_value = Mock(
            stdout="package\npackage-devel\n",
            returncode=0,
        )
        _dnf_search("package-devel")
        # Check that the call was made without -devel
        assert mock_run.called
        call_args = mock_run.call_args[0][0]
        # The pattern should be 'package*' not 'package-devel*'
        # call_args is the command list like ["dnf", "repoquery", "package*", ...]
        assert any("package*" in str(arg) for arg in call_args)

    @patch("subprocess.run")
    def test_search_strips_libs_suffix(self, mock_run):
        """Should strip -libs suffix from search."""
        mock_run.return_value = Mock(
            stdout="package\n",
            returncode=0,
        )
        _dnf_search("package-libs")
        assert mock_run.called

    @patch("subprocess.run")
    def test_search_handles_exception(self, mock_run):
        """Should return empty list on exception."""
        mock_run.side_effect = Exception("Command failed")
        result = _dnf_search("something")
        assert result == []


class TestPrintStageIssues:
    """Test the _print_stage_issues function."""

    def test_prints_nothing_for_empty_issues(self, capsys):
        """Should not print anything when there are no issues."""
        first = [True]
        _print_stage_issues("test", "pkg", Path("/tmp/test.log"), [], first)
        captured = capsys.readouterr()
        assert captured.out == ""
        assert first == [True]

    def test_prints_header_on_first_issue(self, capsys):
        """Should print header on first issue."""
        first = [True]
        issues = [(1, "error line", "error message", "dep", "method")]
        _print_stage_issues("test", "pkg", Path("/tmp/test.log"), issues, first)
        captured = capsys.readouterr()
        assert "Post-build analysis:" in captured.out
        assert first == [False]

    def test_prints_issue_details(self, capsys):
        """Should print issue details."""
        first = [True]
        issues = [(1, "error line", "error message", "dep", "method")]
        _print_stage_issues("test", "pkg", Path("/tmp/test.log"), issues, first)
        captured = capsys.readouterr()
        assert "error message" in captured.out
        assert "/tmp/test.log:1:" in captured.out
        assert "error line" in captured.out

    @patch("lib.log_analysis.suggest_providers")
    def test_prints_suggested_packages(self, mock_suggest, capsys):
        """Should print suggested packages when available."""
        mock_suggest.return_value = ["suggested-pkg"]
        first = [True]
        issues = [(1, "error line", "error message", "dep", "method")]
        _print_stage_issues("test", "pkg", Path("/tmp/test.log"), issues, first)
        captured = capsys.readouterr()
        assert "suggested-pkg" in captured.out

    def test_does_not_reprint_header_for_multiple_issues(self, capsys):
        """Should not reprint header for multiple issues."""
        first = [True]
        issues = [
            (1, "error 1", "msg 1", "dep1", "method1"),
            (2, "error 2", "msg 2", "dep2", "method2"),
        ]
        _print_stage_issues("test", "pkg", Path("/tmp/test.log"), issues, first)
        captured = capsys.readouterr()
        # Header should appear once
        assert captured.out.count("Post-build analysis:") == 1


class TestAnalyzeMockRootLog:
    """Test analyze_mock_root_log (-21-mock-root.log)."""

    def test_nonexistent_log_file(self, tmp_path):
        issues = analyze_mock_root_log(tmp_path / "missing.log")
        assert issues == []

    def test_disk_space_transaction_failure(self, tmp_path):
        log_file = tmp_path / "21-mock-root.log"
        log_file.write_text(
            "DEBUG util.py:461:  Transaction failed: Rpm transaction failed.\n"
            "DEBUG util.py:461:  - installing package hyprland-0.56.2-7.fc44.x86_64 "
            "needs 142MB more space on the / filesystem\n"
        )
        issues = analyze_mock_root_log(log_file)
        assert len(issues) == 1
        assert "insufficient disk space" in issues[0][2]
        assert "hyprland-0.56.2-7.fc44.x86_64 needs 142MB on the /" in issues[0][2]

    def test_local_repo_unsatisfiable_dependency(self, tmp_path):
        log_file = tmp_path / "21-mock-root.log"
        log_file.write_text(
            "DEBUG util.py:461:  Failed to resolve the transaction:\n"
            'DEBUG util.py:461:  Package "pkgconf-pkg-config-2.5.1-1.fc44.x86_64" is '
            "already installed.\n"
            "DEBUG util.py:461:  Problem: package aquamarine-devel-0.14.0-10.fc43.x86_64 "
            "from _work_localrepo requires aquamarine = 0.14.0-10.fc43, but none of the "
            "providers can be installed\n"
            "DEBUG util.py:461:    - conflicting requests\n"
            "DEBUG util.py:461:    - nothing provides libdisplay-info.so.2()(64bit) needed "
            "by aquamarine-0.14.0-10.fc43.x86_64 from _work_localrepo\n"
        )
        issues = analyze_mock_root_log(log_file)
        assert len(issues) == 1
        lineno, raw_line, msg, dep, method = issues[0]
        assert lineno == 1
        assert "aquamarine-devel-0.14.0-10.fc43.x86_64" in msg
        assert "requires aquamarine = 0.14.0-10.fc43" in msg
        assert "nothing provides libdisplay-info.so.2()(64bit)" in msg
        assert "local-repo build of aquamarine is stale" in msg
        assert "make stage-mock PACKAGE=aquamarine FEDORA_VERSION=<ver>" in msg
        assert "make clean-mock-cache" in msg
        assert "make clean-localrepo" in msg

    def test_upstream_repo_unsatisfiable_dependency_no_localrepo_hint(self, tmp_path):
        log_file = tmp_path / "21-mock-root.log"
        log_file.write_text(
            "DEBUG util.py:461:  Failed to resolve the transaction:\n"
            "DEBUG util.py:461:  Problem: package foo-1.0-1.fc44.x86_64 from fedora "
            "requires bar >= 2.0, but none of the providers can be installed\n"
            "DEBUG util.py:461:    - nothing provides libbar.so.2()(64bit) needed by "
            "bar-1.0-1.fc44.x86_64 from fedora\n"
        )
        issues = analyze_mock_root_log(log_file)
        assert len(issues) == 1
        assert "make clean-mock-cache" not in issues[0][2]

    def test_log_without_errors(self, tmp_path):
        log_file = tmp_path / "21-mock-root.log"
        log_file.write_text("DEBUG util.py:461:  Repositories loaded.\n")
        issues = analyze_mock_root_log(log_file)
        assert issues == []


class TestAnalyzeCoprLog:
    """Test analyze_copr_log (-30-copr.log)."""

    def test_synchronous_build_failure_detected(self, tmp_path):
        """Real-world fixture: synchronous copr-cli watched the build to failure."""
        log_file = tmp_path / "30-copr.log"
        log_file.write_text(
            "$ copr-cli build nett00n/hyprland '/root/rpmbuild/SRPMS/hyprland-git.src.rpm'\n"
            "Uploading package /root/rpmbuild/SRPMS/hyprland-git.src.rpm\n"
            "Build was added to hyprland:\n"
            "  https://copr.fedorainfracloud.org/coprs/build/10798066\n"
            "Created builds: 10798066\n"
            "Watching build(s): (this may be safely interrupted)\n"
            "  13:11:13 Build 10798066: failed\n"
            "\n"
            "Build error: Build(s) 10798066 failed.\n"
            "[exit: 4]\n"
        )
        issues = analyze_copr_log(log_file)
        assert len(issues) == 1
        lineno, raw_line, msg, dep, method = issues[0]
        assert dep == "10798066"
        assert "10798066" in msg
        assert "copr.fedorainfracloud.org/coprs/build/10798066" in msg

    def test_clean_submission_no_issues(self, tmp_path):
        """Async submission log (no failure watched) reports nothing."""
        log_file = tmp_path / "30-copr.log"
        log_file.write_text(
            "$ copr-cli build --nowait nett00n/hyprland '/root/rpmbuild/SRPMS/pkg.src.rpm'\n"
            "Uploading package /root/rpmbuild/SRPMS/pkg.src.rpm\n"
            "Build was added to hyprland:\n"
            "  https://copr.fedorainfracloud.org/coprs/build/123\n"
            "Created builds: 123\n"
            "[exit: 0]\n"
        )
        assert analyze_copr_log(log_file) == []

    def test_nonexistent_log_file(self, tmp_path):
        """Nonexistent log file returns empty list."""
        assert analyze_copr_log(tmp_path / "nonexistent.log") == []


class TestAnalyzeCoprChrootSummary:
    """Test analyze_copr_chroot_summary (-30-copr-chroots.log)."""

    def test_mixed_results_flagged(self, tmp_path):
        """Some chroots failed, others succeeded -- the actionable case."""
        log_file = tmp_path / "30-copr-chroots.log"
        log_file.write_text(
            "fedora-44-x86_64 succeeded https://download.example.com/f44x86/\n"
            "fedora-44-aarch64 succeeded https://download.example.com/f44aarch/\n"
            "fedora-rawhide-x86_64 succeeded https://download.example.com/rawx86/\n"
            "fedora-rawhide-aarch64 succeeded https://download.example.com/rawaarch/\n"
            "fedora-43-x86_64 failed https://download.example.com/f43x86/\n"
            "fedora-43-aarch64 failed https://download.example.com/f43aarch/\n"
        )
        issues = analyze_copr_chroot_summary(log_file)
        assert len(issues) == 1
        msg = issues[0][2]
        assert "fedora-43-x86_64" in msg
        assert "fedora-43-aarch64" in msg
        assert "4 succeeded" in msg
        assert "os_overrides" in msg

    def test_all_failed_no_mismatch_note(self, tmp_path):
        """Every chroot failed -- nothing chroot-specific to call out."""
        log_file = tmp_path / "30-copr-chroots.log"
        log_file.write_text(
            "fedora-44-x86_64 failed https://download.example.com/f44/\n"
            "fedora-43-x86_64 failed https://download.example.com/f43/\n"
        )
        assert analyze_copr_chroot_summary(log_file) == []

    def test_all_succeeded_no_issues(self, tmp_path):
        """Every chroot succeeded -- nothing to report."""
        log_file = tmp_path / "30-copr-chroots.log"
        log_file.write_text(
            "fedora-44-x86_64 succeeded https://download.example.com/f44/\n"
        )
        assert analyze_copr_chroot_summary(log_file) == []

    def test_nonexistent_log_file(self, tmp_path):
        """Nonexistent log file (no failure was ever fetched) returns empty list."""
        assert analyze_copr_chroot_summary(tmp_path / "nonexistent.log") == []


class TestAnalyzeCoprChrootLogs:
    """Test analyze_copr_chroot_logs (31-copr-<chroot>.log, per package dir)."""

    def test_reuses_mock_build_analyzer_per_chroot(self, tmp_path):
        """Each 31-copr-<chroot>.log is parsed by analyze_mock_build_log."""
        pkg_dir = tmp_path / "Hyprland-git"
        pkg_dir.mkdir()
        (pkg_dir / "31-copr-fedora-43-x86_64.log").write_text(
            "src/helpers/MiscFunctions.cpp:841:37: error: 'starts_with' is not a member of 'std::ranges'\n"
            "error: Bad exit status from /var/tmp/rpm-tmp.kXTiCt (%build)\n"
        )
        (pkg_dir / "31-copr-fedora-44-x86_64.log").write_text("")  # succeeded, no issues

        results = analyze_copr_chroot_logs(pkg_dir)

        assert list(results.keys()) == ["fedora-43-x86_64"]
        assert any("starts_with" in msg for _, _, msg, _, _ in results["fedora-43-x86_64"])

    def test_no_chroot_logs_returns_empty(self, tmp_path):
        """Package dir with no 31-copr-*.log files (nothing fetched)."""
        pkg_dir = tmp_path / "pkg"
        pkg_dir.mkdir()
        assert analyze_copr_chroot_logs(pkg_dir) == {}

    def test_nonexistent_dir_returns_empty(self, tmp_path):
        """Package log dir doesn't exist at all."""
        assert analyze_copr_chroot_logs(tmp_path / "nonexistent") == {}


class TestReportFailures:
    """Test report_srpm_failures and report_mock_failures functions."""

    @staticmethod
    def _logs(tmp_path, filenames, content="No match for argument: sndio-devel\n"):
        log_dir = tmp_path / "logs"
        for pkg in ("pkg1", "pkg2"):
            (log_dir / pkg).mkdir(parents=True)
            for name in filenames:
                (log_dir / pkg / name).write_text(content)
        return {"pkg1": {}, "pkg2": {}}, log_dir

    def test_report_srpm_failures_iterates_packages(self, tmp_path, capsys):
        """Should report every package's SRPM log, not just the first."""
        packages, log_dir = self._logs(
            tmp_path,
            ["10-srpm.log"],
            "404 Client Error: Not Found for url: https://example.com/file.tar.gz\n",
        )

        report_srpm_failures(packages, log_dir)

        out = capsys.readouterr().out
        assert "[srpm] pkg1:" in out
        assert "[srpm] pkg2:" in out

    def test_report_mock_failures_iterates_packages(self, tmp_path, capsys):
        """Should report every package's mock log, not just the first."""
        packages, log_dir = self._logs(tmp_path, ["20-mock.log", "21-mock-build.log"])

        report_mock_failures(packages, log_dir)

        out = capsys.readouterr().out
        assert "[mock/builddep] pkg1:" in out
        assert "[mock/builddep] pkg2:" in out

    def test_report_copr_failures_iterates_packages(self, tmp_path, capsys):
        """Should report every package's copr log, not just the first."""
        packages, log_dir = self._logs(
            tmp_path, ["30-copr.log"], "Build error: Build(s) 1 failed.\n[exit: 4]\n"
        )

        report_copr_failures(packages, log_dir)

        out = capsys.readouterr().out
        assert "pkg1" in out
        assert "pkg2" in out

    def test_report_copr_failures_prints_chroot_mismatch_before_build_detail(
        self, tmp_path, capsys
    ):
        """The chroot summary note should appear before per-chroot compile errors."""
        packages = {"Hyprland-git": {}}
        log_dir = tmp_path / "logs"
        pkg_dir = log_dir / "Hyprland-git"
        pkg_dir.mkdir(parents=True)
        (pkg_dir / "30-copr.log").write_text(
            "Build error: Build(s) 10798066 failed.\n[exit: 4]\n"
        )
        (pkg_dir / "30-copr-chroots.log").write_text(
            "fedora-44-x86_64 succeeded https://download.example.com/f44/\n"
            "fedora-43-x86_64 failed https://download.example.com/f43/\n"
        )
        (pkg_dir / "31-copr-fedora-43-x86_64.log").write_text(
            "src/helpers/MiscFunctions.cpp:841:37: error: 'starts_with' is not a member of 'std::ranges'\n"
            "error: Bad exit status from /var/tmp/rpm-tmp.kXTiCt (%build)\n"
        )

        report_copr_failures(packages, log_dir)

        out = capsys.readouterr().out
        assert "failed on fedora-43-x86_64 only" in out
        assert "starts_with" in out
        assert out.index("failed on fedora-43-x86_64 only") < out.index("starts_with")

    def test_report_mock_failures_includes_version_when_given(self, tmp_path, capsys):
        """The [stage] pkg header includes the version when a versions map is passed."""
        packages = {"pkg1": {}}
        log_dir = tmp_path / "logs"
        pkg_dir = log_dir / "pkg1"
        pkg_dir.mkdir(parents=True)
        (pkg_dir / "20-mock.log").write_text("No match for argument: sndio-devel\n")
        (pkg_dir / "21-mock-build.log").write_text("")

        report_mock_failures(packages, log_dir, {"pkg1": "1.0.0-1.fc43"})

        out = capsys.readouterr().out
        assert "pkg1 1.0.0-1.fc43" in out

    def test_report_failures_without_versions_keeps_current_header(self, tmp_path, capsys):
        """The existing two-argument call form still renders a bare package name."""
        packages = {"pkg1": {}}
        log_dir = tmp_path / "logs"
        pkg_dir = log_dir / "pkg1"
        pkg_dir.mkdir(parents=True)
        (pkg_dir / "20-mock.log").write_text("No match for argument: sndio-devel\n")
        (pkg_dir / "21-mock-build.log").write_text("")

        report_mock_failures(packages, log_dir)

        out = capsys.readouterr().out
        assert "[mock/builddep] pkg1:" in out


BUILDROOT = "/builddir/build/BUILD/hyprland-0.57.0-build/BUILDROOT"
NOT_FOUND_LOG = f"""\
Processing files: hyprland-0.57.0-2.fc45.x86_64
error: File not found: {BUILDROOT}/usr/share/bash-completion/completions/hyprctl
error: File not found by glob: {BUILDROOT}/usr/share/wayland-sessions/hyprland*.desktop
error: Directory not found: {BUILDROOT}/usr/share/hypr
RPM build errors:
    File not found: {BUILDROOT}/usr/share/bash-completion/completions/hyprctl
Child return code was: 1
"""
UNPACKAGED_LOG = """\
error: Installed (but unpackaged) file(s) found:
   /usr/lib64/systemd/user/hyprland-session.target
   /usr/include/hyprland/api.h
   /usr/lib/debug/usr/bin/hyprctl-0.57.0.debug
   /usr/bin/foo.debug
RPM build errors:
    Installed (but unpackaged) file(s) found:
   /usr/lib64/systemd/user/hyprland-session.target
   /usr/include/hyprland/api.h
Child return code was: 1
"""


class TestFileListLogHelpers:
    """#COPR-0029: plain path lists for the file-list autoheal."""

    def test_glob_not_found_is_an_issue_too(self, tmp_path):
        log = tmp_path / "21-mock-build.log"
        log.write_text(NOT_FOUND_LOG)
        paths = [i[3] for i in analyze_mock_build_log(log)]
        assert "/usr/share/wayland-sessions/hyprland*.desktop" in paths

    def test_missing_files(self, tmp_path):
        log = tmp_path / "21-mock-build.log"
        log.write_text(NOT_FOUND_LOG)
        assert missing_files(log) == [
            "/usr/share/bash-completion/completions/hyprctl",
            "/usr/share/wayland-sessions/hyprland*.desktop",
            "/usr/share/hypr",
        ]

    def test_missing_files_without_log(self, tmp_path):
        assert missing_files(tmp_path / "nope.log") == []

    def test_unpackaged_files_every_path_debug_skipped_deduplicated(self, tmp_path):
        log = tmp_path / "21-mock-build.log"
        log.write_text(UNPACKAGED_LOG)
        assert unpackaged_files(log) == [
            "/usr/lib64/systemd/user/hyprland-session.target",
            "/usr/include/hyprland/api.h",
        ]

    def test_unpackaged_files_without_block(self, tmp_path):
        log = tmp_path / "21-mock-build.log"
        log.write_text("nothing to see\n")
        assert unpackaged_files(log) == []


class TestLikelyCause:
    """#COPR-0009 / #COPR-0028: one human hint from analyzer messages + stage reason."""

    @pytest.mark.parametrize(
        "msg",
        [
            'missing CMake module package: "GIF"',
            'missing pkgconfig package: "libfoo"',
            'missing CMake package: "glslang"',
            'missing dependency: "upower-glib" (tried pkgconfig)',
        ],
    )
    def test_missing_dependency_names_it(self, msg):
        hint = likely_cause([msg], "hash-mismatch")
        assert hint.startswith("missing BuildRequires for ")
        assert "build_requires" in hint

    def test_missing_dependency_is_named(self):
        assert "GIF" in likely_cause(['missing CMake module package: "GIF"'], "")

    def test_compile_error_in_dep_forced_build_names_every_dep(self):
        hint = likely_cause(
            ["compilation error (line 405): Cannot ignore error here"],
            "forced (dep rebuilt: hare-ev, hare-wayland)",
        )
        assert "API change" in hint and "hare-ev" in hint and "hare-wayland" in hint

    def test_forced_reason_stage_suffix_is_stripped(self):
        hint = likely_cause(
            ["compilation error (line 1): x"], "forced (dep rebuilt: hare-ev [srpm])"
        )
        assert "hare-ev" in hint and "[srpm]" not in hint

    def test_compile_error_without_dep_force_has_no_hint(self):
        assert likely_cause(["compilation error (line 1): x"], "version bump") == ""

    def test_failed_during_build_with_compiler_error_counts(self):
        hint = likely_cause(
            ["failed during build (%build) — main.ha:433:28: error: Cannot ignore error here"],
            "forced (dep rebuilt: hare-ev)",
        )
        assert "hare-ev" in hint

    def test_declared_file_not_produced(self):
        hint = likely_cause(
            ['file declared in packages.yaml but not found after build: "/usr/bin/x" — ...'],
            "",
        )
        assert "files:" in hint

    def test_unrecognised_has_no_hint(self):
        assert likely_cause(["something odd"], "") == ""
        assert likely_cause([], "") == ""
