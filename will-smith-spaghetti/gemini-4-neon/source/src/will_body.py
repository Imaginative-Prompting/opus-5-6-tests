"""
Will Smith's upper body, tailored rolled-sleeve slate-navy linen shirt,
white crewneck undershirt, continuous sculpted forearms & 5-fingered hands
(with lighter warm-tan palms & fingernails), wristwatch, and clean World-Space IK rig.

Seated dining posture coordinates (meters, Z up, facing -Y):
  Floor       = 0.000
  Tabletop    = 0.750
  Pelvis      = (0.0, 0.435, 0.560)
  Collar/Neck = (0.0, 0.340, 1.045)
  Head eyes   = (0.0, 0.310, 1.208)  (chin at ~1.095, mouth at ~1.145)
"""

import math
import numpy as np
import bpy
import bmesh
from mathutils import Vector, Matrix

from will_head import build_complete_will_head, srgb_to_lin


HEAD_EYE_POS   = Vector((0.0, 0.310, 1.208))
NECK_BASE_POS  = Vector((0.0, 0.340, 1.042))
NECK_TOP_POS   = Vector((0.0, 0.320, 1.132))
CHEST_BASE_POS = Vector((0.0, 0.395, 0.820))
PELVIS_POS     = Vector((0.0, 0.430, 0.560))

# Natural relaxed seated dining bind pose (elbows angled comfortably out & slightly down!)
SHOULDER_L = Vector(( 0.205, 0.345, 0.945))
ELBOW_L    = Vector(( 0.295, 0.215, 0.770))
WRIST_L    = Vector(( 0.175, 0.055, 0.790))

SHOULDER_R = Vector((-0.205, 0.345, 0.945))
ELBOW_R    = Vector((-0.295, 0.215, 0.770))
WRIST_R    = Vector((-0.175, 0.055, 0.790))


