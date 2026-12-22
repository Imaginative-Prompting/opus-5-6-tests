"""Procedural texture generator (100% Python + NumPy + PIL, zero external assets)."""
import os
import math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TEX_DIR = os.path.join(PROJECT_ROOT, "work", "textures")


def _load_font(names, size):
    font_dirs = [
        "/System/Library/Fonts/Supplemental",
        "/System/Library/Fonts",
        "/Library/Fonts",
    ]
    for name in names:
        for d in font_dirs:
            path = os.path.join(d, name)
            if os.path.exists(path):
                try:
                    return ImageFont.truetype(path, size)
                except Exception:
                    pass
    return ImageFont.load_default()


def generate_cat_eye_iris(path, size=1024):
    """Generate a hyper-detailed feline emerald-gold iris radial stroma texture."""
    y, x = np.mgrid[-1:1:complex(0, size), -1:1:complex(0, size)]
    r = np.sqrt(x * x + y * y)
    theta = np.arctan2(y, x)

    # Multi-frequency angular fibers (stroma crypts & radial strands)
    rng = np.random.default_rng(42)
    fibers = np.zeros_like(r)
    for freq, amp in [(24, 0.25), (53, 0.22), (97, 0.18), (181, 0.14), (313, 0.10)]:
        phase = rng.uniform(0, 2 * np.pi)
        warp = 0.08 * np.sin(r * 14.0 + phase * 0.7)
        fibers += amp * np.sin(theta * freq + phase + warp * freq * 0.08)
    fibers = 0.5 + 0.5 * np.tanh(fibers * 1.4)

    # Secondary fine lace pattern
    lace = 0.5 + 0.5 * np.sin(r * 42.0 + np.sin(theta * 31.0) * 1.5)
    detail = np.clip(0.72 * fibers + 0.28 * lace, 0.0, 1.0)

    # Color zones of a real ginger tabby's striking amber-emerald eye:
    # Inner gold-amber ring -> luminous chartreuse/emerald mid-iris -> deep forest limbal ring
    c_inner = np.array([0.96, 0.68, 0.16])   # Warm liquid amber-gold
    c_mid_a = np.array([0.48, 0.76, 0.22])   # Bright feline chartreuse-emerald
    c_mid_b = np.array([0.22, 0.52, 0.18])   # Deep jade stroma shadow
    c_outer = np.array([0.07, 0.16, 0.08])   # Dark limbal border

    t_inner = np.clip((r - 0.14) / 0.26, 0.0, 1.0)
    t_outer = np.clip((r - 0.70) / 0.24, 0.0, 1.0)

    mid_col = c_mid_b[None, None, :] * (1.0 - detail[:, :, None]) + c_mid_a[None, None, :] * detail[:, :, None]
    col = c_inner[None, None, :] * (1.0 - t_inner[:, :, None]) + mid_col * t_inner[:, :, None]
    col = col * (1.0 - t_outer[:, :, None]) + c_outer[None, None, :] * t_outer[:, :, None]

    # Subtle golden flecks scattered in mid-iris
    fleck_noise = np.sin(x * 37.0 + y * 29.0) * np.cos(x * 53.0 - y * 41.0)
    flecks = np.clip((fleck_noise - 0.68) * 5.0, 0.0, 1.0) * (1.0 - t_outer) * (r > 0.25)
    col = np.clip(col + flecks[:, :, None] * np.array([0.45, 0.34, 0.05])[None, None, :], 0.0, 1.0)

    # Add warm specular warmth variation around circumference
    col = np.clip(col * (0.88 + 0.22 * detail[:, :, None]), 0.0, 1.0)
    img = Image.fromarray((col * 255).astype(np.uint8), mode='RGB')
    img.save(path)


