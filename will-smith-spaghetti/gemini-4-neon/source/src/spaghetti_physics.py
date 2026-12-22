"""
Real-time vectorized Spaghetti Winding, Lifting, Verlet/XPBD Pendulum Hanging,
Bite Transfer, Whipping Slurp, and Falling Marinara Drop Physics Engine!

Outputs:
  cache/hero_spaghetti.pc2       - Blender native Point Cache 2 binary (all 576 frames!)
  cache/hero_spaghetti_topo.npz  - Base rest vertices, quads, UVs for building the Blender mesh
  cache/sauce_dynamics.npz       - Animated marinara drop trajectory & clinging bundle tomato bits
"""

import os
import math
import struct
import numpy as np

from timeline import (
    FPS, NUM_FRAMES, BOWL_CENTER, TABLE_Z,
    eval_fork_state, eval_mouth_world_pos, fork_basis,
    clamp01, ease_in_out, smootherstep, smoothstep, lerp,
)


def write_pc2(filepath, frames_xyz, start_frame=1.0, sample_rate=1.0):
    """
    Write Blender-native POINTCACHE2 (.pc2) binary file.
    frames_xyz: float32 array of shape (num_samples, num_verts, 3).
    """
    os.makedirs(os.path.dirname(filepath), exist_ok=True)
    arr = np.ascontiguousarray(frames_xyz, dtype='<f4')
    num_samples, num_points, _ = arr.shape
    header = struct.pack('<12siiffi', b'POINTCACHE2\x00', 1, num_points,
                         float(start_frame), float(sample_rate), num_samples)
    with open(filepath, 'wb') as f:
        f.write(header)
        f.write(arr.tobytes())
    print(f"Wrote PC2 cache: {filepath} ({num_samples} frames x {num_points} verts, {os.path.getsize(filepath)/1e6:.2f} MB)")


def build_tube_topology(n_strands, n_pts, n_sides=6):
    """
    Build clean quad + tri-cap topology for `n_strands` tubular strands.
    Vertices per strand = n_pts * n_sides + 2.
    """
    v_per_strand = n_pts * n_sides + 2
    quads = []
    tris = []
    for s in range(n_strands):
        base = s * v_per_strand
        for k in range(n_pts - 1):
            r0 = base + k * n_sides
            r1 = base + (k + 1) * n_sides
            for j in range(n_sides):
                nj = (j + 1) % n_sides
                quads.append((r0 + j, r0 + nj, r1 + nj, r1 + j))
        c_start = base + n_pts * n_sides
        c_end = base + n_pts * n_sides + 1
        r_first = base
        r_last = base + (n_pts - 1) * n_sides
        for j in range(n_sides):
            nj = (j + 1) % n_sides
            tris.append((r_first + nj, r_first + j, c_start))
            tris.append((r_last + j, r_last + nj, c_end))
    return np.array(quads, dtype=np.int32), np.array(tris, dtype=np.int32), v_per_strand


