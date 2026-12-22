"""Sleek industrial robot vacuum (ROBO-V9) with full mechanical arachnid transformation rig.

Coordinate convention:
  +Y = forward (bumper/sensor front), -Y = rear, +Z = up, X = left(-)/right(+)
  Floor = Z = 0.0
  Retracted dimensions: diameter 0.35 m, total height 0.095 m (real flagship robot vacuum scale)
  Transformed combat height: body lifted to Z = 0.42..0.54 m, leg stance ~0.74 m, arm reach ~0.95 m!
"""
import os
import sys
import math

_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)

import bpy
import bmesh
from mathutils import Vector, Matrix, Euler

from src.common.blender_utils import (
    TEX_DIR,
    LOOKDEV_DIR,
    get_or_create_collection,
    link_to_collection,
    set_smooth_shading,
    make_principled_material,
    load_image_cached,
    configure_cycles_metal,
    look_at_quat,
)


def _bevel(obj, width=0.0025, segments=2):
    mod = obj.modifiers.new("Bevel", 'BEVEL')
    mod.width = width
    mod.segments = segments
    mod.limit_method = 'ANGLE'
    mod.angle_limit = math.radians(32.0)
    return mod


def _make_mesh_obj(name, bm, mat, col, smooth=True, bevel_w=0.0):
    mesh = bpy.data.meshes.new(name + "_Mesh")
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    if mat is not None:
        obj.data.materials.append(mat)
    if bevel_w > 0.0:
        _bevel(obj, bevel_w, 2)
    if smooth:
        set_smooth_shading(obj)
    link_to_collection(obj, col)
    return obj


def _create_vacuum_materials(root_empty):
    """Build flagship industrial materials + animated Cyan->Crimson LED & internal core shaders."""
    # 1. Matte Obsidian Anodized Top Shell with CNC radial brushed micro-texture
    shell_mat, nt, bsdf = make_principled_material(
        "Vac_Shell_Mat",
        base_color=(0.045, 0.048, 0.055, 1.0),
        roughness=0.28,
        metallic=0.35,
        coat_weight=0.45,
        coat_roughness=0.14,
    )
    decal_path = os.path.join(TEX_DIR, "vacuum_top_decal.png")
    if os.path.exists(decal_path):
        tex = nt.nodes.new('ShaderNodeTexImage')
        tex.image = load_image_cached(decal_path, 'sRGB')
        uv = nt.nodes.new('ShaderNodeTexCoord')
        nt.links.new(uv.outputs['UV'], tex.inputs['Vector'])
        nt.links.new(tex.outputs['Color'], bsdf.inputs['Base Color'])

    # 2. Dark Rubberized Bumper Skirt
    rubber_mat, _, _ = make_principled_material(
        "Vac_Rubber_Mat",
        base_color=(0.028, 0.030, 0.033, 1.0),
        roughness=0.68,
        metallic=0.0,
        specular_ior_level=0.35,
    )

    # 3. Brushed Titanium Alloy (articulated legs, arms, pistons, inner chassis)
    titanium_mat, _, _ = make_principled_material(
        "Vac_Titanium_Mat",
        base_color=(0.32, 0.34, 0.38, 1.0),
        roughness=0.26,
        metallic=0.92,
    )

    # 4. Dark Gunmetal Inner Core / Armor Joints
    gunmetal_mat, _, _ = make_principled_material(
        "Vac_Gunmetal_Mat",
        base_color=(0.08, 0.085, 0.095, 1.0),
        roughness=0.34,
        metallic=0.85,
    )

    # 5. Warm Satin Copper Accent Ring & Joint Bolts (Apple/Dyson flagship detail!)
    copper_mat, _, _ = make_principled_material(
        "Vac_Copper_Mat",
        base_color=(0.76, 0.42, 0.24, 1.0),
        roughness=0.22,
        metallic=0.96,
    )

    # 6. Glossy Smoked Sensor Glass (front IR strip & LiDAR eye lens cover)
    glass_mat, _, _ = make_principled_material(
        "Vac_SensorGlass_Mat",
        base_color=(0.02, 0.02, 0.025, 1.0),
        roughness=0.03,
        metallic=0.1,
        coat_weight=1.0,
        coat_roughness=0.01,
    )

    # 7. Side Brush Bristles (sleek cyan-grey nylon)
    brush_mat, _, _ = make_principled_material(
        "Vac_Brush_Mat",
        base_color=(0.14, 0.16, 0.19, 1.0),
        roughness=0.55,
    )

    # 8. ANIMATED STATUS LED RING & EYE CORE (Driven by root_empty["mode_evil"]: 0=friendly cyan -> 1=intense crimson!)
    led_mat, lnt, lbsdf = make_principled_material(
        "Vac_LED_Mat",
        base_color=(0.02, 0.02, 0.02, 1.0),
        roughness=0.12,
        coat_weight=0.8,
    )
    evil_val = lnt.nodes.new('ShaderNodeValue')
    evil_val.name = "EvilMode"
    evil_val.outputs[0].default_value = 0.0
    drv = evil_val.outputs[0].driver_add("default_value").driver
    drv.type = 'SCRIPTED'
    v = drv.variables.new()
    v.name = "e"
    v.type = 'SINGLE_PROP'
    v.targets[0].id = root_empty
    v.targets[0].data_path = '["mode_evil"]'
    drv.expression = "max(0.0, min(1.0, e))"

    # Color transition: Friendly turquoise-cyan (0.04, 0.85, 1.0) -> Deep Laser Crimson (1.0, 0.010, 0.003)
    mix_col = lnt.nodes.new('ShaderNodeMix')
    mix_col.data_type = 'RGBA'
    mix_col.inputs['A'].default_value = (0.04, 0.85, 1.0, 1.0)
    mix_col.inputs['B'].default_value = (1.0, 0.010, 0.003, 1.0)
    lnt.links.new(evil_val.outputs[0], mix_col.inputs['Factor'])
    lnt.links.new(mix_col.outputs['Result'], lbsdf.inputs['Emission Color'])
    lnt.links.new(mix_col.outputs['Result'], lbsdf.inputs['Base Color'])

    # Emission strength ramps cleanly from cozy 3.4 (cyan) -> pure saturated laser crimson 4.6 under AgX (ZERO peach shift!)
    str_map = lnt.nodes.new('ShaderNodeMapRange')
    str_map.inputs['From Min'].default_value = 0.0
    str_map.inputs['From Max'].default_value = 1.0
    str_map.inputs['To Min'].default_value = 3.4
    str_map.inputs['To Max'].default_value = 4.6
    lnt.links.new(evil_val.outputs[0], str_map.inputs['Value'])
    lnt.links.new(str_map.outputs['Result'], lbsdf.inputs['Emission Strength'])

    # 9. Internal Core Vent Glow (dark when retracted, pulsing deep crimson when transformed!)
    vent_mat, vnt, vbsdf = make_principled_material(
        "Vac_CoreVent_Mat",
        base_color=(0.04, 0.006, 0.006, 1.0),
        roughness=0.25,
    )
    v_evil = vnt.nodes.new('ShaderNodeValue')
    v_evil.outputs[0].default_value = 0.0
    vdrv = v_evil.outputs[0].driver_add("default_value").driver
    vdrv.type = 'SCRIPTED'
    vv = vdrv.variables.new()
    vv.name = "e"
    vv.type = 'SINGLE_PROP'
    vv.targets[0].id = root_empty
    vv.targets[0].data_path = '["mode_evil"]'
    vdrv.expression = "max(0.0, min(1.0, e))"
    vbsdf.inputs['Emission Color'].default_value = (1.0, 0.012, 0.004, 1.0)
    vmul = vnt.nodes.new('ShaderNodeMath')
    vmul.operation = 'MULTIPLY'
    vmul.inputs[1].default_value = 5.5
    vnt.links.new(v_evil.outputs[0], vmul.inputs[0])
    vnt.links.new(vmul.outputs['Value'], vbsdf.inputs['Emission Strength'])

    return {
        "shell": shell_mat,
        "rubber": rubber_mat,
        "titanium": titanium_mat,
        "gunmetal": gunmetal_mat,
        "copper": copper_mat,
        "glass": glass_mat,
        "brush": brush_mat,
        "led": led_mat,
        "vent": vent_mat,
    }