def generate_cereal_box(path, size=1024):
    """Create a vibrant retro-modern cereal box texture (front + sides UV layout)."""
    img = Image.new('RGB', (size, size), (242, 186, 46))
    draw = ImageDraw.Draw(img)

    # Subtle warm paper grain background
    rng = np.random.default_rng(7)
    arr = np.array(img, dtype=np.float32)
    noise = rng.normal(0, 3.5, arr.shape)
    img = Image.fromarray(np.clip(arr + noise, 0, 255).astype(np.uint8))
    draw = ImageDraw.Draw(img)

    # Sunburst rays radiating from center of box front (x: 0..760, y: 0..1024)
    cx, cy = 380, 560
    for i in range(18):
        a0 = i * (2 * math.pi / 18)
        a1 = a0 + (math.pi / 18)
        pts = [
            (cx, cy),
            (cx + int(900 * math.cos(a0)), cy + int(900 * math.sin(a0))),
            (cx + int(900 * math.cos(a1)), cy + int(900 * math.sin(a1))),
        ]
        draw.polygon(pts, fill=(248, 204, 72))

    # Red-orange header ribbon
    draw.rectangle([0, 0, 760, 110], fill=(208, 62, 34))
    draw.rectangle([0, 110, 760, 125], fill=(252, 245, 224))

    # Side panel (right 264 px)
    draw.rectangle([760, 0, size, size], fill=(212, 66, 36))
    draw.rectangle([782, 60, size - 22, 420], fill=(252, 246, 232))
    f_tiny = _load_font(["Arial Bold.ttf", "Arial.ttf"], 22)
    f_med = _load_font(["Arial Rounded Bold.ttf", "Arial Black.ttf"], 42)
    f_big = _load_font(["Arial Black.ttf", "Arial Rounded Bold.ttf"], 98)
    f_sub = _load_font(["Arial Rounded Bold.ttf", "Arial Bold.ttf"], 36)

    draw.text((798, 76), "NUTRITION", fill=(32, 30, 28), font=f_tiny)
    for row in range(11):
        ry = 120 + row * 25
        draw.line([(796, ry), (size - 36, ry)], fill=(60, 58, 55), width=2)

    # Front header text
    draw.text((225, 32), "WHOLE GRAIN", fill=(255, 248, 228), font=f_sub)
    # Main title with drop shadow
    for ox, oy, col in [(6, 6, (124, 34, 16)), (0, 0, (255, 250, 238))]:
        draw.text((130 + ox, 155 + oy), "HONEY", fill=col, font=f_big)
        draw.text((145 + ox, 255 + oy), "CRISP!", fill=col, font=f_big)

    # Stylized ceramic bowl filled with golden cereal rings
    draw.ellipse([155, 505, 605, 725], fill=(44, 118, 128), outline=(255, 250, 238), width=8)
    draw.pieslice([155, 560, 605, 860], 0, 180, fill=(36, 98, 108), outline=(255, 250, 238), width=8)
    # Milk pool
    draw.ellipse([178, 520, 582, 678], fill=(252, 248, 238))
    # Golden cereal rings piled up
    rng2 = np.random.default_rng(19)
    for _ in range(38):
        rx = int(rng2.uniform(210, 545))
        ry = int(rng2.uniform(500, 645))
        rad = int(rng2.uniform(22, 30))
        draw.ellipse([rx - rad, ry - rad, rx + rad, ry + rad], fill=(228, 152, 42), outline=(176, 102, 20), width=4)
        ir = rad // 2
        draw.ellipse([rx - ir, ry - ir, rx + ir, ry + ir], fill=(252, 248, 238))

    # Footer banner
    draw.rectangle([0, 910, 760, size], fill=(44, 118, 128))
    draw.text((155, 945), "TOASTED OAT RINGS", fill=(255, 248, 230), font=f_med)
    img.save(path)


def generate_wall_art_botanical(path, size=1024):
    """Mid-century warm linen botanical gallery print."""
    img = Image.new('RGB', (size, size), (242, 235, 221))
    draw = ImageDraw.Draw(img)

    # Warm terracotta sun arch background
    draw.pieslice([160, 180, 864, 900], 180, 360, fill=(214, 134, 96))
    draw.rectangle([160, 540, 864, 860], fill=(214, 134, 96))

    # Minimalist olive/sage botanical stems & leaves
    stem_col = (44, 68, 52)
    leaf_col = (64, 96, 72)
    leaf_col2 = (46, 74, 56)
    draw.line([(512, 870), (500, 320)], fill=stem_col, width=10)
    draw.line([(506, 720), (350, 480)], fill=stem_col, width=8)
    draw.line([(504, 660), (670, 440)], fill=stem_col, width=8)

    leaves = [
        (500, 300, 56, 95, 0, leaf_col),
        (430, 400, 52, 88, -35, leaf_col2),
        (575, 390, 52, 88, 35, leaf_col),
        (340, 470, 54, 92, -45, leaf_col),
        (415, 565, 48, 84, -55, leaf_col2),
        (675, 435, 54, 92, 42, leaf_col2),
        (615, 550, 50, 86, 52, leaf_col),
        (445, 690, 46, 78, -50, leaf_col),
        (575, 680, 46, 78, 50, leaf_col2),
    ]
    for lx, ly, rx, ry, ang, col in leaves:
        layer = Image.new('RGBA', (size, size), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        ld.ellipse([lx - rx, ly - ry, lx + rx, ly + ry], fill=col + (255,))
        layer = layer.rotate(ang, center=(lx, ly), resample=Image.BICUBIC)
        img.paste(layer, (0, 0), layer)

    # Subtle cream mat border
    draw = ImageDraw.Draw(img)
    draw.rectangle([0, 0, size, 65], fill=(246, 241, 232))
    draw.rectangle([0, size - 65, size, size], fill=(246, 241, 232))
    draw.rectangle([0, 0, 65, size], fill=(246, 241, 232))
    draw.rectangle([size - 65, 0, size, size], fill=(246, 241, 232))

    # Fine paper texture
    rng = np.random.default_rng(11)
    arr = np.array(img, dtype=np.float32) + rng.normal(0, 2.5, (size, size, 3))
    Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).save(path)


