"""Master 18-shot film choreography: Milo, ROBO-V9, destructible props, lighting moods, and cinema camera.

Every frame (1..1584 @ 24fps) is choreographed with seamless world continuity:
once a prop shatters or tips over during the fight, it STAYS in the wrecked room all the way to the finale!
"""
import os
import sys
import math
import random

_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)

import bpy
from mathutils import Vector, Euler, Matrix

from src.assets.cat_motion import CatAnimator, _smoothstep, _lerp, _lerp_v, _ease_out, _ease_in
from src.assets.vacuum import apply_vacuum_pose
from src.film.storyboard import SHOTS, TOTAL_FRAMES, AUDIO_BEATS
from src.common.blender_utils import look_at_quat, get_action_fcurves


def _kf_obj(obj, frame, loc=None, rot=None, scl=None):
    if loc is not None:
        obj.location = Vector(loc)
        obj.keyframe_insert("location", frame=frame)
    if rot is not None:
        obj.rotation_euler = Euler(rot, 'XYZ')
        obj.keyframe_insert("rotation_euler", frame=frame)
    if scl is not None:
        obj.scale = Vector(scl) if isinstance(scl, (tuple, list, Vector)) else Vector((scl, scl, scl))
        obj.keyframe_insert("scale", frame=frame)


def _kf_vac(vac, frame, root_pos, root_yaw, **pose_kw):
    """Apply and keyframe ROBO-V9 root transform + full mechanical articulation on `frame`."""
    root = vac["root"]
    root.location = Vector(root_pos)
    root.rotation_euler = (0.0, 0.0, root_yaw)
    root.keyframe_insert("location", frame=frame)
    root.keyframe_insert("rotation_euler", frame=frame)

    apply_vacuum_pose(vac, **pose_kw)

    root.keyframe_insert('["mode_evil"]', frame=frame)
    root.keyframe_insert('["transform"]', frame=frame)
    vac["body"].keyframe_insert("location", frame=frame)
    vac["body"].keyframe_insert("rotation_euler", frame=frame)
    vac["turret"].keyframe_insert("location", frame=frame)
    vac["turret"].keyframe_insert("rotation_euler", frame=frame)
    vac["brush"].keyframe_insert("rotation_euler", frame=frame)

    for p_obj, _ in vac["petals"]:
        p_obj.keyframe_insert("rotation_axis_angle", frame=frame)
    for leg in vac["legs"]:
        leg["coxa"].keyframe_insert("scale", frame=frame)
        leg["coxa"].keyframe_insert("rotation_euler", frame=frame)
        leg["femur"].keyframe_insert("rotation_euler", frame=frame)
        leg["tibia"].keyframe_insert("rotation_euler", frame=frame)
    for arm in (vac["arm_L"], vac["arm_R"]):
        arm["shoulder"].keyframe_insert("scale", frame=frame)
        arm["shoulder"].keyframe_insert("rotation_euler", frame=frame)
        arm["elbow"].keyframe_insert("rotation_euler", frame=frame)
        arm["wrist"].keyframe_insert("rotation_euler", frame=frame)
        for cp in arm["claws"]:
            cp.keyframe_insert("rotation_euler", frame=frame)


def _spider_walk_legs(phase, stride_yaw=0.22, lift_h=0.11):
    """Generate menacing alternating tripod/diagonal arachnid spider leg gait overrides."""
    # Pair A = legs 0 (FR) & 2 (BL); Pair B = legs 1 (FL) & 3 (BR)
    ov = {}
    for i in range(4):
        p = phase + (0.0 if i in (0, 2) else math.pi)
        s = math.sin(p)
        c = max(0.0, math.cos(p))
        sign = 1.0 if i in (0, 3) else -1.0
        ov[i] = {
            "yaw": sign * stride_yaw * s,
            "lift": lift_h * (c ** 1.3),
            "reach": 0.34 + 0.04 * c,
        }
    return ov


def _yaw_toward(pos_from, pos_to):
    """Return Z rotation aligning an object whose local forward is +Y toward pos_to."""
    d = Vector(pos_to) - Vector(pos_from)
    return math.atan2(-d.x, d.y)


