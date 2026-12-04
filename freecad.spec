# -*- rpm-spec -*-
#
# FreeCAD RPM spec
# Версія: @VERSION@
# Встановлення: системний макет (/usr/lib64/freecad, /usr/bin/freecad)
# Стратегія залежностей: максимальне використання системних бібліотек
#   (-devel пакети Fedora); бандляться лише несумісні/відсутні у Fedora.
#

Name:           freecad
Epoch:          1
Version:        @VERSION@
Release:        @RELEASE@%{?dist}
Summary:        A 3D parametric modeler

# SPDX: core is LGPL-2.0-or-later; bundled/third-party components add other terms.
License:        LGPL-2.0-or-later AND LGPL-2.1-only AND LGPL-2.1-or-later AND LGPL-3.0-only AND GPL-2.0-or-later AND GPL-3.0-or-later WITH Bison-exception-2.2 AND BSD-3-Clause AND BSL-1.0 AND MIT AND Apache-2.0 AND Zlib AND CC0-1.0 AND ISC AND EUPL-1.2 AND FTL AND OFL-1.1-RFN AND WTFPL AND CC-BY-3.0 AND CC-BY-4.0 AND CC-BY-SA-4.0
URL:            https://www.freecad.org/
Source0:        https://github.com/FreeCAD/FreeCAD/releases/download/%{version}/freecad_source_%{version}.tar.gz

# Тестування та debug-пакунок вимкнено за замовчуванням (швидша збірка у COPR/CI).
%bcond_with tests
%bcond_with debug_info

# system zipios++ (zipios++-devel) usable only on Fedora >= 45;
# on Fedora 44 its package lacks zipios++/backbuffer.h -> fall back to bundled.
%global zipios_system 1
%if 0%{?fedora} < 45
%global zipios_system 0
%endif

%if %{without debug_info}
%global debug_package %{nil}
%endif

# ────────────────────────────────────────────────────────────────────────────
# Build tools
# ────────────────────────────────────────────────────────────────────────────
BuildRequires:  cmake >= 3.22
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  ninja-build
BuildRequires:  pkgconfig
BuildRequires:  python3-devel
BuildRequires:  swig
BuildRequires:  dos2unix
BuildRequires:  desktop-file-utils
BuildRequires:  libappstream-glib

# ── Системні devel-пакети ───────────────────────────────────────────────────
BuildRequires:  Coin4-devel
BuildRequires:  opencascade-devel
BuildRequires:  med-devel
BuildRequires:  vtk-devel
BuildRequires:  boost-devel
BuildRequires:  eigen3-devel
BuildRequires:  pybind11-devel
BuildRequires:  python3-pycxx-devel
BuildRequires:  python3-pyside6-devel
BuildRequires:  python3-shiboken6-devel
BuildRequires:  pyside6-tools
BuildRequires:  python3-pivy
BuildRequires:  python3-matplotlib
BuildRequires:  python3-lark
BuildRequires:  yaml-cpp-devel
BuildRequires:  json-devel
BuildRequires:  guidelines-support-library-devel
BuildRequires:  libE57Format-devel
BuildRequires:  libkdtree++-devel
%if %{zipios_system}
BuildRequires:  zipios++-devel
%endif
BuildRequires:  hdf5-static
BuildRequires:  openmpi-devel
BuildRequires:  xerces-c-devel
BuildRequires:  libicu-devel
BuildRequires:  libspnav-devel
BuildRequires:  mesa-libGL-devel
BuildRequires:  mesa-libGLU-devel
BuildRequires:  freetype-devel
BuildRequires:  harfbuzz-devel
BuildRequires:  fontconfig-devel
%if %{with tests}
BuildRequires:  gtest-devel
BuildRequires:  gmock-devel
%endif

# ── GUI / Qt6 залежності ────────────────────────────────────────────────────
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qtsvg-devel
BuildRequires:  qt6-qttools-devel

