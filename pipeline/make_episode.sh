#!/usr/bin/env bash
# Build everything needed to post one lesson. Usage: pipeline/make_episode.sh NNN
# Takes 60 to 90 minutes, mostly for the voice, so run it in the background and watch the log:
#   nohup pipeline/make_episode.sh 002 > build.log 2>&1 &
# The last line is "FINISHED" only if every check passed. Results: build/episode-NNN/
set -euo pipefail
cd "$(dirname "$0")/.."
ep="${1:?episode number, such as 002}"
out="build/episode-$ep"
rm -rf "build/work-$ep" "$out"
[ -s "episodes/$ep/social.md" ] || { echo "write episodes/$ep/social.md first"; exit 1; }
python3 pipeline/render.py "$ep" --out "build/work-$ep"
python3 pipeline/render.py "$ep" --shorts --out "$out/shorts"
b=$(dirname "$(ls build/work-"$ep"/*/manifest.json)")
cp "$b/video.mp4" "$out/episode-$ep.mp4"
cp "$b/thumbnail.jpg" "$out/episode-$ep-thumbnail.jpg"
cp "$b/checks.json" "$out/checks.json"
cp "episodes/$ep/social.md" "$out/shorts/post-text-episode-$ep.md"
python3 - "$b/metadata.json" "$out/youtube-text-episode-$ep.txt" <<'P'
import json, sys
m = json.load(open(sys.argv[1]))
open(sys.argv[2], "w").write(f"TITLE\n{m['title']}\n\nDESCRIPTION\n{m['description']}\n\nTAGS\n{', '.join(m['tags'])}\n")
P
mkdir -p "$out/drive"
for v in "$out/episode-$ep.mp4" "$out"/shorts/*.mp4; do pipeline/drive_copy.sh "$v" "$out/drive/$(basename "$v")"; done
cp "$out"/*.jpg "$out"/*.txt "$out/drive/"
cp "$out/shorts/post-text-episode-$ep.md" "$out/drive/post-text-episode-$ep.txt"
ls -laR "$out"
echo FINISHED
