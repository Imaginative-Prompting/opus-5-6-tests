"""Sunlit mid-century craftsman open-plan kitchen & living room environment.

Master Room Bounds:
  X: -3.20 .. +3.20 (West front entryway/credenza -> East sunlit picture window)
  Y: -2.40 .. +2.80 (South foreground/sofa -> North kitchen cabinets & shelves)
  Z:  0.00 ..  2.80 (Planked honey-oak floor -> ceiling with pendant lights)
"""
import os
import sys
import math
import random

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


def _add_box(name, center, size, mat, col, bevel_w=0.0, rot=(0, 0, 0)):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=size, verts=bm.verts)
    mesh = bpy.data.meshes.new(name + "_Mesh")
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    obj.location = Vector(center)
    obj.rotation_euler = Euler(rot, 'XYZ')
    if mat:
        obj.data.materials.append(mat)
    if bevel_w > 0.0:
        b = obj.modifiers.new("Bevel", 'BEVEL')
        b.width = bevel_w
        b.segments = 2
    set_smooth_shading(obj)
    link_to_collection(obj, col)
    return obj


def _make_oak_wood_material(name="Env_OakFloor_Mat", dark_tint=1.0, roughness_base=0.28):
    """Rich procedural honey-oak hardwood shader with woodgrain, plank variation, and satin clearcoat."""
    mat, nt, bsdf = make_principled_material(
        name, roughness=roughness_base, coat_weight=0.22, coat_roughness=0.18
    )
    tc = nt.nodes.new('ShaderNodeTexCoord')
    mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Scale'].default_value = (1.6, 14.0, 4.0)
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector'])

    # Woodgrain rings via Wave + Noise distortion
    noise = nt.nodes.new('ShaderNodeTexNoise')
    noise.inputs['Scale'].default_value = 3.5
    noise.inputs['Detail'].default_value = 6.0
    noise.inputs['Roughness'].default_value = 0.65
    nt.links.new(mp.outputs['Vector'], noise.inputs['Vector'])

    wave = nt.nodes.new('ShaderNodeTexWave')
    wave.wave_type = 'BANDS'
    wave.bands_direction = 'Y'
    wave.inputs['Scale'].default_value = 4.2
    wave.inputs['Distortion'].default_value = 7.5
    wave.inputs['Detail'].default_value = 5.0
    nt.links.new(mp.outputs['Vector'], wave.inputs['Vector'])

    # Per-object / plank color variation
    oinfo = nt.nodes.new('ShaderNodeObjectInfo')
    mix_grain = nt.nodes.new('ShaderNodeMix')
    mix_grain.data_type = 'RGBA'
    c1 = (0.34 * dark_tint, 0.19 * dark_tint, 0.085 * dark_tint, 1.0)
    c2 = (0.18 * dark_tint, 0.095 * dark_tint, 0.038 * dark_tint, 1.0)
    mix_grain.inputs['A'].default_value = c1
    mix_grain.inputs['B'].default_value = c2
    nt.links.new(wave.outputs['Fac'], mix_grain.inputs['Factor'])

    # Subtle random warm/cool plank shift
    hsv = nt.nodes.new('ShaderNodeHueSaturation')
    map_v = nt.nodes.new('ShaderNodeMapRange')
    map_v.inputs['To Min'].default_value = 0.84
    map_v.inputs['To Max'].default_value = 1.16
    nt.links.new(oinfo.outputs['Random'], map_v.inputs['Value'])
    nt.links.new(map_v.outputs['Result'], hsv.inputs['Value'])
    nt.links.new(mix_grain.outputs['Result'], hsv.inputs['Color'])
    nt.links.new(hsv.outputs['Color'], bsdf.inputs['Base Color'])

    # Roughness variation from woodgrain pores
    rmap = nt.nodes.new('ShaderNodeMapRange')
    rmap.inputs['To Min'].default_value = roughness_base - 0.08
    rmap.inputs['To Max'].default_value = roughness_base + 0.14
    nt.links.new(noise.outputs['Fac'], rmap.inputs['Value'])
    nt.links.new(rmap.outputs['Result'], bsdf.inputs['Roughness'])

    # Subtle micro-bump from woodgrain
    bump = nt.nodes.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = 0.045
    bump.inputs['Distance'].default_value = 0.002
    nt.links.new(wave.outputs['Fac'], bump.inputs['Height'])
    nt.links.new(bump.outputs['Normal'], bsdf.inputs['Normal'])
    return mat


def _make_marble_material(name="Env_CarraraMarble_Mat"):
    """Polished white Carrara marble countertop with delicate grey-gold mineral veining."""
    mat, nt, bsdf = make_principled_material(
        name, roughness=0.14, coat_weight=0.55, coat_roughness=0.06
    )
    tc = nt.nodes.new('ShaderNodeTexCoord')
    wave = nt.nodes.new('ShaderNodeTexWave')
    wave.wave_type = 'BANDS'
    wave.bands_direction = 'DIAGONAL'
    wave.inputs['Scale'].default_value = 2.4
    wave.inputs['Distortion'].default_value = 12.0
    wave.inputs['Detail'].default_value = 8.0
    wave.inputs['Detail Roughness'].default_value = 0.65
    nt.links.new(tc.outputs['Object'], wave.inputs['Vector'])

    ramp = nt.nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = (0.48, 0.47, 0.45, 1.0)
    e1 = ramp.color_ramp.elements.new(0.16)
    e1.color = (0.86, 0.85, 0.82, 1.0)
    ramp.color_ramp.elements[-1].position = 1.0
    ramp.color_ramp.elements[-1].color = (0.92, 0.91, 0.88, 1.0)
    nt.links.new(wave.outputs['Fac'], ramp.inputs['Fac'])
    nt.links.new(ramp.outputs['Color'], bsdf.inputs['Base Color'])
    return mat


def _make_plaster_wall_material(name="Env_WarmWall_Mat", color=(0.78, 0.74, 0.67, 1.0)):
    """Soft sunlit warm cream-linen matte plaster wall with subtle trowel micro-texture."""
    mat, nt, bsdf = make_principled_material(name, base_color=color, roughness=0.78)
    tc = nt.nodes.new('ShaderNodeTexCoord')
    noise = nt.nodes.new('ShaderNodeTexNoise')
    noise.inputs['Scale'].default_value = 18.0
    noise.inputs['Detail'].default_value = 5.0
    nt.links.new(tc.outputs['Object'], noise.inputs['Vector'])
    bump = nt.nodes.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = 0.03
    bump.inputs['Distance'].default_value = 0.002
    nt.links.new(noise.outputs['Fac'], bump.inputs['Height'])
    nt.links.new(bump.outputs['Normal'], bsdf.inputs['Normal'])
    return mat


