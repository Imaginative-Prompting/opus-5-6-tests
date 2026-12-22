"""Full articulated humanoid rig, smooth analytical skinning, and exact 2-bone analytical IK helpers."""
import math
import bpy
from mathutils import Vector, Matrix, Quaternion, Euler


def _seg_dist_sq(p, a, b):
    ab = b - a
    l2 = ab.dot(ab)
    if l2 < 1e-10:
        return 0.0, (p - a).length_squared
    t = max(0.0, min(1.0, (p - a).dot(ab) / l2))
    proj = a + ab * t
    return t, (p - proj).length_squared


def _add_bone(eb, name, head, tail, parent=None, connect=False):
    b = eb.new(name)
    b.head = Vector(head)
    b.tail = Vector(tail)
    if parent is not None:
        b.parent = parent
        b.use_connect = connect
    return b


def build_armature(parts, collection):
    """Create complete hierarchical Armature matching character specs & bind all meshes cleanly."""
    spec = parts["spec"]
    role = spec["role"].title()
    arm_data = bpy.data.armatures.new(f"{role}_ArmData")
    arm_obj = bpy.data.objects.new(f"{role}_Rig", arm_data)
    collection.objects.link(arm_obj)

    bpy.context.view_layer.objects.active = arm_obj
    bpy.ops.object.mode_set(mode="EDIT")
    eb = arm_data.edit_bones

    b_root = _add_bone(eb, "root", (0, 0, 0.0), (0, 0.25, 0.0))
    b_hips = _add_bone(eb, "hips", (0, 0, spec["hip_z"]), (0, 0, spec["waist_z"]), b_root, False)
    b_spine = _add_bone(eb, "spine", (0, 0, spec["waist_z"]), (0, 0, spec["chest_z"] - 0.06), b_hips, True)
    b_chest = _add_bone(eb, "chest", (0, 0, spec["chest_z"] - 0.06), (0, 0, spec["neck_base_z"]), b_spine, True)
    b_neck = _add_bone(eb, "neck", (0, -0.008, spec["neck_base_z"]), (0, -0.008, spec["neck_top_z"]), b_chest, True)
    b_head = _add_bone(eb, "head", (0, -0.008, spec["neck_top_z"]), (0, -0.008, spec["head_center_z"] + spec["head_rz"] + 0.02), b_neck, True)

    for sname, sx in (("L", -1.0), ("R", 1.0)):
        ep = Vector((sx * spec["eye_x"], spec["eye_y"], spec["head_center_z"] + spec["eye_z_rel"]))
        _add_bone(eb, f"eye.{sname}", ep, ep + Vector((0, 0.04, 0)), b_head, False)

    u_base = spec["arm_dir"]
    hand_joints = parts["hand_joints"]

    for sname, sx in (("L", -1.0), ("R", 1.0)):
        arm_dir = Vector((sx * abs(u_base.x), u_base.y, u_base.z)).normalized()
        clav_h = Vector((sx * 0.045, 0.0, spec["shoulder_z"] - 0.01))
        sh_p = Vector((sx * spec["shoulder_x"], 0.0, spec["shoulder_z"]))
        el_p = sh_p + arm_dir * spec["upper_arm_len"]
        wr_p = el_p + arm_dir * spec["forearm_len"]
        hd_tip = wr_p + arm_dir * 0.095

        b_clav = _add_bone(eb, f"clavicle.{sname}", clav_h, sh_p, b_chest, False)
        b_uarm = _add_bone(eb, f"upper_arm.{sname}", sh_p, el_p, b_clav, True)
        b_farm = _add_bone(eb, f"forearm.{sname}", el_p, wr_p, b_uarm, True)
        b_hand = _add_bone(eb, f"hand.{sname}", wr_p, hd_tip, b_farm, True)

        # Align roll cleanly so local Z points up/back-of-hand
        palm_out = (arm_dir.cross(Vector((0.0, 1.0, 0.0))) * sx).normalized()
        b_uarm.align_roll(palm_out)
        b_farm.align_roll(palm_out)
        b_hand.align_roll(palm_out)

        for fname, jpts in hand_joints[sname].items():
            b1 = _add_bone(eb, f"{fname}_01.{sname}", jpts[0], jpts[1], b_hand, False)
            b2 = _add_bone(eb, f"{fname}_02.{sname}", jpts[1], jpts[2], b1, True)
            b3 = _add_bone(eb, f"{fname}_03.{sname}", jpts[2], jpts[3], b2, True)
            for bf in (b1, b2, b3):
                bf.align_roll(palm_out)

    for sname, sx in (("L", -1.0), ("R", 1.0)):
        hp = Vector((sx * spec["hip_x"], 0.0, spec["hip_z"]))
        kp = Vector((sx * spec["hip_x"] * 0.96, 0.008, spec["knee_z"]))
        ap = Vector((sx * spec["hip_x"] * 0.94, 0.0, spec["ankle_z"]))
        bp = Vector((sx * spec["hip_x"] * 0.94, 0.115, 0.02))
        tp = Vector((sx * spec["hip_x"] * 0.94, 0.195, 0.02))

        b_th = _add_bone(eb, f"thigh.{sname}", hp, kp, b_hips, False)
        b_sh = _add_bone(eb, f"shin.{sname}", kp, ap, b_th, True)
        b_ft = _add_bone(eb, f"foot.{sname}", ap, bp, b_sh, True)
        b_to = _add_bone(eb, f"toe.{sname}", bp, tp, b_ft, True)
        b_th.align_roll(Vector((0, 1, 0)))
        b_sh.align_roll(Vector((0, 1, 0)))

    bone_segs = {b.name: (b.head.copy(), b.tail.copy()) for b in eb}
    bpy.ops.object.mode_set(mode="OBJECT")

    for pb in arm_obj.pose.bones:
        pb.rotation_mode = "QUATERNION"  # Quaternions avoid gimbal lock & interpolate silky smoothly!

    _skin_all_parts(parts, arm_obj, bone_segs)
    return arm_obj