def _build_top_petal(name, quadrant_idx, mats, col):
    """Build one of 4 precision beveled quadrant armor shells that hinge open during transformation!"""
    # Quadrant angles: 0=(+X,+Y), 1=(-X,+Y), 2=(-X,-Y), 3=(+X,-Y)
    a0 = quadrant_idx * (math.pi / 2.0) + 0.035
    a1 = (quadrant_idx + 1) * (math.pi / 2.0) - 0.035
    r_in = 0.056
    r_out = 0.168
    z_bot = 0.056
    z_top = 0.072
    n_arc = 14

    bm = bmesh.new()
    top_in, top_out, bot_in, bot_out = [], [], [], []
    for i in range(n_arc + 1):
        ang = a0 + (a1 - a0) * (i / n_arc)
        ca, sa = math.cos(ang), math.sin(ang)
        # Slight sleek dome slope down toward outer edge
        zt_out = z_top - 0.006
        top_in.append(bm.verts.new(Vector((ca * r_in, sa * r_in, z_top))))
        top_out.append(bm.verts.new(Vector((ca * r_out, sa * r_out, zt_out))))
        bot_in.append(bm.verts.new(Vector((ca * r_in, sa * r_in, z_bot))))
        bot_out.append(bm.verts.new(Vector((ca * r_out, sa * r_out, z_bot))))

    for i in range(n_arc):
        bm.faces.new((top_in[i], top_out[i], top_out[i + 1], top_in[i + 1]))
        bm.faces.new((bot_in[i + 1], bot_out[i + 1], bot_out[i], bot_in[i]))
        bm.faces.new((top_out[i], bot_out[i], bot_out[i + 1], top_out[i + 1]))
        bm.faces.new((bot_in[i], top_in[i], top_in[i + 1], bot_in[i + 1]))
    # End caps along split seams
    bm.faces.new((top_in[0], bot_in[0], bot_out[0], top_out[0]))
    bm.faces.new((top_out[-1], bot_out[-1], bot_in[-1], top_in[-1]))

    # Pivot placed at the inner-mid radius so opening tilts the petal dramatically outward & upward!
    a_mid = 0.5 * (a0 + a1)
    pivot = Vector((math.cos(a_mid) * r_in, math.sin(a_mid) * r_in, z_bot))
    bmesh.ops.translate(bm, vec=-pivot, verts=bm.verts)

    mesh = bpy.data.meshes.new(name + "_Mesh")
    bm.to_mesh(mesh)
    bm.free()

    # Planar top UV matching vacuum_top_decal.png
    uv_layer = mesh.uv_layers.new(name="UVMap")
    for poly in mesh.polygons:
        for li in poly.loop_indices:
            v = mesh.vertices[mesh.loops[li].vertex_index].co + pivot
            uv_layer.data[li].uv = (0.5 + v.x / 0.35, 0.5 + v.y / 0.35)

    obj = bpy.data.objects.new(name, mesh)
    obj.location = pivot
    obj.data.materials.append(mats["shell"])
    _bevel(obj, 0.0022, 2)
    set_smooth_shading(obj)
    link_to_collection(obj, col)
    return obj, a_mid


