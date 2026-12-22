"""Procedural high-resolution texture generator using numpy, scipy, and PIL."""
import os
import math
import numpy as np
from scipy.ndimage import gaussian_filter
from PIL import Image, ImageDraw, ImageFont
from config import TEX_DIR


def _save_rgb(arr, name):
    arr = np.clip(arr * 255.0, 0, 255).astype(np.uint8)
    Image.fromarray(arr, mode="RGB").save(os.path.join(TEX_DIR, name))


def _save_gray(arr, name):
    arr = np.clip(arr * 255.0, 0, 255).astype(np.uint8)
    Image.fromarray(arr, mode="L").save(os.path.join(TEX_DIR, name))


def _tile_noise(shape, scale=8, seed=0):
    """Seamless tileable smooth value noise via periodic FFT / Gaussian smoothing."""
    rng = np.random.default_rng(seed)
    h, w = shape
    n = rng.standard_normal((h, w))
    # Periodic Gaussian filter
    s = gaussian_filter(n, sigma=scale, mode="wrap")
    s = (s - s.min()) / (s.max() - s.min() + 1e-8)
    return s


def _fbm_tile(shape, scales=(32, 12, 4, 1.5), weights=(0.45, 0.3, 0.17, 0.08), seed=0):
    out = np.zeros(shape, dtype=np.float32)
    for i, (sc, wt) in enumerate(zip(scales, weights)):
        out += wt * _tile_noise(shape, scale=sc, seed=seed + i * 31)
    out = (out - out.min()) / (out.max() - out.min() + 1e-8)
    return out


def _load_font(candidates, size):
    for path in candidates:
        if os.path.exists(path):
            try:
                return ImageFont.truetype(path, size=size)
            except Exception:
                pass
    return ImageFont.load_default()


SANS_BOLD = [
    "/System/Library/Fonts/HelveticaNeue.ttc",
    "/System/Library/Fonts/Avenir Next.ttc",
    "/System/Library/Fonts/Helvetica.ttc",
]
MONO_FONT = [
    "/System/Library/Fonts/Menlo.ttc",
    "/System/Library/Fonts/Courier.ttc",
]


def gen_wool_twill(prefix, base_rgb, accent_rgb, size=1024, twill_freq=128, seed=10):
    """Realistic heavy wool twill coat fabric (2/2 diagonal twill + yarn fibers + heathering)."""
    y, x = np.mgrid[0:size, 0:size].astype(np.float32)
    u = x / size
    v = y / size

    # Warp & weft threads
    warp = 0.5 + 0.5 * np.sin(2 * math.pi * twill_freq * u)
    weft = 0.5 + 0.5 * np.sin(2 * math.pi * twill_freq * v)

    # 2/2 twill diagonal modulation
    diag = np.sin(2 * math.pi * (twill_freq * 0.5) * (u + v))
    twill_mask = 0.5 + 0.5 * np.tanh(2.5 * diag)

    # Micro yarn twist & felt fuzz
    fuzz = _fbm_tile((size, size), scales=(18, 6, 2, 0.8), weights=(0.3, 0.3, 0.25, 0.15), seed=seed)
    heather = _fbm_tile((size, size), scales=(24, 8, 2.5), weights=(0.4, 0.35, 0.25), seed=seed + 7)
    fine_fiber = _tile_noise((size, size), scale=0.7, seed=seed + 19)

    height = 0.42 * (twill_mask * warp + (1.0 - twill_mask) * weft) + 0.33 * fuzz + 0.25 * fine_fiber
    height = (height - height.min()) / (height.max() - height.min() + 1e-8)

    # Color blending: base yarn + accent warp/heather + subtle warm/cool variation
    base = np.array(base_rgb, dtype=np.float32)
    acc = np.array(accent_rgb, dtype=np.float32)
    mix = np.clip(0.28 * twill_mask + 0.42 * heather + 0.18 * (fine_fiber - 0.5), 0.0, 1.0)
    col = base[None, None, :] * (1.0 - mix[:, :, None]) + acc[None, None, :] * mix[:, :, None]
    # Darken micro valleys slightly (ambient occlusion in weave)
    ao = 0.82 + 0.24 * height
    col = np.clip(col * ao[:, :, None], 0.0, 1.0)

    rough = np.clip(0.76 + 0.16 * (1.0 - height) + 0.06 * fine_fiber, 0.55, 0.96)

    _save_rgb(col, f"{prefix}_color.png")
    _save_gray(height, f"{prefix}_bump.png")
    _save_gray(rough, f"{prefix}_rough.png")


