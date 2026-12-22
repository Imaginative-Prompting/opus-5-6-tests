#!/bin/zsh
set -e
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,pix_fmt,sample_rate,channels,duration,bit_rate out/film.mp4
ffmpeg -v info -i out/film.mp4 -vn -af ebur128=peak=true -f null - 2>test/audio.log
tail -16 test/audio.log
python3 review.py "$1"