# =============================================================================
# 1. MILO THE CAT — ALL 18 SHOTS CHOREOGRAPHY
# =============================================================================
def animate_cat_film(cat):
    anim = CatAnimator(cat)

    # --- SHOT 01 (f 1..84): Sitting peacefully on rug -> hears vacuum undock -> ears snap forward & head tilts! ---
    pos_s1 = Vector((-0.82, -0.42, 0.0))
    yaw_s1 = _yaw_toward(pos_s1, (-0.35, 1.30, 0.0))

    def s1_hp(t, f):
        return math.radians(-6.0) if f < 40 else _lerp(math.radians(-6.0), math.radians(4.0), _smoothstep((f - 40) / 14.0))

    def s1_hy(t, f):
        if f < 36:
            return math.radians(-22.0 + 6.0 * math.sin(f * 0.08))
        u = _smoothstep((f - 36) / 12.0)
        return _lerp(math.radians(-20.0), math.radians(4.0), u)

    def s1_hr(t, f):
        if f < 46:
            return 0.0
        # Iconic adorable cat curious head tilt (22 degrees!)
        return math.radians(22.0) * _smoothstep((f - 46) / 16.0)

    def s1_pup(t, f):
        return 0.36 if f < 42 else _lerp(0.36, 0.56, _smoothstep((f - 42) / 18.0))

    anim.animate_sit(
        1, 84, pos_s1, yaw_s1,
        head_pitch_fn=s1_hp, head_yaw_fn=s1_hy, head_roll_fn=s1_hr,
        pupil_fn=s1_pup, blink_frames=(22,),
        ear_mode="curious", tail_tuck=0.82, tail_flick_amp=0.32,
    )
    # Crisp authentic feline radar ear-flick right when vacuum chimes & undocks (f=16..26 & f=40..50)!
    pb_s1 = cat["rig"].pose.bones
    for f0_ef in (16, 40):
        for f in range(f0_ef, f0_ef + 10):
            tw = math.sin(((f - f0_ef) / 9.0) * math.pi)
            pb_s1["ear_R"].rotation_euler.y += math.radians(16.0 * tw)
            pb_s1["ear_L"].rotation_euler.y -= math.radians(10.0 * tw)
            pb_s1["ear_R"].keyframe_insert("rotation_euler", frame=f)
            pb_s1["ear_L"].keyframe_insert("rotation_euler", frame=f)

    # --- SHOT 02 (f 85..168): Pure real-cat low cautious stalking walk with mid-stride lifted-paw freeze! ---
    anim.animate_stalk_walk(
        85, 168,
        pos_start=(-0.82, -0.42),
        pos_end=(-0.54, 0.72),
        floor_z=0.0,
        crouch=0.82,
        step_len=0.21,
        pause_range=(124, 146),
        look_target=(-0.28, 1.26, 0.08),
        pupil=0.58,
    )

    # --- SHOT 03 (f 169..240): CU Sniff & Dilate — hind legs anchored way back, neck stretched far forward sniffing! ---
    pos_s3 = Vector((-0.54, 0.72, 0.0))
    vac_s3 = Vector((-0.28, 1.26, 0.09))
    yaw_s3 = _yaw_toward(pos_s3, vac_s3)
    for f in range(169, 241):
        u = (f - 169) / 71.0
        sec = f / 24.0
        # Lean body forward slowly while keeping hind feet planted BACK ready to bolt!
        lean = _smoothstep(min(1.0, u * 1.6))
        lean_pos = pos_s3 + (vac_s3 - pos_s3).normalized() * (0.09 * lean)
        lean_pos.z = 0.0
        # Two delicate curious feline nose sniffs at f~188 and f~212!
        sniff1 = math.exp(-((f - 188) / 4.5) ** 2)
        sniff2 = math.exp(-((f - 212) / 4.5) ** 2)
        sniff_bob = (sniff1 + sniff2) * math.radians(8.0)
        head_tilt = math.radians(14.0 * math.sin(u * math.pi * 1.3))
        pup = _lerp(0.45, 0.68, _smoothstep(u))
        anim.set_frame_pose(
            f,
            pos=lean_pos,
            yaw=yaw_s3,
            pelvis_dz=-0.042,
            body_pitch=math.radians(-6.0 * lean),
            spine_arch=math.radians(-12.0 * lean),
            scapula_lift=0.60,
            neck_pitch=math.radians(-14.0 * lean),
            head_pitch=math.radians(-4.0) + sniff_bob,
            head_yaw=math.radians(8.0 * math.sin(sec * 2.1)),
            head_roll=head_tilt,
            ear_mode="curious",
            pupil_size=pup,
            puff_amount=0.0,
            tail_pitch=math.radians(12.0),
            tail_curl=math.radians(-22.0),
            tail_sway=math.radians(24.0 * math.sin(sec * 3.2)),
            hpaw_L_off=(0.0, -0.075 * lean, 0.0),
            hpaw_R_off=(0.0, -0.075 * lean, 0.0),
            paw_L_off=(0.0, -0.02 * lean, 0.0),
            paw_R_off=(0.0, -0.02 * lean, 0.0),
        )

    # --- SHOT 04 (f 241..324): Tentative single paw tap + recoil flinch -> bold double BAP-BAP right onto vacuum dome! ---
    pos_s4 = pos_s3 + (vac_s3 - pos_s3).normalized() * 0.135
    pos_s4.z = 0.0
    for f in range(241, 325):
        sec = f / 24.0
        # Tap 1 (f 244..269): cautious hover -> quick light tap TOUCHING rim at f=266 -> instant startled recoil flinch!
        # Tap 2 (f 288..320): paw stays cocked forward -> crisp bold double BAP-BAP onto vacuum top at f=302 & f=312!
        pawR_off = [0.0, 0.0, 0.0]
        pawR_curl = 0.0
        flinch_y = 0.0
        body_lean = 0.0

        if 244 <= f <= 262:
            u = _smoothstep((f - 244) / 14.0)
            hes = 0.014 * math.sin((f - 244) * 0.85) if f > 252 else 0.0
            pawR_off = [-0.015, 0.11 * u + hes, 0.10 * u]
            pawR_curl = math.radians(38.0 * u)
        elif 263 <= f <= 269:
            # Crisp contact tap right on the top copper edge (Z ~ 0.068m, peaks at f=266!)
            u = 1.0 - abs(f - 266) / 3.0
            pawR_off = [-0.015, 0.11 + 0.105 * u, 0.10 - 0.044 * u]
            pawR_curl = math.radians(22.0)
        elif 270 <= f <= 286:
            # Classic cat instant snatch-back & startled half-step flinch!
            u = math.sin(((f - 270) / 16.0) * math.pi)
            flinch_y = -0.075 * u
            pawR_off = [0.0, -0.01 * u, 0.05 * u]
            pawR_curl = math.radians(46.0 * u)
        elif 288 <= f <= 322:
            # Emboldened double BAP-BAP right onto the vacuum dome (f=302, f=312)!
            bap1 = math.exp(-((f - 302) / 2.8) ** 2)
            bap2 = math.exp(-((f - 312) / 2.8) ** 2)
            lift = _smoothstep(min(1.0, (f - 288) / 8.0)) * _smoothstep(min(1.0, (322 - f) / 6.0))
            reach = max(bap1, bap2)
            body_lean = 0.04 * lift
            # Keep paw poised forward over rim (0.14m), then punch forward-down onto dome (0.21m, Z=0.064m)!
            pawR_off = [-0.015, 0.135 * lift + 0.080 * reach, 0.115 * lift - 0.056 * reach]
            pawR_curl = math.radians(24.0 * lift - 16.0 * reach)

        cur_p = pos_s4 + (vac_s3 - pos_s4).normalized() * (flinch_y + body_lean)
        cur_p.z = 0.0
        anim.set_frame_pose(
            f,
            pos=cur_p,
            yaw=yaw_s3,
            pelvis_dz=-0.032,
            body_pitch=math.radians(6.0 if (244 <= f <= 269 or 290 <= f <= 320) else -2.0),
            spine_arch=math.radians(8.0 if flinch_y < -0.02 else -6.0),
            head_pitch=math.radians(-14.0),
            head_roll=math.radians(8.0 if f < 285 else -5.0),
            ear_mode="airplane" if flinch_y < -0.04 else "curious",
            pupil_size=0.64,
            puff_amount=0.12 if flinch_y < -0.04 else 0.0,
            tail_pitch=math.radians(-12.0),
            tail_sway=math.radians(28.0 * math.sin(sec * 4.5)),
            paw_R_off=tuple(pawR_off),
            paw_R_curl=pawR_curl,
        )

    # --- SHOT 05 (f 325..408): Milo freezes & slowly steps back slightly as vacuum turns & ignites CRIMSON! ---
    for f in range(325, 409):
        u = (f - 325) / 83.0
        back = 0.14 * _smoothstep((f - 365) / 38.0) if f > 365 else 0.0
        cur_p = pos_s4 - (vac_s3 - pos_s4).normalized() * back
        cur_p.z = 0.0
        is_red = f >= 368
        anim.set_frame_pose(
            f,
            pos=cur_p,
            yaw=yaw_s3,
            pelvis_dz=-0.035 - 0.025 * (1.0 if is_red else 0.0),
            spine_arch=math.radians(18.0 * _smoothstep((f - 368) / 20.0)),
            head_pitch=math.radians(4.0),
            ear_mode="airplane" if f >= 372 else "alert",
            pupil_size=_lerp(0.55, 0.85, _smoothstep((f - 366) / 14.0)),
            puff_amount=_smoothstep((f - 370) / 28.0) * 0.45,
            tail_pitch=math.radians(-22.0 - 25.0 * _smoothstep((f - 368) / 24.0)),
        )

    # --- SHOT 06 (f 409..456): Tight CU Instant Regret — airplane ears, blazing red light, fierce HISS with fangs! ---
    pos_s6 = pos_s4 - (vac_s3 - pos_s4).normalized() * 0.14
    pos_s6.z = 0.0
    for f in range(409, 457):
        u = (f - 409) / 47.0
        # Fierce open-mouth HISS peaks between f=418..446!
        hiss = _smoothstep((f - 414) / 6.0) * _smoothstep((452 - f) / 6.0)
        anim.set_frame_pose(
            f,
            pos=pos_s6,
            yaw=yaw_s3,
            pelvis_dz=-0.042,
            spine_arch=math.radians(24.0),
            neck_pitch=math.radians(10.0),
            head_pitch=math.radians(8.0 + 6.0 * hiss),
            head_roll=math.radians(-5.0 * hiss),
            jaw_open=1.0 * hiss,
            ear_mode="flat_combat",
            squint=0.25 * hiss,
            pupil_size=0.88,
            puff_amount=_lerp(0.45, 0.92, u),
            tail_pitch=math.radians(-65.0),
            tail_sway=math.radians(18.0 * math.sin(f * 0.4)),
        )

    # --- SHOT 07 (f 457..576): Vacuum transforms -> Milo does textbook HALLOWEEN-CAT vertical BOING recoil jump! ---
    for f in range(457, 577):
        if f < 503:
            u = _smoothstep((f - 457) / 42.0)
            c_p = pos_s6 - (vac_s3 - pos_s6).normalized() * (0.18 * u)
            c_p.z = 0.0
            anim.set_frame_pose(
                f, pos=c_p, yaw=yaw_s3,
                pelvis_dz=-0.062 * u,
                spine_arch=math.radians(30.0),
                head_pitch=math.radians(22.0 * u),  # Looking UP as mecha towers!
                jaw_open=0.60 * (1.0 - u),
                ear_mode="flat_combat",
                pupil_size=0.90,
                puff_amount=1.0,
                tail_pitch=math.radians(-78.0),
            )
        elif f <= 538:
            # STRAIGHT-UP VERTICAL STARTLE HOP + BACKWARD RECOIL (stays 100% framed with headroom, ZERO robot clip!)
            u = (f - 503) / 35.0
            arc_z = 0.20 * math.sin(u * math.pi)
            base_p = pos_s6 - (vac_s3 - pos_s6).normalized() * (0.18 + 0.28 * u)
            base_p.z = arc_z
            crab_yaw = yaw_s3 + math.radians(58.0 * _smoothstep(u))
            dangle = math.sin(u * math.pi)
            anim.set_frame_pose(
                f, pos=base_p, yaw=crab_yaw,
                pelvis_dz=0.015 * dangle,
                body_pitch=math.radians(8.0 * math.cos(u * math.pi)),
                spine_arch=math.radians(46.0),  # MAXIMUM HALLOWEEN ARCH!
                head_yaw=math.radians(-44.0 * _smoothstep(u)),
                head_pitch=math.radians(14.0),
                ear_mode="flat_combat",
                pupil_size=0.90,
                puff_amount=1.0,
                tail_pitch=math.radians(-88.0),  # Straight-up bottle-brush!
                paw_L_off=(0, 0.03, -0.04 * dangle),
                paw_R_off=(0, 0.03, -0.04 * dangle),
                hpaw_L_off=(0, -0.03, -0.04 * dangle),
                hpaw_R_off=(0, -0.03, -0.04 * dangle),
                paw_L_curl=math.radians(38.0 * dangle),
                paw_R_curl=math.radians(38.0 * dangle),
            )
        else:
            u = (f - 538) / 38.0
            base_p = pos_s6 - (vac_s3 - pos_s6).normalized() * 0.46
            base_p.z = 0.0
            # Land safely clear of robot legs, crouch, & whip around sharply to bolt into S08 chase!
            turn_yaw = _lerp(yaw_s3 + math.radians(58.0), math.radians(145.0), _smoothstep((f - 552) / 24.0))
            anim.set_frame_pose(
                f, pos=base_p, yaw=turn_yaw,
                pelvis_dz=-0.055 * math.exp(-((f - 542) / 5.0) ** 2) - 0.025 * _smoothstep((f - 552) / 20.0),
                spine_arch=math.radians(36.0 * (1.0 - 0.55 * u)),
                head_yaw=math.radians(-30.0 * (1.0 - u)),
                ear_mode="flat_combat",
                pupil_size=0.90,
                puff_amount=1.0,
                tail_pitch=math.radians(-78.0),
            )

    # --- SHOT 08 (f 577..684): Full-speed FELINE ROTARY GALLOP cleanly ahead of scuttling ROBO-V9 toward barstool! ---
    p_s8_start = pos_s6 - (vac_s3 - pos_s6).normalized() * 0.46
    anim.animate_rotary_gallop(
        577, 684,
        waypoints=[
            (p_s8_start.x, p_s8_start.y),
            (-1.26, -0.18),
            (-1.05, -0.92),
            (-0.20, -0.94),
            ( 0.46, -0.45),
        ],
        floor_z=0.0,
        cycles_per_sec=3.3,
        puff=1.0,
        ear_mode="flat_combat",
        skid_drift=0.45,
    )

    # --- SHOT 09 (f 685..792): Butt-wiggle leap onto Barstool 1 -> Kitchen Island -> 7-hit RAPID BAP-BAP BOXING! ---
    # 9a: Athletic leap floor (0.46, -0.45, 0.0) -> Barstool 1 seat (1.02, -0.05, 0.64) [f 685..716]
    anim.animate_jump(
        685, 716,
        pos_start=(0.46, -0.45, 0.0),
        pos_end=(1.02, -0.05, 0.64),
        arc_extra_z=0.11,
        pre_crouch_frac=0.35,
        wiggle=True,
        puff=0.95,
        ear_mode="airplane",
    )
    # 9b: Quick fluid spring Barstool 1 -> Kitchen Island marble (0.94, 0.44, 0.90) [f 717..740]
    anim.animate_jump(
        717, 740,
        pos_start=(1.02, -0.05, 0.64),
        pos_end=(0.94, 0.44, 0.90),
        arc_extra_z=0.09,
        pre_crouch_frac=0.22,
        wiggle=False,
        puff=0.95,
        ear_mode="flat_combat",
    )
    # 9c: RAPID FELINE BOXING FLURRY ("BAP-BAP-BAP-BAP-BAP!") grounded solidly on marble counter! [f 741..792]
    yaw_box = _yaw_toward((0.94, 0.44, 0.90), (0.12, 0.44, 0.92))  # Facing -X toward ROBO-V9's claw!
    for f in range(741, 793):
        sec = (f - 741) / 24.0
        rear = _smoothstep(min(1.0, (f - 741) / 6.0)) * _smoothstep(min(1.0, (792 - f) / 6.0))
        bap_wave = math.sin(sec * 7.2 * 2.0 * math.pi)
        swat_L = max(0.0,  bap_wave) * rear
        swat_R = max(0.0, -bap_wave) * rear
        anim.set_frame_pose(
            f,
            pos=(0.94, 0.44, 0.90),
            yaw=yaw_box,
            pelvis_dz=-0.112 * rear,
            body_pitch=math.radians(38.0 * rear),
            spine_arch=math.radians(8.0),
            chest_pitch=math.radians(-18.0 * rear),
            neck_pitch=math.radians(-14.0 * rear),
            head_pitch=math.radians(-10.0 * rear),
            head_yaw=math.radians(8.0 * bap_wave),
            jaw_open=0.72 * rear,
            ear_mode="flat_combat",
            pupil_size=0.88,
            puff_amount=1.0,
            tail_pitch=math.radians(-52.0),
            tail_sway=math.radians(32.0 * bap_wave),
            paw_L_off=(-0.025, 0.13 * rear + 0.13 * swat_L, 0.17 * rear + 0.05 * swat_L),
            paw_R_off=( 0.025, 0.13 * rear + 0.13 * swat_R, 0.17 * rear + 0.05 * swat_R),
            hpaw_L_off=(-0.012 * rear, 0.042 * rear, -0.012 * rear),
            hpaw_R_off=( 0.012 * rear, 0.042 * rear, -0.012 * rear),
            paw_L_curl=math.radians(26.0 - 18.0 * swat_L),
            paw_R_curl=math.radians(26.0 - 18.0 * swat_R),
            hock_sit=0.92 * rear,
        )

    # --- SHOT 10 (f 793..900): PURE COMEDY GOLD — Icy eye-contact deliberate mug shove off the marble ledge! ---
    # Hero Mug sits at (0.78, 0.45, 0.90). Milo stands calmly at (0.98, 0.56, 0.90) glaring down at ROBO-V9 (0.35, 0.45)!
    pos_s10 = Vector((0.98, 0.56, 0.90))
    yaw_s10 = _yaw_toward(pos_s10, (0.35, 0.45, 0.50))
    for f in range(793, 901):
        # f 793..814: Calm icy stare down at robot
        # f 815..842: Slowly extends left paw gently touching mug & nudging it 6cm to exact brink of ledge!
        # f 843..852: PAUSE 0.4s — cold unbroken feline eye contact staring straight down into red eye...
        # f 853..864: Decisive nonchalant SHOVE sending mug right off the marble edge!
        # f 865..900: Tilts head watching mug smash on robot's head with smug satisfaction!
        pawL_off = [0.0, 0.0, 0.0]
        pawL_curl = 0.0
        if 810 <= f < 842:
            u = _smoothstep((f - 810) / 32.0)
            pawL_off = [-0.04 * u, 0.11 * u, 0.055 * min(1.0, u * 2.5)]
            pawL_curl = math.radians(15.0 * u)
        elif 842 <= f < 853:
            # Cold comedic pause right on the precipice!
            pawL_off = [-0.04, 0.11, 0.055]
            pawL_curl = math.radians(15.0)
        elif 853 <= f < 866:
            # DECISIVE SHOVE!!
            u = _ease_out((f - 853) / 10.0)
            pawL_off = [-0.04 - 0.04 * u, 0.11 + 0.13 * u, 0.055]
            pawL_curl = math.radians(6.0)
        elif 866 <= f <= 880:
            u = 1.0 - _smoothstep((f - 866) / 14.0)
            pawL_off = [-0.08 * u, 0.24 * u, 0.055 * u]

        look_down = math.radians(-20.0) if f < 865 else math.radians(-32.0)
        glare_yaw = math.radians(-16.0) if f < 862 else math.radians(-6.0)
        anim.set_frame_pose(
            f,
            pos=pos_s10,
            yaw=yaw_s10,
            pelvis_dz=-0.02,
            head_pitch=look_down,
            head_yaw=glare_yaw,
            head_roll=math.radians(12.0 if f > 872 else 0.0),
            ear_mode="airplane" if f < 872 else "alert",
            squint=0.35 if f < 865 else 0.0,  # Icy feline half-lidded stare!
            pupil_size=0.68,
            puff_amount=0.80,
            tail_pitch=math.radians(-45.0),
            tail_sway=math.radians(22.0 * math.sin(f * 0.16)),
            paw_L_off=tuple(pawL_off),
            paw_L_curl=pawL_curl,
        )

    # --- SHOT 11 (f 901..1020): Leap from Island -> Back Counter -> Floating Oak Shelf (Z=1.45) & SWEEP EVERYTHING OFF! ---
    # 11a: Leap Island (0.98, 0.56, 0.90) -> Back Counter (0.28, 2.34, 0.90) [f 901..924]
    anim.animate_jump(
        901, 924,
        pos_start=(0.98, 0.56, 0.90),
        pos_end=(0.28, 2.34, 0.90),
        arc_extra_z=0.26,
        pre_crouch_frac=0.20,
        wiggle=False,
        puff=0.95,
        ear_mode="flat_combat",
    )
    # 11b: Clean vertical spring up onto Floating Oak Shelf (0.18, 2.52, 1.45) staying BELOW upper shelf Z=1.94! [f 925..945]
    anim.animate_jump(
        925, 945,
        pos_start=(0.28, 2.34, 0.90),
        pos_end=(0.18, 2.52, 1.45),
        arc_extra_z=0.06,
        pre_crouch_frac=0.22,
        wiggle=False,
        puff=0.95,
        ear_mode="flat_combat",
    )
    # 11c: TEARING HORIZONTALLY ACROSS THE OAK SHELF (X: 0.18 -> 2.02, Y=2.52, Z=1.45) knocking off Bowl, Plant & Cereal!! [f 946..1020]
    anim.animate_rotary_gallop(
        946, 1020,
        waypoints=[
            (0.18, 2.52),
            (1.12, 2.52),
            (1.98, 2.52),
        ],
        floor_z=1.45,
        cycles_per_sec=3.6,
        puff=1.0,
        ear_mode="flat_combat",
    )

    # --- SHOT 12 (f 1021..1104): TURBO-SUCTION PULL! Milo clings flat to oak shelf edge as wind lifts hind paws & tail! ---
    pos_s12 = Vector((1.92, 2.45, 1.45))
    yaw_s12 = _yaw_toward(pos_s12, (0.40, 1.08, 0.65))
    for f in range(1021, 1105):
        suck = _smoothstep(min(1.0, (f - 1028) / 10.0)) * _smoothstep(min(1.0, (1104 - f) / 6.0))
        shiver = 0.016 * math.sin(f * 2.1) * suck
        # Pulled forward to the exact front brink of the floating shelf while front claws dig in!
        slide = 0.075 * suck
        cur_p = pos_s12 + Vector((-0.65, -0.55, 0.0)).normalized() * slide
        cur_p.z = 1.45
        anim.set_frame_pose(
            f,
            pos=cur_p,
            yaw=yaw_s12,
            pelvis_dz=-0.070 * suck,
            body_pitch=math.radians(-18.0 * suck),
            body_roll=shiver * 5.0,
            spine_arch=math.radians(-18.0 * suck),
            scapula_lift=0.95 * suck,
            head_pitch=math.radians(-22.0),
            jaw_open=0.72 * suck,
            ear_mode="flat_combat",
            squint=0.65 * suck,
            pupil_size=0.88,
            puff_amount=1.0,
            # Tail & hind paws visibly lifted & whipped forward toward vacuum nozzle by turbo wind!
            tail_pitch=math.radians(-115.0 * suck - 22.0),
            tail_sway=math.radians(42.0 * math.sin(f * 1.5) * suck),
            paw_L_off=(-0.02, 0.08 * suck, -0.01),
            paw_R_off=( 0.02, 0.08 * suck, -0.01),
            hpaw_L_off=(0.0, -0.04, 0.13 * suck + shiver),
            hpaw_R_off=(0.0, -0.04, 0.11 * suck - shiver),
        )

    # --- SHOT 13 (f 1105..1212): HIGH-GROUND FLYING POUNCE -> LOW-HUGGING BUNNY-KICKS -> FRAMED SPRING TO RUG! ---
    # 13a: Flying pounce straight off floating shelf (1.88, 2.42, 1.45) onto ROBO-V9's back at (0.40, 1.08, 0.37) [f 1105..1144]
    anim.animate_jump(
        1105, 1144,
        pos_start=(1.88, 2.42, 1.45),
        pos_end=(0.40, 1.08, 0.37),
        arc_extra_z=0.18,
        pre_crouch_frac=0.36,
        wiggle=True,
        puff=1.0,
        ear_mode="flat_combat",
    )
    # 13b: CLINGING LOW & FEROCIOUS BUNNY-KICKS riding the bucking vacuum toward the Credenza! [f 1145..1186]
    yaw_suck_s13 = _yaw_toward((0.40, 1.08, 0.0), (1.95, 2.48, 1.45))
    for f in range(1145, 1187):
        u = (f - 1145) / 41.0
        # Ride ROBO-V9's EXACT bucking XY & Yaw trajectory so Milo stays locked onto the chassis!
        vx = _lerp(0.40, -2.05, _smoothstep(u)) + 0.10 * math.sin(u * 14.0)
        vy = _lerp(1.08,  1.55, _smoothstep(u)) + 0.08 * math.cos(u * 12.0)
        vz = 0.37 + 0.045 * math.sin(u * 18.0)
        vyaw = yaw_suck_s13 + 2.6 * math.sin(u * 8.0)
        kick = math.sin((f - 1145) * 1.55)
        anim.set_frame_pose(
            f,
            pos=(vx, vy, vz),
            yaw=vyaw,
            pelvis_dz=-0.072,
            body_pitch=math.radians(-14.0 + 16.0 * math.sin(u * 18.0)),
            body_roll=math.radians(20.0 * math.cos(u * 14.0)),
            spine_arch=math.radians(32.0 + 12.0 * kick),
            jaw_open=0.85,
            ear_mode="flat_combat",
            pupil_size=0.90,
            puff_amount=1.0,
            tail_pitch=math.radians(-78.0),
            tail_sway=math.radians(48.0 * kick),
            # Front paws wrapped tightly gripping the chassis petals; hind legs rapidly bunny-kicking!
            paw_L_off=(-0.035, 0.06, -0.05),
            paw_R_off=( 0.035, 0.06, -0.05),
            hpaw_L_off=(-0.015, 0.13 * max(0.0, kick), 0.06 * max(0.0, kick) - 0.03),
            hpaw_R_off=( 0.015, 0.13 * max(0.0, -kick), 0.06 * max(0.0, -kick) - 0.03),
            paw_L_curl=math.radians(40.0),
            paw_R_curl=math.radians(40.0),
        )
    # 13c: Graceful framed acrobatic spring off bucking robot straight onto Living Rug (-0.84, -0.34, 0.0)! [f 1187..1212]
    anim.animate_jump(
        1187, 1212,
        pos_start=(-2.05, 1.55, 0.38),
        pos_end=(-0.84, -0.34, 0.0),
        arc_extra_z=0.14,
        pre_crouch_frac=0.04,
        wiggle=False,
        puff=1.0,
        ear_mode="flat_combat",
    )

    # --- SHOT 14 (f 1213..1296): Puffed combat standoff -> FREEZES & snaps head toward front door on keys jingle! ---
    pos_s14 = Vector((-0.84, -0.34, 0.0))
    yaw_to_vac = _yaw_toward(pos_s14, (-0.22, 0.72, 0.0))
    for f in range(1213, 1297):
        # At f=1248 (keys jingle!), head & ears snap abruptly left toward the West Front Door!
        snap = _smoothstep((f - 1248) / 7.0) if f >= 1248 else 0.0
        hiss = math.exp(-((f - 1228) / 8.0) ** 2) * (1.0 - snap)
        anim.set_frame_pose(
            f,
            pos=pos_s14,
            yaw=yaw_to_vac,
            pelvis_dz=-0.055 * (1.0 - 0.5 * snap),
            spine_arch=math.radians(32.0 * (1.0 - 0.65 * snap)),
            head_yaw=math.radians(52.0 * snap),  # Snaps left to look straight at front door!
            head_pitch=math.radians(14.0 * snap),
            jaw_open=0.85 * hiss,
            ear_mode="alert" if snap > 0.5 else "flat_combat",
            pupil_size=0.88,
            puff_amount=_lerp(1.0, 0.65, snap),
            tail_pitch=math.radians(-78.0 * (1.0 - 0.4 * snap)),
        )

    # --- SHOT 15 & 16 (f 1297..1452): Milo rapidly smooths fur & drops into angelic prim upright sit facing front door! ---
    yaw_to_door = _yaw_toward(pos_s14, (-2.85, 0.08, 0.0))  # Facing owner at front door!
    for f in range(1297, 1345):
        u = _smoothstep((f - 1297) / 40.0)
        anim.set_frame_pose(
            f,
            pos=pos_s14,
            yaw=_lerp(yaw_to_vac, yaw_to_door, u),
            pelvis_dz=_lerp(-0.03, -0.105, u),
            body_pitch=math.radians(_lerp(0.0, 38.0, u)),
            spine_arch=math.radians(_lerp(12.0, 8.0, u)),
            chest_pitch=math.radians(-18.0 * u),
            neck_pitch=math.radians(-14.0 * u),
            head_pitch=math.radians(26.0 * u),
            ear_mode="innocent",
            pupil_size=0.88,
            puff_amount=max(0.0, 0.65 * (1.0 - u * 1.4)),  # Fur smooths right back down!
            tail_tuck_side=u * 0.96,
            paw_L_off=(0.012 * u, -0.030 * u, 0.0),
            paw_R_off=(-0.012 * u, -0.030 * u, 0.0),
            hpaw_L_off=(-0.012 * u, 0.035 * u, 0.0),
            hpaw_R_off=( 0.012 * u, 0.035 * u, 0.0),
            hock_sit=0.95 * u,
        )

    # --- SHOT 16..18 (f 1345..1584): ICONIC ANGELIC GUILTY CAT LOOK-UP AT THE OWNER!! ---
    # Looking straight UP (+X = UP!) toward owner's eyes!
    def end_hp(t, f):
        mrrp = math.exp(-((f - 1522) / 6.0) ** 2)
        return math.radians(30.0 + 6.0 * mrrp)

    def end_hr(t, f):
        # Adorable subtle innocent head tilt (11 degrees)
        return math.radians(11.0 * _smoothstep((f - 1465) / 22.0))

    def end_jaw(t, f):
        # Tiny angelic innocent "mrrp?" meow opening at f=1518..1532!
        if 1515 <= f <= 1534:
            return 0.28 * math.sin(((f - 1515) / 19.0) * math.pi)
        return 0.0

    def end_pup(t, f):
        # MASSIVE gleaming completely innocent saucer eyes!
        return 0.88

    # Slight polite ear twitch at f=1562 when stray paper towel lands softly on Milo's head!
    anim.animate_sit(
        1345, TOTAL_FRAMES, pos_s14, yaw_to_door,
        head_pitch_fn=end_hp,
        head_roll_fn=end_hr,
        pupil_fn=end_pup,
        blink_frames=(1420, 1495),  # Slow trusting innocent blink right in Shot 17!
        jaw_fn=end_jaw,
        ear_mode="innocent",
        tail_tuck=0.96,
        tail_flick_amp=0.04,
    )
    # Add adorable micro ear-twitch right when draped paper towel lands softly on Milo's crown in Shot 18 (f 1554..1566)
    pb = cat["rig"].pose.bones
    for f in range(1553, 1568):
        tw = math.sin(((f - 1553) / 14.0) * math.pi)
        pb["ear_L"].rotation_euler.y -= math.radians(14.0 * tw)
        pb["ear_R"].rotation_euler.y += math.radians(14.0 * tw)
        pb["ear_L"].keyframe_insert("rotation_euler", frame=f)
        pb["ear_R"].keyframe_insert("rotation_euler", frame=f)


