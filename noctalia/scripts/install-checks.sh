# shellcheck shell=bash
# These arrays are consumed by scripts/test-rpm-installs.sh.
# shellcheck disable=SC2034
runtime_coprs=(scottames/ghostty)
# shellcheck disable=SC2034
also_install=(noctalia-desktop)

check_installed() {
  local root=$1 name=$2 other
  local components=(noctalia umbriel xdg-desktop-portal-umbriel luciole noctalia-greeter)
  if [[ $name != noctalia-desktop ]]; then
    for other in "${components[@]}" noctalia-desktop ghostty; do
      if [[ $other != "$name" ]] && rpm --root "$root" -q --quiet "$other"; then
        echo "$name pulled in $other" >&2
        return 1
      fi
    done
    return 0
  fi

  rpm --root "$root" -q "${components[@]}" ghostty
  local suite=/usr/share/noctalia-desktop/xdg
  local validate=(chroot "$root" env HOME=/root "XDG_CONFIG_DIRS=$suite:/etc/xdg" umbriel config validate)
  "${validate[@]}" | grep -Fx "config: ok ($suite/umbriel/config.toml)"
  mkdir -p "$root/root/.config/umbriel"
  cat > "$root/root/.config/umbriel/config.toml" <<EOF
[include]
files = ["$suite/umbriel/config.toml"]
[keybinds]
"Mod+Return" = { action = "spawn foot", repeat = false }
EOF
  "${validate[@]}" | grep -Fx 'config: ok (/root/.config/umbriel/config.toml)'
  local portal="$root/usr/share/xdg-desktop-portal/umbriel-portals.conf"
  grep -Fx 'org.freedesktop.impl.portal.FileChooser=luciole;gtk' "$portal"
  grep -Eq '^default=umbriel(;|$)' "$portal"
  test -x "$root/usr/libexec/umbriel-share-picker"
  test -x "$root/usr/libexec/gvfsd-trash"
  test -f "$root/usr/share/wayland-sessions/noctalia.desktop"
  test -f "$root/usr/share/wayland-sessions/umbriel.desktop"
}
