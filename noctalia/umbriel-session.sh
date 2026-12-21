#!/bin/sh
# Run inside umbriel.service, retaining its readiness and shutdown ordering.
if systemctl --user --quiet is-active noctalia-desktop-session.scope; then
    export XDG_CONFIG_DIRS="/usr/share/noctalia-desktop/xdg:${XDG_CONFIG_DIRS:-/etc/xdg}"
    exec /usr/bin/umbriel -s /usr/bin/noctalia
fi
exec /usr/bin/umbriel