def _make_subway_tile_material(name="Env_SubwayTile_Mat"):
    """Glossy handmade warm cream ceramic subway tile backsplash (true horizontal running bond on XZ wall!)."""
    mat, nt, bsdf = make_principled_material(
        name, base_color=(0.86, 0.83, 0.77, 1.0), roughness=0.18, coat_weight=0.65, coat_roughness=0.08
    )
    tc = nt.nodes.new('ShaderNodeTexCoord')
    mp = nt.nodes.new('ShaderNodeMapping')
    mp.inputs['Rotation'].default_value = (math.pi / 2.0, 0.0, 0.0)
    nt.links.new(tc.outputs['Object'], mp.inputs['Vector'])

    brick = nt.nodes.new('ShaderNodeTexBrick')
    brick.offset = 0.5
    brick.inputs['Color1'].default_value = (0.89, 0.86, 0.80, 1.0)
    brick.inputs['Color2'].default_value = (0.82, 0.79, 0.73, 1.0)
    brick.inputs['Mortar'].default_value = (0.56, 0.53, 0.48, 1.0)
    brick.inputs['Scale'].default_value = 3.8
    brick.inputs['Mortar Size'].default_value = 0.015
    brick.inputs['Mortar Smooth'].default_value = 0.15
    brick.inputs['Brick Width'].default_value = 0.58
    brick.inputs['Row Height'].default_value = 0.24
    nt.links.new(mp.outputs['Vector'], brick.inputs['Vector'])
    nt.links.new(brick.outputs['Color'], bsdf.inputs['Base Color'])

    bump = nt.nodes.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = 0.14
    bump.inputs['Distance'].default_value = 0.003
    nt.links.new(brick.outputs['Fac'], bump.inputs['Height'])
    nt.links.new(bump.outputs['Normal'], bsdf.inputs['Normal'])
    return mat


def _make_woven_rug_material(name="Env_WovenRug_Mat"):
    """Cozy mid-century woven cream-and-terracotta geometric area rug."""
    mat, nt, bsdf = make_principled_material(
        name, roughness=0.92, sheen_weight=0.75, sheen_roughness=0.65
    )
    tc = nt.nodes.new('ShaderNodeTexCoord')
    sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    nt.links.new(tc.outputs['Generated'], sep.inputs['Vector'])

    # Woven yarn cross-hatch bump
    checker = nt.nodes.new('ShaderNodeTexChecker')
    checker.inputs['Scale'].default_value = 140.0
    nt.links.new(tc.outputs['Generated'], checker.inputs['Vector'])
    bump = nt.nodes.new('ShaderNodeBump')
    bump.inputs['Strength'].default_value = 0.18
    bump.inputs['Distance'].default_value = 0.004
    nt.links.new(checker.outputs['Fac'], bump.inputs['Height'])
    nt.links.new(bump.outputs['Normal'], bsdf.inputs['Normal'])

    # Geometric warm cream & terracotta stripe bands along X
    wave = nt.nodes.new('ShaderNodeTexWave')
    wave.wave_type = 'BANDS'
    wave.bands_direction = 'X'
    wave.inputs['Scale'].default_value = 3.2
    wave.inputs['Distortion'].default_value = 0.4
    nt.links.new(tc.outputs['Generated'], wave.inputs['Vector'])

    ramp = nt.nodes.new('ShaderNodeValToRGB')
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = (0.76, 0.70, 0.60, 1.0)  # Warm oatmeal cream
    e1 = ramp.color_ramp.elements.new(0.68)
    e1.color = (0.74, 0.67, 0.56, 1.0)
    e2 = ramp.color_ramp.elements.new(0.75)
    e2.color = (0.52, 0.21, 0.12, 1.0)  # Terracotta accent stripe
    ramp.color_ramp.elements[-1].position = 0.90
    ramp.color_ramp.elements[-1].color = (0.20, 0.25, 0.24, 1.0)  # Slate-sage accent line
    nt.links.new(wave.outputs['Fac'], ramp.inputs['Fac'])
    nt.links.new(ramp.outputs['Color'], bsdf.inputs['Base Color'])
    return mat


def _build_hardwood_floor(oak_mat, col):
    """Build real beveled honey-oak floorboards across X:-3.4..+3.4, Y:-2.6..+3.0."""
    # Individually planked strips with tiny real bevel grooves catch gorgeous grazing sunlight!
    rng = random.Random(42)
    plank_w = 0.165
    y = -2.55
    idx = 0
    while y < 2.95:
        x = -3.35 - rng.uniform(0.0, 0.9)
        while x < 3.35:
            plen = rng.uniform(1.35, 2.25)
            cx = x + plen * 0.5
            cy = y + plank_w * 0.5
            # Slight 0.4mm gap between planks catches realistic specular highlight seams!
            bm = bmesh.new()
            bmesh.ops.create_cube(bm, size=1.0)
            bmesh.ops.scale(bm, vec=(plen - 0.002, plank_w - 0.002, 0.022), verts=bm.verts)
            mesh = bpy.data.meshes.new(f"FloorPlank_{idx}_Mesh")
            bm.to_mesh(mesh)
            bm.free()
            obj = bpy.data.objects.new(f"FloorPlank_{idx}", mesh)
            obj.location = (cx, cy, -0.011)
            obj.data.materials.append(oak_mat)
            link_to_collection(obj, col)
            x += plen
            idx += 1
        y += plank_w

    # Dark subfloor plane right beneath gaps so zero light leaks through seams
    sub_mat, _, _ = make_principled_material("Env_Subfloor", base_color=(0.04, 0.025, 0.012, 1.0), roughness=0.9)
    _add_box("Floor_SubBase", (0.0, 0.2, -0.025), (7.0, 5.8, 0.01), sub_mat, col)


