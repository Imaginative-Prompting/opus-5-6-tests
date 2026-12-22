#!/bin/sh
set -eu
# Label the picture explicitly for colour-managed players. This is a stream copy.
ffmpeg -y -v error -i out/film.mp4 -map 0:v:0 -map 0:a:0 -codec copy -bsf:v h264_metadata=sample_aspect_ratio=1/1:colour_primaries=1:transfer_characteristics=1:matrix_coefficients=1:level=5.1 -colorspace bt709 -color_trc bt709 -color_primaries bt709 -movflags +faststart+write_colr tests/delivery.mp4
ffmpeg -nostdin -v error -xerror -i tests/delivery.mp4 -map 0 -f null -
mv tests/delivery.mp4 out/film.mp4
