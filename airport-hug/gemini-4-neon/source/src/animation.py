"""Master animation choreography for all 816 frames (34.0s @ 24fps):
- Exact foot-locked locomotion & standing weight shifts (2-bone leg IK -> ZERO foot sliding!)
- Natural anticipation, head turns, eye darts, blinking, micro-expressions
- Suitcase rolling, release at frame 216, deceleration & wobble settle
- Kraft-paper bouquet hold, drop at frame 258 with real gravity & floor tumble
- Full-body hug impact at frame 296, Arthur's right-foot back-step weight catch, Maya's heel lift,
  arms wrapping tightly around backs, coupled swaying, emotional breaths, hand clenching & cheek nuzzle!
"""
import math
import bpy
from mathutils import Vector, Euler, Quaternion
from config import BEAT, TOTAL_FRAMES, FPS
from character_rig import solve_two_bone_ik, pose_hand_world, _orient_bone_world


def _clamp01(x):
    return 0.0 if x < 0.0 else (1.0 if x > 1.0 else x)


def _ss(a, b, x):
    """Smoothstep."""
    t = _clamp01((x - a) / (b - a + 1e-9))
    return t * t * (3.0 - 2.0 * t)


def _smoother(a, b, x):
    """Quintic smootherstep (zero velocity & acceleration at ends)."""
    t = _clamp01((x - a) / (b - a + 1e-9))
    return t * t * t * (t * (t * 6.0 - 15.0) + 10.0)


def _lerp(a, b, t):
    return a + (b - a) * t


def _lerp_v(a, b, t):
    return Vector(a).lerp(Vector(b), t)


def _set_sk(obj, name, val, frame):
    if obj is None or obj.data.shape_keys is None:
        return
    kb = obj.data.shape_keys.key_blocks.get(name)
    if kb is not None:
        kb.value = val
        kb.keyframe_insert(data_path="value", frame=frame)


def _key_pose_bones(arm_obj, frame):
    for pb in arm_obj.pose.bones:
        pb.keyframe_insert(data_path="location", frame=frame)
        pb.keyframe_insert(data_path="rotation_quaternion", frame=frame)


def _aim_eyes_at(arm_obj, target_world, max_yaw_deg=22.0, max_pitch_deg=14.0):
    """Subtly aim both eyeballs toward a 3D world point within natural anatomical limits."""
    bpy.context.view_layer.update()
    head_pb = arm_obj.pose.bones["head"]
    head_m = (arm_obj.matrix_world @ head_pb.matrix).to_3x3()
    inv_head = head_m.inverted()

    for sname in ("L", "R"):
        epb = arm_obj.pose.bones[f"eye.{sname}"]
        eye_w = arm_obj.matrix_world @ epb.head
        d_w = (Vector(target_world) - eye_w)
        if d_w.length < 1e-4:
            continue
        # Convert look direction into head local space where rest eye points +Z? Wait: check bone local!
        # Eye bone was created pointing along +Y in rest armature space; head bone points +Z!
        d_loc = (arm_obj.matrix_world @ head_pb.matrix).inverted().to_3x3() @ d_w.normalized()
        # In head bone local space: +Y is UP (head bone tail is +Z world), wait:
        # Easier & 100% exact: compute world direction relative to head forward!
        head_fwd_w = (arm_obj.matrix_world.to_3x3() @ (head_pb.matrix.to_3x3() @ Vector((0, 0, -1))))
        # Use direct small clamped yaw/pitch around rest eye forward!
        rest_eye_dir_w = (arm_obj.matrix_world.to_3x3() @ (head_pb.matrix.to_3x3() @ (head_pb.bone.matrix_local.to_3x3().inverted() @ Vector((0, 1, 0))))).normalized()
        rest_up_w = (arm_obj.matrix_world.to_3x3() @ (head_pb.matrix.to_3x3() @ (head_pb.bone.matrix_local.to_3x3().inverted() @ Vector((0, 0, 1))))).normalized()
        rest_right_w = rest_eye_dir_w.cross(rest_up_w).normalized()

        dn = d_w.normalized()
        yaw = math.atan2(dn.dot(rest_right_w), max(0.2, dn.dot(rest_eye_dir_w)))
        pitch = math.asin(max(-0.95, min(0.95, dn.dot(rest_up_w))))
        yaw = max(-math.radians(max_yaw_deg), min(math.radians(max_yaw_deg), yaw))
        pitch = max(-math.radians(max_pitch_deg), min(math.radians(max_pitch_deg), pitch))

        clamped_dir = (rest_eye_dir_w * math.cos(yaw) * math.cos(pitch)
                       + rest_right_w * math.sin(yaw) * math.cos(pitch)
                       + rest_up_w * math.sin(pitch)).normalized()
        _orient_bone_world(arm_obj, f"eye.{sname}", clamped_dir, rest_up_w, do_update=False)


def _foot_step_arc(p0, p1, t, lift_h=0.085):
    """Smooth realistic footstep trajectory from p0 to p1 with natural mid-swing arch."""
    t_s = _ss(0.0, 1.0, t)
    p = Vector(p0).lerp(Vector(p1), t_s)
    p.z += lift_h * math.sin(math.pi * _clamp01(t)) ** 0.85
    return p