def _build_arachnid_leg(idx, angle_rad, body_pivot, mats, col):
    """Build a 4-joint industrial arachnid mecha leg (coxa -> femur -> tibia -> claw foot).

    Returns a clean hierarchical dict of empties/meshes so animation can fold it 100% flush
    inside the disc OR plant it menacingly wide on the floor!
    """
    tag = f"Vac_Leg_{idx}"
    r_mount = 0.115
    z_mount = 0.036

    # 1. Coxa Pivot (mounted inside underside leg bay, rotated radially outward along angle_rad)
    coxa = bpy.data.objects.new(f"{tag}_Coxa", None)
    coxa.empty_display_type = 'PLAIN_AXES'
    coxa.empty_display_size = 0.04
    coxa.parent = body_pivot
    coxa.location = (math.cos(angle_rad) * r_mount, math.sin(angle_rad) * r_mount, z_mount)
    coxa.rotation_mode = 'XYZ'
    coxa.rotation_euler = (0.0, 0.0, angle_rad)  # Local +X now points straight radially OUTWARD!
    link_to_collection(coxa, col)

    # Coxa housing + copper swivel bolt
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=16, radius1=0.022, radius2=0.022, depth=0.030)
    bmesh.ops.translate(bm, vec=(0.015, 0, 0), verts=bm.verts)
    c_mesh = _make_mesh_obj(f"{tag}_CoxaHousing", bm, mats["gunmetal"], col, bevel_w=0.0018)
    c_mesh.parent = coxa

    # 2. Femur Pivot (rotates around local Y to swing leg UP/DOWN!)
    femur_len = 0.245
    femur = bpy.data.objects.new(f"{tag}_Femur", None)
    femur.empty_display_type = 'PLAIN_AXES'
    femur.empty_display_size = 0.04
    femur.parent = coxa
    femur.location = (0.032, 0.0, 0.0)
    femur.rotation_mode = 'XYZ'
    link_to_collection(femur, col)

    # Sculpted armored femur beam + twin hydraulic rods + copper joint cap!
    bm_f = bmesh.new()
    # Main tapered titanium armor strut along +X
    bmesh.ops.create_cube(bm_f, size=1.0)
    for v in bm_f.verts:
        u = v.co.x + 0.5  # 0..1 along femur
        w_y = 0.026 * (1.0 - 0.30 * u)
        h_z = 0.030 * (1.0 - 0.25 * u) + 0.008 * math.sin(u * math.pi)
        v.co = Vector((u * femur_len, v.co.y * w_y, v.co.z * h_z))
    f_mesh = _make_mesh_obj(f"{tag}_FemurArmor", bm_f, mats["gunmetal"], col, bevel_w=0.0028)
    f_mesh.parent = femur

    # Brushed titanium hydraulic rod running underneath femur
    bm_p = bmesh.new()
    bmesh.ops.create_cone(bm_p, cap_ends=True, segments=12, radius1=0.0055, radius2=0.0055, depth=femur_len * 0.85)
    bmesh.ops.rotate(bm_p, matrix=Euler((0, math.pi / 2, 0)).to_matrix(), verts=bm_p.verts)
    bmesh.ops.translate(bm_p, vec=(femur_len * 0.5, 0, -0.017), verts=bm_p.verts)
    p_mesh = _make_mesh_obj(f"{tag}_FemurPiston", bm_p, mats["titanium"], col)
    p_mesh.parent = femur

    # Copper knee pivot drum at end of femur
    bm_k = bmesh.new()
    bmesh.ops.create_cone(bm_k, cap_ends=True, segments=18, radius1=0.017, radius2=0.017, depth=0.032)
    bmesh.ops.rotate(bm_k, matrix=Euler((math.pi / 2, 0, 0)).to_matrix(), verts=bm_k.verts)
    bmesh.ops.translate(bm_k, vec=(femur_len, 0, 0), verts=bm_k.verts)
    k_mesh = _make_mesh_obj(f"{tag}_KneeJoint", bm_k, mats["copper"], col, bevel_w=0.0015)
    k_mesh.parent = femur

    # 3. Tibia Pivot (long razor-sleek tapered titanium spider blade!)
    tibia_len = 0.375
    tibia = bpy.data.objects.new(f"{tag}_Tibia", None)
    tibia.empty_display_type = 'PLAIN_AXES'
    tibia.empty_display_size = 0.04
    tibia.parent = femur
    tibia.location = (femur_len, 0.0, 0.0)
    tibia.rotation_mode = 'XYZ'
    link_to_collection(tibia, col)

    bm_t = bmesh.new()
    bmesh.ops.create_cube(bm_t, size=1.0)
    for v in bm_t.verts:
        u = v.co.x + 0.5
        w_y = 0.022 * (1.0 - 0.58 * u)
        h_z = 0.026 * (1.0 - 0.55 * u)
        # Subtle predatory curve bow on upper knee guard
        bow = 0.012 * math.sin(u * math.pi)
        v.co = Vector((u * tibia_len, v.co.y * w_y, v.co.z * h_z + bow))
    t_mesh = _make_mesh_obj(f"{tag}_TibiaBlade", bm_t, mats["titanium"], col, bevel_w=0.0022)
    t_mesh.parent = tibia

    # Dark armor knee shield plate on top of tibia
    bm_g = bmesh.new()
    bmesh.ops.create_cube(bm_g, size=1.0)
    for v in bm_g.verts:
        u = v.co.x + 0.5
        v.co = Vector((u * 0.145 - 0.015, v.co.y * 0.027 * (1.0 - 0.25 * u), v.co.z * 0.010 + 0.018))
    g_mesh = _make_mesh_obj(f"{tag}_KneeGuard", bm_g, mats["shell"], col, bevel_w=0.002)
    g_mesh.parent = tibia

    # 4. Rubberized Claw Foot Pad at tip of tibia
    bm_ft = bmesh.new()
    bmesh.ops.create_cone(bm_ft, cap_ends=True, segments=12, radius1=0.016, radius2=0.009, depth=0.036)
    bmesh.ops.rotate(bm_ft, matrix=Euler((0, math.pi / 2, 0)).to_matrix(), verts=bm_ft.verts)
    bmesh.ops.translate(bm_ft, vec=(tibia_len + 0.014, 0, 0), verts=bm_ft.verts)
    ft_mesh = _make_mesh_obj(f"{tag}_FootPad", bm_ft, mats["rubber"], col, bevel_w=0.0015)
    ft_mesh.parent = tibia

    return {
        "coxa": coxa,
        "femur": femur,
        "tibia": tibia,
        "base_angle": angle_rad,
        "femur_len": femur_len,
        "tibia_len": tibia_len + 0.028,
    }


