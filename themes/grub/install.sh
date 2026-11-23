#!/usr/bin/env bash
set -euo pipefail

if [[ ${EUID:-$(id -u)} -ne 0 ]]; then
    echo "Run with sudo: sudo $0" >&2
    exit 1
fi

SOURCE=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
TARGET="/boot/grub/themes/avoiex-sleetbound"
DEFAULTS="/etc/default/grub"
GRUB_CFG="/boot/grub/grub.cfg"
BACKUP_ROOT="/var/backups/avoiex-sleetbound-grub"
STAMP=$(date +%Y%m%d-%H%M%S)
BACKUP="$BACKUP_ROOT/$STAMP"
STAGE="/boot/grub/themes/.avoiex-sleetbound-$STAMP"
THEME_LINE='GRUB_THEME="/boot/grub/themes/avoiex-sleetbound/theme.txt"'
FONT_LINE='GRUB_FONT="/boot/grub/themes/avoiex-sleetbound/font.pf2"'
changed=0

files=(background.png font.pf2 selected_c.png selected_e.png selected_w.png theme.txt)
for file in "${files[@]}"; do
    [[ -s "$SOURCE/$file" ]] || { echo "Prepare the GRUB assets first; missing $file" >&2; exit 1; }
done
[[ -f "$DEFAULTS" && -f "$GRUB_CFG" ]] || { echo "GRUB configuration was not found" >&2; exit 1; }
command -v grub-mkconfig >/dev/null || { echo "grub-mkconfig is unavailable" >&2; exit 1; }

rollback() {
    local rc=$?
    trap - ERR
    if (( changed )); then
        cp -a -- "$BACKUP/etc-default-grub" "$DEFAULTS"
        cp -a -- "$BACKUP/grub.cfg" "$GRUB_CFG"
        if [[ -e "$TARGET" ]]; then
            mv -- "$TARGET" "$BACKUP/failed-installed-theme"
        fi
        if [[ -d "$BACKUP/theme-before" ]]; then
            mkdir -p -- "$TARGET"
            cp -R --no-preserve=mode,ownership,timestamps -- "$BACKUP/theme-before/." "$TARGET/"
        fi
    fi
    if [[ -d "$STAGE" ]]; then
        mv -- "$STAGE" "$BACKUP/failed-stage"
    fi
    echo "Installation failed; previous GRUB files were restored." >&2
    exit "$rc"
}
trap rollback ERR

mkdir -p -- "$BACKUP_ROOT" "$BACKUP" "$STAGE"
cp -a -- "$DEFAULTS" "$BACKUP/etc-default-grub"
cp -a -- "$GRUB_CFG" "$BACKUP/grub.cfg"

for file in "${files[@]}"; do cp -- "$SOURCE/$file" "$STAGE/$file"; done
printf '%s\n' 'Managed by Avoiex Sleetbound' > "$STAGE/.avoiex-managed"

changed=1
if [[ -e "$TARGET" ]]; then mv -- "$TARGET" "$BACKUP/theme-before"; fi
mv -- "$STAGE" "$TARGET"

replace_or_append() {
    local key=$1 line=$2
    if grep -qE "^${key}=" "$DEFAULTS"; then
        sed -i "s|^${key}=.*|$line|" "$DEFAULTS"
    else
        printf '%s\n' "$line" >> "$DEFAULTS"
    fi
}

replace_or_append GRUB_THEME "$THEME_LINE"
replace_or_append GRUB_FONT "$FONT_LINE"
grub-mkconfig -o "$GRUB_CFG"

grep -qF 'avoiex-sleetbound/theme.txt' "$GRUB_CFG"
grep -qF 'avoiex-sleetbound/font.pf2' "$GRUB_CFG"
if command -v grub-script-check >/dev/null; then grub-script-check "$GRUB_CFG"; fi
ln -sfnT -- "$BACKUP" "$BACKUP_ROOT/latest"

trap - ERR
echo "Avoiex Sleetbound GRUB installed. Backup: $BACKUP"
echo "The system was not rebooted."