def create_shirt_material(name="Mat_WillShirt"):
    """Tailored deep midnight-navy woven slub-linen button-down shirt (zero grey sheen washout!)."""
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()

    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.91
    bsdf.inputs["Sheen Weight"].default_value = 0.06
    bsdf.inputs["Sheen Roughness"].default_value = 0.72
    if "Sheen Tint" in bsdf.inputs:
        bsdf.inputs["Sheen Tint"].default_value = srgb_to_lin(0.08, 0.12, 0.22)
    bsdf.inputs["Specular IOR Level"].default_value = 0.10
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    tc = nt.nodes.new("ShaderNodeTexCoord")
    wave_u = nt.nodes.new("ShaderNodeTexWave")
    wave_u.wave_type = 'BANDS'
    wave_u.bands_direction = 'X'
    wave_u.inputs["Scale"].default_value = 240.0
    wave_u.inputs["Distortion"].default_value = 1.9
    wave_u.inputs["Detail"].default_value = 4.0
    nt.links.new(tc.outputs["Object"], wave_u.inputs["Vector"])

    wave_v = nt.nodes.new("ShaderNodeTexWave")
    wave_v.wave_type = 'BANDS'
    wave_v.bands_direction = 'Z'
    wave_v.inputs["Scale"].default_value = 240.0
    wave_v.inputs["Distortion"].default_value = 1.9
    wave_v.inputs["Detail"].default_value = 4.0
    nt.links.new(tc.outputs["Object"], wave_v.inputs["Vector"])

    weave = nt.nodes.new("ShaderNodeMath")
    weave.operation = 'ADD'
    nt.links.new(wave_u.outputs["Fac"], weave.inputs[0])
    nt.links.new(wave_v.outputs["Fac"], weave.inputs[1])

    # Organic macro linen fabric drape crease noise
    drape_n = nt.nodes.new("ShaderNodeTexNoise")
    drape_n.inputs["Scale"].default_value = 16.0
    drape_n.inputs["Detail"].default_value = 5.0
    drape_n.inputs["Roughness"].default_value = 0.58
    nt.links.new(tc.outputs["Object"], drape_n.inputs["Vector"])

    # Deep rich midnight-navy woven linen (cinematic contrast against warm candlelight & skin!)
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.25
    ramp.color_ramp.elements[0].color = srgb_to_lin(0.013, 0.021, 0.042)
    ramp.color_ramp.elements[1].position = 1.75
    ramp.color_ramp.elements[1].color = srgb_to_lin(0.032, 0.048, 0.082)
    nt.links.new(weave.outputs["Value"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])

    bump_w = nt.nodes.new("ShaderNodeBump")
    bump_w.inputs["Strength"].default_value = 0.34
    bump_w.inputs["Distance"].default_value = 0.0016
    nt.links.new(weave.outputs["Value"], bump_w.inputs["Height"])

    bump_d = nt.nodes.new("ShaderNodeBump")
    bump_d.inputs["Strength"].default_value = 0.16
    bump_d.inputs["Distance"].default_value = 0.0045
    nt.links.new(drape_n.outputs["Fac"], bump_d.inputs["Height"])
    nt.links.new(bump_w.outputs["Normal"], bump_d.inputs["Normal"])
    nt.links.new(bump_d.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def create_undershirt_material(name="Mat_WillTee"):
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = srgb_to_lin(0.86, 0.84, 0.80)
    bsdf.inputs["Roughness"].default_value = 0.88
    bsdf.inputs["Sheen Weight"].default_value = 0.22
    return mat


def create_button_material(name="Mat_ShirtButton"):
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = srgb_to_lin(0.16, 0.14, 0.13)
    bsdf.inputs["Roughness"].default_value = 0.22
    bsdf.inputs["Coat Weight"].default_value = 0.45
    return mat


def create_body_skin_material(name="Mat_WillBodySkin"):
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()

    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Subsurface Weight"].default_value = 0.0
    bsdf.inputs["Specular IOR Level"].default_value = 0.33
    bsdf.inputs["Coat Weight"].default_value = 0.025
    bsdf.inputs["Coat Roughness"].default_value = 0.42
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    tc = nt.nodes.new("ShaderNodeTexCoord")
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 180.0
    noise.inputs["Detail"].default_value = 8.0
    noise.inputs["Roughness"].default_value = 0.68
    nt.links.new(tc.outputs["Object"], noise.inputs["Vector"])

    pores = nt.nodes.new("ShaderNodeTexVoronoi")
    pores.feature = 'F1'
    pores.inputs["Scale"].default_value = 950.0
    nt.links.new(tc.outputs["Object"], pores.inputs["Vector"])

    attr = nt.nodes.new("ShaderNodeAttribute")
    attr.attribute_name = "PalmMask"
    sep = nt.nodes.new("ShaderNodeSeparateColor")
    nt.links.new(attr.outputs["Color"], sep.inputs["Color"])

    skin_ramp = nt.nodes.new("ShaderNodeValToRGB")
    skin_ramp.color_ramp.elements[0].position = 0.25
    skin_ramp.color_ramp.elements[0].color = srgb_to_lin(0.265, 0.132, 0.076)
    skin_ramp.color_ramp.elements[1].position = 0.78
    skin_ramp.color_ramp.elements[1].color = srgb_to_lin(0.380, 0.198, 0.116)
    nt.links.new(noise.outputs["Fac"], skin_ramp.inputs["Fac"])

    mix_palm = nt.nodes.new("ShaderNodeMix")
    mix_palm.data_type = 'RGBA'
    nt.links.new(skin_ramp.outputs["Color"], mix_palm.inputs["A"])
    mix_palm.inputs["B"].default_value = srgb_to_lin(0.56, 0.36, 0.26)
    nt.links.new(sep.outputs["Red"], mix_palm.inputs["Factor"])

    mix_nail = nt.nodes.new("ShaderNodeMix")
    mix_nail.data_type = 'RGBA'
    nt.links.new(mix_palm.outputs["Result"], mix_nail.inputs["A"])
    mix_nail.inputs["B"].default_value = srgb_to_lin(0.74, 0.59, 0.52)
    nt.links.new(sep.outputs["Green"], mix_nail.inputs["Factor"])
    nt.links.new(mix_nail.outputs["Result"], bsdf.inputs["Base Color"])

    r_mix = nt.nodes.new("ShaderNodeMix"); r_mix.data_type = 'FLOAT'
    r_mix.inputs["A"].default_value = 0.60
    r_mix.inputs["B"].default_value = 0.20
    nt.links.new(sep.outputs["Green"], r_mix.inputs["Factor"])
    nt.links.new(r_mix.outputs["Result"], bsdf.inputs["Roughness"])

    bump_p = nt.nodes.new("ShaderNodeBump")
    bump_p.inputs["Strength"].default_value = 0.20
    bump_p.inputs["Distance"].default_value = 0.0005
    nt.links.new(pores.outputs["Distance"], bump_p.inputs["Height"])

    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.18
    bump.inputs["Distance"].default_value = 0.0009
    nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump_p.outputs["Normal"], bump.inputs["Normal"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def compute_exact_pole_angle(base_bone_head, mid_pos, end_pos, pole_pos, bone_x_axis):
    """
    Exact Blender IK pole_angle math so the elbow rests at its EXACT bind position
    with ZERO twist or upward flip!
    """
    chain_vec = (end_pos - base_bone_head).normalized()
    # Natural bend normal in bind pose (from chain axis toward elbow)
    elbow_off = mid_pos - base_bone_head
    bend_dir = (elbow_off - chain_vec * elbow_off.dot(chain_vec)).normalized()
    # Pole direction perpendicular to chain
    pole_off = pole_pos - base_bone_head
    pole_dir = (pole_off - chain_vec * pole_off.dot(chain_vec)).normalized()
    # Bone's local X axis projected perpendicular to chain_vec
    bx = (bone_x_axis - chain_vec * bone_x_axis.dot(chain_vec)).normalized()
    by = chain_vec.cross(bx).normalized()
    # Angle from bx to pole_dir around chain_vec vs angle from bx to bend_dir
    ang_pole = math.atan2(pole_dir.dot(by), pole_dir.dot(bx))
    ang_bend = math.atan2(bend_dir.dot(by), bend_dir.dot(bx))
    # In Blender, pole_angle aligns bone's +X axis toward pole_target; we want bone's bend_dir to stay aligned with pole_dir!
    return -(ang_pole - ang_bend)


def build_will_armature(name="Will_Rig"):
    """
    Create Will Smith's Armature with World-Space IK Empty targets for Left & Right hands
    and exact calculated elbow pole angles so IK is 100% predictable and natural!
    """
    arm_data = bpy.data.armatures.new(name + "_Data")
    arm_obj = bpy.data.objects.new(name, arm_data)
    bpy.context.collection.objects.link(arm_obj)

    bpy.context.view_layer.objects.active = arm_obj
    bpy.ops.object.mode_set(mode='EDIT')
    eb = arm_data.edit_bones

    def make_bone(bname, head, tail, parent=None, connect=False, roll=0.0):
        b = eb.new(bname)
        b.head = Vector(head)
        b.tail = Vector(tail)
        b.roll = roll
        if parent is not None:
            b.parent = parent
            b.use_connect = connect
        return b

    pelvis = make_bone("Pelvis", PELVIS_POS, Vector((0, 0.415, 0.700)))
    spine  = make_bone("Spine",  pelvis.tail, CHEST_BASE_POS, pelvis, True)
    chest  = make_bone("Chest",  spine.tail, NECK_BASE_POS, spine, True)
    neck   = make_bone("Neck",   NECK_BASE_POS, NECK_TOP_POS, chest, True)
    head   = make_bone("Head",   NECK_TOP_POS, HEAD_EYE_POS + Vector((0, 0, 0.08)), neck, True)

    finger_data = {}
    bone_x_axes = {}
    pole_positions = {}

    for side, sfx, sh, el, wr in ((1, "L", SHOULDER_L, ELBOW_L, WRIST_L),
                                  (-1, "R", SHOULDER_R, ELBOW_R, WRIST_R)):
        clav_h = Vector((side * 0.045, 0.360, 1.015))
        clav = make_bone(f"Clavicle_{sfx}", clav_h, sh, chest, False)
        uarm = make_bone(f"UpperArm_{sfx}", sh, el, clav, True)
        farm = make_bone(f"Forearm_{sfx}", el, wr, uarm, True)

        # Align UpperArm bone +X cleanly along the natural elbow bend direction!
        pole_pos = el + Vector((side * 0.30, 0.18, -0.18))
        pole_positions[sfx] = pole_pos
        uarm.align_roll(pole_pos - sh)
        bone_x_axes[sfx] = uarm.x_axis.copy()

        # Hand frame (palm down-inward over table)
        hand_fwd = (Vector((-side * 0.32, -0.94, -0.04))).normalized()
        palm_up = Vector((0, 0, 1))
        hand_side = hand_fwd.cross(palm_up).normalized()
        if hand_side.x * side < 0:
            hand_side = -hand_side
        hand_up = hand_side.cross(hand_fwd).normalized()
        if hand_up.z < 0:
            hand_up = -hand_up

        hand_len = 0.086
        hand_tail = wr + hand_fwd * hand_len
        hand = make_bone(f"Hand_{sfx}", wr, hand_tail, farm, True)
        hand.align_roll(hand_up)

        finger_data[sfx] = {
            "wrist": wr.copy(),
            "fwd": hand_fwd.copy(),
            "side_out": hand_side.copy(),  # toward pinky
            "up": hand_up.copy(),          # back of hand (+Z-ish)
            "hand_rest_matrix": hand.matrix.copy(),
            "fingers": {},
        }

        f_specs = [
            ("Index",  -0.027, 0.082, 0.041, 0.025, 0.019),
            ("Middle", -0.008, 0.085, 0.045, 0.028, 0.020),
            ("Ring",    0.011, 0.082, 0.042, 0.025, 0.019),
            ("Pinky",   0.029, 0.075, 0.033, 0.020, 0.016),
        ]
        for fname, lat, fo, l1, l2, l3 in f_specs:
            base = wr + hand_fwd * fo + hand_side * lat
            d1 = (hand_fwd * 0.95 - hand_up * 0.30).normalized()
            d2 = (hand_fwd * 0.82 - hand_up * 0.57).normalized()
            d3 = (hand_fwd * 0.68 - hand_up * 0.73).normalized()
            p1 = base + d1 * l1
            p2 = p1 + d2 * l2
            p3 = p2 + d3 * l3
            b1 = make_bone(f"{fname}1_{sfx}", base, p1, hand, False)
            b1.align_roll(hand_up)
            b2 = make_bone(f"{fname}2_{sfx}", p1, p2, b1, True)
            b2.align_roll(hand_up)
            b3 = make_bone(f"{fname}3_{sfx}", p2, p3, b2, True)
            b3.align_roll(hand_up)
            finger_data[sfx]["fingers"][fname] = (base, p1, p2, p3)

        t_base = wr + hand_fwd * 0.026 - hand_side * 0.028 - hand_up * 0.012
        td1 = (hand_fwd * 0.72 - hand_side * 0.56 - hand_up * 0.40).normalized()
        td2 = (hand_fwd * 0.84 - hand_side * 0.34 - hand_up * 0.42).normalized()
        td3 = (hand_fwd * 0.90 - hand_side * 0.16 - hand_up * 0.40).normalized()
        tp1 = t_base + td1 * 0.035
        tp2 = tp1 + td2 * 0.029
        tp3 = tp2 + td3 * 0.023
        tb1 = make_bone(f"Thumb1_{sfx}", t_base, tp1, hand, False)
        tb1.align_roll(hand_up)
        tb2 = make_bone(f"Thumb2_{sfx}", tp1, tp2, tb1, True)
        tb2.align_roll(hand_up)
        tb3 = make_bone(f"Thumb3_{sfx}", tp2, tp3, tb2, True)
        tb3.align_roll(hand_up)
        finger_data[sfx]["fingers"]["Thumb"] = (t_base, tp1, tp2, tp3)

    bpy.ops.object.mode_set(mode='OBJECT')

    # Create World-Space Empty IK Targets & Elbow Poles (ZERO bone-space confusion!)
    ik_targets = {}
    for side, sfx, sh, el, wr in ((1, "L", SHOULDER_L, ELBOW_L, WRIST_L),
                                  (-1, "R", SHOULDER_R, ELBOW_R, WRIST_R)):
        tgt = bpy.data.objects.new(f"IK_Target_Hand_{sfx}", None)
        bpy.context.collection.objects.link(tgt)
        tgt.location = wr.copy()
        tgt.rotation_mode = 'XYZ'
        # Align Empty's rest rotation to match Hand bone's rest orientation so zero delta = natural bind!
        tgt.rotation_euler = finger_data[sfx]["hand_rest_matrix"].to_euler('XYZ')

        pole = bpy.data.objects.new(f"IK_Pole_Elbow_{sfx}", None)
        bpy.context.collection.objects.link(pole)
        pole.location = pole_positions[sfx].copy()

        ik_targets[f"hand_{sfx}"] = tgt
        ik_targets[f"pole_{sfx}"] = pole

    # Attach IK & Copy Rotation constraints cleanly, auto-calibrating exact pole_angle!
    bpy.context.view_layer.objects.active = arm_obj
    bpy.ops.object.mode_set(mode='POSE')
    for side, sfx, sh, el, wr in ((1, "L", SHOULDER_L, ELBOW_L, WRIST_L),
                                  (-1, "R", SHOULDER_R, ELBOW_R, WRIST_R)):
        pb_farm = arm_obj.pose.bones[f"Forearm_{sfx}"]
        ik = pb_farm.constraints.new('IK')
        ik.target = ik_targets[f"hand_{sfx}"]
        ik.pole_target = ik_targets[f"pole_{sfx}"]
        ik.chain_count = 2

        # Empirically solve exact pole_angle so rest-pose elbow matches bind ELBOW to <1mm!
        best_ang = 0.0
        best_err = 1e9
        for deg in range(-180, 180, 10):
            ik.pole_angle = math.radians(deg)
            bpy.context.view_layer.update()
            err = (arm_obj.pose.bones[f"Forearm_{sfx}"].head - el).length
            if err < best_err:
                best_err = err
                best_ang = math.radians(deg)
        # Fine 1-deg search around best_ang
        best_deg = math.degrees(best_ang)
        for step in np.linspace(best_deg - 10.0, best_deg + 10.0, 21):
            ik.pole_angle = math.radians(float(step))
            bpy.context.view_layer.update()
            err = (arm_obj.pose.bones[f"Forearm_{sfx}"].head - el).length
            if err < best_err:
                best_err = err
                best_ang = math.radians(float(step))
        ik.pole_angle = best_ang

        pb_hand = arm_obj.pose.bones[f"Hand_{sfx}"]
        cr = pb_hand.constraints.new('COPY_ROTATION')
        cr.target = ik_targets[f"hand_{sfx}"]
        cr.target_space = 'WORLD'
        cr.owner_space = 'WORLD'

    bpy.context.view_layer.update()
    bpy.ops.object.mode_set(mode='OBJECT')
    return arm_obj, finger_data, ik_targets


def add_lofted_tube(bm, centers, radii_xy, up_dirs, segs=18, cap_start=False, cap_end=False,
                    mat_idx=0, palm_dir=None, nail_mask_fn=None, weight_fn=None,
                    out_palm=None, out_nail=None, out_weights=None):
    """
    Build ONE continuous unbroken smooth tube lofted through a list of 3D center points!
    Guarantees ZERO dark seams between forearm/wrist/palm or finger phalanges!
    """
    n_st = len(centers)
    rings = []
    for k in range(n_st):
        pos = centers[k]
        if k == 0:
            z_dir = (centers[1] - centers[0]).normalized()
        elif k == n_st - 1:
            z_dir = (centers[-1] - centers[-2]).normalized()
        else:
            z_dir = ((centers[k + 1] - centers[k]).normalized() + (centers[k] - centers[k - 1]).normalized()).normalized()
        ref = up_dirs[k]
        x_dir = ref.cross(z_dir)
        if x_dir.length < 1e-5:
            x_dir = Vector((1, 0, 0)).cross(z_dir)
        x_dir.normalize()
        y_dir = z_dir.cross(x_dir).normalized()  # aligned roughly with ref (up/back of hand)

        rx, ry = radii_xy[k]
        ring = []
        for i in range(segs):
            a = 2.0 * math.pi * i / segs
            ca, sa = math.cos(a), math.sin(a)
            nrm = x_dir * ca + y_dir * sa
            co = pos + x_dir * (rx * ca) + y_dir * (ry * sa)
            v = bm.verts.new(co)
            ring.append(v)
            if out_palm is not None:
                pm = max(0.0, nrm.dot(palm_dir)) ** 1.6 if palm_dir is not None else 0.0
                out_palm.append(pm)
            if out_nail is not None:
                nm = nail_mask_fn(k, nrm, y_dir) if nail_mask_fn is not None else 0.0
                out_nail.append(nm)
            if out_weights is not None:
                out_weights.append(weight_fn(k))
        rings.append(ring)

    for k in range(n_st - 1):
        for i in range(segs):
            ni = (i + 1) % segs
            f = bm.faces.new((rings[k][i], rings[k][ni], rings[k + 1][ni], rings[k + 1][i]))
            f.material_index = mat_idx

    if cap_start:
        c0 = bm.verts.new(centers[0])
        if out_palm is not None: out_palm.append(0.0)
        if out_nail is not None: out_nail.append(0.0)
        if out_weights is not None: out_weights.append(weight_fn(0))
        for i in range(segs):
            ni = (i + 1) % segs
            f = bm.faces.new((rings[0][ni], rings[0][i], c0))
            f.material_index = mat_idx

    if cap_end:
        z_end = (centers[-1] - centers[-2]).normalized()
        tip_off = min(radii_xy[-1]) * 0.55
        c1 = bm.verts.new(centers[-1] + z_end * tip_off)
        if out_palm is not None: out_palm.append(0.25 if palm_dir is not None else 0.0)
        if out_nail is not None: out_nail.append(0.0)
        if out_weights is not None: out_weights.append(weight_fn(n_st - 1))
        for i in range(segs):
            ni = (i + 1) % segs
            f = bm.faces.new((rings[-1][i], rings[-1][ni], c1))
            f.material_index = mat_idx

    return rings


def build_will_torso_and_shirt(arm_obj):
    """
    Build tailored slate-navy linen shirt with smooth rounded deltoid shoulders,
    open spread collar, crisp white crewneck undershirt, placket buttons, and
    neatly rolled sleeves ending cleanly below elbows!
    """
    bm = bmesh.new()

    # 1. TORSO SHIRT SHELL (athletic tailored linen silhouette, natural fabric drape folds!)
    NU = 52
    NV = 28
    zs = np.linspace(0.55, 1.042, NV)
    thetas = np.linspace(-math.pi, math.pi, NU, endpoint=False)

    grid = [[None] * NU for _ in range(NV)]
    for j, z in enumerate(zs):
        t_h = (z - 0.55) / (1.042 - 0.55)
        cy = 0.430 - 0.082 * t_h
        if t_h < 0.76:
            u = t_h / 0.76
            rx = 0.162 + 0.046 * (u ** 0.85)
            ry = 0.104 + 0.015 * math.sin(u * math.pi)
        else:
            u = (t_h - 0.76) / 0.24
            s = math.sin(0.5 * math.pi * u)
            # Crisp tailored trapezius shoulder slope into neck base (0.068)
            rx = 0.208 * (1.0 - 0.67 * (s ** 1.30))
            ry = 0.107 * (1.0 - 0.36 * (s ** 1.30))

        for i, th in enumerate(thetas):
            # Subtle realistic linen drape folds along chest & waist
            fold = (
                0.0042 * math.sin(5.0 * th + 6.5 * t_h)
                + 0.0026 * math.cos(10.0 * th - 4.5 * t_h)
                + 0.0018 * math.sin(3.0 * th - 8.0 * t_h)
            ) * math.sin(t_h * math.pi)
            ct, st = math.cos(th), math.sin(th)
            sx = math.copysign(abs(st) ** 0.86, st)
            sy = math.copysign(abs(ct) ** 0.90, ct)
            px = (rx + fold) * sx
            py = cy - (ry + fold) * sy
            pz = z
            if z > 0.915 and abs(th) < 0.50:
                v_dip = (1.0 - (abs(th) / 0.50) ** 1.50) * ((z - 0.915) / 0.127)
                pz -= 0.082 * v_dip
                py -= 0.004 * v_dip
            grid[j][i] = bm.verts.new((px, py, pz))

    for j in range(NV - 1):
        for i in range(NU):
            ni = (i + 1) % NU
            f = bm.faces.new((grid[j][i], grid[j][ni], grid[j + 1][ni], grid[j + 1][i]))
            f.material_index = 0

    # 2. TAILORED FOLDED SPREAD COLLAR (real collar stand + turned-down pointed lapels lying cleanly on chest!)
    n_col = 36
    col_angs = np.linspace(-math.pi * 0.84, math.pi * 0.84, n_col)
    col_rings = []
    # 5 stations: inner neck base -> top collar stand -> rolled collar fold -> outer collar blade -> pointed hem!
    for k, (dr, dz, spread) in enumerate([
        (-0.002, -0.012, 0.000),
        ( 0.003,  0.020, 0.002),
        ( 0.011,  0.023, 0.006),
        ( 0.022,  0.006, 0.014),
        ( 0.030, -0.022, 0.022),
    ]):
        ring = []
        for a in col_angs:
            th = a + math.pi
            u_front = abs(a) / (math.pi * 0.84)  # 0 back of neck -> 1 front lapel points!
            frontness = u_front ** 1.65
            # Natural tapered collar point drop right near u_front ~ 0.9..1.0!
            tip_taper = (u_front ** 3.2) if k >= 3 else 0.0
            r_base = 0.065 + 0.012 * frontness
            px = (r_base + dr + spread * frontness) * math.sin(th)
            py = 0.342 - (r_base * 0.94 + dr + spread * 0.65 * frontness) * math.cos(th)
            pz = 1.030 + dz - 0.036 * frontness - 0.022 * tip_taper
            ring.append(bm.verts.new((px, py, pz)))
        col_rings.append(ring)

    for k in range(len(col_rings) - 1):
        for i in range(n_col - 1):
            f = bm.faces.new((col_rings[k][i], col_rings[k][i + 1], col_rings[k + 1][i + 1], col_rings[k + 1][i]))
            f.material_index = 0

    # 3. SUBTLE SHIRT BUTTONS
    for bz in (0.930, 0.842, 0.754):
        t_h = (bz - 0.55) / (1.042 - 0.55)
        cy = 0.430 - 0.082 * t_h
        ry = 0.104 + 0.015 * math.sin(min(1.0, t_h / 0.78) * math.pi)
        ret = bmesh.ops.create_uvsphere(bm, u_segments=12, v_segments=8, radius=0.0050)
        for v in ret["verts"]:
            v.co.y *= 0.35
            v.co += Vector((0.0, cy - ry - 0.004, bz))
            for f in v.link_faces:
                f.material_index = 2

    # 4. CRISP RIBBED WHITE CREWNECK UNDERSHIRT (tucked cleanly inside navy shirt torso, ZERO poke-through!)
    tee_u = 36
    tee_v = 12
    t_grid = []
    for j in range(tee_v):
        t = j / (tee_v - 1)
        tz = 0.90 + (1.012 - 0.90) * t
        t_h = (tz - 0.55) / (1.042 - 0.55)
        cy = 0.430 - 0.082 * t_h
        rib_lip = 0.0022 * math.sin(max(0.0, (t - 0.80) / 0.20) * math.pi)
        # Strictly interior to outer shirt torso (ry <= 0.090) so it NEVER clips through chest buttons!
        rx = 0.092 * (1.0 - t) + 0.061 * t + rib_lip
        ry = 0.082 * (1.0 - t) + 0.061 * t + rib_lip
        ring = []
        for i in range(tee_u):
            th = -math.pi + 2.0 * math.pi * i / tee_u
            dip = 0.024 * (max(0.0, math.cos(th)) ** 1.45) * (t ** 0.75)
            px = rx * math.sin(th)
            py = cy - ry * math.cos(th)
            ring.append(bm.verts.new((px, py, tz - dip)))
        t_grid.append(ring)
    for j in range(tee_v - 1):
        for i in range(tee_u):
            ni = (i + 1) % tee_u
            f = bm.faces.new((t_grid[j][i], t_grid[j][ni], t_grid[j + 1][ni], t_grid[j + 1][i]))
            f.material_index = 1

    # 5. TAILORED DELTOID SLEEVES + NEAT ROLLED CUFFS (clean tailored fit, no elbow ballooning!)
    for side, sh, el, wr in ((1, SHOULDER_L, ELBOW_L, WRIST_L), (-1, SHOULDER_R, ELBOW_R, WRIST_R)):
        sh_in = Vector((side * 0.118, 0.352, 0.942))
        cuff_end = el.lerp(wr, 0.24)
        pts = [
            sh_in,
            sh.lerp(sh_in, 0.45),
            sh + Vector((side * 0.002, 0.0, -0.008)),
            sh.lerp(el, 0.20),
            sh.lerp(el, 0.44),
            sh.lerp(el, 0.70),
            sh.lerp(el, 0.90),
            el,
            el.lerp(cuff_end, 0.25),
            el.lerp(cuff_end, 0.55),
            el.lerp(cuff_end, 0.85),
            cuff_end,
            cuff_end - (cuff_end - el).normalized() * 0.010,
        ]
        rads = [
            (0.042, 0.044),
            (0.048, 0.049),
            (0.050, 0.051),
            (0.049, 0.050),
            (0.048, 0.048),
            (0.047, 0.047),
            (0.046, 0.046),
            (0.046, 0.046),
            (0.049, 0.049),
            (0.051, 0.051),
            (0.050, 0.050),
            (0.047, 0.047),
            (0.042, 0.042),
        ]
        ups = [Vector((0, 0, 1))] * len(pts)
        add_lofted_tube(bm, pts, rads, ups, segs=22, cap_start=True, cap_end=False, mat_idx=0)

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new("Will_Shirt_Mesh")
    bm.to_mesh(mesh)
    bm.free()
    mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))

    shirt_obj = bpy.data.objects.new("Will_Shirt", mesh)
    bpy.context.collection.objects.link(shirt_obj)
    shirt_obj.data.materials.append(create_shirt_material())
    shirt_obj.data.materials.append(create_undershirt_material())
    shirt_obj.data.materials.append(create_button_material())

    sub = shirt_obj.modifiers.new("Subsurf", 'SUBSURF')
    sub.levels = 1
    sub.render_levels = 1

    bind_shirt_weights(shirt_obj, arm_obj)
    return shirt_obj