# =============================================================================
# 2. ROBO-V9 THE TRANSFORMING VACUUM — ALL 18 SHOTS CHOREOGRAPHY
# =============================================================================
def animate_vacuum_film(vac):
    # Place charging dock neatly against North-Left baseboard wall!
    vac["dock"].location = (-0.85, 2.70, 0.0)
    vac["dock"].rotation_euler = (0.0, 0.0, math.pi)  # Dock pad faces -Y into room!

    p_dock = Vector((-0.85, 2.50, 0.0))
    p_meet = Vector((-0.28, 1.26, 0.0))
    yaw_patrol = _yaw_toward(p_dock, p_meet)
    yaw_at_cat = _yaw_toward(p_meet, (-0.54, 0.72, 0.0))

    # --- SHOT 01 & 02 (f 1..168): Cute friendly cyan undock & smooth patrol glide out onto hardwood floor! ---
    for f in range(1, 169):
        if f < 18:
            pos = p_dock
            yaw = math.pi  # Facing -Y out of dock
            spin = 0.0
        elif f <= 130:
            u = _smoothstep((f - 18) / 112.0)
            pos = p_dock.lerp(p_meet, u)
            yaw = _lerp(math.pi, yaw_patrol + 0.35, u)
            spin = (f - 18) * 0.45
        else:
            # Politely slows to a curious patrol stop at p_meet!
            pos = p_meet
            yaw = yaw_patrol + 0.35
            spin = (f - 18) * 0.45
        _kf_vac(vac, f, pos, yaw, transform=0.0, evil=0.0, brush_spin=spin)

    # --- SHOT 03 & 04 (f 169..324): Cute gentle spin & polite 2.5° wobble when Milo taps its dome! ---
    for f in range(169, 325):
        spin = (f - 18) * 0.45
        wob_p = 0.0
        wob_r = 0.0
        # Gentle cute wobble from Milo's Tap 1 (f=266) and Double Tap 2 (f=302, 312)!
        for tf, amp in [(266, 0.05), (302, 0.08), (312, 0.09)]:
            if f >= tf and f < tf + 16:
                dt = f - tf
                dec = math.exp(-dt * 0.25)
                wob_p += amp * math.sin(dt * 1.3) * dec
                wob_r += amp * 0.6 * math.cos(dt * 1.1) * dec
        _kf_vac(vac, f, p_meet, yaw_patrol + 0.35, transform=0.0, evil=0.0, body_pitch=wob_p, body_roll=wob_r, brush_spin=spin)

    # --- SHOT 05 & 06 (f 325..456): THE TURN! Brush freezes dead -> chassis pivots dead-on -> CRIMSON EYE IGNITES! ---
    spin_freeze = (324 - 18) * 0.45
    for f in range(325, 457):
        # Smooth ominous pivot from patrol angle straight onto Milo (f 332..360)
        u_piv = _smoothstep((f - 332) / 28.0)
        yaw = _lerp(yaw_patrol + 0.35, yaw_at_cat, u_piv)
        # Flicker at f 364..372 -> blazing 1.0 crimson red lock!
        if f < 364:
            evil = 0.0
        elif f < 372:
            evil = 1.0 if (f % 2 == 0) else 0.15
        else:
            evil = 1.0
        # Keep legs/arms 100% hidden inside sleek disc during S05-S06 so S07's spider transformation is a SHOCK!
        _kf_vac(vac, f, p_meet, yaw, transform=0.0, evil=evil, brush_spin=spin_freeze)

    # --- SHOT 07 (f 457..576): SHOWSTOPPER MECHANICAL TRANSFORMATION (petals open, 4 legs STOMP, arms spring out!) ---
    for f in range(457, 577):
        u_tr = _smoothstep((f - 462) / 76.0)
        tr = _lerp(0.0, 1.0, u_tr)
        # Mechanical recoil shudder on each leg clank (f=486, 496, 506, 516)!
        jolt = 0.0
        for cf in (486, 496, 506, 516):
            if cf <= f < cf + 6:
                jolt -= 0.022 * math.exp(-(f - cf) * 0.6)
        # Menacing arms snap open & claw snaps shut twice menacingly (f 540..576)!
        claw = 0.85 if f < 548 else (0.15 if (550 <= f <= 556 or 564 <= f <= 570) else 0.85)
        armL = {
            "shoulder": (math.radians(12), 0, math.radians(32)),
            "elbow": (math.radians(-22 - 12 * math.sin(f * 0.25)), 0, math.radians(-38)),
        }
        armR = {
            "shoulder": (math.radians(10), 0, math.radians(-34)),
            "elbow": (math.radians(-18 + 10 * math.cos(f * 0.22)), 0, math.radians(38)),
        }
        _kf_vac(
            vac, f, p_meet, yaw_at_cat,
            transform=tr, evil=1.0, body_z_extra=jolt,
            body_pitch=math.radians(6.0 * u_tr),
            arm_L_pose=armL, arm_R_pose=armR, claw_open=claw,
            brush_spin=spin_freeze + max(0, f - 470) * 1.1,
        )

    # --- SHOT 08 (f 577..684): SCUTTLING ARACHNID CHASE cleanly behind galloping Milo (ZERO leg overlap!) ---
    chase_pts = [
        p_meet,
        Vector((-0.82,  0.48, 0.0)),
        Vector((-0.90, -0.22, 0.0)),
        Vector((-0.38, -0.40, 0.0)),
        Vector(( 0.02,  0.08, 0.0)),
    ]
    for f in range(577, 685):
        u = (f - 577) / 107.0
        seg_f = u * (len(chase_pts) - 1)
        si = min(len(chase_pts) - 2, int(seg_f))
        pos = chase_pts[si].lerp(chase_pts[si + 1], seg_f - si)
        fwd = (chase_pts[si + 1] - chase_pts[si]).normalized()
        yaw = math.atan2(-fwd.x, fwd.y)
        phase = (f - 577) * 0.58  # Fast menacing spider-scuttle!
        lunge = math.sin(phase * 0.5)
        armL = {
            "shoulder": (math.radians(16 + 14 * lunge), 0, math.radians(24)),
            "elbow": (math.radians(-15 - 20 * lunge), 0, math.radians(-24)),
        }
        armR = {
            "shoulder": (math.radians(12 - 10 * lunge), 0, math.radians(-28)),
            "elbow": (math.radians(-18 + 14 * lunge), 0, math.radians(28)),
        }
        _kf_vac(
            vac, f, pos, yaw,
            transform=1.0, evil=1.0,
            body_z_extra=0.025 * math.sin(phase * 2.0),
            body_pitch=math.radians(10.0),
            leg_overrides=_spider_walk_legs(phase, 0.28, 0.12),
            arm_L_pose=armL, arm_R_pose=armR,
            claw_open=0.20 if lunge > 0.5 else 0.85,
            brush_spin=f * 1.2,
        )

    # --- SHOT 09 (f 685..792): Stops cleanly OUTSIDE Island (X=0.12) & arches Claw Arm UP & OVER marble edge! ---
    p_s9_0 = Vector((0.02, 0.08, 0.0))
    p_s9_1 = Vector((0.12, 0.44, 0.0))  # 52cm clear of island carcass (X=0.64) -> ZERO cabinet clipping!
    yaw_island = _yaw_toward(p_s9_1, (0.94, 0.44, 0.90))  # Facing +X toward Milo on island!
    for f in range(685, 793):
        u_walk = _smoothstep((f - 685) / 48.0)
        pos = p_s9_0.lerp(p_s9_1, u_walk)
        yaw = _lerp(_yaw_toward(p_s9_0, p_s9_1), yaw_island, u_walk)
        phase = (f - 685) * 0.48 if f < 735 else 0.0
        # Raise chassis high & reach Left Claw Arm steeply UP outside cabinet then OVER the Z=0.90m marble ledge!
        reach = _smoothstep((f - 730) / 14.0)
        slap = math.sin((f - 746) * 1.6) * (1.0 if 746 <= f <= 788 else 0.0)
        armL = {
            "shoulder": (math.radians(14 + 62 * reach), 0, math.radians(10 + 24 * slap)),
            "elbow": (math.radians(-14 - 22 * reach), 0, math.radians(-10 + 18 * slap)),
        }
        # Splay Right Suction Arm cleanly sideways so it stays 100% outside the cabinet door!
        armR = {
            "shoulder": (math.radians(22 * reach), 0, math.radians(-62)),
            "elbow": (math.radians(-16), 0, math.radians(24)),
        }
        _kf_vac(
            vac, f, pos, yaw,
            transform=1.0, evil=1.0,
            body_z_extra=0.15 * reach,
            body_pitch=math.radians(-12.0 * reach),
            body_roll=math.radians(6.0 * slap),
            turret_yaw=math.radians(14.0 * slap),
            leg_overrides=_spider_walk_legs(phase, 0.24, 0.10) if f < 735 else None,
            arm_L_pose=armL, arm_R_pose=armR,
            claw_open=0.80,
            brush_spin=f * 1.2,
        )

    # --- SHOT 10 (f 793..900): Stands cleanly OUTSIDE Island (X=0.14) -> BONKED on dome by mug (f=872) & staggers! ---
    for f in range(793, 901):
        # Keep arms splayed safely clear of cabinet door (X=0.64) -> ZERO clipping!
        armL_s10 = {"shoulder": (math.radians(24), 0, math.radians(56)), "elbow": (math.radians(-22), 0, math.radians(-20))}
        armR_s10 = {"shoulder": (math.radians(22), 0, math.radians(-58)), "elbow": (math.radians(-20), 0, math.radians(20))}
        if f < 872:
            pos = Vector((0.14, 0.45, 0.0))
            stagger_p = math.radians(-12.0)
            stagger_r = 0.0
            evil_v = 1.0
            bz = 0.06
        else:
            u_st = _smoothstep((f - 872) / 18.0)
            pos = Vector((0.14 - 0.22 * u_st, 0.45 - 0.08 * u_st, 0.0))
            dec = math.exp(-(f - 872) * 0.14)
            stagger_p = math.radians(24.0 * dec * math.cos((f - 872) * 0.9))
            stagger_r = math.radians(18.0 * dec * math.sin((f - 872) * 1.2))
            bz = -0.10 * dec + 0.02
            evil_v = 0.25 if (872 <= f <= 882 and f % 2 == 0) else 1.0
        _kf_vac(
            vac, f, pos, yaw_island,
            transform=1.0, evil=evil_v, body_z_extra=bz,
            body_pitch=stagger_p, body_roll=stagger_r,
            arm_L_pose=armL_s10, arm_R_pose=armR_s10,
            brush_spin=f * 1.2,
        )

    # --- SHOT 11 (f 901..1020): Enraged swipe smashes Barstool 2 & chases Milo toward back kitchen shelves! ---
    p_s11_0 = Vector((-0.08, 0.37, 0.0))
    p_s11_1 = Vector(( 0.40, 1.08, 0.0))
    for f in range(901, 1021):
        # f 901..932: Furious violent arm swipe knocking Barstool 2 & paper towel stand!
        # f 933..1020: Scuttles forward into kitchen aisle tracking Milo tearing across floating shelf!
        u_mv = _smoothstep((f - 932) / 68.0)
        pos = p_s11_0.lerp(p_s11_1, u_mv)
        # Turret & body pivot upward tracking Milo running from X=0.2 -> X=2.0 on shelf (Y=2.52)!
        milo_track_x = _lerp(0.25, 2.00, _smoothstep((f - 946) / 74.0))
        yaw = _yaw_toward(pos, (milo_track_x, 2.52, 1.45)) if f > 930 else yaw_island
        swipe = math.sin(_smoothstep((f - 906) / 22.0) * math.pi) if 906 <= f <= 930 else 0.0
        phase = (f - 932) * 0.52 if 932 <= f <= 1002 else 0.0
        armL = {
            "shoulder": (math.radians(38), 0, math.radians(-50 + 110 * swipe)),
            "elbow": (math.radians(-10), 0, math.radians(-20)),
        }
        armR = {
            "shoulder": (math.radians(42 * u_mv + 20), 0, math.radians(-24)),
            "elbow": (math.radians(-12), 0, math.radians(20)),
        }
        _kf_vac(
            vac, f, pos, yaw,
            transform=1.0, evil=1.0,
            body_z_extra=0.05,
            body_pitch=math.radians(-18.0 * u_mv),
            leg_overrides=_spider_walk_legs(phase, 0.25, 0.11) if 932 <= f <= 1002 else None,
            arm_L_pose=armL, arm_R_pose=armR,
            brush_spin=f * 1.4,
        )

    # --- SHOT 12 (f 1021..1104): TURBO-SUCTION BLAST! Plants legs wide, aims Right Nozzle Arm straight UP at Milo! ---
    yaw_suck = _yaw_toward(p_s11_1, (1.95, 2.48, 1.45))
    for f in range(1021, 1105):
        suck = _smoothstep(min(1.0, (f - 1026) / 10.0))
        vib = 0.010 * math.sin(f * 2.4) * suck
        # Right suction wand aims sharply UP (+52°) directly toward shelf!
        armR = {
            "shoulder": (math.radians(52.0 * suck + 10.0), 0, math.radians(-14.0)),
            "elbow": (math.radians(12.0 * suck), 0, math.radians(10.0)),
        }
        armL = {
            "shoulder": (math.radians(18.0), 0, math.radians(42.0)),
            "elbow": (math.radians(-30.0), 0, math.radians(-35.0)),
        }
        _kf_vac(
            vac, f, p_s11_1, yaw_suck,
            transform=1.0, evil=1.0,
            body_z_extra=0.04 + vib,
            body_pitch=math.radians(-16.0 * suck),
            body_roll=vib * 2.0,
            arm_L_pose=armL, arm_R_pose=armR,
            brush_spin=f * 2.4,
        )

    # --- SHOT 13 (f 1105..1212): Milo POUNCES onto back (f=1144) -> robot bucks wildly into Credenza -> regroups! ---
    for f in range(1105, 1213):
        if f < 1144:
            pos = p_s11_1
            yaw = yaw_suck
            bp, br, bz = math.radians(-12.0), 0.0, 0.04
            legs_ov = None
        elif f <= 1188:
            # WILD BUCKING RODEO across kitchen toward West Credenza (-2.05, 1.55)!
            u = (f - 1144) / 44.0
            pos = Vector((
                _lerp(0.40, -2.05, _smoothstep(u)) + 0.10 * math.sin(u * 14.0),
                _lerp(1.08,  1.55, _smoothstep(u)) + 0.08 * math.cos(u * 12.0),
                0.0,
            ))
            yaw = yaw_suck + 2.6 * math.sin(u * 8.0)
            bp = math.radians(22.0 * math.sin(u * 18.0))
            br = math.radians(24.0 * math.cos(u * 14.0))
            bz = 0.05 * math.sin(u * 18.0) - 0.04
            legs_ov = _spider_walk_legs(f * 0.85, 0.34, 0.16)
        else:
            # Recovers & stomps menacingly back to center standoff position (-0.22, 0.72)!
            u = _smoothstep((f - 1188) / 24.0)
            pos = Vector((-2.05, 1.55, 0.0)).lerp(Vector((-0.22, 0.72, 0.0)), u)
            yaw = _yaw_toward(pos, (-0.84, -0.34, 0.0))
            bp, br, bz = math.radians(8.0), 0.0, 0.02
            legs_ov = _spider_walk_legs(f * 0.65, 0.25, 0.11)
        _kf_vac(
            vac, f, pos, yaw,
            transform=1.0, evil=1.0,
            body_z_extra=bz, body_pitch=bp, body_roll=br,
            leg_overrides=legs_ov,
            brush_spin=f * 1.5,
        )

    # --- SHOT 14 (f 1213..1296): Towering Standoff -> FREEZES & turret snaps sharply toward front door on keys! ---
    p_s14_v = Vector((-0.22, 0.72, 0.0))
    yaw_s14_v = _yaw_toward(p_s14_v, (-0.84, -0.34, 0.0))
    for f in range(1213, 1297):
        snap = _smoothstep((f - 1250) / 6.0) if f >= 1250 else 0.0
        _kf_vac(
            vac, f, p_s14_v, yaw_s14_v,
            transform=1.0, evil=1.0,
            body_z_extra=0.05,
            body_pitch=math.radians(8.0 * (1.0 - snap)),
            turret_yaw=math.radians(-62.0 * snap),  # Eye snaps straight to front door!
            claw_open=0.85,
            brush_spin=f * 1.2 if f < 1250 else 1250 * 1.2,
        )

    # --- SHOT 15 (f 1297..1356): LIGHTNING 9-FRAME ORIGAMI RETRACT -> INNOCENT CYAN CHIRP & VACUUMING! ---
    for f in range(1297, 1357):
        if f <= 1308:
            # 0.37 SECONDS FLAT: blazing red -> friendly cyan, legs/arms zip completely flush!
            u = _ease_in((f - 1298) / 10.0) if f >= 1298 else 0.0
            tr = max(0.0, 1.0 - u)
            ev = max(0.0, 1.0 - u * 2.2)
            # Tiny cute floor bounce-thump at f=1309!
            _kf_vac(vac, f, p_s14_v, yaw_s14_v, transform=tr, evil=ev, turret_yaw=math.radians(-62.0 * tr), brush_spin=1250 * 1.2)
        else:
            # Polite tiny floor settle bounce (f=1309..1314) -> glides innocently toward doorway vacuuming!
            bounce = 0.010 * math.exp(-(f - 1309) * 0.7) * abs(math.sin((f - 1309) * 1.2)) if f < 1316 else 0.0
            u_go = _smoothstep((f - 1318) / 38.0) if f >= 1318 else 0.0
            pos = p_s14_v.lerp(Vector((-1.35, 0.32, 0.0)), u_go)
            yaw = _lerp(yaw_s14_v, _yaw_toward(p_s14_v, (-1.35, 0.32, 0.0)), min(1.0, u_go * 2.5))
            _kf_vac(vac, f, pos, yaw, transform=0.0, evil=0.0, body_z_extra=bounce, brush_spin=(f - 1316) * 0.48)

    # --- SHOT 16, 17, 18 (f 1357..1584): Cute cyan vacuum serenely glides past Owner's sneaker & cruises background! ---
    # Path: (-1.35, 0.32) -> gently bumps owner's sneaker at (-2.42, 0.05) at f=1438 -> politely turns & cruises past Milo's background!
    for f in range(1357, TOTAL_FRAMES + 1):
        if f <= 1438:
            u = (f - 1357) / 81.0
            pos = Vector((-1.35, 0.32, 0.0)).lerp(Vector((-2.38, 0.08, 0.0)), u)
            yaw = _yaw_toward((-1.35, 0.32, 0.0), (-2.38, 0.08, 0.0))
        elif f <= 1456:
            # Cute polite sneaker bump & pivot away!
            u = _smoothstep((f - 1438) / 18.0)
            pos = Vector((-2.38, 0.08, 0.0)).lerp(Vector((-2.25, 0.14, 0.0)), u)
            yaw = _lerp(_yaw_toward((-1.35, 0.32, 0.0), (-2.38, 0.08, 0.0)), _yaw_toward((-2.25, 0.14, 0.0), (-0.15, -0.75, 0.0)), u)
        else:
            # Glides cheerfully right across the out-of-focus background behind guilty sitting Milo in Shot 17-18!
            u = (f - 1456) / max(1, TOTAL_FRAMES - 1456)
            pos = Vector((-0.65, -0.92, 0.0)).lerp(Vector((0.25, -0.70, 0.0)), u) if f >= 1453 else Vector((-2.25, 0.14, 0.0))
            yaw = _yaw_toward((-0.65, -0.92, 0.0), (0.25, -0.70, 0.0))
        _kf_vac(vac, f, pos, yaw, transform=0.0, evil=0.0, brush_spin=(f - 1316) * 0.48)


