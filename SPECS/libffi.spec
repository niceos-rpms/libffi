%bcond_with 32bit

Name:           libffi
Version:        3.5.2
Release:        1%{?dist}
Summary:        Library for calling external functions
Summary(ru):    Библиотека для вызова внешних функций
License:        MIT
URL:            https://sourceware.org/libffi/
Source0:        https://github.com/libffi/libffi/releases/download/v%{version}/%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Provides:       pkgconfig(libffi)

%if 0%{?with_check}
BuildRequires:  dejagnu
%endif

%description
libffi provides a portable foreign-function interface, allowing programs to call
functions specified by pointer at runtime. It is widely used by language
runtimes such as Python and Ruby to implement interpreters and other dynamic
features.

%description -l ru
libffi предоставляет портативный механизм вызова функций по указателю, что
позволяет динамически вызывать код на различных платформах. Она широко
используется в таких проектах, как Python, Ruby и других, для реализации
интерпретаторов и компиляторов.

%package        devel
Summary:        Development files for libffi library
Summary(ru):    Файлы разработки для библиотеки libffi
Requires:       %{name} = %{version}-%{release}

%description    devel
This subpackage contains headers and development files for building applications
against libffi.

%description -l ru devel
Библиотеки и заголовочные файлы для разработки приложений, использующих libffi.

%if %{with 32bit}
%package_32bit
%endif

%prep
%autosetup -p1

%build
mkdir -pv build64
pushd build64
%configure64 \
    --disable-static
%make_build
popd

%if %{with 32bit}
mkdir -pv build32
pushd build32
%configure32 \
    --disable-static
%make_build
popd
%endif

%install
%make64_install
%if %{with 32bit}
%make32_install
%endif
rm -rf %{buildroot}%{_infodir}
%{_fixperms} %{buildroot}/*

%check
%make_build check

%ldconfig_scriptlets

%clean
rm -rf %{buildroot}/*

%files
%defattr(-,root,root)
%attr(0755,root,root) %{_libdir}/*.so.*

%files devel
%defattr(-,root,root)
%{_includedir}/*
%{_libdir}/*.so
%{_libdir}/pkgconfig/*
%{_mandir}/man3/*

%if %{with 32bit}
%files_32bit
# RU: 32-bit подпакет формируется макросами NiceOS; список файлов оставлен как в исходном spec.
# EN: The 32-bit subpackage contents are handled by NiceOS macros; the file list is kept as in the original spec.
%endif

%changelog
* Wed Jan 07 2026 NiceOS Team <niceos@ncsgp.ru> - 3.5.2-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
