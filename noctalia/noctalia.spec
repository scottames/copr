Name:           noctalia
Version:        5.8.0
Release:        %autorelease
ExclusiveArch:  x86_64 aarch64
Summary:        A sleek, customizable desktop shell crafted for Wayland

# The main source code is MIT.  Other licenses:
# Apache-2.0:
#   third_party/material_color_utilities
# BSD-3-Clause:
#   protocols/hyprland-focus-grab-v1.xml
#   protocols/hyprland-toplevel-mapping-v1.xml
# HPND-sell-variant:
#   protocols/text-input-unstable-v3.xml
#   protocols/wlr-data-control-unstable-v1.xml
#   protocols/wlr-foreign-toplevel-management-unstable-v1.xml
#   protocols/wlr-gamma-control-unstable-v1.xml
#   protocols/wlr-layer-shell-unstable-v1.xml
# LGPL-2.1-or-later:
#   protocols/org-kde-plasma-virtual-desktop.xml
# MIT:
#   assets/fonts/tabler.ttf
#   third_party/fzy
#   third_party/luau
# Apache-2.0 AND MIT:
#   third_party/wuffs
License:        Apache-2.0 AND MIT AND BSD-3-Clause AND HPND-sell-variant AND LGPL-2.1-or-later

URL:            https://github.com/noctalia-dev/noctalia
Source:         %{url}/archive/v%{version}/noctalia-%{version}.tar.gz
Source1:        noctalia.pam

BuildRequires:  meson
BuildRequires:  gcc
BuildRequires:  gcc-c++
BuildRequires:  pkgconfig(sdbus-c++)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(wayland-protocols)
BuildRequires:  pkgconfig(wayland-egl)
BuildRequires:  pkgconfig(freetype2)
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(cairo)
BuildRequires:  pkgconfig(cairo-ft)
BuildRequires:  pkgconfig(pango)
BuildRequires:  pkgconfig(pangocairo)
BuildRequires:  pkgconfig(pangoft2)
BuildRequires:  pkgconfig(harfbuzz)
BuildRequires:  pkgconfig(librsvg-2.0)
BuildRequires:  pkgconfig(xkbcommon)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  pkgconfig(gobject-2.0)
BuildRequires:  pkgconfig(gio-2.0)
BuildRequires:  pkgconfig(libsecret-1)
BuildRequires:  pkgconfig(libsodium)
BuildRequires:  pkgconfig(polkit-agent-1)
BuildRequires:  pkgconfig(polkit-gobject-1)
BuildRequires:  pkgconfig(libpipewire-0.3)
BuildRequires:  pkgconfig(wireplumber-0.5)
BuildRequires:  pkgconfig(libcurl)
BuildRequires:  pkgconfig(libqalculate)
BuildRequires:  pkgconfig(libxml-2.0)
BuildRequires:  pkgconfig(md4c)
BuildRequires:  json-static
BuildRequires:  pkgconfig(tomlplusplus)
BuildRequires:  pkgconfig(libical)
BuildRequires:  pam-devel
BuildRequires:  glibc-devel
BuildRequires:  pkgconfig(jemalloc)
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(glesv2)
BuildRequires:  stb_image_resize2-static
BuildRequires:  stb_image_write-static
BuildRequires:  pkgconfig(libwebp)
BuildRequires:  pkgconfig(libjxl)
BuildRequires:  pkgconfig(libjxl_threads)
BuildRequires:  pkgconfig(sndfile)

# Needed by plugin_git_export_test
BuildRequires:  git-core

# For desktop-file-validate command
BuildRequires:  desktop-file-utils

# For ownership of icon parent directories
Requires:       hicolor-icon-theme

# Noctalia will segfault at startup if it cannot connect to the pipewire daemon
Requires:       pipewire

# The plugin system uses git at runtime as well
Requires:       git-core

# Default sound theme
Requires:       sound-theme-freedesktop

# Provides the password-auth PAM stack.
Requires:       authselect-libs