def gen_ribbed_knit(prefix, base_rgb, dark_rgb, size=1024, ribs=40, courses=72, seed=40):
    """Chunky ribbed V-stitch knit wool for scarves & sweater collars."""
    y, x = np.mgrid[0:size, 0:size].astype(np.float32)
    u = x / size
    v = y / size

    # Vertical rib columns
    rib_phase = (u * ribs) % 1.0
    rib_env = 0.5 - 0.5 * np.cos(2 * math.pi * rib_phase)  # 0 in valleys, 1 on ridges

    # Knit V-stitch chevron inside each rib
    v_shift = np.abs(rib_phase - 0.5) * 1.6
    stitch = 0.5 + 0.5 * np.sin(2 * math.pi * (v * courses + v_shift))
    yarn_twist = 0.5 + 0.5 * np.sin(2 * math.pi * (u * ribs * 4.0 - v * courses * 2.0))

    fuzz = _fbm_tile((size, size), scales=(10, 3, 1.0), weights=(0.35, 0.35, 0.3), seed=seed)
    heather = _fbm_tile((size, size), scales=(20, 6, 2.0), weights=(0.5, 0.3, 0.2), seed=seed + 5)

    height = 0.52 * rib_env * (0.55 + 0.45 * stitch) + 0.16 * yarn_twist * rib_env + 0.32 * fuzz
    height = (height - height.min()) / (height.max() - height.min() + 1e-8)

    base = np.array(base_rgb, dtype=np.float32)
    dark = np.array(dark_rgb, dtype=np.float32)
    c_mix = np.clip(0.65 * (0.35 + 0.65 * height) + 0.25 * heather, 0.0, 1.0)
    col = dark[None, None, :] * (1.0 - c_mix[:, :, None]) + base[None, None, :] * c_mix[:, :, None]

    _save_rgb(col, f"{prefix}_color.png")
    _save_gray(height, f"{prefix}_bump.png")