def _build_shaker_cabinet_row(name_prefix, x0, x1, y_front, depth, height, sage_mat, brass_mat, marble_mat, col, has_top=True):
    """Build detailed craftsman sage-green shaker cabinets with recessed door frames & brass pulls."""
    width = x1 - x0
    cx = 0.5 * (x0 + x1)
    cy = y_front + 0.5 * depth

    # Main cabinet carcass
    _add_box(f"{name_prefix}_Carcass", (cx, cy, height * 0.5 - 0.02), (width, depth - 0.02, height - 0.04), sage_mat, col, bevel_w=0.003)
    # Recessed dark toe kick along floor
    kick_mat, _, _ = make_principled_material("Env_ToeKick_Mat", base_color=(0.08, 0.10, 0.09, 1.0), roughness=0.6)
    _add_box(f"{name_prefix}_ToeKick", (cx, cy + 0.03, 0.045), (width - 0.02, depth - 0.08, 0.09), kick_mat, col)

    # Individual shaker doors with framed rails + brushed brass pulls
    n_doors = max(2, int(round(width / 0.52)))
    dw = width / n_doors
    for i in range(n_doors):
        dx = x0 + (i + 0.5) * dw
        # Outer shaker door frame (slightly proud of carcass)
        _add_box(f"{name_prefix}_Door_{i}", (dx, y_front - 0.008, 0.46), (dw - 0.008, 0.018, 0.64), sage_mat, col, bevel_w=0.002)
        # Inner slightly recessed shaker panel (adds rich architectural shadows!)
        _add_box(f"{name_prefix}_Panel_{i}", (dx, y_front - 0.003, 0.46), (dw - 0.11, 0.014, 0.52), sage_mat, col, bevel_w=0.002)
        # Top drawer front
        _add_box(f"{name_prefix}_Drawer_{i}", (dx, y_front - 0.008, 0.82), (dw - 0.008, 0.018, 0.13), sage_mat, col, bevel_w=0.002)
        # Brass drawer bar pull
        _add_box(f"{name_prefix}_DrawPull_{i}", (dx, y_front - 0.030, 0.82), (0.11, 0.010, 0.010), brass_mat, col, bevel_w=0.002)
        # Brass door vertical pull near inner seam
        pull_x = dx + (dw * 0.36 if i % 2 == 0 else -dw * 0.36)
        _add_box(f"{name_prefix}_DoorPull_{i}", (pull_x, y_front - 0.030, 0.66), (0.010, 0.010, 0.11), brass_mat, col, bevel_w=0.002)

    if has_top:
        # Thick gleaming Carrara marble countertop overhanging 2.5cm!
        _add_box(f"{name_prefix}_Counter", (cx, cy - 0.012, height - 0.020), (width + 0.04, depth + 0.035, 0.040), marble_mat, col, bevel_w=0.004)


def _build_barstool(name, loc, walnut_mat, black_metal_mat, col):
    """Build sleek mid-century curved-seat oak & matte-black metal barstool (seat top at Z = 0.64m!)."""
    root = bpy.data.objects.new(name, None)
    root.location = Vector(loc)
    root.rotation_mode = 'XYZ'
    link_to_collection(root, col)

    # Sculpted curved oak seat pan (Z = 0.615..0.640)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        # Gentle saddle curve!
        saddle = 0.010 * (v.co.x ** 2) * 4.0
        v.co = Vector((v.co.x * 0.38, v.co.y * 0.32, 0.625 + v.co.z * 0.028 + saddle))
    seat = bpy.data.objects.new(name + "_Seat", bpy.data.meshes.new(name + "_Seat_M"))
    bm.to_mesh(seat.data)
    bm.free()
    seat.data.materials.append(walnut_mat)
    b = seat.modifiers.new("Bevel", 'BEVEL')
    b.width = 0.008
    b.segments = 3
    set_smooth_shading(seat)
    seat.parent = root
    link_to_collection(seat, col)

    # Low curved oak backrest lip on rear (-Y)
    back = _add_box(name + "_BackLip", (0.0, -0.155, 0.70), (0.36, 0.026, 0.11), walnut_mat, col, bevel_w=0.006, rot=(-0.15, 0, 0))
    back.parent = root

    # Four splayed slim matte-black steel legs + footrest bars
    bm_l = bmesh.new()
    for sx in (-1, 1):
        for sy in (-1, 1):
            p_top = Vector((sx * 0.14, sy * 0.12, 0.615))
            p_bot = Vector((sx * 0.20, sy * 0.18, 0.005))
            seg = p_top - p_bot
            mid = 0.5 * (p_top + p_bot)
            ret = bmesh.ops.create_cone(bm_l, cap_ends=True, segments=10, radius1=0.011, radius2=0.013, depth=seg.length)
            rm = seg.to_track_quat('Z', 'Y').to_matrix().to_4x4()
            bmesh.ops.transform(bm_l, matrix=Matrix.Translation(mid) @ rm, verts=ret['verts'])
    # Horizontal footrest rungs at Z = 0.22
    for sy in (-1, 1):
        ret = bmesh.ops.create_cone(bm_l, cap_ends=True, segments=10, radius1=0.008, radius2=0.008, depth=0.36)
        bmesh.ops.rotate(bm_l, matrix=Euler((0, math.pi / 2, 0)).to_matrix(), verts=ret['verts'])
        bmesh.ops.translate(bm_l, vec=(0, sy * 0.16, 0.22), verts=ret['verts'])
    for sx in (-1, 1):
        ret = bmesh.ops.create_cone(bm_l, cap_ends=True, segments=10, radius1=0.008, radius2=0.008, depth=0.32)
        bmesh.ops.rotate(bm_l, matrix=Euler((math.pi / 2, 0, 0)).to_matrix(), verts=ret['verts'])
        bmesh.ops.translate(bm_l, vec=(sx * 0.18, 0, 0.22), verts=ret['verts'])

    lmesh = bpy.data.meshes.new(name + "_Frame_M")
    bm_l.to_mesh(lmesh)
    bm_l.free()
    frame = bpy.data.objects.new(name + "_Frame", lmesh)
    frame.data.materials.append(black_metal_mat)
    set_smooth_shading(frame)
    frame.parent = root
    link_to_collection(frame, col)

    return root


