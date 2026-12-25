Summary:	SafeInt - C++ class library for safe integer arithmetic
Summary(pl.UTF-8):	SafeInt - biblioteka klas C++ do bezpiecznej arytmetyki całkowitoliczbowej
Name:		safeint
Version:	3.0.30
Release:	1
# versions 3.0.z (for 19 <= z <= 24) were tagged as 3.z
Epoch:		1
License:	MIT
Group:		Development/Libraries
#Source0Download: https://github.com/dcleblanc/SafeInt/tags
Source0:	https://github.com/dcleblanc/SafeInt/archive/%{version}/SafeInt-%{version}.tar.gz
# Source0-md5:	d469acb5f9f6d7888cb1c1a9d82b592e
URL:		https://github.com/dcleblanc/SafeInt
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
SafeInt is a single-header C++ library that detects integer overflow
and other undefined behaviour in integer arithmetic.

%description -l pl.UTF-8
SafeInt to jednoplikowa (nagłówkowa) biblioteka C++ wykrywająca
przepełnienia i inne niezdefiniowane zachowania w arytmetyce
całkowitoliczbowej.

%package devel
Summary:	Header file for SafeInt library
Summary(pl.UTF-8):	Plik nagłówkowy biblioteki SafeInt
Group:		Development/Libraries

%description devel
Header file for SafeInt library.

%description devel -l pl.UTF-8
Plik nagłówkowy biblioteki SafeInt.

%prep
%setup -q -n SafeInt-%{version}

%install
rm -rf $RPM_BUILD_ROOT

install -Dp SafeInt.hpp $RPM_BUILD_ROOT%{_includedir}/SafeInt/SafeInt.hpp

%clean
rm -rf $RPM_BUILD_ROOT

%files devel
%defattr(644,root,root,755)
%doc LICENSE README.md
%{_includedir}/SafeInt
