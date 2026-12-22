#!/bin/zsh
set -e
audio=()
if [[ -e music.wav ]]; then
    audio=(-i music.wav -c:a aac -b:a 288k -ar 48000)
fi
ffmpeg -v warning -y -framerate 24 -i "$1/f%04d.jpg" "${audio[@]}" -vf 'scale=in_range=full:out_range=tv:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p' -c:v libx264 -threads 12 -preset medium -crf 15 -colorspace bt709 -color_trc bt709 -color_primaries bt709 -movflags +faststart new.mp4 2>encode.log
mv new.mp4 out/film.mp4