def _build_front_door(walnut_mat, trim_mat, brass_mat, frosted_glass_mat, col):
    """Build hinged craftsman front entry door on West Wall (X = -3.20, Y: -0.35..+0.58) with animated brass doorknob!"""
    # Door frame jambs & header on West wall
    _add_box("Door_Jamb_N", (-3.16,  0.60, 1.07), (0.14, 0.055, 2.16), trim_mat, col, bevel_w=0.003)
    _add_box("Door_Jamb_S", (-3.16, -0.37, 1.07), (0.14, 0.055, 2.16), trim_mat, col, bevel_w=0.003)
    _add_box("Door_Header", (-3.16, -0.10, 2.16), (0.14, 1.54, 0.075), trim_mat, col, bevel_w=0.003)
    # Sidelight frosted glass window next to door (Y: -0.82..-0.40) — glows with warm exterior light!
    _add_box("Door_Sidelight_Glass", (-3.22, -0.61, 1.10), (0.02, 0.40, 1.98), frosted_glass_mat, col)
    _add_box("Door_Sidelight_FrameS", (-3.16, -0.84, 1.07), (0.14, 0.055, 2.16), trim_mat, col, bevel_w=0.003)
    for mz in (0.55, 1.10, 1.65):
        _add_box(f"Door_Sidelight_Mul_{mz:.2f}", (-3.19, -0.61, mz), (0.04, 0.42, 0.025), trim_mat, col)

    # Door Hinge Pivot at (-3.18, +0.57, 0.0) — rotating around Z by NEGATIVE angle swings door INWARD into +X room!
    door_hinge = bpy.data.objects.new("FrontDoor_Hinge", None)
    door_hinge.location = (-3.18, 0.57, 0.0)
    door_hinge.rotation_mode = 'XYZ'
    link_to_collection(door_hinge, col)

    # Walnut craftsman door leaf (local Y goes from 0 down to -0.92!)
    leaf = _add_box("FrontDoor_Leaf", (0.0, -0.46, 1.06), (0.048, 0.92, 2.12), walnut_mat, col, bevel_w=0.003)
    leaf.parent = door_hinge
    # Subtle craftsman recessed trim panels on interior face (+X)
    for pz, ph in [(0.52, 0.68), (1.50, 0.78)]:
        p = _add_box(f"FrontDoor_Panel_{pz:.1f}", (0.026, -0.46, pz), (0.012, 0.62, ph), walnut_mat, col, bevel_w=0.004)
        p.parent = door_hinge

    # Hero Brass Doorknob & Rose Escutcheon Plate (at local Y = -0.82, Z = 0.98 — Hero insert in Shot 14!)
    knob_piv = bpy.data.objects.new("FrontDoor_KnobPivot", None)
    knob_piv.parent = door_hinge
    knob_piv.location = (0.028, -0.82, 0.98)
    knob_piv.rotation_mode = 'XYZ'
    link_to_collection(knob_piv, col)

    # Brass backplate
    bm_bp = bmesh.new()
    bmesh.ops.create_cone(bm_bp, cap_ends=True, segments=24, radius1=0.036, radius2=0.034, depth=0.008)
    bmesh.ops.rotate(bm_bp, matrix=Euler((0, math.pi / 2, 0)).to_matrix(), verts=bm_bp.verts)
    bp = bpy.data.objects.new("FrontDoor_KnobPlate", bpy.data.meshes.new("KnobPlate_M"))
    bm_bp.to_mesh(bp.data)
    bm_bp.free()
    bp.data.materials.append(brass_mat)
    set_smooth_shading(bp)
    bp.parent = knob_piv
    link_to_collection(bp, col)

    # Brass lever handle (rotating around local X makes the lever press down visually on camera!)
    bm_lv = bmesh.new()
    # Spindle neck
    bmesh.ops.create_cone(bm_lv, cap_ends=True, segments=16, radius1=0.011, radius2=0.010, depth=0.052)
    bmesh.ops.rotate(bm_lv, matrix=Euler((0, math.pi / 2, 0)).to_matrix(), verts=bm_lv.verts)
    bmesh.ops.translate(bm_lv, vec=(0.026, 0, 0), verts=bm_lv.verts)
    # Sleek modern brass lever handle extending along +Y
    ret = bmesh.ops.create_cube(bm_lv, size=1.0)
    bmesh.ops.scale(bm_lv, vec=(0.016, 0.115, 0.018), verts=ret['verts'])
    bmesh.ops.translate(bm_lv, vec=(0.052, 0.048, 0), verts=ret['verts'])
    lv_mesh = bpy.data.meshes.new("KnobLever_M")
    bm_lv.to_mesh(lv_mesh)
    bm_lv.free()
    lv = bpy.data.objects.new("FrontDoor_Lever", lv_mesh)
    lv.data.materials.append(brass_mat)
    b = lv.modifiers.new("Bevel", 'BEVEL')
    b.width = 0.004
    b.segments = 2
    set_smooth_shading(lv)
    lv.parent = knob_piv
    link_to_collection(lv, col)

    # Deadbolt above lever
    bm_db = bmesh.new()
    bmesh.ops.create_cone(bm_db, cap_ends=True, segments=20, radius1=0.024, radius2=0.022, depth=0.012)
    bmesh.ops.rotate(bm_db, matrix=Euler((0, math.pi / 2, 0)).to_matrix(), verts=bm_db.verts)
    bmesh.ops.translate(bm_db, vec=(0.006, 0, 0.12), verts=bm_db.verts)
    db_mesh = bpy.data.meshes.new("Deadbolt_M")
    bm_db.to_mesh(db_mesh)
    bm_db.free()
    db = bpy.data.objects.new("FrontDoor_Deadbolt", db_mesh)
    db.data.materials.append(brass_mat)
    set_smooth_shading(db)
    db.parent = knob_piv
    link_to_collection(db, col)

    return door_hinge, knob_piv


