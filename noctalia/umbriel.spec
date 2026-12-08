%global commit 8a79cc7ef410a535a29f4e3d5549405a1d95257e
%global portal_commit 41fd2195296b77463fd2e0f9051b7250f2906d4b
%global portal xdg-desktop-portal-umbriel

Name:           umbriel
Version:        0~git20261206031250
Release:        %autorelease
Summary:        Scrolling Wayland compositor
License:        MIT
URL:            https://github.com/noctalia-dev/umbriel
Source0:        https://codeload.github.com/noctalia-dev/umbriel/tar.gz/%{commit}#/%{name}-%{commit}.tar.gz
Source1:        https://codeload.github.com/noctalia-dev/%{portal}/tar.gz/%{portal_commit}#/%{portal}-%{portal_commit}.tar.gz
ExclusiveArch:  x86_64 aarch64

BuildRequires:  gcc gcc-c++ meson jq systemd-rpm-macros stb_image_resize2-static
BuildRequires:  pkgconfig(wlroots-0.20) >= 0.20.1
BuildRequires:  pkgconfig(wayland-protocols) >= 1.47
BuildRequires:  pkgconfig(wayland-server) pkgconfig(wayland-client) pkgconfig(wayland-scanner)
BuildRequires:  pkgconfig(wayland-egl) pkgconfig(egl) pkgconfig(glesv2) pkgconfig(gbm)
BuildRequires:  pkgconfig(libinput) pkgconfig(libeis-1.0) pkgconfig(libudev) pkgconfig(libsystemd)
BuildRequires:  pkgconfig(libdrm) >= 2.4.129
BuildRequires:  pkgconfig(libdisplay-info) pkgconfig(xkbcommon) pkgconfig(pixman-1)
BuildRequires:  pkgconfig(xcb) pkgconfig(xcb-ewmh) pkgconfig(xcb-icccm) pkgconfig(xcb-shape) pkgconfig(xcb-randr)
BuildRequires:  pkgconfig(lcms2) pkgconfig(jemalloc) pkgconfig(tomlplusplus) pkgconfig(nlohmann_json)
BuildRequires:  pkgconfig(sdbus-c++) pkgconfig(libpipewire-0.3)
BuildRequires:  pkgconfig(glib-2.0) pkgconfig(fontconfig) pkgconfig(freetype2)
BuildRequires:  pkgconfig(cairo) pkgconfig(cairo-ft) pkgconfig(pango) pkgconfig(pangocairo) pkgconfig(pangoft2) pkgconfig(harfbuzz)
BuildRequires:  pkgconfig(libei-1.0) /usr/bin/dbus-run-session
Requires:       xorg-x11-server-Xwayland default-fonts-core-sans

%description
Umbriel is a standalone Wayland compositor with a scrolling layout,
Xwayland support, and a display-manager session launcher.

%package -n %{portal}
Summary:        Umbriel portal backend and graphical screen-sharing picker
Requires:       xdg-desktop-portal pipewire

%description -n %{portal}
Provides ScreenCast, Screenshot, InputCapture and GlobalShortcuts on
Umbriel. Includes the share picker and D-Bus activation files.

%prep
%autosetup -p1 -n %{name}-%{commit} -a1
cp -p umbrielfx/LICENSE LICENSE.umbrielfx
# Never publish a backend other than the one tested with this compositor.
jq -e --arg rev '%{portal_commit}' \
    '.nodes[.nodes.root.inputs["%{portal}"]].locked | .owner == "noctalia-dev" and .repo == "%{portal}" and .rev == $rev' flake.lock

%build
%meson -Dtests=disabled -Dharness=disabled
%meson_build
pushd %{portal}-%{portal_commit}
%meson -Dpicker=true -Dtests=true
%meson_build
popd

%install
%meson_install
pushd %{portal}-%{portal_commit}
%meson_install
popd
install -d %{buildroot}{%{bash_completions_dir},%{zsh_completions_dir},%{fish_completions_dir}}
%{buildroot}%{_bindir}/umbriel completions bash > %{buildroot}%{bash_completions_dir}/umbriel
%{buildroot}%{_bindir}/umbriel completions zsh > %{buildroot}%{zsh_completions_dir}/_umbriel
%{buildroot}%{_bindir}/umbriel completions fish > %{buildroot}%{fish_completions_dir}/umbriel.fish

%check
%{buildroot}%{_bindir}/umbriel config validate -c examples/config.toml
pushd %{portal}-%{portal_commit}
%meson_test
popd

%files
%license LICENSE LICENSE.umbrielfx
%doc README.md
%{_bindir}/umbriel
%{_bindir}/start-umbriel
%{_datadir}/umbriel/
%{_datadir}/wayland-sessions/umbriel.desktop
%{_userunitdir}/umbriel.service
%{_userunitdir}/umbriel-*.target
%dir %{_prefix}/lib/dinit.d
%dir %{_prefix}/lib/dinit.d/user
%{_prefix}/lib/dinit.d/user/umbriel*
%{bash_completions_dir}/umbriel
%{fish_completions_dir}/umbriel.fish
%{zsh_completions_dir}/_umbriel

%files -n %{portal}
%license %{portal}-%{portal_commit}/LICENSE
%{_libexecdir}/%{portal}
%{_libexecdir}/umbriel-share-picker
%{_datadir}/%{portal}/
%{_datadir}/xdg-desktop-portal/portals/umbriel.portal
%{_datadir}/xdg-desktop-portal/umbriel-portals.conf
%{_datadir}/dbus-1/services/org.freedesktop.impl.portal.desktop.umbriel.service
%{_userunitdir}/%{portal}.service

%changelog
%autochangelog
