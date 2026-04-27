Name:           perl-Task-Weaken
Version:        1.06
Release:        1%{?dist}
Summary:        Ensure weaken support via Scalar::Util
Summary(ru):    Проверка поддержки weaken в Scalar::Util
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Task-Weaken
Source0:        https://cpan.metacpan.org/modules/by-module/Task/Task-Weaken-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

# RU: Инструменты сборки.
# EN: Build tooling.
BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.76

# RU: Зависимости модуля (используются при сборке и во время выполнения).
# EN: Module dependencies (used for both build and runtime).
BuildRequires:  perl(Config)
BuildRequires:  perl(File::Spec)
BuildRequires:  perl(Scalar::Util) >= 1.14
BuildRequires:  perl(strict)
BuildRequires:  perl(warnings)

# RU: Тестовый набор.
# EN: Test suite.
BuildRequires:  perl(File::Spec::Functions)
BuildRequires:  perl(Test::Harness)
BuildRequires:  perl(Test::More) >= 0.42

# RU: Runtime-зависимости.
# EN: Runtime dependencies.
Requires:       perl(Scalar::Util) >= 1.14

%description
Task::Weaken ensures that the running Perl platform provides a working
Scalar::Util::weaken implementation, allowing modules to depend on this
capability safely.

%description -l ru
Task::Weaken решает распространённую проблему модулей, использующих функцию
weaken из Scalar::Util: в некоторых конфигурациях Perl она может отсутствовать
или быть недоступной. Модуль позволяет проверить наличие поддержки weaken
один раз на этапе сборки (Makefile.PL), вместо того чтобы дублировать
проверки и тесты в каждом отдельном модуле.

%prep
%autosetup -n Task-Weaken-%{version}

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1

%make_build

%install
%make_install

%perl_process_packlist
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%check
%make_build test

%files -f %{name}.files
%license LICENSE
%doc Changes CONTRIBUTING README

%changelog
* Fri Jan 16 2026 NiceOS Team <niceos@ncsgp.ru> - 1.06-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
