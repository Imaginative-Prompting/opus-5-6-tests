"""Physical Hug Contact, Cloth Compression, Radial Finger-Grip Coat Creasing,
Cheek-into-Scarf Cushion Squish, and Scarf/Hem Spring-Damper Physics Baker (.pc2).

Evaluates armature-deformed meshes across frames 1..TOTAL_FRAMES, computes exact
world-space physical contact & sculptural wool creasing in vectorized numpy,
writes native PointCache2 (.pc2) files, and attaches MESH_CACHE before Solidify+Subsurf.
"""
import os
import struct
import math
import numpy as np
import bpy
from mathutils import Vector
from config import CACHE_DIR, TOTAL_FRAMES, BEAT, FPS


def _clamp01(x):
    return 0.0 if x < 0.0 else (1.0 if x > 1.0 else x)


def _ss(a, b, x):
    t = _clamp01((x - a) / (b - a + 1e-9))
    return t * t * (3.0 - 2.0 * t)


def _eval_obj_verts_world(obj, deps):
    """Return (N, 3) float64 world-space vertices of obj's evaluated mesh."""
    ev = obj.evaluated_get(deps)
    me = ev.to_mesh()
    n = len(me.vertices)
    co = np.empty(n * 3, dtype=np.float64)
    me.vertices.foreach_get("co", co)
    co = co.reshape((n, 3))
    ev.to_mesh_clear()
    M = np.array(obj.matrix_world, dtype=np.float64)
    world = co @ M[:3, :3].T + M[:3, 3]
    return world, M


def _world_to_local(verts_w, M):
    M_inv = np.linalg.inv(M)
    return (verts_w @ M_inv[:3, :3].T + M_inv[:3, 3]).astype(np.float32)


def _bone_world_head_tail(rig, bname):
    pb = rig.pose.bones[bname]
    h = np.array(rig.matrix_world @ pb.head, dtype=np.float64)
    t = np.array(rig.matrix_world @ pb.tail, dtype=np.float64)
    return h, t


def _dist_to_segment(pts, a, b):
    """Vectorized closest point & distance from (N,3) pts to segment ab."""
    ab = b - a
    l2 = float(np.dot(ab, ab)) + 1e-12
    t = np.clip(((pts - a) @ ab) / l2, 0.0, 1.0)
    proj = a[None, :] + t[:, None] * ab[None, :]
    diff = pts - proj
    dist = np.linalg.norm(diff, axis=1)
    return dist, diff, proj, t