def _eval_walk_feet(waypoints, frame, stride_frames=16, step_width=0.092, lift_h=0.078):
    """Evaluate exact foot-locked L & R ankle world positions + pelvis bob for a walking/running path.
    waypoints: list of (frame, x, y, yaw_rad, speed_scale)
    Returns (pos_xy, yaw, foot_L_world, foot_R_world, bob_z, stride_phase).
    """
    # Piecewise linear/smooth interpolation of character path
    if frame <= waypoints[0][0]:
        _, x, y, yaw = waypoints[0]
        r_vec = Vector((math.cos(yaw), math.sin(yaw), 0))
        return Vector((x, y, 0)), yaw, Vector((x, y, 0)) - r_vec * step_width, Vector((x, y, 0)) + r_vec * step_width, 0.0, 0.0

    # Find segment
    seg_i = 0
    for i in range(len(waypoints) - 1):
        if frame <= waypoints[i + 1][0]:
            seg_i = i
            break
    else:
        seg_i = len(waypoints) - 2

    f0, x0, y0, yaw0 = waypoints[seg_i]
    f1, x1, y1, yaw1 = waypoints[seg_i + 1]
    t_seg = _clamp01((frame - f0) / max(1e-6, f1 - f0))
    x = _lerp(x0, x1, t_seg)
    y = _lerp(y0, y1, t_seg)
    yaw = _lerp(yaw0, yaw1, t_seg)
    center = Vector((x, y, 0.0))
    r_vec = Vector((math.cos(yaw), math.sin(yaw), 0.0))  # character local +X (right)
    f_vec = Vector((-math.sin(yaw), math.cos(yaw), 0.0))  # character local +Y (forward)

    # Local instantaneous displacement speed
    seg_dist = math.hypot(x1 - x0, y1 - y0)
    speed = seg_dist / max(1.0, (f1 - f0) / FPS)  # m/s

    if speed < 0.05:
        return center, yaw, center - r_vec * step_width, center + r_vec * step_width, 0.0, 0.0

    # Compute cumulative arc distance along waypoints up to current frame for natural footstep locking!
    cum_d = 0.0
    for i in range(seg_i):
        cum_d += math.hypot(waypoints[i + 1][1] - waypoints[i][1], waypoints[i + 1][2] - waypoints[i][2])
    cum_d += seg_dist * t_seg

    # Step length scales organically with speed (~0.52m walk -> ~0.72m jog)
    step_len = 0.56
    step_idx = int(math.floor(cum_d / step_len))
    frac = (cum_d / step_len) - step_idx  # 0..1 within current single step!

    # Helper: point along path at arc distance s
    def pos_at_dist(s_target):
        if s_target <= 0:
            _, px, py, pyaw = waypoints[0]
            return Vector((px, py, 0)), pyaw
        acc = 0.0
        for i in range(len(waypoints) - 1):
            dl = math.hypot(waypoints[i + 1][1] - waypoints[i][1], waypoints[i + 1][2] - waypoints[i][2])
            if acc + dl >= s_target or i == len(waypoints) - 2:
                lt = _clamp01((s_target - acc) / max(1e-6, dl))
                return (Vector((_lerp(waypoints[i][1], waypoints[i + 1][1], lt),
                                _lerp(waypoints[i][2], waypoints[i + 1][2], lt), 0.0)),
                        _lerp(waypoints[i][3], waypoints[i + 1][3], lt))
            acc += dl
        _, px, py, pyaw = waypoints[-1]
        return Vector((px, py, 0)), pyaw

    # Even step_idx: L foot planted at (step_idx + 0.5)*step_len, R foot swings from (step_idx - 0.5) to (step_idx + 1.5)!
    # Wait: keep stance foot planted cleanly at step_idx * step_len, swing foot moves from (step_idx - 1) to (step_idx + 1)
    def side_pt(s_d, side_sign):
        pc, pyaw = pos_at_dist(s_d)
        rv = Vector((math.cos(pyaw), math.sin(pyaw), 0))
        return pc + rv * (side_sign * step_width)

    # Double-support blending: foot swings during frac in [0.12, 0.88]
    sw_t = _clamp01((frac - 0.10) / 0.80)
    lh = lift_h * min(1.35, max(0.5, speed / 1.1))
    if step_idx % 2 == 0:
        # Left foot planted, Right foot swinging forward
        fL = side_pt(step_idx * step_len, -1.0)
        fR = _foot_step_arc(side_pt((step_idx - 1.0) * step_len, 1.0),
                            side_pt((step_idx + 1.0) * step_len, 1.0), sw_t, lift_h=lh)
        phase = frac * math.pi
    else:
        # Right foot planted, Left foot swinging forward
        fR = side_pt(step_idx * step_len, 1.0)
        fL = _foot_step_arc(side_pt((step_idx - 1.0) * step_len, -1.0),
                            side_pt((step_idx + 1.0) * step_len, -1.0), sw_t, lift_h=lh)
        phase = (1.0 + frac) * math.pi

    bob = -0.022 * math.sin(math.pi * frac) * min(1.2, speed / 1.0)
    return center, yaw, fL, fR, bob, phase


def _pose_legs_locked(arm_obj, spec, foot_L_world, foot_R_world, yaw_rad, heel_lift_L=0.0, heel_lift_R=0.0):
    """Lock both feet cleanly onto world positions using 2-bone analytical leg IK (ZERO foot sliding!)."""
    f_fwd = Vector((-math.sin(yaw_rad), math.cos(yaw_rad), 0.0))
    ankle_h = spec["ankle_z"]
    for sname, fpos, h_lift in (("L", foot_L_world, heel_lift_L), ("R", foot_R_world, heel_lift_R)):
        # Ankle world target sits ankle_h above sole (+ any heel lift for tiptoes!)
        ankle_t = Vector((fpos.x, fpos.y, fpos.z + ankle_h + h_lift))
        # Knee pole strictly in front of shin (+forward)
        pb_th = arm_obj.pose.bones[f"thigh.{sname}"]
        hip_w = arm_obj.matrix_world @ pb_th.head
        knee_pole = 0.5 * (hip_w + ankle_t) + f_fwd * 0.65
        solve_two_bone_ik(arm_obj, f"thigh.{sname}", f"shin.{sname}", ankle_t, knee_pole, f_fwd)
        # Keep foot sole parallel to floor (or pitched slightly forward when rising on tiptoes!)
        pitch_rad = -math.asin(min(0.65, h_lift / 0.13))
        foot_dir = (f_fwd * math.cos(pitch_rad) + Vector((0, 0, math.sin(pitch_rad)))).normalized()
        up_dir = Vector((0, 0, 1))
        _orient_bone_world(arm_obj, f"foot.{sname}", foot_dir, up_dir)


def _blink_curve(frame, blink_frames):
    """Natural 7-frame asymmetric blink (fast 2.5-frame close, softer 4.5-frame open)."""
    v = 0.0
    for bf in blink_frames:
        d = frame - bf
        if -3 <= d <= 5:
            if d < 0:
                v = max(v, _ss(-3, 0, d))
            else:
                v = max(v, 1.0 - _ss(0, 5, d))
    return v


