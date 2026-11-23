#!/usr/bin/env bash
set -euo pipefail

if [[ ${EUID:-$(id -u)} -ne 0 ]]; then
    echo "Run with sudo: sudo $0 [backup-directory]" >&2
    exit 1
fi

BACKUP_ROOT="/var/backups/avoiex-sleetbound-grub"
TARGET="/boot/grub/themes/avoiex-sleetbound"
DEFAULTS="/etc/default/grub"
GRUB_CFG="/boot/grub/grub.cfg"
BACKUP=${1:-$(readlink -f "$BACKUP_ROOT/latest" 2>/dev/null || true)}

[[ -n "$BACKUP" && -d "$BACKUP" ]] || { echo "Backup not found" >&2; exit 1; }
[[ -s "$BACKUP/etc-default-grub" && -s "$BACKUP/grub.cfg" ]] || { echo "Backup is incomplete" >&2; exit 1; }

STAMP=$(date +%Y%m%d-%H%M%S)
SAFETY="$BACKUP_ROOT/pre-restore-$STAMP"
mkdir -p -- "$SAFETY"
cp -a -- "$DEFAULTS" "$SAFETY/etc-default-grub"
cp -a -- "$GRUB_CFG" "$SAFETY/grub.cfg"

if [[ -e "$TARGET" ]]; then mv -- "$TARGET" "$SAFETY/avoiex-sleetbound"; fi
if [[ -d "$BACKUP/theme-before" ]]; then
    mkdir -p -- "$TARGET"
    cp -R --no-preserve=mode,ownership,timestamps -- "$BACKUP/theme-before/." "$TARGET/"
fi

cp -a -- "$BACKUP/etc-default-grub" "$DEFAULTS"
cp -a -- "$BACKUP/grub.cfg" "$GRUB_CFG"
if command -v grub-script-check >/dev/null; then grub-script-check "$GRUB_CFG"; fi

echo "Previous GRUB configuration restored. Safety backup: $SAFETY"
echo "The system was not rebooted."