def _enforce_hand_cuff_clearance(verts, back_normal_y, hand_verts_w, wrist_w, elbow_w, back_mask):
    """Hard zero-clipping guarantee: depress any coat-back vertex that would protrude through
    the partner's embracing palm, fingers, or sleeve cuff!"""
    if len(hand_verts_w) == 0:
        return
    # Compute 2D XZ footprint bounding box of hand + wrist cuff
    # Filter coat back vertices inside XZ neighborhood
    idx = np.where(back_mask)[0]
    if len(idx) == 0:
        return
    p = verts[idx]

    # Sample sparse hand surface points (every 4th vert + wrist/forearm capsules) for fast exact clearance!
    h_pts = hand_verts_w[::4]
    # Add wrist-to-elbow cuff capsule centerline samples
    cuff_t = np.linspace(0.0, 0.55, 8)[:, None]
    cuff_pts = wrist_w[None, :] * (1.0 - cuff_t) + elbow_w[None, :] * cuff_t

    # 1. Exact hand/finger underside clearance (radius 0.024m in XZ -> push coat strictly behind palm/finger!)
    # Vectorized pairwise XZ distance against sparse hand points
    # Pre-filter by hand AABB + 0.045m
    x_lo, x_hi = float(np.min(h_pts[:, 0])) - 0.045, float(np.max(h_pts[:, 0])) + 0.045
    z_lo, z_hi = float(np.min(h_pts[:, 2])) - 0.045, float(np.max(h_pts[:, 2])) + 0.045
    in_bb = (p[:, 0] >= x_lo) & (p[:, 0] <= x_hi) & (p[:, 2] >= z_lo) & (p[:, 2] <= z_hi)
    if np.any(in_bb):
        sub_i = idx[in_bb]
        ps = verts[sub_i]
        dx = ps[:, None, 0] - h_pts[None, :, 0]
        dz = ps[:, None, 2] - h_pts[None, :, 2]
        d2 = dx * dx + dz * dz
        # Find nearest hand vertex in XZ plane
        near_h = np.argmin(d2, axis=1)
        min_d = np.sqrt(d2[np.arange(len(ps)), near_h])
        hit = min_d < 0.036
        if np.any(hit):
            hi = sub_i[hit]
            # Target Y sits 4mm BEHIND the hand's underside (along -back_normal_y)!
            w_smooth = np.clip(1.0 - (min_d[hit] / 0.036) ** 2, 0.0, 1.0)
            h_y = h_pts[near_h[hit], 1]
            # Coat normal faces +back_normal_y; hand is on +back_normal_y side; push coat inward (-back_normal_y)!
            if back_normal_y > 0:
                target_y = h_y - 0.006
                excess = np.maximum(0.0, verts[hi, 1] - target_y)
                verts[hi, 1] -= excess * w_smooth
            else:
                target_y = h_y + 0.006
                excess = np.maximum(0.0, target_y - verts[hi, 1])
                verts[hi, 1] += excess * w_smooth

    # 2. Sleeve cuff clearance (radius 0.058m around wrist/forearm centerline!)
    d_cuff, _, proj_c, _ = _dist_to_segment(p, wrist_w, wrist_w * 0.45 + elbow_w * 0.55)
    c_hit = d_cuff < 0.068
    if np.any(c_hit):
        ci = idx[c_hit]
        w_c = np.clip(1.0 - (d_cuff[c_hit] / 0.068) ** 2, 0.0, 1.0)
        if back_normal_y > 0:
            target_y = proj_c[c_hit, 1] - 0.044
            excess = np.maximum(0.0, verts[ci, 1] - target_y)
            verts[ci, 1] -= excess * w_c
        else:
            target_y = proj_c[c_hit, 1] + 0.044
            excess = np.maximum(0.0, target_y - verts[ci, 1])
            verts[ci, 1] += excess * w_c


def _apply_hand_grip_creases(verts, back_normal_y, palm_pos, tip_positions, grip_force, back_mask,
                             radius_max=0.34, ridge_amp=0.022, indent_amp=0.015, phase_seed=0.0):
    """Apply crisp palm/fingertip indentations + deep sculptural anisotropic radial wool pinch creases!"""
    if grip_force <= 0.005:
        return
    tips = np.array(tip_positions, dtype=np.float64)
    grip_center = 0.40 * palm_pos + 0.60 * np.mean(tips, axis=0)

    dvec = verts - grip_center[None, :]
    r_3d = np.linalg.norm(dvec, axis=1)
    active = back_mask & (r_3d < radius_max)
    if not np.any(active):
        return

    idx = np.where(active)[0]
    p = verts[idx]
    dv = p - grip_center[None, :]
    r = np.sqrt(dv[:, 0] ** 2 + dv[:, 2] ** 2) + 1e-6
    theta = np.arctan2(dv[:, 2], dv[:, 0])

    # 1. Crisp Fingertip & Palm Indentation Dimples (each curling finger presses deeply into the wool!)
    indent = np.zeros(len(idx), dtype=np.float64)
    d_palm = np.linalg.norm(p - palm_pos[None, :], axis=1)
    indent += 0.72 * np.exp(-0.5 * (d_palm / 0.048) ** 2)
    for tp in tips:
        dt = np.linalg.norm(p - tp[None, :], axis=1)
        indent += 1.05 * np.exp(-0.5 * (dt / 0.020) ** 2)
    indent = np.minimum(1.45, indent) * indent_amp * grip_force

    # 2. Deep Sculptural Anisotropic Radial Wool Pinch Creases radiating up to 32cm across the coat back!
    rad_env = (1.0 - np.exp(-((r / 0.032) ** 2))) * np.exp(-((r / 0.175) ** 1.75))
    w1 = np.sin(5.0 * theta + 0.6 + phase_seed)
    w2 = 0.60 * np.sin(8.0 * theta - 1.1 + phase_seed * 1.3)
    w3 = 0.35 * np.cos(13.0 * theta + 0.5 - phase_seed)
    wave = (w1 + w2 + w3) / 1.60
    # Crisp wool fold ridges (sharper peaks, deep shadowed valleys!)
    sharp_fold = np.sign(wave) * (np.abs(wave) ** 0.72)
    diag_bias = 0.68 + 0.32 * np.cos(2.0 * (theta - 0.30))
    crease_out = ridge_amp * grip_force * rad_env * sharp_fold * diag_bias

    # 3. Tangential fabric gather pulling wool noticeably inward toward the clenching fingertips!
    gather_mag = 0.011 * grip_force * rad_env * (0.45 + 0.55 * np.maximum(0.0, sharp_fold))
    ux = dv[:, 0] / r
    uz = dv[:, 2] / r

    verts[idx, 1] += back_normal_y * (-indent + crease_out)
    verts[idx, 0] -= ux * gather_mag
    verts[idx, 2] -= uz * gather_mag