# =============================================================================
# 3. DESTRUCTIBLE PROPS, DOOR, BARSTOOL, OWNER — CONTINUOUS WRECKAGE!
# =============================================================================
def animate_props_and_env(env, props, cat=None):
    rng = random.Random(909)

    # --- A. HERO TERRACOTTA COFFEE MUG & 14 SHARDS (Shot 10: f 815..900 -> stays shattered forever!) ---
    mug = props["hero_mug"]
    shards = props["mug_shards"]
    p_mug_0 = Vector((0.78, 0.45, 0.90))
    p_mug_edge = Vector((0.63, 0.45, 0.90))
    p_vac_dome = Vector((0.16, 0.45, 0.56))
    p_floor_hit = Vector((0.02, 0.34, 0.02))

    # Intact on island f=1..814
    _kf_obj(mug, 1, loc=p_mug_0, rot=(0, 0, 0), scl=1.0)
    _kf_obj(mug, 814, loc=p_mug_0, rot=(0, 0, 0), scl=1.0)
    # Slowly nudged to exact brink (f 815..842), holds dramatic pause (842..853), SHOVED off (853..858)!
    for f in range(815, 843):
        u = _smoothstep((f - 815) / 27.0)
        _kf_obj(mug, f, loc=p_mug_0.lerp(p_mug_edge, u), rot=(0, 0, 0.2 * u), scl=1.0)
    _kf_obj(mug, 853, loc=p_mug_edge, rot=(0, 0, 0.2), scl=1.0)
    # Tumbles off edge -> BONKS squarely onto ROBO-V9's LiDAR dome at f=872 -> falls to floor smash at f=880!
    for f in range(854, 881):
        if f <= 872:
            u = (f - 853) / 19.0
            xy = p_mug_edge.lerp(p_vac_dome, u)
            z = _lerp(0.90, 0.56, u * u)
            _kf_obj(mug, f, loc=(xy.x, xy.y, z), rot=(u * 2.8, u * 3.6, 0.2), scl=1.0)
        else:
            u = (f - 872) / 8.0
            xy = p_vac_dome.lerp(p_floor_hit, u)
            z = _lerp(0.56, 0.02, u * u) + 0.08 * math.sin(u * math.pi)
            _kf_obj(mug, f, loc=(xy.x, xy.y, z), rot=(2.8 + u * 3.5, 3.6 + u * 2.2, 0.5), scl=1.0)
    # Hide intact mug cleanly below floor on shatter frame 881!
    _kf_obj(mug, 881, loc=(0.02, 0.34, -2.5), scl=0.001)

    # 14 Ceramic Shards: hidden until f=879 -> EXPLODE radially across floor f=880..902 -> STAY FOREVER!
    # Include visible terracotta shards right around Milo's innocent paws in S16/S17/S18!
    shard_targets = [
        (-1.14, -0.20), (-1.08, -0.46), (-0.72, -0.18), (-0.64, -0.52),
        (-1.26, -0.35), (0.04, 0.42), (-0.18, 0.18), (0.24, 0.14),
        (0.18, 0.56), (-0.32, 0.38), (0.08, -0.05),
        (-0.88, 0.12), (-0.05, 0.28), (-0.42, 0.08),
    ]
    for si, sh in enumerate(shards):
        tx, ty = shard_targets[si]
        _kf_obj(sh, 1, loc=(tx, ty, -2.5), rot=(0, 0, 0), scl=0.001)
        _kf_obj(sh, 879, loc=(p_floor_hit.x, p_floor_hit.y, -2.5), rot=(0, 0, 0), scl=0.001)
        peak_h = rng.uniform(0.16, 0.42)
        spin_x = rng.uniform(4.0, 9.0)
        spin_z = rng.uniform(0.0, 6.28)
        for f in range(880, 903):
            u = (f - 880) / 22.0
            sx = _lerp(p_floor_hit.x, tx, _ease_out(u))
            sy = _lerp(p_floor_hit.y, ty, _ease_out(u))
            sz = 0.005 + peak_h * math.sin(u * math.pi)
            _kf_obj(sh, f, loc=(sx, sy, sz), rot=(spin_x * (1.0 - u), 0.15, spin_z + 2.0 * u), scl=1.0)
        _kf_obj(sh, TOTAL_FRAMES, loc=(tx, ty, 0.005), rot=(0.0, 0.0, spin_z + 2.0), scl=1.0)

    # --- B. BARSTOOL 2 SMASHED & TIPPED SIDEWAYS ONTO OAK FLOOR (Shot 11: f 916..938 -> stays tipped!) ---
    stool2 = env["stool_2"]
    _kf_obj(stool2, 1, loc=(1.76, -0.05, 0.0), rot=(0, 0, 0))
    _kf_obj(stool2, 916, loc=(1.76, -0.05, 0.0), rot=(0, 0, 0))
    for f in range(917, 940):
        u = (f - 917) / 22.0
        ue = _ease_in(u) if u < 0.75 else 1.0
        bounce = 0.04 * math.sin(((u - 0.75) / 0.25) * math.pi) if u >= 0.75 else 0.0
        _kf_obj(
            stool2, f,
            loc=(_lerp(1.76, 1.38, u), _lerp(-0.05, -0.45, u), 0.18 * ue + bounce),
            rot=(math.radians(-86.0 * ue), math.radians(14.0 * ue), math.radians(38.0 * ue)),
        )
    _kf_obj(stool2, TOTAL_FRAMES, loc=(1.38, -0.45, 0.18), rot=(math.radians(-86.0), math.radians(14.0), math.radians(38.0)))

    # --- C. STAINLESS STEEL MIXING BOWL (Knocked off shelf right on Milo's pass f=950 -> tumbles & spins!) ---
    bowl = props["metal_bowl"]
    _kf_obj(bowl, 1, loc=(0.45, 2.52, 1.45), rot=(0, 0, 0))
    _kf_obj(bowl, 949, loc=(0.45, 2.52, 1.45), rot=(0, 0, 0))
    for f in range(950, 974):
        u = (f - 950) / 23.0
        bx = _lerp(0.45, -0.38, u)
        by = _lerp(2.52,  0.98, u)
        bz = _lerp(1.45, 0.01, u * u) + 0.18 * math.sin(u * math.pi)
        _kf_obj(bowl, f, loc=(bx, by, bz), rot=(u * 5.2, u * 3.1, u * 4.0))
    for f in range(974, 1028):
        u = (f - 974) / 53.0
        dec = (1.0 - u) ** 1.5
        ang = f * 0.75
        _kf_obj(
            bowl, f,
            loc=(-0.38 + 0.04 * dec * math.cos(ang), 0.98 + 0.04 * dec * math.sin(ang), 0.008),
            rot=(math.radians(22.0 * dec) * math.cos(ang), math.radians(22.0 * dec) * math.sin(ang), ang),
        )
    _kf_obj(bowl, TOTAL_FRAMES, loc=(-0.38, 0.98, 0.004), rot=(0.0, 0.0, 2.1))

    # --- D. POTTED SUCCULENT PLANT & SPILLED SOIL MOUND (Knocked off shelf f=968 -> crashes & rolls into entryway!) ---
    plant = props["plant_pot"]
    soil = props["soil_spill"]
    _kf_obj(plant, 1, loc=(1.12, 2.52, 1.45), rot=(0, 0, 0))
    _kf_obj(plant, 967, loc=(1.12, 2.52, 1.45), rot=(0, 0, 0))
    for f in range(968, 994):
        if f <= 982:
            u1 = (f - 968) / 14.0
            px = _lerp(1.12, -0.62, u1)
            py = _lerp(2.52,  0.72, u1)
            pz = _lerp(1.45, 0.075, u1 * u1) + 0.15 * math.sin(u1 * math.pi)
            _kf_obj(plant, f, loc=(px, py, pz), rot=(math.radians(95.0 * u1), math.radians(40.0 * u1), 0.4))
        else:
            u2 = (f - 982) / 11.0
            px = _lerp(-0.62, -1.22, _ease_out(u2))
            py = _lerp( 0.72,  0.48, _ease_out(u2))
            _kf_obj(plant, f, loc=(px, py, 0.072), rot=(math.radians(92.0), math.radians(40.0 + 115.0 * u2), 0.6))
    _kf_obj(plant, TOTAL_FRAMES, loc=(-1.22, 0.48, 0.072), rot=(math.radians(92.0), math.radians(155.0), 0.6))

    # Spilled Soil Mound visibly sprawls across entryway floor in S16 & S17!
    _kf_obj(soil, 1, loc=(-0.82, 0.62, -2.5), scl=0.001)
    _kf_obj(soil, 981, loc=(-0.82, 0.62, -2.5), scl=0.001)
    for f in range(982, 990):
        u = _ease_out((f - 982) / 7.0)
        _kf_obj(soil, f, loc=(-0.82, 0.62, 0.0), scl=(0.3 + 0.7 * u, 0.3 + 0.7 * u, 0.4 + 0.6 * u))
    _kf_obj(soil, TOTAL_FRAMES, loc=(-0.82, 0.62, 0.0), scl=1.0)

    # --- E. HONEY CRISP CEREAL BOX & 42 GOLDEN RINGS (Knocked off shelf f=988 -> lands right near Milo & entryway!) ---
    cbox = props["cereal_box"]
    crings = props["cereal_rings"]
    _kf_obj(cbox, 1, loc=(1.82, 2.52, 1.45), rot=(0, 0, math.radians(-165)))
    _kf_obj(cbox, 987, loc=(1.82, 2.52, 1.45), rot=(0, 0, math.radians(-165)))
    for f in range(988, 1012):
        u = (f - 988) / 23.0
        cx = _lerp(1.82, -0.32, u)
        cy = _lerp(2.52,  0.14, u)
        cz = _lerp(1.45, 0.036, u * u) + 0.25 * math.sin(u * math.pi)
        _kf_obj(cbox, f, loc=(cx, cy, cz), rot=(math.radians(90.0 * u), math.radians(18.0 * u), math.radians(-165 + 115 * u)))
    _kf_obj(cbox, TOTAL_FRAMES, loc=(-0.32, 0.14, 0.036), rot=(math.radians(90.0), 0.0, math.radians(-50.0)))

    _kf_obj(crings, 1, loc=(0, 0, -2.5), scl=0.001)
    _kf_obj(crings, 1001, loc=(0, 0, -2.5), scl=0.001)
    _kf_obj(crings, 1002, loc=(-0.35, -0.10, 0.0), scl=1.0)
    _kf_obj(crings, TOTAL_FRAMES, loc=(-0.35, -0.10, 0.0), scl=1.0)

    # --- F. PAPER TOWEL STAND & UNROLLED CRINKLED RIBBONS (Kicked over by Milo's island launch push-off f=905!) ---
    tstand = props["towel_stand"]
    _kf_obj(tstand, 1, loc=(1.22, 0.64, 0.90), rot=(0, 0, 0))
    _kf_obj(tstand, 904, loc=(1.22, 0.64, 0.90), rot=(0, 0, 0))
    for f in range(905, 924):
        u = _smoothstep((f - 905) / 18.0)
        _kf_obj(tstand, f, loc=(_lerp(1.22, 1.52, u), _lerp(0.64, 0.56, u), 0.90 + 0.068 * u), rot=(math.radians(88.0 * u), 0.0, math.radians(42.0 * u)))
    _kf_obj(tstand, TOTAL_FRAMES, loc=(1.52, 0.56, 0.968), rot=(math.radians(88.0), 0.0, math.radians(42.0)))

    for ri, rib in enumerate(props["towel_ribbons"]):
        f_show = 918 + ri * 10
        _kf_obj(rib, 1, loc=(0, 0, -3.0), scl=0.001)
        _kf_obj(rib, f_show - 1, loc=(0, 0, -3.0), scl=0.001)
        _kf_obj(rib, f_show, loc=(0, 0, 0.0), scl=1.0)
        _kf_obj(rib, TOTAL_FRAMES, loc=(0, 0, 0.0), scl=1.0)

    # --- F2. SHOT 12 TURBO-SUCTION VORTEX STREAMLINES & FLYING DEBRIS (f 1028..1104) ---
    vortex_objs = []
    if "suction_vortex" in props:
        p_src = Vector((1.90, 2.46, 1.48))
        p_noz = Vector((0.62, 1.38, 0.82))
        v_dir = (p_noz - p_src).normalized()
        v_right = v_dir.cross(Vector((0, 0, 1))).normalized()
        v_up = v_right.cross(v_dir).normalized()
        v_rot = v_dir.to_track_quat('Y', 'Z').to_euler('XYZ')
        for idx, (kind, vobj) in enumerate(props["suction_vortex"]):
            vortex_objs.append(vobj)
            _kf_obj(vobj, 1, loc=(0, 0, -4.0), scl=0.001)
            _kf_obj(vobj, 1027, loc=(0, 0, -4.0), scl=0.001)
            speed = 0.048 if kind == "wind" else (0.032 if kind == "paper" else 0.040)
            phase0 = (idx * 0.21) % 1.0
            for f in range(1028, 1105):
                u = (phase0 + (f - 1028) * speed) % 1.0
                # Funnel narrows smoothly as air/debris accelerates into the turbo intake nozzle!
                rad = (0.28 * (1.0 - 0.88 * u)) * (0.65 + 0.35 * ((idx % 3) / 2.0))
                ang = idx * 1.35 + u * 8.5 + (f - 1028) * 0.22
                pt = p_src.lerp(p_noz, u * u * 0.4 + u * 0.6) + v_right * (math.cos(ang) * rad) + v_up * (math.sin(ang) * rad)
                if kind == "wind":
                    _kf_obj(vobj, f, loc=pt, rot=(v_rot.x, v_rot.y, v_rot.z), scl=(1.0, 0.7 + 0.7 * u, 1.0))
                else:
                    _kf_obj(vobj, f, loc=pt, rot=(f * 0.42 + idx, f * 0.31, f * 0.25), scl=1.0)
            _kf_obj(vobj, 1105, loc=(0, 0, -4.0), scl=0.001)
            _kf_obj(vobj, TOTAL_FRAMES, loc=(0, 0, -4.0), scl=0.001)

    # --- G. CREDENZA TEAL VASE & BOOKS (Knocked off by bucking vacuum in Shot 13 f=1180!) ---
    vase = props["vase"]
    _kf_obj(vase, 1, loc=(-2.90, 2.02, 0.83), rot=(0, 0, 0))
    _kf_obj(vase, 1178, loc=(-2.90, 2.02, 0.83), rot=(0, 0, 0))
    for f in range(1179, 1198):
        u = (f - 1179) / 18.0
        _kf_obj(vase, f, loc=(_lerp(-2.90, -2.18, u), _lerp(2.02, 1.85, u), _lerp(0.83, 0.068, u * u)), rot=(math.radians(90.0 * u), 0.0, math.radians(65.0 * u)))
    _kf_obj(vase, TOTAL_FRAMES, loc=(-2.18, 1.85, 0.068), rot=(math.radians(90.0), 0.0, math.radians(65.0)))

    for bi, bk in enumerate(props["books"]):
        y0 = 1.50 + bi * 0.042
        _kf_obj(bk, 1, loc=(-2.92, y0, 0.83), rot=(0, 0, 0))
        if bi < 3:
            _kf_obj(bk, 1178, loc=(-2.92, y0, 0.83), rot=(0, 0, 0))
            tx = -2.15 + bi * 0.24
            ty = 1.05 - bi * 0.28
            for f in range(1179, 1199):
                u = (f - 1179) / 19.0
                _kf_obj(bk, f, loc=(_lerp(-2.92, tx, u), _lerp(y0, ty, u), _lerp(0.83, 0.022, u * u) + 0.10 * math.sin(u * math.pi)),
                        rot=(math.radians(90.0 * u), math.radians(15.0 * bi * u), math.radians(40.0 * bi * u)))
            _kf_obj(bk, TOTAL_FRAMES, loc=(tx, ty, 0.022), rot=(math.radians(90.0), 0.0, math.radians(40.0 * bi)))

    # --- H. FRONT DOOR, BRASS DOORKNOB & OWNER (Shots 14B, 15, 16, 17, 18!) ---
    door_h = env["door_hinge"]
    knob_p = env["knob_pivot"]
    owner = props["owner"]
    bag = props["owner_bag"]

    _kf_obj(knob_p, 1, rot=(0, 0, 0))
    _kf_obj(knob_p, 1265, rot=(0, 0, 0))
    for f in range(1266, 1297):
        u = _smoothstep((f - 1266) / 14.0) if f <= 1280 else _smoothstep((1296 - f) / 16.0)
        _kf_obj(knob_p, f, rot=(math.radians(-38.0 * u), 0, 0))
    _kf_obj(knob_p, TOTAL_FRAMES, rot=(0, 0, 0))

    # Front door swings WIDE open FIRST (f 1358..1390 -> stays open at -82 deg!)
    _kf_obj(door_h, 1, rot=(0, 0, 0))
    _kf_obj(door_h, 1357, rot=(0, 0, 0))
    for f in range(1358, 1391):
        u = _smoothstep((f - 1358) / 32.0)
        _kf_obj(door_h, f, rot=(0, 0, math.radians(-82.0 * u)))
    _kf_obj(door_h, TOTAL_FRAMES, rot=(0, 0, math.radians(-82.0)))

    # Owner steps cleanly across ALREADY-OPEN threshold (f 1388..1418 -> ZERO door clipping!) & freezes!
    _kf_obj(owner, 1, loc=(-3.85, 0.08, 0.0), rot=(0, 0, 0))
    _kf_obj(owner, 1387, loc=(-3.85, 0.08, 0.0), rot=(0, 0, 0))
    for f in range(1388, 1419):
        u = _smoothstep((f - 1388) / 30.0)
        step_bob = 0.015 * abs(math.sin(u * math.pi * 2.0))
        _kf_obj(owner, f, loc=(_lerp(-3.85, -2.76, u), 0.08, step_bob), rot=(0, 0, math.radians(-6.0 * u)))
    _kf_obj(owner, TOTAL_FRAMES, loc=(-2.76, 0.08, 0.0), rot=(0, 0, math.radians(-6.0)))

    # Grocery bag drops 6.5cm in stunned comedic disbelief (f 1418..1434)!
    _kf_obj(bag, 1, loc=(0.08, -0.27, 0.62), rot=(0, 0, 0))
    _kf_obj(bag, 1417, loc=(0.08, -0.27, 0.62), rot=(0, 0, 0))
    for f in range(1418, 1435):
        u = _ease_out((f - 1418) / 14.0)
        _kf_obj(bag, f, loc=(0.08, -0.27, _lerp(0.62, 0.555, u)), rot=(math.radians(8.0 * u), math.radians(6.0 * u), 0))
    _kf_obj(bag, TOTAL_FRAMES, loc=(0.08, -0.27, 0.555), rot=(math.radians(8.0), math.radians(6.0), 0))

    # --- I. HERO FINAL PAPER TOWEL SHEET DRIFTING SOFTLY ONTO TOP OF MILO'S CROWN (Shot 18: f 1536..1584!) ---
    # Dynamically measure Milo's EXACT evaluated head bone crown at f=1555 so sheet rests cleanly ON TOP (ZERO skull clip!)
    h_sheet = props["head_sheet"]
    milo_head_top = Vector((-0.94, -0.31, 0.482))
    if cat is not None:
        bpy.context.scene.frame_set(1555)
        bpy.context.view_layer.update()
        rig = cat["rig"]
        hb = rig.pose.bones.get("head")
        if hb:
            head_w = rig.matrix_world @ (0.5 * (hb.head + hb.tail))
            # Rest gently on top of fur crown (+0.072m above skull center, slightly tilted over left ear like a tiny napkin!)
            milo_head_top = Vector((head_w.x + 0.012, head_w.y + 0.008, head_w.z + 0.076))
            print(f"Measured Milo head crown at f=1555 -> paper towel lands cleanly at {tuple(round(c, 3) for c in milo_head_top)}")

    _kf_obj(h_sheet, 1, loc=(milo_head_top.x, milo_head_top.y, -3.0), scl=0.001)
    _kf_obj(h_sheet, 1535, loc=(milo_head_top.x, milo_head_top.y, -3.0), scl=0.001)
    for f in range(1536, 1556):
        u = (f - 1536) / 19.0
        sway_x = 0.042 * math.sin(u * math.pi * 2.0) * (1.0 - u)
        sway_y = 0.028 * math.cos(u * math.pi * 1.5) * (1.0 - u)
        z_cur = _lerp(0.92, milo_head_top.z, u)
        _kf_obj(
            h_sheet, f,
            loc=(milo_head_top.x + sway_x, milo_head_top.y + sway_y, z_cur),
            rot=(math.radians(16.0 * math.sin(u * 5.0) * (1.0 - u)) + 0.14, math.radians(12.0 * math.cos(u * 4.0) * (1.0 - u)) - 0.10, 0.35),
            scl=1.0,
        )
    _kf_obj(h_sheet, TOTAL_FRAMES, loc=milo_head_top, rot=(0.14, -0.10, 0.35), scl=1.0)

    # Set CONSTANT interpolation right before teleport-show/hide frames so zero objects streak up from underground!
    teleport_frames = {879, 880, 981, 1001, 917, 927, 937, 1027, 1104, 1535}
    for obj in [mug, soil, crings, h_sheet] + shards + props["towel_ribbons"] + vortex_objs:
        for fc in get_action_fcurves(obj):
            for kp in fc.keyframe_points:
                if int(round(kp.co.x)) in teleport_frames:
                    kp.interpolation = 'CONSTANT'


