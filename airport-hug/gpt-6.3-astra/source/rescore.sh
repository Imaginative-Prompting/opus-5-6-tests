#!/bin/zsh
set -e
python3 score.py > soundtrack.log
ffmpeg -v error -y -i out/film.mp4 -i music.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 288k -ar 48000 -movflags +faststart new.mp4
mv new.mp4 out/film.mp4
ffmpeg -hide_banner -i out/film.mp4 -vn -af ebur128=peak=true -f null - 2>&1 | tail -16 >> soundtrack.log
cat soundtrack.log
