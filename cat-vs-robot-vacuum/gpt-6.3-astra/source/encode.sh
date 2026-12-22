#!/bin/zsh
set -e
typeset -a soundopt
if [[ -f mix.wav ]]; then
 soundopt=(-i mix.wav -c:a aac -b:a 256k)
fi
ffmpeg -hide_banner -nostdin -threads 5 -loglevel error -y -framerate 24 -i frames/%05d.jpg "${soundopt[@]}" -vf 'scale=in_range=full:out_range=limited:in_color_matrix=bt601:out_color_matrix=bt709,format=yuv420p' -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -threads 14 -profile:v high -level:v 4.1 -maxrate 42M -bufsize 48M -crf ${1:-16} -preset ${2:-fast} -bsf:v h264_metadata=colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1 -movflags +faststart film-temp.mp4
mv film-temp.mp4 out/film.mp4
