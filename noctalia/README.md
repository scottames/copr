# Noctalia

[![Powered by Copr](https://img.shields.io/badge/Powered_by-COPR-blue?style=flat-square)](https://copr.fedorainfracloud.org/coprs/scottames/noctalia/)
[![Copr build status](https://copr.fedorainfracloud.org/coprs/scottames/noctalia/package/noctalia-desktop/status_image/last_build.png)](https://copr.fedorainfracloud.org/coprs/scottames/noctalia/package/noctalia-desktop/)

## About

[Noctalia](https://docs.noctalia.dev/) packaged for Fedora. The
[Copr project](https://copr.fedorainfracloud.org/coprs/scottames/noctalia/)
lists the current Fedora releases, architectures, and builds.

## Packages

| Package | What it installs |
| --- | --- |
| `noctalia-desktop` | The **Umbriel (Noctalia)** login session, all components below, and [Ghostty](https://copr.fedorainfracloud.org/coprs/scottames/ghostty/). |
| [`noctalia`](https://github.com/noctalia-dev/noctalia) | The desktop shell. A newer Fedora RPM can also satisfy this dependency. |
| [`umbriel`](https://github.com/noctalia-dev/umbriel) | The compositor and its standalone **Umbriel** login session. |
| [`xdg-desktop-portal-umbriel`](https://github.com/noctalia-dev/xdg-desktop-portal-umbriel) | The Umbriel screen-sharing backend and picker. |
| [`luciole`](https://github.com/noctalia-dev/luciole) | The file manager, file chooser, and Trash through GVfs. |
| [`noctalia-greeter`](https://github.com/noctalia-dev/noctalia-greeter) | The optional greetd login screen and its own compositor. |

### Bugs

- Report application bugs to the upstream repository linked above.
- Report packaging or session integration bugs to [this GitHub project](https://github.com/scottames/copr/issues).

## Installation

1. Enable the Copr repository:

   ```bash
   sudo dnf copr enable scottames/noctalia
   ```

2. Install the desktop, or substitute an individual package from the table:

   ```bash
   sudo dnf install noctalia-desktop
   ```

3. Log out and select a session in your display manager:

   - **Umbriel** starts the standalone compositor. The `umbriel` package provides this session.
   - **Umbriel (Noctalia)** starts Umbriel with the Noctalia shell and the suite defaults.
     This session requires `noctalia-desktop`. Super+Enter opens Ghostty, Luciole handles
     file dialogs, and Umbriel handles screen sharing.

To override the terminal binding, see [Umbriel's configuration guide](https://github.com/noctalia-dev/umbriel/blob/main/docs/user/configuration.md#include).
The suite defaults file is `/usr/share/noctalia-desktop/xdg/umbriel/config.toml`.

### Optional greeter

Installation preserves your display manager and Fedora PAM configuration.
To opt in, set the following in `/etc/greetd/config.toml` before switching
to `greetd.service`:

```toml
[default_session]
command = "/usr/bin/noctalia-greeter-session"
user = "greetd"
```

See the [upstream greeter guide](https://github.com/noctalia-dev/noctalia-greeter/blob/main/docs/user/installation.md) for appearance and state setup. On Fedora, the state directory belongs to `greetd`.