# ── Runtime Requires ────────────────────────────────────────────────────────
Requires:       %{name}-data = %{epoch}:%{version}-%{release}
Requires:       python3-pivy
Requires:       python3-matplotlib
Requires:       python3-pyside6
Requires:       python3-shiboken6
Requires:       python3-defusedxml
Requires:       python3-lark
Requires:       python3-vtk
Requires:       python3-requests
Requires:       python3-scour
Requires:       python3-numpy
Requires:       hicolor-icon-theme
Requires:       shared-mime-info
Requires(post):  gtk-update-icon-cache
Requires(postun): gtk-update-icon-cache
Recommends:     python3-collada
Recommends:     python3-pillow
Recommends:     git-core
Recommends:     qt6-assistant

# Bundled libraries (несумісні/відсутні у Fedora)
Provides:       bundled(SMESH) = 7.7.1.0
Provides:       bundled(Clipper2) = 2.0.1
Provides:       bundled(WildMagic4) = 4.0.1
Provides:       bundled(FastSignals)
Provides:       bundled(OndselSolver)
Provides:       bundled(lazy_loader)
Provides:       bundled(lru-cache)
# Robot module embeds Orocos KDL source (external KDL option is not wired up).
Provides:       bundled(orocos-kdl)
%if !%{zipios_system}
Provides:       bundled(zipios++)
%endif

# libE57Format-devel currently unavailable on s390x in Fedora.
ExcludeArch:    %{ix86}
ExcludeArch:    s390x

# Сховати внутрішні бібліотеки від автозалежностей
%global __provides_exclude_from ^%{_libdir}/freecad(/.*)?$
%global __requires_exclude ^(lib(AssemblyApp|AssemblyGui|CAMSimulator|Driver|DriverDAT|DriverSTL|DriverUNV|DraftUtils|Fem|FemGui|FreeCADApp|FreeCADBase|FreeCADGui|Import|ImportGui|Inspection|InspectionGui|MEFISTO2|Materials|MatGui|Measure|MeasureGui|Mesh|MeshGui|MeshPart|MeshPartGui|Part|PartDesignGui|PartGui|Path|PathApp|PathGui|OndselSolver|PathSimulator|Points|PointsGui|QtUnitGui|ReverseEngineering|ReverseEngineeringGui|Robot|RobotGui|Sketcher|SketcherGui|SMDS|SMESH|SMESHDS|Spreadsheet|SpreadsheetGui|Start|StartGui|StdMeshers|Surface|SurfaceGui|TechDraw|TechDrawGui|Web|WebGui|area|area-native|flatmesh)[.]so.*)$

%description
FreeCAD is an open-source, free parametric 3D computer-aided design (CAD)
modeling tool used to create objects ranging from simple designs to complex
projects consisting of extensive assemblies of numerous parts.

%package data
Summary:        Data files for package freecad
License:        LGPL-2.0-or-later AND LGPL-2.1-only AND LGPL-2.1-or-later AND LGPL-3.0-only AND GPL-2.0-or-later AND GPL-3.0-or-later WITH Bison-exception-2.2 AND BSD-3-Clause AND BSL-1.0 AND MIT AND Apache-2.0 AND Zlib AND CC0-1.0 AND ISC AND EUPL-1.2 AND FTL AND OFL-1.1-RFN AND WTFPL AND CC-BY-3.0 AND CC-BY-4.0 AND CC-BY-SA-4.0
BuildArch:      noarch

%description data
This package provides data files for package freecad.

# ────────────────────────────────────────────────────────────────────────────
%prep
%autosetup -c -n FreeCAD-%{version}

# Convert CRLF to LF (upstream tarball has Windows line endings)
find . -type f \( -name "*.h" -o -name "*.cpp" -o -name "*.hpp" -o -name "*.c" -o -name "*.cxx" \) -exec dos2unix {} + 2>/dev/null || true

# Видаляємо бандлі, які замінюємо системними пакетами
rm -rf \
  src/3rdParty/json \
  src/3rdParty/libkdtree \
  src/3rdParty/PyCXX \
  src/3rdParty/libE57Format \
  src/3rdParty/coin \
  src/3rdParty/pivy \
  src/3rdParty/GSL \
  src/3rdParty/3Dconnexion \
  src/3rdParty/OpenGL

%if %{zipios_system}
# system zipios++ replaces bundled on Fedora >= 45
rm -rf src/3rdParty/zipios++
%endif