def _build_armchair_and_decor(walnut_mat, oak_mat, brass_mat, black_metal_mat, col):
    """Build cozy mid-century armchair, walnut credenza, framed art, cat scratcher, pendant lights."""
    # 1. Cozy Mid-Century Mustard-Terracotta Armchair in SW corner (-1.85, -1.55) angled toward room center
    fabric_mat, _, _ = make_principled_material(
        "Env_ChairFabric_Mat", base_color=(0.55, 0.27, 0.12, 1.0), roughness=0.90, sheen_weight=0.75
    )
    pillow_mat, _, _ = make_principled_material(
        "Env_Pillow_Mat", base_color=(0.82, 0.77, 0.66, 1.0), roughness=0.88, sheen_weight=0.8
    )
    chair = bpy.data.objects.new("Living_Armchair", None)
    chair.location = (-1.95, -1.45, 0.0)
    chair.rotation_euler = (0.0, 0.0, math.radians(-38.0))
    link_to_collection(chair, col)

    # Cushions & timber legs
    c_seat = _add_box("Chair_Seat", (0, 0.02, 0.38), (0.76, 0.74, 0.18), fabric_mat, col, bevel_w=0.045)
    c_back = _add_box("Chair_Back", (0, -0.32, 0.72), (0.76, 0.18, 0.56), fabric_mat, col, bevel_w=0.045, rot=(-0.18, 0, 0))
    c_armL = _add_box("Chair_ArmL", (-0.42, 0.0, 0.54), (0.12, 0.76, 0.34), fabric_mat, col, bevel_w=0.03)
    c_armR = _add_box("Chair_ArmR", ( 0.42, 0.0, 0.54), (0.12, 0.76, 0.34), fabric_mat, col, bevel_w=0.03)
    c_pil  = _add_box("Chair_Pillow", (0.14, -0.14, 0.57), (0.34, 0.14, 0.32), pillow_mat, col, bevel_w=0.045, rot=(-0.22, 0.18, -0.25))
    for p in (c_seat, c_back, c_armL, c_armR, c_pil):
        p.parent = chair
    for sx in (-0.34, 0.34):
        for sy in (-0.28, 0.28):
            leg = _add_box(f"Chair_Leg_{sx}_{sy}", (sx, sy, 0.14), (0.042, 0.042, 0.29), walnut_mat, col, bevel_w=0.008)
            leg.parent = chair

    # 2. Mid-Century Walnut Credenza against West Wall (X: -3.16..-2.70, Y: +1.10..+2.35, top Z = 0.84m!)
    _add_box("Credenza_Body", (-2.94, 1.72, 0.56), (0.44, 1.24, 0.54), walnut_mat, col, bevel_w=0.006)
    for sx in (-3.10, -2.78):
        for sy in (1.18, 2.26):
            _add_box(f"Cred_Leg_{sx:.1f}_{sy:.1f}", (sx, sy, 0.145), (0.036, 0.036, 0.29), walnut_mat, col, bevel_w=0.005)
    # Floating walnut bookshelf right above credenza at Z = 1.40m
    _add_box("Credenza_UpperShelf", (-3.02, 1.72, 1.38), (0.28, 1.15, 0.038), oak_mat, col, bevel_w=0.003)

    # Warm brass mid-century mushroom lamp on credenza corner (adds cozy warm interior accent glow!)
    lamp_glow, _, _ = make_principled_material(
        "Env_LampShade_Mat",
        base_color=(0.95, 0.88, 0.72, 1.0),
        roughness=0.3,
        emission_color=(1.0, 0.76, 0.42, 1.0),
        emission_strength=2.2,
    )
    bm_ls = bmesh.new()
    bmesh.ops.create_cone(bm_ls, cap_ends=True, segments=24, radius1=0.06, radius2=0.015, depth=0.26)
    bmesh.ops.translate(bm_ls, vec=(-2.92, 1.24, 0.96), verts=bm_ls.verts)
    lm = bpy.data.objects.new("Credenza_LampBase", bpy.data.meshes.new("LampBase_M"))
    bm_ls.to_mesh(lm.data)
    bm_ls.free()
    lm.data.materials.append(brass_mat)
    set_smooth_shading(lm)
    link_to_collection(lm, col)

    bm_sh = bmesh.new()
    bmesh.ops.create_uvsphere(bm_sh, u_segments=24, v_segments=14, radius=0.14)
    for v in bm_sh.verts:
        if v.co.z < 0:
            v.co.z *= 0.15
        v.co += Vector((-2.92, 1.24, 1.10))
    sh = bpy.data.objects.new("Credenza_LampDome", bpy.data.meshes.new("LampDome_M"))
    bm_sh.to_mesh(sh.data)
    bm_sh.free()
    sh.data.materials.append(lamp_glow)
    set_smooth_shading(sh)
    link_to_collection(sh, col)

    # 3. Framed Mid-Century Gallery Prints on walls!
    def add_framed_art(name, loc, rot, width, height, tex_name):
        frame = _add_box(name + "_Frame", loc, (0.032, width + 0.05, height + 0.05), walnut_mat, col, bevel_w=0.004, rot=rot)
        art_mat, nt, bsdf = make_principled_material(name + "_Mat", roughness=0.35, coat_weight=0.25)
        tpath = os.path.join(TEX_DIR, tex_name)
        if os.path.exists(tpath):
            t = nt.nodes.new('ShaderNodeTexImage')
            t.image = load_image_cached(tpath, 'sRGB')
            uv = nt.nodes.new('ShaderNodeTexCoord')
            nt.links.new(uv.outputs['UV'], t.inputs['Vector'])
            nt.links.new(t.outputs['Color'], bsdf.inputs['Base Color'])

        bm_p = bmesh.new()
        v0 = bm_p.verts.new(Vector((0.018, -width * 0.5, -height * 0.5)))
        v1 = bm_p.verts.new(Vector((0.018,  width * 0.5, -height * 0.5)))
        v2 = bm_p.verts.new(Vector((0.018,  width * 0.5,  height * 0.5)))
        v3 = bm_p.verts.new(Vector((0.018, -width * 0.5,  height * 0.5)))
        bm_p.faces.new((v0, v1, v2, v3))
        pmesh = bpy.data.meshes.new(name + "_ArtM")
        bm_p.to_mesh(pmesh)
        bm_p.free()
        uvl = pmesh.uv_layers.new(name="UVMap")
        for li, uv_c in enumerate([(0, 0), (1, 0), (1, 1), (0, 1)]):
            uvl.data[li].uv = uv_c
        art = bpy.data.objects.new(name + "_Art", pmesh)
        art.data.materials.append(art_mat)
        art.parent = frame
        link_to_collection(art, col)

    add_framed_art("WallArt_Botanical", (-3.18, 1.72, 1.92), (0, 0, 0), 0.56, 0.66, "wall_art_botanical.png")
    add_framed_art("WallArt_MidCentury", (-1.50, 2.78, 1.75), (0, 0, -math.pi / 2), 0.58, 0.68, "wall_art_midcentury.png")

    # 4. Milo's Cozy Cat Scratching Post & Ceramic Food Bowl (storytelling detail!)
    sisal_mat, _, _ = make_principled_material("Env_Sisal_Mat", base_color=(0.64, 0.52, 0.34, 1.0), roughness=0.95)
    bowl_mat, _, _ = make_principled_material("Env_CatBowl_Mat", base_color=(0.24, 0.44, 0.46, 1.0), roughness=0.14, coat_weight=0.7)
    _add_box("CatPost_Base", (-2.20, 0.85, 0.02), (0.36, 0.36, 0.04), oak_mat, col, bevel_w=0.008)
    bm_sp = bmesh.new()
    bmesh.ops.create_cone(bm_sp, cap_ends=True, segments=20, radius1=0.048, radius2=0.048, depth=0.52)
    bmesh.ops.translate(bm_sp, vec=(-2.20, 0.85, 0.28), verts=bm_sp.verts)
    sp = bpy.data.objects.new("CatPost_Pillar", bpy.data.meshes.new("CatPost_Pillar_M"))
    bm_sp.to_mesh(sp.data)
    bm_sp.free()
    sp.data.materials.append(sisal_mat)
    set_smooth_shading(sp)
    link_to_collection(sp, col)
    _add_box("CatPost_Top", (-2.20, 0.85, 0.56), (0.28, 0.28, 0.03), pillow_mat, col, bevel_w=0.01)

    bm_cb = bmesh.new()
    bmesh.ops.create_cone(bm_cb, cap_ends=True, segments=24, radius1=0.075, radius2=0.085, depth=0.045)
    bmesh.ops.translate(bm_cb, vec=(-1.82, 0.88, 0.022), verts=bm_cb.verts)
    cb = bpy.data.objects.new("Cat_FoodBowl", bpy.data.meshes.new("CatBowl_M"))
    bm_cb.to_mesh(cb.data)
    bm_cb.free()
    cb.data.materials.append(bowl_mat)
    set_smooth_shading(cb)
    link_to_collection(cb, col)

    # 5. Two Brass & Matte-Black Kitchen Island Pendant Lights hanging from ceiling!
    bulb_mat, _, _ = make_principled_material(
        "Env_PendantBulb_Mat", base_color=(1, 0.92, 0.78, 1), emission_color=(1.0, 0.82, 0.52, 1.0), emission_strength=6.0
    )
    for idx, px in enumerate([1.05, 1.80]):
        _add_box(f"Pendant_Cord_{idx}", (px, 0.65, 2.40), (0.008, 0.008, 0.78), black_metal_mat, col)
        bm_pd = bmesh.new()
        bmesh.ops.create_cone(bm_pd, cap_ends=False, segments=28, radius1=0.14, radius2=0.045, depth=0.16)
        bmesh.ops.translate(bm_pd, vec=(px, 0.65, 1.96), verts=bm_pd.verts)
        pd = bpy.data.objects.new(f"Pendant_Shade_{idx}", bpy.data.meshes.new(f"Pendant_{idx}_M"))
        bm_pd.to_mesh(pd.data)
        bm_pd.free()
        pd.data.materials.append(brass_mat)
        pd.modifiers.new("Solid", 'SOLIDIFY').thickness = 0.004
        set_smooth_shading(pd)
        link_to_collection(pd, col)

        bm_bl = bmesh.new()
        bmesh.ops.create_uvsphere(bm_bl, u_segments=14, v_segments=10, radius=0.032)
        bmesh.ops.translate(bm_bl, vec=(px, 0.65, 1.93), verts=bm_bl.verts)
        bl = bpy.data.objects.new(f"Pendant_Bulb_{idx}", bpy.data.meshes.new(f"PBulb_{idx}_M"))
        bm_bl.to_mesh(bl.data)
        bm_bl.free()
        bl.data.materials.append(bulb_mat)
        set_smooth_shading(bl)
        link_to_collection(bl, col)


