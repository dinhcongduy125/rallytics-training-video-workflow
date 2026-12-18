#!/usr/bin/env bash
# Cuts a contact sheet of 12 frames from a drill clip, plus an optional close-up of one area,
# so a coach can check the movement frame by frame against the drill card (gate 4 of the pipeline).
# Usage: frame_sheet.sh clip.mp4 out.png [crop=W:H:X:Y]
set -euo pipefail
clip="$1"; out="$2"; crop="${3:-}"
dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$clip")
fps=$(awk -v d="$dur" 'BEGIN { printf "%.3f", 12 / d }')
ffmpeg -v error -y -i "$clip" -vf "fps=$fps,scale=200:-1,tile=6x2" -frames:v 1 "$out"
if [ -n "$crop" ]; then
  ffmpeg -v error -y -i "$clip" -vf "fps=2,$crop,tile=5x2" -frames:v 1 "${out%.png}-closeup.png"
fi
