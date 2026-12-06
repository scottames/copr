#!/usr/bin/env bash
# Run inside a fresh, native Fedora container. With no RPM directory, test
# the public COPR exactly as a client sees it (including its runtime repo).
set -euo pipefail
components=(noctalia umbriel xdg-desktop-portal-umbriel luciole noctalia-greeter)
root=$(mktemp -d)
trap 'rm -rf "$root"' EXIT
release=$(rpm -E '%fedora')
repos=()
packages=()
rpms=()
if [[ $# == 0 ]]; then
  dnf -y copr enable scottames/noctalia
  packages=("${components[@]}" noctalia-desktop)
else
  dir=$(realpath "$1")
  dnf -y install createrepo_c
  createrepo_c "$dir"
  repos=(--repofrompath="pr,file://$dir" --setopt=pr.gpgcheck=0)
  # On later component-only PRs, resolve unchanged packages from the
  # published suite. The initial PR supplies every package locally.
  rpms=("$dir"/*.rpm)
  if (( ${#rpms[@]} < 6 )); then dnf -y copr enable scottames/noctalia; fi
  dnf -y copr enable scottames/ghostty
  packages=("${rpms[@]}")
fi

install_into() {
  dnf -y --use-host-config --releasever="$release" --installroot="$root" \
    --setopt=install_weak_deps=False "${repos[@]}" install "$@"
}

for pkg in "${packages[@]}"; do
  name=$pkg
  if [[ $pkg == *.rpm ]]; then name=$(rpm -qp --qf '%{NAME}' "$pkg"); fi
  [[ $name != noctalia-desktop ]] || continue
  install_into "$pkg"
  rpm --root "$root" -q "$name"
  for other in "${components[@]}" noctalia-desktop ghostty; do
    if [[ $other != "$name" ]] && rpm --root "$root" -q --quiet "$other"; then
      echo "$name pulled in $other" >&2
      exit 1
    fi
  done
  # Each standalone install starts with an empty RPM database.
  rm -rf "$root"
  mkdir "$root"
done

install_into noctalia-desktop "${rpms[@]}"
rpm --root "$root" -q noctalia-desktop "${components[@]}" ghostty
suite=/usr/share/noctalia-desktop/xdg
check_config() {
  chroot "$root" env HOME=/root XDG_CONFIG_DIRS="$suite:/etc/xdg" umbriel config validate
}
check_config | grep -Fx "config: ok ($suite/umbriel/config.toml)"
mkdir -p "$root/root/.config/umbriel"
cat > "$root/root/.config/umbriel/config.toml" <<EOF
[include]
files = ["$suite/umbriel/config.toml"]
[keybinds]
"Mod+Return" = { action = "spawn foot", repeat = false }
EOF
check_config | grep -Fx 'config: ok (/root/.config/umbriel/config.toml)'
portal="$root/usr/share/xdg-desktop-portal"
grep -Fx 'org.freedesktop.impl.portal.FileChooser=luciole;gtk' "$portal/umbriel-portals.conf"
grep -Eq '^default=umbriel(;|$)' "$portal/umbriel-portals.conf"
test -x "$root/usr/libexec/umbriel-share-picker"
test -x "$root/usr/libexec/gvfsd-trash"
test -f "$root/usr/share/wayland-sessions/noctalia.desktop"
test -f "$root/usr/share/wayland-sessions/umbriel.desktop"