def centerlines_to_tubes(centerlines, radii, n_sides=6):
    """
    Vectorized parallel-transport tubular meshing for ONE frame!
    centerlines: (n_strands, n_pts, 3) float64
    radii:       (n_strands,) float64
    Returns verts: (n_strands * (n_pts * n_sides + 2), 3) float32
    """
    n_s, n_p, _ = centerlines.shape
    v_per_s = n_p * n_sides + 2
    out = np.empty((n_s, v_per_s, 3), dtype=np.float32)

    # Tangents along each strand
    tang = np.empty_like(centerlines)
    tang[:, 0] = centerlines[:, 1] - centerlines[:, 0]
    tang[:, -1] = centerlines[:, -1] - centerlines[:, -2]
    tang[:, 1:-1] = centerlines[:, 2:] - centerlines[:, :-2]
    tnorm = np.linalg.norm(tang, axis=-1, keepdims=True)
    tang = np.where(tnorm > 1e-8, tang / np.maximum(tnorm, 1e-8), np.array([0.0, 0.0, 1.0]))

    # Parallel-transport orthonormal frame along each strand to avoid twist flips!
    u = np.empty_like(tang)
    v = np.empty_like(tang)

    # Initial frame at k=0
    t0 = tang[:, 0]
    ref = np.where(np.abs(t0[:, 2:3]) < 0.85, np.array([0.0, 0.0, 1.0]), np.array([1.0, 0.0, 0.0]))
    u0 = np.cross(ref, t0)
    u0 /= np.maximum(np.linalg.norm(u0, axis=-1, keepdims=True), 1e-8)
    u[:, 0] = u0
    v[:, 0] = np.cross(t0, u0)

    for k in range(1, n_p):
        tk = tang[:, k]
        # Project previous u onto plane perpendicular to tk
        uk = u[:, k - 1] - tk * np.sum(u[:, k - 1] * tk, axis=-1, keepdims=True)
        un = np.linalg.norm(uk, axis=-1, keepdims=True)
        # Fallback if degenerate
        bad = un[:, 0] < 1e-5
        if np.any(bad):
            r_fb = np.where(np.abs(tk[bad, 2:3]) < 0.85, np.array([0.0, 0.0, 1.0]), np.array([1.0, 0.0, 0.0]))
            uk[bad] = np.cross(r_fb, tk[bad])
            un = np.linalg.norm(uk, axis=-1, keepdims=True)
        uk /= np.maximum(un, 1e-8)
        u[:, k] = uk
        v[:, k] = np.cross(tk, uk)

    angles = np.linspace(0.0, 2.0 * math.pi, n_sides, endpoint=False)
    ca = np.cos(angles)[None, None, :, None]  # (1, 1, n_sides, 1)
    sa = np.sin(angles)[None, None, :, None]
    rad = radii[:, None, None, None]

    # Taper slightly at very ends for clean rounded cooked pasta tips!
    taper = np.ones((1, n_p, 1, 1), dtype=np.float64)
    taper[0, 0, 0, 0] = 0.72
    taper[0, -1, 0, 0] = 0.72

    ring_pts = (
        centerlines[:, :, None, :]
        + (u[:, :, None, :] * ca + v[:, :, None, :] * sa) * (rad * taper)
    )
    out[:, :n_p * n_sides, :] = ring_pts.reshape(n_s, n_p * n_sides, 3)
    out[:, n_p * n_sides, :] = centerlines[:, 0, :] - tang[:, 0, :] * (radii[:, None] * 0.5)
    out[:, n_p * n_sides + 1, :] = centerlines[:, -1, :] + tang[:, -1, :] * (radii[:, None] * 0.5)
    return out.reshape(-1, 3)