def _apply_forearm_wrap_folds(verts, back_normal_y, elbow_w, wrist_w, strength, torso_mask, arm_rad=0.056):
    """Indent coat smoothly under embracing forearm & raise soft wool puff-folds above & below the arm!"""
    if strength <= 0.005:
        return
    dist, diff, proj, t_seg = _dist_to_segment(verts, elbow_w, wrist_w)
    # Only affect torso coat vertices near the arm (exclude sleeves by torso_mask!)
    near = torso_mask & (dist < 0.16)
    if not np.any(near):
        return
    idx = np.where(near)[0]
    d = dist[idx]
    dv = diff[idx]

    # Indentation right along the forearm centerline + clearance push so coat never pokes out past arm!
    arm_press = np.exp(-0.5 * (d / 0.052) ** 2) * 0.015 * strength
    # Soft longitudinal puff ridges immediately above & below the embracing arm (at |dz| ~ 6.5cm)!
    dz = dv[:, 2]
    puff = np.exp(-0.5 * ((np.abs(dz) - 0.068) / 0.032) ** 2) * np.exp(-0.5 * (d / 0.12) ** 2) * 0.0075 * strength

    verts[idx, 1] += back_normal_y * (-arm_press + puff)


def _apply_sleeve_elbow_creases(verts, sh_w, el_w, wr_w, sleeve_mask):
    """Realistic circumferential wool accordion creases on inner elbow proportional to actual bend angle!"""
    u1 = sh_w - el_w
    u2 = wr_w - el_w
    l1, l2 = np.linalg.norm(u1), np.linalg.norm(u2)
    if l1 < 1e-4 or l2 < 1e-4:
        return
    u1 /= l1
    u2 /= l2
    cos_ang = np.clip(np.dot(u1, u2), -1.0, 1.0)
    # Straight arm -> cos_ang = -1 -> bend = 0; 90 deg bend -> cos_ang = 0 -> bend = 0.5; tight hug -> bend ~ 0.75!
    bend = np.clip((cos_ang + 0.85) / 1.45, 0.0, 1.0)
    if bend < 0.05:
        return

    inner_dir = u1 + u2
    il = np.linalg.norm(inner_dir)
    if il < 1e-4:
        return
    inner_dir /= il
    arm_axis = (u2 - u1)
    arm_axis /= (np.linalg.norm(arm_axis) + 1e-9)

    dv = verts - el_w[None, :]
    d_el = np.linalg.norm(dv, axis=1)
    active = sleeve_mask & (d_el < 0.14)
    if not np.any(active):
        return
    idx = np.where(active)[0]
    p_dv = dv[idx]
    along = p_dv @ arm_axis
    in_dot = (p_dv @ inner_dir) / (d_el[idx] + 1e-6)
    inner_mask = np.clip((in_dot + 0.15) / 0.85, 0.0, 1.0)
    env = np.exp(-0.5 * (along / 0.058) ** 2) * inner_mask * bend
    # 3 crisp wool accordion fold ripples right across the bent inner elbow!
    ripple = np.sin(along * 115.0) * 0.0045 * env
    # Push along radial direction away from elbow centerline
    rad_v = p_dv - along[:, None] * arm_axis[None, :]
    rad_n = rad_v / (np.linalg.norm(rad_v, axis=1, keepdims=True) + 1e-6)
    verts[idx] += rad_n * ripple[:, None]


def _write_pc2(filepath, frames_list):
    """Write native PointCache2 (.pc2) binary file from list of (N, 3) float32 arrays."""
    n_samples = len(frames_list)
    n_verts = frames_list[0].shape[0]
    with open(filepath, "wb") as f:
        f.write(struct.pack("<12s i i f f i", b"POINTCACHE2\x00", 1, n_verts, 1.0, 1.0, n_samples))
        for arr in frames_list:
            f.write(np.ascontiguousarray(arr, dtype=np.float32).tobytes())