def bind_shirt_weights(shirt_obj, arm_obj):
    shirt_obj.parent = arm_obj
    mod = shirt_obj.modifiers.new("Armature", 'ARMATURE')
    mod.object = arm_obj

    bone_names = ["Pelvis", "Spine", "Chest", "Clavicle_L", "Clavicle_R",
                  "UpperArm_L", "UpperArm_R", "Forearm_L", "Forearm_R"]
    vgs = {bn: shirt_obj.vertex_groups.new(name=bn) for bn in bone_names}

    for v in shirt_obj.data.vertices:
        p = v.co
        w = {}
        assigned_arm = False
        for sfx, side, sh, el, wr in (("L", 1, SHOULDER_L, ELBOW_L, WRIST_L),
                                      ("R", -1, SHOULDER_R, ELBOW_R, WRIST_R)):
            ua_vec = el - sh
            t_ua = float(np.clip((p - sh).dot(ua_vec) / ua_vec.length_squared, -0.25, 1.15))
            d_ua = (p - (sh + ua_vec * t_ua)).length
            fa_vec = wr - el
            t_fa = float(np.clip((p - el).dot(fa_vec) / fa_vec.length_squared, 0.0, 0.45))
            d_fa = (p - (el + fa_vec * t_fa)).length

            if (p.x * side > 0.140) and (d_ua < 0.095 or d_fa < 0.085):
                assigned_arm = True
                # Wide smooth blend across shoulder from Chest (0.14) -> UpperArm (0.22)
                u_sh = float(np.clip((p.x * side - 0.145) / 0.080, 0.0, 1.0))
                u_sh = u_sh * u_sh * (3.0 - 2.0 * u_sh)
                if d_fa < d_ua and t_fa > 0.01:
                    u_el = float(np.clip(t_fa / 0.16, 0.0, 1.0))
                    w[f"Forearm_{sfx}"] = u_el * u_sh
                    w[f"UpperArm_{sfx}"] = (1.0 - u_el) * u_sh
                else:
                    w[f"UpperArm_{sfx}"] = u_sh
                w["Chest"] = 1.0 - u_sh
                break

        if not assigned_arm:
            t_ch = float(np.clip((p.z - 0.72) / 0.18, 0.0, 1.0))
            t_sp = float(np.clip((p.z - 0.56) / 0.16, 0.0, 1.0))
            w["Chest"] = t_ch
            w["Spine"] = (1.0 - t_ch) * t_sp
            w["Pelvis"] = (1.0 - t_ch) * (1.0 - t_sp)

        tot = sum(w.values())
        if tot > 1e-6:
            for bn, val in w.items():
                if val > 0.002:
                    vgs[bn].add([v.index], val / tot, 'REPLACE')


