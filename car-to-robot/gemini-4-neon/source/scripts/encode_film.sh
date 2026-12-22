#!/usr/bin/env bash
set -euo pipefail

FRAMES_DIR="${1:-frames_p1}"
OUT_MP4="${2:-out/film.mp4}"
AUDIO_WAV="${3:-audio/soundtrack.wav}"

mkdir -p "$(dirname "$OUT_MP4")"

ffmpeg -y \
  -framerate 24 \
  -i "${FRAMES_DIR}/f_%04d.png" \
  -i "${AUDIO_WAV}" \
  -c:v libx264 \
  -profile:v high \
  -level:v 4.1 \
  -preset slow \
  -crf 16 \
  -pix_fmt yuv420p \
  -color_primaries bt709 \
  -color_trc bt709 \
  -colorspace bt709 \
  -c:a aac \
  -b:a 256k \
  -ar 48000 \
  -movflags +faststart \
  -shortest \
  "$OUT_MP4"

echo "=== Encoded $OUT_MP4 ==="
ffprobe -v error -show_entries format=duration,size,bit_rate -show_entries stream=codec_name,width,height,r_frame_rate,pix_fmt,sample_rate,channels "$OUT_MP4"