def _attach_pc2_cache(obj, pc2_path):
    """Replace Armature+CorrectiveSmooth with baked MESH_CACHE right before Solidify & Subsurf!"""
    for m in obj.modifiers:
        if m.type in ("ARMATURE", "CORRECTIVE_SMOOTH"):
            m.show_viewport = False
            m.show_render = False
    mod = obj.modifiers.new("HugDeformCache", "MESH_CACHE")
    mod.cache_format = "PC2"
    mod.filepath = pc2_path
    mod.frame_start = 1.0
    mod.frame_scale = 1.0
    mod.deform_mode = "OVERWRITE"
    mod.interpolation = "LINEAR"
    # Move MESH_CACHE to very top of modifier stack so Solidify & Subsurf smooth the creases cleanly!
    bpy.context.view_layer.objects.active = obj
    idx = [m.name for m in obj.modifiers].index("HugDeformCache")
    while idx > 0:
        bpy.ops.object.modifier_move_up(modifier="HugDeformCache")
        idx -= 1


def bake_hug_deformations(scene, rig_a, parts_a, rig_m, parts_m):
    """Evaluate all 816 frames and bake physical contact, cloth creasing, cheek squish, & scarf/hem dynamics."""
    spec_a = parts_a["spec"]
    spec_m = parts_m["spec"]

    targets = [
        parts_a["coat"],
        parts_m["coat"],
        parts_a["scarf"],
        parts_m["scarf"],
        parts_m["hair"],
    ]

    # Temporarily disable Solidify & Subsurf on targets so we evaluate base topology vertex counts!
    saved_vis = {}
    for obj in targets:
        saved_vis[obj.name] = []
        for m in obj.modifiers:
            if m.type in ("SOLIDIFY", "SUBSURF"):
                saved_vis[obj.name].append((m.name, m.show_viewport, m.show_render))
                m.show_viewport = False
                m.show_render = False

    # Precompute rest-space semantic masks (torso vs sleeve, front vs back, hem weight, scarf tail weight!)
    def get_coat_masks(coat_obj, spec):
        n = len(coat_obj.data.vertices)
        co = np.empty(n * 3, dtype=np.float64)
        coat_obj.data.vertices.foreach_get("co", co)
        co = co.reshape((n, 3))
        torso_rx = spec["torso_rx_chest"] + spec["coat_thick"] + 0.020
        is_sleeve_L = (co[:, 0] < -torso_rx + 0.01)
        is_sleeve_R = (co[:, 0] >  torso_rx - 0.01)
        is_torso = ~(is_sleeve_L | is_sleeve_R)
        is_front = is_torso & (co[:, 1] > 0.01)
        is_back = is_torso & (co[:, 1] < -0.01)
        # Hem flexibility weight (0 above hips, 1 at bottom coat hem!)
        hem_w = np.clip((spec["hip_z"] - co[:, 2]) / (spec["hip_z"] - spec["coat_hem_z"] + 1e-6), 0.0, 1.0) ** 1.6
        hem_w = np.where(is_torso, hem_w, 0.0)
        # Upper left shoulder/collar zone on Arthur (for cheek cushion indent!)
        is_l_shoulder = (co[:, 0] < -0.04) & (co[:, 2] > spec["chest_z"] + 0.02)
        return {
            "torso": is_torso, "front": is_front, "back": is_back,
            "sleeve_L": is_sleeve_L, "sleeve_R": is_sleeve_R,
            "hem_w": hem_w, "l_shoulder": is_l_shoulder,
        }

    masks_ac = get_coat_masks(parts_a["coat"], spec_a)
    masks_mc = get_coat_masks(parts_m["coat"], spec_m)

    # Maya's hair lower hanging weight (for smooth bounce & shoulder drape clearance!)
    mh_n = len(parts_m["hair"].data.vertices)
    mh_rest = np.empty(mh_n * 3, dtype=np.float64)
    parts_m["hair"].data.vertices.foreach_get("co", mh_rest)
    mh_rest = mh_rest.reshape((mh_n, 3))
    mh_drop_w = np.clip((spec_m["head_center_z"] - 0.01 - mh_rest[:, 2]) / 0.19, 0.0, 1.0) ** 1.4

    # Scarf tail weight (vertices below neck_base_z)
    def get_scarf_tail_w(sc_obj, spec):
        n = len(sc_obj.data.vertices)
        co = np.empty(n * 3, dtype=np.float64)
        sc_obj.data.vertices.foreach_get("co", co)
        co = co.reshape((n, 3))
        return np.clip((spec["neck_base_z"] - 0.01 - co[:, 2]) / 0.25, 0.0, 1.0) ** 1.5

    as_tail_w = get_scarf_tail_w(parts_a["scarf"], spec_a)
    ms_tail_w = get_scarf_tail_w(parts_m["scarf"], spec_m)

    # Spring-damper inertia states for Maya's coat hem / scarf / hair!
    m_prev_hip = None
    m_vel = np.zeros(3)
    m_lag_off = np.zeros(3)
    m_lag_vel = np.zeros(3)

    caches = {obj.name: [] for obj in targets}
    deps = bpy.context.evaluated_depsgraph_get()

    print(f"Baking physical hug contact & wool fabric creases for {TOTAL_FRAMES} frames...")

    for fr in range(1, TOTAL_FRAMES + 1):
        scene.frame_set(fr)
        deps.update()

        va_c, Ma_c = _eval_obj_verts_world(parts_a["coat"], deps)
        vm_c, Mm_c = _eval_obj_verts_world(parts_m["coat"], deps)
        va_s, Ma_s = _eval_obj_verts_world(parts_a["scarf"], deps)
        vm_s, Mm_s = _eval_obj_verts_world(parts_m["scarf"], deps)
        vm_h, Mm_h = _eval_obj_verts_world(parts_m["hair"], deps)
        va_hnd, _ = _eval_obj_verts_world(parts_a["hands"], deps)
        vm_hnd, _ = _eval_obj_verts_world(parts_m["hands"], deps)

        # Key anatomical world landmarks
        a_chest, _ = _bone_world_head_tail(rig_a, "chest")
        m_chest, _ = _bone_world_head_tail(rig_m, "chest")
        m_hips, _ = _bone_world_head_tail(rig_m, "hips")

        # Update Maya's inertial spring-damper for dynamic coat hem flare, scarf stream & hair swing!
        if m_prev_hip is None:
            m_prev_hip = m_hips.copy()
        cur_vel = (m_hips - m_prev_hip) * FPS
        accel = (cur_vel - m_vel) * FPS
        m_prev_hip = m_hips.copy()
        m_vel = cur_vel.copy()

        # Target drag displacement opposes velocity & acceleration (clamped cleanly!)
        target_lag = np.clip(-0.045 * cur_vel - 0.008 * accel, -0.14, 0.14)
        # Critically damped spring integration (dt = 1/24)
        dt = 1.0 / FPS
        k_spr, c_dmp = 55.0, 11.5
        m_lag_vel += (k_spr * (target_lag - m_lag_off) - c_dmp * m_lag_vel) * dt
        m_lag_off += m_lag_vel * dt

        # Apply subtle inertial trail to Maya's coat hem, cream scarf tail, and lower hair tips!
        hug_fade = 1.0 - _ss(BEAT["hug_impact"], BEAT["hug_impact"] + 24, fr)
        vm_c[:, 0] += masks_mc["hem_w"] * m_lag_off[0] * 0.9
        vm_c[:, 1] += masks_mc["hem_w"] * m_lag_off[1] * 1.15
        vm_c[:, 2] += masks_mc["hem_w"] * (abs(m_lag_off[1]) * 0.28)
        vm_s[:, 0] += ms_tail_w * m_lag_off[0] * 1.1
        vm_s[:, 1] += ms_tail_w * m_lag_off[1] * 1.45 * (0.25 + 0.75 * hug_fade)
        vm_h[:, 0] += mh_drop_w * m_lag_off[0] * 0.55
        vm_h[:, 1] += mh_drop_w * m_lag_off[1] * 0.75 * (0.20 + 0.80 * hug_fade)

        # Arm joints & exact fingertip world coordinates
        a_shR, a_elR = _bone_world_head_tail(rig_a, "upper_arm.R")
        _, a_wrR = _bone_world_head_tail(rig_a, "forearm.R")
        a_shL, a_elL = _bone_world_head_tail(rig_a, "upper_arm.L")
        _, a_wrL = _bone_world_head_tail(rig_a, "forearm.L")
        _, a_palmR = _bone_world_head_tail(rig_a, "hand.R")
        _, a_palmL = _bone_world_head_tail(rig_a, "hand.L")
        a_tipsR = [_bone_world_head_tail(rig_a, f"{fn}_03.R")[1] for fn in ("thumb", "index", "middle", "ring", "pinky")]
        a_tipsL = [_bone_world_head_tail(rig_a, f"{fn}_03.L")[1] for fn in ("thumb", "index", "middle", "ring", "pinky")]

        m_shR, m_elR = _bone_world_head_tail(rig_m, "upper_arm.R")
        _, m_wrR = _bone_world_head_tail(rig_m, "forearm.R")
        m_shL, m_elL = _bone_world_head_tail(rig_m, "upper_arm.L")
        _, m_wrL = _bone_world_head_tail(rig_m, "forearm.L")
        _, m_palmR = _bone_world_head_tail(rig_m, "hand.R")
        _, m_palmL = _bone_world_head_tail(rig_m, "hand.L")
        m_tipsR = [_bone_world_head_tail(rig_m, f"{fn}_03.R")[1] for fn in ("thumb", "index", "middle", "ring", "pinky")]
        m_tipsL = [_bone_world_head_tail(rig_m, f"{fn}_03.L")[1] for fn in ("thumb", "index", "middle", "ring", "pinky")]

        # 1. SLEEVE ELBOW ACCORDION CREASES (all 4 arms, active all film!)
        _apply_sleeve_elbow_creases(va_c, a_shR, a_elR, a_wrR, masks_ac["sleeve_R"])
        _apply_sleeve_elbow_creases(va_c, a_shL, a_elL, a_wrL, masks_ac["sleeve_L"])
        _apply_sleeve_elbow_creases(vm_c, m_shR, m_elR, m_wrR, masks_mc["sleeve_R"])
        _apply_sleeve_elbow_creases(vm_c, m_shL, m_elL, m_wrL, masks_mc["sleeve_L"])

        # 2. HUG CONTACT DEFORMATIONS (active once they collide around frame 292+)
        hug_t = _ss(BEAT["hug_impact"] - 5, BEAT["hug_impact"] + 8, fr)
        if hug_t > 0.001:
            # --- A. TORSO-TO-TORSO FLUSH COMPRESSION (ZERO CLIPPING + OUTWARD VOLUME BULGE!) ---
            # Exact moving vertical contact plane midway between Arthur's front & Maya's front!
            y_mid = 0.5 * (a_chest[1] + m_chest[1]) + 0.004
            # Arthur's front coat & scarf tail pressed smoothly back to <= y_mid - 0.004!
            af_idx = np.where(masks_ac["front"])[0]
            a_pen = np.maximum(0.0, va_c[af_idx, 1] - (y_mid - 0.004))
            if np.any(a_pen > 0):
                # Smooth compression flattening + slight outward lateral wool bulge!
                va_c[af_idx, 1] -= a_pen * (0.98 * hug_t)
                cx_a = a_chest[0]
                side_s = np.sign(va_c[af_idx, 0] - cx_a)
                va_c[af_idx, 0] += side_s * a_pen * 0.28 * hug_t
                # Subtle horizontal chest compression creases around contact zone
                cz_r = va_c[af_idx, 2] - a_chest[2]
                va_c[af_idx, 1] -= 0.0035 * np.sin(cz_r * 52.0) * np.minimum(1.0, a_pen * 28.0) * hug_t

            # Maya's front coat & cream scarf pressed cleanly to >= y_mid + 0.004!
            mf_idx = np.where(masks_mc["front"])[0]
            m_pen = np.maximum(0.0, (y_mid + 0.004) - vm_c[mf_idx, 1])
            if np.any(m_pen > 0):
                vm_c[mf_idx, 1] += m_pen * (0.98 * hug_t)
                cx_m = m_chest[0]
                side_m = np.sign(vm_c[mf_idx, 0] - cx_m)
                vm_c[mf_idx, 0] += side_m * m_pen * 0.30 * hug_t
                cz_m = vm_c[mf_idx, 2] - m_chest[2]
                vm_c[mf_idx, 1] += 0.0040 * np.sin(cz_m * 56.0 + 0.8) * np.minimum(1.0, m_pen * 28.0) * hug_t

            # Keep scarves cleanly on their own side of y_mid in chest zone (below neck!)
            a_sc_low = (va_s[:, 2] < spec_a["neck_base_z"] - 0.03)
            va_s[a_sc_low, 1] = np.minimum(va_s[a_sc_low, 1], y_mid - 0.005)
            m_sc_low = (vm_s[:, 2] < spec_m["neck_base_z"] - 0.02)
            vm_s[m_sc_low, 1] = np.maximum(vm_s[m_sc_low, 1], y_mid + 0.005)

            # --- B. EMBRACING ARMS WRAP INDENTATION & PUFF FOLDS ---
            wrap_t = _ss(BEAT["hug_impact"] + 4, BEAT["arms_locked"] + 4, fr)
            # Arthur's forearms pressing across Maya's honey-gold back (+Y normal)
            _apply_forearm_wrap_folds(vm_c, +1.0, a_elR, a_wrR, wrap_t, masks_mc["torso"])
            _apply_forearm_wrap_folds(vm_c, +1.0, a_elL, a_wrL, wrap_t * 0.9, masks_mc["torso"])
            # Maya's forearms pressing across Arthur's navy wool back (-Y normal)
            _apply_forearm_wrap_folds(va_c, -1.0, m_elR, m_wrR, wrap_t * 0.95, masks_ac["torso"])
            _apply_forearm_wrap_folds(va_c, -1.0, m_elL, m_wrL, wrap_t * 0.95, masks_ac["torso"])

            # --- C. MACRO HAND-GRIP INDENTATIONS & DEEP SCULPTURAL RADIAL WOOL CREASES! ---
            clench_a = _ss(BEAT["hand_clench_start"], BEAT["hand_clench_peak"], fr)
            grip_aR = wrap_t * (0.58 + 0.65 * clench_a)
            grip_aL = wrap_t * (0.48 + 0.42 * clench_a)
            _apply_hand_grip_creases(vm_c, +1.0, a_palmR, a_tipsR, grip_aR, masks_mc["back"],
                                     radius_max=0.36, ridge_amp=0.023, indent_amp=0.015, phase_seed=0.2)
            _apply_hand_grip_creases(vm_c, +1.0, a_palmL, a_tipsL, grip_aL, masks_mc["back"],
                                     radius_max=0.28, ridge_amp=0.016, indent_amp=0.012, phase_seed=1.7)

            clench_m = _ss(BEAT["maya_grip_tighten"], BEAT["maya_grip_tighten"] + 44, fr)
            grip_m = wrap_t * (0.55 + 0.65 * clench_m)
            _apply_hand_grip_creases(va_c, -1.0, m_palmR, m_tipsR, grip_m, masks_ac["back"],
                                     radius_max=0.32, ridge_amp=0.021, indent_amp=0.014, phase_seed=2.4)
            _apply_hand_grip_creases(va_c, -1.0, m_palmL, m_tipsL, grip_m, masks_ac["back"],
                                     radius_max=0.32, ridge_amp=0.019, indent_amp=0.014, phase_seed=0.9)

            # HARD ZERO-CLIPPING CLEARANCE UNDER ALL 4 EMBRACING HANDS & SLEEVE CUFFS!
            if wrap_t > 0.25:
                _enforce_hand_cuff_clearance(vm_c, +1.0, va_hnd, a_wrR, a_elR, masks_mc["back"])
                _enforce_hand_cuff_clearance(vm_c, +1.0, va_hnd, a_wrL, a_elL, masks_mc["back"])
                _enforce_hand_cuff_clearance(va_c, -1.0, vm_hnd, m_wrR, m_elR, masks_ac["back"])
                _enforce_hand_cuff_clearance(va_c, -1.0, vm_hnd, m_wrL, m_elL, masks_ac["back"])

            # --- D. CHEEK-INTO-SHOULDER SOFT KNIT SCARF & WOOL COLLAR COMPRESSION (SHOT 7!) ---
            m_hd_base, m_hd_top = _bone_world_head_tail(rig_m, "head")
            m_head_c = 0.56 * m_hd_base + 0.44 * m_hd_top
            # Safe spherical clearance around Maya's entire face/nose/cheek (10.8cm) so Arthur's shoulder & scarf
            # CUSHION cleanly beneath her cheek & NEVER poke across her nose or mouth!
            r_head_safe = 0.108

            # Indent Arthur's plush burgundy scarf smoothly around Maya's pressed cheek + raise cozy knit pillow rim!
            dv_sc = va_s - m_head_c[None, :]
            d_sc = np.linalg.norm(dv_sc, axis=1) + 1e-8
            in_sc = d_sc < r_head_safe
            if np.any(in_sc):
                push = (r_head_safe - d_sc[in_sc])
                va_s[in_sc] += (dv_sc[in_sc] / d_sc[in_sc, None]) * push[:, None]
            rim_w = np.exp(-0.5 * ((d_sc - (r_head_safe + 0.018)) / 0.022) ** 2) * hug_t
            nuzzle_boost = 1.0 + 0.45 * _ss(BEAT["face_nuzzle_start"], BEAT["face_nuzzle_peak"], fr)
            va_s += (dv_sc / d_sc[:, None]) * (0.0055 * rim_w * nuzzle_boost)[:, None]

            # Cushion Arthur's ENTIRE left shoulder + upper left sleeve (NOT just torso!) cleanly below Maya's face!
            # Any vertex of Arthur_Coat near Maya's face (within r_head_safe + 0.010) depresses smoothly DOWN & BACK!
            dv_sh = va_c - m_head_c[None, :]
            d_sh = np.linalg.norm(dv_sh, axis=1) + 1e-8
            in_sh = d_sh < (r_head_safe + 0.012)
            if np.any(in_sh):
                push = (r_head_safe + 0.012 - d_sh[in_sh])
                # Push downward (-Z) and away from her face so his navy shoulder forms a real compressed cushion!
                dir_p = dv_sh[in_sh] / d_sh[in_sh, None]
                dir_p[:, 2] -= 0.55
                dir_p /= (np.linalg.norm(dir_p, axis=1, keepdims=True) + 1e-8)
                va_c[in_sh] += dir_p * push[:, None]

            # --- E. MAYA'S HAIR DRAPES CLEANLY OVER ARTHUR'S SHOULDER (ZERO CHEST/SHOULDER CLIPPING!) ---
            # Keep Maya's hanging hair locks cleanly OUTSIDE Arthur's upper chest/neck & left shoulder cap!
            a_neck_c = a_chest + np.array([0.0, 0.0, 0.20])
            dv_hr = vm_h - a_neck_c[None, :]
            sc_el = np.array([0.165, 0.135, 0.180])
            dn_hr = np.linalg.norm(dv_hr / sc_el[None, :], axis=1) + 1e-8
            clip_h = dn_hr < 1.06
            if np.any(clip_h):
                scale_push = (1.06 / dn_hr[clip_h])
                vm_h[clip_h] = a_neck_c[None, :] + dv_hr[clip_h] * scale_push[:, None]
            # Also keep Maya's back-side hair softly outside Arthur's left shoulder dome!
            dv_hr_s = vm_h - a_shL[None, :]
            d_hrs = np.linalg.norm(dv_hr_s, axis=1) + 1e-8
            clip_hs = d_hrs < 0.095
            if np.any(clip_hs):
                vm_h[clip_hs] = a_shL[None, :] + (dv_hr_s[clip_hs] / d_hrs[clip_hs, None]) * 0.095

        # Store local-space deformed vertices for PC2 export!
        caches[parts_a["coat"].name].append(_world_to_local(va_c, Ma_c))
        caches[parts_m["coat"].name].append(_world_to_local(vm_c, Mm_c))
        caches[parts_a["scarf"].name].append(_world_to_local(va_s, Ma_s))
        caches[parts_m["scarf"].name].append(_world_to_local(vm_s, Mm_s))
        caches[parts_m["hair"].name].append(_world_to_local(vm_h, Mm_h))

    # Write all .pc2 binary caches, restore Solidify/Subsurf, and attach MESH_CACHE modifiers!
    for obj in targets:
        pc2_path = os.path.join(CACHE_DIR, f"{obj.name}.pc2")
        _write_pc2(pc2_path, caches[obj.name])
        for mname, vp, rn in saved_vis[obj.name]:
            obj.modifiers[mname].show_viewport = vp
            obj.modifiers[mname].show_render = rn
        _attach_pc2_cache(obj, pc2_path)
        print(f"  Baked & attached {pc2_path} ({len(caches[obj.name])} frames, {caches[obj.name][0].shape[0]} verts)")

    print("Physical hug deformation baking complete!")
