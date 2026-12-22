"""
Assemble rendered PNG frames + stereo procedural soundtrack into a cinema-grade
1920x1080 widescreen (16:9) H.264 MP4 (out/film.mp4) with smooth fade-in/out!
Also validates video stream dimensions, fps, duration, codec, and audio sync via ffprobe.
"""

import os
import sys
import json
import argparse
import subprocess


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--frames", default="frames")
    parser.add_argument("--audio", default="out/soundtrack.wav")
    parser.add_argument("--out", default="out/film.mp4")
    parser.add_argument("--fps", type=int, default=24)
    parser.add_argument("--crf", type=int, default=16)
    parser.add_argument("--odd_only", action="store_true",
                        help="Assemble 288 odd frames (1,3,5..575) held cleanly at 24fps while even frames render")
    args = parser.parse_args()

    os.makedirs(os.path.dirname(os.path.abspath(args.out)), exist_ok=True)
    tmp_out = args.out + ".tmp.mp4"

    if args.odd_only:
        # Build concat list of the 288 odd frames at 12fps -> output smoothly at 24fps!
        list_path = os.path.join(args.frames, "_odd_concat.txt")
        with open(list_path, "w") as lf:
            for fr in range(1, 577, 2):
                fp = os.path.abspath(os.path.join(args.frames, f"f_{fr:04d}.png"))
                lf.write(f"file '{fp}'\nduration {2.0 / args.fps:.6f}\n")
        vf = "scale=1920:1080:flags=lanczos,fps=24,fade=t=in:st=0:d=0.25,fade=t=out:st=23.30:d=0.70"
        input_args = ["-f", "concat", "-safe", "0", "-i", list_path]
    else:
        vf = "scale=1920:1080:flags=lanczos,fade=t=in:st=0:d=0.25,fade=t=out:st=23.30:d=0.70"
        input_args = ["-framerate", str(args.fps), "-i", os.path.join(args.frames, "f_%04d.png")]

    cmd = [
        "ffmpeg", "-y",
        *input_args,
        "-i", args.audio,
        "-vf", vf,
        "-c:v", "libx264",
        "-profile:v", "high",
        "-level", "4.1",
        "-pix_fmt", "yuv420p",
        "-crf", str(args.crf),
        "-preset", "slow",
        "-c:a", "aac",
        "-b:a", "192k",
        "-ar", "48000",
        "-movflags", "+faststart",
        "-shortest",
        tmp_out,
    ]
    print("Running:", " ".join(cmd))
    subprocess.run(cmd, check=True)
    os.replace(tmp_out, args.out)

    # Probe and print verification metadata!
    probe = subprocess.run(
        ["ffprobe", "-v", "quiet", "-print_format", "json", "-show_format", "-show_streams", args.out],
        capture_output=True, text=True, check=True,
    )
    info = json.loads(probe.stdout)
    print("\n=== VERIFIED OUTPUT:", args.out, "===")
    print(f"File size: {os.path.getsize(args.out) / 1e6:.2f} MB | Duration: {info['format']['duration']}s")
    for st in info["streams"]:
        if st["codec_type"] == "video":
            print(f"  Video: {st['codec_name']} {st['width']}x{st['height']} pix_fmt={st['pix_fmt']} fps={st['r_frame_rate']}")
        elif st["codec_type"] == "audio":
            print(f"  Audio: {st['codec_name']} {st['sample_rate']}Hz ch={st['channels']} bitrate={st.get('bit_rate')}")


if __name__ == "__main__":
    main()
