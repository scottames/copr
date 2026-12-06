Name:           luciole
Version:        1.0.0
Release:        %autorelease
Summary:        Native Wayland file manager and file chooser
License:        MIT
URL:            https://github.com/noctalia-dev/luciole
Source0:        %{url}/archive/v%{version}/%{name}-%{version}.tar.gz
ExclusiveArch:  x86_64 aarch64

BuildRequires:  gcc gcc-c++ meson desktop-file-utils stb_image_resize2-static
BuildRequires:  pkgconfig(wayland-protocols) >= 1.49
BuildRequires:  pkgconfig(wayland-scanner) pkgconfig(wayland-client) pkgconfig(wayland-cursor) pkgconfig(wayland-egl)
BuildRequires:  pkgconfig(egl) pkgconfig(glesv2) pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(glib-2.0) pkgconfig(gio-2.0) pkgconfig(gio-unix-2.0)
BuildRequires:  pkgconfig(libcurl) pkgconfig(libxml-2.0) pkgconfig(gdk-pixbuf-2.0)
BuildRequires:  pkgconfig(fontconfig) pkgconfig(freetype2) pkgconfig(cairo) pkgconfig(cairo-ft)
BuildRequires:  pkgconfig(pango) pkgconfig(pangocairo) pkgconfig(pangoft2) pkgconfig(harfbuzz)
BuildRequires:  pkgconfig(librsvg-2.0) pkgconfig(libpng) pkgconfig(libarchive) pkgconfig(liblzma)
BuildRequires:  pkgconfig(libacl) pkgconfig(tomlplusplus) pkgconfig(nlohmann_json)
Requires:       gvfs xdg-desktop-portal shared-mime-info adwaita-icon-theme
Requires:       gsettings-desktop-schemas dconf default-fonts-core-sans

%description
Browse local files and the GVfs Trash on Wayland. Luciole also provides
a D-Bus activated file manager and an XDG FileChooser portal backend.

%prep
%autosetup -p1

%build
%meson -Dbuild_revision=v%{version} -Dwerror=false -Dtests=disabled
%meson_build

%install
%meson_install

%check
%{buildroot}%{_bindir}/luciole --version
desktop-file-validate %{buildroot}%{_datadir}/applications/*.desktop

%files
%license %{_datadir}/licenses/luciole/
%doc README.md
%{_bindir}/luciole
%{_datadir}/luciole/
%{_datadir}/applications/dev.noctalia.luciole*.desktop
%{_datadir}/icons/hicolor/scalable/apps/dev.noctalia.luciole.svg
%{_datadir}/dbus-1/services/dev.noctalia.luciole.FileManager1.service
%{_datadir}/dbus-1/services/org.freedesktop.impl.portal.desktop.luciole.service
%{_datadir}/xdg-desktop-portal/portals/luciole.portal
%{bash_completions_dir}/luciole
%{fish_completions_dir}/luciole.fish
%{zsh_completions_dir}/_luciole

%changelog
%autochangelog
