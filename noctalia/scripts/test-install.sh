#!/usr/bin/env bash
# Check the published COPR, including its declared Ghostty runtime repository.
set -euo pipefail
cd "$(dirname "$0")/../.."
exec bash scripts/test-rpm-installs.sh noctalia --published \
  noctalia umbriel xdg-desktop-portal-umbriel luciole noctalia-greeter noctalia-desktop