def build_will_arms_and_hands(arm_obj, finger_data):
    """
    Build CONTINUOUS, SEAMLESS forearms -> wrists -> palms AND continuous 3-phalanx
    articulated fingers (ZERO dark wrist or knuckle gaps!) with warm-tan palms & fingernails!
    """
    bm = bmesh.new()
    vert_palm = []
    vert_nail = []
    vert_weights = []

    for sfx, el, wr in (("L", ELBOW_L, WRIST_L), ("R", ELBOW_R, WRIST_R)):
        fd = finger_data[sfx]
        h_fwd = fd["fwd"]
        h_up = fd["up"]
        palm_down = -h_up

        # 1. CONTINUOUS FOREARM -> WRIST -> PALM (15 smooth stations, ONE unbroken mesh!)
        fa_start = el.lerp(wr, 0.10)
        fa_pts = [fa_start.lerp(wr, t) for t in np.linspace(0.0, 0.92, 8)]
        palm_pts = [
            wr,
            wr + h_fwd * 0.018,
            wr + h_fwd * 0.042,
            wr + h_fwd * 0.066,
            wr + h_fwd * 0.082,
            wr + h_fwd * 0.088,
        ]
        all_pts = fa_pts + palm_pts
        all_rads = [
            (0.046, 0.044), (0.047, 0.045), (0.044, 0.042), (0.040, 0.037),
            (0.036, 0.032), (0.033, 0.028), (0.031, 0.025), (0.030, 0.023),
            # Wrist -> Palm flare -> Knuckle ridge -> closed front
            (0.030, 0.022), (0.035, 0.023), (0.041, 0.022), (0.044, 0.019), (0.043, 0.016), (0.036, 0.011),
        ]
        all_ups = [h_up] * len(all_pts)

        def arm_weight(k, sfx=sfx):
            # Wide silky 6-station weight blend across wrist (stations 4..10) -> ZERO wrist pinch!
            w_hand_tbl = [0.0, 0.0, 0.0, 0.0, 0.06, 0.18, 0.36, 0.58, 0.78, 0.92, 1.0, 1.0, 1.0, 1.0]
            wh = w_hand_tbl[min(k, len(w_hand_tbl) - 1)]
            if wh <= 0.001:
                return {f"Forearm_{sfx}": 1.0}
            elif wh >= 0.999:
                return {f"Hand_{sfx}": 1.0}
            return {f"Forearm_{sfx}": 1.0 - wh, f"Hand_{sfx}": wh}

        # Only lighten palm on palm stations (k >= 8)
        palm_vals_start = len(vert_palm)
        add_lofted_tube(
            bm, all_pts, all_rads, all_ups, segs=22, cap_start=True, cap_end=True,
            mat_idx=0, palm_dir=palm_down, nail_mask_fn=None, weight_fn=arm_weight,
            out_palm=vert_palm, out_nail=vert_nail, out_weights=vert_weights,
        )
        # Zero palm lightening on forearm stations (first 8 rings * 22 verts)
        for idx in range(palm_vals_start, palm_vals_start + 8 * 22):
            if idx < len(vert_palm):
                vert_palm[idx] *= max(0.0, (idx - palm_vals_start) / (8 * 22) - 0.75) * 4.0

        # 2. CONTINUOUS 3-PHALANX FINGERS (ONE unbroken smooth tube per finger -> ZERO knuckle gaps!)
        f_radii = {
            "Thumb":  (0.0145, 0.0118, 0.0102, 0.0080),
            "Index":  (0.0108, 0.0092, 0.0079, 0.0063),
            "Middle": (0.0112, 0.0096, 0.0082, 0.0066),
            "Ring":   (0.0102, 0.0088, 0.0075, 0.0060),
            "Pinky":  (0.0088, 0.0076, 0.0065, 0.0052),
        }
        for fname, (p0, p1, p2, p3) in fd["fingers"].items():
            r0, r1, r2, r3 = f_radii[fname]
            b_hand = f"Hand_{sfx}"
            b1 = f"{fname}1_{sfx}"
            b2 = f"{fname}2_{sfx}"
            b3 = f"{fname}3_{sfx}"

            # Tuck finger root 8mm inside palm so metacarpal transition is 100% solid!
            d01 = (p1 - p0).normalized()
            p_root = p0 - d01 * 0.008

            # 10 stations along the continuous finger with subtle realistic knuckle swell at p1 & p2!
            f_pts = [
                p_root,
                p0,
                p0.lerp(p1, 0.50),
                p0.lerp(p1, 0.88),
                p1,
                p1.lerp(p2, 0.50),
                p1.lerp(p2, 0.88),
                p2,
                p2.lerp(p3, 0.55),
                p3,
            ]
            f_rads = [
                (r0 * 1.15, r0 * 1.05),
                (r0 * 1.04, r0 * 0.96),
                (r0 * 0.92, r0 * 0.86),
                (r1 * 0.96, r1 * 0.90),
                (r1 * 1.04, r1 * 0.96),  # PIP knuckle subtle swell!
                (r1 * 0.90, r1 * 0.84),
                (r2 * 0.95, r2 * 0.88),
                (r2 * 1.02, r2 * 0.94),  # DIP knuckle
                (r2 * 0.86, r2 * 0.80),
                (r3 * 0.88, r3 * 0.78),
            ]
            f_ups = [h_up] * len(f_pts)

            def f_weight(k, b_hand=b_hand, b1=b1, b2=b2, b3=b3):
                table = [
                    {b_hand: 0.85, b1: 0.15},
                    {b_hand: 0.35, b1: 0.65},
                    {b1: 1.0},
                    {b1: 0.72, b2: 0.28},
                    {b1: 0.30, b2: 0.70},
                    {b2: 1.0},
                    {b2: 0.72, b3: 0.28},
                    {b2: 0.25, b3: 0.75},
                    {b3: 1.0},
                    {b3: 1.0},
                ]
                return table[min(k, len(table) - 1)]

            def f_nail(k, nrm, y_dir):
                if k >= 8 and nrm.dot(y_dir) > 0.42:
                    return min(1.0, (nrm.dot(y_dir) - 0.42) / 0.25) * (0.65 if k == 8 else 1.0)
                return 0.0

            add_lofted_tube(
                bm, f_pts, f_rads, f_ups, segs=12, cap_start=True, cap_end=True,
                mat_idx=0, palm_dir=palm_down, nail_mask_fn=f_nail, weight_fn=f_weight,
                out_palm=vert_palm, out_nail=vert_nail, out_weights=vert_weights,
            )

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new("Will_ArmsHands_Mesh")
    bm.to_mesh(mesh)
    bm.free()
    mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))

    attr = mesh.color_attributes.new(name="PalmMask", type='FLOAT_COLOR', domain='POINT')
    rgba = np.zeros((len(mesh.vertices), 4), dtype=np.float32)
    rgba[:, 0] = vert_palm
    rgba[:, 1] = vert_nail
    rgba[:, 3] = 1.0
    attr.data.foreach_set("color", rgba.ravel())

    obj = bpy.data.objects.new("Will_ArmsHands", mesh)
    bpy.context.collection.objects.link(obj)
    obj.data.materials.append(create_body_skin_material())

    sub = obj.modifiers.new("Subsurf", 'SUBSURF')
    sub.levels = 1
    sub.render_levels = 1

    obj.parent = arm_obj
    mod = obj.modifiers.new("Armature", 'ARMATURE')
    mod.object = arm_obj

    vgs = {}
    for vi, wdict in enumerate(vert_weights):
        for bn, val in wdict.items():
            if bn not in vgs:
                vgs[bn] = obj.vertex_groups.new(name=bn)
            if val > 0.001:
                vgs[bn].add([vi], float(val), 'REPLACE')

    return obj