def _build_utility_arm(side, body_pivot, mats, col):
    """Build articulated mechanical combat arm: Left = 3-prong claw grabber, Right = turbo-suction wand!"""
    sfx = "R" if side > 0 else "L"
    tag = f"Vac_Arm_{sfx}"

    shoulder = bpy.data.objects.new(f"{tag}_Shoulder", None)
    shoulder.parent = body_pivot
    shoulder.location = (side * 0.128, 0.055, 0.052)
    shoulder.rotation_mode = 'XYZ'
    link_to_collection(shoulder, col)

    # Shoulder copper gimbal ball
    bm_s = bmesh.new()
    bmesh.ops.create_uvsphere(bm_s, u_segments=16, v_segments=12, radius=0.020)
    s_mesh = _make_mesh_obj(f"{tag}_ShoulderBall", bm_s, mats["copper"], col)
    s_mesh.parent = shoulder

    # Upper arm extending along local +Y (forward!)
    u_len = 0.21
    bm_u = bmesh.new()
    bmesh.ops.create_cone(bm_u, cap_ends=True, segments=14, radius1=0.014, radius2=0.012, depth=u_len)
    bmesh.ops.rotate(bm_u, matrix=Euler((-math.pi / 2, 0, 0)).to_matrix(), verts=bm_u.verts)
    bmesh.ops.translate(bm_u, vec=(0, u_len * 0.5, 0), verts=bm_u.verts)
    u_mesh = _make_mesh_obj(f"{tag}_UpperArm", bm_u, mats["gunmetal"], col, bevel_w=0.0015)
    u_mesh.parent = shoulder

    # Elbow pivot
    elbow = bpy.data.objects.new(f"{tag}_Elbow", None)
    elbow.parent = shoulder
    elbow.location = (0.0, u_len, 0.0)
    elbow.rotation_mode = 'XYZ'
    link_to_collection(elbow, col)

    bm_eb = bmesh.new()
    bmesh.ops.create_uvsphere(bm_eb, u_segments=14, v_segments=10, radius=0.015)
    eb_mesh = _make_mesh_obj(f"{tag}_ElbowBall", bm_eb, mats["copper"], col)
    eb_mesh.parent = elbow

    # Forearm telescoping tube
    f_len = 0.24
    bm_fa = bmesh.new()
    bmesh.ops.create_cone(bm_fa, cap_ends=True, segments=14, radius1=0.012, radius2=0.010, depth=f_len)
    bmesh.ops.rotate(bm_fa, matrix=Euler((-math.pi / 2, 0, 0)).to_matrix(), verts=bm_fa.verts)
    bmesh.ops.translate(bm_fa, vec=(0, f_len * 0.5, 0), verts=bm_fa.verts)
    fa_mesh = _make_mesh_obj(f"{tag}_Forearm", bm_fa, mats["titanium"], col, bevel_w=0.001)
    fa_mesh.parent = elbow

    # Wrist / End-effector
    wrist = bpy.data.objects.new(f"{tag}_Wrist", None)
    wrist.parent = elbow
    wrist.location = (0.0, f_len, 0.0)
    wrist.rotation_mode = 'XYZ'
    link_to_collection(wrist, col)

    claws = []
    if side < 0:
        # LEFT ARM: Menacing 3-Prong Articulated Mechanical Grabber Claw!
        bm_hub = bmesh.new()
        bmesh.ops.create_cone(bm_hub, cap_ends=True, segments=16, radius1=0.018, radius2=0.015, depth=0.024)
        bmesh.ops.rotate(bm_hub, matrix=Euler((-math.pi / 2, 0, 0)).to_matrix(), verts=bm_hub.verts)
        bmesh.ops.translate(bm_hub, vec=(0, 0.012, 0), verts=bm_hub.verts)
        hub_m = _make_mesh_obj(f"{tag}_ClawHub", bm_hub, mats["gunmetal"], col, bevel_w=0.0015)
        hub_m.parent = wrist

        for ci in range(3):
            ang = ci * (2.0 * math.pi / 3.0) + math.pi / 6.0
            cpiv = bpy.data.objects.new(f"{tag}_Prong_{ci}", None)
            cpiv.parent = wrist
            cpiv.location = (math.cos(ang) * 0.014, 0.022, math.sin(ang) * 0.014)
            cpiv.rotation_mode = 'XYZ'
            cpiv.rotation_euler = (0.0, -ang, 0.0)
            link_to_collection(cpiv, col)

            bm_pr = bmesh.new()
            # Angled pincer finger curving inward at the tip
            pts = [
                (0.0, 0.0, 0.0),
                (0.018, 0.032, 0.0),
                (0.016, 0.062, 0.0),
                (-0.004, 0.088, 0.0),
            ]
            for k in range(len(pts) - 1):
                p0, p1 = Vector(pts[k]), Vector(pts[k + 1])
                mid = 0.5 * (p0 + p1)
                seg = p1 - p0
                ret = bmesh.ops.create_cube(bm_pr, size=1.0)
                r_mat = seg.to_track_quat('Y', 'Z').to_matrix().to_4x4()
                s_mat = Matrix.Diagonal((0.0075 * (1.0 - 0.2 * k), seg.length * 1.08, 0.0085 * (1.0 - 0.2 * k), 1.0))
                bmesh.ops.transform(bm_pr, matrix=Matrix.Translation(mid) @ r_mat @ s_mat, verts=ret['verts'])
            pm = _make_mesh_obj(f"{tag}_ProngMesh_{ci}", bm_pr, mats["titanium"], col, bevel_w=0.0012)
            pm.parent = cpiv
            claws.append(cpiv)
    else:
        # RIGHT ARM: Flared Turbo-Suction Nozzle Wand with Glowing Intake Ring!
        bm_noz = bmesh.new()
        bmesh.ops.create_cone(bm_noz, cap_ends=False, segments=24, radius1=0.014, radius2=0.042, depth=0.078)
        bmesh.ops.rotate(bm_noz, matrix=Euler((-math.pi / 2, 0, 0)).to_matrix(), verts=bm_noz.verts)
        bmesh.ops.translate(bm_noz, vec=(0, 0.038, 0), verts=bm_noz.verts)
        noz_m = _make_mesh_obj(f"{tag}_SuctionNozzle", bm_noz, mats["gunmetal"], col, bevel_w=0.0015)
        sol = noz_m.modifiers.new("Solidify", 'SOLIDIFY')
        sol.thickness = 0.004
        noz_m.parent = wrist

        # Glowing intake ring inside nozzle rim!
        bm_ring = bmesh.new()
        n_seg = 24
        r_maj, r_min = 0.037, 0.0038
        rings = []
        for i in range(n_seg):
            a = 2.0 * math.pi * i / n_seg
            ca, sa = math.cos(a), math.sin(a)
            ring = []
            for j in range(8):
                b = 2.0 * math.pi * j / 8
                rr = r_maj + r_min * math.cos(b)
                ring.append(bm_ring.verts.new(Vector((ca * rr, 0.072 + r_min * math.sin(b), sa * rr))))
            rings.append(ring)
        for i in range(n_seg):
            inext = (i + 1) % n_seg
            for j in range(8):
                jnext = (j + 1) % 8
                bm_ring.faces.new((rings[i][j], rings[inext][j], rings[inext][jnext], rings[i][jnext]))
        rm = _make_mesh_obj(f"{tag}_NozzleRing", bm_ring, mats["led"], col)
        rm.parent = wrist

    return {
        "shoulder": shoulder,
        "elbow": elbow,
        "wrist": wrist,
        "claws": claws,
        "side": side,
    }


