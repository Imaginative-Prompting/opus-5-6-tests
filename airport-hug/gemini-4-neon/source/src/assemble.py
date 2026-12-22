"""Assemble rendered shot PNG sequences + 48kHz stereo soundtrack into out/film.mp4
(1920x1080 widescreen H.264, yuv420p, high bitrate, smooth cinematic fade-in/fade-out,
plus subtle studio film grain & AAC stereo audio!)."""
import os
import sys
import subprocess
import tempfile

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from config import SHOTS, FRAMES_DIR, WORK_DIR, OUT_DIR, FPS, TOTAL_FRAMES, BEAT


def assemble_film(crf=16, out_name="film.mp4", step=1):
    """Collect frames across all 9 shots in order, pad missing frames cleanly if draft step>1,
    and encode 1920x1080 H.264 + AAC into out/film.mp4!"""
    concat_path = os.path.join(WORK_DIR, "frames_concat.txt")
    wav_path = os.path.join(WORK_DIR, "soundtrack.wav")
    out_path = os.path.join(OUT_DIR, out_name)

    lines = []
    missing = 0
    hd_count = 0
    last_valid = None
    frame_dur = 1.0 / FPS
    hd_root = os.path.join(os.path.dirname(FRAMES_DIR), "frames_1080")

    for sid, sname, f0, f1, _, _ in SHOTS:
        sdir_hd = os.path.join(hd_root, sname)
        sdir_v1 = os.path.join(FRAMES_DIR, sname)
        for fr in range(f0, f1 + 1):
            p_hd = os.path.join(sdir_hd, f"f_{fr:04d}.png")
            p_v1 = os.path.join(sdir_v1, f"f_{fr:04d}.png")
            if os.path.exists(p_hd):
                last_valid = p_hd
                hd_count += 1
                lines.append(f"file '{p_hd}'\nduration {frame_dur:.8f}\n")
            elif os.path.exists(p_v1):
                last_valid = p_v1
                lines.append(f"file '{p_v1}'\nduration {frame_dur:.8f}\n")
            elif last_valid is not None:
                missing += 1
                lines.append(f"file '{last_valid}'\nduration {frame_dur:.8f}\n")
            else:
                for f_look in range(fr + 1, f1 + 1):
                    p2 = os.path.join(sdir_hd, f"f_{f_look:04d}.png")
                    if not os.path.exists(p2):
                        p2 = os.path.join(sdir_v1, f"f_{f_look:04d}.png")
                    if os.path.exists(p2):
                        last_valid = p2
                        lines.append(f"file '{p2}'\nduration {frame_dur:.8f}\n")
                        break
    print(f"Frame sources: {hd_count}/{TOTAL_FRAMES} native 1080p frames, {missing} held frames.")

    if last_valid:
        lines.append(f"file '{last_valid}'\n")

    with open(concat_path, "w") as f:
        f.writelines(lines)

    fade_out_t = (BEAT["fade_out_start"] - 1) / FPS
    fade_out_d = (BEAT["fade_out_end"] - BEAT["fade_out_start"] + 1) / FPS

    # Cinema video filter chain: scale cleanly to 1920x1080 (if draft was lower res), subtle 35mm grain, fade-in/out!
    vf = (
        f"scale=1920:1080:flags=lanczos,"
        f"noise=alls=3:allf=t+u,"
        f"fade=t=in:st=0:d=0.6,"
        f"fade=t=out:st={fade_out_t:.3f}:d={fade_out_d:.3f},"
        f"format=yuv420p"
    )

    cmd = [
        "ffmpeg", "-y",
        "-f", "concat", "-safe", "0", "-i", concat_path,
    ]
    if os.path.exists(wav_path):
        cmd += ["-i", wav_path, "-map", "0:v:0", "-map", "1:a:0", "-c:a", "aac", "-b:a", "256k", "-ar", "48000"]
    else:
        cmd += ["-map", "0:v:0"]

    cmd += [
        "-c:v", "libx264", "-preset", "medium", "-crf", str(crf),
        "-profile:v", "high", "-level:v", "4.1",
        "-pix_fmt", "yuv420p",
        "-r", str(FPS),
        "-vf", vf,
        "-movflags", "+faststart",
        "-shortest",
        out_path,
    ]

    print(f"Assembling {out_path} ({TOTAL_FRAMES} frames, {missing} held frames)...")
    subprocess.run(cmd, check=True)
    # Verify final file specs with ffprobe
    res = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "stream=codec_name,width,height,r_frame_rate,duration",
         "-of", "default=noprint_wrappers=1", out_path],
        capture_output=True, text=True, check=True
    )
    print("FFPROBE VERIFICATION:\n" + res.stdout)
    return out_path


if __name__ == "__main__":
    crf = int(sys.argv[1]) if len(sys.argv) > 1 else 16
    assemble_film(crf=crf)