def _move_modifier_to_index(obj, mod_name, target_idx=0):
    bpy.context.view_layer.objects.active = obj
    idx = [m.name for m in obj.modifiers].index(mod_name)
    while idx > target_idx:
        bpy.ops.object.modifier_move_up(modifier=mod_name)
        idx -= 1


def _bind_rigid_bone(obj, arm_obj, bone_name):
    if obj is None:
        return
    obj.parent = arm_obj
    vg = obj.vertex_groups.new(name=bone_name)
    vg.add(list(range(len(obj.data.vertices))), 1.0, "REPLACE")
    mod = obj.modifiers.new("Armature", "ARMATURE")
    mod.object = arm_obj
    _move_modifier_to_index(obj, "Armature", 0)


def _assign_weights(obj, arm_obj, weight_dict_per_vert):
    obj.parent = arm_obj
    vgs = {}
    for v_idx, wmap in enumerate(weight_dict_per_vert):
        tot = sum(wmap.values())
        if tot < 1e-8:
            continue
        for bname, w in wmap.items():
            wn = w / tot
            if wn < 0.002:
                continue
            vg = vgs.get(bname)
            if vg is None:
                vg = obj.vertex_groups.new(name=bname)
                vgs[bname] = vg
            vg.add([v_idx], wn, "REPLACE")
    mod = obj.modifiers.new("Armature", "ARMATURE")
    mod.object = arm_obj
    mod.use_deform_preserve_volume = True
    _move_modifier_to_index(obj, "Armature", 0)