def build_wristwatch(arm_obj, finger_data):
    """Classy brushed-gold & dark leather wristwatch seated on Will's left wrist!"""
    fd = finger_data["L"]
    wr = fd["wrist"] - fd["fwd"] * 0.028
    z_ax = fd["up"]
    x_ax = fd["side_out"]
    y_ax = fd["fwd"]

    bm = bmesh.new()
    segs = 28
    for i in range(segs):
        a0 = 2.0 * math.pi * i / segs
        a1 = 2.0 * math.pi * ((i + 1) % segs) / segs
        def pt(a, dy, dr):
            return (wr + x_ax * ((0.0285 + dr) * math.cos(a))
                    + z_ax * ((0.0225 + dr) * math.sin(a))
                    + y_ax * dy)
        v0 = bm.verts.new(pt(a0, -0.010, 0.0018))
        v1 = bm.verts.new(pt(a1, -0.010, 0.0018))
        v2 = bm.verts.new(pt(a1,  0.010, 0.0018))
        v3 = bm.verts.new(pt(a0,  0.010, 0.0018))
        f = bm.faces.new((v0, v1, v2, v3))
        f.material_index = 0

    case_center = wr + z_ax * 0.0245
    rot_m = Matrix((x_ax, y_ax, z_ax)).transposed().to_4x4()
    rot_m.translation = case_center
    ret = bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=28,
                                radius1=0.0195, radius2=0.0185, depth=0.0075, matrix=rot_m)
    for v in ret["verts"]:
        for f in v.link_faces:
            f.material_index = 1

    dial_m = Matrix((x_ax, y_ax, z_ax)).transposed().to_4x4()
    dial_m.translation = case_center + z_ax * 0.0040
    ret2 = bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=28,
                                 radius1=0.0160, radius2=0.0160, depth=0.001, matrix=dial_m)
    for v in ret2["verts"]:
        for f in v.link_faces:
            f.material_index = 2

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new("Will_Watch_Mesh")
    bm.to_mesh(mesh)
    bm.free()
    mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))

    w_obj = bpy.data.objects.new("Will_Watch", mesh)
    bpy.context.collection.objects.link(w_obj)

    def quick_mat(mname, rgba, met=0.0, rough=0.45):
        if mname in bpy.data.materials:
            return bpy.data.materials[mname]
        m = bpy.data.materials.new(mname)
        m.use_nodes = True
        b = m.node_tree.nodes.get("Principled BSDF")
        b.inputs["Base Color"].default_value = rgba
        b.inputs["Metallic"].default_value = met
        b.inputs["Roughness"].default_value = rough
        return m

    w_obj.data.materials.append(quick_mat("Mat_WatchLeather", srgb_to_lin(0.14, 0.08, 0.05), 0.0, 0.55))
    w_obj.data.materials.append(quick_mat("Mat_WatchGold", srgb_to_lin(0.85, 0.68, 0.36), 1.0, 0.22))
    w_obj.data.materials.append(quick_mat("Mat_WatchDial", srgb_to_lin(0.03, 0.04, 0.07), 0.1, 0.06))

    w_obj.parent = arm_obj
    mod = w_obj.modifiers.new("Armature", 'ARMATURE')
    mod.object = arm_obj
    vg = w_obj.vertex_groups.new(name="Forearm_L")
    vg.add(list(range(len(mesh.vertices))), 1.0, 'REPLACE')
    return w_obj


