%global debug_package %{nil}

Name:           darkline
# Keep each architecture's version and checksum together for Renovate.
%ifarch x86_64
%global upstream_arch x64
%global upstream_rpm_sha256 5c05406f1b31998c05472196b1e5935c704140d0e441602b8da7dc834ca1c2dc
Version:        1.10.12
%endif
%ifarch aarch64
%global upstream_arch arm64
%global upstream_rpm_sha256 294e94b95d7065fcf3382ca5889fa2e773d30b9bdbb3d7aeee745978e049f968
Version:        1.10.12
%endif
Release:        1%{?dist}
Summary:        PDF reader and editor with OCR and a command-line interface

License:        MIT OR Apache-2.0
URL:            https://anoma.ly/darkline
# Include both payloads in the SRPM so COPR can rebuild it on either architecture.
Source0:        https://github.com/anomalyco/darkline/releases/download/v%{version}/%{name}-%{version}-linux-x64.rpm
Source1:        https://github.com/anomalyco/darkline/releases/download/v%{version}/%{name}-%{version}-linux-arm64.rpm
Source2:        https://raw.githubusercontent.com/anomalyco/darkline/v%{version}/LICENSE-MIT
Source3:        https://raw.githubusercontent.com/anomalyco/darkline/v%{version}/LICENSE-APACHE

%ifarch x86_64
%global upstream_rpm %{SOURCE0}
%else
%global upstream_rpm %{SOURCE1}
%endif

ExclusiveArch:  x86_64 aarch64

BuildRequires:  bsdtar
BuildRequires:  coreutils
BuildRequires:  desktop-file-utils
BuildRequires:  gawk
BuildRequires:  rpm

# Rune loads these libraries at runtime, outside automatic ELF dependency detection.
Requires:       hicolor-icon-theme
Requires:       libfontconfig.so.1()(64bit)
Requires:       libxkbcommon.so.0()(64bit)
Recommends:     libvulkan.so.1()(64bit)
Recommends:     libwayland-client.so.0()(64bit)
Recommends:     libxkbcommon-x11.so.0()(64bit)
Recommends:     libX11.so.6()(64bit)
Recommends:     libX11-xcb.so.1()(64bit)
Recommends:     libXcursor.so.1()(64bit)
Recommends:     xdg-desktop-portal

%description
Darkline is a native PDF reader and editor for markup, forms, page editing,
and OCR. It includes the Darkline desktop app and the darkline CLI, which also
provides an MCP server.

This COPR package republishes the official upstream GitHub Release RPM so
Fedora can install and update Darkline through DNF. It does not rebuild
Darkline from source.

%prep
%setup -q -c -T
set -o pipefail
echo '%{upstream_rpm_sha256}  %{upstream_rpm}' | sha256sum -c -
test "$(rpm -qp --qf '%%{NAME}' %{upstream_rpm})" = "%{name}"
test "$(rpm -qp --qf '%%{VERSION}' %{upstream_rpm})" = "%{version}"
test "$(rpm -qp --qf '%%{ARCH}' %{upstream_rpm})" = "%{_arch}"
rpmkeys --define '_pkgverify_level digest' --checksig %{upstream_rpm}

# Accept only regular files and directories before extracting the pinned RPM.
rpm -qp --qf '[%%{FILEMODES:octal}\t%%{FILENAMES}\n]' %{upstream_rpm} | awk '
    $1 ~ /^10[0-7]{4}$/ || $1 ~ /^4[0-7]{4}$/ { next }
    { print "ERROR: unsafe upstream RPM entry: " $2 > "/dev/stderr"; bad = 1 }
    END { exit bad }
'
mkdir payload
rpm2cpio %{upstream_rpm} | bsdtar -xf - -C payload \
    --no-same-owner --no-same-permissions

%build
# Upstream binary RPM repackaging; nothing to build.

%install
install -D -m 0755 payload/usr/bin/darkline %{buildroot}%{_bindir}/darkline
install -D -m 0755 payload/usr/bin/darkline-desktop %{buildroot}%{_bindir}/darkline-desktop
install -D -m 0644 payload/usr/share/applications/anomaly.darkline.desktop \
    %{buildroot}%{_datadir}/applications/anomaly.darkline.desktop
for size in 16 24 32 36 48 64 128 256 512; do
    icon="icons/hicolor/${size}x${size}/apps/anomaly.darkline.png"
    install -D -m 0644 "payload/usr/share/$icon" "%{buildroot}%{_datadir}/$icon"
done
install -D -m 0644 payload/usr/share/icons/hicolor/scalable/apps/anomaly.darkline.svg \
    %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/anomaly.darkline.svg
install -D -m 0644 %{SOURCE2} %{buildroot}%{_licensedir}/%{name}/LICENSE-MIT
install -D -m 0644 %{SOURCE3} %{buildroot}%{_licensedir}/%{name}/LICENSE-APACHE

%check
test "$(%{buildroot}%{_bindir}/darkline --version)" = "%{name} %{version}"
test -x %{buildroot}%{_bindir}/darkline-desktop
desktop-file-validate %{buildroot}%{_datadir}/applications/anomaly.darkline.desktop
grep -qx 'Exec=darkline-desktop %%F' \
    %{buildroot}%{_datadir}/applications/anomaly.darkline.desktop

%files
%license %{_licensedir}/%{name}/LICENSE-MIT
%license %{_licensedir}/%{name}/LICENSE-APACHE
%{_bindir}/darkline
%{_bindir}/darkline-desktop
%{_datadir}/applications/anomaly.darkline.desktop
%{_datadir}/icons/hicolor/*/apps/anomaly.darkline.png
%{_datadir}/icons/hicolor/scalable/apps/anomaly.darkline.svg

%changelog
%autochangelog