def _skin_all_parts(parts, arm_obj, segs):
    spec = parts["spec"]

    _bind_rigid_bone(parts["eye_L"], arm_obj, "eye.L")
    _bind_rigid_bone(parts["eye_R"], arm_obj, "eye.R")
    _bind_rigid_bone(parts["lids"], arm_obj, "head")
    _bind_rigid_bone(parts["lashes"], arm_obj, "head")
    _bind_rigid_bone(parts["brows"], arm_obj, "head")
    _bind_rigid_bone(parts["ears"], arm_obj, "head")
    if parts["beard"] is not None:
        _bind_rigid_bone(parts["beard"], arm_obj, "head")

    # Head & Neck
    head_obj = parts["head"]
    w_head = []
    z_nb = spec["neck_base_z"]
    z_nt = spec["neck_top_z"]
    for v in head_obj.data.vertices:
        z = v.co.z
        if z >= z_nt + 0.012:
            w_head.append({"head": 1.0})
        elif z <= z_nb - 0.015:
            w_head.append({"chest": 1.0})
        else:
            t_h = max(0.0, min(1.0, (z - (z_nt - 0.032)) / 0.045))
            t_c = max(0.0, min(1.0, ((z_nb + 0.025) - z) / 0.042))
            t_n = max(0.0, 1.0 - t_h - t_c) + 0.15 * (1.0 - abs(2 * ((z - z_nb) / (z_nt - z_nb + 1e-6)) - 1.0))
            w_head.append({"head": t_h, "neck": max(0.0, t_n), "chest": t_c})
    _assign_weights(head_obj, arm_obj, w_head)

    # Hair
    hair_obj = parts["hair"]
    w_hair = []
    for v in hair_obj.data.vertices:
        z = v.co.z
        if spec["role"] == "arthur" or z > spec["neck_top_z"] - 0.01:
            w_hair.append({"head": 1.0})
        else:
            t_drop = max(0.0, min(1.0, (spec["neck_top_z"] - 0.01 - z) / 0.16))
            w_hair.append({"head": 1.0 - 0.48 * t_drop, "neck": 0.28 * t_drop, "chest": 0.20 * t_drop})
    _assign_weights(hair_obj, arm_obj, w_hair)

    # Hands & Nails
    def skin_hand_mesh(obj):
        weights = []
        for v in obj.data.vertices:
            p = v.co
            sname = "L" if p.x < 0 else "R"
            cands = [f"forearm.{sname}", f"hand.{sname}"]
            for fn in ("thumb", "index", "middle", "ring", "pinky"):
                cands.extend([f"{fn}_01.{sname}", f"{fn}_02.{sname}", f"{fn}_03.{sname}"])
            d_hand = _seg_dist_sq(p, *segs[f"hand.{sname}"])[1]
            d_farm = _seg_dist_sq(p, *segs[f"forearm.{sname}"])[1]
            best_f_d = 1e9
            f_scores = {}
            for bn in cands[2:]:
                _, d2 = _seg_dist_sq(p, *segs[bn])
                f_scores[bn] = d2
                if d2 < best_f_d:
                    best_f_d = d2
            wmap = {}
            if best_f_d < 0.018 ** 2 and best_f_d < d_hand * 0.72:
                sig2 = 0.0105 ** 2
                for bn, d2 in f_scores.items():
                    if d2 < best_f_d + 0.022 ** 2:
                        wmap[bn] = math.exp(-d2 / (2.0 * sig2))
                wmap[f"hand.{sname}"] = 0.45 * math.exp(-d_hand / (2.0 * (0.018 ** 2)))
            else:
                sig2_p = 0.022 ** 2
                wmap[f"hand.{sname}"] = math.exp(-d_hand / (2.0 * sig2_p))
                wmap[f"forearm.{sname}"] = 0.85 * math.exp(-d_farm / (2.0 * sig2_p))
                for bn, d2 in f_scores.items():
                    if "_01." in bn and d2 < 0.022 ** 2:
                        wmap[bn] = 0.35 * math.exp(-d2 / (2.0 * (0.013 ** 2)))
            weights.append(wmap)
        _assign_weights(obj, arm_obj, weights)

    skin_hand_mesh(parts["hands"])
    skin_hand_mesh(parts["nails"])

    # Tailored Coat & Buttons (smooth rounded deltoid blend!)
    def skin_coat_mesh(obj):
        weights = []
        for v in obj.data.vertices:
            p = v.co
            sname = "L" if p.x < 0 else "R"
            d_uarm = _seg_dist_sq(p, *segs[f"upper_arm.{sname}"])[1]
            d_farm = _seg_dist_sq(p, *segs[f"forearm.{sname}"])[1]
            d_hand = _seg_dist_sq(p, *segs[f"hand.{sname}"])[1]
            d_arm_min = min(d_uarm, d_farm, d_hand)

            torso_r_approx = spec["torso_rx_chest"] + spec["coat_thick"] + 0.018
            in_sleeve = (abs(p.x) > torso_r_approx - 0.022 and d_arm_min < 0.095 ** 2)

            wmap = {}
            if in_sleeve:
                sig2 = 0.052 ** 2
                wmap[f"upper_arm.{sname}"] = math.exp(-d_uarm / (2.0 * sig2))
                wmap[f"forearm.{sname}"] = math.exp(-d_farm / (2.0 * sig2))
                wmap[f"hand.{sname}"] = 0.45 * math.exp(-d_hand / (2.0 * (0.042 ** 2)))
                d_sh = (p - segs[f"upper_arm.{sname}"][0]).length
                if d_sh < 0.13:
                    t_sh = max(0.0, 1.0 - d_sh / 0.13)
                    wmap[f"clavicle.{sname}"] = 0.72 * (t_sh ** 1.4)
                    wmap["chest"] = 0.65 * (t_sh ** 1.6)
            else:
                z = p.z
                z_h, z_w, z_c, z_n = spec["hip_z"], spec["waist_z"], spec["chest_z"], spec["neck_base_z"]
                wmap["hips"] = math.exp(-((z - (z_h - 0.04)) / 0.16) ** 2)
                wmap["spine"] = math.exp(-((z - z_w) / 0.13) ** 2)
                wmap["chest"] = math.exp(-((z - (z_c + 0.04)) / 0.16) ** 2)
                if z > z_n - 0.04:
                    wmap["neck"] = 0.22 * math.exp(-((z - (z_n + 0.03)) / 0.07) ** 2)

                d_sh = (p - segs[f"upper_arm.{sname}"][0]).length
                if d_sh < 0.13 and z > spec["chest_z"] - 0.06:
                    pull = ((1.0 - d_sh / 0.13) ** 2.2) * 0.36
                    wmap[f"clavicle.{sname}"] = pull * 0.65
                    wmap[f"upper_arm.{sname}"] = pull * 0.35

                if z < z_h - 0.04:
                    hem_t = max(0.0, min(1.0, (z_h - 0.04 - z) / 0.24))
                    w_l = math.exp(-_seg_dist_sq(p, *segs["thigh.L"])[1] / (2.0 * 0.12 ** 2))
                    w_r = math.exp(-_seg_dist_sq(p, *segs["thigh.R"])[1] / (2.0 * 0.12 ** 2))
                    wmap["thigh.L"] = 0.42 * hem_t * w_l
                    wmap["thigh.R"] = 0.42 * hem_t * w_r
                    wmap["hips"] = wmap.get("hips", 0.0) + 0.55 * hem_t
            weights.append(wmap)
        _assign_weights(obj, arm_obj, weights)

    skin_coat_mesh(parts["coat"])
    skin_coat_mesh(parts["buttons"])

    # Clean Coat modifier order: Armature -> CorrectiveSmooth -> Solidify -> Subsurf! (ZERO mismatch warning!)
    coat_obj = parts["coat"]
    cs = coat_obj.modifiers.new("CorrectiveSmooth", "CORRECTIVE_SMOOTH")
    cs.factor = 0.55
    cs.iterations = 6
    cs.use_only_smooth = False

    solid = coat_obj.modifiers.new("Solidify", "SOLIDIFY")
    solid.thickness = 0.0045
    solid.offset = -1.0

    sub_c = coat_obj.modifiers.new("Subsurf", "SUBSURF")
    sub_c.levels = 1
    sub_c.render_levels = 1

    # Scarf & Sweater
    for obj in (parts["scarf"], parts["sweater"]):
        w_sc = []
        for v in obj.data.vertices:
            z = v.co.z
            t_nk = max(0.0, min(1.0, (z - (spec["neck_base_z"] - 0.03)) / 0.08))
            w_sc.append({"chest": 1.0 - 0.32 * t_nk, "neck": 0.32 * t_nk})
        _assign_weights(obj, arm_obj, w_sc)
        sub_s = obj.modifiers.new("Subsurf", "SUBSURF")
        sub_s.levels = 1
        sub_s.render_levels = 1

    # Pants & Shoes
    def skin_lower(obj, is_shoes=False):
        weights = []
        for v in obj.data.vertices:
            p = v.co
            sname = "L" if p.x < 0 else "R"
            if is_shoes:
                t_toe = max(0.0, min(1.0, (p.y - 0.105) / 0.045))
                weights.append({f"foot.{sname}": 1.0 - t_toe, f"toe.{sname}": t_toe})
            else:
                z = p.z
                d_th = _seg_dist_sq(p, *segs[f"thigh.{sname}"])[1]
                d_sh = _seg_dist_sq(p, *segs[f"shin.{sname}"])[1]
                d_ft = _seg_dist_sq(p, *segs[f"foot.{sname}"])[1]
                sig2 = 0.075 ** 2
                wmap = {
                    f"thigh.{sname}": math.exp(-d_th / (2.0 * sig2)),
                    f"shin.{sname}": math.exp(-d_sh / (2.0 * sig2)),
                    f"foot.{sname}": 0.35 * math.exp(-d_ft / (2.0 * (0.055 ** 2))),
                }
                if z > spec["hip_z"] - 0.09:
                    th = max(0.0, min(1.0, (z - (spec["hip_z"] - 0.09)) / 0.13))
                    wmap["hips"] = 1.4 * th
                weights.append(wmap)
        _assign_weights(obj, arm_obj, weights)

    skin_lower(parts["pants"], is_shoes=False)
    skin_lower(parts["shoes"], is_shoes=True)
    for o in (parts["pants"], parts["shoes"]):
        sb = o.modifiers.new("Subsurf", "SUBSURF")
        sb.levels = 1
        sb.render_levels = 1