def gen_terrazzo(size=2048, seed=101):
    """Polished international airport terrazzo tiles with aggregate chips, grout lines, scuff roughness."""
    rng = np.random.default_rng(seed)
    base_noise = _fbm_tile((size, size), scales=(48, 16, 4), weights=(0.5, 0.35, 0.15), seed=seed)

    # Warm-cool neutral concrete matrix (slightly warm stone gray)
    col = np.zeros((size, size, 3), dtype=np.float32)
    col[:, :, 0] = 0.30 + 0.055 * base_noise
    col[:, :, 1] = 0.305 + 0.052 * base_noise
    col[:, :, 2] = 0.315 + 0.050 * base_noise

    # Aggregate marble chips rendered via PIL polygons (tiled seamlessly)
    chip_img = Image.fromarray((col * 255).astype(np.uint8), mode="RGB")
    draw = ImageDraw.Draw(chip_img)
    chip_palette = [
        (192, 188, 178), (156, 152, 144), (58, 60, 66), (78, 82, 88),
        (132, 122, 110), (210, 202, 188), (105, 96, 86), (172, 158, 138),
    ]
    for _ in range(9500):
        cx = rng.integers(0, size)
        cy = rng.integers(0, size)
        rad = rng.uniform(2.0, 11.0) ** 0.92
        n_pts = int(rng.integers(4, 7))
        angles = np.sort(rng.uniform(0, 2 * math.pi, n_pts))
        radii = rad * rng.uniform(0.55, 1.25, n_pts)
        pts = [(cx + r * math.cos(a), cy + r * math.sin(a)) for r, a in zip(radii, angles)]
        c = chip_palette[int(rng.integers(0, len(chip_palette)))]
        # Wrap around edges for seamless tiling
        for ox in (-size, 0, size):
            for oy in (-size, 0, size):
                if -20 <= cx + ox <= size + 20 and -20 <= cy + oy <= size + 20:
                    draw.polygon([(px + ox, py + oy) for px, py in pts], fill=c)

    col = np.asarray(chip_img, dtype=np.float32) / 255.0
    col = gaussian_filter(col, sigma=(0.45, 0.45, 0.0), mode="wrap")

    # Expansion tile grid (4x4 tiles per texture repeat -> brass/dark-gray thin divider strips)
    tiles = 4
    step = size // tiles
    grout = np.zeros((size, size), dtype=np.float32)
    for i in range(tiles):
        p = i * step
        grout[max(0, p - 2):min(size, p + 3), :] = 1.0
        grout[:, max(0, p - 2):min(size, p + 3)] = 1.0
    grout_soft = gaussian_filter(grout, sigma=0.8, mode="wrap")

    # Slight brass-slate expansion strip color
    strip_col = np.array([0.16, 0.155, 0.145], dtype=np.float32)
    col = col * (1.0 - 0.85 * grout_soft[:, :, None]) + strip_col[None, None, :] * (0.85 * grout_soft[:, :, None])

    # Foot traffic scuff roughness (polished 0.14 to gently scuffed 0.34)
    scuff = _fbm_tile((size, size), scales=(90, 26, 7), weights=(0.5, 0.35, 0.15), seed=seed + 13)
    micro = _tile_noise((size, size), scale=1.5, seed=seed + 29)
    rough = np.clip(0.13 + 0.17 * scuff + 0.05 * micro + 0.42 * grout_soft, 0.08, 0.82)
    bump = np.clip(0.55 - 0.40 * grout_soft + 0.08 * micro, 0.0, 1.0)

    _save_rgb(col, "terrazzo_color.png")
    _save_gray(rough, "terrazzo_rough.png")
    _save_gray(bump, "terrazzo_bump.png")


def gen_rain_glass(size=1024, seed=202):
    """Raindrops & vertical water streaks on twilight terminal curtain wall glass."""
    rng = np.random.default_rng(seed)
    bump = np.zeros((size, size), dtype=np.float32)
    rough = np.full((size, size), 0.11, dtype=np.float32)  # Slight damp mist on glass

    # Vertical wet streaks
    for _ in range(130):
        x = int(rng.integers(0, size))
        y0 = int(rng.integers(0, size))
        length = int(rng.integers(80, 420))
        width = rng.uniform(1.0, 3.2)
        for dy in range(length):
            yy = (y0 + dy) % size
            wiggle = int(round(1.6 * math.sin(dy * 0.06 + x)))
            xx = (x + wiggle) % size
            t = dy / length
            rad = max(1, int(width * (0.4 + 0.9 * t)))
            for dx in range(-rad, rad + 1):
                px = (xx + dx) % size
                val = math.exp(-(dx * dx) / (rad * rad * 0.6 + 0.1)) * (0.35 + 0.65 * t)
                if val > bump[yy, px]:
                    bump[yy, px] = val
                rough[yy, px] = min(rough[yy, px], 0.025)
        # Tear droplet head at bottom of streak
        hy = (y0 + length) % size
        hx = (x + int(round(1.6 * math.sin(length * 0.06 + x)))) % size
        dr = int(rng.integers(4, 10))
        for dy2 in range(-dr, dr + 1):
            for dx2 in range(-dr, dr + 1):
                d2 = (dx2 * dx2 + (dy2 * 0.78) ** 2) / (dr * dr)
                if d2 < 1.0:
                    yy = (hy + dy2) % size
                    xx = (hx + dx2) % size
                    val = math.sqrt(1.0 - d2)
                    bump[yy, xx] = max(bump[yy, xx], val)
                    rough[yy, xx] = 0.015

    # Fine scattered mist droplets
    for _ in range(2800):
        cx = int(rng.integers(0, size))
        cy = int(rng.integers(0, size))
        dr = int(rng.integers(2, 5))
        for dy2 in range(-dr, dr + 1):
            for dx2 in range(-dr, dr + 1):
                d2 = (dx2 * dx2 + dy2 * dy2) / (dr * dr)
                if d2 < 1.0:
                    yy = (cy + dy2) % size
                    xx = (cx + dx2) % size
                    val = 0.7 * math.sqrt(1.0 - d2)
                    bump[yy, xx] = max(bump[yy, xx], val)
                    rough[yy, xx] = 0.02

    bump = gaussian_filter(bump, sigma=0.9, mode="wrap")
    _save_gray(np.clip(bump, 0, 1), "rain_glass_bump.png")
    _save_gray(np.clip(rough, 0, 1), "rain_glass_rough.png")


