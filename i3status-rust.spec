%global binname i3status-rs

Name:           i3status-rust
Version:        0.40.1
Release:        1%{?dist}
Summary:        Replacement for i3status written in Rust

License:        GPL-3.0-or-later
URL:            https://github.com/greshake/i3status-rust
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz

BuildRequires:  cargo
BuildRequires:  rust >= 1.85
BuildRequires:  pandoc
BuildRequires:  lm_sensors-devel
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(libpulse)
BuildRequires:  pkgconfig(openssl)

%description
i3status-rs is a feature-rich and resource-friendly replacement for i3status,
written in pure Rust. It provides a way to display "blocks" of system
information (time, battery status, volume, etc) on bars that support the i3bar
protocol.

%prep
%autosetup -n %{name}-%{version}

%build
export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=1
cargo build --release --locked
cargo xtask generate-manpage

%install
install -Dpm 0755 target/release/%{binname} %{buildroot}%{_bindir}/%{binname}
install -d %{buildroot}%{_datadir}/%{name}
cp -a files/. %{buildroot}%{_datadir}/%{name}/
%{_fixperms} %{buildroot}%{_datadir}/%{name}
install -Dpm 0644 man/%{binname}.1 %{buildroot}%{_mandir}/man1/%{binname}.1

%files
%doc README.md NEWS.md examples/
%license LICENSE
%{_bindir}/%{binname}
%{_datadir}/%{name}
%{_mandir}/man1/%{binname}*

%changelog
* Tue Dec 22 2026 frosty <f@rvl.onl> - 0.40.1-1
- Initial commit
