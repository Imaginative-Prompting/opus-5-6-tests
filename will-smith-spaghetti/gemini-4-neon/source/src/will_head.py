"""
Procedural anatomical 3D head sculpt, facial hair, eyes, teeth, tongue,
and facial shape keys for Will Smith.

Coordinate convention (standard Blender, 1 unit = 1 meter):
  -Y = front (face looking toward -Y)
  +Y = back of skull
  +X = character's LEFT
  -X = character's RIGHT
  +Z = UP (z = 0.0 at eye center level)
"""

import math
import numpy as np
import bpy
import bmesh
from mathutils import Vector, Matrix


def srgb_to_lin(r, g, b, a=1.0):
    def conv(c):
        return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return (conv(r), conv(g), conv(b), a)


def smoothstep(e0, e1, x):
    d = e1 - e0
    safe_d = np.where(np.abs(d) < 1e-8, 1e-8, d)
    t = np.clip((x - e0) / safe_d, 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def gauss2(x, z, cx, cz, sx, sz):
    return np.exp(-0.5 * (((x - cx) / sx) ** 2 + ((z - cz) / sz) ** 2))


def gauss2_rot(x, z, cx, cz, sx, sz, angle_rad):
    dx = x - cx
    dz = z - cz
    ca = math.cos(angle_rad)
    sa = math.sin(angle_rad)
    u = dx * ca + dz * sa
    v = -dx * sa + dz * ca
    return np.exp(-0.5 * ((u / sx) ** 2 + (v / sz) ** 2))


def build_nonuniform_theta(nu=128):
    """
    Build NU angles around [-pi, pi) with high density across the front face
    (|theta| < 1.15 rad) and exact symmetry around theta=0.
    """
    half = nu // 2
    s = np.linspace(0.0, 1.0, half + 1)
    ang_pos = math.pi * (0.46 * s + 0.54 * (s ** 2.15))
    neg = -ang_pos[1:][::-1]
    pos = ang_pos[:-1]
    thetas = np.concatenate([neg, pos])
    assert len(thetas) == nu
    return thetas


def build_nonuniform_z():
    """
    Build vertical parameter rings from upper neck base up to crown.
    Guarantees exact rows on mouth slit (z=-0.0630) and eye slit (z=0.0000).
    """
    z_neck = np.linspace(-0.235, -0.114, 16, endpoint=False)
    z_chin = np.linspace(-0.114, -0.079, 10, endpoint=False)
    z_llip = np.linspace(-0.079, -0.063, 7, endpoint=False)
    z_ulip = np.linspace(-0.063, -0.043, 8, endpoint=False)
    z_mid = np.linspace(-0.043, -0.0085, 14, endpoint=False)
    z_eye_lo = np.linspace(-0.0085, 0.000, 4, endpoint=False)
    z_eye_hi = np.linspace(0.000, 0.0175, 7, endpoint=False)
    z_forehead = np.linspace(0.0175, 0.070, 13, endpoint=False)
    t_dome = np.linspace(0.0, 1.0, 12, endpoint=True)
    # Fuller, rounder cranial crown topping out cleanly around z=+0.1135
    z_dome = 0.070 + (0.1132 - 0.070) * np.sin(0.5 * math.pi * t_dome)

    zs = np.concatenate([z_neck, z_chin, z_llip, z_ulip, z_mid, z_eye_lo, z_eye_hi, z_forehead, z_dome])
    mouth_row = len(z_neck) + len(z_chin) + len(z_llip)
    eye_row = mouth_row + len(z_ulip) + len(z_mid) + len(z_eye_lo)
    assert abs(zs[mouth_row] - (-0.063)) < 1e-6
    assert abs(zs[eye_row] - 0.0) < 1e-6
    return zs, mouth_row, eye_row


def eval_head_grid(thetas, zs):
    """
    Evaluate 3D coordinates (X, Y, Z) of shape (NV, NU) for Will Smith's head & neck.
    Calibrated directly against front, 3/4, and profile reference photos.
    """
    NV = len(zs)
    NU = len(thetas)
    T = np.broadcast_to(thetas[None, :], (NV, NU)).copy()
    Z0 = np.broadcast_to(zs[:, None], (NV, NU)).copy()

    absT = np.abs(T)
    front_cos = np.cos(T)
    side_sin = np.sin(T)
    front_mask = smoothstep(-0.2, 0.85, front_cos)
    back_mask = smoothstep(0.15, -0.75, front_cos)

    # ------------------------------------------------------------
    # 1. MACRO CRANIAL-FACIAL-NECK ENVELOPE
    # ------------------------------------------------------------
    # Broad, clean, rounded oval cranium (matching face-front-smiling.jpg:
    # flatter, fuller top dome, NOT egg-pointed!)
    zc_dome = 0.014
    zh_dome = 0.100  # crown at ~0.114
    u_top = np.clip((Z0 - zc_dome) / zh_dome, 0.0, 0.999)
    # Superellipsoid exponent (p=2.35) gives a natural broad human dome instead of a pointy egg!
    dome_scale = np.maximum(1.0 - (u_top ** 2.35), 1e-5) ** (1.0 / 2.20)

    rx_cran = 0.0778 * dome_scale
    ry_front_cran = 0.0985 * dome_scale
    ry_back_cran = 0.1060 * dome_scale

    # Smooth broad forehead fullness (Will's unmistakable clean wide forehead)
    forehead_full = 1.0 + 0.048 * np.exp(-0.5 * ((Z0 - 0.048) / 0.032) ** 2) * front_mask
    occip_full = 1.0 + 0.045 * np.exp(-0.5 * ((Z0 - 0.014) / 0.045) ** 2) * back_mask

    # Mandibular / jaw contour height z_jaw(theta)
    jaw_z = (
        -0.113 * np.exp(-0.5 * (absT / 0.62) ** 2)
        + (-0.076) * (1.0 - np.exp(-0.5 * (absT / 0.62) ** 2)) * (1.0 - smoothstep(1.35, 2.2, absT))
        + (-0.054) * smoothstep(1.35, 2.2, absT)
    )

    # Full, strong, handsome Will Smith face width tapering smoothly to rounded-square chin
    rx_face = (
        0.0778
        - 0.0025 * smoothstep(0.015, -0.028, Z0)
        - 0.0135 * smoothstep(-0.028, -0.080, Z0)
        - 0.0265 * smoothstep(-0.078, -0.113, Z0) ** 1.35
    )
    ry_front_face = (
        0.0975
        + 0.0060 * np.exp(-0.5 * ((Z0 + 0.062) / 0.025) ** 2)
        - 0.0030 * smoothstep(-0.075, -0.105, Z0)
        - 0.0180 * smoothstep(-0.101, -0.115, Z0) ** 1.6
    )
    ry_back_face = 0.1060 * (1.0 - 0.36 * smoothstep(0.005, -0.065, Z0))

    upper_w = smoothstep(-0.005, 0.025, Z0)
    rx_head = upper_w * rx_cran + (1.0 - upper_w) * rx_face
    ry_front = (upper_w * ry_front_cran + (1.0 - upper_w) * ry_front_face) * forehead_full
    ry_back = (upper_w * ry_back_cran + (1.0 - upper_w) * ry_back_face) * occip_full

    fb_w = smoothstep(-0.25, 0.25, front_cos)
    ry_head = fb_w * ry_front + (1.0 - fb_w) * ry_back

    # Natural anatomical temple plane, zygomatic arch, and jaw angle
    temple_hollow = -0.0032 * gauss2(absT, Z0, 1.04, 0.028, 0.24, 0.024)
    zygo_width = +0.0036 * gauss2(absT, Z0, 0.90, -0.016, 0.28, 0.020)
    gonion_bump = +0.0036 * gauss2(absT, Z0, 1.25, -0.073, 0.24, 0.016)
    rx_head = rx_head + temple_hollow + zygo_width + gonion_bump

    x_head = rx_head * side_sin
    y_head = -ry_head * front_cos

    # Subtle natural front facial plane (gentle broadness across forehead & cheeks)
    front_plane = 0.0042 * np.exp(-0.5 * (absT / 0.68) ** 2) * (1.0 - np.exp(-0.5 * (absT / 0.28) ** 2))
    front_plane *= smoothstep(-0.096, -0.045, Z0) * smoothstep(0.082, 0.042, Z0)
    y_head -= front_plane

    # --- NECK & SUBMENTAL TRANSITION ---
    neck_t = smoothstep(jaw_z + 0.014, jaw_z - 0.020, Z0)
    collar_flare = smoothstep(-0.145, -0.185, Z0)
    rx_neck = 0.0615 + 0.026 * (collar_flare ** 1.6)
    ry_neck = 0.0600 + 0.012 * (collar_flare ** 1.5)
    y_neck_center = 0.018 - 0.008 * smoothstep(-0.09, -0.185, Z0)

    x_neck = rx_neck * side_sin
    y_neck = y_neck_center - ry_neck * front_cos

    scm_angle = 0.72 - 0.42 * smoothstep(-0.105, -0.178, Z0)
    scm = 0.0028 * np.exp(-0.5 * ((absT - scm_angle) / 0.16) ** 2) * smoothstep(-0.095, -0.125, Z0) * smoothstep(-0.185, -0.165, Z0)
    adams_apple = 0.0028 * gauss2(absT, Z0, 0.0, -0.132, 0.18, 0.010)
    throat_pit = -0.0042 * gauss2(absT, Z0, 0.0, -0.175, 0.22, 0.014)
    y_neck -= (scm + adams_apple + throat_pit) * front_mask
    x_neck += 0.5 * scm * np.sign(side_sin)

    X = (1.0 - neck_t) * x_head + neck_t * x_neck
    Y = (1.0 - neck_t) * y_head + neck_t * y_neck
    Z = Z0.copy()

    # Crisp jawline edge + strong rounded chin + clean submental tuck
    jaw_edge = np.exp(-0.5 * ((Z0 - (jaw_z + 0.006)) / 0.010) ** 2) * smoothstep(1.55, 0.25, absT)
    Y -= 0.0036 * jaw_edge * front_cos
    X += 0.0024 * jaw_edge * side_sin

    chin_mound = 0.0065 * gauss2(X, Z, 0.0, -0.099, 0.024, 0.013) * front_mask
    submental_tuck = -0.0075 * gauss2(X, Z, 0.0, -0.118, 0.038, 0.011) * front_mask
    Y -= (chin_mound + submental_tuck)

    # ------------------------------------------------------------
    # 2. SCULPTED ANATOMICAL FACIAL LANDMARKS (Will Smith!)
    # ------------------------------------------------------------
    absX = np.abs(X)
    fmask = smoothstep(1.35, 0.45, absT) * smoothstep(-0.12, -0.09, Z)

    dY = np.zeros_like(Y)  # positive = FORWARD (-Y)
    dX = np.zeros_like(X)  # positive = OUTWARD
    dZ = np.zeros_like(Z)  # positive = UPWARD

    # --- A. FOREHEAD & BROW RIDGE ---
    dY += 0.0032 * gauss2(absX, Z, 0.0, 0.048, 0.038, 0.022) * fmask
    brow_z = 0.0185 + 0.0038 * np.exp(-0.5 * ((absX - 0.035) / 0.016) ** 2) - 0.0025 * smoothstep(0.042, 0.058, absX)
    brow_ridge = np.exp(-0.5 * ((Z - brow_z) / 0.0085) ** 2) * smoothstep(0.062, 0.045, absX)
    dY += 0.0046 * brow_ridge * fmask
    dY += 0.0028 * gauss2(absX, Z, 0.0, 0.0165, 0.013, 0.009) * fmask

    # --- B. EYE SOCKETS & EYELIDS ---
    orbit_dep = gauss2(absX, Z, 0.0325, 0.0005, 0.0195, 0.0135)
    inner_canthus_dep = gauss2(absX, Z, 0.0185, 0.001, 0.0085, 0.0095)
    dY -= (0.0096 * orbit_dep + 0.0050 * inner_canthus_dep) * fmask

    eye_dome = np.maximum(0.0, 1.0 - (((absX - 0.0325) / 0.0168) ** 2 + ((Z - 0.000) / 0.0115) ** 2))
    dY += 0.0072 * np.sqrt(eye_dome + 1e-6) * (eye_dome > 0.001) * fmask

    # Upper eyelid palpebral crease + gentle warm hood
    crease_z = 0.0068 + 0.0010 * np.cos((absX - 0.0325) / 0.016 * 1.5)
    upper_crease = np.exp(-0.5 * ((Z - crease_z) / 0.0020) ** 2) * smoothstep(0.048, 0.042, absX) * smoothstep(0.016, 0.022, absX)
    dY -= 0.0028 * upper_crease * fmask

    hood_z = 0.0108
    upper_hood = np.exp(-0.5 * ((Z - hood_z) / 0.0038) ** 2) * smoothstep(0.050, 0.040, absX) * smoothstep(0.018, 0.026, absX)
    dY += 0.0026 * upper_hood * fmask

    # Warm lower eyelid orbicularis roll (signature Will Smith smiling lower lid!)
    lower_roll_z = -0.0072 - 0.0010 * ((absX - 0.0325) / 0.015) ** 2
    lower_roll = np.exp(-0.5 * ((Z - lower_roll_z) / 0.0032) ** 2) * smoothstep(0.048, 0.038, absX) * smoothstep(0.016, 0.023, absX)
    dY += 0.0024 * lower_roll * fmask

    tear_z = -0.0135 - 0.0022 * smoothstep(0.022, 0.044, absX)
    tear_trough = np.exp(-0.5 * ((Z - tear_z) / 0.0032) ** 2) * smoothstep(0.044, 0.032, absX) * smoothstep(0.014, 0.020, absX)
    dY -= 0.0016 * tear_trough * fmask

    # --- C. WILL SMITH'S NOSE (Softly rounded, broad, friendly Will Smith nose!) ---
    dY -= 0.0026 * gauss2(absX, Z, 0.0, 0.0045, 0.0095, 0.0065) * fmask

    # Smooth gentle nasal bridge descending from nasion to tip
    t_nose = np.clip((0.003 - Z) / 0.036, 0.0, 1.0)
    nose_z_env = smoothstep(0.008, -0.002, Z) * smoothstep(-0.048, -0.034, Z)
    bridge_w = 0.0086 + 0.0042 * (t_nose ** 1.15)
    bridge_proj = (0.0020 + 0.0088 * (t_nose ** 0.90)) * nose_z_env
    bridge_profile = np.exp(-0.5 * (absX / bridge_w) ** 2.1)
    dY += bridge_proj * bridge_profile * fmask

    # Plump, softly ROUNDED ball-like Will Smith nasal tip (no pointy beak!)
    tip_dome = gauss2(absX, Z, 0.0, -0.0332, 0.0118, 0.0108)
    dY += 0.0090 * tip_dome * fmask
    dZ -= 0.0020 * tip_dome * fmask

    # Broad, soft, fleshy rounded alar wings (nostrils!)
    ala_dome = gauss2(absX, Z, 0.0150, -0.0358, 0.0072, 0.0068)
    dY += 0.0082 * ala_dome * fmask
    dX += 0.0032 * ala_dome * fmask
    dZ -= 0.0010 * ala_dome * fmask

    # Clean curved alar groove separating nostril wings from cheeks
    alar_groove = gauss2_rot(absX, Z, 0.0214, -0.0355, 0.0025, 0.0068, 0.25)
    dY -= 0.0030 * alar_groove * fmask

    # Subtle recessed nostril hollows underneath alae (softly shaded, clean curve)
    nostril_hole = gauss2_rot(absX, Z, 0.0096, -0.0408, 0.0044, 0.0026, -0.20)
    dY -= 0.0058 * nostril_hole * fmask
    dZ += 0.0032 * nostril_hole * fmask

    # Soft central columella curving down cleanly into philtrum
    columella = gauss2(absX, Z, 0.0, -0.0402, 0.0042, 0.0052)
    dY += 0.0046 * columella * fmask

    # --- D. CHEEKBONES (MALAR PADS), CHEEKS & NASOLABIAL FOLDS ---
    malar = gauss2_rot(absX, Z, 0.0435, -0.0195, 0.0195, 0.0145, -0.20)
    dY += 0.0068 * malar * fmask
    dX += 0.0028 * malar * fmask

    submalar = gauss2_rot(absX, Z, 0.049, -0.056, 0.015, 0.018, 0.15)
    dY -= 0.0022 * submalar * fmask
    dX -= 0.0014 * submalar * fmask

    nl_x = 0.0215 + 0.0165 * smoothstep(-0.037, -0.072, Z)
    nl_env = smoothstep(-0.035, -0.042, Z) * smoothstep(-0.076, -0.064, Z)
    nl_crease = np.exp(-0.5 * ((absX - nl_x) / 0.0034) ** 2) * nl_env
    nl_roll = np.exp(-0.5 * ((absX - (nl_x + 0.0065)) / 0.0075) ** 2) * nl_env
    dY -= 0.0020 * nl_crease * fmask
    dY += 0.0026 * nl_roll * fmask

    # --- E. PHILTRUM, MOUTH BARREL & FULL SCULPTED WILL SMITH LIPS ---
    mouth_barrel = gauss2(absX, Z, 0.0, -0.062, 0.028, 0.019)
    dY += 0.0062 * mouth_barrel * fmask

    philtrum_dip = gauss2(absX, Z, 0.0, -0.0495, 0.0042, 0.0052)
    philtrum_col = gauss2(absX, Z, 0.0062, -0.0505, 0.0028, 0.0055)
    dY -= 0.0018 * philtrum_dip * fmask
    dY += 0.0015 * philtrum_col * fmask

    # Full, warm, softly contoured upper & lower lips (plumper centrally, tucking gently at corners)
    cupid_z = -0.0566 + 0.0014 * np.exp(-0.5 * ((absX - 0.0070) / 0.0046) ** 2) - 0.0055 * (absX / 0.028) ** 2.0
    ulip_cush = np.exp(-0.5 * ((Z - (cupid_z - 0.0026)) / 0.0044) ** 2) * smoothstep(0.0295, 0.016, absX)
    ulip_tub = gauss2(absX, Z, 0.0, -0.0612, 0.0075, 0.0034)
    dY += (0.0064 * ulip_cush + 0.0022 * ulip_tub) * fmask

    llip_z = -0.0688 + 0.0048 * (absX / 0.028) ** 2.1
    llip_cush = np.exp(-0.5 * ((Z - llip_z) / 0.0048) ** 2) * smoothstep(0.0285, 0.015, absX)
    llip_mid = 1.0 - 0.12 * np.exp(-0.5 * (absX / 0.004) ** 2)
    dY += 0.0074 * llip_cush * llip_mid * fmask

    corner_pocket = gauss2(absX, Z, 0.0290, -0.0635, 0.0045, 0.0045)
    dY -= 0.0036 * corner_pocket * fmask

    mento_dip = gauss2(absX, Z, 0.0, -0.0815, 0.018, 0.0052)
    dY -= 0.0048 * mento_dip * fmask

    Y = Y - dY
    X = X + dX * np.sign(side_sin)
    Z = Z + dZ

    return X, Y, Z


def build_ear_mesh_data(side=1):
    """
    Build Will Smith's iconic sculpted ear (side=+1 left/+X, -1 right/-X).
    Refined in v3:
      - Soft, plump, ROUNDED earlobe (never pointy!)
      - Graceful natural outward flare (~15mm past skull on upper-mid helix, flush in front!)
      - Crisp curved helix roll, scapha trough, sculpted antihelix, deep concha, protruding tragus!
    """
    N_ANG = 24
    alphas = np.linspace(0.0, 2.0 * math.pi, N_ANG, endpoint=False)

    # Smooth anatomical ear silhouette in (Y_back, Z_up):
    # Top (+Z): broad rounded semicircle
    # Back (+Y): smooth C-curve sweeping down into plump rounded bottom earlobe!
    # Front (-Y): gently vertical flush attachment along temple/cheek!
    ca = np.cos(alphas)  # +1 top, -1 bottom
    sa = np.sin(alphas)  # +1 back, -1 front

    # Height: +0.032 top to -0.029 bottom = 61mm tall (signature iconic Will Smith ears!)
    z_out = 0.0315 * ca + 0.0018 * np.sin(2.0 * alphas)
    lobe_round = np.exp(-0.5 * ((ca + 0.85) / 0.35) ** 2)
    w_back = 0.0215 * (1.0 + 0.12 * ca - 0.22 * np.clip(-ca, 0.0, 1.0) ** 1.4) + 0.0022 * lobe_round
    w_front = 0.0110 * (1.0 - 0.10 * np.clip(-ca, 0.0, 1.0))
    y_out = np.where(sa >= 0.0, w_back * sa, w_front * sa)

    helix_mask = np.clip(
        smoothstep(-0.45, 0.25, sa) * smoothstep(-0.75, -0.15, ca) + 0.70 * smoothstep(0.45, 0.90, ca),
        0.0, 1.0,
    )
    lobe_mask = smoothstep(-0.35, -0.82, ca)
    front_tragus_mask = smoothstep(-0.40, -0.92, sa) * np.exp(-0.5 * ((ca + 0.20) / 0.42) ** 2)

    # Classic Will Smith outward cupped flare (~18-19mm upper-mid helix, flush in front!)
    back_flare_env = smoothstep(-0.52, 0.72, sa) * (0.48 + 0.52 * smoothstep(-0.85, 0.45, ca))
    flare = 0.0045 + 0.0178 * back_flare_env

    # 11 concentric sculpted stations from skull root -> back -> helix -> scapha -> antihelix -> concha!
    # Keep front side (sa < -0.3) compact & flush so the ear flows naturally out of the cheek!
    stations = [
        # (s_yz, x_base, x_flare_w)
        (0.56, 0.0000, 0.00),  # 0: root on skull
        (0.70, 0.0012, 0.30),  # 1: back sulcus curve
        (0.90, 0.0022, 0.74),  # 2: back of ear bowl
        (1.01, 0.0034, 1.00),  # 3: outer helix rim
        (0.97, 0.0056, 1.03),  # 4: rolled helix crest
        (0.87, 0.0046, 0.80),  # 5: helix inner curl
        (0.75, 0.0022, 0.50),  # 6: scapha trough
        (0.62, 0.0048, 0.54),  # 7: antihelix ridge
        (0.45, 0.0010, 0.18),  # 8: concha wall
        (0.25, -0.0022, 0.04), # 9: concha floor
        (0.11, -0.0042, 0.00), # 10: ear canal rim
    ]

    tilt = math.radians(12.0)
    ct, st = math.cos(tilt), math.sin(tilt)

    # Anchor snugly against Will's skull side
    base_x = 0.0715
    base_y = 0.0135
    base_z = -0.0165

    verts = []
    n_st = len(stations)
    for k, (syz, xb, fw) in enumerate(stations):
        for i in range(N_ANG):
            s_local = syz
            x_local = xb + fw * flare[i]

            if k == 4:  # thick soft rounded helix rim & fleshy earlobe cushion
                x_local += 0.0022 * helix_mask[i] + 0.0020 * lobe_mask[i]
            elif k == 5:
                x_local += 0.0012 * lobe_mask[i]
            elif k == 6:  # scapha groove on upper/back, plump solid flesh on earlobe
                x_local -= 0.0020 * helix_mask[i]
                x_local += 0.0032 * lobe_mask[i]
            elif k == 7:  # antihelix ridge + prominent tragus flap in front!
                x_local += 0.0018 * helix_mask[i] + 0.0024 * lobe_mask[i] + 0.0035 * front_tragus_mask[i]
            elif k in (8, 9):
                x_local += 0.0038 * lobe_mask[i] + 0.0020 * front_tragus_mask[i]

            ly = y_out[i] * s_local
            lz = z_out[i] * s_local
            if k in (4, 5):
                ly -= 0.0016 * helix_mask[i] * max(0.0, sa[i])

            ry = ly * ct + lz * st
            rz = -ly * st + lz * ct

            skull_curve_x = -0.0042 * ((ry / 0.025) ** 2 + (rz / 0.032) ** 2) * (1.0 - fw * 0.5)
            wx = side * (base_x + x_local + skull_curve_x)
            wy = base_y + ry
            wz = base_z + rz
            verts.append((wx, wy, wz))

    canal_center_idx = len(verts)
    verts.append((side * (base_x - 0.0060), base_y - 0.001, base_z - 0.002))

    faces = []
    for k in range(n_st - 1):
        for i in range(N_ANG):
            ni = (i + 1) % N_ANG
            v0 = k * N_ANG + i
            v1 = k * N_ANG + ni
            v2 = (k + 1) * N_ANG + ni
            v3 = (k + 1) * N_ANG + i
            if side > 0:
                faces.append((v0, v1, v2, v3))
            else:
                faces.append((v3, v2, v1, v0))

    last_base = (n_st - 1) * N_ANG
    for i in range(N_ANG):
        ni = (i + 1) % N_ANG
        if side > 0:
            faces.append((last_base + i, last_base + ni, canal_center_idx))
        else:
            faces.append((last_base + ni, last_base + i, canal_center_idx))

    root_loop = list(range(N_ANG))
    return verts, faces, root_loop


def create_will_head_mesh(name="Will_Head"):
    """
    Construct the complete single-manifold anatomical head + neck + sculpted ears
    with real slit eyelids, real slit mouth + deep oral cavity, exact upper/lower
    lip tags (for glitch-free JawOpen!), vertex groups, and rich anatomical Shape Keys!
    """
    NU = 128
    thetas = build_nonuniform_theta(NU)
    zs, mouth_row, eye_row = build_nonuniform_z()
    NV = len(zs)

    X, Y, Z = eval_head_grid(thetas, zs)

    bm = bmesh.new()

    grid = [[None] * NU for _ in range(NV)]
    for j in range(NV):
        for i in range(NU):
            grid[j][i] = bm.verts.new((float(X[j, i]), float(Y[j, i]), float(Z[j, i])))

    for j in range(NV - 1):
        for i in range(NU):
            ni = (i + 1) % NU
            bm.faces.new((grid[j][i], grid[j][ni], grid[j + 1][ni], grid[j + 1][i]))

    # Smooth rounded crown cap
    top_center = bm.verts.new((0.0, 0.004, 0.1142))
    for i in range(NU):
        ni = (i + 1) % NU
        bm.faces.new((grid[NV - 1][i], grid[NV - 1][ni], top_center))

    bm.verts.ensure_lookup_table()
    bm.edges.ensure_lookup_table()
    bm.faces.ensure_lookup_table()

    # Exact vertex role tags for glitch-free facial rigging!
    upper_mouth_verts_set = set()
    lower_mouth_verts_set = set()
    corner_mouth_verts_set = set()
    mouth_inner_verts_set = set()
    upper_eyelid_verts_set = {1: set(), -1: set()}
    lower_eyelid_verts_set = {1: set(), -1: set()}

    # ------------------------------------------------------------
    # CARVE REAL SLIT MOUTH & EXTRUDE ROLLED LIPS + ORAL CAVITY
    # ------------------------------------------------------------
    mouth_cols = []
    for i in range(NU):
        v = grid[mouth_row][i]
        if v.co.y < -0.05 and abs(v.co.x) <= 0.0282:
            mouth_cols.append(i)
    mouth_cols.sort(key=lambda idx: grid[mouth_row][idx].co.x)
    m_left_corner = mouth_cols[0]
    m_right_corner = mouth_cols[-1]
    m_interior = mouth_cols[1:-1]

    upper_lip_verts = [grid[mouth_row][i] for i in mouth_cols]
    lower_lip_verts = [grid[mouth_row][m_left_corner]]

    lower_face_set = set()
    for i in mouth_cols[:-1]:
        v0 = grid[mouth_row - 1][i]
        v1 = grid[mouth_row - 1][(i + 1) % NU]
        v2 = grid[mouth_row][(i + 1) % NU]
        v3 = grid[mouth_row][i]
        for f in v3.link_faces:
            if set(f.verts) == {v0, v1, v2, v3}:
                lower_face_set.add(f)

    dup_map = {}
    for i in m_interior:
        orig = grid[mouth_row][i]
        nv = bm.verts.new(orig.co.copy())
        dup_map[orig] = nv
        lower_lip_verts.append(nv)
    lower_lip_verts.append(grid[mouth_row][m_right_corner])

    faces_to_remove = list(lower_face_set)
    new_lower_face_verts = [[dup_map.get(v, v) for v in f.verts] for f in faces_to_remove]
    for f in faces_to_remove:
        bm.faces.remove(f)
    for fverts in new_lower_face_verts:
        bm.faces.new(fverts)

    # Tag exact upper, lower, and corner mouth boundary vertices!
    corner_mouth_verts_set.add(upper_lip_verts[0])
    corner_mouth_verts_set.add(upper_lip_verts[-1])
    for v in upper_lip_verts[1:-1]:
        upper_mouth_verts_set.add(v)
    for v in lower_lip_verts[1:-1]:
        lower_mouth_verts_set.add(v)
    # Also tag the grid rows immediately above/below the mouth slit!
    for i in mouth_cols:
        for dj in range(1, 5):
            upper_mouth_verts_set.add(grid[mouth_row + dj][i])
            lower_mouth_verts_set.add(grid[mouth_row - dj][i])

    # Sculpt gentle resting lip closure (~0.4mm natural line, crisp shadow seam!)
    n_m = len(mouth_cols)
    for k, (vu, vl) in enumerate(zip(upper_lip_verts, lower_lip_verts)):
        t = (k / (n_m - 1)) * 2.0 - 1.0
        env = max(0.0, 1.0 - t * t) ** 0.75
        line_z = -0.0630 + 0.0007 * math.exp(-0.5 * (t / 0.35) ** 2) + 0.0008 * (t ** 4)
        vu.co.z = line_z + 0.0003 * env
        vl.co.z = line_z - 0.0003 * env
        vu.co.y += 0.0026 * env
        vl.co.y += 0.0026 * env

    mouth_loop = upper_lip_verts + lower_lip_verts[-2:0:-1]

    cavity_specs = [
        (0.0040, 0.96, 0.0008, -0.0630),
        (0.0088, 0.94, 0.0028, -0.0625),
        (0.0170, 1.04, 0.0095, -0.0615),
        (0.0360, 1.12, 0.0155, -0.0585),
        (0.0560, 0.85, 0.0125, -0.0575),
    ]
    prev_loop = mouth_loop
    n_upper_m = len(upper_lip_verts)
    for ring_idx, (dy, sx, dz_exp, zc) in enumerate(cavity_specs):
        curr_loop = []
        for idx, v in enumerate(prev_loop):
            base_v = mouth_loop[idx]
            is_upper = (0 < idx < n_upper_m - 1)
            is_lower = (idx >= n_upper_m)
            if is_upper:
                nz = base_v.co.z + dz_exp * (1.0 - (base_v.co.x / 0.032) ** 2)
            elif is_lower:
                nz = base_v.co.z - dz_exp * (1.0 - (base_v.co.x / 0.032) ** 2)
            else:
                nz = zc
            nx = base_v.co.x * sx
            ny = base_v.co.y + dy
            nv = bm.verts.new((nx, ny, nz))
            curr_loop.append(nv)
            mouth_inner_verts_set.add(nv)
            # Tag inner cavity rings so lower inner lip & floor move cleanly with jaw!
            if is_upper:
                upper_mouth_verts_set.add(nv)
            elif is_lower:
                lower_mouth_verts_set.add(nv)
            else:
                corner_mouth_verts_set.add(nv)
        L = len(prev_loop)
        for idx in range(L):
            nidx = (idx + 1) % L
            bm.faces.new((prev_loop[nidx], prev_loop[idx], curr_loop[idx], curr_loop[nidx]))
        prev_loop = curr_loop

    throat_center = bm.verts.new((0.0, -0.038, -0.058))
    mouth_inner_verts_set.add(throat_center)
    L = len(prev_loop)
    for idx in range(L):
        nidx = (idx + 1) % L
        bm.faces.new((prev_loop[nidx], prev_loop[idx], throat_center))

    # ------------------------------------------------------------
    # CARVE REAL SLIT EYELIDS (Relaxed confident Will Smith almond eyes!)
    # ------------------------------------------------------------
    for side in (-1, 1):
        ecx = side * 0.0325
        ecy = -0.0755
        ecz = 0.000
        er = 0.0124

        eye_cols = []
        for i in range(NU):
            v = grid[eye_row][i]
            if v.co.y < -0.05 and (side * v.co.x) >= 0.0172 and (side * v.co.x) <= 0.0472:
                eye_cols.append(i)
        eye_cols.sort(key=lambda idx: grid[eye_row][idx].co.x)

        e_first = eye_cols[0]
        e_last = eye_cols[-1]
        e_int = eye_cols[1:-1]

        e_lower_faces = set()
        for i in eye_cols[:-1]:
            v0 = grid[eye_row - 1][i]
            v1 = grid[eye_row - 1][(i + 1) % NU]
            v2 = grid[eye_row][(i + 1) % NU]
            v3 = grid[eye_row][i]
            for f in v3.link_faces:
                if set(f.verts) == {v0, v1, v2, v3}:
                    e_lower_faces.add(f)

        e_upper_verts = [grid[eye_row][i] for i in eye_cols]
        e_lower_verts = [grid[eye_row][e_first]]
        e_dup = {}
        for i in e_int:
            orig = grid[eye_row][i]
            nv = bm.verts.new(orig.co.copy())
            e_dup[orig] = nv
            e_lower_verts.append(nv)
        e_lower_verts.append(grid[eye_row][e_last])

        ef_rem = list(e_lower_faces)
        ef_new = [[e_dup.get(v, v) for v in f.verts] for f in ef_rem]
        for f in ef_rem:
            bm.faces.remove(f)
        for fv in ef_new:
            bm.faces.new(fv)

        for v in e_upper_verts[1:-1]:
            upper_eyelid_verts_set[side].add(v)
        for v in e_lower_verts[1:-1]:
            lower_eyelid_verts_set[side].add(v)

        # Warm, relaxed, charismatic Will Smith eye aperture!
        # Upper lid gracefully covers the top ~18% of iris (+4.2mm peak), lower lid rests at bottom edge of iris (-3.2mm)!
        for k, (vu, vl) in enumerate(zip(e_upper_verts, e_lower_verts)):
            x_abs = abs(vu.co.x)
            s_io = np.clip((x_abs - 0.0175) / (0.0470 - 0.0175), 0.0, 1.0)
            arch = math.sin(math.pi * s_io)
            upper_z = 0.0041 * (arch ** 0.78) * (1.0 + 0.14 * math.sin(math.pi * (1.0 - s_io)))
            lower_z = -0.0031 * (arch ** 0.85)
            cant = 0.0010 * (s_io - 0.5)

            vu.co.z = ecz + upper_z + cant
            vl.co.z = ecz + lower_z + cant

            for vv in (vu, vl):
                dx = vv.co.x - ecx
                dz = vv.co.z - ecz
                r_lid = er + 0.0014
                rem = max(r_lid * r_lid - dx * dx - dz * dz, 0.00001)
                target_y = ecy - math.sqrt(rem)
                blend = math.sin(math.pi * s_io) ** 0.45
                vv.co.y = target_y * blend + (ecy - 0.0055) * (1.0 - blend)

        for i in eye_cols[1:-1]:
            v_above = grid[eye_row + 1][i]
            v_below = grid[eye_row - 1][i]
            vu = grid[eye_row][i]
            vl = e_dup[vu]
            v_above.co.z = max(v_above.co.z, vu.co.z + 0.0025)
            v_below.co.z = min(v_below.co.z, vl.co.z - 0.0024)
            upper_eyelid_verts_set[side].add(v_above)
            lower_eyelid_verts_set[side].add(v_below)

        eye_loop = e_upper_verts + e_lower_verts[-2:0:-1]
        prev_el = eye_loop
        lid_rings = [
            (0.0020, 0.99, 0.000),
            (0.0042, 1.03, 0.0012),
            (0.0110, 1.08, 0.0025),
        ]
        n_eu = len(e_upper_verts)
        for dy_in, sx_rel, dz_exp in lid_rings:
            curr_el = []
            for idx, v in enumerate(eye_loop):
                is_u = (0 < idx < n_eu - 1)
                is_l = (idx >= n_eu)
                nx = ecx + (v.co.x - ecx) * sx_rel
                nz = v.co.z + (dz_exp if is_u else (-dz_exp if is_l else 0.0))
                ny = v.co.y + dy_in
                nv = bm.verts.new((nx, ny, nz))
                curr_el.append(nv)
                if is_u:
                    upper_eyelid_verts_set[side].add(nv)
                elif is_l:
                    lower_eyelid_verts_set[side].add(nv)
            Le = len(prev_el)
            for idx in range(Le):
                nidx = (idx + 1) % Le
                bm.faces.new((prev_el[nidx], prev_el[idx], curr_el[idx], curr_el[nidx]))
            prev_el = curr_el

        soc_cap = bm.verts.new((ecx, ecy + 0.006, ecz))
        Le = len(prev_el)
        for idx in range(Le):
            nidx = (idx + 1) % Le
            bm.faces.new((prev_el[nidx], prev_el[idx], soc_cap))

    # ------------------------------------------------------------
    # ATTACH SCULPTED WILL SMITH EARS (WATERTIGHT BRIDGED!)
    # ------------------------------------------------------------
    for side in (-1, 1):
        ev, ef, root_idx = build_ear_mesh_data(side=side)
        target_theta = side * 1.74
        best_i = int(np.argmin(np.abs(thetas - target_theta)))
        best_j = int(np.argmin(np.abs(zs - (-0.0165))))

        c0 = (best_i - 2) % NU
        r0 = max(2, min(NV - 10, best_j - 4))
        w_cols = 4
        h_rows = 8

        hole_faces = set()
        for dj in range(h_rows):
            for di in range(w_cols):
                ci = (c0 + di) % NU
                nci = (c0 + di + 1) % NU
                v0 = grid[r0 + dj][ci]
                v1 = grid[r0 + dj][nci]
                v2 = grid[r0 + dj + 1][nci]
                v3 = grid[r0 + dj + 1][ci]
                for f in v0.link_faces:
                    if set(f.verts) == {v0, v1, v2, v3}:
                        hole_faces.add(f)
        for f in hole_faces:
            bm.faces.remove(f)

        for dj in range(1, h_rows):
            for di in range(1, w_cols):
                ci = (c0 + di) % NU
                v_int = grid[r0 + dj][ci]
                if v_int.is_valid and len(v_int.link_faces) == 0:
                    bm.verts.remove(v_int)

        hole_ring_raw = []
        for di in range(w_cols):
            hole_ring_raw.append(grid[r0][(c0 + di) % NU])
        for dj in range(h_rows):
            hole_ring_raw.append(grid[r0 + dj][(c0 + w_cols) % NU])
        for di in range(w_cols, 0, -1):
            hole_ring_raw.append(grid[r0 + h_rows][(c0 + di) % NU])
        for dj in range(h_rows, 0, -1):
            hole_ring_raw.append(grid[r0 + dj][c0 % NU])

        ear_bm_verts = [bm.verts.new(co) for co in ev]
        for face_idx in ef:
            bm.faces.new([ear_bm_verts[idx] for idx in face_idx])
        ear_root_verts = [ear_bm_verts[idx] for idx in root_idx]

        best_dist = 1e9
        best_ordered = None
        for rev in (False, True):
            cand = list(reversed(hole_ring_raw)) if rev else list(hole_ring_raw)
            for shift in range(24):
                shifted = cand[shift:] + cand[:shift]
                d = sum((shifted[k].co - ear_root_verts[k].co).length for k in range(24))
                if d < best_dist:
                    best_dist = d
                    best_ordered = shifted

        for k in range(24):
            hv = best_ordered[k]
            rv = ear_root_verts[k]
            hv.co.y = 0.65 * hv.co.y + 0.35 * rv.co.y
            hv.co.z = 0.65 * hv.co.z + 0.35 * rv.co.z

        for k in range(24):
            nk = (k + 1) % 24
            h0, h1 = best_ordered[k], best_ordered[nk]
            r0v, r1v = ear_root_verts[k], ear_root_verts[nk]
            nrm = (h1.co - h0.co).cross(r0v.co - h0.co)
            if nrm.x * side >= 0:
                bm.faces.new((h0, h1, r1v, r0v))
            else:
                bm.faces.new((h1, h0, r0v, r1v))

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)

    # Index vertices before converting bmesh -> mesh so we keep exact role indices!
    bm.verts.index_update()
    role_tags = {
        "upper_mouth": np.array([v.index for v in upper_mouth_verts_set if v.is_valid], dtype=np.int32),
        "lower_mouth": np.array([v.index for v in lower_mouth_verts_set if v.is_valid], dtype=np.int32),
        "corner_mouth": np.array([v.index for v in corner_mouth_verts_set if v.is_valid], dtype=np.int32),
        "oral_inner": np.array([v.index for v in mouth_inner_verts_set if v.is_valid], dtype=np.int32),
        "upper_lid_L": np.array([v.index for v in upper_eyelid_verts_set[1] if v.is_valid], dtype=np.int32),
        "lower_lid_L": np.array([v.index for v in lower_eyelid_verts_set[1] if v.is_valid], dtype=np.int32),
        "upper_lid_R": np.array([v.index for v in upper_eyelid_verts_set[-1] if v.is_valid], dtype=np.int32),
        "lower_lid_R": np.array([v.index for v in lower_eyelid_verts_set[-1] if v.is_valid], dtype=np.int32),
    }

    mesh = bpy.data.meshes.new(name + "_Mesh")
    bm.to_mesh(mesh)
    bm.free()

    mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))
    mesh.update()

    obj = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(obj)

    n_verts = len(mesh.vertices)
    coords = np.empty(n_verts * 3, dtype=np.float32)
    mesh.vertices.foreach_get("co", coords)
    coords = coords.reshape((-1, 3))
    vx, vy, vz = coords[:, 0], coords[:, 1], coords[:, 2]
    abs_vx = np.abs(vx)

    # UV map
    uv_layer = mesh.uv_layers.new(name="UVMap")
    for poly in mesh.polygons:
        for li in poly.loop_indices:
            vi = mesh.loops[li].vertex_index
            px, py, pz = coords[vi]
            ang = math.atan2(px, -py)
            uv_layer.data[li].uv = (0.5 + ang / (2.0 * math.pi), (pz + 0.20) / 0.34)

    # 1. SCALP HAIRLINE (Crisp Will Smith box-fade + subtle tapered sideburn!)
    front_line_z = 0.0620 + 0.0032 * np.exp(-0.5 * (abs_vx / 0.028) ** 2) - 0.0028 * (abs_vx / 0.058) ** 2
    temple_step = smoothstep(0.0545, 0.0595, abs_vx) * smoothstep(-0.075, -0.026, vy)
    side_fade_z = 0.022 * (1.0 - smoothstep(-0.030, 0.025, vy)) + 0.013 * smoothstep(-0.030, 0.025, vy)
    back_nape_z = -0.050 + 0.063 * smoothstep(0.060, 0.018, vy)
    hairline_z = np.where(
        vy < -0.022,
        front_line_z * (1.0 - temple_step) + side_fade_z * temple_step,
        np.minimum(side_fade_z, back_nape_z),
    )
    ear_excl = 1.0 - smoothstep(0.068, 0.076, abs_vx) * smoothstep(-0.056, -0.046, vz) * smoothstep(0.026, 0.016, vz) * smoothstep(-0.014, -0.002, vy) * smoothstep(0.050, 0.035, vy)
    # Subtle faded sideburn strip just in front of the ear (y in [-0.018, -0.002], z down to -0.016)
    sideburn = (
        smoothstep(0.064, 0.070, abs_vx)
        * smoothstep(-0.020, -0.012, vy) * smoothstep(0.002, -0.004, vy)
        * smoothstep(-0.018, -0.004, vz) * smoothstep(0.026, 0.014, vz)
        * 0.55
    )

    scalp_density = np.clip(smoothstep(hairline_z - 0.0022, hairline_z + 0.0032, vz) + sideburn, 0.0, 1.0) * ear_excl
    scalp_length = scalp_density * (0.24 + 0.76 * smoothstep(0.028, 0.072, vz))

    # 2. LIPS & CLASSIC NEAT WILL SMITH GOATEE + MUSTACHE + SOUL PATCH
    is_front = smoothstep(-0.050, -0.075, vy)
    mouth_front = smoothstep(-0.088, -0.098, vy)
    ulip_top_z = -0.0558 + 0.0014 * np.exp(-0.5 * ((abs_vx - 0.0070) / 0.0046) ** 2) - 0.0062 * (abs_vx / 0.0285) ** 2.0
    llip_bot_z = -0.0742 + 0.0095 * (abs_vx / 0.0285) ** 2.0
    lip_x_env = smoothstep(0.0295, 0.024, abs_vx)
    lip_mask = (
        smoothstep(llip_bot_z - 0.0015, llip_bot_z + 0.0020, vz)
        * smoothstep(ulip_top_z + 0.0015, ulip_top_z - 0.0020, vz)
        * lip_x_env
        * mouth_front
    )
    # Exclude deep oral inner cavity from exterior lip masks
    oral_mask = np.zeros(n_verts, dtype=np.float32)
    oral_mask[role_tags["oral_inner"]] = 1.0
    lip_mask *= (1.0 - oral_mask)

    upper_lip_mask = lip_mask * smoothstep(-0.0634, -0.0616, vz)
    lower_lip_mask = lip_mask * smoothstep(-0.0622, -0.0640, vz)

    stache_top_z = -0.0455 - 0.0075 * (abs_vx / 0.033) ** 1.8
    stache_bot_z = ulip_top_z - 0.0005
    mustache = (
        smoothstep(stache_bot_z - 0.0015, stache_bot_z + 0.0018, vz)
        * smoothstep(stache_top_z + 0.0020, stache_top_z - 0.0020, vz)
        * smoothstep(0.036, 0.030, abs_vx)
        * is_front
    )
    mustache *= (1.0 - 0.35 * gauss2(abs_vx, vz, 0.0, -0.046, 0.0038, 0.0032))

    conn_cx = 0.0300 - 0.0032 * smoothstep(-0.056, -0.095, vz)
    connectors = (
        np.exp(-0.5 * ((abs_vx - conn_cx) / 0.0046) ** 2)
        * smoothstep(-0.096, -0.088, vz)
        * smoothstep(-0.050, -0.058, vz)
        * is_front
    )

    chin_outer_x = 0.0345 * np.sqrt(np.clip(1.0 - np.clip((-0.088 - vz) / 0.032, 0.0, 0.98) ** 2, 0.01, 1.0))
    chin_beard = (
        smoothstep(chin_outer_x + 0.003, chin_outer_x - 0.003, abs_vx)
        * smoothstep(-0.117, -0.110, vz)
        * smoothstep(-0.084, -0.089, vz)
        * smoothstep(-0.060, -0.082, vy)
    )

    soul_w = 0.0108 * (1.0 - 0.35 * smoothstep(-0.075, -0.088, vz))
    soul_patch = (
        smoothstep(soul_w + 0.0022, soul_w - 0.0022, abs_vx)
        * smoothstep(-0.090, -0.085, vz)
        * smoothstep(-0.0735, -0.0765, vz)
        * is_front
    )

    goatee_density = np.clip(np.maximum.reduce([mustache, connectors, chin_beard, soul_patch]), 0.0, 1.0)
    goatee_density *= (1.0 - smoothstep(0.12, 0.45, lip_mask)) * (1.0 - oral_mask)
    goatee_length = goatee_density * (0.65 + 0.35 * smoothstep(-0.060, -0.100, vz))

    # 3. EYEBROWS (Sleek, neat, natural gently-arched Will Smith eyebrows!)
    brow_center_z = (
        0.0168
        + 0.0046 * np.maximum(0.0, np.sin(np.clip((abs_vx - 0.012) / 0.042, 0.0, 1.0) * math.pi)) ** 0.85
        + 0.0008 * smoothstep(0.026, 0.040, abs_vx) * smoothstep(0.054, 0.040, abs_vx)
    )
    brow_half_h = 0.0026 - 0.0012 * smoothstep(0.022, 0.050, abs_vx)
    brow_x_mask = smoothstep(0.0125, 0.0175, abs_vx) * smoothstep(0.0535, 0.0450, abs_vx)
    eyebrow_density = (
        np.exp(-0.5 * ((vz - brow_center_z) / brow_half_h) ** 2)
        * brow_x_mask
        * smoothstep(-0.065, -0.088, vy)
    )

    # 4. EYELASHES (along exact upper eyelid rim!)
    lash_density = np.zeros(n_verts, dtype=np.float32)
    for vi in range(n_verts):
        px, py, pz = coords[vi]
        if py < -0.078 and 0.019 <= abs(px) <= 0.046:
            s_io = (abs(px) - 0.0175) / (0.0470 - 0.0175)
            arch = math.sin(math.pi * max(0.0, min(1.0, s_io)))
            uz = 0.0041 * (arch ** 0.78) * (1.0 + 0.14 * math.sin(math.pi * (1.0 - s_io))) + 0.0010 * (s_io - 0.5)
            if abs(pz - uz) < 0.0016 and py < -0.082:
                lash_density[vi] = 1.0

    def add_vgroup(vg_name, weights):
        vg = obj.vertex_groups.new(name=vg_name)
        for vi, w in enumerate(weights):
            if w > 0.002:
                vg.add([vi], float(w), 'REPLACE')
        return vg

    add_vgroup("VG_Scalp_Density", scalp_density)
    add_vgroup("VG_Scalp_Length", scalp_length)
    add_vgroup("VG_Goatee_Density", goatee_density)
    add_vgroup("VG_Goatee_Length", goatee_length)
    add_vgroup("VG_Eyebrow_Density", eyebrow_density)
    add_vgroup("VG_Eyelash_Density", lash_density)

    def add_color_attr(attr_name, r, g, b, a):
        attr = mesh.color_attributes.new(name=attr_name, type='FLOAT_COLOR', domain='POINT')
        rgba = np.stack([r, g, b, a], axis=-1).astype(np.float32).ravel()
        attr.data.foreach_set("color", rgba)

    add_color_attr("FaceMasks1", scalp_density, goatee_density, eyebrow_density, oral_mask)

    oil_mask = np.clip(
        gauss2(abs_vx, vz, 0.0, 0.046, 0.028, 0.019)
        + 1.0 * gauss2(abs_vx, vz, 0.0, -0.032, 0.014, 0.013)
        + 0.75 * gauss2(abs_vx, vz, 0.041, -0.019, 0.017, 0.013)
        + 0.55 * gauss2(abs_vx, vz, 0.0, -0.098, 0.018, 0.011),
        0.0, 1.0,
    ) * smoothstep(-0.055, -0.085, vy)

    nostril_ao = gauss2(abs_vx, vz, 0.0098, -0.0405, 0.0046, 0.0028) * smoothstep(-0.095, -0.106, vy)
    add_color_attr("FaceMasks2", upper_lip_mask, lower_lip_mask, oil_mask, nostril_ao)

    # Build anatomical Shape Keys using EXACT topological tags!
    build_facial_shape_keys(obj, coords, role_tags)

    sub = obj.modifiers.new("Subsurf", 'SUBSURF')
    sub.levels = 1
    sub.render_levels = 1
    sub.uv_smooth = 'PRESERVE_BOUNDARIES'

    skin_mat = create_will_skin_material()
    obj.data.materials.append(skin_mat)

    add_will_hair_systems(obj)

    return obj