def simulate_all_spaghetti(cache_dir="cache"):
    """
    Simulate all 24 hero spaghetti strands (16 coiled nest strands + 8 hanging
    Verlet pendulum strands including 1 hero stray slurp strand!) + falling
    marinara sauce droplet across all 576 frames!
    """
    os.makedirs(cache_dir, exist_ok=True)
    rng = np.random.default_rng(12345)

    N_COIL = 20       # plump, generous, unmistakable coiled forkful of sauced spaghetti!
    N_HANG = 8        # dynamic Verlet hanging strands (strand 0 = hero stray slurp strand!)
    N_STRANDS = N_COIL + N_HANG
    N_PTS = 32        # smooth al-dente curvature!
    N_SIDES = 6

    radii = rng.uniform(0.00162, 0.00188, size=N_STRANDS)
    radii[N_COIL] = 0.00192  # hero stray slurp strand!

    # ------------------------------------------------------------
    # 1. DEFINE REST / WOUND GEOMETRY PARAMETERS FOR EACH STRAND
    # ------------------------------------------------------------
    # Coiled nest strands: wrap helically around Hero_Fork origin (z in [-0.018, +0.015], r in [0.007, 0.0165])
    coil_params = []
    for s in range(N_COIL):
        layer = s / max(1, N_COIL - 1)  # 0 inner -> 1 outer!
        r_coil = 0.0072 + 0.0096 * (layer ** 0.85) + rng.uniform(-0.0008, 0.0008)
        z_center = rng.uniform(-0.011, 0.008)
        z_pitch = rng.uniform(-0.011, 0.011)
        phi0 = rng.uniform(0.0, 2.0 * math.pi)
        # How many turns this strand wraps at wind_t = 1.0 (1.3 to 2.4 full spiral wraps!)
        turns = rng.uniform(1.4, 2.3)
        # Resting bed curve in bowl before winding: smooth sweeping arc across pasta mound!
        bed_ang0 = phi0
        bed_r0 = rng.uniform(0.012, 0.045)
        bed_r1 = rng.uniform(0.045, 0.088)
        bed_sweep = rng.uniform(1.4, 2.8) * (1.0 if s % 2 == 0 else -1.0)
        bed_z = 0.056 + rng.uniform(-0.005, 0.008)
        wob_p = rng.uniform(0.0, 2.0 * math.pi)
        coil_params.append((r_coil, z_center, z_pitch, phi0, turns, bed_ang0, bed_r0, bed_r1, bed_sweep, bed_z, wob_p))

    # Hanging pendulum strands (s_h = 0..N_HANG-1):
    # Strand 0 is the HERO STRAY SLURP STRAND (10.5cm dangling from Will's lips in Shot 4!)
    # Strand 1 is the LONGEST HANGING DRIP STRAND (14.5cm, releases the falling marinara drop!)
    hang_lengths = np.array([0.108, 0.146, 0.122, 0.095, 0.130, 0.082, 0.114, 0.074], dtype=np.float64)
    hang_attach_local = []
    for h in range(N_HANG):
        # Anchor around the lower-outer coiled nest in Hero_Fork local coords!
        a = (h / N_HANG) * 2.0 * math.pi + 0.35
        r_a = 0.0125 + 0.0025 * (h % 2)
        z_a = -0.012 + 0.008 * ((h % 3) - 1)
        hang_attach_local.append(np.array([r_a * math.cos(a), r_a * math.sin(a), z_a], dtype=np.float64))
    hang_attach_local = np.array(hang_attach_local)

    # Initialize Verlet particle arrays for the 8 hanging strands: shape (N_HANG, N_PTS, 3)
    # Initial resting state coiled neatly INSIDE the pasta bowl (r <= 0.070m, never overhanging the ceramic rim!)
    p_hang = np.zeros((N_HANG, N_PTS, 3), dtype=np.float64)
    for h in range(N_HANG):
        L = hang_lengths[h]
        ang0 = (h / N_HANG) * 2.0 * math.pi + 0.4
        for k in range(N_PTS):
            u = k / (N_PTS - 1)
            r = 0.012 + u * min(0.058, L * 0.52)
            ang = ang0 + u * 2.1 * (1.0 if h % 2 == 0 else -1.0)
            px = BOWL_CENTER[0] + r * math.cos(ang)
            py = BOWL_CENTER[1] + r * math.sin(ang)
            pz = BOWL_CENTER[2] + 0.060 - 0.018 * ((r / 0.085) ** 1.8) + 0.002 * math.sin(u * 8.0)
            p_hang[h, k] = [px, py, pz]
    p_hang_prev = p_hang.copy()

    # Pre-allocate output point cache array!
    quads, tris, v_per_strand = build_tube_topology(N_STRANDS, N_PTS, N_SIDES)
    total_verts = N_STRANDS * v_per_strand
    frames_xyz = np.empty((NUM_FRAMES, total_verts, 3), dtype=np.float32)

    # Also track falling marinara sauce droplet trajectory (576, 4) -> (x, y, z, scale)
    drop_traj = np.zeros((NUM_FRAMES, 4), dtype=np.float32)
    drop_pos = np.zeros(3, dtype=np.float64)
    drop_vel = np.zeros(3, dtype=np.float64)
    drop_detached = False

    # Track 6 clinging sauce globs riding on the coiled nest (576, 6, 4) -> (x, y, z, scale)
    glob_local = np.array([
        [ 0.014,  0.006,  0.004],
        [-0.013,  0.008, -0.005],
        [ 0.007, -0.014,  0.002],
        [-0.009, -0.011, -0.009],
        [ 0.003,  0.015, -0.003],
        [-0.014, -0.004,  0.007],
    ], dtype=np.float64)
    glob_traj = np.zeros((NUM_FRAMES, 6, 4), dtype=np.float32)

    dt = 1.0 / FPS
    substeps = 12
    sub_dt = dt / substeps
    gravity = np.array([0.0, 0.0, -9.81], dtype=np.float64)

    # Anchor of the coiled bundle when transferred into Will's mouth on f >= 288
    mouth_bite_anchor = eval_mouth_world_pos(290) + np.array([0.0, 0.018, -0.002])

    for fi in range(NUM_FRAMES):
        f = fi + 1  # 1-indexed frame!
        fstate = eval_fork_state(f)
        fpos = fstate["pos"]
        faxis = fstate["axis"]
        fspin = fstate["spin"]
        wind_t = fstate["wind_t"]
        R_fork = fork_basis(faxis, fspin)  # (3, 3)

        mouth_now = eval_mouth_world_pos(f)

        # Bite handoff factor: 0 while on fork (f <= 286), transitions smoothly to 1 inside mouth (f = 286..298)!
        bite_transfer = ease_in_out(f, 286, 298)
        # Inside mouth compression/swallow disappearance (f = 298..385): stays hidden inside mouth during chew!
        in_mouth_shrink = ease_in_out(f, 296, 338)

        # Bundle center & orientation: follows fork until f=286, then locks inside Will's mouth!
        nest_center = lerp(fpos, mouth_now + np.array([+0.009, 0.016, -0.016]), bite_transfer)
        # Scale down nest smoothly inside mouth once lips close so it never pokes through lips/cheeks!
        nest_scale = 1.0 - 0.65 * in_mouth_shrink
        if f > 368:
            nest_scale = 0.001  # fully chewed & swallowed away from view!

        centerlines = np.zeros((N_STRANDS, N_PTS, 3), dtype=np.float64)

        # ------------------------------------------------------------
        # A. 16 PRIMARY COILED NEST STRANDS (Kinematic Helical Winding!)
        # ------------------------------------------------------------
        us = np.linspace(0.0, 1.0, N_PTS)
        for s in range(N_COIL):
            r_c, z_c, z_p, phi0, turns, b_ang0, b_r0, b_r1, b_sweep, b_z, wob_p = coil_params[s]

            # Bed rest curve on bowl top (world space)
            b_ang = b_ang0 + b_sweep * us
            b_rad = b_r0 + (b_r1 - b_r0) * us + 0.008 * np.sin(4.0 * us + wob_p)
            bx = BOWL_CENTER[0] + b_rad * np.cos(b_ang)
            by = BOWL_CENTER[1] + b_rad * np.sin(b_ang)
            bz = BOWL_CENTER[2] + b_z - 0.018 * ((b_rad / 0.095) ** 1.8) + 0.0025 * np.sin(6.0 * us + wob_p)
            bed_pts = np.stack([bx, by, bz], axis=-1)

            # Helical wound curve in Hero_Fork local space!
            # As wind_t increases 0 -> 1, the wound fraction grows smoothly from u=0 up to u=1!
            ang_h = phi0 + (us * turns * 2.0 * math.pi)
            # Subtle organic lumpy nest silhouette (plumper in middle of tines, slight organic wobble!)
            env_z = np.sin(us * math.pi)
            r_local = r_c * (0.86 + 0.22 * env_z + 0.08 * np.sin(ang_h * 2.0 + wob_p))
            z_local = z_c + z_p * (us - 0.5) + 0.003 * np.cos(ang_h * 1.5 + wob_p)

            coil_local = np.stack([r_local * np.cos(ang_h), r_local * np.sin(ang_h), z_local], axis=-1)
            coil_world = nest_center[None, :] + (coil_local * nest_scale) @ R_fork.T

            # Progressive per-point winding transition!
            # Points near u=0 wrap onto the tines FIRST; points near u=1 slide along the pasta bed and wrap LAST!
            if wind_t <= 0.001:
                pts_s = bed_pts
            elif wind_t >= 0.999:
                pts_s = coil_world
            else:
                # Smooth zipper wave progressing from u=0 -> u=1 as wind_t goes 0 -> 1!
                w_prog = np.clip((wind_t * 1.38 - us * 0.65) / 0.42, 0.0, 1.0)
                w_prog = w_prog * w_prog * (3.0 - 2.0 * w_prog)
                # While being pulled in, drag unwound tail slightly inward toward fork!
                pull = np.clip(wind_t * 0.55, 0.0, 0.55)
                bed_pulled = bed_pts * (1.0 - pull * (1.0 - us[:, None]) * 0.5) + fpos[None, :] * (pull * (1.0 - us[:, None]) * 0.5)
                bed_pulled[:, 2] = np.maximum(bed_pulled[:, 2], BOWL_CENTER[2] + 0.036)
                pts_s = bed_pulled * (1.0 - w_prog[:, None]) + coil_world * w_prog[:, None]

            centerlines[s] = pts_s

        # ------------------------------------------------------------
        # B. 8 DYNAMIC VERLET HANGING STRANDS (Real Gravity, Sway & Slurp!)
        # ------------------------------------------------------------
        # Compute world anchor point (k=0) and active segment length for each hanging strand!
        anchors = np.zeros((N_HANG, 3), dtype=np.float64)
        seg_lens = np.zeros(N_HANG, dtype=np.float64)

        for h in range(N_HANG):
            # Local attach point on outer coiled nest
            att_w = nest_center + (hang_attach_local[h] * nest_scale) @ R_fork.T

            if h == 0:
                # HERO STRAY SLURP STRAND!
                # Stays anchored to fork bundle until bite (f=286), then transfers to dead-center
                # between Will's pursed lips (f=288..342), then REELS IN cleanly by f=364 with ZERO lower-lip poke!
                lip_anchor = mouth_now + np.array([-0.002, -0.008, -0.005])
                if f < 286:
                    anchors[h] = att_w
                    active_L = hang_lengths[h]
                elif f < 342:
                    t_b = ease_in_out(f, 286, 300)
                    anchors[h] = lerp(att_w, lip_anchor, t_b)
                    # Gently shorten just a touch on bite so ~9.0cm dangles cleanly in front of his chin/goatee!
                    active_L = lerp(hang_lengths[h], 0.088, t_b)
                elif f <= 364:
                    # REAL SLURP REEL-IN! Accelerates smoothly dead-center into pursed 'O' lips!
                    u_slurp = (f - 342.0) / (364.0 - 342.0)
                    reel = u_slurp ** 1.40
                    # Lips purse forward ~6mm during slurp!
                    pursed_lip = lip_anchor + np.array([0.0, -0.006 * math.sin(math.pi * u_slurp), 0.002 * (u_slurp ** 2)])
                    anchors[h] = pursed_lip
                    active_L = max(0.0005, 0.088 * (1.0 - reel))
                else:
                    # Vanished cleanly inside Will's closed mouth!
                    anchors[h] = mouth_now + np.array([0.0, 0.025, -0.004])
                    active_L = 0.0004
            else:
                # Other 7 lush swaying hanging strands!
                # Hang freely during lift (f=192..286), then tuck cleanly into Will's closing mouth (f=286..314)!
                if f < 286:
                    anchors[h] = att_w
                    active_L = hang_lengths[h]
                elif f <= 316:
                    t_tuck = ease_in_out(f, 286, 316)
                    anchors[h] = lerp(att_w, mouth_now + np.array([0.0, 0.018, -0.003]), t_tuck)
                    active_L = max(0.0005, hang_lengths[h] * (1.0 - t_tuck))
                else:
                    anchors[h] = mouth_now + np.array([0.0, 0.025, -0.004])
                    active_L = 0.0004

            seg_lens[h] = active_L / (N_PTS - 1)

        # Sub-stepped Verlet / XPBD rope physics!
        # Before lift begins (f <= 185), softly drag anchor with fork while tails rest on pasta bed!
        if f <= 112:
            # Rest gently on pasta bed; pin k=0 smoothly toward bowl surface
            p_hang_prev = p_hang.copy()
        else:
            for sub in range(substeps):
                # Interpolate anchor smoothly across substeps
                a_frac = (sub + 1) / substeps
                # Verlet integration with viscous cooked-pasta air drag + max velocity clamp (prevents collision spikes!)
                vel = (p_hang - p_hang_prev) * 0.985
                vnorm = np.linalg.norm(vel, axis=-1, keepdims=True)
                vel = np.where(vnorm > 0.0045, vel * (0.0045 / np.maximum(vnorm, 1e-8)), vel)
                # During slurp (f in 342..366) give strand 0 a playful subtle whip wiggle!
                if 342 <= f <= 366:
                    u_s = (f - 342.0) / 24.0
                    whip_kick = np.array([
                        0.00018 * math.sin(u_s * 14.0),
                        -0.00014 * math.cos(u_s * 11.0),
                        0.0,
                    ])
                    vel[0, 6:] += whip_kick[None, :] * (u_s ** 0.7)

                p_hang_prev = p_hang.copy()
                p_hang += vel + gravity[None, None, :] * (sub_dt * sub_dt)

                # Pin k=0 (and k=1 slightly coiled along fork) to exact anchor!
                p_hang[:, 0, :] = anchors

                # Iterative distance + soft cooked-pasta bending constraints (6 PBD passes!)
                for _ in range(6):
                    # Distance constraints between adjacent particles k and k+1
                    for k in range(N_PTS - 1):
                        diff = p_hang[:, k + 1, :] - p_hang[:, k, :]
                        dist = np.linalg.norm(diff, axis=-1, keepdims=True)
                        err = (dist - seg_lens[:, None]) / np.maximum(dist, 1e-8)
                        corr = diff * err
                        if k == 0:
                            p_hang[:, 1, :] -= corr
                        else:
                            p_hang[:, k, :] += 0.5 * corr
                            p_hang[:, k + 1, :] -= 0.5 * corr

                    # Subtle al-dente bending stiffness (keeps noodles gracefully curved, never sharp kinks!)
                    if f < 342:
                        bend_k = 0.08
                        mid = 0.5 * (p_hang[:, :-2, :] + p_hang[:, 2:, :])
                        p_hang[:, 1:-1, :] += bend_k * (mid - p_hang[:, 1:-1, :])

                    # Bowl pasta-mound floor collision (so resting/peeling tails slide smoothly over pasta mound!)
                    dx_b = p_hang[:, :, 0] - BOWL_CENTER[0]
                    dy_b = p_hang[:, :, 1] - BOWL_CENTER[1]
                    r_b = np.hypot(dx_b, dy_b)
                    in_bowl = r_b < 0.125
                    mound_z = BOWL_CENTER[2] + 0.058 - 0.020 * np.clip(r_b / 0.095, 0.0, 1.3) ** 1.8
                    floor_z = np.where(in_bowl, mound_z, TABLE_Z + 0.004)
                    # Only enforce floor when near bowl (not when collapsed inside mouth!)
                    near_floor = (p_hang[:, :, 2] < floor_z) & (f < 285)
                    if np.any(near_floor):
                        p_hang[:, :, 2] = np.where(near_floor, floor_z, p_hang[:, :, 2])
                        # Gentle friction on pasta bed
                        p_hang_prev[:, :, 0] = np.where(near_floor, lerp(p_hang_prev[:, :, 0], p_hang[:, :, 0], 0.35), p_hang_prev[:, :, 0])
                        p_hang_prev[:, :, 1] = np.where(near_floor, lerp(p_hang_prev[:, :, 1], p_hang[:, :, 1], 0.35), p_hang_prev[:, :, 1])

                    # Keep resting/peeling tails tucked inside ceramic bowl wall while in bowl (f <= 212)!
                    if f <= 212:
                        wall_mask = (r_b > 0.096) & (p_hang[:, :, 2] < BOWL_CENTER[2] + 0.068)
                        if np.any(wall_mask):
                            scale_r = 0.095 / np.maximum(r_b, 1e-6)
                            p_hang[:, :, 0] = np.where(wall_mask, BOWL_CENTER[0] + dx_b * scale_r, p_hang[:, :, 0])
                            p_hang[:, :, 1] = np.where(wall_mask, BOWL_CENTER[1] + dy_b * scale_r, p_hang[:, :, 1])
                            p_hang_prev[:, :, 0] = np.where(wall_mask, p_hang[:, :, 0], p_hang_prev[:, :, 0])
                            p_hang_prev[:, :, 1] = np.where(wall_mask, p_hang[:, :, 1], p_hang_prev[:, :, 1])

                    # Keep stray slurp strand gently in front of Will's chin/goatee with ZERO impulse launch!
                    if 288 <= f <= 364:
                        chin_y = mouth_now[1] - 0.010
                        clip_chin = (p_hang[0, 2:, 1] > chin_y) & (p_hang[0, 2:, 2] < mouth_now[2] - 0.005)
                        if np.any(clip_chin):
                            p_hang[0, 2:, 1] = np.where(clip_chin, chin_y, p_hang[0, 2:, 1])
                            # Sync p_hang_prev so clamping NEVER injects a forward velocity spike!
                            p_hang_prev[0, 2:, 1] = np.where(clip_chin, chin_y, p_hang_prev[0, 2:, 1])

        centerlines[N_COIL:] = p_hang

        # Convert all 28 centerlines -> watertight smooth tubular vertex frame!
        # Slightly shrink hanging strand radii to 0 once tucked inside mouth (f >= 316 for h>0, f >= 364 for h=0)
        frame_radii = radii.copy()
        if f >= 364:
            frame_radii[:] = 0.00005  # completely hidden inside mouth during chew & grin!
        elif f >= 359:
            # Smoothly taper tiny final 5mm stub right into lips at f=359..363 so ZERO lip clip!
            t_van = 1.0 - (f - 359.0) / 5.0
            frame_radii[N_COIL] *= max(0.05, t_van)
            frame_radii[N_COIL + 1:] = 0.00005
            frame_radii[:N_COIL] *= max(0.05, nest_scale)
        elif f >= 316:
            frame_radii[N_COIL + 1:] = 0.00005
            frame_radii[:N_COIL] *= max(0.05, nest_scale)
        elif f >= 296:
            frame_radii[:N_COIL] *= max(0.15, nest_scale)

        frames_xyz[fi] = centerlines_to_tubes(centerlines, frame_radii, N_SIDES)

        # ------------------------------------------------------------
        # C. CLINGING SAUCE GLOBS ON NEST + FALLING MARINARA DROPLET!
        # ------------------------------------------------------------
        # 6 clinging chunky tomato/marinara bits riding on the wound forkful!
        glob_vis = smoothstep((wind_t - 0.35) / 0.45) * (1.0 - ease_in_out(f, 290, 310))
        for g in range(6):
            gw = nest_center + (glob_local[g] * nest_scale) @ R_fork.T
            glob_traj[fi, g, :3] = gw
            glob_traj[fi, g, 3] = max(0.0001, glob_vis * (0.0034 + 0.0008 * (g % 2)))

        # Hero falling marinara teardrop from longest hanging strand (strand h=1, tip = p_hang[1, -1])!
        tip_drip = p_hang[1, -1].copy()
        if f < 224:
            drop_traj[fi] = [tip_drip[0], tip_drip[1], tip_drip[2], 0.0001]
        elif f < 236:
            # Swelling glistening teardrop forming on the very tip of hanging strand #1!
            u_swell = (f - 224.0) / 12.0
            drop_pos = tip_drip + np.array([0.0, 0.0, -0.003 * u_swell])
            drop_vel = np.array([0.0, 0.0, -0.08])
            drop_traj[fi] = [drop_pos[0], drop_pos[1], drop_pos[2], 0.0012 + 0.0026 * u_swell]
        elif f <= 253:
            # Free-falling teardrop accelerating smoothly down into the pasta bowl!
            drop_vel += gravity * dt
            drop_pos += drop_vel * dt
            bowl_hit_z = BOWL_CENTER[2] + 0.062
            if drop_pos[2] <= bowl_hit_z:
                drop_pos[2] = bowl_hit_z
                drop_traj[fi] = [drop_pos[0], drop_pos[1], drop_pos[2], 0.0001]
            else:
                drop_traj[fi] = [drop_pos[0], drop_pos[1], drop_pos[2], 0.0038]
        else:
            drop_traj[fi] = [BOWL_CENTER[0], BOWL_CENTER[1], BOWL_CENTER[2], 0.0001]

    # Save Blender PC2 cache + topology + sauce dynamics!
    pc2_path = os.path.join(cache_dir, "hero_spaghetti.pc2")
    write_pc2(pc2_path, frames_xyz, start_frame=1.0, sample_rate=1.0)

    topo_path = os.path.join(cache_dir, "hero_spaghetti_topo.npz")
    np.savez(
        topo_path,
        rest_verts=frames_xyz[0],
        quads=quads,
        tris=tris,
        n_strands=N_STRANDS,
        n_pts=N_PTS,
        n_sides=N_SIDES,
        drop_traj=drop_traj,
        glob_traj=glob_traj,
    )
    print(f"Saved topology & sauce dynamics: {topo_path}")
    # Print key physics diagnostics!
    print(f"  Frame 192 (end wind) nest Z range: [{frames_xyz[191, :N_COIL*v_per_strand, 2].min():.3f}, {frames_xyz[191, :N_COIL*v_per_strand, 2].max():.3f}]")
    print(f"  Frame 240 (mid hang) hang Z range: [{frames_xyz[239, N_COIL*v_per_strand:, 2].min():.3f}, {frames_xyz[239, N_COIL*v_per_strand:, 2].max():.3f}]")
    print(f"  Frame 342 (pre slurp) strand0 tip: {frames_xyz[341, N_COIL*v_per_strand + (N_PTS-1)*N_SIDES]}")
    print(f"  Frame 356 (mid slurp) strand0 tip: {frames_xyz[355, N_COIL*v_per_strand + (N_PTS-1)*N_SIDES]}")
    print(f"  Frame 244 (falling drop) pos/rad : {drop_traj[243]}")


if __name__ == "__main__":
    simulate_all_spaghetti()
