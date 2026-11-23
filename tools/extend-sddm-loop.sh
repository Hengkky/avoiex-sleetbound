#!/usr/bin/env bash
set -euo pipefail

INPUT=${1:-}
OUTPUT=${2:-}
REPEATS=${3:-12}

if [[ -z "$INPUT" || -z "$OUTPUT" || ! -f "$INPUT" ]]; then
    echo "Usage: $0 short-loop.mp4 extended-loop.mp4 [repeat-count]" >&2
    exit 1
fi
[[ $REPEATS =~ ^[1-9][0-9]*$ ]] || { echo "Repeat count must be a positive integer" >&2; exit 1; }
command -v ffmpeg >/dev/null || { echo "ffmpeg is required" >&2; exit 1; }
command -v ffprobe >/dev/null || { echo "ffprobe is required" >&2; exit 1; }

LIST=$(mktemp)
trap 'rm -f -- "$LIST"' EXIT
INPUT_ABS=$(realpath -- "$INPUT")

for ((i = 0; i < REPEATS; i++)); do
    escaped=${INPUT_ABS//\'/\'\\\'\'}
    printf "file '%s'\n" "$escaped" >> "$LIST"
done

ffmpeg -hide_banner -loglevel warning -y \
    -f concat -safe 0 -i "$LIST" -map 0:v:0 -an -c copy -movflags +faststart "$OUTPUT"

ffprobe -v error \
    -show_entries stream=codec_name,width,height,pix_fmt,r_frame_rate,nb_frames \
    -show_entries format=duration,size -of default=nw=1 "$OUTPUT"

echo "Continuous SDDM stream created: $OUTPUT"