def build_facial_shape_keys(obj, base_coords, role_tags):
    """
    Studio-grade anatomical facial Shape Keys using EXACT topological upper/lower lip
    and eyelid vertex tags for 100% clean, artifact-free JawOpen, SmileWide, LipsPurse,
    ChewLeft/Right, BlinkL/R, EyeSquint, BrowUp, BrowKnit, and NostrilFlare!
    """
    obj.shape_key_add(name="Basis", from_mix=False)
    vx, vy, vz = base_coords[:, 0], base_coords[:, 1], base_coords[:, 2]
    abs_vx = np.abs(vx)
    N = len(base_coords)

    # Build exact float masks from topological tags
    is_upper_m = np.zeros(N, dtype=np.float32)
    is_lower_m = np.zeros(N, dtype=np.float32)
    is_corner_m = np.zeros(N, dtype=np.float32)
    is_upper_m[role_tags["upper_mouth"]] = 1.0
    is_lower_m[role_tags["lower_mouth"]] = 1.0
    is_corner_m[role_tags["corner_mouth"]] = 1.0

    is_ulid_L = np.zeros(N, dtype=np.float32); is_ulid_L[role_tags["upper_lid_L"]] = 1.0
    is_llid_L = np.zeros(N, dtype=np.float32); is_llid_L[role_tags["lower_lid_L"]] = 1.0
    is_ulid_R = np.zeros(N, dtype=np.float32); is_ulid_R[role_tags["upper_lid_R"]] = 1.0
    is_llid_R = np.zeros(N, dtype=np.float32); is_llid_R[role_tags["lower_lid_R"]] = 1.0

    def add_key(kname, dx, dy, dz):
        sk = obj.shape_key_add(name=kname, from_mix=False)
        new_co = base_coords.copy()
        new_co[:, 0] += dx
        new_co[:, 1] += dy
        new_co[:, 2] += dz
        sk.data.foreach_set("co", new_co.astype(np.float32).ravel())
        sk.value = 0.0
        return sk

    # Exact jaw weight: 100% on lower_mouth + chin/jaw, 0% on upper_mouth, 0.45 on mouth corners!
    jaw_z_smooth = smoothstep(-0.044, -0.080, vz)
    jaw_neck_falloff = smoothstep(-0.165, -0.095, vz)
    jaw_back_falloff = smoothstep(0.022, -0.025, vy)
    jaw_w = jaw_z_smooth * jaw_neck_falloff * jaw_back_falloff
    jaw_w = np.where(is_lower_m > 0.5, 1.0 * jaw_back_falloff, jaw_w)
    jaw_w = np.where(is_upper_m > 0.5, 0.0, jaw_w)
    jaw_w = np.where(is_corner_m > 0.5, 0.44, jaw_w)
    jaw_w = np.clip(jaw_w, 0.0, 1.0)

    # --- 1. JAW OPEN (28 deg clean wide bite!) ---
    pivot_y, pivot_z = -0.006, -0.024
    ang = math.radians(28.0)
    ca, sa = math.cos(ang), math.sin(ang)
    ry = vy - pivot_y
    rz = vz - pivot_z
    dy_j = (ry * ca - rz * sa - ry) * jaw_w
    dz_j = (ry * sa + rz * ca - rz) * jaw_w

    ulip_lift = gauss2(abs_vx, vz, 0.0, -0.058, 0.022, 0.008) * (1.0 - is_lower_m) * smoothstep(-0.064, -0.060, vz) * smoothstep(-0.082, -0.096, vy)
    corner_in = gauss2(abs_vx, vz, 0.0285, -0.064, 0.011, 0.012) * smoothstep(-0.070, -0.092, vy)
    dx_j = -0.0032 * corner_in * np.sign(vx)
    dz_j += 0.0044 * ulip_lift
    dy_j -= 0.0018 * ulip_lift
    add_key("JawOpen", dx_j, dy_j, dz_j)

    # --- 2. SMILE WIDE (Unmistakable radiant Will Smith grin!) ---
    fmask = smoothstep(-0.040, -0.075, vy)
    corner_w = gauss2(abs_vx, vz, 0.0285, -0.063, 0.015, 0.014) * fmask
    ulip_grin = gauss2(abs_vx, vz, 0.0, -0.0585, 0.024, 0.0065) * (1.0 - is_lower_m) * smoothstep(-0.0640, -0.0615, vz) * smoothstep(-0.085, -0.098, vy)
    llip_grin = gauss2(abs_vx, vz, 0.0, -0.0680, 0.023, 0.0075) * (1.0 - is_upper_m) * smoothstep(-0.0615, -0.0640, vz) * smoothstep(-0.085, -0.098, vy)
    cheek_rise = gauss2(abs_vx, vz, 0.043, -0.026, 0.024, 0.020) * fmask
    lower_lid_puff = gauss2(abs_vx, vz, 0.0325, -0.0075, 0.016, 0.0055) * smoothstep(-0.070, -0.086, vy)
    ala_wide = gauss2(abs_vx, vz, 0.016, -0.036, 0.008, 0.006) * fmask

    ang_s = math.radians(2.2)
    cs, ss = math.cos(ang_s), math.sin(ang_s)
    dy_sj = (ry * cs - rz * ss - ry) * jaw_w
    dz_sj = (ry * ss + rz * cs - rz) * jaw_w

    dx_sw = (0.0064 * corner_w + 0.0020 * ala_wide + 0.0022 * cheek_rise) * np.sign(vx)
    dy_sw = dy_sj + 0.0058 * corner_w - 0.0040 * cheek_rise - 0.0014 * lower_lid_puff + 0.0010 * ulip_grin
    dz_sw = dz_sj + 0.0064 * corner_w + 0.0044 * ulip_grin - 0.0014 * llip_grin + 0.0052 * cheek_rise + 0.0018 * lower_lid_puff
    add_key("SmileWide", dx_sw, dy_sw, dz_sw)

    # --- 3. SMILE SOFT (Warm charming closed-mouth half-grin!) ---
    dx_ss = (0.0038 * corner_w + 0.0010 * cheek_rise) * np.sign(vx)
    dy_ss = 0.0038 * corner_w - 0.0020 * cheek_rise - 0.0006 * lower_lid_puff
    dz_ss = 0.0042 * corner_w + 0.0024 * cheek_rise + 0.0009 * lower_lid_puff
    add_key("SmileSoft", dx_ss, dy_ss, dz_ss)

    # --- 4. LIPS PURSE (Spaghetti slurp 'O' pucker!) ---
    mouth_zone = gauss2(abs_vx, vz, 0.0, -0.063, 0.028, 0.015) * smoothstep(-0.075, -0.095, vy)
    lip_pucker = gauss2(abs_vx, vz, 0.0, -0.063, 0.019, 0.011) * smoothstep(-0.085, -0.098, vy)
    ul_p = lip_pucker * (1.0 - is_lower_m) * smoothstep(-0.0635, -0.0615, vz)
    ll_p = lip_pucker * (1.0 - is_upper_m) * smoothstep(-0.0620, -0.0640, vz)
    dx_p = -0.0072 * (abs_vx / 0.028) * mouth_zone * np.sign(vx)
    dy_p = -0.0075 * lip_pucker - 0.0024 * mouth_zone
    dz_p = 0.0020 * ul_p - 0.0024 * ll_p
    add_key("LipsPurse", dx_p, dy_p, dz_p)

    # --- 5. LIPS CLOSE TIGHT (Pressed firmly sealed during chewing!) ---
    u_seal = gauss2(abs_vx, vz, 0.0, -0.0595, 0.025, 0.0072) * (1.0 - is_lower_m) * smoothstep(-0.080, -0.095, vy)
    l_seal = gauss2(abs_vx, vz, 0.0, -0.0665, 0.025, 0.0072) * (1.0 - is_upper_m) * smoothstep(-0.080, -0.095, vy)
    add_key("LipsCloseTight",
            np.zeros(N),
            0.0020 * (u_seal + l_seal),
            -0.0034 * u_seal + 0.0034 * l_seal)

    # --- 6. CHEW LEFT & CHEW RIGHT (Real asymmetric mastication + cheek bolus puff!) ---
    for sgn, kname in ((1.0, "ChewLeft"), (-1.0, "ChewRight")):
        cheek_side = gauss2(vx, vz, sgn * 0.044, -0.056, 0.020, 0.019) * smoothstep(-0.020, -0.072, vy)
        jaw_lat = 0.0040 * sgn * jaw_w
        dx_c = jaw_lat + sgn * 0.0055 * cheek_side
        dy_c = -0.0036 * cheek_side
        dz_c = 0.0016 * cheek_side - 0.0016 * jaw_w
        add_key(kname, dx_c, dy_c, dz_c)

    # --- 7. BLINK LEFT & BLINK RIGHT (Using exact upper/lower eyelid tags!) ---
    for sgn, kname, ul_tag, ll_tag in ((1.0, "BlinkL", is_ulid_L, is_llid_L), (-1.0, "BlinkR", is_ulid_R, is_llid_R)):
        ex_dist = np.abs(vx - sgn * 0.0325)
        eye_x_w = np.clip(1.0 - (ex_dist / 0.0155) ** 2, 0.0, 1.0) ** 0.75
        ulid_w = np.maximum(
            ul_tag * eye_x_w,
            eye_x_w * smoothstep(-0.0005, 0.0015, vz) * smoothstep(0.0130, 0.0040, vz) * smoothstep(-0.068, -0.082, vy) * (1.0 - ll_tag),
        )
        llid_w = np.maximum(
            ll_tag * eye_x_w,
            eye_x_w * smoothstep(0.0005, -0.0015, vz) * smoothstep(-0.0090, -0.0030, vz) * smoothstep(-0.068, -0.082, vy) * (1.0 - ul_tag),
        )
        # Drop upper lid ~6.8mm (matches our relaxed +4.1mm to -3.1mm aperture!) + lift lower lid ~1.2mm
        dz_b = -0.0068 * ulid_w + 0.0012 * llid_w
        dy_b = -0.0015 * ulid_w
        add_key(kname, np.zeros(N), dy_b, dz_b)

    # --- 8. EYE SQUINT (Warm smiling lower-lid crinkle — keeps eyes joyful, NOT slammed shut!) ---
    sq_lo = gauss2(abs_vx, vz, 0.0325, -0.0055, 0.0165, 0.0058) * smoothstep(0.001, -0.002, vz) * smoothstep(-0.068, -0.084, vy)
    sq_hi = gauss2(abs_vx, vz, 0.0325, 0.0055, 0.0165, 0.0050) * smoothstep(-0.001, 0.002, vz) * smoothstep(-0.068, -0.084, vy)
    crow = gauss2(abs_vx, vz, 0.049, -0.001, 0.010, 0.009) * smoothstep(-0.050, -0.075, vy)
    add_key("EyeSquint",
            -0.0012 * crow * np.sign(vx),
            -0.0012 * sq_lo,
            0.0024 * sq_lo - 0.0010 * sq_hi + 0.0010 * crow)

    # --- 9. BROW UP (Lifts brows & forehead cleanly WITHOUT pulling upper eyelid above iris!) ---
    brow_lid_guard = smoothstep(0.0065, 0.0145, vz) * (1.0 - is_ulid_L) * (1.0 - is_ulid_R)
    brow_zone = gauss2(abs_vx, vz, 0.030, 0.022, 0.028, 0.013) * smoothstep(-0.055, -0.085, vy) * brow_lid_guard
    fore_shift = gauss2(abs_vx, vz, 0.022, 0.040, 0.034, 0.018) * smoothstep(-0.055, -0.085, vy) * brow_lid_guard
    add_key("BrowUp", np.zeros(N), -0.0008 * brow_zone, 0.0058 * brow_zone + 0.0020 * fore_shift)

    # --- 10. BROW KNIT ---
    inner_brow = gauss2(abs_vx, vz, 0.018, 0.018, 0.016, 0.010) * smoothstep(-0.060, -0.088, vy)
    add_key("BrowKnit", -0.0034 * inner_brow * np.sign(vx), -0.0012 * inner_brow, -0.0036 * inner_brow)

    # --- 11. NOSTRIL FLARE ---
    flare_ala = gauss2(abs_vx, vz, 0.016, -0.036, 0.0075, 0.0065) * smoothstep(-0.080, -0.105, vy)
    add_key("NostrilFlare", 0.0024 * flare_ala * np.sign(vx), -0.0008 * flare_ala, 0.0012 * flare_ala)


