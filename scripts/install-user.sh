#!/usr/bin/env bash
set -euo pipefail

ROOT=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd)
BACKUP_ROOT="${XDG_DATA_HOME:-$HOME/.local/share}/avoiex-sleetbound/backups"
STAMP=$(date +%Y%m%d-%H%M%S)
BACKUP="$BACKUP_ROOT/$STAMP"
MANIFEST="$BACKUP/manifest.tsv"

usage() {
    cat <<'EOF'
Usage: ./scripts/install-user.sh --all
       ./scripts/install-user.sh COMPONENT...

Components: dms kitty opencode btop starship fastfetch hypr
EOF
}

if (($# == 0)); then
    usage
    exit 1
fi

if [[ $1 == "--all" ]]; then
    components=(dms kitty opencode btop starship fastfetch hypr)
else
    components=("$@")
fi

mkdir -p -- "$BACKUP"
: > "$MANIFEST"

install_file() {
    local source=$1 target=$2 had_original=0
    [[ -f "$source" ]] || { echo "Missing source: $source" >&2; exit 1; }

    if [[ -e "$target" ]]; then
        had_original=1
        mkdir -p -- "$BACKUP/files$(dirname -- "$target")"
        cp -a -- "$target" "$BACKUP/files$target"
    fi

    mkdir -p -- "$(dirname -- "$target")"
    cp -p -- "$source" "$target"
    printf '%s\t%s\n' "$target" "$had_original" >> "$MANIFEST"
    printf 'installed: %s\n' "$target"
}

for component in "${components[@]}"; do
    case "$component" in
        dms)
            install_file "$ROOT/configs/dms/themes/avoiex-sleet.json" \
                "$HOME/.config/dms/themes/avoiex-sleet.json"
            ;;
        kitty)
            install_file "$ROOT/configs/kitty/avoiex-sleet.conf" \
                "$HOME/.config/kitty/avoiex-sleet.conf"
            ;;
        opencode)
            install_file "$ROOT/configs/opencode/themes/avoiex-sleet.json" \
                "$HOME/.config/opencode/themes/avoiex-sleet.json"
            ;;
        btop)
            install_file "$ROOT/configs/btop/themes/avoiex-sleet.theme" \
                "$HOME/.config/btop/themes/avoiex-sleet.theme"
            ;;
        starship)
            install_file "$ROOT/configs/starship/starship.toml" \
                "$HOME/.config/starship.toml"
            ;;
        fastfetch)
            install_file "$ROOT/configs/fastfetch/config.jsonc" \
                "$HOME/.config/fastfetch/config.jsonc"
            install_file "$ROOT/assets/fastfetch/avoiex-mark.png" \
                "$HOME/.config/fastfetch/avoiex-sleet.png"
            ;;
        hypr)
            install_file "$ROOT/configs/hypr/avoiex-borders.lua" \
                "$HOME/.config/hypr/avoiex-borders.lua"
            ;;
        *)
            echo "Unknown component: $component" >&2
            usage >&2
            exit 1
            ;;
    esac
done

ln -sfnT -- "$BACKUP" "$BACKUP_ROOT/latest"
echo "Backup: $BACKUP"
echo "No compositor, shell, or display manager was restarted."
echo "Read the activation notes in README.md for each component."