# =============================================================================
# 4. MASTER CINEMA CAMERA & DYNAMIC ACT LIGHTING MOODS
# =============================================================================
def animate_camera_and_lighting(env):
    """Animate master camera across all 18 shots (clean cuts, smooth dollies, DoF) + Act lighting mood shifts."""
    cam_d = bpy.data.cameras.new("Film_Camera_Data")
    cam_d.sensor_width = 36.0
    cam_d.clip_start = 0.05
    cam_d.clip_end = 100.0
    cam_d.dof.use_dof = True
    cam_obj = bpy.data.objects.new("Film_Camera", cam_d)
    bpy.context.scene.collection.objects.link(cam_obj)
    bpy.context.scene.camera = cam_obj
    cam_obj.rotation_mode = 'QUATERNION'

    lights = env["lights"]
    mood_presets = {
        # (sun, east_fill, north_fill, kit_warm, living_fill, floor_bounce, door_flood, east_color)
        "act1_warm":  (12.5, 145.0,  88.0,  75.0, 52.0, 40.0,  50.0, (1.00, 0.90, 0.74)),
        "act2_turn":  ( 4.8,  78.0,  58.0,  45.0, 24.0, 14.0,  40.0, (0.76, 0.84, 1.00)),
        "act2_fight": ( 2.2,  54.0,  46.0,  52.0, 16.0, 10.0,  40.0, (0.64, 0.76, 1.00)),
        "act3_door":  (11.5, 138.0,  86.0,  75.0, 48.0, 42.0, 580.0, (1.00, 0.91, 0.75)),
    }

    cut_end_frames = set()
    for s in SHOTS:
        f0, f1 = s["f_start"], s["f_end"]
        cut_end_frames.add(f1)
        p0, p1 = Vector(s["cam_pos_0"]), Vector(s["cam_pos_1"])
        t0, t1 = Vector(s["cam_tgt_0"]), Vector(s["cam_tgt_1"])
        r0, r1 = math.radians(s["roll_0"]), math.radians(s["roll_1"])
        lens = s["lens"]
        fstop = s["fstop"]

        # Lighting mood preset for this shot (golden afternoon -> cool blue+crimson combat -> warm doorway relief!)
        sun_e, ef_e, nf_e, kw_e, lf_e, fb_e, df_e, ef_col = mood_presets[s["mood"]]
        for f_k in (f0, f1):
            for lkey, val in [
                ("sun", sun_e), ("east_fill", ef_e), ("north_fill", nf_e),
                ("kit_warm", kw_e), ("living_fill", lf_e), ("floor_bounce", fb_e), ("door_flood", df_e),
            ]:
                if lkey in lights:
                    lights[lkey].data.energy = val
                    lights[lkey].data.keyframe_insert("energy", frame=f_k)
            lights["east_fill"].data.color = ef_col
            lights["east_fill"].data.keyframe_insert("color", frame=f_k)

        # Smooth camera animation inside the shot (every frame baked cleanly for exact look-at & DoF distance!)
        n_f = max(1, f1 - f0)
        for f in range(f0, f1 + 1):
            u = _smoothstep((f - f0) / n_f)
            # Special tilt timing in Shot 10: hold calm on Milo's mug push until f=854, then tilt fast down with falling mug!
            if s["id"] == "S10":
                u = 0.0 if f < 854 else _smoothstep((f - 854) / 26.0)
            pos = p0.lerp(p1, u)
            tgt = t0.lerp(t1, u)
            roll = _lerp(r0, r1, u)

            q = look_at_quat(pos, tgt)
            if abs(roll) > 1e-5:
                q = q @ Euler((0.0, 0.0, roll), 'XYZ').to_quaternion()

            cam_obj.location = pos
            cam_obj.rotation_quaternion = q
            cam_obj.keyframe_insert("location", frame=f)
            cam_obj.keyframe_insert("rotation_quaternion", frame=f)

            cam_d.lens = lens
            cam_d.dof.aperture_fstop = fstop if fstop else 8.0
            cam_d.dof.focus_distance = max(0.25, (tgt - pos).length)
            cam_d.keyframe_insert("lens", frame=f)
            cam_d.dof.keyframe_insert("aperture_fstop", frame=f)
            cam_d.dof.keyframe_insert("focus_distance", frame=f)

    # Mark cut-boundary frames CONSTANT on camera & lights so motion blur NEVER streaks across a cut!
    for id_b in [cam_obj, cam_d] + [l.data for l in lights.values()]:
        for fc in get_action_fcurves(id_b):
            for kp in fc.keyframe_points:
                if int(round(kp.co.x)) in cut_end_frames:
                    kp.interpolation = 'CONSTANT'

    return cam_obj


