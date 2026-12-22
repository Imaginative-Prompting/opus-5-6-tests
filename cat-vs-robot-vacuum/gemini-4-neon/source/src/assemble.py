"""Assemble rendered frames + synced audio into `out/film.mp4` (1920x1080 H.264) & build contact sheets."""
import os
import sys
import glob
import math
import shutil
import argparse
import subprocess
from PIL import Image, ImageDraw

_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)

from src.film.storyboard import FPS, TOTAL_FRAMES, SHOTS, AUDIO_BEATS


def build_contact_sheet(stills_dir, out_png, cols=5, thumb_w=480, thumb_h=270):
    """Build a crisp labeled contact sheet from all rendered shot stills."""
    files = sorted(glob.glob(os.path.join(stills_dir, "*.png")))
    if not files:
        print("No stills found in", stills_dir)
        return
    rows = math.ceil(len(files) / cols)
    sheet = Image.new("RGB", (cols * thumb_w, rows * thumb_h), (16, 18, 22))
    draw = ImageDraw.Draw(sheet)

    for idx, fp in enumerate(files):
        r, c = divmod(idx, cols)
        im = Image.open(fp).convert("RGB").resize((thumb_w, thumb_h), Image.LANCZOS)
        sheet.paste(im, (c * thumb_w, r * thumb_h))
        label = os.path.basename(fp).replace(".png", "")
        draw.rectangle([c * thumb_w + 6, r * thumb_h + 6, c * thumb_w + 150, r * thumb_h + 26], fill=(0, 0, 0))
        draw.text((c * thumb_w + 10, r * thumb_h + 10), label, fill=(255, 220, 95))

    sheet.save(out_png)
    print(f"Saved contact sheet ({len(files)} panels) -> {out_png}")


def assemble_film(frames_dirs, audio_wav, out_mp4, crf=17, step=1):
    """Encode frames + stereo audio into widescreen 1920x1080 24fps H.264 MP4 with final fade-to-black.

    `frames_dirs` may be a single directory path or an ordered priority list (e.g. [final, preview])
    so upgraded 1920x1080 final shots seamlessly replace preview shots as they render!
    """
    if isinstance(frames_dirs, str):
        frames_dirs = [frames_dirs]
    os.makedirs(os.path.dirname(out_mp4), exist_ok=True)

    seq_dir = os.path.join(_ROOT, "work", "_seq_tmp")
    if os.path.exists(seq_dir):
        shutil.rmtree(seq_dir)
    os.makedirs(seq_dir, exist_ok=True)

    def find_frame(f_idx):
        for d in frames_dirs:
            fp = os.path.join(d, f"f_{f_idx:04d}.png")
            if os.path.exists(fp) and os.path.getsize(fp) > 2000:
                return fp
        return None

    missing = 0
    last_valid = None
    for f in range(1, TOTAL_FRAMES + 1):
        src_path = find_frame(f)
        if src_path is None:
            # Try nearest frame within +/- 4 frames across priority dirs (handles step=2/3 preview cleanly!)
            for delta in range(1, 6):
                for cand in (f - delta, f + delta):
                    if 1 <= cand <= TOTAL_FRAMES:
                        src_path = find_frame(cand)
                        if src_path:
                            break
                if src_path:
                    break
            if src_path is None:
                src_path = last_valid
            missing += 1
        if src_path is None:
            raise FileNotFoundError(f"No frame found near f={f} in {frames_dirs}")
        last_valid = src_path
        dst_path = os.path.join(seq_dir, f"f_{f:04d}.png")
        os.symlink(src_path, dst_path)

    if missing > 0:
        print(f"Note: {missing} frames filled via step/neighbor fallback.")

    fade_start_s = (AUDIO_BEATS["fade_start"] - 1) / FPS
    fade_dur_s = (TOTAL_FRAMES - AUDIO_BEATS["fade_start"] + 1) / FPS

    vf = (
        f"scale=1920:1080:flags=lanczos,"
        f"fade=t=in:st=0.0:d=0.35,"
        f"fade=t=out:st={fade_start_s:.3f}:d={fade_dur_s:.3f},"
        f"format=yuv420p"
    )

    tmp_mp4 = out_mp4 + ".tmp.mp4"
    cmd = [
        "ffmpeg", "-y",
        "-framerate", str(FPS),
        "-i", os.path.join(seq_dir, "f_%04d.png"),
    ]
    if audio_wav and os.path.exists(audio_wav):
        cmd += ["-i", audio_wav]
    cmd += [
        "-vf", vf,
        "-c:v", "libx264",
        "-profile:v", "high",
        "-level:v", "4.1",
        "-preset", "slow" if crf <= 18 else "medium",
        "-crf", str(crf),
        "-pix_fmt", "yuv420p",
    ]
    if audio_wav and os.path.exists(audio_wav):
        cmd += ["-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-ac", "2", "-shortest"]
    cmd += ["-movflags", "+faststart", tmp_mp4]

    print("Running ffmpeg:", " ".join(cmd))
    subprocess.run(cmd, check=True)
    os.replace(tmp_mp4, out_mp4)
    shutil.rmtree(seq_dir, ignore_errors=True)
    print(f"Successfully assembled film -> {out_mp4}")


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--sheet", action="store_true", help="Build 19-panel shot contact sheet")
    p.add_argument("--mode", choices=["preview", "final", "hybrid"], default="hybrid")
    p.add_argument("--crf", type=int, default=18)
    args = p.parse_args()

    if args.sheet:
        build_contact_sheet(
            os.path.join(_ROOT, "work", "lookdev", "shots"),
            os.path.join(_ROOT, "work", "lookdev", "storyboard_sheet.png"),
        )
    else:
        final_d = os.path.join(_ROOT, "work", "frames_final")
        prev_d = os.path.join(_ROOT, "work", "frames_preview")
        eevee_d = os.path.join(_ROOT, "work", "frames_eevee")
        if args.mode == "final":
            dirs = [final_d]
        elif args.mode == "preview":
            dirs = [prev_d, eevee_d]
        else:
            dirs = [final_d, prev_d, eevee_d]
        assemble_film(
            dirs,
            os.path.join(_ROOT, "work", "audio_mix.wav"),
            os.path.join(_ROOT, "out", "film.mp4"),
            crf=args.crf,
        )