def gen_fids_board():
    """Crisp International Arrivals Flight Information Display (FIDS) texture."""
    W, H = 2048, 1024
    img = Image.new("RGB", (W, H), (11, 16, 24))
    draw = ImageDraw.Draw(img)

    f_title = _load_font(SANS_BOLD, 62)
    f_clock = _load_font(MONO_FONT, 54)
    f_col = _load_font(SANS_BOLD, 30)
    f_row = _load_font(MONO_FONT, 42)
    f_stat = _load_font(SANS_BOLD, 38)

    # Top warm amber accent header bar
    draw.rectangle([0, 0, W, 128], fill=(22, 30, 44))
    draw.rectangle([0, 124, W, 132], fill=(242, 183, 15))
    # Stylized landing plane icon (geometric polygon)
    draw.polygon([(46, 78), (94, 62), (108, 42), (122, 46), (112, 68), (138, 76), (134, 86), (104, 80), (92, 94), (82, 92), (88, 76), (48, 86)], fill=(242, 183, 15))
    draw.text((166, 32), "ARRIVALS   —   INTERNATIONAL", font=f_title, fill=(248, 244, 232))
    draw.text((1808, 36), "18:42", font=f_clock, fill=(242, 198, 75))

    # Column labels
    draw.rectangle([0, 132, W, 192], fill=(16, 22, 34))
    cols = [(56, "TIME"), (260, "FLIGHT"), (540, "FROM"), (1160, "BELT"), (1440, "STATUS")]
    for cx, txt in cols:
        draw.text((cx, 146), txt, font=f_col, fill=(140, 162, 190))

    rows = [
        ("18:10", "AF 114",  "PARIS CDG",     "04", "BAGGAGE",  (130, 195, 245), False),
        ("18:20", "LH 458",  "FRANKFURT",     "02", "BAGGAGE",  (130, 195, 245), False),
        ("18:30", "BA 283",  "LONDON LHR",    "06", "ARRIVED",  (110, 242, 148), True),
        ("18:45", "KL 605",  "AMSTERDAM",     "03", "LANDED",   (245, 206, 84),  False),
        ("18:55", "JL 062",  "TOKYO HND",     "08", "ON TIME",  (220, 226, 234), False),
        ("19:10", "SQ 026",  "SINGAPORE",     "05", "ON TIME",  (220, 226, 234), False),
        ("19:25", "LX 040",  "ZURICH",        "01", "EXPECTED", (215, 195, 145), False),
        ("19:40", "IB 6251", "MADRID",        "07", "ON TIME",  (220, 226, 234), False),
    ]

    row_h = 98
    for idx, (tm, flt, frm, belt, stat, st_col, hi) in enumerate(rows):
        y0 = 204 + idx * row_h
        if hi:
            bg = (22, 54, 42)
        else:
            bg = (14, 20, 30) if idx % 2 == 0 else (18, 25, 37)
        draw.rectangle([20, y0, W - 20, y0 + row_h - 8], fill=bg)
        if hi:
            draw.rectangle([20, y0, 32, y0 + row_h - 8], fill=(110, 242, 148))
        fg = (255, 252, 240) if hi else (216, 224, 235)
        draw.text((56, y0 + 22), tm, font=f_row, fill=(242, 198, 75) if hi else fg)
        draw.text((260, y0 + 22), flt, font=f_row, fill=fg)
        draw.text((540, y0 + 22), frm, font=f_row, fill=fg)
        draw.text((1175, y0 + 22), belt, font=f_row, fill=(242, 198, 75))
        # Status pill
        if hi:
            draw.rounded_rectangle([1425, y0 + 14, 1745, y0 + 74], radius=10, fill=(38, 128, 72))
            draw.text((1462, y0 + 21), stat, font=f_stat, fill=(245, 255, 245))
        else:
            draw.text((1440, y0 + 23), stat, font=f_stat, fill=st_col)

    # Subtle scanline/LCD grid feel
    arr = np.asarray(img, dtype=np.float32) / 255.0
    arr[::4, :, :] *= 0.93
    _save_rgb(arr, "fids_arrivals.png")


