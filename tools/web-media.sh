#!/bin/bash
# Makes light versions of every video and cover for the grid:
#   media/web/<name>.mp4  - silent preview, 1280 px wide (540 px for vertical), for the cards
#   media/web/<name>.webp - cover in WebP at the same size
# The full-quality media/<name>.mp4 still opens in the viewer. Run again after adding media.
cd "$(dirname "$0")/.." || exit 1
mkdir -p media/web
one() {
  f="$1"; n=$(basename "${f%.*}")
  [ -s "media/web/$n.mp4" ] && [ "media/web/$n.mp4" -nt "$f" ] && return
  IFS=, read w h < <(ffprobe -v error -select_streams v:0 -show_entries stream=width,height -of csv=p=0 "$f")
  if [ "$h" -gt "$w" ]; then s="scale='min(540,iw)':-2"; else s="scale='min(1280,iw)':-2"; fi
  ffmpeg -nostdin -v error -y -i "$f" -vf "$s" -an -c:v libx264 -preset medium -crf 28 -pix_fmt yuv420p -movflags +faststart "media/web/$n.mp4"
}
cover() {
  f="$1"; n=$(basename "${f%.*}")
  [ -s "media/web/$n.webp" ] && [ "media/web/$n.webp" -nt "$f" ] && return
  IFS=, read w h < <(ffprobe -v error -show_entries stream=width,height -of csv=p=0 "$f")
  if [ "$h" -gt "$w" ]; then s="scale='min(540,iw)':-2"; else s="scale='min(1280,iw)':-2"; fi
  ffmpeg -nostdin -v error -y -i "$f" -vf "$s" -c:v libwebp -quality 74 "media/web/$n.webp"
}
export -f one cover
ls media/*.mp4 | xargs -P 4 -I{} bash -c 'one "{}"'
ls media/*.jpg media/*.png media/*.jpeg 2>/dev/null | xargs -P 4 -I{} bash -c 'cover "{}"'
python3 tools/manifest.py
python3 tools/seo.py
