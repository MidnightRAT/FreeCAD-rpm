# FreeCAD RPM

[![Build FreeCAD RPM](https://github.com/MidnightRAT/FreeCAD-rpm/actions/workflows/build-rpm.yml/badge.svg)](https://github.com/MidnightRAT/FreeCAD-rpm/actions/workflows/build-rpm.yml)
[![Latest Release](https://img.shields.io/github/v/release/MidnightRAT/FreeCAD-rpm)](https://github.com/MidnightRAT/FreeCAD-rpm/releases/latest)

RPM packaging for [FreeCAD](https://github.com/FreeCAD/FreeCAD) — open-source parametric 3D CAD modeler, built with **maximum use of system libraries** from Fedora `-devel` packages.

See [CHANGELOG.md](CHANGELOG.md) for release history.

## Donate

[![ko-fi](https://img.shields.io/badge/Ko--fi-Support-ff5f5f?logo=ko-fi&logoColor=white)](https://ko-fi.com/redeyesnightrat)

## Dependency strategy

Where possible the package uses **system libraries** from Fedora `-devel` packages:

- Coin4 and Pivy (system Coin/Pivy instead of the bundled copies)
- OpenCASCADE, VTK 9.x, MEDFile
- Boost, Eigen3, pybind11, PyCXX
- PySide6 / Shiboken6 / Qt6 (Core, Gui, Widgets, Svg, Tools, UiTools)
- yaml-cpp, nlohmann_json (`json-devel`), Microsoft GSL (`guidelines-support-library-devel`)
- libE57Format, libkdtree++, zipios++ (system on Fedora >= 45; bundled on Fedora 44)
- Xerces-C, ICU, OpenMPI, HDF5, libspnav
- Freetype, HarfBuzz, Fontconfig
- GTest/GMock when building with `--with tests`

Only libraries with no compatible version in the distribution (or requiring custom patches) are **bundled**:

- SMESH 7.7.1.0 (custom Salome fork, not in Fedora)
- Clipper2 2.0.1
- WildMagic4 4.0.1
- FastSignals (header-only)
- lazy_loader (Python helper)
- lru-cache (header-only, tiny)
- Orocos KDL (embedded in the Robot module; the upstream external-KDL branch is disabled)
- OndselSolver (Assembly constraints; Fedora `ondselsolver-devel` snapshot is API-incompatible with 26.3)

The system-detection logic lives in CMake options (`FREECAD_USE_EXTERNAL_*`) — all enabled where Fedora provides compatible versions. FreeCAD 26.3 requires a C++23 compiler; no manual `CMAKE_CXX_STANDARD` override is needed.

## Installation

### From COPR (Fedora 44/45, Recommended)

```bash
sudo dnf copr enable chirikrat/FreeCAD-rpm
sudo dnf install freecad
```

### From GitHub Release

Download the latest `freecad-*.x86_64.rpm` **and** `freecad-data-*.noarch.rpm` from [Releases](https://github.com/MidnightRAT/FreeCAD-rpm/releases) and install them together:

```bash
sudo dnf install freecad-*.x86_64.rpm freecad-data-*.noarch.rpm
```

> The main package requires the matching `freecad-data` subpackage; installing only the
> x86_64 RPM will fail dependency resolution.

### Build from Source

```bash
# Install build tools
sudo dnf install -y rpm-build rpmdevtools dnf-plugins-core git wget curl \
  cmake ninja-build gcc gcc-c++ pkgconf dos2unix \
  swig python3-devel desktop-file-utils libappstream-glib \
  Coin4-devel opencascade-devel med-devel vtk-devel \
  boost-devel eigen3-devel pybind11-devel \
  python3-pycxx-devel python3-pyside6-devel python3-shiboken6-devel pyside6-tools \
  python3-pivy python3-matplotlib python3-lark \
  yaml-cpp-devel json-devel guidelines-support-library-devel \
  libE57Format-devel libkdtree++-devel zipios++-devel \
  hdf5-static openmpi-devel xerces-c-devel libicu-devel libspnav-devel \
  mesa-libGL-devel mesa-libGLU-devel freetype-devel harfbuzz-devel fontconfig-devel \
  qt6-qtbase-devel qt6-qtsvg-devel qt6-qttools-devel

# ...or let dnf resolve them straight from the spec:
# sudo dnf builddep -y freecad.spec

# Determine version and build RPM
VERSION=26.3
rpmdev-setuptree
wget -q "https://github.com/FreeCAD/FreeCAD/releases/download/${VERSION}/freecad_source_${VERSION}.tar.gz" \
  -O ~/rpmbuild/SOURCES/freecad_source_${VERSION}.tar.gz
sed -e "s/@VERSION@/${VERSION}/g" -e "s/@RELEASE@/2/g" \
  freecad.spec > ~/rpmbuild/SPECS/freecad.spec
rpmbuild -ba ~/rpmbuild/SPECS/freecad.spec
```

> The `%prep`/`%build` uses system libraries resolved at configure time from the `-devel` packages listed above.
> `rpmbuild -ba` produces **both** the SRPM (`~/rpmbuild/SRPMS/*.src.rpm`) and
> the binary RPMs (`~/rpmbuild/RPMS/x86_64/*.x86_64.rpm` and
> `~/rpmbuild/RPMS/noarch/freecad-data-*.noarch.rpm`). Verify the artifacts with:

```bash
rpmlint ~/rpmbuild/RPMS/*/freecad*.rpm          # 0 real errors
rpm -qlp ~/rpmbuild/RPMS/*/freecad*.rpm         # file list
ldd /usr/lib64/freecad/bin/FreeCAD              # no "not found"
/usr/bin/freecadcmd --version                   # smoke test
```

## Local mock build (Fedora 44/45)

```bash
# Install mock
sudo dnf install -y mock
sudo usermod -a -G mock $USER
newgrp mock

# Build SRPM first (spec is a template — substitute the version)
VERSION=26.3
sed -e "s/@VERSION@/${VERSION}/g" -e "s/@RELEASE@/2/g" freecad.spec > /tmp/freecad.spec
rpmbuild -bs --define "_sourcedir $PWD" --define "_srcrpmdir $PWD" /tmp/freecad.spec

# Build for Fedora 44/45
mock -r fedora-44-x86_64 --rebuild freecad-*.src.rpm
mock -r fedora-45-x86_64 --rebuild freecad-*.src.rpm
```

Resulting RPMs in `/var/lib/mock/fedora-44-x86_64/result/` (and `fedora-45-x86_64/result/`).

> **Note:** unit tests are off by default (`%bcond_with tests` in the spec — a few
> tests fail under mock chroot). Enable with `rpmbuild --with tests`.
> Debuginfo is off by default (`%bcond_with debug_info`); enable with
> `rpmbuild --with debug_info` if you need it.

## CI/CD

### GitHub Actions

Automatically:
1. Checks for new FreeCAD releases (weekly schedule)
2. Builds src.rpm and binary RPMs (x86_64 + noarch data) in Fedora 44/45 containers
3. Uploads artifacts to GitHub Releases

### COPR

Automatically builds for Fedora 44/45 from the latest main branch:
- [COPR Project Page](https://copr.fedorainfracloud.org/coprs/chirikrat/FreeCAD-rpm/)

**Note:** Workflows do not trigger on changes to README.md or `.copr/**`.

## Project Structure

```
FreeCAD-rpm/
├── .copr/Makefile              # COPR SRPM build script
├── .github/workflows/          # GitHub Actions workflow
├── freecad.spec                # RPM spec file (version template)
└── README.md
```

## License

LGPL-2.0-or-later AND LGPL-2.1-only AND LGPL-2.1-or-later AND LGPL-3.0-only AND GPL-2.0-or-later AND GPL-3.0-or-later WITH Bison-exception-2.2 AND BSD-3-Clause AND BSL-1.0 AND MIT AND Apache-2.0 AND Zlib AND CC0-1.0 AND ISC AND EUPL-1.2 AND FTL AND OFL-1.1-RFN AND WTFPL AND CC-BY-3.0 AND CC-BY-4.0 AND CC-BY-SA-4.0 (same as FreeCAD and its bundled third-party components)