# ============================================================================
# EXACT WORLD-SPACE ANALYTICAL 2-BONE IK & POSE HELPERS
# ============================================================================

def _orient_bone_world(arm_obj, bone_name, target_dir_world, up_hint_world=None, do_update=True):
    """Set pose bone rotation_quaternion so bone's +Y axis points along target_dir_world
    and its +Z axis aligns as closely as possible with up_hint_world."""
    pb = arm_obj.pose.bones[bone_name]
    # Convert desired world vectors into armature object space
    inv_arm = arm_obj.matrix_world.to_3x3().inverted()
    y_des = (inv_arm @ target_dir_world).normalized()
    if up_hint_world is not None:
        z_hint = (inv_arm @ up_hint_world).normalized()
        x_des = y_des.cross(z_hint)
        if x_des.length < 1e-5:
            x_des = y_des.cross(Vector((1, 0, 0)))
        x_des.normalize()
        z_des = x_des.cross(y_des).normalized()
        rot_arm = Matrix((x_des, y_des, z_des)).transposed()  # columns are x, y, z
    else:
        # Minimum-twist rotation from current rest/parent orientation
        rest_y = (pb.bone.matrix_local.to_3x3() @ Vector((0, 1, 0))).normalized()
        rot_arm = rest_y.rotation_difference(y_des).to_matrix() @ pb.bone.matrix_local.to_3x3()

    # Convert desired armature-space bone matrix to local pose rotation relative to parent & rest!
    if pb.parent:
        # pb.matrix = pb.parent.matrix @ (pb.parent.bone.matrix_local.inverted() @ pb.bone.matrix_local) @ pb.matrix_basis
        parent_m = pb.parent.matrix.to_3x3()
        rest_rel = pb.parent.bone.matrix_local.to_3x3().inverted() @ pb.bone.matrix_local.to_3x3()
        base_m = parent_m @ rest_rel
    else:
        base_m = pb.bone.matrix_local.to_3x3()

    basis_m = base_m.inverted() @ rot_arm
    pb.rotation_quaternion = basis_m.to_quaternion().normalized()
    if do_update:
        bpy.context.view_layer.update()


