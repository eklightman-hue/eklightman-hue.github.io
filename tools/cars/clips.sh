#!/bin/bash
# Makes the short silent loops for the cars page. Run from the repo root: bash tools/cars/clips.sh <page folder>
# The two Jeep films are 3:4, so the loops are cut to 16:9; the button opens the whole film in its own shape.
set -e
OUT=${1:-cars}/clips; mkdir -p "$OUT"; J=media/trackhawk-film.mp4
S="scale=1440:810:flags=lanczos,unsharp=5:5:0.4,setsar=1"
cover(){ ffmpeg -v error -y -i "$OUT/$1.mp4" -frames:v 1 -q:v 86 "$OUT/$1.webp"; }
# the car drives, the garage lights, the burnout, the wet road
ffmpeg -v error -y -i $J -filter_complex "[0:v]trim=17:19.55,setpts=PTS-STARTPTS,crop=810:456:0:380,$S[a];[0:v]trim=2.05:3.65,setpts=PTS-STARTPTS,crop=810:456:0:400,$S[b];[0:v]trim=3.75:6.25,setpts=PTS-STARTPTS,crop=810:456:0:420,$S[c];[0:v]trim=23.2:25.6,setpts=PTS-STARTPTS,crop=810:456:0:540,$S[d];[a][b][c][d]concat=n=4:v=1:a=0,format=yuv420p[v]" -map '[v]' -c:v libx264 -preset slow -crf 25 -movflags +faststart "$OUT/jeep.mp4" & 
ffmpeg -v error -y -ss 1 -i media/trackhawk-clip.mp4 -vf "crop=1080:608:0:500,scale=960:540:flags=lanczos,setsar=1,format=yuv420p" -an -c:v libx264 -preset slow -crf 25 -movflags +faststart "$OUT/sides.mp4" &
ffmpeg -v error -y -i media/mercedes.mp4 -filter_complex "[0:v]trim=6.3:8.95,setpts=PTS-STARTPTS[a];[0:v]trim=0:4.85,setpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=1:a=0,scale=960:540:flags=lanczos,setsar=1,format=yuv420p[v]" -map '[v]' -c:v libx264 -preset slow -crf 25 -movflags +faststart "$OUT/mercedes.mp4" &
wait
cover jeep; cover sides; cover mercedes