def attach_head_to_rig(head_parts, arm_obj):
    head_obj = head_parts["head"]
    head_obj.location = HEAD_EYE_POS.copy()

    head_obj.parent = arm_obj
    arm_mod = head_obj.modifiers.new("Armature", 'ARMATURE')
    arm_mod.object = arm_obj
    bpy.context.view_layer.objects.active = head_obj
    while head_obj.modifiers.find("Armature") > 0:
        bpy.ops.object.modifier_move_up(modifier="Armature")

    vg_head = head_obj.vertex_groups.new(name="Head")
    vg_neck = head_obj.vertex_groups.new(name="Neck")
    vg_chest = head_obj.vertex_groups.new(name="Chest")

    for v in head_obj.data.vertices:
        lz = v.co.z
        if lz >= -0.118:
            vg_head.add([v.index], 1.0, 'REPLACE')
        elif lz >= -0.165:
            t = (lz - (-0.165)) / (-0.118 - (-0.165))
            vg_head.add([v.index], float(t), 'REPLACE')
            vg_neck.add([v.index], float(1.0 - t), 'REPLACE')
        else:
            t = max(0.0, (lz - (-0.205)) / (-0.165 - (-0.205)))
            vg_neck.add([v.index], float(t), 'REPLACE')
            vg_chest.add([v.index], float(1.0 - t), 'REPLACE')

    bpy.context.view_layer.update()
    bone_tail_mat = arm_obj.matrix_world @ arm_obj.pose.bones["Head"].matrix.copy()
    bone_tail_mat.translation = arm_obj.matrix_world @ arm_obj.pose.bones["Head"].tail
    inv_mat = bone_tail_mat.inverted()

    for key in ("eye_L", "eye_R", "teeth_upper", "teeth_lower", "tongue"):
        sub_obj = head_parts[key]
        world_loc = HEAD_EYE_POS + sub_obj.location
        sub_obj.parent = arm_obj
        sub_obj.parent_type = 'BONE'
        sub_obj.parent_bone = "Head"
        sub_obj.matrix_parent_inverse = inv_mat
        sub_obj.location = world_loc

    for stud in head_parts["studs"]:
        world_loc = HEAD_EYE_POS + stud.location
        stud.parent = arm_obj
        stud.parent_type = 'BONE'
        stud.parent_bone = "Head"
        stud.matrix_parent_inverse = inv_mat
        stud.location = world_loc


def build_complete_will_smith():
    arm_obj, finger_data, ik_targets = build_will_armature("Will_Rig")
    head_parts = build_complete_will_head("Will")
    attach_head_to_rig(head_parts, arm_obj)
    shirt_obj = build_will_torso_and_shirt(arm_obj)
    arms_obj = build_will_arms_and_hands(arm_obj, finger_data)
    watch_obj = build_wristwatch(arm_obj, finger_data)

    return {
        "rig": arm_obj,
        "head_parts": head_parts,
        "shirt": shirt_obj,
        "arms": arms_obj,
        "watch": watch_obj,
        "finger_data": finger_data,
        "ik_targets": ik_targets,
    }