def _build_charging_dock(mats, col):
    """Build sleek wall charging dock station with power LED."""
    dock = bpy.data.objects.new("Vacuum_Dock", None)
    link_to_collection(dock, col)

    # Vertical tower backing
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=(0.18, 0.065, 0.14), verts=bm.verts)
    bmesh.ops.translate(bm, vec=(0, -0.04, 0.07), verts=bm.verts)
    tower = _make_mesh_obj("VacDock_Tower", bm, mats["gunmetal"], col, bevel_w=0.006)
    tower.parent = dock

    # Sloped floor charging pad
    bm2 = bmesh.new()
    bmesh.ops.create_cube(bm2, size=1.0)
    bmesh.ops.scale(bm2, vec=(0.20, 0.16, 0.014), verts=bm2.verts)
    bmesh.ops.translate(bm2, vec=(0, 0.04, 0.007), verts=bm2.verts)
    pad = _make_mesh_obj("VacDock_Pad", bm2, mats["rubber"], col, bevel_w=0.003)
    pad.parent = dock

    # Two copper charging contact strips
    for sx in (-0.045, 0.045):
        bm_c = bmesh.new()
        bmesh.ops.create_cube(bm_c, size=1.0)
        bmesh.ops.scale(bm_c, vec=(0.018, 0.045, 0.004), verts=bm_c.verts)
        bmesh.ops.translate(bm_c, vec=(sx, 0.055, 0.015), verts=bm_c.verts)
        cm = _make_mesh_obj(f"VacDock_Contact_{'R' if sx > 0 else 'L'}", bm_c, mats["copper"], col)
        cm.parent = dock

    # Tiny cozy white power LED dot on top of dock
    led_m, _, _ = make_principled_material(
        "VacDock_LED_Mat", base_color=(0.8, 1.0, 0.9, 1.0), emission_color=(0.6, 1.0, 0.85, 1.0), emission_strength=3.5
    )
    bm_l = bmesh.new()
    bmesh.ops.create_cone(bm_l, cap_ends=True, segments=12, radius1=0.006, radius2=0.006, depth=0.004)
    bmesh.ops.rotate(bm_l, matrix=Euler((math.pi / 2, 0, 0)).to_matrix(), verts=bm_l.verts)
    bmesh.ops.translate(bm_l, vec=(0, -0.006, 0.115), verts=bm_l.verts)
    lm = _make_mesh_obj("VacDock_LED", bm_l, led_m, col)
    lm.parent = dock

    return dock


