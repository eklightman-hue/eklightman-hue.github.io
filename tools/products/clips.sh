#!/bin/bash
# Makes the short silent loops for the products page. Run from the repo root: bash tools/products/clips.sh <page folder> [id ...]
# cut <id> <file in media/> <width> <crf> <start-end> [<start-end> ...]: the first frame of the first piece is also the cover
set -e
OUT=${1:-products}/clips; mkdir -p "$OUT"; ONLY=" ${*:2} "
cut(){ local id=$1 f=$2 w=$3 q=$4; shift 4; [ "$ONLY" = "  " ] || [[ "$ONLY" = *" $id "* ]] || return 0; local g="" c="" n=0
  for p in "$@"; do g+="[0:v]trim=${p%-*}:${p#*-},setpts=PTS-STARTPTS[p$n];"; c+="[p$n]"; n=$((n+1)); done
  ffmpeg -v error -y -i "media/$f.mp4" -filter_complex "$g${c}concat=n=$n:v=1:a=0,scale=$w:-2:flags=lanczos,format=yuv420p[v]" -map '[v]' -c:v libx264 -preset slow -crf "$q" -movflags +faststart "$OUT/$id.mp4"
  ffmpeg -v error -y -i "$OUT/$id.mp4" -frames:v 1 -q:v 86 "$OUT/$id.webp"; }
cut watch aigner-timepieces 1440 28 0-11 &
cut headphones headphones 960 25 5.45-13.2 1.1-5.2 &
cut headlamp danforce 960 26 24.4-27.9 28.2-32.4 47.2-51.4 64-67.5 73.2-76.6 &
cut beauty-device mask 960 24 8.7-13.4 14.3-16.2 16.6-19.8 22.6-24 2.6-7.2 &
wait
cut teaser bluecube 960 24 4.05-6.85 0.9-3.95 &
cut machine tray-transfer 960 29 14-20.5 44.5-46.8 54-58.8 &
cut sneakers sneakers 720 29 16.1-18.6 4.2-15.6 &
cut cream piggu 720 26 3.05-5.7 0-3 &
wait
cut face-wash snow 720 30 5-12 0-4.9 &
cut giant-bag giant-bag 720 28 0-6 &
wait
