"""
Master Film Scene Builder for "Will Smith Eating Spaghetti" (576 frames @ 24 fps = 24.0s).
Assembles:
  - Full rigged Will Smith (head, hair, eyes, teeth, tongue, body, shirt, hands, watch, IK)
  - Candlelit Italian trattoria set, ceramic bowl, pasta bed, silver fork, wine, candle, steam
  - Dynamic PC2-cached hero spaghetti strands (winding, lifting, hanging, bite, whipping slurp)
  - Clinging marinara tomato globs, falling sauce teardrop, and tiny lip-corner sauce dab
  - Complete frame-by-frame character animation, eye saccades, real circular chewing,
    candlelight flicker, and 5 marker-bound cinematic cameras with shallow DOF!

Saves master animated scene to scene/will_spaghetti_master.blend and optionally renders
a 10-beat keyframe proof gallery to previews/beats/ for instant visual verification!
"""

import os
import sys
import math
import argparse
import numpy as np
import bpy
import bmesh
from mathutils import Vector, Matrix, Euler

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from timeline import (
    FPS, NUM_FRAMES, SHOTS, BOWL_CENTER, TABLE_Z, HEAD_EYE_REST,
    eval_fork_state, eval_mouth_world_pos, fork_basis,
    clamp01, smootherstep, smoothstep, ease_in_out, lerp,
)
from will_body import build_complete_will_smith, WRIST_L, WRIST_R
from trattoria_set import (
    build_complete_trattoria,
    create_spaghetti_material,
    create_marinara_material,
)


def build_dynamic_spaghetti_objects(cache_dir="cache"):
    """
    Create Hero_DynamicSpaghetti mesh with native Blender MESH_CACHE (PC2) modifier,
    plus the 6 clinging marinara tomato globs and 1 falling marinara teardrop!
    """
    topo_path = os.path.abspath(os.path.join(cache_dir, "hero_spaghetti_topo.npz"))
    pc2_path = os.path.abspath(os.path.join(cache_dir, "hero_spaghetti.pc2"))
    data = np.load(topo_path)
    rest_verts = data["rest_verts"]
    quads = data["quads"]
    tris = data["tris"]
    drop_traj = data["drop_traj"]
    glob_traj = data["glob_traj"]

    bm = bmesh.new()
    bm_verts = [bm.verts.new((float(v[0]), float(v[1]), float(v[2]))) for v in rest_verts]
    bm.verts.ensure_lookup_table()
    for q in quads:
        bm.faces.new((bm_verts[q[0]], bm_verts[q[1]], bm_verts[q[2]], bm_verts[q[3]]))
    for t in tris:
        bm.faces.new((bm_verts[t[0]], bm_verts[t[1]], bm_verts[t[2]]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)

    mesh = bpy.data.meshes.new("Hero_DynamicSpaghetti_Mesh")
    bm.to_mesh(mesh)
    bm.free()
    mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))

    spag_obj = bpy.data.objects.new("Hero_DynamicSpaghetti", mesh)
    bpy.context.collection.objects.link(spag_obj)
    spag_obj.data.materials.append(create_spaghetti_material())

    # Attach native PC2 Mesh Cache modifier (supports Cycles motion blur automatically!)
    mc = spag_obj.modifiers.new("SpaghettiCache", 'MESH_CACHE')
    mc.cache_format = 'PC2'
    mc.filepath = pc2_path
    mc.frame_start = 1.0
    mc.frame_scale = 1.0
    mc.play_mode = 'SCENE'
    mc.interpolation = 'LINEAR'

    marinara_mat = create_marinara_material()

    # Hero falling marinara teardrop (elongated liquid drop!)
    bm_d = bmesh.new()
    bmesh.ops.create_uvsphere(bm_d, u_segments=16, v_segments=12, radius=1.0)
    for v in bm_d.verts:
        # Teardrop taper at top (+Z)
        if v.co.z > 0:
            v.co.x *= (1.0 - 0.55 * v.co.z)
            v.co.y *= (1.0 - 0.55 * v.co.z)
            v.co.z *= 1.65
    dmesh = bpy.data.meshes.new("MarinaraDrop_Mesh")
    bm_d.to_mesh(dmesh); bm_d.free()
    dmesh.polygons.foreach_set("use_smooth", [True] * len(dmesh.polygons))
    drop_obj = bpy.data.objects.new("Hero_MarinaraDrop", dmesh)
    bpy.context.collection.objects.link(drop_obj)
    drop_obj.data.materials.append(marinara_mat)

    # 6 clinging irregular tomato/marinara chunks on the wound forkful!
    globs = []
    for g in range(6):
        bm_g = bmesh.new()
        bmesh.ops.create_icosphere(bm_g, subdivisions=2, radius=1.0)
        for v in bm_g.verts:
            jag = 1.0 + 0.25 * math.sin(v.co.x * 5.0 + g) * math.cos(v.co.y * 5.0 - g * 1.3)
            v.co *= jag
        gm = bpy.data.meshes.new(f"ClingSauceGlob_{g}_Mesh")
        bm_g.to_mesh(gm); bm_g.free()
        gm.polygons.foreach_set("use_smooth", [True] * len(gm.polygons))
        go = bpy.data.objects.new(f"Hero_SauceGlob_{g}", gm)
        bpy.context.collection.objects.link(go)
        go.data.materials.append(marinara_mat)
        globs.append(go)

    # Keyframe falling teardrop & clinging globs across all 576 frames!
    for fi in range(NUM_FRAMES):
        f = fi + 1
        dx, dy, dz, dr = drop_traj[fi]
        drop_obj.location = (float(dx), float(dy), float(dz))
        drop_obj.scale = (float(dr), float(dr), float(dr))
        drop_obj.keyframe_insert(data_path="location", frame=f)
        drop_obj.keyframe_insert(data_path="scale", frame=f)

        for g in range(6):
            gx, gy, gz, gr = glob_traj[fi, g]
            globs[g].location = (float(gx), float(gy), float(gz))
            globs[g].scale = (float(gr), float(gr), float(gr * 0.72))
            globs[g].keyframe_insert(data_path="location", frame=f)
            globs[g].keyframe_insert(data_path="scale", frame=f)

    return spag_obj, drop_obj, globs