def create_vacuum(collection_name="Robot_Vacuum"):
    """Build complete ROBO-V9 transforming robot vacuum + charging dock and return rig handle dict."""
    col = get_or_create_collection(collection_name)

    # Master floor-level root Empty (drives global XY position, Yaw, and custom properties!)
    root = bpy.data.objects.new("Vac_Root", None)
    root.empty_display_type = 'ARROWS'
    root.empty_display_size = 0.20
    root.rotation_mode = 'XYZ'
    root["mode_evil"] = 0.0      # 0.0 = cute friendly cyan, 1.0 = terrifying crimson red!
    root["transform"] = 0.0      # 0.0 = sleek retracted floor disc, 1.0 = full mecha-arachnid!
    link_to_collection(root, col)

    mats = _create_vacuum_materials(root)

    # Chassis Body Pivot (lifts along Z and pitches/rolls during walking, lunging, and staggering!)
    body = bpy.data.objects.new("Vac_Body", None)
    body.parent = root
    body.rotation_mode = 'XYZ'
    link_to_collection(body, col)

    # 1. Lower Chassis Base & Rubber Bumper Ring (diameter 0.35m, Z=0.010..0.058)
    bm_base = bmesh.new()
    bmesh.ops.create_cone(bm_base, cap_ends=True, segments=48, radius1=0.168, radius2=0.172, depth=0.044)
    bmesh.ops.translate(bm_base, vec=(0, 0, 0.032), verts=bm_base.verts)
    base_obj = _make_mesh_obj("Vac_LowerChassis", bm_base, mats["rubber"], col, bevel_w=0.003)
    base_obj.parent = body

    # Recessed dark smoked acrylic front IR bumper strip (+Y front arc!)
    bm_ir = bmesh.new()
    n_ir = 20
    r_ir = 0.1735
    verts_lo, verts_hi = [], []
    for i in range(n_ir + 1):
        ang = math.radians(35.0 + 110.0 * (i / n_ir))  # front arc around +Y (90 deg)
        ca, sa = math.cos(ang), math.sin(ang)
        verts_lo.append(bm_ir.verts.new(Vector((ca * r_ir, sa * r_ir, 0.022))))
        verts_hi.append(bm_ir.verts.new(Vector((ca * r_ir, sa * r_ir, 0.045))))
    for i in range(n_ir):
        bm_ir.faces.new((verts_lo[i], verts_lo[i + 1], verts_hi[i + 1], verts_hi[i]))
    ir_obj = _make_mesh_obj("Vac_FrontIRStrip", bm_ir, mats["glass"], col)
    sol_ir = ir_obj.modifiers.new("Solid", 'SOLIDIFY')
    sol_ir.thickness = 0.003
    ir_obj.parent = body

    # Internal Glowing Mechanical Core (exposed dramatically when the 4 top armor petals hinge open!)
    bm_core = bmesh.new()
    bmesh.ops.create_cone(bm_core, cap_ends=True, segments=32, radius1=0.145, radius2=0.135, depth=0.026)
    bmesh.ops.translate(bm_core, vec=(0, 0, 0.054), verts=bm_core.verts)
    core_obj = _make_mesh_obj("Vac_InnerCore", bm_core, mats["gunmetal"], col, bevel_w=0.002)
    core_obj.parent = body

    # Glowing crimson energy vent ring inside inner core
    bm_vent = bmesh.new()
    bmesh.ops.create_cone(bm_vent, cap_ends=True, segments=32, radius1=0.118, radius2=0.118, depth=0.012)
    bmesh.ops.translate(bm_vent, vec=(0, 0, 0.063), verts=bm_vent.verts)
    vent_obj = _make_mesh_obj("Vac_CoreGlowVent", bm_vent, mats["vent"], col)
    vent_obj.parent = body

    # Copper accent trim collar around chassis edge
    bm_trim = bmesh.new()
    bmesh.ops.create_cone(bm_trim, cap_ends=False, segments=48, radius1=0.171, radius2=0.171, depth=0.0055)
    bmesh.ops.translate(bm_trim, vec=(0, 0, 0.055), verts=bm_trim.verts)
    trim_obj = _make_mesh_obj("Vac_CopperTrim", bm_trim, mats["copper"], col)
    trim_obj.parent = body

    # 2. Four Split Top Armor Petals (hinge open during transformation!)
    petals = []
    for qi in range(4):
        p_obj, a_mid = _build_top_petal(f"Vac_Petal_{qi}", qi, mats, col)
        p_obj.parent = body
        petals.append((p_obj, a_mid))

    # 3. Rotating & Pop-Up LiDAR Optical Eye Turret!
    turret = bpy.data.objects.new("Vac_Turret", None)
    turret.parent = body
    turret.location = (0.0, 0.0, 0.066)
    turret.rotation_mode = 'XYZ'
    link_to_collection(turret, col)

    # Telescoping titanium neck stem underneath turret
    bm_stem = bmesh.new()
    bmesh.ops.create_cone(bm_stem, cap_ends=True, segments=24, radius1=0.046, radius2=0.044, depth=0.065)
    bmesh.ops.translate(bm_stem, vec=(0, 0, -0.025), verts=bm_stem.verts)
    stem_obj = _make_mesh_obj("Vac_TurretStem", bm_stem, mats["titanium"], col, bevel_w=0.0015)
    stem_obj.parent = turret

    # Sleek turret cap housing (0.108m diameter, matte obsidian + copper chamfer!)
    bm_th = bmesh.new()
    bmesh.ops.create_cone(bm_th, cap_ends=True, segments=36, radius1=0.054, radius2=0.050, depth=0.026)
    bmesh.ops.translate(bm_th, vec=(0, 0, 0.015), verts=bm_th.verts)
    th_obj = _make_mesh_obj("Vac_TurretCap", bm_th, mats["shell"], col, bevel_w=0.0025)
    th_obj.parent = turret

    # Glowing Status LED Ring encircling the top of the turret!
    bm_led = bmesh.new()
    n_l = 36
    r_maj, r_min = 0.049, 0.0036
    lrings = []
    for i in range(n_l):
        a = 2.0 * math.pi * i / n_l
        ca, sa = math.cos(a), math.sin(a)
        ring = []
        for j in range(8):
            b = 2.0 * math.pi * j / 8
            rr = r_maj + r_min * math.cos(b)
            ring.append(bm_led.verts.new(Vector((ca * rr, sa * rr, 0.027 + r_min * math.sin(b)))))
        lrings.append(ring)
    for i in range(n_l):
        inext = (i + 1) % n_l
        for j in range(8):
            jnext = (j + 1) % 8
            bm_led.faces.new((lrings[i][j], lrings[inext][j], lrings[inext][jnext], lrings[i][jnext]))
    led_ring_obj = _make_mesh_obj("Vac_LEDRing", bm_led, mats["led"], col)
    led_ring_obj.parent = turret

    # Menacing Front Optical Eye Aperture facing +Y on turret side (copper bezel + glowing iris core!)
    bm_bez = bmesh.new()
    bmesh.ops.create_cone(bm_bez, cap_ends=True, segments=24, radius1=0.016, radius2=0.014, depth=0.012)
    bmesh.ops.rotate(bm_bez, matrix=Euler((-math.pi / 2, 0, 0)).to_matrix(), verts=bm_bez.verts)
    bmesh.ops.translate(bm_bez, vec=(0, 0.051, 0.014), verts=bm_bez.verts)
    bez_obj = _make_mesh_obj("Vac_EyeBezel", bm_bez, mats["copper"], col, bevel_w=0.0012)
    bez_obj.parent = turret

    bm_eye = bmesh.new()
    bmesh.ops.create_uvsphere(bm_eye, u_segments=20, v_segments=14, radius=0.0115)
    bmesh.ops.scale(bm_eye, vec=(1.0, 0.65, 1.0), verts=bm_eye.verts)
    bmesh.ops.translate(bm_eye, vec=(0, 0.055, 0.014), verts=bm_eye.verts)
    eye_obj = _make_mesh_obj("Vac_EyeLens", bm_eye, mats["led"], col)
    eye_obj.parent = turret

    # REAL PRACTICAL RED SPOTLIGHT embedded inside the optical eye! (Casts moody crimson rim glow onto Milo & room!)
    spot_data = bpy.data.lights.new("Vac_EyeSpot_Light", 'SPOT')
    spot_data.color = (1.0, 0.015, 0.005)
    spot_data.energy = 0.0
    spot_data.spot_size = math.radians(52.0)
    spot_data.spot_blend = 0.72
    spot_data.shadow_soft_size = 0.04
    spot_obj = bpy.data.objects.new("Vac_EyeSpot", spot_data)
    spot_obj.parent = turret
    spot_obj.location = (0.0, 0.064, 0.014)
    # Spotlight points down -Z locally; rotate +90° around X so it points straight forward along +Y!
    spot_obj.rotation_euler = (math.radians(90.0), 0.0, 0.0)
    link_to_collection(spot_obj, col)

    # Drive spotlight energy directly from root["mode_evil"] (0W when cute -> 13W rich saturated crimson rim!)
    sdrv = spot_data.driver_add("energy").driver
    sdrv.type = 'SCRIPTED'
    sv = sdrv.variables.new()
    sv.name = "e"
    sv.type = 'SINGLE_PROP'
    sv.targets[0].id = root
    sv.targets[0].data_path = '["mode_evil"]'
    sdrv.expression = "max(0.0, e) ** 1.5 * 13.0"

    # 4. Spinning 3-Spoke Corner Sweeper Brush (front-right underside — super cute in Act I!)
    brush_piv = bpy.data.objects.new("Vac_SideBrush", None)
    brush_piv.parent = body
    brush_piv.location = (0.118, 0.112, 0.012)
    brush_piv.rotation_mode = 'XYZ'
    link_to_collection(brush_piv, col)

    bm_br = bmesh.new()
    bmesh.ops.create_cone(bm_br, cap_ends=True, segments=14, radius1=0.014, radius2=0.012, depth=0.008)
    for k in range(3):
        a = k * (2.0 * math.pi / 3.0)
        for sub in (-0.09, 0.0, 0.09):
            aa = a + sub
            ret = bmesh.ops.create_cube(bm_br, size=1.0)
            bmesh.ops.scale(bm_br, vec=(0.068, 0.0022, 0.0025), verts=ret['verts'])
            bmesh.ops.translate(bm_br, vec=(0.036, 0, -0.001), verts=ret['verts'])
            bmesh.ops.rotate(bm_br, matrix=Euler((0, 0, aa)).to_matrix(), verts=ret['verts'])
    br_obj = _make_mesh_obj("Vac_SideBrushMesh", bm_br, mats["brush"], col)
    br_obj.parent = brush_piv

    # 5. Four Articulated Arachnid Legs (FL=135°, FR=45°, BL=225°, BR=315°)
    leg_angles = [
        math.radians(42.0),   # 0: Front-Right
        math.radians(138.0),  # 1: Front-Left
        math.radians(222.0),  # 2: Back-Left
        math.radians(318.0),  # 3: Back-Right
    ]
    legs = [_build_arachnid_leg(i, a, body, mats, col) for i, a in enumerate(leg_angles)]

    # 6. Two Articulated Utility Combat Arms (Left = 3-prong grabber claw, Right = turbo-suction wand)
    arm_L = _build_utility_arm(-1, body, mats, col)
    arm_R = _build_utility_arm(+1, body, mats, col)

    # 7. Matching Wall Charging Dock
    dock = _build_charging_dock(mats, col)

    vac = {
        "root": root,
        "body": body,
        "turret": turret,
        "petals": petals,
        "brush": brush_piv,
        "legs": legs,
        "arm_L": arm_L,
        "arm_R": arm_R,
        "eye_spot": spot_obj,
        "dock": dock,
        "materials": mats,
        "collection": col,
    }

    # Initialize neatly retracted on floor!
    apply_vacuum_pose(vac, transform=0.0, evil=0.0)
    return vac