def solve_two_bone_ik(arm_obj, upper_name, lower_name, target_world, pole_world, up_roll_upper=None):
    """Exact analytical 2-bone world-space IK solver for arms & legs!"""
    bpy.context.view_layer.update()
    pb_u = arm_obj.pose.bones[upper_name]
    pb_l = arm_obj.pose.bones[lower_name]

    A = arm_obj.matrix_world @ pb_u.head
    L1 = pb_u.bone.length
    L2 = pb_l.bone.length
    T = Vector(target_world)
    P = Vector(pole_world)

    v = T - A
    d = max(0.02, min(v.length, (L1 + L2) * 0.996))
    u_dir = v.normalized()

    # Plane defined by A -> T and pole hint P
    pv = P - A
    pv_perp = pv - u_dir * pv.dot(u_dir)
    if pv_perp.length < 1e-5:
        pv_perp = u_dir.cross(Vector((0, 0, 1)))
        if pv_perp.length < 1e-5:
            pv_perp = Vector((1, 0, 0))
    pv_perp.normalize()

    # Law of cosines for shoulder/hip bend angle
    cos_a = max(-1.0, min(1.0, (L1 * L1 + d * d - L2 * L2) / (2.0 * L1 * d)))
    sin_a = math.sqrt(max(0.0, 1.0 - cos_a * cos_a))

    elbow = A + u_dir * (L1 * cos_a) + pv_perp * (L1 * sin_a)
    dir_u = (elbow - A).normalized()
    dir_l = (T - elbow).normalized()

    # Choose clean roll vector (e.g. dorsal/pole direction)
    roll_u = up_roll_upper if up_roll_upper is not None else pv_perp
    _orient_bone_world(arm_obj, upper_name, dir_u, roll_u, do_update=True)
    _orient_bone_world(arm_obj, lower_name, dir_l, roll_u, do_update=False)
    return elbow


