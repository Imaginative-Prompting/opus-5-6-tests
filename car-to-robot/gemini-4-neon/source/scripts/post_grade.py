"""Pure 32-bit float multi-core photographic finishing pass:
  - Dual-radius linear-light optical bloom upsampled purely in float32 (ZERO 8-bit halo stepping!)
  - Subtle cinema lens vignette
  - Subtle triangular TPDF dither before 8-bit PNG output (ZERO dark-sky or halo banding!)
"""

import os
import sys
import glob
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter, zoom


def _build_vignette(h, w):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    nx = (xx / (w - 1.0) - 0.5) * 2.0
    ny = (yy / (h - 1.0) - 0.5) * 2.0
    r2 = nx * nx * 0.85 + ny * ny * 1.05
    vig = np.clip(1.0 - 0.13 * (r2 ** 1.35), 0.78, 1.0)
    return vig[:, :, None]


VIG = None


def _process_one(args):
    src_path, dst_path, seed = args
    global VIG
    img = np.asarray(Image.open(src_path).convert("RGB"), dtype=np.float32) / 255.0
    h, w, _ = img.shape
    if VIG is None or VIG.shape[0] != h:
        VIG = _build_vignette(h, w)

    # Approximate linear light for physically smooth photographic halation
    lin = np.power(np.clip(img, 0.0, 1.0), 2.2)
    luma = 0.2126 * lin[:, :, 0] + 0.7152 * lin[:, :, 1] + 0.0722 * lin[:, :, 2]

    # Smooth soft-knee threshold extracting bright emissives (headlights, optics, power core, sparks!)
    mask = np.clip((luma - 0.74) / 0.26, 0.0, 1.0) ** 1.8
    bright = lin * mask[:, :, None]

    # 4x downsampled float32 dual-radius bloom -> pure float32 bilinear upsample (ZERO uint8 blockiness!)
    b_small = bright[::4, ::4, :]
    glow_tight = np.stack([gaussian_filter(b_small[:, :, c], sigma=3.5) for c in range(3)], axis=2)
    glow_wide = np.stack([gaussian_filter(b_small[:, :, c], sigma=13.0) for c in range(3)], axis=2)
    glow_s = (glow_tight * 0.38 + glow_wide * 0.18).astype(np.float32)

    glow_full = np.stack([zoom(glow_s[:, :, c], (h / glow_s.shape[0], w / glow_s.shape[1]), order=1) for c in range(3)], axis=2)
    glow_full = np.maximum(0.0, glow_full)

    # Combine in linear light + soft filmic highlight shoulder + subtle vignette
    out_lin = (lin + glow_full * 0.62) * VIG
    out_lin = out_lin / (1.0 + 0.08 * np.maximum(0.0, out_lin - 0.85))
    out_srgb = np.power(np.clip(out_lin, 0.0, 1.0), 1.0 / 2.2)

    # Subtle 1-LSB triangular TPDF film dither eliminates any 8-bit gradient banding in dark twilight shadows!
    rng = np.random.default_rng(seed)
    dither = (rng.random((h, w, 3), dtype=np.float32) + rng.random((h, w, 3), dtype=np.float32) - 1.0) * (0.75 / 255.0)
    out_u8 = np.clip((out_srgb + dither) * 255.0 + 0.5, 0.0, 255.0).astype(np.uint8)

    Image.fromarray(out_u8).save(dst_path, compress_level=2)
    return dst_path


def main():
    src_dir = sys.argv[1] if len(sys.argv) > 1 else "frames_hd"
    dst_dir = sys.argv[2] if len(sys.argv) > 2 else "frames_graded"
    os.makedirs(dst_dir, exist_ok=True)
    files = sorted(glob.glob(os.path.join(src_dir, "f_*.png")))
    tasks = [(f, os.path.join(dst_dir, os.path.basename(f)), 1000 + idx) for idx, f in enumerate(files)]
    print(f"[grade float32] Processing {len(tasks)} frames from {src_dir} -> {dst_dir}...")
    with ProcessPoolExecutor(max_workers=8) as ex:
        list(ex.map(_process_one, tasks))
    print(f"[grade float32] Done ({len(tasks)} frames graded).")


if __name__ == "__main__":
    main()
