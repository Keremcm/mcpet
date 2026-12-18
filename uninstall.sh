#!/bin/sh
# Undo install.sh.
set -eu

DRY=0
for a in "$@"; do
  case $a in
    --dry-run) DRY=1 ;;
    *) echo "usage: $0 [--dry-run]" >&2; exit 2 ;;
  esac
done

run() {
  echo "+ $*"
  [ "$DRY" = 1 ] || "$@"
}

CFG=${XDG_CONFIG_HOME:-$HOME/.config}
UNIT=$CFG/systemd/user/rizelikebap.service

if command -v systemctl >/dev/null 2>&1; then
  run systemctl --user disable --now rizelikebap 2>/dev/null || true
fi
if [ -f "$UNIT" ]; then
  run rm -f "$UNIT"
  command -v systemctl >/dev/null 2>&1 && { run systemctl --user daemon-reload || true; }
fi
if [ -f "$CFG/autostart/rizelikebap.desktop" ]; then
  run rm -f "$CFG/autostart/rizelikebap.desktop"
fi

# pipx list creates state dirs under $HOME, so a dry run skips the probe and assumes pipx
if command -v pipx >/dev/null 2>&1 && { [ "$DRY" = 1 ] || pipx list --short 2>/dev/null | grep -q '^rizelikebap '; }; then
  run pipx uninstall rizelikebap
else
  run python3 -m pip uninstall -y rizelikebap || true
fi
