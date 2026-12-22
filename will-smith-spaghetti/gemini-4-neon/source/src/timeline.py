"""
Master timeline, fork trajectory, head/mouth target anchors, and smooth easing utilities
shared across spaghetti_physics.py, build_film.py, and synthesize_audio.py.

24.0 seconds @ 24 fps = 576 frames (frames 1..576 inclusive).
"""

import math
import numpy as np


FPS = 24
NUM_FRAMES = 576

# Shot frame ranges (1-indexed inclusive)
SHOTS = [
    ("shot1_anticipation", 1,   108),  # 4.5s: Medium shot, aroma inhale, lowers fork into bowl
    ("shot2_wind",         109, 216),  # 4.5s: Low tight close-up, fork spinning & strands coiling, lift begins
    ("shot3_lift_bite",    217, 336),  # 5.0s: Hero 3/4 MCU, strands hanging & dripping, wide bite, fork slides out
    ("shot4_slurp_chew",   337, 468),  # 5.5s: Intimate 85mm CU, stray strand slurp, real chewing & bliss reaction
    ("shot5_grin",         469, 576),  # 4.5s: Intimate 85mm CU easing out, unmistakable Will Smith grin & nod
]

TABLE_Z = 0.750
BOWL_CENTER = np.array([0.0, 0.020, TABLE_Z], dtype=np.float64)
HEAD_EYE_REST = np.array([0.0, 0.310, 1.208], dtype=np.float64)


def clamp01(x):
    return max(0.0, min(1.0, float(x)))


def smootherstep(x):
    t = clamp01(x)
    return t * t * t * (t * (t * 6.0 - 15.0) + 10.0)


def smoothstep(x):
    t = clamp01(x)
    return t * t * (3.0 - 2.0 * t)


def ease_in_out(f, f0, f1):
    if f <= f0:
        return 0.0
    if f >= f1:
        return 1.0
    return smootherstep((f - f0) / (f1 - f0))


def lerp(a, b, t):
    return a + (b - a) * t


def eval_mouth_world_pos(f):
    """
    Approximate world-space center of Will Smith's mouth opening at frame f,
    accounting for his subtle forward lean during anticipation, biting, and slurping!
    At rest head eye = (0, 0.310, 1.208), mouth is at local (0, -0.100, -0.063) -> (0, 0.210, 1.145).
    When leaning slightly forward (+5..+8 deg) & pitching head down slightly during bite:
      mouth shifts forward to ~y = 0.165..0.180, z = 1.115..1.135!
    """
    # Compute lean factor (matches animation in build_film.py!)
    lean = 0.0
    if f < 217:
        lean = 0.45 + 0.15 * ease_in_out(f, 55, 110)
    elif f < 268:
        lean = lerp(0.60, 0.85, ease_in_out(f, 225, 268))
    elif f < 312:
        lean = lerp(0.85, 0.95, ease_in_out(f, 268, 286))
    elif f < 340:
        lean = lerp(0.95, 0.55, ease_in_out(f, 308, 336))
    elif f < 370:
        lean = lerp(0.55, 0.65, ease_in_out(f, 337, 355))
    elif f < 470:
        lean = lerp(0.65, 0.20, ease_in_out(f, 375, 435))
    else:
        lean = lerp(0.20, 0.55, ease_in_out(f, 535, 576))

    # Mouth world anchor synced to Will's lean!
    mx = 0.0
    my = 0.212 - 0.044 * lean
    mz = 1.142 - 0.028 * lean
    return np.array([mx, my, mz], dtype=np.float64)


