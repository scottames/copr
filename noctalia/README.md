# Noctalia on Fedora

On Fedora 44 or 45 (x86_64 or aarch64):

```sh
sudo dnf copr enable scottames/noctalia
sudo dnf install noctalia-desktop
```

Log out and select **Noctalia** in your display manager. This starts Umbriel
and the Noctalia shell. Super+Enter opens Ghostty. Luciole handles file dialogs
and Umbriel provides the screen-sharing picker. **Umbriel** still starts the
standalone compositor with its own defaults.

## Individual packages

Install any of these with `sudo dnf install NAME`. None requires the suite.

| Name | Includes |
| --- | --- |
| `noctalia` | The stable Wayland shell. DNF may select a newer Fedora build. |
| `umbriel` | Compositor, `start-umbriel`, defaults and Wayland session. |
| `xdg-desktop-portal-umbriel` | Umbriel portal backend and share picker. |
| `luciole` | File manager, FileChooser backend and GVfs Trash. |
| `noctalia-greeter` | Greeter and its dedicated greetd compositor. |

Luciole does not change portal selection in another desktop. In that desktop's
`portals.conf`, select `org.freedesktop.impl.portal.FileChooser=luciole;gtk` in
`[preferred]`, retaining its other preferences.

## Change Super+Enter

Umbriel reads the **first** config it finds. If you have
`~/.config/umbriel/config.toml`, it takes precedence over the suite fallback.
To follow suite defaults and override a single key, use:

```toml
[include]
files = ["/usr/share/noctalia-desktop/xdg/umbriel/config.toml"]

[keybinds]
"Mod+Return" = { action = "spawn foot", repeat = false }
```

Use a terminal you have installed. If you already have an `[include]` table,
edit its `files` list. The suite file already includes `/usr/share/umbriel/config.toml`;
do not include the upstream file a second time. `umbriel config validate` checks
your config. Package upgrades do not write into your home directory.

## Opt into the greeter

Installing the RPM leaves your display manager and Fedora PAM files alone.
To use greetd, set its `[default_session]` in `/etc/greetd/config.toml`:

```toml
[default_session]
command = "/usr/bin/noctalia-greeter-session"
user = "greetd"
```

The RPM's tmpfiles rule uses Fedora's `greetd` account for
`/var/lib/noctalia-greeter`. To initialize appearance settings, run
`sudo env GREETER_USER=greetd noctalia-greeter-apply-appearance --setup-system`.
Keep Fedora's PAM stack. When ready to switch for the next boot, disable your
current display manager and enable `greetd.service`.

## COPR setup and first build

- **Project**
  - Create `scottames/noctalia` with Fedora 44 and 45, each on x86_64 and aarch64.
  - Add `copr://scottames/ghostty` as a **runtime** project dependency so DNF enables it with this COPR.
- **Source entries**
  - Use Git SCM source `https://github.com/scottames/copr.git`, subdirectory `noctalia`, source build method `rpkg`, and the named spec for each entry.
  - `noctalia` → `noctalia.spec` (based on [Fedora's F45 spec](https://src.fedoraproject.org/rpms/noctalia/raw/f45/f/noctalia.spec)).
  - `umbriel` → `umbriel.spec` (also builds `xdg-desktop-portal-umbriel`).
  - `luciole` → `luciole.spec`.
  - `noctalia-greeter` → `noctalia-greeter.spec`.
  - `noctalia-desktop` → `noctalia-desktop.spec`.
- **Build order**
  - After PR CI passes, build all five entries at the tested PR commit. Use `main` for subsequent post-merge builds.
  - After publishing, run `bash noctalia/test-install.sh` in a fresh root Fedora container on each target. With no arguments it enables only the suite COPR and tests the published install by name.
- **Session acceptance**
  - Log in with SELinux enforcing. Check shell startup, Super+Enter, a portal file dialog, screen sharing, lock/unlock, and logout.
  - Set a user keybinding, upgrade, and confirm it still works. Select standalone Umbriel to check its defaults separately.
  - Test greetd separately after opting in. Select Noctalia in the greeter and log in.

Renovate tracks independent stable releases of the shell and Luciole, and
stable greeter tags. The weekly snapshot PR pins Umbriel's `cachix` commit
and its locked portal together. `0~git…` sorts below a stable release. Only
bump the desktop RPM when session files or suite dependencies change.
