#!/bin/bash
# Renders the Training tab's sound into the app. Needs numpy and ffmpeg.
# Usage: ./encode.sh TRACK.mp3   (the music's source track, see cut_track.py for where to get it)
set -euo pipefail
cd "$(dirname "$0")"
python=../../../ml/.venv/bin/python; out=../../BadmintonAnalyst/Features/Training/Resources; raw=$(mktemp -d)
trap 'rm -rf "$raw"' EXIT
track=$(cd "$(dirname "${1:?the music track (mp3)}")" && pwd)/$(basename "$1")
"$python" make_music.py "$raw"
"$python" cut_track.py "$track" "$raw"
for f in "$raw"/training_music_*.wav; do afconvert -f m4af -d aac -b 160000 "$f" "$out/$(basename "$f" .wav).m4a"; done
for f in "$raw"/training_cue_*.wav; do afconvert -f caff -d ima4 -c 1 "$f" "$out/$(basename "$f" .wav).caf"; done