def build_and_choreograph_film(fur_count=65000):
    """Build all assets & choreograph the complete 66-second 18-shot film in the current scene."""
    from src.common.blender_utils import clear_scene, configure_cycles_metal
    from src.assets.environment import create_environment
    from src.assets.props import create_props
    from src.assets.cat import create_cat
    from src.assets.vacuum import create_vacuum

    clear_scene()
    configure_cycles_metal(width=1920, height=1080, samples=40, motion_blur=False, shutter=0.45, fps=24)
    bpy.context.scene.render.use_persistent_data = True
    bpy.context.scene.frame_start = 1
    bpy.context.scene.frame_end = TOTAL_FRAMES

    env = create_environment()
    props = create_props()
    cat = create_cat(fur_count=fur_count)
    vac = create_vacuum()

    print("Animating Milo the cat...")
    animate_cat_film(cat)
    print("Animating ROBO-V9 vacuum...")
    animate_vacuum_film(vac)
    print("Animating destructible props, door, and owner...")
    animate_props_and_env(env, props, cat=cat)
    print("Animating master camera & dynamic lighting...")
    cam = animate_camera_and_lighting(env)

    bpy.context.scene.frame_set(1)
    bpy.context.view_layer.update()
    return {"env": env, "props": props, "cat": cat, "vac": vac, "cam": cam}
