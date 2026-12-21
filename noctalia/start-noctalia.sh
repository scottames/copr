#!/bin/sh
# The scope lives exactly as long as the upstream session launcher. This
# identifies the suite without leaving flags in a lingering user manager.
exec systemd-run --user --scope --unit=noctalia-desktop-session /usr/bin/start-umbriel