def create_will_skin_material(name="Mat_WillSkin"):
    """
    Studio-realistic procedural skin shader for Will Smith (v3):
    - Natural velvety-satin matte human skin (NEVER glossy plastic!), roughness 0.42–0.58!
    - Subtle healthy oil sheen ONLY on forehead/nose/cheekbones (Coat ~0.07, Roughness 0.34)
    - Controlled warm SSS (Weight 0.14, Scale 3mm) so ears stay rich brown, not waxy yellow!
    - Multi-scale organic skin micro-pores & grain breaking up every highlight authentically!
    - Rich natural two-tone cocoa-mauve lips!
    """
    if name in bpy.data.materials:
        return bpy.data.materials[name]

    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()

    out = nt.nodes.new("ShaderNodeOutputMaterial")
    out.location = (1150, 0)

    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.location = (780, 0)
    bsdf.subsurface_method = 'BURLEY'
    bsdf.inputs["Subsurface Weight"].default_value = 0.07
    bsdf.inputs["Subsurface Scale"].default_value = 0.0020
    bsdf.inputs["Subsurface Radius"].default_value = (0.88, 0.22, 0.08)
    bsdf.inputs["Specular IOR Level"].default_value = 0.34
    bsdf.inputs["IOR"].default_value = 1.40
    bsdf.inputs["Coat IOR"].default_value = 1.42
    bsdf.inputs["Coat Roughness"].default_value = 0.38
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    texcoord = nt.nodes.new("ShaderNodeTexCoord")
    texcoord.location = (-1150, 0)

    attr1 = nt.nodes.new("ShaderNodeAttribute")
    attr1.attribute_name = "FaceMasks1"
    attr1.location = (-1150, -350)
    sep1 = nt.nodes.new("ShaderNodeSeparateColor")
    sep1.location = (-920, -350)
    nt.links.new(attr1.outputs["Color"], sep1.inputs["Color"])

    attr2 = nt.nodes.new("ShaderNodeAttribute")
    attr2.attribute_name = "FaceMasks2"
    attr2.location = (-1150, -600)
    sep2 = nt.nodes.new("ShaderNodeSeparateColor")
    sep2.location = (-920, -600)
    nt.links.new(attr2.outputs["Color"], sep2.inputs["Color"])

    # Macro tonal warmth & subtle organic skin mottling
    macro_noise = nt.nodes.new("ShaderNodeTexNoise")
    macro_noise.location = (-900, 260)
    macro_noise.inputs["Scale"].default_value = 22.0
    macro_noise.inputs["Detail"].default_value = 6.0
    macro_noise.inputs["Roughness"].default_value = 0.62
    nt.links.new(texcoord.outputs["Object"], macro_noise.inputs["Vector"])

    # Mid-scale skin grain (~2mm subtle skin irregularity breaking up CG speculars!)
    mid_noise = nt.nodes.new("ShaderNodeTexNoise")
    mid_noise.location = (-900, 80)
    mid_noise.inputs["Scale"].default_value = 220.0
    mid_noise.inputs["Detail"].default_value = 8.0
    mid_noise.inputs["Roughness"].default_value = 0.70
    nt.links.new(texcoord.outputs["Object"], mid_noise.inputs["Vector"])

    # Micro skin pores (~0.4mm Voronoi F1 dimples)
    pores = nt.nodes.new("ShaderNodeTexVoronoi")
    pores.location = (-900, -140)
    pores.feature = 'F1'
    pores.inputs["Scale"].default_value = 1250.0
    nt.links.new(texcoord.outputs["Object"], pores.inputs["Vector"])

    # Rich warm medium-deep brown Will Smith skin tone (matching face-front-smiling.jpg!)
    skin_ramp = nt.nodes.new("ShaderNodeValToRGB")
    skin_ramp.location = (-600, 260)
    skin_ramp.color_ramp.elements[0].position = 0.25
    skin_ramp.color_ramp.elements[0].color = srgb_to_lin(0.265, 0.132, 0.076)  # rich warm chestnut
    skin_ramp.color_ramp.elements[1].position = 0.78
    skin_ramp.color_ramp.elements[1].color = srgb_to_lin(0.385, 0.200, 0.118)  # warm sunlit bronze
    nt.links.new(macro_noise.outputs["Fac"], skin_ramp.inputs["Fac"])

    mix_tzone = nt.nodes.new("ShaderNodeMix")
    mix_tzone.data_type = 'RGBA'
    mix_tzone.location = (-320, 240)
    nt.links.new(skin_ramp.outputs["Color"], mix_tzone.inputs["A"])
    mix_tzone.inputs["B"].default_value = srgb_to_lin(0.425, 0.228, 0.138)
    m_tz = nt.nodes.new("ShaderNodeMath")
    m_tz.operation = 'MULTIPLY'
    m_tz.inputs[1].default_value = 0.18
    m_tz.location = (-540, -480)
    nt.links.new(sep2.outputs["Blue"], m_tz.inputs[0])
    nt.links.new(m_tz.outputs["Value"], mix_tzone.inputs["Factor"])

    # Natural authentic cocoa-plum upper lip & warm soft rose-terracotta lower lip
    mix_ulip = nt.nodes.new("ShaderNodeMix")
    mix_ulip.data_type = 'RGBA'
    mix_ulip.location = (-100, 220)
    nt.links.new(mix_tzone.outputs["Result"], mix_ulip.inputs["A"])
    mix_ulip.inputs["B"].default_value = srgb_to_lin(0.25, 0.130, 0.112)
    nt.links.new(sep2.outputs["Red"], mix_ulip.inputs["Factor"])

    mix_llip = nt.nodes.new("ShaderNodeMix")
    mix_llip.data_type = 'RGBA'
    mix_llip.location = (100, 220)
    nt.links.new(mix_ulip.outputs["Result"], mix_llip.inputs["A"])
    mix_llip.inputs["B"].default_value = srgb_to_lin(0.41, 0.225, 0.198)
    nt.links.new(sep2.outputs["Green"], mix_llip.inputs["Factor"])

    # Subtle follicle grounding under scalp fade, goatee, and eyebrows
    foll_s = nt.nodes.new("ShaderNodeMath"); foll_s.operation = 'MULTIPLY'; foll_s.inputs[1].default_value = 0.74
    nt.links.new(sep1.outputs["Red"], foll_s.inputs[0])
    foll_g = nt.nodes.new("ShaderNodeMath"); foll_g.operation = 'MULTIPLY'; foll_g.inputs[1].default_value = 0.58
    nt.links.new(sep1.outputs["Green"], foll_g.inputs[0])
    foll_b = nt.nodes.new("ShaderNodeMath"); foll_b.operation = 'MULTIPLY'; foll_b.inputs[1].default_value = 0.54
    nt.links.new(sep1.outputs["Blue"], foll_b.inputs[0])

    fmax1 = nt.nodes.new("ShaderNodeMath"); fmax1.operation = 'MAXIMUM'
    nt.links.new(foll_s.outputs["Value"], fmax1.inputs[0]); nt.links.new(foll_g.outputs["Value"], fmax1.inputs[1])
    fmax2 = nt.nodes.new("ShaderNodeMath"); fmax2.operation = 'MAXIMUM'
    nt.links.new(fmax1.outputs["Value"], fmax2.inputs[0]); nt.links.new(foll_b.outputs["Value"], fmax2.inputs[1])

    stipple_mod = nt.nodes.new("ShaderNodeMapRange")
    stipple_mod.inputs["To Min"].default_value = 0.65
    stipple_mod.inputs["To Max"].default_value = 1.0
    nt.links.new(mid_noise.outputs["Fac"], stipple_mod.inputs["Value"])

    stipple = nt.nodes.new("ShaderNodeMath"); stipple.operation = 'MULTIPLY'
    nt.links.new(fmax2.outputs["Value"], stipple.inputs[0])
    nt.links.new(stipple_mod.outputs["Result"], stipple.inputs[1])

    mix_foll = nt.nodes.new("ShaderNodeMix")
    mix_foll.data_type = 'RGBA'
    mix_foll.location = (300, 220)
    nt.links.new(mix_llip.outputs["Result"], mix_foll.inputs["A"])
    mix_foll.inputs["B"].default_value = srgb_to_lin(0.055, 0.038, 0.032)
    nt.links.new(stipple.outputs["Value"], mix_foll.inputs["Factor"])

    mix_oral = nt.nodes.new("ShaderNodeMix")
    mix_oral.data_type = 'RGBA'
    mix_oral.location = (480, 220)
    nt.links.new(mix_foll.outputs["Result"], mix_oral.inputs["A"])
    mix_oral.inputs["B"].default_value = srgb_to_lin(0.14, 0.042, 0.042)
    nt.links.new(attr1.outputs["Alpha"], mix_oral.inputs["Factor"])

    mix_nost = nt.nodes.new("ShaderNodeMix")
    mix_nost.data_type = 'RGBA'
    mix_nost.location = (560, 40)
    nt.links.new(mix_oral.outputs["Result"], mix_nost.inputs["A"])
    mix_nost.inputs["B"].default_value = srgb_to_lin(0.04, 0.02, 0.015)
    nt.links.new(attr2.outputs["Alpha"], mix_nost.inputs["Factor"])
    nt.links.new(mix_nost.outputs["Result"], bsdf.inputs["Base Color"])

    # --- VELVETY NATURAL SKIN ROUGHNESS (0.61 matte cheeks -> 0.45 T-zone -> 0.32 lips + noise breakup!) ---
    lip_total = nt.nodes.new("ShaderNodeMath"); lip_total.operation = 'ADD'; lip_total.use_clamp = True
    nt.links.new(sep2.outputs["Red"], lip_total.inputs[0]); nt.links.new(sep2.outputs["Green"], lip_total.inputs[1])

    r_map = nt.nodes.new("ShaderNodeMapRange")
    r_map.inputs["To Min"].default_value = 0.61
    r_map.inputs["To Max"].default_value = 0.45
    nt.links.new(sep2.outputs["Blue"], r_map.inputs["Value"])

    # Break up roughness organically (+/- 0.06) using mid_noise so specular feels like real living skin!
    r_jitter = nt.nodes.new("ShaderNodeMapRange")
    r_jitter.inputs["To Min"].default_value = -0.06
    r_jitter.inputs["To Max"].default_value = 0.06
    nt.links.new(mid_noise.outputs["Fac"], r_jitter.inputs["Value"])

    r_sum = nt.nodes.new("ShaderNodeMath"); r_sum.operation = 'ADD'; r_sum.use_clamp = True
    nt.links.new(r_map.outputs["Result"], r_sum.inputs[0])
    nt.links.new(r_jitter.outputs["Result"], r_sum.inputs[1])

    r_lip = nt.nodes.new("ShaderNodeMix"); r_lip.data_type = 'FLOAT'
    nt.links.new(r_sum.outputs["Value"], r_lip.inputs["A"])
    r_lip.inputs["B"].default_value = 0.32
    nt.links.new(lip_total.outputs["Value"], r_lip.inputs["Factor"])
    nt.links.new(r_lip.outputs["Result"], bsdf.inputs["Roughness"])

    # Ultra-subtle natural skin oil clearcoat (0.045 max on T-zone, 0.14 on moist lips!)
    coat_tz = nt.nodes.new("ShaderNodeMath"); coat_tz.operation = 'MULTIPLY'; coat_tz.inputs[1].default_value = 0.045
    nt.links.new(sep2.outputs["Blue"], coat_tz.inputs[0])
    coat_lp = nt.nodes.new("ShaderNodeMath"); coat_lp.operation = 'MULTIPLY'; coat_lp.inputs[1].default_value = 0.14
    nt.links.new(lip_total.outputs["Value"], coat_lp.inputs[0])
    coat_w = nt.nodes.new("ShaderNodeMath"); coat_w.operation = 'MAXIMUM'
    nt.links.new(coat_tz.outputs["Value"], coat_w.inputs[0]); nt.links.new(coat_lp.outputs["Value"], coat_w.inputs[1])
    nt.links.new(coat_w.outputs["Value"], bsdf.inputs["Coat Weight"])

    # --- RICH MULTI-SCALE SKIN PORES & MICRO-GRAIN BUMP ---
    pore_bump = nt.nodes.new("ShaderNodeBump")
    pore_bump.inputs["Strength"].default_value = 0.25
    pore_bump.inputs["Distance"].default_value = 0.00050
    nt.links.new(pores.outputs["Distance"], pore_bump.inputs["Height"])

    mid_bump = nt.nodes.new("ShaderNodeBump")
    mid_bump.inputs["Strength"].default_value = 0.19
    mid_bump.inputs["Distance"].default_value = 0.0009
    nt.links.new(mid_noise.outputs["Fac"], mid_bump.inputs["Height"])
    nt.links.new(pore_bump.outputs["Normal"], mid_bump.inputs["Normal"])
    nt.links.new(mid_bump.outputs["Normal"], bsdf.inputs["Normal"])

    return mat


