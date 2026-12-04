# Changelog

All notable changes to this FreeCAD RPM packaging project. Format loosely follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

RPM versions are `Epoch:Version-Release%{?dist}` → `1:26.3-<release>.fc4x`.
The `@VERSION@`/`@RELEASE@` tokens in `freecad.spec` are substituted at build time
(`@RELEASE@` currently `2`).

## [Unreleased]

### Changed
- README: restore original official ko-fi button `ko-fi.com/img/githubbutton_sm.svg`
  (as in OrcaSlicer-rpm / ElegooSlicer-rpm).
- GitHub Actions `paths-ignore`: README-only and CHANGELOG-only changes no
  longer trigger a build (`README.md`, `CHANGELOG.md`, `.copr/**`).
- Release notes: publish once via a single `release` job (`needs: build`),
  `generate_release_notes: true`, `append_body: false`, no per-matrix
  duplication of `**Full Changelog**`.

## [1:26.3-2] - 2026-12-04

### Changed
- **zipios++: system on Fedora >= 45, bundled on Fedora 44.** Fedora 44
  `zipios++-devel` ships no `zipios++/backbuffer.h`; FreeCAD 26.3
  `ZipHeader.cpp` needs it. `%if 0%{?fedora} >= 45`:
  `FREECAD_USE_EXTERNAL_ZIPIOS=1` + `BuildRequires: zipios++-devel` +
  strip bundled `src/3rdParty/zipios++` on F45; `=0` + keep bundled +
  `Provides: bundled(zipios++)` on F44. (User-approved fallback.)

- **Increment Release to `2`** (`Release: @RELEASE@%{?dist}`, `@RELEASE@`→`2` in
  `.github/workflows/build-rpm.yml`, `.copr/Makefile`, `README.md`).
- **OndselSolver: use bundled, not system.** Fedora 45 `ondselsolver-devel`
  (`1.0.1^21012025git09d6175`) is API-incompatible with FreeCAD 26.3 Assembly
  (`MbD::ASMTGearJoint::setMarkerK`, `MbD::Constraint::constraintSpec`,
  `Array` nullptr). `FREECAD_USE_EXTERNAL_ONDSELSOLVER=OFF`; drop
  `BuildRequires: ondselsolver-devel`; keep `src/3rdParty/OndselSolver`;
  `Provides: bundled(OndselSolver)`; ship runtime `libOndselSolver.so.1*`;
  don't ship its headers/`.so`/`.pc`; exclude `libOndselSolver` from
  auto-requires (internal RPATH-linked).

### Added
- `CHANGELOG.md`.
- Spec `%changelog` entry for `@VERSION@-@RELEASE@` (26.3-2).

### Documentation
- README: `@RELEASE@/2`, bundled list (OndselSolver), link to CHANGELOG.

## [1:26.3-1] - 2026-12-04

### Added
- Branch `freecad-26.3`; **FreeCAD 26.3** (released 2026-12-03), `Release: 1`.
- Full SPDX `License` expression; `%bcond_with debug_info` (debuginfo off by
  default) + `%bcond_with tests`; `%autosetup -c`; CRLF `dos2unix`.
- Maximum system libraries (Fedora `-devel`): external **Coin/Pivy**, **zipios++**,
  libE57Format, libkdtree++, PyCXX, `json-devel`, Microsoft GSL, KDL-tree;
  C++23 (no manual `CMAKE_CXX_STANDARD`); no manual `C++17` flags; `fmt` removed;
  external-KDL wiring removed.
- Fedora packaging: shipped licenses, `%py_byte_compile`, desktop/AppStream
  validation in `%check`, file triggers, `Requires(post/postun)
  gtk-update-icon-cache`, `Provides: bundled(...)`, `__requires_exclude`.
- `freecad-data` noarch subpackage; `RESOURCEDIR`/`DOCDIR` corrected.
- CI/COPR: `RPMS/*/*.rpm`, noarch included; README/patch copy removed.

### Removed
- Obsolete patches `0001-fix-nlohmann-json-include.patch`,
  `0002-find-external-e57format.patch`.
- `BuildRequires`: `fmt-devel`, `nlohmann-json-devel`, `orocos-kdl-devel`,
  `make`, `patch`, `git`; `Source1: README.md`.

### Kept bundled (no compatible Fedora package / custom fork)
- SMESH 7.7.1.0, Clipper2 2.0.1, WildMagic4, FastSignals, lazy_loader,
  lru-cache, embedded orocos-kdl, OndselSolver.
