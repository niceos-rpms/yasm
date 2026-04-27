Name:           yasm
Version:        1.3.0
Release:        1%{?dist}
Summary:        Modular assembler for x86 and AMD64
Summary(ru):    Модульный ассемблер для x86 и AMD64

License:        BSD-2-Clause AND BSD-3-Clause AND (GPL-1.0-or-later AND GPL-2.0-or-later OR Artistic-1.0-Perl OR LGPL-2.0-or-later)
URL:            http://yasm.tortall.net/
Source0:        https://www.tortall.net/projects/yasm/releases/yasm-1.3.0.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  autoconf
BuildRequires:  automake
BuildRequires:  bison
BuildRequires:  gcc
BuildRequires:  gettext-devel
BuildRequires:  make
BuildRequires:  python3
BuildRequires:  xmlto

Provides:       bundled(md5-plumb)

%description
Yasm is a modular assembler with support for NASM and GAS syntaxes, designed to
generate machine code for the x86 and AMD64 instruction sets. It is commonly
used in low-level software development, including operating systems and embedded
systems.

%description -l ru
Yasm — модульный ассемблер с поддержкой синтаксисов NASM и GAS, предназначенный
для генерации машинного кода для наборов инструкций x86 и AMD64. Часто
используется в низкоуровневой разработке ПО, включая операционные системы и
встраиваемые системы.

%package        devel
Summary:        Development files for yasm
Summary(ru):    Файлы для разработки с yasm
Requires:       %{name} = %{version}-%{release}
Provides:       %{name}-static = %{version}-%{release}
Provides:       bundled(md5-plumb)

%description -n %{name}-devel
This subpackage contains development files for yasm, including headers and the
static library needed to build software that uses libyasm.

%description -l ru -n %{name}-devel
Этот подпакет содержит файлы разработки для yasm, включая заголовочные файлы и
статическую библиотеку, необходимые для сборки программ, использующих libyasm.

%prep
%setup -q -n %{name}-%{version}

# RU: Убираем цель ytasm из Makefile.in, чтобы не собирать/устанавливать её.
# EN: Drop the ytasm target from Makefile.in to avoid building/installing it.
sed -i 's#) ytasm.*#)#' Makefile.in

%build
%configure
%make_build

%install
%make_install

%check
# RU: Последовательное выполнение тестов (см. #269).
# EN: Run tests sequentially (see #269).
make -j1 check

%files
%license Artistic.txt BSD.txt COPYING GNU_GPL-2.0 GNU_LGPL-2.0
%doc AUTHORS
%{_bindir}/*
%{_mandir}/man1/yasm.1*

%files devel
%{_includedir}/libyasm/
%{_includedir}/libyasm-stdint.h
%{_includedir}/libyasm.h
%{_libdir}/libyasm.a
%{_mandir}/man7/yasm_*.7*

%changelog
* Sun Jan 11 2026 NiceOS Team <niceos@ncsgp.ru> - 1.3.0-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
