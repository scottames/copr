Name:           noctalia-desktop
Version:        1
Release:        %autorelease
Summary:        Noctalia Wayland desktop session
License:        GPL-3.0-only
URL:            https://github.com/scottames/copr
BuildArch:      noarch
ExclusiveArch:  x86_64 aarch64 noarch
Source0:        noctalia.desktop
Source1:        start-noctalia.sh
Source2:        config.toml
Source3:        README.md
Source4:        COPYING
Source5:        umbriel-session.sh
Source6:        50-noctalia-desktop.conf
BuildRequires:  desktop-file-utils systemd-rpm-macros
Requires:       noctalia umbriel xdg-desktop-portal-umbriel luciole noctalia-greeter ghostty
Requires:       xdg-desktop-portal-gtk wireplumber
Requires:       systemd

%description
Run Noctalia on Umbriel with Ghostty as the default terminal, Luciole
as the file chooser, and the Umbriel screen-sharing portal.

%prep
%setup -q -c -T
cp -p %{SOURCE3} %{SOURCE4} .

%install
install -Dpm644 %{SOURCE0} %{buildroot}%{_datadir}/wayland-sessions/noctalia.desktop
install -Dpm755 %{SOURCE1} %{buildroot}%{_bindir}/start-noctalia
install -Dpm755 %{SOURCE5} %{buildroot}%{_libexecdir}/noctalia-desktop-umbriel
install -Dpm644 %{SOURCE6} %{buildroot}%{_userunitdir}/umbriel.service.d/50-noctalia-desktop.conf
install -Dpm644 %{SOURCE2} %{buildroot}%{_datadir}/noctalia-desktop/xdg/umbriel/config.toml

%check
desktop-file-validate %{buildroot}%{_datadir}/wayland-sessions/noctalia.desktop

%files
%license COPYING
%doc README.md
%{_bindir}/start-noctalia
%{_libexecdir}/noctalia-desktop-umbriel
%{_userunitdir}/umbriel.service.d/
%{_datadir}/wayland-sessions/noctalia.desktop
%{_datadir}/noctalia-desktop/

%changelog
%autochangelog