def eval_fork_state(f):
    """
    Exact deterministic world-space fork state at frame f (1..576):
      pos:    (3,) world position of fork tine center (origin of Hero_Fork!)
      axis:   (3,) unit vector pointing from tine tips UP along fork handle (+Z of Hero_Fork!)
      spin:   float cumulative clockwise spin angle around fork handle axis (radians!)
      wind_t: float in [0, 1] fraction of pasta bundle wound onto tines!
      in_mouth: float in [0, 1] how deep inside mouth the fork is (for bite handoff!)

    Remember Hero_Fork local axes:
      +Z = along handle (0.00 -> +0.186m)
      -Z = toward tine tips (0.00 -> -0.025m)
      Grip point (Will's right thumb/index pinch) is at local Z = +0.105m along fork axis!
    """
    bowl_top = BOWL_CENTER + np.array([0.0, 0.0, 0.058])

    # Default poised position relaxed naturally near table/bowl rim (elbow low & comfortable!)
    p_poised = BOWL_CENTER + np.array([-0.096, 0.014, 0.096])
    a_poised = np.array([-0.52, 0.28, 0.80])

    # Plunged cleanly into top of pasta mound so the coiling spiral bundle builds visibly!
    p_bowl = BOWL_CENTER + np.array([-0.008, 0.008, 0.068])
    a_bowl = np.array([-0.38, 0.26, 0.89])

    # Lifted out of bowl at end of Shot 2 (f=216)
    p_mid_lift = BOWL_CENTER + np.array([-0.006, 0.020, 0.178])
    a_mid_lift = np.array([-0.55, 0.22, 0.80])

    # Poised right in front of Will's open mouth (f=268) — dead-center aligned to open dental arches!
    mouth_bite = eval_mouth_world_pos(286)
    p_pre_mouth = mouth_bite + np.array([+0.008, -0.068, -0.022])
    a_mouth = np.array([-0.48, -0.82, -0.30])

    # Deep inside open mouth at peak bite (f=286..298)
    p_in_mouth = mouth_bite + np.array([+0.009, +0.008, -0.018])

    # Pulled cleanly back out of mouth (f=336)
    p_pull_out = mouth_bite + np.array([-0.045, -0.105, -0.065])
    a_pull_out = np.array([-0.52, -0.68, -0.52])

    # Lowered casually during Shot 4 slurp & chew (f=360..468)
    p_chew_rest = BOWL_CENTER + np.array([-0.115, 0.025, 0.118])
    a_chew_rest = np.array([-0.68, 0.34, 0.65])

    # Charismatic gesture point in Shot 5 grin (f=500..550): tines playfully angled forward-upward-inward,
    # handle going smoothly back-right-down into relaxed wrist & low elbow (ZERO hand penetration!)
    p_gesture = np.array([-0.118, -0.010, 0.968])
    a_gesture = np.array([-0.60, 0.56, -0.57])

    # Reaching back down smoothly for bite #2 (f=576)
    p_round2 = BOWL_CENTER + np.array([-0.042, 0.012, 0.102])
    a_round2 = np.array([-0.48, 0.26, 0.84])

    spin = 0.0
    wind_t = 0.0
    in_mouth = 0.0

    if f <= 60:
        # Shot 1 part 1: gentle alive hover/breath while inhaling aroma
        t_b = math.sin(f * 0.08) * 0.003
        pos = p_poised + np.array([0.0, 0.0, t_b])
        axis = a_poised
    elif f <= 108:
        # Shot 1 part 2: smooth arc dipping tines into pasta mound!
        t = ease_in_out(f, 60, 108)
        pos = lerp(p_poised, p_bowl, t)
        # Small graceful overhead arc
        pos[2] += 0.022 * math.sin(math.pi * t)
        axis = lerp(a_poised, a_bowl, t)
    elif f <= 192:
        # Shot 2: REAL FORK WINDING! 2.65 clockwise rotations with organic finger-roll pulses!
        u = (f - 108.0) / (192.0 - 108.0)
        # Smooth organic twist with subtle 3-pulse finger roll rhythm!
        u_ease = smootherstep(u)
        pulse = 0.025 * math.sin(u * 3.0 * 2.0 * math.pi)
        spin = (u_ease + pulse) * (2.65 * 2.0 * math.pi)
        wind_t = clamp01(u_ease)
        # Subtle gentle orbit of fork tip in pasta bed while twirling (radius 6mm)
        orbit_a = u * 2.0 * math.pi
        pos = p_bowl + np.array([0.006 * math.cos(orbit_a), 0.005 * math.sin(orbit_a), 0.003 * u_ease])
        # Slight wrist tilt sway during twirl
        axis = a_bowl + np.array([0.04 * math.sin(orbit_a * 2.0), 0.03 * math.cos(orbit_a * 2.0), 0.0])
    elif f <= 216:
        # Shot 2 end: Lift straight up out of bowl!
        t = ease_in_out(f, 192, 216)
        spin = 2.65 * 2.0 * math.pi + 0.15 * t
        wind_t = 1.0
        pos = lerp(p_bowl + np.array([0.006, 0.0, 0.003]), p_mid_lift, t)
        axis = lerp(a_bowl, a_mid_lift, t)
    elif f <= 268:
        # Shot 3 part 1: Heroic lift & arc up in front of Will's opening mouth!
        t = ease_in_out(f, 216, 268)
        spin = 2.65 * 2.0 * math.pi + 0.15
        wind_t = 1.0
        pos = lerp(p_mid_lift, p_pre_mouth, t)
        # Slight graceful forward sweep so fork clears bowl rim cleanly and presents in profile/3/4!
        pos[1] -= 0.030 * math.sin(math.pi * t)
        pos[0] -= 0.012 * math.sin(math.pi * t)
        axis = lerp(a_mid_lift, a_mouth, smoothstep(t))
    elif f <= 286:
        # Shot 3 part 2: Fork glides straight into Will's wide-open mouth!
        t = ease_in_out(f, 268, 286)
        spin = 2.65 * 2.0 * math.pi + 0.15
        wind_t = 1.0
        in_mouth = t
        pos = lerp(p_pre_mouth, p_in_mouth, t)
        axis = a_mouth
    elif f <= 298:
        # Shot 3 part 3: Brief bite-down beat! Teeth & lips close solidly around the coiled nest!
        spin = 2.65 * 2.0 * math.pi + 0.15
        wind_t = 1.0
        in_mouth = 1.0
        pos = p_in_mouth.copy()
        axis = a_mouth
    elif f <= 336:
        # Shot 3 part 4: Gleaming silver fork slides cleanly OUT of closed lips, leaving pasta behind!
        t = ease_in_out(f, 298, 336)
        spin = 2.65 * 2.0 * math.pi + 0.15
        wind_t = 1.0
        in_mouth = 1.0 - t
        # Pull straight along handle axis first, then gently drop!
        if t < 0.5:
            u = t / 0.5
            pos = lerp(p_in_mouth, p_pre_mouth + np.array([-0.015, -0.020, -0.012]), smoothstep(u))
            axis = lerp(a_mouth, a_pull_out, u * 0.4)
        else:
            u = (t - 0.5) / 0.5
            pos = lerp(p_pre_mouth + np.array([-0.015, -0.020, -0.012]), p_pull_out, smoothstep(u))
            axis = lerp(lerp(a_mouth, a_pull_out, 0.4), a_pull_out, smoothstep(u))
    elif f <= 468:
        # Shot 4: Fork rests gently down near bowl while Will slurps & chews in close-up!
        t = ease_in_out(f, 336, 372)
        pos = lerp(p_pull_out, p_chew_rest, t)
        axis = lerp(a_pull_out, a_chew_rest, t)
    elif f <= 545:
        # Shot 5 part 1: Will grins & lifts fork subtly in approving "you gotta try this" gesture!
        t = ease_in_out(f, 488, 520)
        pos = lerp(p_chew_rest, p_gesture, t)
        # Subtle expressive double-beat bounce with his nod!
        if f > 512:
            pos[2] += 0.012 * math.sin((f - 512) * 0.32) * ease_in_out(f, 512, 520) * (1.0 - ease_in_out(f, 535, 545))
        axis = lerp(a_chew_rest, a_gesture, t)
    else:
        # Shot 5 part 2: Starts leaning/lowering fork smoothly toward bowl for bite #2!
        t = ease_in_out(f, 545, 576)
        pos = lerp(p_gesture, p_round2, t)
        axis = lerp(a_gesture, a_round2, t)

    axis = axis / max(np.linalg.norm(axis), 1e-8)
    return {
        "pos": pos,
        "axis": axis,
        "spin": float(spin),
        "wind_t": float(wind_t),
        "in_mouth": float(in_mouth),
    }


def fork_basis(axis, spin):
    """
    Build orthonormal right-handed 3x3 matrix [X, Y, Z] for Hero_Fork where:
      col 2 (Z) = axis (pointing up handle)
      cols 0, 1 (X, Y) rotated smoothly by `spin` around Z!
    """
    z = axis / max(np.linalg.norm(axis), 1e-8)
    ref = np.array([0.0, 1.0, 0.0]) if abs(z[1]) < 0.85 else np.array([1.0, 0.0, 0.0])
    x0 = np.cross(ref, z)
    x0 /= max(np.linalg.norm(x0), 1e-8)
    y0 = np.cross(z, x0)
    c, s = math.cos(spin), math.sin(spin)
    x = x0 * c + y0 * s
    y = -x0 * s + y0 * c
    return np.column_stack([x, y, z])