def apply_vacuum_pose(
    vac,
    transform=0.0,
    evil=0.0,
    body_z_extra=0.0,
    body_pitch=0.0,
    body_roll=0.0,
    turret_yaw=0.0,
    brush_spin=0.0,
    leg_overrides=None,
    arm_L_pose=None,
    arm_R_pose=None,
    claw_open=0.4,
):
    """Apply clean kinematic pose to ROBO-V9 for any transformation state t in [0, 1].

    At t=0.0: 100% sleek retracted disc sitting flush on floor, legs/arms hidden cleanly inside!
    At t=1.0: Full towering arachnid mecha stance (body ~0.40m off floor, 4 planted spider legs,
              raised top armor petals, popped LiDAR optical eye, extended articulated combat arms!).
    """
    t = max(0.0, min(1.0, float(transform)))
    # Smoothstep easing for mechanical grace
    ts = t * t * (3.0 - 2.0 * t)
    # Legs deploy quickly across t in [0.08, 0.72]; petals open [0.0, 0.45]; arms deploy [0.35, 0.95]
    t_petal = max(0.0, min(1.0, t / 0.45))
    t_petal_s = t_petal * t_petal * (3.0 - 2.0 * t_petal)
    t_leg = max(0.0, min(1.0, (t - 0.05) / 0.65))
    t_leg_s = t_leg * t_leg * (3.0 - 2.0 * t_leg)
    t_arm = max(0.0, min(1.0, (t - 0.30) / 0.65))
    t_arm_s = t_arm * t_arm * (3.0 - 2.0 * t_arm)

    vac["root"]["mode_evil"] = max(0.0, min(1.0, float(evil)))
    vac["root"]["transform"] = t

    # Body height: sits at 0.0 when retracted, hoists up to 0.38m + extra when on spider legs!
    body_lift = 0.38 * (t_leg_s ** 1.15) + body_z_extra
    vac["body"].location = (0.0, 0.0, body_lift)
    vac["body"].rotation_euler = (body_pitch, body_roll, 0.0)

    # Turret pops up +0.075m cleanly above opened armor petals and glares slightly down when tall!
    vac["turret"].location = (0.0, 0.0, 0.066 + 0.075 * t_petal_s)
    vac["turret"].rotation_euler = (-math.radians(10.0 * t_leg_s), 0.0, turret_yaw)

    # Corner sweeper brush spin
    vac["brush"].rotation_euler = (0.0, 0.0, brush_spin)

    # Top armor petals hinge outward & upward cleanly along their radial axes!
    for p_obj, a_mid in vac["petals"]:
        # Tilt around tangent axis (-sin(a_mid), cos(a_mid), 0)
        tilt = math.radians(36.0) * t_petal_s
        axis = Vector((-math.sin(a_mid), math.cos(a_mid), 0.0))
        p_obj.rotation_mode = 'AXIS_ANGLE'
        p_obj.rotation_axis_angle = (-tilt, axis.x, axis.y, axis.z)

    # Four Arachnid Legs: scale smoothly from hidden inside bay (t=0) -> full scale (t>0.12) + true 2-bone IK!
    # At t=0, scale=0.001 so zero geometry ever clips outside the sleek disc!
    leg_scale = max(0.001, min(1.0, t / 0.14)) if t > 0.005 else 0.001
    for i, leg in enumerate(vac["legs"]):
        leg["coxa"].scale = (leg_scale, leg_scale, leg_scale)
        # Default spider arch angles (in local +X outward, +Y right-hand pitch: negative Y = arch UP!)
        # Compute analytical exact floor-touch angles for femur & tibia so feet PLANT SOLIDLY on Z=0!
        yaw_off = 0.0
        step_z = 0.0
        reach_r = 0.24 + 0.12 * t_leg_s  # horizontal reach beyond coxa pivot
        if leg_overrides and i in leg_overrides:
            ov = leg_overrides[i]
            yaw_off = ov.get("yaw", 0.0)
            step_z = ov.get("lift", 0.0)
            reach_r = ov.get("reach", reach_r)

        leg["coxa"].rotation_euler = (0.0, 0.0, leg["base_angle"] + yaw_off)

        # Target foot position in coxa local (X = outward horizontal, Z = vertical down to floor!)
        coxa_world_z = body_lift + 0.036
        # Local target vector from femur pivot (0.032, 0) to foot (dx, dz)
        dx = max(0.08, reach_r)
        dz = -(coxa_world_z - step_z)
        L1 = leg["femur_len"]
        L2 = leg["tibia_len"]
        dist = math.sqrt(dx * dx + dz * dz)
        dist = max(abs(L1 - L2) + 0.02, min(L1 + L2 - 0.015, dist))

        # Law of cosines: knee arches UPWARD (spider-like high knee!)
        cos_k = max(-1.0, min(1.0, (L1 * L1 + L2 * L2 - dist * dist) / (2.0 * L1 * L2)))
        knee_interior = math.acos(cos_k)
        # Angle from +X to target (dx, dz) in X-Z plane (pitch around +Y: positive Y rot tilts +X DOWN toward -Z!)
        base_ang = math.atan2(-dz, dx)  # positive when target is below coxa
        cos_a = max(-1.0, min(1.0, (L1 * L1 + dist * dist - L2 * L2) / (2.0 * L1 * dist)))
        alpha = math.acos(cos_a)

        # Spider knee HIGH UP: femur pitches UP by (base_ang - alpha), tibia bends sharply DOWN by (pi - knee_interior)
        femur_pitch = base_ang - alpha
        tibia_pitch = math.pi - knee_interior

        # Blend from tucked fold at low t into analytical IK planted stance!
        leg["femur"].rotation_euler = (0.0, femur_pitch, 0.0)
        leg["tibia"].rotation_euler = (0.0, tibia_pitch, 0.0)

    # Two Utility Combat Arms (scale smoothly out from hidden side bay as petals open!)
    arm_scale = max(0.001, min(1.0, (t - 0.22) / 0.18)) if t > 0.22 else 0.001
    for arm, pose in [(vac["arm_L"], arm_L_pose), (vac["arm_R"], arm_R_pose)]:
        s = arm["side"]
        arm["shoulder"].scale = (arm_scale, arm_scale, arm_scale)
        # Default dramatic menacing combat-ready pose aiming forward toward Milo!
        sh_rot = (math.radians(8 * t_arm_s), 0.0, s * math.radians(-34 * t_arm_s))
        el_rot = (math.radians(-26 * t_arm_s), 0.0, s * math.radians(40 * t_arm_s))
        wr_rot = (math.radians(-10 * t_arm_s), 0.0, 0.0)
        if pose:
            sh_rot = pose.get("shoulder", sh_rot)
            el_rot = pose.get("elbow", el_rot)
            wr_rot = pose.get("wrist", wr_rot)
        arm["shoulder"].rotation_euler = sh_rot
        arm["elbow"].rotation_euler = el_rot
        arm["wrist"].rotation_euler = wr_rot

        # Open/close 3-prong mechanical claw fingers
        for cpiv in arm["claws"]:
            ang_open = math.radians(-8.0 + 36.0 * claw_open)
            # Rotate outward around local Z (spreading prongs!)
            cpiv.rotation_euler.z = -ang_open