def create_hair_material(name="Mat_WillHair", melanin=0.985, roughness=0.40, random_color=0.06):
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    hair = nt.nodes.new("ShaderNodeBsdfHairPrincipled")
    hair.parametrization = 'MELANIN'
    hair.inputs["Melanin"].default_value = melanin
    hair.inputs["Melanin Redness"].default_value = 0.12
    hair.inputs["Roughness"].default_value = roughness
    hair.inputs["Radial Roughness"].default_value = 0.46
    hair.inputs["Coat"].default_value = 0.08
    hair.inputs["Random Color"].default_value = random_color
    hair.inputs["Random Roughness"].default_value = 0.18
    nt.links.new(hair.outputs["BSDF"], out.inputs["Surface"])
    return mat


def add_will_hair_systems(head_obj):
    mat_scalp = create_hair_material("Mat_WillHair_Scalp", melanin=0.988, roughness=0.40, random_color=0.05)
    mat_beard = create_hair_material("Mat_WillHair_Beard", melanin=0.980, roughness=0.42, random_color=0.10)
    mat_brow = create_hair_material("Mat_WillHair_Brow", melanin=0.985, roughness=0.38, random_color=0.05)

    head_obj.data.materials.append(mat_scalp)  # slot 2
    head_obj.data.materials.append(mat_beard)  # slot 3
    head_obj.data.materials.append(mat_brow)   # slot 4

    def make_hair_ps(ps_name, count, hair_len, mat_slot, vg_dens, vg_len,
                     child_render, radius_root, radius_tip, kink_type='CURL',
                     kink_amp=0.0012, kink_freq=3.5, brownian=0.0005, tangent_v=0.0):
        mod = head_obj.modifiers.new(ps_name, 'PARTICLE_SYSTEM')
        ps = mod.particle_system
        st = ps.settings
        st.type = 'HAIR'
        st.count = count
        st.hair_length = hair_len
        st.hair_step = 3
        st.render_step = 3
        st.use_modifier_stack = True
        st.emit_from = 'FACE'
        st.distribution = 'JIT'
        st.use_even_distribution = True
        st.material = mat_slot
        st.root_radius = radius_root
        st.tip_radius = radius_tip
        st.radius_scale = 1.0
        st.brownian_factor = brownian
        st.tangent_factor = tangent_v

        st.child_type = 'INTERPOLATED'
        st.child_percent = max(1, child_render // 4)
        st.rendered_child_count = child_render
        st.child_length = 1.0
        st.child_length_threshold = 0.0
        st.roughness_1 = 0.00035
        st.roughness_2 = 0.0005
        st.roughness_endpoint = 0.0004
        st.kink = kink_type
        st.kink_amplitude = kink_amp
        st.kink_frequency = kink_freq
        st.kink_shape = 0.25

        ps.vertex_group_density = vg_dens
        if vg_len:
            ps.vertex_group_length = vg_len
        return ps

    # 1. Scalp crisp tight buzz-fade (~24,000 lush full micro-coils — 2.5x faster BVH!)
    make_hair_ps(
        "Hair_Scalp",
        count=1300,
        hair_len=0.0048,
        mat_slot=2,
        vg_dens="VG_Scalp_Density",
        vg_len="VG_Scalp_Length",
        child_render=18,
        radius_root=0.00027,
        radius_tip=0.00013,
        kink_type='CURL',
        kink_amp=0.0013,
        kink_freq=3.4,
        brownian=0.0007,
    )

    # 2. Classic neatly trimmed goatee & mustache (~10,000 crisp coils!)
    make_hair_ps(
        "Hair_Goatee",
        count=850,
        hair_len=0.0038,
        mat_slot=3,
        vg_dens="VG_Goatee_Density",
        vg_len="VG_Goatee_Length",
        child_render=12,
        radius_root=0.00022,
        radius_tip=0.00010,
        kink_type='CURL',
        kink_amp=0.0008,
        kink_freq=2.8,
        brownian=0.0005,
    )

    # 3. Full crisp natural Will Smith eyebrows
    make_hair_ps(
        "Hair_Eyebrows",
        count=480,
        hair_len=0.0026,
        mat_slot=4,
        vg_dens="VG_Eyebrow_Density",
        vg_len="VG_Eyebrow_Density",
        child_render=16,
        radius_root=0.00013,
        radius_tip=0.000045,
        kink_type='WAVE',
        kink_amp=0.00022,
        kink_freq=1.0,
        brownian=0.0003,
        tangent_v=0.0,
    )

    # 4. Crisp upper eyelashes
    make_hair_ps(
        "Hair_Eyelashes",
        count=130,
        hair_len=0.0052,
        mat_slot=4,
        vg_dens="VG_Eyelash_Density",
        vg_len=None,
        child_render=5,
        radius_root=0.00009,
        radius_tip=0.00002,
        kink_type='NO',
        kink_amp=0.0,
        kink_freq=1.0,
        brownian=0.0002,
    )


def create_eyeball(side=1, parent=None):
    """
    Realistic anatomical eyeball with rich warm espresso-brown Will Smith iris
    (12mm diameter) and clean physical Fresnel cornea catchlight (no grey glare!).
    """
    sname = "L" if side > 0 else "R"
    center = Vector((side * 0.0325, -0.0755, 0.000))
    radius = 0.0124

    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=48, v_segments=32, radius=radius * 0.985)
    bmesh.ops.rotate(bm, verts=bm.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(math.radians(90), 3, 'X'))
    for v in bm.verts:
        if v.co.y < -0.0096:
            r_xy = math.hypot(v.co.x, v.co.z)
            if r_xy < 0.0063:
                v.co.y = -0.0105 + 0.0005 * (1.0 - (r_xy / 0.0063) ** 2)
    mesh = bpy.data.meshes.new(f"Will_EyeInner_{sname}_Mesh")
    bm.to_mesh(mesh)
    bm.free()
    mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))

    eye_obj = bpy.data.objects.new(f"Will_Eye_{sname}", mesh)
    bpy.context.collection.objects.link(eye_obj)
    eye_obj.location = center

    mat_name = "Mat_WillEyeInner"
    if mat_name not in bpy.data.materials:
        mat = bpy.data.materials.new(mat_name)
        mat.use_nodes = True
        nt = mat.node_tree
        nt.nodes.clear()
        out = nt.nodes.new("ShaderNodeOutputMaterial")
        bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
        bsdf.inputs["Roughness"].default_value = 0.48
        bsdf.inputs["Specular IOR Level"].default_value = 0.06
        bsdf.inputs["Subsurface Weight"].default_value = 0.0
        bsdf.inputs["Subsurface Scale"].default_value = 0.0015
        nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

        tc = nt.nodes.new("ShaderNodeTexCoord")
        sep = nt.nodes.new("ShaderNodeSeparateXYZ")
        nt.links.new(tc.outputs["Object"], sep.inputs["Vector"])

        x2 = nt.nodes.new("ShaderNodeMath"); x2.operation = 'MULTIPLY'
        nt.links.new(sep.outputs["X"], x2.inputs[0]); nt.links.new(sep.outputs["X"], x2.inputs[1])
        z2 = nt.nodes.new("ShaderNodeMath"); z2.operation = 'MULTIPLY'
        nt.links.new(sep.outputs["Z"], z2.inputs[0]); nt.links.new(sep.outputs["Z"], z2.inputs[1])
        r2 = nt.nodes.new("ShaderNodeMath"); r2.operation = 'ADD'
        nt.links.new(x2.outputs["Value"], r2.inputs[0]); nt.links.new(z2.outputs["Value"], r2.inputs[1])
        r = nt.nodes.new("ShaderNodeMath"); r.operation = 'SQRT'
        nt.links.new(r2.outputs["Value"], r.inputs[0])

        is_front = nt.nodes.new("ShaderNodeMath"); is_front.operation = 'LESS_THAN'; is_front.inputs[1].default_value = 0.0
        nt.links.new(sep.outputs["Y"], is_front.inputs[0])

        # Slightly larger realistic 12.2mm iris!
        rmap = nt.nodes.new("ShaderNodeMapRange")
        rmap.inputs["From Min"].default_value = 0.0
        rmap.inputs["From Max"].default_value = 0.0076
        nt.links.new(r.outputs["Value"], rmap.inputs["Value"])

        ramp = nt.nodes.new("ShaderNodeValToRGB")
        cr = ramp.color_ramp
        cr.elements[0].position = 0.27
        cr.elements[0].color = (0.002, 0.0015, 0.0015, 1.0)     # crisp dark pupil
        cr.elements[1].position = 0.34
        cr.elements[1].color = srgb_to_lin(0.28, 0.145, 0.062)  # rich warm amber-chestnut inner ring
        e2 = cr.elements.new(0.66)
        e2.color = srgb_to_lin(0.17, 0.088, 0.042)              # deep espresso brown iris
        e3 = cr.elements.new(0.79)
        e3.color = srgb_to_lin(0.055, 0.032, 0.022)             # crisp dark limbal ring
        e4 = cr.elements.new(0.86)
        e4.color = srgb_to_lin(0.84, 0.80, 0.76)                # natural warm sclera
        e5 = cr.elements.new(0.98)
        e5.color = srgb_to_lin(0.79, 0.69, 0.64)
        nt.links.new(rmap.outputs["Result"], ramp.inputs["Fac"])

        mix_back = nt.nodes.new("ShaderNodeMix")
        mix_back.data_type = 'RGBA'
        mix_back.inputs["A"].default_value = srgb_to_lin(0.79, 0.70, 0.65)
        nt.links.new(ramp.outputs["Color"], mix_back.inputs["B"])
        nt.links.new(is_front.outputs["Value"], mix_back.inputs["Factor"])
        nt.links.new(mix_back.outputs["Result"], bsdf.inputs["Base Color"])
    else:
        mat = bpy.data.materials[mat_name]
    eye_obj.data.materials.append(mat)

    # Outer glossy Cornea shell with clean physical Fresnel (no milky grey wash!)
    bm_c = bmesh.new()
    bmesh.ops.create_uvsphere(bm_c, u_segments=40, v_segments=28, radius=radius)
    bmesh.ops.rotate(bm_c, verts=bm_c.verts, cent=(0, 0, 0), matrix=Matrix.Rotation(math.radians(90), 3, 'X'))
    for v in bm_c.verts:
        if v.co.y < -0.008:
            r_xy = math.hypot(v.co.x, v.co.z)
            bulge = 0.0009 * math.exp(-0.5 * (r_xy / 0.0050) ** 2)
            v.co.y -= bulge
    mesh_c = bpy.data.meshes.new(f"Will_Cornea_{sname}_Mesh")
    bm_c.to_mesh(mesh_c)
    bm_c.free()
    mesh_c.polygons.foreach_set("use_smooth", [True] * len(mesh_c.polygons))
    cornea_obj = bpy.data.objects.new(f"Will_Cornea_{sname}", mesh_c)
    bpy.context.collection.objects.link(cornea_obj)
    cornea_obj.parent = eye_obj

    cmat_name = "Mat_WillCornea"
    if cmat_name not in bpy.data.materials:
        cmat = bpy.data.materials.new(cmat_name)
        cmat.use_nodes = True
        nt = cmat.node_tree
        nt.nodes.clear()
        out = nt.nodes.new("ShaderNodeOutputMaterial")
        mix = nt.nodes.new("ShaderNodeMixShader")
        transp = nt.nodes.new("ShaderNodeBsdfTransparent")
        gloss = nt.nodes.new("ShaderNodeBsdfGlossy")
        gloss.inputs["Roughness"].default_value = 0.012
        # Front-face ONLY Fresnel (prevents back-face Total Internal Reflection grey haze!)
        geom = nt.nodes.new("ShaderNodeNewGeometry")
        lw = nt.nodes.new("ShaderNodeLayerWeight")
        lw.inputs["Blend"].default_value = 0.032
        inv_bf = nt.nodes.new("ShaderNodeMath")
        inv_bf.operation = 'SUBTRACT'
        inv_bf.inputs[0].default_value = 1.0
        nt.links.new(geom.outputs["Backfacing"], inv_bf.inputs[1])
        fac_raw = nt.nodes.new("ShaderNodeMath")
        fac_raw.operation = 'MULTIPLY'
        nt.links.new(lw.outputs["Fresnel"], fac_raw.inputs[0])
        nt.links.new(inv_bf.outputs["Value"], fac_raw.inputs[1])
        fac = nt.nodes.new("ShaderNodeMath")
        fac.operation = 'MINIMUM'
        fac.inputs[1].default_value = 0.18
        nt.links.new(fac_raw.outputs["Value"], fac.inputs[0])
        nt.links.new(fac.outputs["Value"], mix.inputs["Fac"])
        nt.links.new(transp.outputs["BSDF"], mix.inputs[1])
        nt.links.new(gloss.outputs["BSDF"], mix.inputs[2])
        nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])
    else:
        cmat = bpy.data.materials[cmat_name]
    cornea_obj.data.materials.append(cmat)

    if parent is not None:
        eye_obj.parent = parent
    return eye_obj