# Optional requirements for various functionality
Recommends:     upower
Recommends:     power-profiles-daemon
Recommends:     ddcutil
Recommends:     (oo7-daemon or gnome-keyring or kf6-kwallet)
Suggests:       oo7-daemon
# dlopen-ed in src/render/core/heif_library.cpp
Recommends:     libheif.so.1()(%{__isa_bits}bit)

# Upstream has an all-or-nothing system_libraries meson option for using system
# copies of wuffs, fzy, material-color-utilities, and luau.  However, due to
# various issues they're not packaged separately yet, so we'll keep them
# bundled for now.

# Not buildable as a shared library
# https://github.com/jhawthorn/fzy/issues/151
Provides:       bundled(fzy) = 1.1

# Not buildable as a shared library, no stable ABI
# https://github.com/luau-lang/luau/issues/1100
Provides:       bundled(luau) = 0.742

# No build system, no tags, and no external contributions accepted
# https://github.com/material-foundation/material-color-utilities/issues/11
Provides:       bundled(material-color-utilities) = 1a34bd2

# Single file generated C code from a much larger project
# https://github.com/google/wuffs/blob/main/release/c/wuffs-v0.4.c
Provides:       bundled(wuffs) = 0.4.0.alpha.9

# Some packages may require their DE/environment to provide a polkit agent
Provides:     PolicyKit-authentication-agent

%description
Noctalia is a native Wayland desktop shell for people who want a polished,
configurable Linux desktop without stitching together a separate bar, launcher,
notification daemon, lock screen, wallpaper tool, and settings UI.


%prep
%autosetup -p 1

# Remove shebangs and execute permissions from template apply scripts to avoid
# rpmlint errors/warnings.
find assets/templates -type f -name '*.sh' \
    -exec sed -e '1 {/^#!/d}' -i '{}' + \
    -exec chmod -x '{}' +

# Move bundled licenses to the top level to make inclusion in %%files easier.
mv lib/assets/fonts/tabler-icons-license.txt    LICENSE.tabler
mv lib/third_party/wuffs/LICENSE-APACHE         LICENSE-Apache-2.0.wuffs
mv lib/third_party/wuffs/LICENSE-MIT            LICENSE-MIT.wuffs
mv third_party/fzy/LICENSE                      LICENSE.fzy
mv third_party/luau/LICENSE.txt                 LICENSE.luau
mv third_party/luau/lua_LICENSE.txt             LICENSE.luau_lua
mv third_party/material_color_utilities/LICENSE LICENSE.material_color_utilities


%conf
# Noctalia handles fingerprint verification separately from password PAM.
%meson -Dtests=enabled -Dpam_service=noctalia


%build
%meson_build


%install
%meson_install

install -Dpm 0644 %{SOURCE1} %{buildroot}%{_prefix}/lib/pam.d/noctalia

# shell completions
install -d -m 0755 %{buildroot}%{bash_completions_dir}
%{buildroot}%{_bindir}/noctalia completions bash > %{buildroot}%{bash_completions_dir}/noctalia
install -d -m 0755 %{buildroot}%{fish_completions_dir}
%{buildroot}%{_bindir}/noctalia completions fish > %{buildroot}%{fish_completions_dir}/noctalia.fish
install -d -m 0755 %{buildroot}%{zsh_completions_dir}
%{buildroot}%{_bindir}/noctalia completions zsh > %{buildroot}%{zsh_completions_dir}/_noctalia


%check
%meson_test

desktop-file-validate %{buildroot}%{_datadir}/applications/dev.noctalia.Noctalia.desktop


%files
%license LICENSE*
%{_bindir}/noctalia
%{_libexecdir}/noctalia
%{_prefix}/lib/pam.d/noctalia
%{_datadir}/applications/dev.noctalia.Noctalia.desktop
%{_datadir}/applications/dev.noctalia.Noctalia.Annotator.desktop
%{_datadir}/icons/hicolor/scalable/apps/noctalia.svg
%{_datadir}/noctalia
%{bash_completions_dir}/noctalia
%{fish_completions_dir}/noctalia.fish
%{zsh_completions_dir}/_noctalia


%changelog
%autochangelog