def create_environment(collection_name="House_Environment"):
    """Build complete sunlit craftsman mid-century kitchen & living room and return handles."""
    col = get_or_create_collection(collection_name)

    # Core architectural materials
    oak_floor_mat = _make_oak_wood_material("Env_OakFloor_Mat", dark_tint=1.0, roughness_base=0.28)
    oak_shelf_mat = _make_oak_wood_material("Env_OakShelf_Mat", dark_tint=1.10, roughness_base=0.35)
    walnut_mat = _make_oak_wood_material("Env_Walnut_Mat", dark_tint=0.45, roughness_base=0.30)
    wall_mat = _make_plaster_wall_material("Env_WarmWall_Mat", color=(0.80, 0.76, 0.69, 1.0))
    ceiling_mat = _make_plaster_wall_material("Env_Ceiling_Mat", color=(0.88, 0.86, 0.82, 1.0))
    trim_mat, _, _ = make_principled_material("Env_Trim_Mat", base_color=(0.90, 0.88, 0.84, 1.0), roughness=0.36)
    sage_mat, _, _ = make_principled_material("Env_SageCabinet_Mat", base_color=(0.24, 0.34, 0.28, 1.0), roughness=0.40, coat_weight=0.12)
    brass_mat, _, _ = make_principled_material("Env_Brass_Mat", base_color=(0.80, 0.60, 0.24, 1.0), roughness=0.22, metallic=0.95)
    black_metal_mat, _, _ = make_principled_material("Env_BlackMetal_Mat", base_color=(0.04, 0.042, 0.046, 1.0), roughness=0.35, metallic=0.85)
    marble_mat = _make_marble_material()
    tile_mat = _make_subway_tile_material()
    rug_mat = _make_woven_rug_material()
    frosted_glass_mat, _, _ = make_principled_material(
        "Env_FrostedGlass_Mat",
        base_color=(0.98, 0.94, 0.86, 1.0),
        roughness=0.28,
        transmission_weight=0.75,
        emission_color=(1.0, 0.92, 0.78, 1.0),
        emission_strength=1.4,
    )

    # 1. Planked Honey-Oak Hardwood Floor
    _build_hardwood_floor(oak_floor_mat, col)

    # 2. Architectural Walls with real Window & Door Openings (zero light blocking!)
    # Ceiling (Z = 2.80)
    _add_box("Room_Ceiling", (0.0, 0.20, 2.86), (6.80, 5.60, 0.12), ceiling_mat, col)

    # North Wall (Y = +2.80) — kitchen back wall + window opening on left (X: -2.55..-1.05, Z: 0.98..2.28)
    _add_box("Wall_North_Right", ( 1.08, 2.86, 1.40), (4.26, 0.12, 2.80), wall_mat, col)  # X: -1.05..+3.21
    _add_box("Wall_North_Left",  (-2.88, 2.86, 1.40), (0.66, 0.12, 2.80), wall_mat, col)  # X: -3.21..-2.55
    _add_box("Wall_North_WinBot", (-1.80, 2.86, 0.49), (1.52, 0.12, 0.98), wall_mat, col)
    _add_box("Wall_North_WinTop", (-1.80, 2.86, 2.54), (1.52, 0.12, 0.52), wall_mat, col)
    # North window frame & mullions
    _add_box("WinN_Sill", (-1.80, 2.78, 0.97), (1.58, 0.18, 0.045), trim_mat, col, bevel_w=0.003)
    _add_box("WinN_Top",  (-1.80, 2.82, 2.29), (1.58, 0.10, 0.045), trim_mat, col)
    for mx in (-2.55, -1.80, -1.05):
        _add_box(f"WinN_V_{mx:.2f}", (mx, 2.82, 1.63), (0.04, 0.08, 1.32), trim_mat, col)
    _add_box("WinN_H_Mid", (-1.80, 2.82, 1.63), (1.50, 0.05, 0.032), trim_mat, col)

    # East Wall (X = +3.20) — HUGE sunlit living/dining picture window (Y: -1.35..+1.35, Z: 0.55..2.38)!
    _add_box("Wall_East_North", (3.26,  2.10, 1.40), (0.12, 1.50, 2.80), wall_mat, col)
    _add_box("Wall_East_South", (3.26, -1.90, 1.40), (0.12, 1.10, 2.80), wall_mat, col)
    _add_box("Wall_East_WinBot", (3.26, 0.0, 0.275), (0.12, 2.72, 0.55), wall_mat, col)
    _add_box("Wall_East_WinTop", (3.26, 0.0, 2.59),  (0.12, 2.72, 0.42), wall_mat, col)
    # East picture window mullions (casts gorgeous architectural window-pane sunbeams across the oak floor!!)
    _add_box("WinE_Sill", (3.18, 0.0, 0.55), (0.18, 2.78, 0.045), trim_mat, col, bevel_w=0.003)
    _add_box("WinE_Top",  (3.22, 0.0, 2.38), (0.10, 2.78, 0.045), trim_mat, col)
    for my in (-1.35, -0.45, 0.45, 1.35):
        _add_box(f"WinE_V_{my:.2f}", (3.22, my, 1.46), (0.08, 0.045, 1.85), trim_mat, col)
    for mz in (1.15, 1.78):
        _add_box(f"WinE_H_{mz:.2f}", (3.22, 0.0, mz), (0.05, 2.72, 0.032), trim_mat, col)

    # West Wall (X = -3.20) — Front entry door opening (Y: -0.84..+0.60, Z: 0..2.16)
    _add_box("Wall_West_North", (-3.26,  1.72, 1.40), (0.12, 2.24, 2.80), wall_mat, col)
    _add_box("Wall_West_South", (-3.26, -1.64, 1.40), (0.12, 1.60, 2.80), wall_mat, col)
    _add_box("Wall_West_DoorTop", (-3.26, -0.12, 2.48), (0.12, 1.48, 0.64), wall_mat, col)

    # Exterior Sunlit Hallway/Porch enclosure behind front door (X = -4.6..-3.2) so opening door reveals bright daylight!
    ext_wall = _make_plaster_wall_material("Env_PorchWall_Mat", color=(0.94, 0.90, 0.82, 1.0))
    _add_box("Porch_BackWall", (-4.80, 0.0, 1.40), (0.12, 3.60, 2.80), ext_wall, col)
    _add_box("Porch_Floor", (-4.00, 0.0, -0.02), (1.80, 3.60, 0.04), oak_floor_mat, col)

    # South Wall (Y = -2.45) — keeps interior bounce light realistic & prevents dark void reflections!
    _add_box("Wall_South", (0.0, -2.50, 1.40), (6.60, 0.12, 2.80), wall_mat, col)

    # Crisp white architectural baseboards all around room
    _add_box("Baseboard_NorthL", (-1.90, 2.78, 0.06), (2.60, 0.022, 0.12), trim_mat, col)
    _add_box("Baseboard_East",   ( 3.18, 0.20, 0.06), (0.022, 5.20, 0.12), trim_mat, col)
    _add_box("Baseboard_WestN",  (-3.18, 1.72, 0.06), (0.022, 2.20, 0.12), trim_mat, col)
    _add_box("Baseboard_WestS",  (-3.18, -1.64, 0.06), (0.022, 1.56, 0.12), trim_mat, col)

    # 3. Kitchen Lower Shaker Cabinets + Subway Tile Backsplash + Floating Oak Shelves!
    _build_shaker_cabinet_row("Kit_BackCab", -0.45, 3.16, 2.18, 0.62, 0.90, sage_mat, brass_mat, marble_mat, col)
    # Ceramic subway tile backsplash behind counter (Z = 0.90..1.98)
    _add_box("Kit_Backsplash", (1.35, 2.785, 1.44), (3.62, 0.022, 1.08), tile_mat, col)

    # Floating Oak Shelves (Hero shelf 1 top at EXACT Z = 1.45 m; upper shelf raised to Z = 2.08m for clean jump headroom!)
    _add_box("Kit_Shelf_Lower", (1.32, 2.58, 1.43), (3.10, 0.36, 0.040), oak_shelf_mat, col, bevel_w=0.003)
    _add_box("Kit_Shelf_Upper", (1.32, 2.60, 2.06), (3.10, 0.32, 0.038), oak_shelf_mat, col, bevel_w=0.003)

    # 4. Hero Kitchen Island (X: +0.62..+2.18, Y: +0.25..+1.05, marble top at EXACT Z = 0.90 m!)
    _build_shaker_cabinet_row("Kit_Island", 0.64, 2.16, 0.26, 0.78, 0.90, sage_mat, brass_mat, marble_mat, col)

    # 5. Two Mid-Century Barstools tucked along South edge of Island (seat top at Z = 0.64m!)
    stool_1 = _build_barstool("Barstool_1", (1.02, -0.05, 0.0), oak_shelf_mat, black_metal_mat, col)
    stool_2 = _build_barstool("Barstool_2", (1.76, -0.05, 0.0), oak_shelf_mat, black_metal_mat, col)

    # 6. Cozy Woven Area Rug in Living/Center Zone (X: -1.75..+0.25, Y: -1.40..+0.35, Z = 0.006)
    _add_box("Living_Rug", (-0.75, -0.52, 0.005), (2.00, 1.75, 0.010), rug_mat, col, bevel_w=0.004)
    # Entryway coir doormat right inside front door!
    mat_coir, _, _ = make_principled_material("Env_Doormat", base_color=(0.48, 0.34, 0.18, 1.0), roughness=0.96)
    _add_box("Entry_Doormat", (-2.80, 0.10, 0.006), (0.54, 0.84, 0.012), mat_coir, col, bevel_w=0.004)

    # 7. Hinged Front Entry Door + Animated Brass Doorknob!
    door_hinge, knob_piv = _build_front_door(walnut_mat, trim_mat, brass_mat, frosted_glass_mat, col)

    # 8. Living Room Armchair, Credenza, Framed Wall Art, Cat Scratcher, Island Pendants
    _build_armchair_and_decor(walnut_mat, oak_shelf_mat, brass_mat, black_metal_mat, col)

    # 8b. Sunlit Exterior Backyard Garden Backdrop (farther back, natural muted olive-sage foliage & cedar fence!)
    fence_mat, _, _ = make_principled_material("Env_YardFence_Mat", base_color=(0.44, 0.30, 0.17, 1.0), roughness=0.86)
    foliage_mat, _, _ = make_principled_material("Env_YardTree_Mat", base_color=(0.11, 0.20, 0.09, 1.0), roughness=0.78)
    foliage2_mat, _, _ = make_principled_material("Env_YardTree2_Mat", base_color=(0.16, 0.26, 0.11, 1.0), roughness=0.74)
    lawn_mat, _, _ = make_principled_material("Env_YardLawn_Mat", base_color=(0.16, 0.24, 0.10, 1.0), roughness=0.92)
    _add_box("Yard_Ground", (7.5, 2.0, -0.05), (9.0, 14.0, 0.1), lawn_mat, col)
    _add_box("Yard_Fence_East", (8.6, 0.2, 1.15), (0.08, 11.0, 2.30), fence_mat, col)
    _add_box("Yard_Fence_North", (-1.0, 7.6, 1.15), (11.0, 0.08, 2.30), fence_mat, col)
    rng_y = random.Random(717)
    for ti, (tx, ty, tz, tr, fm) in enumerate([
        (7.4, -1.6, 2.8, 1.5, foliage_mat),
        (7.8,  0.6, 3.1, 1.7, foliage2_mat),
        (7.2,  2.4, 2.6, 1.4, foliage_mat),
        (-2.2, 6.8, 2.9, 1.6, foliage2_mat),
        (-0.4, 7.0, 2.5, 1.3, foliage_mat),
    ]):
        bm_tr = bmesh.new()
        bmesh.ops.create_icosphere(bm_tr, subdivisions=3, radius=tr)
        for v in bm_tr.verts:
            v.co *= rng_y.uniform(0.72, 1.28)
        t_mesh = bpy.data.meshes.new(f"Yard_Foliage_{ti}_M")
        bm_tr.to_mesh(t_mesh)
        bm_tr.free()
        t_obj = bpy.data.objects.new(f"Yard_Foliage_{ti}", t_mesh)
        t_obj.location = (tx, ty, tz)
        t_obj.data.materials.append(fm)
        set_smooth_shading(t_obj)
        link_to_collection(t_obj, col)

    # 9. CINEMATIC LIGHTING RIG (Golden late-afternoon sunbeams + sky fill + doorway flood + warm practicals!)
    world = bpy.data.worlds.new("House_World")
    bpy.context.scene.world = world
    world.use_nodes = True
    wnt = world.node_tree
    wnt.nodes.clear()
    wout = wnt.nodes.new('ShaderNodeOutputWorld')
    wbg = wnt.nodes.new('ShaderNodeBackground')
    wbg.inputs['Color'].default_value = (0.50, 0.70, 0.96, 1.0)  # Bright sunlit California late-afternoon sky!
    wbg.inputs['Strength'].default_value = 1.65
    wnt.links.new(wbg.outputs['Background'], wout.inputs['Surface'])

    # Hero Late-Afternoon Golden Sun shining diagonally from East Picture Window straight across the floor & kitchen!
    sun_d = bpy.data.lights.new("Sun_GoldenAfternoon", 'SUN')
    sun_d.energy = 11.5
    sun_d.color = (1.0, 0.83, 0.58)
    sun_d.angle = math.radians(1.2)  # Crisp cinematic golden window-mullion sunbeam shafts!
    sun_obj = bpy.data.objects.new("Sun_GoldenAfternoon", sun_d)
    sun_obj.location = (5.0, -0.3, 2.8)
    sun_obj.rotation_mode = 'QUATERNION'
    sun_obj.rotation_quaternion = look_at_quat((5.0, -0.3, 2.35), (-0.7, 0.25, 0.15))
    link_to_collection(sun_obj, col)

    # Soft Sky Portal Area Lights right outside windows (camera invisible so backyard trees shine crisply through!)
    def add_area(name, loc, target, energy, sx, sy, color, vis_cam=False):
        ld = bpy.data.lights.new(name, 'AREA')
        ld.shape = 'RECTANGLE'
        ld.size = sx
        ld.size_y = sy
        ld.energy = energy
        ld.color = color
        lo = bpy.data.objects.new(name, ld)
        lo.location = Vector(loc)
        lo.rotation_mode = 'QUATERNION'
        lo.rotation_quaternion = look_at_quat(loc, target)
        lo.visible_camera = vis_cam
        link_to_collection(lo, col)
        return lo

    east_fill = add_area("Light_EastWindowFill", (3.35, 0.0, 1.45), (0.0, 0.4, 0.6), 145.0, 2.5, 1.7, (1.0, 0.90, 0.74))
    north_fill = add_area("Light_NorthWindowFill", (-1.80, 2.95, 1.65), (-0.8, 0.5, 0.5), 88.0, 1.4, 1.2, (0.94, 0.94, 0.92))
    kit_warm = add_area("Light_KitchenPendantWarm", (1.40, 0.80, 2.05), (1.10, 0.80, 0.40), 75.0, 1.1, 0.7, (1.0, 0.80, 0.52))
    living_fill = add_area("Light_LivingBounce", (-0.8, -1.6, 2.35), (-0.3, 0.4, 0.3), 52.0, 2.2, 1.6, (1.0, 0.88, 0.72))
    floor_bounce = add_area("Light_WarmFloorBounce", (-0.2, 0.4, 0.25), (-0.2, 0.8, 1.8), 38.0, 3.2, 2.4, (1.0, 0.78, 0.48))
    door_flood = add_area("Light_FrontDoorSunFlood", (-4.10, 0.05, 1.55), (-0.6, 0.2, 0.4), 480.0, 1.2, 2.0, (1.0, 0.88, 0.68))

    return {
        "collection": col,
        "door_hinge": door_hinge,
        "knob_pivot": knob_piv,
        "stool_1": stool_1,
        "stool_2": stool_2,
        "lights": {
            "sun": sun_obj,
            "east_fill": east_fill,
            "north_fill": north_fill,
            "kit_warm": kit_warm,
            "living_fill": living_fill,
            "floor_bounce": floor_bounce,
            "door_flood": door_flood,
        },
    }