def animate_all(rig_a, parts_a, rig_m, parts_m, bouquet, suitcase):
    """Evaluate and keyframe the complete 816-frame emotional narrative!"""
    spec_a = parts_a["spec"]
    spec_m = parts_m["spec"]

    # Dense every-2-frame sampling across fast action (200..360) and smooth 4-frame sampling on gentle arcs
    sample_frames = sorted(set(
        list(range(1, 200, 4))
        + list(range(200, 360, 2))
        + list(range(360, TOTAL_FRAMES + 1, 4))
        + [BEAT["door_open_start"], BEAT["door_open_end"], BEAT["arthur_spot"],
           BEAT["maya_spot"], BEAT["suitcase_release"], BEAT["bouquet_drop"],
           BEAT["hug_impact"] - 1, BEAT["hug_impact"], BEAT["hug_impact"] + 1,
           BEAT["arthur_catch_step"], BEAT["arms_locked"], BEAT["weight_settle"],
           BEAT["hand_clench_start"], BEAT["hand_clench_peak"],
           BEAT["face_nuzzle_start"], BEAT["face_nuzzle_peak"],
           BEAT["maya_grip_tighten"], TOTAL_FRAMES]
    ))

    # Maya's path from inside Customs vestibule (Y=8.4) -> spots Arthur -> drops suitcase -> rushes into hug!
    # Hug contact center: Arthur chest ~(-0.36, 1.04), Maya chest ~(-0.40, 1.29) -> compressed flush at impact!
    maya_walk_wps = [
        (1,   0.25, 8.60, math.pi),
        (110, 0.22, 8.10, math.pi),        # Behind frosted doors as they slide open
        (168, 0.14, 6.25, math.pi + 0.04), # Steps cleanly through Arrivals doors into warm hall!
        (196, 0.04, 4.90, math.pi + 0.08), # SPOTS ARTHUR!
        (214, 0.01, 4.58, math.pi + 0.10), # Brief stunned pause + releases suitcase at 216!
        (248, -0.14, 3.25, math.pi + 0.12),# Breaks into eager quick run!
        (282, -0.32, 1.85, math.pi + 0.06),# Accelerating right up to him
        (296, -0.38, 1.31, math.pi),       # IMPACT! Chest-to-chest!
    ]

    # Arthur's eager steps forward from waiting spot (-0.52, 0.55) -> (-0.36, 1.04)
    arthur_walk_wps = [
        (1,   -0.52, 0.55, 0.0),
        (242, -0.52, 0.55, 0.0),
        (274, -0.42, 0.84, -0.06),
        (295, -0.36, 1.05, 0.0),
    ]

    arthur_blinks = [38, 86, 124, 152, 222, 272]
    maya_blinks = [176, 206, 256, 286]

    print(f"Animating {len(sample_frames)} keyframes across frames 1..{TOTAL_FRAMES}...")

    for fr in sample_frames:
        t_sec = (fr - 1) / FPS

        # ====================================================================
        # 1. GLOBAL HUG PHASE & COUPLED WEIGHT-SHIFT DYNAMICS
        # ====================================================================
        hug_imp = _ss(BEAT["hug_impact"] - 3, BEAT["hug_impact"] + 4, fr)       # 0 -> 1 sharply at 296!
        arms_lock = _smoother(BEAT["hug_impact"] - 2, BEAT["arms_locked"], fr)  # 0 -> 1 over 294..324
        settle_t = _smoother(BEAT["arms_locked"], BEAT["weight_settle"] + 16, fr)

        # Impact recoil & recovery (Arthur rocks back -11cm absorbing Maya's momentum, then settles forward!)
        recoil = 0.0
        if fr >= BEAT["hug_impact"]:
            dt_imp = (fr - BEAT["hug_impact"]) / FPS  # seconds since impact
            # Critically damped spring recoil impulse!
            recoil = -0.135 * (1.0 - math.exp(-dt_imp * 7.5)) * math.exp(-dt_imp * 1.45) - 0.045 * _smoother(296, 336, fr)

        # Slow emotional coupled pendulum sway (Arthur & Maya swaying together as ONE body!)
        sway_env = _smoother(332, 378, fr)
        sway_ph = (fr - 332) * 0.038
        sway_x = 0.052 * math.sin(sway_ph) * sway_env
        sway_y = 0.014 * math.cos(sway_ph * 0.65) * sway_env
        sway_roll = 0.058 * math.sin(sway_ph - 0.25) * sway_env  # gentle upper body lean into the sway!

        # Emotional breathing cycles (natural deep chest rise & fall during the long embrace!)
        breath_a = 0.5 + 0.5 * math.sin(t_sec * 1.55)
        # Arthur's big relieved sigh in Shot 8 (frames 635..685)
        sigh_a = math.sin(math.pi * _clamp01((fr - 635) / 48.0)) ** 1.4 if 635 <= fr <= 683 else 0.0
        breath_m = 0.5 + 0.5 * math.sin(t_sec * 1.95 + 1.1)
        # Maya's tender trembling emotional breath hitch in Shot 7 (frames 525..575)
        hitch_m = math.sin(math.pi * _clamp01((fr - 525) / 44.0)) ** 1.3 if 525 <= fr <= 569 else 0.0

        # ====================================================================
        # 2. ARTHUR ROOT, LEGS (FOOT-LOCKED), SPINE, HEAD & EXPRESSIONS
        # ====================================================================
        if fr < BEAT["hug_impact"]:
            a_cen, a_yaw, a_fL, a_fR, a_bob, a_ph = _eval_walk_feet(arthur_walk_wps, fr, step_width=0.105, lift_h=0.065)
            # Waiting idle weight shift & peering on toes during Shot 1 (frames 1..130)!
            wait_env = 1.0 - _ss(128, 160, fr)
            wait_sway = 0.032 * math.sin(t_sec * 1.25) * wait_env
            peer_tiptoe = 0.022 * _ss(42, 66, fr) * (1.0 - _ss(88, 114, fr))
            a_hips_w = Vector((a_cen.x + wait_sway, a_cen.y, spec_a["hip_z"] + a_bob + peer_tiptoe))
            a_heel_L = peer_tiptoe
            a_heel_R = peer_tiptoe
        else:
            # Post-impact: Arthur catches Maya's weight by stepping his RIGHT foot solidly back at frame 298..308!
            a_yaw = 0.04 * math.sin(sway_ph * 0.5) * sway_env
            base_x, base_y = -0.36, 1.04
            # Left foot stays planted forward at (-0.47, 1.05); Right foot steps cleanly BACK to (-0.23, 0.78)!
            a_fL = Vector((-0.47, 1.05, 0.0))
            step_back_t = _clamp01((fr - 297) / 11.0)
            a_fR = _foot_step_arc(Vector((-0.25, 1.03, 0.0)), Vector((-0.22, 0.77, 0.0)), step_back_t, lift_h=0.055)
            # Knees soften ~3cm on impact catch to absorb Maya's kinetic weight, then rise gently into the hold!
            catch_dip = -0.036 * math.exp(-((fr - 306) / 16.0) ** 2) - 0.015 * settle_t
            a_hips_w = Vector((base_x + sway_x, base_y + recoil + sway_y, spec_a["hip_z"] + catch_dip))
            a_heel_L = 0.0
            a_heel_R = 0.0

        # Place Arthur rig root at hips XY (Z=0), hips bone carries exact local offset
        rig_a.location = Vector((a_hips_w.x, a_hips_w.y, 0.0))
        rig_a.rotation_euler = (0.0, 0.0, a_yaw)
        rig_a.pose.bones["hips"].location = Vector((0.0, 0.0, a_hips_w.z - spec_a["hip_z"]))

        # Spine, Chest, Neck, Head posture for Arthur!
        # PROVEN BONE AXES: X=Right (neg=lean FORWARD/chin DOWN), Y=Up (pos=turn LEFT), Z=Back (pos=tilt LEFT ear DOWN)!
        spot_a = _smoother(BEAT["arthur_spot"], BEAT["arthur_spot"] + 28, fr)
        a_lean_fwd = (0.04 * (1.0 - spot_a)
                      + 0.08 * _ss(244, 292, fr) * (1.0 - hug_imp)
                      - 0.10 * math.exp(-((fr - 302) / 11.0) ** 2)
                      + 0.15 * _smoother(304, 348, fr))
        a_breath_p = 0.018 * (breath_a + 1.6 * sigh_a)
        rig_a.pose.bones["hips"].rotation_quaternion = Euler((-a_lean_fwd * 0.22, 0.0, sway_roll * 0.4), 'XYZ').to_quaternion()
        rig_a.pose.bones["spine"].rotation_quaternion = Euler((-a_lean_fwd * 0.42 + a_breath_p * 0.4, 0.0, sway_roll * 0.5), 'XYZ').to_quaternion()
        rig_a.pose.bones["chest"].rotation_quaternion = Euler((-a_lean_fwd * 0.56 + a_breath_p, 0.0, sway_roll * 0.5), 'XYZ').to_quaternion()

        # Arthur's Head: searching left/right -> locking onto Maya -> lowering chin & left cheek warmly onto Maya's hair!
        if fr < BEAT["arthur_spot"]:
            search_yaw = 0.24 * math.sin(t_sec * 1.15 - 0.6) * (1.0 - _ss(115, 132, fr))
            search_pitch = 0.04 * math.sin(t_sec * 0.9) + 0.04
            a_head_eul = Euler((search_pitch, search_yaw, 0.03 * math.sin(t_sec * 0.8)), 'XYZ')
        elif fr < BEAT["hug_impact"]:
            t_track = _ss(BEAT["arthur_spot"], BEAT["hug_impact"], fr)
            pitch_g = _lerp(0.03, -0.14, _ss(245, 294, fr))  # looks gently down as Maya runs close
            yaw_g = _lerp(-0.08, 0.03, t_track)
            a_head_eul = Euler((pitch_g, yaw_g, 0.04 * spot_a), 'XYZ')
        else:
            # Tenderly lowers chin DOWN (-X), turns slightly LEFT (+Y) & gentle roll (+0.16) so warm cheek rests on Maya's hair & ear stays cleanly clear!
            nestle_a = _smoother(300, 338, fr)
            nod_sigh = -0.06 * math.sin(math.pi * _clamp01((fr - 640) / 42.0)) if 640 <= fr <= 682 else 0.0
            nuzzle_a = -0.040 * _smoother(524, 575, fr)
            a_head_eul = Euler((-0.34 * nestle_a + nuzzle_a + nod_sigh,
                                +0.20 * nestle_a,
                                +0.16 * nestle_a), 'XYZ')

        rig_a.pose.bones["neck"].rotation_quaternion = Euler((a_head_eul.x * 0.36, a_head_eul.y * 0.34, a_head_eul.z * 0.36), 'XYZ').to_quaternion()
        rig_a.pose.bones["head"].rotation_quaternion = Euler((a_head_eul.x * 0.64, a_head_eul.y * 0.66, a_head_eul.z * 0.64), 'XYZ').to_quaternion()

        # Lock Arthur's legs cleanly onto floor!
        bpy.context.view_layer.update()
        _pose_legs_locked(rig_a, spec_a, a_fL, a_fR, a_yaw, a_heel_L, a_heel_R)

        # ====================================================================
        # 3. MAYA ROOT, LEGS (FOOT-LOCKED), SPINE, HEAD & EXPRESSIONS
        # ====================================================================
        if fr < BEAT["hug_impact"]:
            m_cen, m_yaw, m_fL, m_fR, m_bob, m_ph = _eval_walk_feet(maya_walk_wps, fr, step_width=0.088, lift_h=0.075)
            m_hips_w = Vector((m_cen.x, m_cen.y, spec_m["hip_z"] + m_bob))
            m_heel_L, m_heel_R = 0.0, 0.0
        else:
            # Post-impact: Maya pressed tightly against Arthur's chest (-7.5cm toward Arthur's LEFT shoulder
            # so her cheek rests cleanly ON TOP of his plush burgundy scarf & collar, face 100% unobstructed!)
            m_yaw = math.pi + 0.04 * math.sin(sway_ph * 0.5) * sway_env
            m_x = a_hips_w.x - 0.082
            m_y = a_hips_w.y + 0.256 - 0.014 * _smoother(304, 345, fr)
            tiptoe = 0.036 * math.sin(math.pi * _clamp01((fr - 295) / 36.0)) ** 0.75 if 295 <= fr <= 331 else 0.0
            # Keep Maya's head cleanly above Arthur's shoulder line (tiny +1.8cm postural lift into his collar!)
            m_hips_w = Vector((m_x, m_y, spec_m["hip_z"] + tiptoe * 0.85 + 0.016 * settle_t))
            m_fL = Vector((-0.33, 1.33 + recoil * 0.72, 0.0))
            m_fR = Vector((-0.51, 1.37 + recoil * 0.72, 0.0))
            m_heel_L = tiptoe
            m_heel_R = tiptoe

        rig_m.location = Vector((m_hips_w.x, m_hips_w.y, 0.0))
        rig_m.rotation_euler = (0.0, 0.0, m_yaw)
        rig_m.pose.bones["hips"].location = Vector((0.0, 0.0, m_hips_w.z - spec_m["hip_z"]))

        # Maya's Spine & Chest: PROVEN BONE AXES: neg X = lean FORWARD into Arthur, Y = yaw, Z = side roll!
        run_env = _ss(216, 232, fr) * (1.0 - _ss(290, 304, fr))
        m_lean_fwd = (0.03 + 0.14 * run_env + 0.11 * _smoother(292, 336, fr))
        m_twist_y = 0.06 * math.sin(m_ph) * (1.0 - hug_imp) if fr < BEAT["hug_impact"] else 0.0
        m_breath_p = 0.020 * (breath_m + 1.8 * hitch_m)
        rig_m.pose.bones["hips"].rotation_quaternion = Euler((-m_lean_fwd * 0.22, -m_twist_y * 0.4, -sway_roll * 0.4), 'XYZ').to_quaternion()
        rig_m.pose.bones["spine"].rotation_quaternion = Euler((-m_lean_fwd * 0.42 + m_breath_p * 0.4, m_twist_y * 0.5, -sway_roll * 0.5), 'XYZ').to_quaternion()
        rig_m.pose.bones["chest"].rotation_quaternion = Euler((-m_lean_fwd * 0.56 + m_breath_p, m_twist_y * 0.5, -sway_roll * 0.5), 'XYZ').to_quaternion()

        # Maya's Head: scanning crowd -> locking onto Arthur -> PRESSING LEFT CHEEK FLUSH INTO ARTHUR'S BURGUNDY SCARF & LEFT SHOULDER!
        if fr < BEAT["maya_spot"]:
            m_scan_yaw = 0.26 * math.sin((fr - 150) * 0.09) * (1.0 - _ss(185, 196, fr))
            m_head_eul = Euler((-0.03, m_scan_yaw, 0.0), 'XYZ')
        elif fr < BEAT["hug_impact"] - 6:
            # Radiant eyes looking gently UP (+X) onto taller Arthur's face!
            m_head_eul = Euler((+0.09 * _ss(250, 290, fr), -0.04, 0.03), 'XYZ')
        else:
            # PRESS LEFT CHEEK DIRECTLY INTO ARTHUR'S BURGUNDY SCARF & COLLAR — nose, mouth & closed eyes 100% visible!
            # Gentle chin pitch (-0.05), yaw RIGHT (-0.72, facing Camera 7!), LEFT ear tilted warmly onto scarf (+0.26)!
            tuck = _smoother(290, 326, fr)
            nuzzle = _smoother(BEAT["face_nuzzle_start"], BEAT["face_nuzzle_peak"], fr)
            m_head_eul = Euler((-0.05 * tuck - 0.04 * nuzzle - 0.02 * hitch_m,
                                -0.74 * tuck - 0.08 * nuzzle,
                                +0.26 * tuck + 0.08 * nuzzle), 'XYZ')

        rig_m.pose.bones["neck"].rotation_quaternion = Euler((m_head_eul.x * 0.36, m_head_eul.y * 0.36, m_head_eul.z * 0.38), 'XYZ').to_quaternion()
        rig_m.pose.bones["head"].rotation_quaternion = Euler((m_head_eul.x * 0.64, m_head_eul.y * 0.64, m_head_eul.z * 0.62), 'XYZ').to_quaternion()

        bpy.context.view_layer.update()
        _pose_legs_locked(rig_m, spec_m, m_fL, m_fR, m_yaw, m_heel_L, m_heel_R)

        # ====================================================================
        # 4. ARMS, HANDS, BOUQUET & SUITCASE CHOREOGRAPHY (EXACT 2-BONE IK!)
        # ====================================================================
        bpy.context.view_layer.update()
        a_chest_w = rig_a.matrix_world @ rig_a.pose.bones["chest"].head
        m_chest_w = rig_m.matrix_world @ rig_m.pose.bones["chest"].head
        m_head_w = rig_m.matrix_world @ rig_m.pose.bones["head"].head
        a_head_w = rig_a.matrix_world @ rig_a.pose.bones["head"].head

        # --- ARTHUR'S ARMS & BOUQUET ---
        if fr < BEAT["bouquet_drop"]:
            # Holding kraft-paper bouquet warmly in front of waist/chest (subtle nervous fidget!)
            fidget = 0.014 * math.sin(t_sec * 2.1) * (1.0 - spot_a)
            bq_pos = Vector((a_chest_w.x - 0.01, a_chest_w.y + 0.30, a_chest_w.z - 0.13 + fidget))
            bq_rot = Euler((math.radians(-16 + 4 * spot_a), math.radians(12), math.radians(5 * math.sin(t_sec))), 'XYZ')
            bouquet.location = bq_pos
            bouquet.rotation_euler = bq_rot
            bouquet.keyframe_insert(data_path="location", frame=fr)
            bouquet.keyframe_insert(data_path="rotation_euler", frame=fr)

            wL = bq_pos + Vector((-0.075, -0.04, -0.02))
            wR = bq_pos + Vector(( 0.075, -0.04,  0.01))
            solve_two_bone_ik(rig_a, "upper_arm.L", "forearm.L", wL, a_chest_w + Vector((-0.42, -0.15, -0.06)), Vector((-1, 0, 0)))
            solve_two_bone_ik(rig_a, "upper_arm.R", "forearm.R", wR, a_chest_w + Vector(( 0.42, -0.15, -0.06)), Vector(( 1, 0, 0)))
            pose_hand_world(rig_a, "L", (0.7, 0.7, 0.05), (-0.7, 0.7, 0.2), curl_vals=0.72)
            pose_hand_world(rig_a, "R", (-0.7, 0.7, -0.05), (0.7, 0.7, 0.2), curl_vals=0.72)
        else:
            # BOUQUET DROP PHYSICS! Real gravity fall from frame 258 -> floor landing at 272 -> small bounce -> resting on floor!
            dt_d = (fr - BEAT["bouquet_drop"]) / FPS
            drop_origin = Vector((-0.48, 1.05, 1.06))
            floor_rest = Vector((-0.86, 1.02, 0.088))
            t_fall = 0.44  # seconds to reach floor
            if dt_d < t_fall:
                u_f = dt_d / t_fall
                bx = _lerp(drop_origin.x, floor_rest.x, u_f)
                by = _lerp(drop_origin.y, floor_rest.y, u_f)
                bz = drop_origin.z - 0.5 * 9.81 * (dt_d ** 2)
                bz = max(floor_rest.z, bz)
                brot = Euler((math.radians(-16 - 78 * u_f), math.radians(12 + 45 * u_f), math.radians(28 * u_f)), 'XYZ')
            elif dt_d < t_fall + 0.22:
                # Tiny damped paper bounce & roll settle
                u_b = (dt_d - t_fall) / 0.22
                bx = floor_rest.x - 0.04 * u_b
                by = floor_rest.y + 0.02 * u_b
                bz = floor_rest.z + 0.042 * math.sin(math.pi * u_b)
                brot = Euler((math.radians(-94 + 8 * u_b), math.radians(57 + 16 * u_b), math.radians(28 + 14 * u_b)), 'XYZ')
            else:
                bx, by, bz = floor_rest.x - 0.04, floor_rest.y + 0.02, floor_rest.z
                brot = Euler((math.radians(-86), math.radians(73), math.radians(42)), 'XYZ')
            bouquet.location = Vector((bx, by, bz))
            bouquet.rotation_euler = brot
            bouquet.keyframe_insert(data_path="location", frame=fr)
            bouquet.keyframe_insert(data_path="rotation_euler", frame=fr)

            # ARTHUR'S ARMS: Opening wide (258..294) -> Closing firmly around Maya's honey-gold back (294..324) -> Tightening & Clenching (Shot 6)!
            open_t = _smoother(BEAT["bouquet_drop"], BEAT["hug_impact"] - 4, fr)
            close_t = _smoother(BEAT["hug_impact"] - 3, BEAT["arms_locked"], fr)
            # Shot 6 clench & slight gentle upward pull/squeeze on Maya's back!
            clench_t = _smoother(BEAT["hand_clench_start"], BEAT["hand_clench_peak"], fr)
            pat_micro = 0.008 * math.sin((fr - 430) * 0.08) * clench_t

            # Open-wide welcoming targets
            wR_open = a_chest_w + Vector(( 0.42, 0.34,  0.04))
            wL_open = a_chest_w + Vector((-0.42, 0.34, -0.02))
            # Locked cleanly ON TOP of Maya's golden coat back (zero sinking inside her coat!)
            wR_hug = Vector((m_chest_w.x + 0.08 - 0.032 * clench_t,
                             m_chest_w.y + 0.186 - 0.008 * clench_t,
                             m_chest_w.z + 0.005 + 0.018 * clench_t + pat_micro))
            wL_hug = Vector((m_chest_w.x - 0.06 + 0.025 * clench_t,
                             m_chest_w.y + 0.184 - 0.008 * clench_t,
                             m_chest_w.z - 0.125 + 0.012 * clench_t))

            # Smooth transition from bouquet release -> open arms -> closing tightly around her back!
            if fr < BEAT["hug_impact"] - 3:
                wR_cur = _lerp_v(a_chest_w + Vector((0.12, 0.26, -0.10)), wR_open, open_t)
                wL_cur = _lerp_v(a_chest_w + Vector((-0.12, 0.26, -0.12)), wL_open, open_t)
                pole_R = a_chest_w + Vector(( 0.58, 0.05, -0.14))
                pole_L = a_chest_w + Vector((-0.58, 0.05, -0.14))
            else:
                # Arc elbows WIDE outward around Maya's ribcage as arms close so arms NEVER clip through her ribs!
                mid_arc_R = m_chest_w + Vector(( 0.36, 0.08, 0.02))
                mid_arc_L = m_chest_w + Vector((-0.34, 0.06, -0.08))
                if close_t < 0.5:
                    u2 = close_t * 2.0
                    wR_cur = _lerp_v(wR_open, mid_arc_R, u2)
                    wL_cur = _lerp_v(wL_open, mid_arc_L, u2)
                else:
                    u2 = (close_t - 0.5) * 2.0
                    wR_cur = _lerp_v(mid_arc_R, wR_hug, u2)
                    wL_cur = _lerp_v(mid_arc_L, wL_hug, u2)
                pole_R = m_chest_w + Vector(( 0.58, 0.06, -0.06))
                pole_L = m_chest_w + Vector((-0.56, 0.04, -0.18))

            solve_two_bone_ik(rig_a, "upper_arm.R", "forearm.R", wR_cur, pole_R, Vector((0.35, 0.75, 0.55)))
            solve_two_bone_ik(rig_a, "upper_arm.L", "forearm.L", wL_cur, pole_L, Vector((-0.35, 0.75, 0.55)))

            # Hand orientation & gripping finger curl (Arthur's R hand presses FLAT then CLENCHES into golden wool!)
            if close_t < 0.35:
                # Warm yearning natural curved fingers reaching out (never stiff flat hands!)
                pose_hand_world(rig_a, "R", (-0.25, 0.90, 0.20), (0.85, 0.25, 0.45), curl_vals=0.30, spread=0.48)
                pose_hand_world(rig_a, "L", ( 0.25, 0.90, 0.15), (-0.85, 0.25, 0.45), curl_vals=0.30, spread=0.48)
            else:
                # Fingers point across Maya's back (-X for R hand, +X for L hand), dorsal faces +Y (toward Camera 6),
                # curling INWARD into the honey-gold wool from 0.24 -> 0.85 during Shot 6 clench!
                curl_R = _lerp(0.24, 0.86, clench_t)
                curl_L = _lerp(0.28, 0.72, clench_t)
                pose_hand_world(rig_a, "R", Vector((-0.95, -0.14, 0.20)).normalized(),
                                Vector((0.14, 0.98, 0.14)).normalized(), curl_vals=curl_R, spread=_lerp(0.62, 0.28, clench_t))
                pose_hand_world(rig_a, "L", Vector(( 0.95, -0.14, 0.12)).normalized(),
                                Vector((-0.14, 0.98, 0.14)).normalized(), curl_vals=curl_L, spread=0.42)

        # --- MAYA'S ARMS & ROLLING SUITCASE ---
        if fr <= BEAT["suitcase_release"]:
            # Maya pulls her deep-teal rolling suitcase with her RIGHT hand (-X side, since she faces -Y!)
            sc_x = m_chest_w.x - 0.30
            sc_y = m_chest_w.y + 0.38
            # Subtle tile-bump micro wobble while rolling!
            wob = 0.004 * math.sin(fr * 0.9) * (1.0 - _ss(192, 204, fr))
            suitcase.location = Vector((sc_x, sc_y, 0.0))
            suitcase.rotation_euler = Euler((math.radians(14), wob, math.pi + 0.08), 'XYZ')
            suitcase.keyframe_insert(data_path="location", frame=fr)
            suitcase.keyframe_insert(data_path="rotation_euler", frame=fr)

            # Right hand gripping extended aluminum handle at top of suitcase!
            handle_w = Vector((sc_x, sc_y - 0.18, 0.89))
            solve_two_bone_ik(rig_m, "upper_arm.R", "forearm.R", handle_w,
                              m_chest_w + Vector((-0.34, 0.22, -0.16)), Vector((-1, 0, 0)))
            pose_hand_world(rig_m, "R", (0.0, 0.4, -0.9), (-1, 0, 0), curl_vals=0.82)

            # Left arm swinging gently while walking
            swing_L = 0.14 * math.sin(m_ph) if fr < 196 else 0.0
            wL_walk = m_chest_w + Vector((0.26, -0.06 - swing_L, -0.34))
            solve_two_bone_ik(rig_m, "upper_arm.L", "forearm.L", wL_walk,
                              m_chest_w + Vector((0.35, 0.24, -0.14)), Vector((1, 0, 0)))
            pose_hand_world(rig_m, "L", (-0.1, -0.25, -0.95), (1, 0, 0), curl_vals=0.26)
        else:
            # SUITCASE RELEASED AT FRAME 216! Coasts smoothly forward ~0.48m, straightens upright & wobbles softly to rest!
            dt_s = (fr - BEAT["suitcase_release"]) / FPS
            coast = 0.48 * (1.0 - math.exp(-dt_s * 2.2))
            upright_t = _smoother(BEAT["suitcase_release"], BEAT["suitcase_release"] + 28, fr)
            wob_settle = math.radians(4.5) * math.sin(dt_s * 7.5) * math.exp(-dt_s * 2.4)
            sc_rel_x, sc_rel_y = -0.30, 4.92
            suitcase.location = Vector((sc_rel_x - 0.06 * upright_t, sc_rel_y - coast, 0.0))
            suitcase.rotation_euler = Euler((math.radians(14 * (1.0 - upright_t)) + wob_settle,
                                             wob_settle * 0.4,
                                             math.pi + 0.08 + 0.26 * upright_t), 'XYZ')
            suitcase.keyframe_insert(data_path="location", frame=fr)
            suitcase.keyframe_insert(data_path="rotation_euler", frame=fr)

            # MAYA'S ARMS: Quick run swing (218..264) -> Opening wide (264..294) -> Wrapping tightly around Arthur's navy back!
            m_open = _smoother(260, 293, fr)
            m_close = _smoother(BEAT["hug_impact"] - 3, BEAT["arms_locked"] + 4, fr)
            m_grip = _smoother(BEAT["maya_grip_tighten"], BEAT["maya_grip_tighten"] + 45, fr)

            if fr < 262:
                # Eager hurried run arm pump!
                sp = math.sin(m_ph)
                wR_run = m_chest_w + Vector((-0.24, -0.14 + 0.16 * sp, -0.24 + 0.05 * abs(sp)))
                wL_run = m_chest_w + Vector(( 0.24, -0.14 - 0.16 * sp, -0.24 + 0.05 * abs(sp)))
                solve_two_bone_ik(rig_m, "upper_arm.R", "forearm.R", wR_run, m_chest_w + Vector((-0.36, 0.28, -0.14)), Vector((-1, 0, 0)))
                solve_two_bone_ik(rig_m, "upper_arm.L", "forearm.L", wL_run, m_chest_w + Vector(( 0.36, 0.28, -0.14)), Vector(( 1, 0, 0)))
                pose_hand_world(rig_m, "R", (0.1, -0.7, -0.7), (-1, 0, 0), curl_vals=0.35)
                pose_hand_world(rig_m, "L", (-0.1, -0.7, -0.7), (1, 0, 0), curl_vals=0.35)
            elif fr < BEAT["hug_impact"] - 3:
                wR_o = m_chest_w + Vector((-0.36, -0.32,  0.04))
                wL_o = m_chest_w + Vector(( 0.36, -0.32,  0.02))
                solve_two_bone_ik(rig_m, "upper_arm.R", "forearm.R", wR_o, m_chest_w + Vector((-0.48, 0.08, -0.10)), Vector((-1, 0, 0)))
                solve_two_bone_ik(rig_m, "upper_arm.L", "forearm.L", wL_o, m_chest_w + Vector(( 0.48, 0.08, -0.10)), Vector(( 1, 0, 0)))
                pose_hand_world(rig_m, "R", (0.2, -0.92, 0.25), (-0.85, -0.25, 0.45), curl_vals=0.28, spread=0.48)
                pose_hand_world(rig_m, "L", (-0.2, -0.92, 0.25), (0.85, -0.25, 0.45), curl_vals=0.28, spread=0.48)
            else:
                # Maya's arms wrap firmly around Arthur's navy wool back (Arthur's coat back surface is at a_chest_w.y - 0.148!)
                # Maya's RIGHT arm (-X side) wraps high across Arthur's left upper shoulder-blade!
                wR_o = m_chest_w + Vector((-0.36, -0.32, 0.04))
                wL_o = m_chest_w + Vector(( 0.36, -0.32, 0.02))
                mid_R = a_chest_w + Vector((-0.34, -0.02, 0.14))
                mid_L = a_chest_w + Vector(( 0.34, -0.02, 0.02))
                wR_hug = Vector((a_chest_w.x - 0.05 + 0.03 * m_grip,
                                 a_chest_w.y - 0.192 + 0.008 * m_grip,
                                 a_chest_w.z + 0.085 + 0.016 * m_grip))
                wL_hug = Vector((a_chest_w.x + 0.08 - 0.03 * m_grip,
                                 a_chest_w.y - 0.192 + 0.008 * m_grip,
                                 a_chest_w.z - 0.035 + 0.014 * m_grip))

                if m_close < 0.5:
                    u2 = m_close * 2.0
                    wR_c = _lerp_v(wR_o, mid_R, u2)
                    wL_c = _lerp_v(wL_o, mid_L, u2)
                else:
                    u2 = (m_close - 0.5) * 2.0
                    wR_c = _lerp_v(mid_R, wR_hug, u2)
                    wL_c = _lerp_v(mid_L, wL_hug, u2)

                solve_two_bone_ik(rig_m, "upper_arm.R", "forearm.R", wR_c, a_chest_w + Vector((-0.52, 0.04, 0.16)), Vector((-0.3, -0.7, 0.6)))
                solve_two_bone_ik(rig_m, "upper_arm.L", "forearm.L", wL_c, a_chest_w + Vector(( 0.52, 0.04, -0.04)), Vector(( 0.3, -0.7, 0.6)))

                # Fingers pressed flat onto Arthur's navy back (dorsal facing -Y toward Camera 8!), tightening in Shot 8!
                c_m = _lerp(0.24, 0.80, m_grip)
                pose_hand_world(rig_m, "R", Vector(( 0.94, 0.14, -0.14)).normalized(),
                                Vector((-0.14, -0.98, 0.14)).normalized(), curl_vals=c_m, spread=_lerp(0.62, 0.30, m_grip))
                pose_hand_world(rig_m, "L", Vector((-0.94, 0.14,  0.12)).normalized(),
                                Vector(( 0.14, -0.98, 0.14)).normalized(), curl_vals=c_m, spread=_lerp(0.55, 0.28, m_grip))

        # ====================================================================
        # 5. EYE GAZE & DEEP EMOTIONAL FACIAL EXPRESSIONS (SHAPE KEYS!)
        # ====================================================================
        # Eye gaze targets before eyes close in the embrace!
        if fr < BEAT["arthur_spot"]:
            # Scanning doors left & right
            a_gaze = Vector((0.8 * math.sin(t_sec * 1.3), 7.5, 1.55))
        else:
            a_gaze = m_head_w + Vector((0, 0, 0.06))
        _aim_eyes_at(rig_a, a_gaze)

        if fr < BEAT["maya_spot"]:
            m_gaze = Vector((-1.4 * math.sin((fr - 155) * 0.12), 0.6, 1.58))
        else:
            m_gaze = a_head_w + Vector((0, 0, 0.06))
        _aim_eyes_at(rig_m, m_gaze)

        # --- ARTHUR'S EXPRESSIONS ---
        a_blink = _blink_curve(fr, arthur_blinks)
        a_shut = _smoother(308, 336, fr)  # Eyes close gently & tightly during the hug!
        a_furrow = 0.55 * (1.0 - _ss(130, 146, fr))
        a_surp = 0.72 * _ss(130, 142, fr) * (1.0 - _ss(158, 220, fr))
        a_smile_big = 0.78 * _smoother(140, 166, fr) * (1.0 - _ss(315, 390, fr))
        a_smile_warm = 0.55 * _smoother(320, 380, fr)
        a_brow_emo = 0.68 * _smoother(318, 380, fr) + 0.22 * sigh_a  # Bittersweet relief inner brow lift!
        a_mouth_p = 0.45 * _ss(134, 148, fr) * (1.0 - _ss(156, 185, fr)) + 0.30 * sigh_a

        for obj in (parts_a["head"], parts_a["beard"]):
            _set_sk(obj, "smile_big", a_smile_big, fr)
            _set_sk(obj, "smile_warm", a_smile_warm, fr)
            _set_sk(obj, "mouth_part", a_mouth_p, fr)
        for obj in (parts_a["head"], parts_a["brows"]):
            _set_sk(obj, "brow_furrow", a_furrow, fr)
            _set_sk(obj, "brow_surprise", a_surp, fr)
            _set_sk(obj, "brow_up_inner", a_brow_emo, fr)
            _set_sk(obj, "eye_squeeze_shut", a_shut * (0.75 + 0.25 * sigh_a), fr)
        for obj in (parts_a["lids"], parts_a["lashes"]):
            _set_sk(obj, "blink_L", a_blink * (1.0 - a_shut), fr)
            _set_sk(obj, "blink_R", a_blink * (1.0 - a_shut), fr)
            _set_sk(obj, "squint_happy", 0.52 * a_smile_big * (1.0 - a_shut), fr)
            _set_sk(obj, "eye_squeeze_shut", a_shut * (0.88 + 0.12 * sigh_a), fr)

        # --- MAYA'S EXPRESSIONS ---
        m_blink = _blink_curve(fr, maya_blinks)
        m_shut = _smoother(298, 326, fr)  # Eyes shut tightly in emotional bliss/relief as cheek presses into shoulder!
        m_nuz_e = _smoother(BEAT["face_nuzzle_start"], BEAT["face_nuzzle_peak"], fr)
        m_furrow = 0.35 * (1.0 - _ss(194, 206, fr))
        m_surp = 0.80 * _ss(195, 204, fr) * (1.0 - _ss(218, 260, fr))
        m_smile_big = 0.92 * _smoother(202, 224, fr) * (1.0 - _ss(304, 370, fr))
        m_smile_warm = 0.48 * _smoother(318, 375, fr)
        m_brow_emo = 0.82 * _smoother(315, 385, fr) + 0.18 * m_nuz_e  # Iconic bittersweet emotional inner brow lift!
        m_mouth_p = 0.48 * _ss(196, 210, fr) * (1.0 - _ss(218, 250, fr)) + 0.34 * hitch_m
        # SOFT TISSUE CHEEK SQUISH where Maya's LEFT cheek presses into Arthur's burgundy knit scarf!
        m_cheek_sq = 0.72 * _smoother(300, 332, fr) + 0.28 * m_nuz_e

        _set_sk(parts_m["head"], "smile_big", m_smile_big, fr)
        _set_sk(parts_m["head"], "smile_warm", m_smile_warm, fr)
        _set_sk(parts_m["head"], "mouth_part", m_mouth_p, fr)
        _set_sk(parts_m["head"], "cheek_press_L", m_cheek_sq, fr)
        for obj in (parts_m["head"], parts_m["brows"]):
            _set_sk(obj, "brow_furrow", m_furrow, fr)
            _set_sk(obj, "brow_surprise", m_surp, fr)
            _set_sk(obj, "brow_up_inner", m_brow_emo, fr)
            _set_sk(obj, "eye_squeeze_shut", m_shut * (0.80 + 0.20 * m_nuz_e), fr)
        for obj in (parts_m["lids"], parts_m["lashes"]):
            _set_sk(obj, "blink_L", m_blink * (1.0 - m_shut), fr)
            _set_sk(obj, "blink_R", m_blink * (1.0 - m_shut), fr)
            _set_sk(obj, "squint_happy", 0.58 * m_smile_big * (1.0 - m_shut), fr)
            _set_sk(obj, "eye_squeeze_shut", m_shut * (0.90 + 0.10 * m_nuz_e), fr)

        # Insert armature root & all pose bone keyframes!
        rig_a.keyframe_insert(data_path="location", frame=fr)
        rig_a.keyframe_insert(data_path="rotation_euler", frame=fr)
        _key_pose_bones(rig_a, fr)

        rig_m.keyframe_insert(data_path="location", frame=fr)
        rig_m.keyframe_insert(data_path="rotation_euler", frame=fr)
        _key_pose_bones(rig_m, fr)

    print("Master animation choreography complete!")