def gen_airport_signs():
    """Illuminated overhead airport wayfinding signage."""
    # Main Arrivals overhead sign (amber yellow + dark charcoal international style)
    W, H = 2048, 448
    img = Image.new("RGB", (W, H), (240, 184, 24))
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, W, 24], fill=(24, 28, 34))
    draw.rectangle([0, H - 24, W, H], fill=(24, 28, 34))
    draw.rectangle([1280, 24, W, H - 24], fill=(28, 33, 42))

    f_big = _load_font(SANS_BOLD, 148)
    f_sub = _load_font(SANS_BOLD, 74)
    # Down-arrow icon on left
    draw.polygon([(140, 120), (200, 120), (200, 255), (255, 200), (295, 240), (170, 355), (45, 240), (85, 200), (140, 255)], fill=(22, 26, 32))
    draw.text((345, 130), "Arrivals", font=f_big, fill=(22, 26, 32))

    # Right dark panel: Terminal 2 / Meet & Greet
    draw.text((1345, 118), "Terminal 2", font=f_sub, fill=(242, 188, 36))
    draw.text((1345, 224), "Meet & Greet", font=f_sub, fill=(238, 240, 244))
    img.save(os.path.join(TEX_DIR, "sign_arrivals.png"))

    # Secondary Baggage / Exit sign
    img2 = Image.new("RGB", (1536, 384), (24, 30, 40))
    d2 = ImageDraw.Draw(img2)
    d2.rectangle([0, 0, 1536, 18], fill=(240, 184, 24))
    f_m = _load_font(SANS_BOLD, 96)
    d2.text((90, 125), "Baggage Claim  ·  Customs", font=f_m, fill=(242, 244, 248))
    img2.save(os.path.join(TEX_DIR, "sign_baggage.png"))


def gen_kraft_paper(size=1024, seed=303):
    """Crinkled fibrous brown kraft paper for Arthur's flower bouquet."""
    crinkle = _fbm_tile((size, size), scales=(36, 14, 5, 1.8), weights=(0.4, 0.3, 0.2, 0.1), seed=seed)
    fibers = _tile_noise((size, size), scale=1.2, seed=seed + 9)
    # Sharp fold creases
    y, x = np.mgrid[0:size, 0:size].astype(np.float32) / size
    folds = np.abs(np.sin(2 * math.pi * (3.0 * x + 2.0 * y + 0.4 * crinkle)))
    height = np.clip(0.55 * crinkle + 0.30 * folds + 0.15 * fibers, 0, 1)

    base = np.array([0.62, 0.47, 0.31], dtype=np.float32)
    dark = np.array([0.44, 0.32, 0.20], dtype=np.float32)
    col = dark[None, None, :] * (1.0 - height[:, :, None]) + base[None, None, :] * height[:, :, None]
    _save_rgb(col, "kraft_paper_color.png")
    _save_gray(height, "kraft_paper_bump.png")


