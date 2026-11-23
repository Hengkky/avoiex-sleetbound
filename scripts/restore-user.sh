#!/usr/bin/env bash
set -euo pipefail

BACKUP_ROOT="${XDG_DATA_HOME:-$HOME/.local/share}/avoiex-sleetbound/backups"
BACKUP=${1:-$(readlink -f "$BACKUP_ROOT/latest" 2>/dev/null || true)}

[[ -n "$BACKUP" && -d "$BACKUP" ]] || { echo "Backup not found" >&2; exit 1; }
[[ -f "$BACKUP/manifest.tsv" ]] || { echo "Invalid backup: $BACKUP" >&2; exit 1; }

while IFS=$'\t' read -r target had_original; do
    [[ -n "$target" ]] || continue
    if [[ $had_original == 1 ]]; then
        [[ -f "$BACKUP/files$target" ]] || {
            echo "Missing backup for $target" >&2
            exit 1
        }
        cp -a -- "$BACKUP/files$target" "$target"
        printf 'restored: %s\n' "$target"
    else
        rm -f -- "$target"
        printf 'removed installed file: %s\n' "$target"
    fi
done < <(tac "$BACKUP/manifest.tsv")

echo "Restore complete. Restart affected applications manually."