def create_teeth_and_tongue(parent=None):
    tmat_name = "Mat_WillTeeth"
    if tmat_name not in bpy.data.materials:
        tmat = bpy.data.materials.new(tmat_name)
        tmat.use_nodes = True
        bsdf = tmat.node_tree.nodes.get("Principled BSDF")
        bsdf.subsurface_method = 'BURLEY'
        bsdf.inputs["Base Color"].default_value = srgb_to_lin(0.95, 0.91, 0.83)
        bsdf.inputs["Roughness"].default_value = 0.25
        bsdf.inputs["Specular IOR Level"].default_value = 0.36
        bsdf.inputs["Coat Weight"].default_value = 0.12
        bsdf.inputs["Coat Roughness"].default_value = 0.20
        bsdf.inputs["Subsurface Weight"].default_value = 0.12
        bsdf.inputs["Subsurface Scale"].default_value = 0.0028
        bsdf.inputs["Subsurface Radius"].default_value = (1.0, 0.88, 0.72)
    else:
        tmat = bpy.data.materials[tmat_name]

    gmat_name = "Mat_WillGums"
    if gmat_name not in bpy.data.materials:
        gmat = bpy.data.materials.new(gmat_name)
        gmat.use_nodes = True
        bsdf = gmat.node_tree.nodes.get("Principled BSDF")
        bsdf.inputs["Base Color"].default_value = srgb_to_lin(0.52, 0.22, 0.23)
        bsdf.inputs["Roughness"].default_value = 0.24
        bsdf.inputs["Coat Weight"].default_value = 0.28
        bsdf.inputs["Coat Roughness"].default_value = 0.16
        bsdf.inputs["Subsurface Weight"].default_value = 0.0
        bsdf.inputs["Subsurface Scale"].default_value = 0.0035
    else:
        gmat = bpy.data.materials[gmat_name]

    def build_dental_arch(name, is_upper=True):
        arch_cy = -0.0675
        rx = 0.0256 if is_upper else 0.0230
        ry = 0.0280 if is_upper else 0.0252
        base_z = -0.0564 if is_upper else -0.0715
        sgn = -1.0 if is_upper else 1.0

        # Tight natural Hollywood dental contact (zero dark gap stripes between incisors!)
        tooth_specs = [
            (7.5,  0.0046, 0.0085, 0.0040),
            (22.0, 0.0040, 0.0079, 0.0038),
            (36.0, 0.0041, 0.0082, 0.0044),
            (50.5, 0.0042, 0.0074, 0.0048),
            (66.0, 0.0044, 0.0070, 0.0052),
            (83.0, 0.0050, 0.0066, 0.0058),
        ]
        if not is_upper:
            tooth_specs = [(a, w * 0.88, h * 0.84, d * 0.90) for (a, w, h, d) in tooth_specs]

        all_bm = bmesh.new()
        for side in (-1, 1):
            for ang_deg, tw, th, td in tooth_specs:
                ang = math.radians(side * ang_deg)
                cx = rx * math.sin(ang)
                cy = arch_cy - ry * math.cos(ang)
                cz = base_z + sgn * th * 0.45

                tb = bmesh.new()
                bmesh.ops.create_uvsphere(tb, u_segments=14, v_segments=10, radius=1.0)
                for v in tb.verts:
                    x0, y0, z0 = v.co.x, v.co.y, v.co.z
                    # Flatter, broader labial enamel face (p=0.46) -> seamless bright smile without dark inter-tooth gaps!
                    sx = math.copysign(abs(x0) ** 0.46, x0) * tw
                    sy = math.copysign(abs(y0) ** 0.65, y0) * td * 0.52
                    sz = math.copysign(abs(z0) ** 0.56, z0) * th * 0.52
                    taper = 0.92 + 0.08 * (1.0 - sgn * z0) * 0.5
                    sx *= taper
                    ca, sa = math.cos(ang), math.sin(ang)
                    rx_v = sx * ca + sy * sa
                    ry_v = -sx * sa + sy * ca
                    v.co = Vector((cx + rx_v, cy + ry_v, cz + sz))

                vmap = [all_bm.verts.new(v.co) for v in tb.verts]
                for f in tb.faces:
                    nf = all_bm.faces.new([vmap[v.index] for v in f.verts])
                    nf.material_index = 0
                tb.free()

        # Subtle continuous ivory contact ribbon tucked 0.8mm behind labial surface so ZERO black shadow leaks between teeth!
        n_eb = 28
        eb_angs = np.linspace(-math.radians(82), math.radians(82), n_eb)
        eb_z0 = base_z + sgn * 0.0005
        eb_z1 = base_z + sgn * (0.0066 if is_upper else 0.0055)
        eb_r0, eb_r1 = [], []
        for a in eb_angs:
            sa_a, ca_a = math.sin(a), math.cos(a)
            px = (rx - 0.0011) * sa_a
            py = arch_cy - (ry - 0.0011) * ca_a
            eb_r0.append(all_bm.verts.new((px, py, eb_z0)))
            eb_r1.append(all_bm.verts.new((px, py, eb_z1)))
        for i in range(n_eb - 1):
            nf = all_bm.faces.new((eb_r0[i], eb_r0[i + 1], eb_r1[i + 1], eb_r1[i]))
            nf.material_index = 0

        n_g = 24
        g_angs = np.linspace(-math.radians(95), math.radians(95), n_g)
        g_prof = [
            (-0.0045,  0.000),
            (-0.0048, -sgn * 0.0055),
            ( 0.0000, -sgn * 0.0085),
            ( 0.0048, -sgn * 0.0055),
            ( 0.0045,  0.000),
            ( 0.0000,  sgn * 0.0022),
        ]
        n_p = len(g_prof)
        g_grid = []
        for a in g_angs:
            ring = []
            sa_a, ca_a = math.sin(a), math.cos(a)
            for dr, dz in g_prof:
                px = (rx + dr) * sa_a
                py = arch_cy - (ry + dr) * ca_a
                pz = base_z + dz
                ring.append(all_bm.verts.new((px, py, pz)))
            g_grid.append(ring)
        for i in range(n_g - 1):
            for k in range(n_p):
                nk = (k + 1) % n_p
                nf = all_bm.faces.new((g_grid[i][k], g_grid[i + 1][k], g_grid[i + 1][nk], g_grid[i][nk]))
                nf.material_index = 1

        bmesh.ops.recalc_face_normals(all_bm, faces=all_bm.faces)
        mesh = bpy.data.meshes.new(name + "_Mesh")
        all_bm.to_mesh(mesh)
        all_bm.free()
        mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))
        obj = bpy.data.objects.new(name, mesh)
        bpy.context.collection.objects.link(obj)
        obj.data.materials.append(tmat)
        obj.data.materials.append(gmat)
        if parent is not None:
            obj.parent = parent
        return obj

    upper = build_dental_arch("Will_Teeth_Upper", is_upper=True)
    lower = build_dental_arch("Will_Teeth_Lower", is_upper=False)

    tmj = Vector((0.0, -0.006, -0.024))
    for v in lower.data.vertices:
        v.co -= tmj
    lower.data.update()
    lower.location = tmj

    bm_t = bmesh.new()
    bmesh.ops.create_uvsphere(bm_t, u_segments=24, v_segments=16, radius=1.0)
    for v in bm_t.verts:
        x0, y0, z0 = v.co.x, v.co.y, v.co.z
        tx = x0 * 0.019 * (0.65 + 0.35 * (y0 + 1.0) * 0.5)
        ty = -0.068 + y0 * 0.024
        tz = -0.071 + z0 * 0.0075 - 0.0018 * math.exp(-0.5 * (x0 / 0.22) ** 2) * (1.0 if z0 > 0 else 0.0)
        v.co = Vector((tx, ty, tz)) - tmj
    tmesh = bpy.data.meshes.new("Will_Tongue_Mesh")
    bm_t.to_mesh(tmesh)
    bm_t.free()
    tmesh.polygons.foreach_set("use_smooth", [True] * len(tmesh.polygons))
    tongue = bpy.data.objects.new("Will_Tongue", tmesh)
    bpy.context.collection.objects.link(tongue)
    tongue.location = tmj
    tongue.data.materials.append(gmat)
    if parent is not None:
        tongue.parent = parent

    return upper, lower, tongue


