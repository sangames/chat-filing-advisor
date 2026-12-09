#!/bin/sh
# Convert a screen recording into a README-sized GIF (needs ffmpeg).
# Usage: demo/make-gif.sh recording.mov docs/demo.gif [start_seconds] [duration_seconds]
set -e
in="$1"; out="${2:-docs/demo.gif}"; start="${3:-0}"; dur="${4:-60}"
mkdir -p "$(dirname "$out")"
ffmpeg -y -ss "$start" -t "$dur" -i "$in" \
  -vf "fps=10,scale=900:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer" \
  -loop 0 "$out"
ls -lh "$out"