def gen_iris(name, outer_rgb, inner_rgb, gold_rgb, size=512, seed=404):
    """Rich detailed human iris texture (UV centered at 0.5, 0.5)."""
    y, x = np.mgrid[0:size, 0:size].astype(np.float32)
    nx = (x - size * 0.5) / (size * 0.5)
    ny = (y - size * 0.5) / (size * 0.5)
    r = np.sqrt(nx * nx + ny * ny)
    theta = np.arctan2(ny, nx)

    # Radial iris stroma fibers
    rng = np.random.default_rng(seed)
    fibers = np.zeros_like(r)
    for k in range(1, 38):
        amp = rng.uniform(0.02, 0.11) / math.sqrt(k)
        ph = rng.uniform(0, 2 * math.pi)
        fibers += amp * np.sin(k * theta * 2.0 + ph + 3.0 * r)
    fibers = 0.5 + 0.5 * np.tanh(2.2 * fibers)

    # Sclera background (warm off-white with faint capillary warmth at edges)
    col = np.ones((size, size, 3), dtype=np.float32) * np.array([0.93, 0.90, 0.87], dtype=np.float32)[None, None, :]

    # Iris zone (r < 0.48)
    iris_rad = 0.46
    pupil_rad = 0.175
    limbal = np.exp(-((r - iris_rad) / 0.045) ** 2)
    in_iris = np.clip((iris_rad - r) / 0.025 + 0.5, 0.0, 1.0)
    t_r = np.clip((r - pupil_rad) / (iris_rad - pupil_rad), 0.0, 1.0)

    c_out = np.array(outer_rgb, dtype=np.float32)
    c_in = np.array(inner_rgb, dtype=np.float32)
    c_gold = np.array(gold_rgb, dtype=np.float32)

    iris_col = c_in[None, None, :] * (1.0 - t_r[:, :, None]) + c_out[None, None, :] * t_r[:, :, None]
    # Golden collarette ring around pupil
    collarette = np.exp(-((r - (pupil_rad + 0.075)) / 0.055) ** 2) * fibers
    iris_col = iris_col * (0.68 + 0.58 * fibers[:, :, None]) + c_gold[None, None, :] * (0.45 * collarette[:, :, None])
    # Dark limbal outer ring
    iris_col *= (1.0 - 0.58 * limbal[:, :, None])
    iris_col = np.clip(iris_col, 0.0, 1.0)

    col = col * (1.0 - in_iris[:, :, None]) + iris_col * in_iris[:, :, None]

    # Deep black pupil
    in_pupil = np.clip((pupil_rad - r) / 0.018 + 0.5, 0.0, 1.0)
    col *= (1.0 - 0.985 * in_pupil[:, :, None])

    _save_rgb(col, name)