# Bundled: salomesmesh, Clipper2, WildMagic4, FastSignals, lazy_loader, lru-cache.
# KDL у Robot — вбудоване джерело; external option у CMake закоментована.

# ────────────────────────────────────────────────────────────────────────────
%build
# Обмеження паралелізму (FreeCAD потребує багато RAM на лінкуванні)
%if %{with debug_info}
export CMAKE_BUILD_PARALLEL_LEVEL=2
%else
export CMAKE_BUILD_PARALLEL_LEVEL=4
%endif

%cmake \
  -DCMAKE_INSTALL_PREFIX=%{_libdir}/freecad \
  -DCMAKE_INSTALL_BINDIR=%{_libdir}/freecad/bin \
  -DCMAKE_INSTALL_LIBDIR=%{_libdir}/freecad \
  -DCMAKE_INSTALL_DATAROOTDIR=%{_datadir} \
  -DCMAKE_INSTALL_DATADIR=../../share/freecad \
  -DCMAKE_INSTALL_DOCDIR=%{_docdir}/freecad \
  -DRESOURCEDIR=%{_datadir}/freecad \
  -DFREECAD_USE_EXTERNAL_COIN_PIVY=ON \
  -DFREECAD_USE_EXTERNAL_ZIPIOS=%{zipios_system} \
  -DFREECAD_USE_EXTERNAL_SMESH=OFF \
  -DFREECAD_USE_EXTERNAL_CLIPPER2=OFF \
  -DFREECAD_USE_EXTERNAL_ONDSELSOLVER=OFF \
  -DFREECAD_USE_EXTERNAL_E57FORMAT=ON \
  -DFREECAD_USE_EXTERNAL_PYCXX=ON \
  -DFREECAD_USE_EXTERNAL_KDTREE=ON \
  -DFREECAD_USE_EXTERNAL_JSON=ON \
  -DFREECAD_CHECK_PIVY=ON \
  -DBUILD_GUI=ON \
  -DBUILD_FEM_NETGEN=OFF \
%if %{with tests}
  -DENABLE_DEVELOPER_TESTS=ON \
  -DFREECAD_USE_EXTERNAL_GTEST=ON \
%else
  -DENABLE_DEVELOPER_TESTS=OFF \
%endif
  -Wno-dev

%cmake_build

# ────────────────────────────────────────────────────────────────────────────
%install
%cmake_install

# Бандлений OndselSolver потрібен лише у runtime; не шипувати dev-артефакти
# (і не конфліктувати з системним ondselsolver-devel)
rm -rf %{buildroot}%{_includedir}/OndselSolver \
       %{buildroot}%{_libdir}/freecad/include/OndselSolver
rm -f %{buildroot}%{_datadir}/pkgconfig/OndselSolver.pc \
      %{buildroot}%{_libdir}/freecad/pkgconfig/OndselSolver.pc \
      %{buildroot}%{_libdir}/freecad/libOndselSolver.so

# Симлінки у /usr/bin
mkdir -p %{buildroot}%{_bindir}
ln -sr %{buildroot}%{_libdir}/freecad/bin/FreeCAD %{buildroot}%{_bindir}/freecad
ln -sr %{buildroot}%{_libdir}/freecad/bin/FreeCAD %{buildroot}%{_bindir}/FreeCAD
ln -sr %{buildroot}%{_libdir}/freecad/bin/FreeCADCmd %{buildroot}%{_bindir}/freecadcmd
ln -sr %{buildroot}%{_libdir}/freecad/bin/FreeCADCmd %{buildroot}%{_bindir}/FreeCADCmd
ln -sr %{buildroot}%{_libdir}/freecad/bin/freecad-thumbnailer %{buildroot}%{_bindir}/freecad-thumbnailer

# Ліцензії бандлених компонентів
install -d %{buildroot}%{_licensedir}/%{name}
for f in \
  src/3rdParty/salomesmesh/LICENCE.lgpl.txt \
  src/3rdParty/Clipper2/LICENSE \
  src/3rdParty/FastSignals/LICENSE \
  src/3rdParty/lru-cache/LICENSE