def build_lip_sauce_dab(will):
    """
    Create a charming, authentic tiny glistening dab of deep ruby marinara sauce
    parented cleanly to Will's Head bone right near his lower-right lip corner!
    Appears right as the whipped slurp strand vanishes past his lips (frame 364)!
    """
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1.0)
    for v in bm.verts:
        v.co.x *= 0.0020
        v.co.y *= 0.0010
        v.co.z *= 0.0015
    mesh = bpy.data.meshes.new("LipSauceDab_Mesh")
    bm.to_mesh(mesh); bm.free()
    mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))
    dab = bpy.data.objects.new("Hero_LipSauceDab", mesh)
    bpy.context.collection.objects.link(dab)
    dab.data.materials.append(create_marinara_material())

    arm_obj = will["rig"]
    bpy.context.view_layer.update()
    bone_tail_mat = arm_obj.matrix_world @ arm_obj.pose.bones["Head"].matrix.copy()
    bone_tail_mat.translation = arm_obj.matrix_world @ arm_obj.pose.bones["Head"].tail

    dab.parent = arm_obj
    dab.parent_type = 'BONE'
    dab.parent_bone = "Head"
    dab.matrix_parent_inverse = bone_tail_mat.inverted()
    # Seated neatly on his right lower lip corner edge (tiny natural marinara trace!)
    dab.location = Vector((HEAD_EYE_REST[0] - 0.0285, HEAD_EYE_REST[1] - 0.0940, HEAD_EYE_REST[2] - 0.0685))

    # Pop in subtly right at frame 364 (end of slurp!) and remain smoothly through Shot 4 & Shot 5!
    dab.scale = (0.001, 0.001, 0.001)
    dab.keyframe_insert(data_path="scale", frame=1)
    dab.keyframe_insert(data_path="scale", frame=362)
    dab.scale = (1.0, 1.0, 1.0)
    dab.keyframe_insert(data_path="scale", frame=365)
    dab.keyframe_insert(data_path="scale", frame=NUM_FRAMES)
    return dab


def compute_hand_grip_pose_for_fork(fpos, faxis, fspin, hand_rest_mat):
    """
    Compute natural, anatomically relaxed World-Space wrist location & orientation
    for IK_Target_Hand_R so that:
      - Will's right elbow stays comfortably LOW & relaxed (NEVER chicken-winging up!)
      - Forearm -> wrist -> hand aligns cleanly (<18 deg natural wrist bend, ZERO gooseneck!)
      - Natural semi-pronated pencil/fork grip so curled fingers cradle the fork at +0.105m
        and the silver handle butt glides cleanly past the thumb-index web (NEVER poking through
        the back of his hand in ANY shot!)
    """
    fa = Vector(faxis).normalized()
    grip_pt = Vector(fpos) + fa * 0.105

    # Approximate relaxed low-elbow anchor on Will's right side so hand aligns organically with forearm!
    approx_elbow = Vector((-0.305, 0.235, 0.745))
    fore_dir = (grip_pt - approx_elbow).normalized()

    # Keep hand forward cleanly aligned with forearm -> grip direction (clamp steep pitch so wrist never kinks!)
    h_fwd = fore_dir.copy()
    h_fwd.z = max(-0.15, min(0.52, h_fwd.z * 0.85))
    h_fwd.normalize()

    # Semi-pronated natural fork-holding back-of-hand normal: outward-right (-X) & gently upward (+Z)!
    # When tines angle up (Shot 5 gesture, fa.z < 0), rotate palm slightly more inward/upward naturally!
    supin = clamp01((-fa.z - 0.10) / 0.55)
    up_hint = Vector((-0.78, -0.14 - 0.18 * supin, 0.61 - 0.35 * supin)).normalized()

    # Hand_R Blender bone convention:
    #   +Y = h_fwd (wrist -> fingertips)
    #   +Z = h_up  (back of hand)
    #   +X = h_fwd x h_up (toward PINKY; -X = toward THUMB!)
    bx = h_fwd.cross(up_hint)
    if bx.length < 1e-4:
        bx = Vector((0, 0, -1))
    bx.normalize()
    h_up = bx.cross(h_fwd).normalized()

    # Place wrist so curled index/middle/thumb pinch center lands snugly on grip_pt
    # while back of hand (+h_up) sits completely clear to the outward-right of the handle shaft!
    wrist_pos = grip_pt - h_fwd * 0.094 + h_up * 0.024 + bx * 0.014

    rot_m = Matrix((bx, h_fwd, h_up)).transposed()  # columns = [X, Y, Z]
    return wrist_pos, rot_m.to_euler('XYZ')


