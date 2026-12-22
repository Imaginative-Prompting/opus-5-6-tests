#!/bin/zsh
# png frames + sound -> out/film.mp4 :  tests/encode.sh framedir [crf]
d=$1; crf=${2:-14}; t=out/.film_new.mp4; mkdir -p out; first=$(ls $d/f_*.png | head -1); iw=$(ffprobe -v error -show_entries stream=width -of csv=p=0 $first); sz=''; (( iw < 1920 )) && sz='1920:1080:flags=lanczos:'
NEED=${NEED:-518}; for f in $(seq 0 $((NEED-1))); do [[ -f $d/$(printf 'f_%04d.png' $f) ]] || { echo "missing frame $f, film left untouched"; exit 1; }; done
ffmpeg -hide_banner -loglevel error -y -framerate 24 -i $d/f_%04d.png -i work/sound.wav -c:v libx264 -preset slow -crf $crf -profile:v high -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -vf "scale=${sz}out_color_matrix=bt709:out_range=tv" -c:a aac -b:a 320k -shortest -movflags +faststart -map_metadata -1 $t && mv $t out/film.mp4 && ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,nb_frames,duration,pix_fmt -of compact out/film.mp4
