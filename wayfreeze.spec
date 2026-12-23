Name:           wayfreeze
Version:        0.2.1
Release:        1%{?dist}
Summary:        Tool to freeze the screen of a Wayland compositor

License:        AGPL-3.0-or-later
URL:            https://github.com/Jappie3/wayfreeze
Source0:        %{url}/archive/refs/tags/%{version}.tar.gz

BuildRequires:  rust >= 1.56
BuildRequires:  cargo
BuildRequires:  libxkbcommon-devel

%description
A small CLI tool to freeze the screen of a wlroots compositor, this can be
useful to, for example, take a screenshot. Supports multiple monitors &
fractional scaling.

%prep
%autosetup -n %{name}-%{version}

%build
cargo build --release --locked

%install
install -Dpm 0755 target/release/%{name} %{buildroot}%{_bindir}/%{name}

%files
%doc README.md
%license LICENSE
%{_bindir}/%{name}

%changelog
* Tue Dec 22 2026 frosty <f@rvl.onl> - 0.2.1-1
- Initial commit