def generate_wall_art_midcentury(path, size=1024):
    """Mid-century abstract Bauhaus-inspired geometric print."""
    img = Image.new('RGB', (size, size), (244, 238, 226))
    draw = ImageDraw.Draw(img)

    draw.ellipse([150, 140, 640, 630], fill=(224, 168, 58))
    draw.pieslice([390, 360, 880, 850], 90, 270, fill=(44, 78, 86))
    draw.rectangle([490, 210, 840, 470], fill=(196, 86, 56))
    draw.arc([190, 480, 740, 920], 180, 360, fill=(32, 30, 28), width=18)
    draw.ellipse([660, 560, 810, 710], fill=(34, 32, 30))

    # Mat border
    draw.rectangle([0, 0, size, 65], fill=(247, 243, 235))
    draw.rectangle([0, size - 65, size, size], fill=(247, 243, 235))
    draw.rectangle([0, 0, 65, size], fill=(247, 243, 235))
    draw.rectangle([size - 65, 0, size, size], fill=(247, 243, 235))

    rng = np.random.default_rng(23)
    arr = np.array(img, dtype=np.float32) + rng.normal(0, 2.5, (size, size, 3))
    Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8)).save(path)


def generate_vacuum_top_decal(path, size=1024):
    """Sleek obsidian brushed radial metal texture with subtle industrial markings."""
    y, x = np.mgrid[-1:1:complex(0, size), -1:1:complex(0, size)]
    r = np.sqrt(x * x + y * y)
    theta = np.arctan2(y, x)

    # Fine concentric CNC brushed rings
    rings = 0.5 + 0.5 * np.sin(r * 420.0) * 0.5 + 0.25 * np.sin(r * 980.0)
    aniso = 0.5 + 0.5 * np.cos(theta * 2.0) * 0.15
    base = 0.08 + 0.035 * rings * aniso

    rgb = np.stack([base * 0.96, base * 0.98, base * 1.04], axis=-1)
    img = Image.fromarray(np.clip(rgb * 255, 0, 255).astype(np.uint8), mode='RGB')
    draw = ImageDraw.Draw(img)

    # Minimalist copper/silver seam rings
    c = size // 2
    for rad, col, w in [
        (int(size * 0.44), (92, 74, 62), 3),
        (int(size * 0.31), (55, 58, 64), 2),
        (int(size * 0.18), (118, 88, 66), 3),
    ]:
        draw.ellipse([c - rad, c - rad, c + rad, c + rad], outline=col, width=w)

    # Minimalist power button icon on front-top deck
    bx, by = c, int(size * 0.74)
    draw.arc([bx - 16, by - 16, bx + 16, by + 16], 300, 240, fill=(185, 195, 205), width=3)
    draw.line([(bx, by - 20), (bx, by - 4)], fill=(185, 195, 205), width=3)

    img.save(path)


def generate_all_textures():
    os.makedirs(TEX_DIR, exist_ok=True)
    files = {
        "cat_eye_iris": os.path.join(TEX_DIR, "cat_eye_iris.png"),
        "cereal_box": os.path.join(TEX_DIR, "cereal_box.png"),
        "wall_art_botanical": os.path.join(TEX_DIR, "wall_art_botanical.png"),
        "wall_art_midcentury": os.path.join(TEX_DIR, "wall_art_midcentury.png"),
        "vacuum_top_decal": os.path.join(TEX_DIR, "vacuum_top_decal.png"),
    }
    generate_cat_eye_iris(files["cat_eye_iris"])
    generate_cereal_box(files["cereal_box"])
    generate_wall_art_botanical(files["wall_art_botanical"])
    generate_wall_art_midcentury(files["wall_art_midcentury"])
    generate_vacuum_top_decal(files["vacuum_top_decal"])
    print("Generated textures:", list(files.keys()))
    return files


if __name__ == "__main__":
    generate_all_textures()