def _render_lookdev():
    """Render 3 lookdev views of ROBO-V9: Cute Compact Cyan, Mid-Transform, and Full Crimson Mecha!"""
    from src.common.blender_utils import clear_scene
    clear_scene()
    configure_cycles_metal(width=960, height=540, samples=32, motion_blur=False)

    vac = create_vacuum()
    vac["dock"].location = (0.0, -0.55, 0.0)

    # Warm oak-toned studio floor
    bpy.ops.mesh.primitive_plane_add(size=8.0, location=(0, 0, 0))
    floor = bpy.context.active_object
    fmat, _, _ = make_principled_material("VacLookdevFloor", base_color=(0.30, 0.20, 0.12, 1.0), roughness=0.32)
    floor.data.materials.append(fmat)

    world = bpy.data.worlds.new("VacWorld")
    bpy.context.scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    bg.inputs["Color"].default_value = (0.07, 0.08, 0.11, 1.0)
    bg.inputs["Strength"].default_value = 0.45

    def add_area(name, loc, target, energy, size, color):
        ld = bpy.data.lights.new(name, 'AREA')
        ld.energy = energy
        ld.size = size
        ld.color = color
        lo = bpy.data.objects.new(name, ld)
        bpy.context.scene.collection.objects.link(lo)
        lo.location = Vector(loc)
        lo.rotation_mode = 'QUATERNION'
        lo.rotation_quaternion = look_at_quat(loc, target)

    add_area("Key",  (1.1, 1.3, 1.2), (0, 0, 0.25), 110.0, 0.9, (1.0, 0.90, 0.78))
    add_area("Fill", (-1.3, 0.8, 0.9), (0, 0, 0.25), 32.0, 1.3, (0.65, 0.80, 1.0))
    add_area("Rim",  (-0.5, -1.4, 0.9), (0, 0, 0.28), 85.0, 0.7, (1.0, 0.84, 0.65))

    cam_d = bpy.data.cameras.new("Cam")
    cam = bpy.data.objects.new("Cam", cam_d)
    bpy.context.scene.collection.objects.link(cam)
    bpy.context.scene.camera = cam

    os.makedirs(LOOKDEV_DIR, exist_ok=True)
    shots = [
        ("vac_01_cute_cyan",  (0.45, 0.62, 0.34), (0.0, 0.0, 0.05), 48, 0.0, 0.0),
        ("vac_02_unfolding",  (0.62, 0.88, 0.42), (0.0, 0.05, 0.24), 42, 0.55, 0.85),
        ("vac_03_mecha_evil", (0.65, 1.08, 0.22), (0.0, 0.06, 0.34), 32, 1.0, 1.0),
    ]
    for tag, pos, tgt, lens, tr, ev in shots:
        apply_vacuum_pose(
            vac,
            transform=tr,
            evil=ev,
            turret_yaw=math.radians(-18 if tr > 0.5 else 0),
            claw_open=0.75,
        )
        bpy.context.view_layer.update()
        cam_d.lens = lens
        cam.location = Vector(pos)
        cam.rotation_mode = 'QUATERNION'
        cam.rotation_quaternion = look_at_quat(pos, tgt)
        bpy.context.scene.render.filepath = os.path.join(LOOKDEV_DIR, f"{tag}.png")
        bpy.ops.render.render(write_still=True)
        print("Rendered:", tag)


if __name__ == "__main__":
    _render_lookdev()