def pose_hand_world(arm_obj, side, finger_dir_world, back_of_hand_world, curl_vals=None, spread=0.0):
    """Orient hand bone cleanly in world space (fingers pointing finger_dir_world, dorsal back_of_hand_world)
    and curl all 5 fingers naturally (curl_vals: dict or single float 0..1)."""
    bpy.context.view_layer.update()
    _orient_bone_world(arm_obj, f"hand.{side}", Vector(finger_dir_world), Vector(back_of_hand_world), do_update=False)
    if curl_vals is None:
        curl_vals = 0.25
    if isinstance(curl_vals, (int, float)):
        cdict = {"thumb": curl_vals * 0.7, "index": curl_vals, "middle": curl_vals * 1.05,
                 "ring": curl_vals * 1.12, "pinky": curl_vals * 1.18}
    else:
        cdict = curl_vals

    # Curl fingers INWARD toward palm (-X rotation bends +Y fingertip toward -Z palm side!)
    sx = -1.0 if side == "L" else 1.0
    spread_offsets = {"thumb": 0.22, "index": 0.14, "middle": 0.02, "ring": -0.09, "pinky": -0.20}
    for fn, c in cdict.items():
        s_ang = spread * spread_offsets[fn] * (-sx)
        if fn == "thumb":
            a1, a2, a3 = -math.radians(24 * c), -math.radians(30 * c), -math.radians(22 * c)
            arm_obj.pose.bones[f"{fn}_01.{side}"].rotation_quaternion = Euler((a1, 0, s_ang), 'XYZ').to_quaternion()
            arm_obj.pose.bones[f"{fn}_02.{side}"].rotation_quaternion = Euler((a2, 0, 0), 'XYZ').to_quaternion()
            arm_obj.pose.bones[f"{fn}_03.{side}"].rotation_quaternion = Euler((a3, 0, 0), 'XYZ').to_quaternion()
        else:
            a1, a2, a3 = -math.radians(36 * c), -math.radians(48 * c), -math.radians(34 * c)
            arm_obj.pose.bones[f"{fn}_01.{side}"].rotation_quaternion = Euler((a1, 0, s_ang), 'XYZ').to_quaternion()
            arm_obj.pose.bones[f"{fn}_02.{side}"].rotation_quaternion = Euler((a2, 0, 0), 'XYZ').to_quaternion()
            arm_obj.pose.bones[f"{fn}_03.{side}"].rotation_quaternion = Euler((a3, 0, 0), 'XYZ').to_quaternion()