do
  [ -f "$f" ] && install -pm 0644 "$f" "%{buildroot}%{_licensedir}/%{name}/$(basename "$(dirname "$f")")-$(basename "$f")"
done
# WildMagic4 та orocos-kdl: LGPL-2.1-or-later (окремих файлів ліцензії у джерелі немає)

# Python byte-compile
%py_byte_compile %{python3} %{buildroot}%{_libdir}/freecad/
%py_byte_compile %{python3} %{buildroot}%{python3_sitelib}/freecad/

# ────────────────────────────────────────────────────────────────────────────
%check
# Desktop/mime/icon caches are handled by file triggers on Fedora, but validate
# the shipped metadata unconditionally.
desktop-file-validate %{buildroot}%{_datadir}/applications/*.desktop
appstream-util validate-relax --nonet %{buildroot}%{_metainfodir}/*.metainfo.xml
%if %{with tests}
export QT_QPA_PLATFORM=offscreen
%ctest
%endif

# ────────────────────────────────────────────────────────────────────────────
# Icons live in hicolor; gtk-update-icon-cache has no file trigger for it.
%post
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null ||:

%postun
gtk-update-icon-cache -f -t %{_datadir}/icons/hicolor &>/dev/null ||:

# ────────────────────────────────────────────────────────────────────────────
%files
%license LICENSE
%license %{_licensedir}/%{name}/*
%doc README.md
%doc %{_docdir}/freecad/ThirdPartyLibraries.html
%doc %{_docdir}/freecad/LICENSE.html
%doc %{_docdir}/freecad/URWGothic-LICENSE.OFL
%{_bindir}/freecad
%{_bindir}/FreeCAD
%{_bindir}/freecadcmd
%{_bindir}/FreeCADCmd
%{_bindir}/freecad-thumbnailer
%{_libdir}/freecad/
%{python3_sitelib}/freecad/
%{_datadir}/applications/org.freecad.FreeCAD.desktop
%{_datadir}/icons/hicolor/*/apps/org.freecad.FreeCAD.*
%{_datadir}/icons/hicolor/scalable/mimetypes/application-x-extension-fcstd.svg
%{_metainfodir}/org.freecad.FreeCAD.metainfo.xml
%{_datadir}/mime/packages/org.freecad.FreeCAD.xml
%{_datadir}/pixmaps/freecad.svg
%{_datadir}/thumbnailers/FreeCAD.thumbnailer
%dir %{_datadir}/thumbnailers

%files data
%license LICENSE
%{_datadir}/freecad/

# ────────────────────────────────────────────────────────────────────────────
%changelog
* Fri Dec 04 2026 FreeCAD RPM Packager <freecad@copr.fedorainfracloud.org> - @VERSION@-@RELEASE@
- Increment Release to @RELEASE@
- Bundled OndselSolver (system ondselsolver-devel API-incompatible with 26.3); Provides bundled(OndselSolver)
- zipios++: system on Fedora >=45, bundled on Fedora 44 (F44 zipios++-devel lacks zipios++/backbuffer.h)
- Add CHANGELOG.md; document 26.3/C++23/system-library changes
* Fri Dec 04 2026 FreeCAD RPM Packager <freecad@copr.fedorainfracloud.org> - @VERSION@-1
- Update to FreeCAD 26.3
- Drop obsolete patches (nlohmann json include, external E57Format)
- Maximum system libraries; external Coin/Pivy; system zipios++; bundled OndselSolver
- Require C++23; remove fmt and unused external KDL handling
- Use system Coin/Pivy and zipios++; keep bundled SMESH, Clipper2, WildMagic4,
  FastSignals, lazy_loader, lru-cache and Robot's embedded orocos-kdl
- Refresh BuildRequires: json-devel (nlohmann-json-devel is retired),
  harfbuzz-devel, fontconfig-devel, pyside6-tools, python3-lark
- Add runtime requires for PySide6/Shiboken6, defusedxml, lark, VTK, requests, scour
- Install documentation under the canonical docdir and ship bundled licenses
- Validate desktop/AppStream metadata in the check section; rely on file triggers for caches