def gen_skin_maps(size=1024):
    """Subtle skin micro-pore bump and warm organic skin variations."""
    pores = _fbm_tile((size, size), scales=(18, 5, 1.8, 0.7), weights=(0.25, 0.25, 0.30, 0.20), seed=505)
    _save_gray(pores, "skin_bump.png")

    # Fine skin tone mottling (for subtle realism under subsurface scattering)
    mottle_m = _fbm_tile((size, size), scales=(42, 14, 4), weights=(0.5, 0.35, 0.15), seed=511)
    # Maya warm olive-peach skin
    m_base = np.array([0.81, 0.62, 0.50], dtype=np.float32)
    m_warm = np.array([0.85, 0.59, 0.47], dtype=np.float32)
    m_col = m_base[None, None, :] * (1 - 0.35 * mottle_m[:, :, None]) + m_warm[None, None, :] * (0.35 * mottle_m[:, :, None])
    _save_rgb(m_col, "skin_maya_color.png")

    # Arthur slightly weathered warm rosy-tan skin
    mottle_a = _fbm_tile((size, size), scales=(36, 12, 3.5), weights=(0.45, 0.35, 0.20), seed=522)
    a_base = np.array([0.78, 0.58, 0.47], dtype=np.float32)
    a_warm = np.array([0.72, 0.50, 0.41], dtype=np.float32)
    a_col = a_base[None, None, :] * (1 - 0.40 * mottle_a[:, :, None]) + a_warm[None, None, :] * (0.40 * mottle_a[:, :, None])
    _save_rgb(a_col, "skin_arthur_color.png")


def gen_suitcase_tex(size=1024, seed=606):
    """Vintage scuffed deep-teal polycarbonate hardshell suitcase with subtle airline tag."""
    base = np.array([0.08, 0.25, 0.29], dtype=np.float32)
    scuff = _fbm_tile((size, size), scales=(40, 10, 2.5), weights=(0.45, 0.35, 0.20), seed=seed)
    col = base[None, None, :] * (0.85 + 0.30 * scuff[:, :, None])
    rough = np.clip(0.24 + 0.28 * scuff, 0.15, 0.65)
    _save_rgb(col, "suitcase_color.png")
    _save_gray(rough, "suitcase_rough.png")


def generate_all():
    print("Generating procedural textures into:", TEX_DIR)
    # Arthur deep slate-navy heavy wool coat
    gen_wool_twill("wool_navy", base_rgb=(0.055, 0.082, 0.145), accent_rgb=(0.11, 0.15, 0.23), seed=11)
    # Maya warm honey-ochre / golden mustard wool coat
    gen_wool_twill("wool_ochre", base_rgb=(0.68, 0.45, 0.13), accent_rgb=(0.82, 0.60, 0.22), seed=22)
    # Arthur charcoal wool trousers
    gen_wool_twill("wool_charcoal", base_rgb=(0.11, 0.115, 0.125), accent_rgb=(0.18, 0.185, 0.195), seed=33)
    # Arthur burgundy ribbed knit scarf
    gen_ribbed_knit("knit_burgundy", base_rgb=(0.46, 0.085, 0.11), dark_rgb=(0.20, 0.032, 0.048), seed=41)
    # Maya cream chunky knit scarf & Arthur sweater collar
    gen_ribbed_knit("knit_cream", base_rgb=(0.89, 0.84, 0.75), dark_rgb=(0.66, 0.60, 0.50), seed=42)
    # Airport terrazzo floor
    gen_terrazzo(size=2048, seed=101)
    # Rainy twilight curtain wall glass
    gen_rain_glass(size=1024, seed=202)
    # FIDS & airport wayfinding signage
    gen_fids_board()
    gen_airport_signs()
    # Kraft paper bouquet wrap
    gen_kraft_paper(size=1024, seed=303)
    # Detailed irises
    gen_iris("iris_maya.png", outer_rgb=(0.16, 0.09, 0.04), inner_rgb=(0.44, 0.26, 0.11), gold_rgb=(0.76, 0.56, 0.22), seed=401)
    gen_iris("iris_arthur.png", outer_rgb=(0.16, 0.23, 0.30), inner_rgb=(0.36, 0.48, 0.56), gold_rgb=(0.68, 0.62, 0.40), seed=402)
    # Skin maps
    gen_skin_maps(size=1024)
    # Suitcase
    gen_suitcase_tex(size=1024, seed=606)
    print("All procedural textures generated successfully!")


if __name__ == "__main__":
    generate_all()
