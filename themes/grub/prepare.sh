#!/usr/bin/env bash
set -euo pipefail

DIR=$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)
SOURCE=${1:-}

if [[ -z "$SOURCE" || ! -f "$SOURCE" ]]; then
    echo "Usage: $0 /path/to/landscape-image" >&2
    exit 1
fi

for command in ffmpeg fc-match grub-mkfont python3; do
    command -v "$command" >/dev/null || { echo "Missing dependency: $command" >&2; exit 1; }
done

MONO=$(fc-match -f '%{file}\n' 'JetBrainsMono Nerd Font Mono' | head -n 1)
CJK=$(fc-match -f '%{file}\n' 'Noto Sans CJK JP' | head -n 1)
[[ -f "$MONO" ]] || { echo "JetBrains Mono Nerd Font was not found" >&2; exit 1; }
[[ -f "$CJK" ]] || { echo "Noto Sans CJK JP was not found" >&2; exit 1; }

BASE=$(mktemp --suffix=.png)
trap 'rm -f -- "$BASE"' EXIT

ffmpeg -hide_banner -loglevel error -y -i "$SOURCE" \
    -vf "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,hue=s=0.32,colorbalance=rs=-0.16:gs=0.02:bs=0.22:rm=-0.10:gm=0.04:bm=0.16:rh=-0.05:gh=0.02:bh=0.08,eq=contrast=1.08:brightness=-0.055:gamma=0.94,vignette=PI/5" \
    -frames:v 1 "$BASE"

ffmpeg -hide_banner -loglevel error -y -i "$BASE" \
    -f lavfi -i "color=c=black@0.0:s=1920x1080,format=rgba,geq=r=0:g=0:b=0:a='255*0.42*pow(1-X/W,3)'" \
    -filter_complex "[0:v][1:v]overlay=0:0,drawbox=x=72:y=184:w=543:h=632:color=#06131e@0.88:t=fill,drawbox=x=72:y=184:w=543:h=632:color=#70c8cf@0.72:t=2,drawbox=x=72:y=184:w=543:h=4:color=#a8cae6@0.90:t=fill,drawbox=x=110:y=334:w=469:h=1:color=#a8cae6@0.32:t=fill,drawbox=x=110:y=713:w=469:h=1:color=#a8cae6@0.26:t=fill,drawtext=fontfile='$CJK':text='氷雨の旅路':x=112:y=220:fontsize=34:fontcolor=#eef8fa,drawtext=fontfile='$MONO':text='A V O I E X   /   S L E E T B O U N D':x=112:y=278:fontsize=14:fontcolor=#9cd7d2,drawtext=fontfile='$MONO':text='SELECT A DESTINATION':x=112:y=365:fontsize=17:fontcolor=#a8cae6,drawtext=fontfile='$MONO':text='A':x=122:y=426:fontsize=22:fontcolor=#eef8fa,drawtext=fontfile='$MONO':text='W':x=120:y=514:fontsize=20:fontcolor=#a8cae6,drawtext=fontfile='$MONO':text='>':x=123:y=602:fontsize=20:fontcolor=#a8cae6,drawtext=fontfile='$MONO':text='UP / DOWN select  -  ENTER boot':x=112:y=779:fontsize=13:fontcolor=#a8cae6,drawtext=fontfile='$MONO':text='AVOIEX  /  WINTER PASS':x=96:y=997:fontsize=14:fontcolor=#a8cae6" \
    -frames:v 1 -pix_fmt rgb24 "$DIR/background.png"

grub-mkfont -n "Avoiex Mono" -s 16 -o "$DIR/font.pf2" "$MONO"
"$DIR/generate-selection-assets.py" "$DIR"

ffprobe -v error -show_entries stream=width,height,pix_fmt -of default=nw=1 "$DIR/background.png"
echo "GRUB assets are ready in $DIR"
