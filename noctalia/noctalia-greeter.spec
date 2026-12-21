Name:           noctalia-greeter
Version:        1.7.2
Release:        %autorelease
Summary:        Wayland login greeter and compositor for greetd
License:        MIT AND (Apache-2.0 OR MIT)
URL:            https://github.com/noctalia-dev/noctalia-greeter
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz
ExclusiveArch:  x86_64 aarch64

BuildRequires:  gcc gcc-c++ meson python3 systemd-rpm-macros stb_image_resize2-static
BuildRequires:  pkgconfig(wayland-scanner) pkgconfig(wayland-client) pkgconfig(wayland-server)
BuildRequires:  pkgconfig(wayland-protocols) pkgconfig(wayland-egl) pkgconfig(wlroots-0.20)
BuildRequires:  pkgconfig(libinput) pkgconfig(xkbcommon) pkgconfig(egl) pkgconfig(glesv2)
BuildRequires:  pkgconfig(freetype2) pkgconfig(fontconfig) pkgconfig(cairo) pkgconfig(cairo-ft)
BuildRequires:  pkgconfig(pango) pkgconfig(pangocairo) pkgconfig(pangoft2) pkgconfig(librsvg-2.0)
BuildRequires:  pkgconfig(libxml-2.0) pkgconfig(glib-2.0) pkgconfig(gobject-2.0) pkgconfig(gio-2.0)
BuildRequires:  pkgconfig(tomlplusplus) pkgconfig(nlohmann_json)
BuildRequires:  pkgconfig(libwebp) pkgconfig(libjxl) pkgconfig(libjxl_threads)
Requires:       greetd /usr/bin/dbus-run-session
Provides:       bundled(wuffs) = 0.4.0.alpha.9

%description
A graphical login screen for greetd, with its own Wayland compositor.
Select the session wrapper in greetd's configuration to use it.

%prep
%autosetup -p1

%build
# Upstream sets c_args itself. Preserve Fedora's C flags (including PIE).
%meson -Dc_args="%{build_cflags} -Wno-error=switch"
%meson_build

%install
%meson_install
echo 'd /var/lib/noctalia-greeter 0750 greetd greetd -' > %{buildroot}%{_tmpfilesdir}/%{name}.conf

%check
%meson_test

%files
%license LICENSE third_party/wuffs/LICENSE-*
%doc README.md
%{_bindir}/noctalia-greeter
%{_bindir}/noctalia-greeter-*
%{_datadir}/noctalia-greeter/
%{_datadir}/polkit-1/actions/org.noctalia.greeter.apply-appearance.policy
%{_tmpfilesdir}/%{name}.conf
%ghost %dir %attr(0750,greetd,greetd) %{_sharedstatedir}/noctalia-greeter

%changelog
%autochangelog