def animate_complete_film(will, tratt):
    """
    Keyframe ALL 576 frames of Will Smith's expressive acting, living breathing,
    exact fork grip & finger twirl rolling, eye saccades, blinks, slurp,
    4-cycle asymmetric real chewing, bliss reaction, radiant grin, candlelight flicker,
    and 5 cinema cameras!
    """
    rig = will["rig"]
    hp = will["head_parts"]
    head_obj = hp["head"]
    sks = head_obj.data.shape_keys.key_blocks
    fork = tratt["fork"]
    ik_R = will["ik_targets"]["hand_R"]
    ik_L = will["ik_targets"]["hand_L"]
    pole_R = will["ik_targets"]["pole_R"]
    hand_rest_R = will["finger_data"]["R"]["hand_rest_matrix"]
    hand_rest_L = will["finger_data"]["L"]["hand_rest_matrix"]
    candle_light = tratt["table_props"]["candle_light"]
    flame_obj = tratt["table_props"]["flame"]

    # Set Euler rotation mode on all animated pose bones
    anim_bones = [
        "Spine", "Chest", "Neck", "Head",
        "Thumb1_R", "Thumb2_R", "Thumb3_R",
        "Index1_R", "Index2_R", "Index3_R",
        "Middle1_R", "Middle2_R", "Middle3_R",
        "Ring1_R", "Ring2_R", "Ring3_R",
        "Pinky1_R", "Pinky2_R", "Pinky3_R",
        "Thumb1_L", "Index1_L", "Index2_L", "Middle1_L", "Middle2_L", "Ring1_L", "Pinky1_L",
    ]
    for bn in anim_bones:
        rig.pose.bones[bn].rotation_mode = 'XYZ'

    # Blink frame centers (crisp 6-frame natural human blinks!)
    blink_frames = [18, 94, 162, 224, 328, 476, 536]

    def blink_pulse(f):
        val = 0.0
        for bf in blink_frames:
            d = abs(f - bf)
            if d < 4.0:
                val = max(val, math.cos(d / 4.0 * 0.5 * math.pi) ** 1.6)
        return val

    # Step through every frame (step=1 for silky motion & exact sync!)
    for f in range(1, NUM_FRAMES + 1):
        t_sec = (f - 1) / FPS

        # ------------------------------------------------------------
        # 1. HERO FORK & LOCKED RIGHT-HAND IK + FINGER TWIRL ROLL!
        # ------------------------------------------------------------
        fs = eval_fork_state(f)
        fpos = fs["pos"]
        faxis = fs["axis"]
        fspin = fs["spin"]
        R_f = fork_basis(faxis, fspin)
        m_f = Matrix((
            (R_f[0, 0], R_f[0, 1], R_f[0, 2], fpos[0]),
            (R_f[1, 0], R_f[1, 1], R_f[1, 2], fpos[1]),
            (R_f[2, 0], R_f[2, 1], R_f[2, 2], fpos[2]),
            (0.0, 0.0, 0.0, 1.0),
        ))
        fork.location = m_f.to_translation()
        fork.rotation_mode = 'XYZ'
        fork.rotation_euler = m_f.to_euler('XYZ')
        fork.keyframe_insert("location", frame=f)
        fork.keyframe_insert("rotation_euler", frame=f)

        # Drive Right Hand IK directly from fork handle!
        w_pos, w_rot = compute_hand_grip_pose_for_fork(fpos, faxis, fspin, hand_rest_R)
        # Subtle expressive wrist roll oscillation during Shot 2 fork winding!
        if 108 <= f <= 194:
            u_w = (f - 108.0) / 86.0
            roll_osc = math.radians(12.0) * math.sin(u_w * 3.0 * 2.0 * math.pi)
            w_rot.y += roll_osc
        ik_R.location = w_pos
        ik_R.rotation_euler = w_rot
        ik_R.keyframe_insert("location", frame=f)
        ik_R.keyframe_insert("rotation_euler", frame=f)

        # Keep right elbow pole naturally LOW & relaxed at rib height (prevents chicken-wing lifting!)
        lift_h = clamp01((w_pos.z - 0.85) / 0.25)
        pole_R.location = Vector((-0.56, 0.36 - 0.08 * lift_h, 0.42 + 0.16 * lift_h))
        pole_R.keyframe_insert("location", frame=f)

        # Curl right hand fingers snugly into a realistic fork pinch-grip + rolling twirl motion!
        twirl_roll = 0.0
        if 108 <= f <= 194:
            u_w = (f - 108.0) / 86.0
            twirl_roll = math.sin(u_w * 3.0 * 2.0 * math.pi)
        # Finger flexion (local +X curls finger inward toward palm; check: bone +Y along finger, +Z back of hand -> +X curls down into palm!)
        # Wait: verify X sign: right-hand rule around +X rotates +Y -> +Z (back of hand)! So NEGATIVE X curls inward toward palm!
        curl_sgn = -1.0
        rig.pose.bones["Index1_R"].rotation_euler  = (curl_sgn * math.radians(38 + 10 * twirl_roll), 0, 0)
        rig.pose.bones["Index2_R"].rotation_euler  = (curl_sgn * math.radians(42 - 8 * twirl_roll), 0, 0)
        rig.pose.bones["Index3_R"].rotation_euler  = (curl_sgn * math.radians(24), 0, 0)
        rig.pose.bones["Middle1_R"].rotation_euler = (curl_sgn * math.radians(46 - 8 * twirl_roll), 0, 0)
        rig.pose.bones["Middle2_R"].rotation_euler = (curl_sgn * math.radians(48 + 6 * twirl_roll), 0, 0)
        rig.pose.bones["Middle3_R"].rotation_euler = (curl_sgn * math.radians(26), 0, 0)
        rig.pose.bones["Ring1_R"].rotation_euler   = (curl_sgn * math.radians(58), 0, 0)
        rig.pose.bones["Ring2_R"].rotation_euler   = (curl_sgn * math.radians(55), 0, 0)
        rig.pose.bones["Ring3_R"].rotation_euler   = (curl_sgn * math.radians(30), 0, 0)
        rig.pose.bones["Pinky1_R"].rotation_euler  = (curl_sgn * math.radians(62), 0, 0)
        rig.pose.bones["Pinky2_R"].rotation_euler  = (curl_sgn * math.radians(54), 0, 0)
        rig.pose.bones["Pinky3_R"].rotation_euler  = (curl_sgn * math.radians(28), 0, 0)
        rig.pose.bones["Thumb1_R"].rotation_euler  = (math.radians(-16 + 12 * twirl_roll), math.radians(-12), math.radians(18))
        rig.pose.bones["Thumb2_R"].rotation_euler  = (math.radians(-22 - 8 * twirl_roll), 0, 0)
        rig.pose.bones["Thumb3_R"].rotation_euler  = (math.radians(-16), 0, 0)

        # Left hand resting naturally on table near bowl/wine glass, subtle appreciative lift in Shot 4-5!
        l_base = Vector((0.205, 0.085, 0.782))
        l_lift = ease_in_out(f, 410, 450) * (1.0 - ease_in_out(f, 540, 576))
        ik_L.location = l_base + Vector((-0.025 * l_lift, -0.020 * l_lift, 0.055 * l_lift + 0.002 * math.sin(t_sec * 1.7)))
        l_eul = hand_rest_L.to_euler('XYZ')
        l_eul.x += math.radians(14.0 * l_lift)
        ik_L.rotation_euler = l_eul
        ik_L.keyframe_insert("location", frame=f)
        ik_L.keyframe_insert("rotation_euler", frame=f)

        # Natural relaxed curl on left fingers
        for fn, ang_c in [("Index1_L", 16), ("Index2_L", 18), ("Middle1_L", 20), ("Middle2_L", 22),
                          ("Ring1_L", 25), ("Pinky1_L", 28), ("Thumb1_L", 10)]:
            rig.pose.bones[fn].rotation_euler = (-math.radians(ang_c), 0, 0)

        # ------------------------------------------------------------
        # 2. LIVING SPINE, BREATHING, NECK & HEAD CHOREOGRAPHY!
        #    Remember: +X pitches FORWARD / looks DOWN toward bowl!
        #              -X pitches BACKWARD / lifts chin UP!
        #              +Z turns head to Will's LEFT (+X); -Z turns to Will's RIGHT (-X)!
        # ------------------------------------------------------------
        breath = math.sin(t_sec * 1.65)  # natural calm breathing ~0.26 Hz

        # Spine lean forward (degrees, +X = leaning toward table!)
        if f < 217:
            spine_x = 4.0 + 1.8 * ease_in_out(f, 55, 110)
        elif f < 268:
            spine_x = lerp(5.8, 7.5, ease_in_out(f, 225, 268))
        elif f < 312:
            spine_x = lerp(7.5, 8.2, ease_in_out(f, 268, 286))
        elif f < 340:
            spine_x = lerp(8.2, 4.8, ease_in_out(f, 308, 336))
        elif f < 370:
            spine_x = lerp(4.8, 5.6, ease_in_out(f, 337, 355))
        elif f < 470:
            spine_x = lerp(5.6, 1.5, ease_in_out(f, 375, 435))
        else:
            spine_x = lerp(1.5, 5.2, ease_in_out(f, 535, 576))

        # Head pitch (hx), roll/tilt (hy), yaw (hz) in degrees!
        hx, hy, hz = 0.0, 0.0, 0.0
        if f <= 108:
            # Shot 1: Admiring steaming bowl, warm aroma inhale tilt (f=34..58), then focuses down on pasta!
            inhale_arc = math.sin(math.pi * clamp01((f - 30.0) / 34.0)) if 30 <= f <= 64 else 0.0
            hx = 8.5 - 5.5 * inhale_arc + 3.5 * ease_in_out(f, 64, 108)
            hy = -3.0 + 5.5 * inhale_arc
            hz = -5.0 + 3.0 * math.sin(t_sec * 0.9)
        elif f <= 216:
            # Shot 2: Focused happily watching fork twirl in bowl, gentle subtle rhythmic head groove!
            hx = 12.0 - 4.0 * ease_in_out(f, 192, 216)
            hy = -3.5 + 2.2 * math.sin((f - 108) * 0.14)
            hz = -4.0 + 2.5 * math.cos((f - 108) * 0.09)
        elif f <= 336:
            # Shot 3: Head rises tracking lifted fork, leans warmly into wide bite, pulls slightly back as fork exits!
            hx = lerp(8.0, 2.5, ease_in_out(f, 216, 266))
            hx += 2.5 * ease_in_out(f, 266, 288) - 2.0 * ease_in_out(f, 298, 332)
            hy = lerp(-2.0, 4.5, ease_in_out(f, 235, 286)) - 2.5 * ease_in_out(f, 300, 334)
            hz = lerp(-4.0, -7.5, ease_in_out(f, 216, 268)) + 3.5 * ease_in_out(f, 295, 334)
        elif f <= 468:
            # Shot 4: Playful tilt during slurp -> concentrated chew 1 -> surprised lift chew 2 ->
            # DEEP SOULFUL BLISSFUL SLOW NOD chew 3 -> gentle settle!
            if f <= 368:
                # Slurp tilt & slight pull-up at end of slurp!
                u_sl = clamp01((f - 337.0) / 30.0)
                hx = 4.5 - 4.0 * smoothstep(u_sl)
                hy = 3.0 - 6.0 * math.sin(math.pi * u_sl)
                hz = -4.0 + 2.0 * u_sl
            else:
                # 4-beat emotional chew arc!
                # Chew 1 (368..392): thoughtful tilt
                # Chew 2 (392..416): flavor surprise head lift (-X)
                # Chew 3 (416..450): slow soulful bliss nod (+X down -> -X up -> +X down)!
                t_c = f - 368.0
                surprise = ease_in_out(f, 392, 406) * (1.0 - ease_in_out(f, 412, 424))
                bliss_nod = (
                    math.sin((f - 416.0) * 0.19) * 8.5 * ease_in_out(f, 415, 424) * (1.0 - ease_in_out(f, 452, 466))
                )
                hx = 1.5 - 5.5 * surprise - 4.0 * ease_in_out(f, 414, 434) * (1.0 - ease_in_out(f, 454, 468)) + bliss_nod
                hy = 4.5 * ease_in_out(f, 368, 386) - 9.5 * ease_in_out(f, 414, 436) + 4.0 * ease_in_out(f, 452, 468)
                hz = -5.5 * (1.0 - ease_in_out(f, 445, 468)) - 3.5 * ease_in_out(f, 445, 468)
        else:
            # Shot 5: Locks right onto camera with radiant Will Smith grin + charismatic DOUBLE NOD + leans back for bite 2!
            # Double nod at f = 496..538!
            nod = 0.0
            if 494 <= f <= 540:
                u_n = (f - 494.0) / 46.0
                nod = 8.0 * math.sin(u_n * 2.0 * 2.0 * math.pi) * math.sin(math.pi * u_n)
            lean_next = ease_in_out(f, 544, 576)
            hx = -1.5 + nod + 9.5 * lean_next
            hy = -4.5 * (1.0 - lean_next) + 2.5 * math.sin((f - 469) * 0.09)
            hz = -6.5 * (1.0 - 0.35 * lean_next)

        rig.pose.bones["Spine"].rotation_euler = (math.radians(spine_x + 0.45 * breath), 0.0, math.radians(-1.5))
        rig.pose.bones["Chest"].rotation_euler = (math.radians(-0.5 * breath), 0.0, 0.0)
        rig.pose.bones["Neck"].rotation_euler  = (math.radians(hx * 0.42), math.radians(hy * 0.35), math.radians(hz * 0.40))
        rig.pose.bones["Head"].rotation_euler  = (math.radians(hx * 0.58), math.radians(hy * 0.65), math.radians(hz * 0.60))

        for bn in anim_bones:
            rig.pose.bones[bn].keyframe_insert("rotation_euler", frame=f)

        # ------------------------------------------------------------
        # 3. EXPRESSIVE WILL SMITH FACIAL ACTING (Shape Keys + Jaw + Eyes!)
        # ------------------------------------------------------------
        jaw_open = 0.0
        smile_wide = 0.0
        smile_soft = 0.0
        lips_purse = 0.0
        lips_close = 0.0
        chew_L = 0.0
        chew_R = 0.0
        blink = blink_pulse(f)
        squint = 0.0
        brow_up = 0.0
        brow_knit = 0.0
        nostril_flare = 0.0

        # Eye gaze (pitch_deg: + = down, - = up; yaw_deg: - = right / camera-left, + = left / camera-right)
        eye_pitch = 0.0
        eye_yaw = 0.0

        if f <= 108:
            # Shot 1: Anticipation & savory aroma inhale!
            inhale = math.sin(math.pi * clamp01((f - 32.0) / 30.0)) if 32 <= f <= 62 else 0.0
            nostril_flare = 0.85 * inhale
            blink = max(blink, 0.94 * smoothstep(clamp01((f - 34.0) / 8.0)) * (1.0 - smoothstep(clamp01((f - 52.0) / 9.0))) if 34 <= f <= 61 else 0.0)
            smile_soft = 0.52 + 0.32 * inhale + 0.18 * ease_in_out(f, 65, 102)
            squint = 0.16 + 0.35 * inhale
            brow_up = 0.15 + 0.42 * inhale
            eye_pitch = 11.0 - 4.0 * inhale
            eye_yaw = -2.0 + 3.0 * math.sin(t_sec * 1.1)

        elif f <= 216:
            # Shot 2: Focused happy concentration while winding fork!
            smile_soft = 0.55 + 0.15 * ease_in_out(f, 175, 212)
            brow_knit = 0.28 * (1.0 - ease_in_out(f, 185, 212))
            brow_up = 0.25 * ease_in_out(f, 188, 216)
            squint = 0.18
            eye_pitch = lerp(13.0, 9.0, ease_in_out(f, 192, 216))
            eye_yaw = -1.5 + 2.0 * math.sin((f - 108) * 0.15)

        elif f <= 336:
            # Shot 3: Lifting, hanging strands, BIG WIDE BITE, lips close & fork slides out!
            if f <= 246:
                smile_soft = 0.65
                brow_up = 0.35
                squint = 0.20
                eye_pitch = lerp(9.0, 3.0, ease_in_out(f, 216, 246))
                eye_yaw = -2.0
            elif f <= 286:
                # Opening mouth WIDE with joyful anticipation as fork glides in!
                u_op = ease_in_out(f, 246, 276)
                jaw_open = 0.88 * u_op
                brow_up = 0.35 + 0.30 * u_op
                smile_soft = 0.65 * (1.0 - u_op)
                eye_pitch = lerp(3.0, 6.0, u_op)
                eye_yaw = -1.0
            elif f <= 302:
                # BITE DOWN cleanly onto coiled spaghetti nest!
                u_cl = ease_in_out(f, 286, 297)
                jaw_open = lerp(0.88, 0.10, u_cl)
                lips_close = 0.78 * u_cl
                brow_up = lerp(0.65, 0.18, u_cl)
                squint = 0.28 * u_cl
                eye_pitch = 8.0
                eye_yaw = 0.0
            else:
                # Fork pulls smoothly OUT while lips hold pasta + stray strand!
                jaw_open = 0.08
                lips_close = 0.75
                smile_soft = 0.25 * ease_in_out(f, 305, 336)
                brow_up = 0.22
                squint = 0.22
                eye_pitch = 12.0  # glancing down at dangling stray strand!
                eye_yaw = -4.0

        elif f <= 468:
            # Shot 4: PLAYFUL SLURP (337..368) -> 4-CYCLE REAL ASYMMETRIC CHEWING & BLISS REACTION (368..468)!
            if f <= 368:
                u_p = ease_in_out(f, 337, 346) * (1.0 - ease_in_out(f, 361, 367))
                lips_purse = 0.94 * u_p
                lips_close = 0.85 * (1.0 - u_p)
                # Cute rounded 'O' pucker with ZERO dark horizontal slit!
                jaw_open = 0.024 * u_p
                brow_up = 0.22 + 0.32 * u_p
                squint = 0.18 + 0.18 * u_p
                eye_pitch = 14.0 * u_p + 6.0 * (1.0 - u_p)
                eye_yaw = -5.0 * u_p
            else:
                # 4 REAL ORGANIC CLOSED-LIP ASYMMETRIC MASTICATION CYCLES (f = 368..456)!
                chew_env = ease_in_out(f, 368, 375) * (1.0 - ease_in_out(f, 448, 460))
                phase = (f - 368.0) * (2.0 * math.pi / 22.0)  # 4 full circular chews!
                # Gentle closed-mouth jaw oscillation (0.004..0.040) with lips 100% politely SEALED!
                jaw_open = (0.004 + 0.036 * (0.5 - 0.5 * math.cos(phase))) * chew_env
                lips_close = 1.0 * chew_env + 0.45 * (1.0 - chew_env)
                # Strong asymmetric lateral jaw grind + cheek food-bolus puff!
                side_bias = 0.72 + 0.28 * math.sin(phase * 0.25)
                grind = max(0.0, math.sin(phase - 0.45))
                chew_L = 0.98 * grind * side_bias * chew_env
                chew_R = 0.68 * max(0.0, -math.sin(phase - 0.45)) * chew_env

                # EMOTIONAL ARC ACROSS THE CHEW!
                # Chew 1 (368..392): Focused evaluation ("hmm...")
                brow_knit = 0.52 * ease_in_out(f, 368, 376) * (1.0 - ease_in_out(f, 390, 398))
                # Chew 2 (392..416): FLAVOR EXPLOSION SURPRISE ("WHOA!!")
                surp = ease_in_out(f, 392, 401) * (1.0 - ease_in_out(f, 412, 422))
                brow_up = 0.85 * surp + 0.35 * ease_in_out(f, 418, 434) * (1.0 - ease_in_out(f, 456, 468))
                # Chew 3 (416..454): EYES-CLOSED CULINARY BLISS ("ohhh yeah...")
                bliss = ease_in_out(f, 416, 425) * (1.0 - ease_in_out(f, 450, 464))
                blink = max(blink, 0.96 * bliss)
                squint = 0.62 * bliss + 0.18 * (1.0 - bliss)
                smile_soft = 0.78 * bliss + 0.25 * ease_in_out(f, 400, 418) + 0.45 * ease_in_out(f, 456, 468)

                # Expressive living eye saccades during chew!
                eye_yaw = lerp(6.0, -4.0, ease_in_out(f, 392, 405)) * (1.0 - ease_in_out(f, 452, 468)) - 3.5 * ease_in_out(f, 452, 468)
                eye_pitch = 4.0 * (1.0 - surp) - 2.0 * surp

        else:
            # Shot 5: UNMISTAKABLE RADIANT WILL SMITH GRIN & CHARISMATIC DOUBLE-NOD!
            u_grin = ease_in_out(f, 469, 492)
            u_next = ease_in_out(f, 546, 576)
            smile_wide = 0.96 * u_grin * (1.0 - 0.35 * u_next)
            smile_soft = 0.45 * (1.0 - u_grin) + 0.35 * u_next
            squint = 0.24 * u_grin
            brow_up = 0.28 * u_grin + 0.14 * math.sin((f - 485) * 0.18) * (1.0 - u_next)
            jaw_open = 0.015 * u_grin
            # Direct warm sparkling eye contact dead-on into camera lens!
            eye_yaw = -2.0 * (1.0 - u_next)
            eye_pitch = 7.5 * (1.0 - u_next) + 14.0 * u_next

        # Apply & keyframe all Shape Keys!
        sk_vals = {
            "JawOpen": clamp01(jaw_open),
            "SmileWide": clamp01(smile_wide),
            "SmileSoft": clamp01(smile_soft),
            "LipsPurse": clamp01(lips_purse),
            "LipsCloseTight": clamp01(lips_close),
            "ChewLeft": clamp01(chew_L),
            "ChewRight": clamp01(chew_R),
            "BlinkL": clamp01(blink),
            "BlinkR": clamp01(blink),
            "EyeSquint": clamp01(squint),
            "BrowUp": clamp01(brow_up),
            "BrowKnit": clamp01(brow_knit),
            "NostrilFlare": clamp01(nostril_flare),
        }
        for kname, kval in sk_vals.items():
            sk = sks[kname]
            sk.value = kval
            sk.keyframe_insert("value", frame=f)

        # Sync lower teeth & tongue EXACTLY to JawOpen + SmileWide + subtle Chew lateral shift!
        jaw_deg = jaw_open * 28.0 + smile_wide * 2.2
        lat_x = (chew_L - chew_R) * 0.0038
        hp["teeth_lower"].rotation_mode = 'XYZ'
        hp["teeth_lower"].rotation_euler = (math.radians(jaw_deg), 0.0, 0.0)
        hp["teeth_lower"].keyframe_insert("rotation_euler", frame=f)

        hp["tongue"].rotation_mode = 'XYZ'
        hp["tongue"].rotation_euler = (math.radians(jaw_deg * 0.72), 0.0, 0.0)
        hp["tongue"].keyframe_insert("rotation_euler", frame=f)

        # Sync eyeballs gaze! (Parent Head bone X is inverted -> -eye_pitch tilts gaze DOWN, +eye_pitch tilts UP!)
        for ek in ("eye_L", "eye_R"):
            eobj = hp[ek]
            eobj.rotation_mode = 'XYZ'
            eobj.rotation_euler = (-math.radians(eye_pitch), 0.0, math.radians(eye_yaw))
            eobj.keyframe_insert("rotation_euler", frame=f)

        # ------------------------------------------------------------
        # 4. ORGANIC CANDLELIGHT FLICKER!
        # ------------------------------------------------------------
        flicker = 1.0 + 0.14 * math.sin(t_sec * 11.3) + 0.09 * math.sin(t_sec * 19.7 + 1.2) + 0.06 * math.cos(t_sec * 29.1)
        candle_light.data.energy = 6.5 * flicker
        candle_light.data.keyframe_insert("energy", frame=f)
        flame_obj.scale = (1.0, 1.0, 0.92 + 0.14 * flicker)
        flame_obj.keyframe_insert("scale", frame=f)

    # ------------------------------------------------------------
    # 5. FIVE CINEMATIC CAMERAS WITH SHALLOW DOF & TIMELINE MARKERS!
    # ------------------------------------------------------------
    scene = bpy.context.scene
    scene.frame_start = 1
    scene.frame_end = NUM_FRAMES
    scene.render.fps = FPS

    def make_anim_camera(name, f0, f1, loc0, loc1, tgt0, tgt1, lens0, lens1=None, fstop=2.4, focus_pt=None):
        if lens1 is None:
            lens1 = lens0
        cd = bpy.data.cameras.new(name)
        cd.sensor_width = 36.0
        cd.dof.use_dof = True
        cd.dof.aperture_fstop = fstop
        co = bpy.data.objects.new(name, cd)
        bpy.context.collection.objects.link(co)

        steps = max(2, (f1 - f0) // 6 + 1)
        for s_i in range(steps + 1):
            u = s_i / steps
            fr = int(round(f0 + u * (f1 - f0)))
            ue = smoothstep(u)
            pos = Vector(loc0).lerp(Vector(loc1), ue)
            tgt = Vector(tgt0).lerp(Vector(tgt1), ue)
            pos += Vector((0.0015 * math.sin(fr * 0.05), 0.0, 0.0012 * math.cos(fr * 0.04)))
            co.location = pos
            co.rotation_euler = (tgt - pos).to_track_quat('-Z', 'Y').to_euler()
            co.keyframe_insert("location", frame=fr)
            co.keyframe_insert("rotation_euler", frame=fr)
            cd.lens = lerp(lens0, lens1, ue)
            cd.keyframe_insert("lens", frame=fr)
            f_tgt = Vector(focus_pt) if focus_pt is not None else tgt
            cd.dof.focus_distance = (f_tgt - pos).length
            cd.dof.keyframe_insert("focus_distance", frame=fr)

        m = scene.timeline_markers.new(name=f"M_{name}", frame=f0)
        m.camera = co
        return co

    # SHOT 1 (1–108): Cinema Medium Shot — Full head + steaming bowl + wine + Edison bokeh!
    cam1 = make_anim_camera(
        "Cam_Shot1", 1, 108,
        loc0=(-0.22, -1.16, 1.12), loc1=(-0.18, -1.04, 1.11),
        tgt0=( 0.00,  0.22, 1.04), tgt1=( 0.00,  0.20, 1.05),
        lens0=50.0, fstop=2.4, focus_pt=(0.0, 0.21, 1.18),
    )
    # SHOT 2 (109–216): Mouthwatering Tight Low-Angle Insert — Fork winding strands + fingers rolling handle!
    cam2 = make_anim_camera(
        "Cam_Shot2", 109, 216,
        loc0=(-0.21, -0.56, 0.99), loc1=(-0.18, -0.58, 1.05),
        tgt0=(-0.01,  0.02, 0.845), tgt1=( 0.00,  0.03, 0.90),
        lens0=60.0, fstop=3.2,
    )
    # SHOT 3 (217–336): Hero 3/4 Medium Close-Up — Full headroom + lifted swaying strands + wide bite!
    cam3 = make_anim_camera(
        "Cam_Shot3", 217, 336,
        loc0=(-0.38, -0.84, 1.10), loc1=(-0.34, -0.78, 1.17),
        tgt0=(-0.01,  0.14, 1.07), tgt1=( 0.00,  0.19, 1.15),
        lens0=55.0, fstop=2.8, focus_pt=(0.0, 0.17, 1.14),
    )
    # SHOT 4 (337–468): Intimate 70mm Close-Up — Full Will Smith head/hairline + razor-sharp eyes + bokeh!
    cam4 = make_anim_camera(
        "Cam_Shot4", 337, 468,
        loc0=(-0.17, -0.80, 1.18), loc1=(-0.13, -0.73, 1.19),
        tgt0=( 0.00,  0.22, 1.18), tgt1=( 0.00,  0.22, 1.19),
        lens0=70.0, fstop=2.8, focus_pt=(0.0, 0.19, 1.19),
    )
    # SHOT 5 (469–576): Close-Up gently easing out — Full radiant Will Smith Grin, ears, hairline & fork!
    cam5 = make_anim_camera(
        "Cam_Shot5", 469, 576,
        loc0=(-0.13, -0.73, 1.19), loc1=(-0.20, -0.90, 1.15),
        tgt0=( 0.00,  0.22, 1.18), tgt1=( 0.00,  0.20, 1.13),
        lens0=70.0, lens1=60.0, fstop=2.8, focus_pt=(0.0, 0.19, 1.19),
    )
    scene.camera = cam1


def configure_render_settings(samples=64, res_x=1920, res_y=1080, use_motion_blur=True):
    scene = bpy.context.scene
    scene.render.engine = 'CYCLES'
    prefs = bpy.context.preferences.addons['cycles'].preferences
    prefs.compute_device_type = 'METAL'
    prefs.get_devices()
    for d in prefs.devices:
        d.use = (d.type == 'METAL')
    scene.cycles.device = 'GPU'
    scene.cycles.samples = samples
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.adaptive_threshold = 0.032
    scene.cycles.use_denoising = True
    scene.cycles.denoiser = 'OPENIMAGEDENOISE'
    if hasattr(scene.cycles, "denoising_use_gpu"):
        scene.cycles.denoising_use_gpu = True
    scene.cycles.max_bounces = 4
    scene.cycles.diffuse_bounces = 2
    scene.cycles.glossy_bounces = 2
    scene.cycles.transmission_bounces = 2
    scene.cycles.transparent_max_bounces = 6
    scene.cycles.caustics_reflective = False
    scene.cycles.caustics_refractive = False
    scene.cycles.sample_clamp_indirect = 6.0

    scene.render.use_motion_blur = False
    scene.render.motion_blur_shutter = 0.22

    scene.render.resolution_x = res_x
    scene.render.resolution_y = res_y
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGB'

    scene.view_settings.view_transform = 'AgX'
    try:
        scene.view_settings.look = 'AgX - Punchy'
    except Exception:
        scene.view_settings.look = 'None'
    scene.view_settings.exposure = -0.20


def main():
    # Parse optional args after `--`
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser()
    parser.add_argument("--save", default="scene/will_spaghetti_master.blend")
    parser.add_argument("--beats", action="store_true", help="Render 10 key-moment beat frames for visual QC!")
    parser.add_argument("--quick_beats", action="store_true", help="Render just frames 278, 352, 510!")
    parser.add_argument("--render_range", nargs=3, type=int, default=None, metavar=("START", "END", "STEP"))
    parser.add_argument("--samples", type=int, default=28)
    args = parser.parse_args(argv)

    bpy.ops.wm.read_factory_settings(use_empty=True)
    configure_render_settings(samples=args.samples, res_x=1920, res_y=1080, use_motion_blur=False)

    will = build_complete_will_smith()
    tratt = build_complete_trattoria(frame_end=NUM_FRAMES)
    build_dynamic_spaghetti_objects("cache")
    build_lip_sauce_dab(will)
    animate_complete_film(will, tratt)

    save_path = os.path.abspath(args.save)
    os.makedirs(os.path.dirname(save_path), exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=save_path)
    print(f"Saved animated master film scene: {save_path}")

    if args.render_range is not None:
        import time
        fr_s, fr_e, fr_st = args.render_range
        scene = bpy.context.scene
        out_dir = os.path.abspath("frames")
        os.makedirs(out_dir, exist_ok=True)
        t_all = time.time()
        cnt = 0
        for fr in range(fr_s, fr_e + 1, fr_st):
            fpath = os.path.join(out_dir, f"f_{fr:04d}.png")
            if os.path.exists(fpath) and os.path.getsize(fpath) > 10000:
                continue
            t0 = time.time()
            scene.frame_set(fr)
            best_cam = scene.camera
            best_f = -10**9
            for m in scene.timeline_markers:
                if m.camera and m.frame <= fr and m.frame >= best_f:
                    best_f = m.frame
                    best_cam = m.camera
            scene.camera = best_cam
            scene.render.filepath = fpath
            bpy.ops.render.render(write_still=True)
            cnt += 1
            if cnt == 1 or cnt % 10 == 0 or fr >= fr_e - fr_st + 1:
                print(f"[build+render] f={fr:04d} ({best_cam.name}) {time.time()-t0:.2f}s | done={cnt}", flush=True)
        print(f"[build+render] Finished {cnt} frames ({fr_s}..{fr_e}) in {time.time()-t_all:.1f}s", flush=True)

    if args.beats or args.quick_beats:
        scene = bpy.context.scene
        if args.quick_beats:
            scene.render.resolution_x = 1280
            scene.render.resolution_y = 720
            scene.cycles.samples = args.samples
            beats = [
                (18,  "v5b_shot1_clean_shirt"),
                (352, "v5b_shot4_mid_slurp"),
            ]
        else:
            scene.render.resolution_x = 960
            scene.render.resolution_y = 540
            scene.cycles.samples = 48
            beats = [
                (45,  "01_shot1_inhale"),
                (152, "02_shot2_mid_wind"),
                (204, "03_shot2_lift_start"),
                (242, "04_shot3_hang_drip"),
                (278, "05_shot3_wide_bite"),
                (318, "06_shot3_fork_exit"),
                (352, "07_shot4_mid_slurp"),
                (402, "08_shot4_chew_surprise"),
                (432, "09_shot4_bliss_nod"),
                (510, "10_shot5_will_grin"),
            ]
        beat_dir = os.path.abspath("previews/beats")
        os.makedirs(beat_dir, exist_ok=True)
        # Make sure camera updates cleanly with timeline markers on frame_set!
        for fr, label in beats:
            scene.frame_set(fr)
            # Explicitly bind active camera matching latest marker <= fr
            best_cam = None
            best_f = -1
            for m in scene.timeline_markers:
                if m.camera and m.frame <= fr and m.frame >= best_f:
                    best_f = m.frame
                    best_cam = m.camera
            if best_cam:
                scene.camera = best_cam
            scene.render.filepath = os.path.join(beat_dir, f"{label}_f{fr:03d}.png")
            bpy.ops.render.render(write_still=True)
        print("Rendered all 10 beat QC frames to", beat_dir)


if __name__ == "__main__":
    main()
