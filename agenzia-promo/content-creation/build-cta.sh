#!/usr/bin/env bash
# Compone il reel Content Creation: renderizza la base (HyperFrames) e
# inserisce il micro-video del profilo IG nella cornice "Seguimi" della CTA.
set -e
cd "$(dirname "$0")"
SKILL="${SKILL:-/root/.claude/skills/synced/2d480689-b4a1-4cd5-bfd2-f2a63c1c8203_4bd921da-47d1-4064-a294-3144d1eba183/monta-reel}"
SRC="assets/seguimi-source.mov"
mkdir -p export .tmp
# 1) base grafica
node "$SKILL/scripts/hf.mjs" render --output export/base.mp4 --fps 30 --quality high --workers 1
# 2) maschera ad angoli stondati per la cornice (832x670, r=30)
convert -size 832x670 xc:black -fill white -draw "roundrectangle 0,0,831,669,30,30" .tmp/mask.png
# 3) clip del profilo con angoli stondati
ffmpeg -y -i "$SRC" -i .tmp/mask.png -filter_complex \
  "[0:v]trim=0:3.55,setpts=PTS-STARTPTS,scale=832:670[v];[1:v]format=gray,scale=832:670[m];[v][m]alphamerge[o]" \
  -map "[o]" -c:v qtrle -an .tmp/rounded.mov
# 4) overlay sulla base nella finestra della CTA (card a 124,708)
ffmpeg -y -i export/base.mp4 -itsoffset 15.5 -i .tmp/rounded.mov -filter_complex \
  "[0:v][1:v]overlay=124:708:enable='between(t,15.5,19.05)'[out]" \
  -map "[out]" -an -r 30 -c:v libx264 -pix_fmt yuv420p -crf 19 export/content-creation.mp4
rm -f export/base.mp4
echo "OK -> export/content-creation.mp4"
