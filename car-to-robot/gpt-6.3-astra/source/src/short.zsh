#!/bin/zsh
set -e
ffmpeg -hide_banner -loglevel error -y -framerate 24 -i release/%04d.png -i render/mix.wav -t 8 -vf 'scale=1920:1080:flags=lanczos:out_color_matrix=bt709,format=yuv420p' -af "afade=t=out:st=7.65:d=0.35:curve=qsin" -c:v libx264 -crf 13 -preset medium -threads 10 -color_range tv -colorspace bt709 -color_trc bt709 -color_primaries bt709 -c:a aac -b:a 320k -ar 48000 -movflags +faststart render/short.mp4
python3 - <<'PY'
import cv2 as cv
cap=cv.VideoCapture('render/short.mp4')
assert cap.isOpened() and cap.get(7)==192 and cap.get(3)==1920 and cap.get(4)==1080
PY
if [[ ! -f master/log_192-263 ]]; then
    cp render/short.mp4 render/build.mp4 && mv render/build.mp4 out/film.mp4
fi
