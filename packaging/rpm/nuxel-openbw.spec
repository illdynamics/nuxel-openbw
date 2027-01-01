Name:           nuxel-openbw
Version:        %{app_version}
Release:        4
Summary:        Isolated unofficial OpenBW Web launcher for Nuxel
License:        MIT
URL:            https://github.com/illdynamics/nuxel-openbw
Source0:        %{name}-%{version}.tar.gz
BuildArch:      noarch
BuildRequires:  make
BuildRequires:  desktop-file-utils
BuildRequires:  python3
Requires:       python3 >= 3.9
Requires:       python3-gobject
Requires:       gtk3
Requires:       webkit2gtk4.1
Requires:       hicolor-icon-theme
Requires:       ca-certificates

%description
Wayland desktop launcher with a dedicated WebKitGTK profile and local
diagnostics. The hosted application requires a network connection.
No game data or browser engine is included.

%prep
%setup -q

%build
# Architecture-independent interpreted host.

%install
make install DESTDIR="%{buildroot}" PREFIX="%{_prefix}"

install -Dm755 packaging/rpm/home-launch %{buildroot}%{_libexecdir}/nuxel-openbw/home-launch
install -Dm644 packaging/rpm/home.py %{buildroot}%{_libexecdir}/nuxel-openbw/home-registry
install -Dm644 data/dev.nuxel.OpenBWWeb.png %{buildroot}%{_datadir}/nuxel/assets/app-icons/dev.nuxel.OpenBWWeb.png

%post
/usr/bin/python3 -I %{_libexecdir}/nuxel-openbw/home-registry install

%preun
if [ "$1" -eq 0 ]; then
    /usr/bin/python3 -I %{_libexecdir}/nuxel-openbw/home-registry remove
fi

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/dev.nuxel.OpenBWWeb.desktop
test "$(%{buildroot}%{_bindir}/%{name} --version)" = "%{version}"

%files
%{_libexecdir}/nuxel-openbw
%{_datadir}/nuxel/assets/app-icons/dev.nuxel.OpenBWWeb.png
%license LICENSE
%doc installation.md THIRD_PARTY_NOTICES.md
%{_bindir}/%{name}
%{_datadir}/%{name}
%{_datadir}/applications/dev.nuxel.OpenBWWeb.desktop
%{_datadir}/icons/hicolor/256x256/apps/dev.nuxel.OpenBWWeb.png

%changelog
* Fri Jan 01 2027 Nuxel contributors - 0.1.0-4
- Register the original icon and non-root application launcher with Nuxel Home

* Fri Jan 01 2027 Nuxel contributors - 0.1.0-3
- Request startup fullscreen after the first Wayland surface commit

* Fri Jan 01 2027 Nuxel contributors - 0.1.0-2
- Account for WebKit descendants and vendor DMA-BUF descriptors on beyond2lte

* Fri Jan 01 2027 Nuxel contributors - 0.1.0-1
- Initial development launcher for hardware qualification
