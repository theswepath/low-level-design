#!/usr/bin/env bash
# Make a copy of a video small enough for the Google Drive connector (about 7 MB a file).
# Usage: pipeline/drive_copy.sh in.mp4 out.mp4   Fails if the copy looks different from the original.
set -euo pipefail
in="$1"; out="$2"; limit=6700000
if [ "$(stat -c %s "$in")" -le $limit ]; then cp "$in" "$out"; exit 0; fi
secs=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$in")
rate=$(python3 -c "print(int($limit * 8 * 0.97 / $secs - 80000))")
log=$(mktemp -d)
opts=(-c:v libx264 -preset medium -tune animation -b:v "$rate" -g 300 -pix_fmt yuv420p -passlogfile "$log/p")
ffmpeg -v error -y -i "$in" "${opts[@]}" -pass 1 -an -f null -
ffmpeg -v error -y -i "$in" "${opts[@]}" -pass 2 -c:a aac -ac 1 -b:a 80k -movflags +faststart "$out"
rm -rf "$log"
same=$(ffmpeg -v info -i "$out" -i "$in" -lavfi "[0:v][1:v]ssim" -an -f null - 2>&1 | grep -o "All:[0-9.]*" | cut -d: -f2)
size=$(stat -c %s "$out")
echo "drive copy: $size bytes, similarity $same"
python3 -c "import sys; sys.exit(0 if $size <= 7000000 and $same >= 0.99 else 1)"