def create_ear_studs(parent=None):
    """Subtle tiny diamond stud earrings seated right in the fleshy rounded earlobe!"""
    studs = []
    dmat_name = "Mat_EarDiamond"
    if dmat_name not in bpy.data.materials:
        dmat = bpy.data.materials.new(dmat_name)
        dmat.use_nodes = True
        bsdf = dmat.node_tree.nodes.get("Principled BSDF")
        bsdf.inputs["Base Color"].default_value = (0.98, 0.99, 1.0, 1.0)
        bsdf.inputs["Roughness"].default_value = 0.02
        bsdf.inputs["IOR"].default_value = 2.417
        bsdf.inputs["Transmission Weight"].default_value = 0.92
        bsdf.inputs["Coat Weight"].default_value = 1.0
    else:
        dmat = bpy.data.materials[dmat_name]

    for side in (-1, 1):
        sname = "L" if side > 0 else "R"
        bm = bmesh.new()
        bmesh.ops.create_icosphere(bm, subdivisions=1, radius=0.0021)
        mesh = bpy.data.meshes.new(f"Will_EarStud_{sname}_Mesh")
        bm.to_mesh(mesh)
        bm.free()
        obj = bpy.data.objects.new(f"Will_EarStud_{sname}", mesh)
        bpy.context.collection.objects.link(obj)
        # Seated cleanly in center of lower front fleshy earlobe
        obj.location = (side * 0.0825, 0.0095, -0.0395)
        obj.data.materials.append(dmat)
        if parent is not None:
            obj.parent = parent
        studs.append(obj)
    return studs


def build_complete_will_head(name_prefix="Will"):
    head_obj = create_will_head_mesh(f"{name_prefix}_Head")
    eye_L = create_eyeball(side=1, parent=head_obj)
    eye_R = create_eyeball(side=-1, parent=head_obj)
    upper_t, lower_t, tongue = create_teeth_and_tongue(parent=head_obj)
    studs = create_ear_studs(parent=head_obj)
    return {
        "head": head_obj,
        "eye_L": eye_L,
        "eye_R": eye_R,
        "teeth_upper": upper_t,
        "teeth_lower": lower_t,
        "tongue": tongue,
        "studs": studs,
    }