def _render_lookdev():
    """Render 2 wide architectural lookdev shots of our sunlit house + Milo + ROBO-V9 for scale & mood check!"""
    from src.common.blender_utils import clear_scene
    from src.assets.cat import create_cat
    from src.assets.vacuum import create_vacuum, apply_vacuum_pose
    from src.assets.props import create_props

    clear_scene()
    configure_cycles_metal(width=1280, height=720, samples=32, motion_blur=False)

    env = create_environment()
    props = create_props()
    cat = create_cat(fur_count=60000)
    vac = create_vacuum()

    # Place charging dock neatly at back baseboard, Milo on rug, ROBO-V9 on oak floor!
    vac["dock"].location = (0.15, 2.06, 0.0)
    vac["dock"].rotation_euler = (0, 0, math.pi)
    vac["root"].location = (-0.15, 0.65, 0.0)
    vac["root"].rotation_euler = (0, 0, math.radians(-145))
    apply_vacuum_pose(vac, transform=0.0, evil=0.0)

    cat["rig"].location = (-0.75, -0.15, 0.0)
    cat["rig"].rotation_euler = (0, 0, math.radians(-35))

    cam_d = bpy.data.cameras.new("Cam")
    cam = bpy.data.objects.new("Cam", cam_d)
    bpy.context.scene.collection.objects.link(cam)
    bpy.context.scene.camera = cam

    os.makedirs(LOOKDEV_DIR, exist_ok=True)
    # View 1: Act I Warm Sunlit Kitchen/Living Meet-Cute Wide
    cam_d.lens = 32
    cam.location = Vector((-1.95, -1.65, 0.85))
    cam.rotation_mode = 'QUATERNION'
    cam.rotation_quaternion = look_at_quat(cam.location, (0.35, 0.85, 0.52))
    bpy.context.scene.render.filepath = os.path.join(LOOKDEV_DIR, "env_01_act1_sunlit.png")
    bpy.ops.render.render(write_still=True)

    # View 2: Act II Dramatic Dimmed Cloud + Blazing Crimson Mecha-Vacuum Low-Angle Hero!
    env["lights"]["sun"].data.energy = 1.6
    env["lights"]["east_fill"].data.energy = 65.0
    env["lights"]["living_fill"].data.energy = 18.0
    vac["root"].location = (0.10, 0.60, 0.0)
    vac["root"].rotation_euler = (0, 0, math.radians(145))
    apply_vacuum_pose(vac, transform=1.0, evil=1.0, claw_open=0.75)
    cat["rig"]["puff_amount"] = 1.0
    cat["rig"]["pupil_size"] = 0.86
    bpy.context.view_layer.update()

    cam_d.lens = 28
    cam.location = Vector((-1.25, -0.75, 0.24))
    cam.rotation_mode = 'QUATERNION'
    cam.rotation_quaternion = look_at_quat(cam.location, (0.05, 0.55, 0.36))
    bpy.context.scene.render.filepath = os.path.join(LOOKDEV_DIR, "env_02_act2_mecha_mood.png")
    bpy.ops.render.render(write_still=True)
    print("Rendered environment lookdev views!")


if __name__ == "__main__":
    _render_lookdev()
