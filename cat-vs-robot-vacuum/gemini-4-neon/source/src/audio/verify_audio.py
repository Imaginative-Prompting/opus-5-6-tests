"""Data-only audio verification (zero playback! Checks levels, clipping, DC offset, and renders waveform/spectrogram PNG)."""
import os
import sys
import math
import numpy as np
import soundfile as sf
from scipy import signal
from PIL import Image, ImageDraw

_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)

from src.film.storyboard import SHOTS, FPS


def verify_audio(wav_path, out_png):
    data, sr = sf.read(wav_path)
    if data.ndim == 1:
        data = np.stack([data, data], axis=-1)
    dur = len(data) / sr
    peak = float(np.max(np.abs(data)))
    peak_db = 20.0 * math.log10(max(1e-9, peak))
    rms = float(np.sqrt(np.mean(data ** 2)))
    rms_db = 20.0 * math.log10(max(1e-9, rms))
    dc = float(np.mean(data))
    clipped = int(np.sum(np.abs(data) >= 0.999))
    has_nan = bool(np.isnan(data).any() or np.isinf(data).any())

    print(f"AUDIO VERIFY: {wav_path}")
    print(f"  Duration : {dur:.3f} s @ {sr} Hz ({data.shape[1]} ch)")
    print(f"  Peak     : {peak_db:.2f} dBFS (clipped samples: {clipped})")
    print(f"  RMS      : {rms_db:.2f} dBFS | DC offset: {dc:.6f} | NaN/Inf: {has_nan}")

    # Per-act loudness check
    acts = [
        ("Act I  (Curious & Cute)", 0.0, 13.5),
        ("Turn   (Red Eye & Hiss)", 13.5, 19.0),
        ("Act II (Fight Scene)   ", 19.0, 52.0),
        ("Act III(Door & Guilty) ", 52.0, dur),
    ]
    for label, t0, t1 in acts:
        seg = data[int(t0 * sr):int(t1 * sr)]
        r_db = 20.0 * math.log10(max(1e-9, float(np.sqrt(np.mean(seg ** 2)))))
        p_db = 20.0 * math.log10(max(1e-9, float(np.max(np.abs(seg)))))
        print(f"  {label}: RMS={r_db:6.2f} dBFS | Peak={p_db:6.2f} dBFS")

    # Render visual waveform + spectrogram PNG for inspection
    W, H = 1600, 600
    img = Image.new("RGB", (W, H), (18, 20, 26))
    draw = ImageDraw.Draw(img)

    # Top half: Stereo Waveform
    mono = 0.5 * (data[:, 0] + data[:, 1])
    chunk = max(1, len(mono) // W)
    mid_y = 140
    for x in range(W):
        seg = mono[x * chunk:(x + 1) * chunk]
        if len(seg) == 0:
            continue
        hi = float(np.max(seg))
        lo = float(np.min(seg))
        y0 = int(mid_y - hi * 115)
        y1 = int(mid_y - lo * 115)
        draw.line([(x, y0), (x, y1)], fill=(95, 205, 240))

    # Bottom half: Log-frequency Spectrogram (0..12kHz)
    f_arr, t_arr, Sxx = signal.spectrogram(mono, fs=sr, nperseg=1024, noverlap=512)
    max_f_idx = np.searchsorted(f_arr, 12000.0)
    S_db = 10.0 * np.log10(np.maximum(1e-12, Sxx[:max_f_idx, :]))
    S_norm = np.clip((S_db + 95.0) / 70.0, 0.0, 1.0)
    # Resize spectrogram into (W, 280)
    spec_rgb = np.zeros((S_norm.shape[0], S_norm.shape[1], 3), dtype=np.uint8)
    spec_rgb[:, :, 0] = np.clip(S_norm * 2.2 * 255, 0, 255).astype(np.uint8)
    spec_rgb[:, :, 1] = np.clip((S_norm ** 1.6) * 1.6 * 255, 0, 255).astype(np.uint8)
    spec_rgb[:, :, 2] = np.clip((1.0 - np.abs(S_norm - 0.35) * 2.5) * 180, 0, 255).astype(np.uint8)
    spec_img = Image.fromarray(spec_rgb[::-1, :, :]).resize((W, 280), Image.BILINEAR)
    img.paste(spec_img, (0, 300))

    # Draw shot boundary vertical markers & labels!
    for s in SHOTS:
        t_s = (s["f_start"] - 1) / FPS
        x = int((t_s / dur) * W)
        draw.line([(x, 0), (x, H)], fill=(255, 195, 70), width=1)
        draw.text((x + 3, 6), s["id"], fill=(255, 215, 90))

    os.makedirs(os.path.dirname(out_png), exist_ok=True)
    img.save(out_png)
    print(f"Saved audio waveform/spectrogram -> {out_png}")


if __name__ == "__main__":
    verify_audio(
        os.path.join(_ROOT, "work", "audio_mix.wav"),
        os.path.join(_ROOT, "work", "lookdev", "audio_verify.png"),
    )
