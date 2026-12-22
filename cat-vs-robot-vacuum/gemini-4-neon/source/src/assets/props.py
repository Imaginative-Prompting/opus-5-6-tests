"""Destructible interactive props, kitchen dressing, floating sunlit dust motes, and the Owner."""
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
    get_or_create_collection,
    link_to_collection,
    set_smooth_shading,
    make_principled_material,
    load_image_cached,
)


def _new_mesh(name, bm, mat, col, smooth=True, bevel_w=0.0):
    mesh = bpy.data.meshes.new(name + "_Mesh")
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    if mat:
        obj.data.materials.append(mat)
    if bevel_w > 0.0:
        b = obj.modifiers.new("Bevel", 'BEVEL')
        b.width = bevel_w
        b.segments = 2
    if smooth:
        set_smooth_shading(obj)
    link_to_collection(obj, col)
    return obj


def _build_mug(name, mat, col, radius=0.044, height=0.098):
    """Build a realistic glazed ceramic coffee mug with curved D-handle & hollow interior."""
    bm = bmesh.new()
    # Outer + inner lathe profile (hollow mug!)
    n_seg = 28
    prof = [
        (0.001, 0.0), (radius * 0.94, 0.0), (radius, 0.008),
        (radius, height - 0.004), (radius * 0.94, height),
        (radius * 0.86, height), (radius * 0.85, 0.010), (0.001, 0.010),
    ]
    rings = []
    for r, z in prof:
        ring = []
        for i in range(n_seg):
            a = 2.0 * math.pi * i / n_seg
            ring.append(bm.verts.new(Vector((math.cos(a) * r, math.sin(a) * r, z))))
        rings.append(ring)
    for k in range(len(rings) - 1):
        for i in range(n_seg):
            inext = (i + 1) % n_seg
            bm.faces.new((rings[k][i], rings[k][inext], rings[k + 1][inext], rings[k + 1][i]))

    # Curved ceramic D-handle on +X side
    h_pts = []
    for k in range(11):
        u = k / 10.0
        ang = -math.pi * 0.5 + u * math.pi
        hx = radius + 0.030 * math.cos(ang)
        hz = height * 0.52 + 0.030 * math.sin(ang)
        h_pts.append(Vector((hx, 0.0, hz)))
    hrings = []
    for k, pt in enumerate(h_pts):
        t = (h_pts[min(len(h_pts) - 1, k + 1)] - h_pts[max(0, k - 1)]).normalized()
        side = Vector((0, 1, 0))
        nrm = t.cross(side).normalized()
        ring = []
        for j in range(10):
            b = 2.0 * math.pi * j / 10
            ring.append(bm.verts.new(pt + side * (math.cos(b) * 0.0055) + nrm * (math.sin(b) * 0.0075)))
        hrings.append(ring)
    for k in range(len(hrings) - 1):
        for j in range(10):
            jn = (j + 1) % 10
            bm.faces.new((hrings[k][j], hrings[k][jn], hrings[k + 1][jn], hrings[k + 1][j]))

    obj = _new_mesh(name, bm, mat, col, smooth=True)
    obj.rotation_mode = 'XYZ'
    return obj


def _build_mug_shards(mat, col, count=14):
    """Build 14 jagged curved ceramic shards (for explosive mug shatter in Shot 10!)."""
    rng = random.Random(101)
    shards = []
    for i in range(count):
        bm = bmesh.new()
        w = rng.uniform(0.018, 0.040)
        h = rng.uniform(0.015, 0.034)
        n_p = rng.randint(4, 6)
        top_v, bot_v = [], []
        for k in range(n_p):
            ang = 2.0 * math.pi * k / n_p + rng.uniform(-0.22, 0.22)
            rr = rng.uniform(0.55, 1.0)
            px = math.cos(ang) * w * 0.5 * rr
            py = math.sin(ang) * h * 0.5 * rr
            # Slight authentic cylindrical mug curvature!
            pz = -0.004 * (px * px / (0.02 * 0.02))
            top_v.append(bm.verts.new(Vector((px, py, pz + 0.004))))
            bot_v.append(bm.verts.new(Vector((px, py, pz))))
        bm.faces.new(top_v)
        bm.faces.new(list(reversed(bot_v)))
        for k in range(n_p):
            kn = (k + 1) % n_p
            bm.faces.new((bot_v[k], bot_v[kn], top_v[kn], top_v[k]))
        obj = _new_mesh(f"Prop_MugShard_{i:02d}", bm, mat, col, smooth=False)
        obj.rotation_mode = 'XYZ'
        shards.append(obj)
    return shards


def _build_potted_plant(terra_mat, soil_mat, leaf_mat, col):
    """Build terracotta plant pot with lush succulent/monstera-style rosette leaves."""
    root = bpy.data.objects.new("Prop_PlantPot", None)
    root.rotation_mode = 'XYZ'
    link_to_collection(root, col)

    # Terracotta tapered pot with classic rolled rim!
    bm = bmesh.new()
    n_seg = 28
    prof = [
        (0.001, 0.0), (0.056, 0.0), (0.072, 0.112), (0.079, 0.115),
        (0.080, 0.140), (0.070, 0.142), (0.066, 0.115), (0.050, 0.012), (0.001, 0.012),
    ]
    rings = []
    for r, z in prof:
        rings.append([bm.verts.new(Vector((math.cos(2 * math.pi * i / n_seg) * r, math.sin(2 * math.pi * i / n_seg) * r, z))) for i in range(n_seg)])
    for k in range(len(rings) - 1):
        for i in range(n_seg):
            inext = (i + 1) % n_seg
            bm.faces.new((rings[k][i], rings[k][inext], rings[k + 1][inext], rings[k + 1][i]))
    pot = _new_mesh("Prop_PlantPot_Clay", bm, terra_mat, col)
    pot.parent = root

    # Dark potting soil disk inside pot
    bm_s = bmesh.new()
    bmesh.ops.create_cone(bm_s, cap_ends=True, segments=20, radius1=0.064, radius2=0.066, depth=0.025)
    bmesh.ops.translate(bm_s, vec=(0, 0, 0.112), verts=bm_s.verts)
    soil = _new_mesh("Prop_PlantPot_Soil", bm_s, soil_mat, col)
    soil.parent = root

    # Lush arched green foliage leaves radiating organically out of pot!
    bm_l = bmesh.new()
    rng = random.Random(303)
    for i in range(11):
        ang = i * (2.0 * math.pi / 11.0) + rng.uniform(-0.18, 0.18)
        pitch = rng.uniform(0.32, 0.85)
        llen = rng.uniform(0.11, 0.18)
        lwid = rng.uniform(0.026, 0.042)
        # Curved tapered botanical leaf blade
        rows = []
        for s in range(7):
            u = s / 6.0
            r_out = u * llen * math.sin(pitch) + 0.025 * (u * u)
            z_h = 0.118 + u * llen * math.cos(pitch) - 0.045 * (u * u)
            w = lwid * math.sin(u * math.pi) ** 0.72 + 0.002
            p_c = Vector((math.cos(ang) * r_out, math.sin(ang) * r_out, z_h))
            side = Vector((-math.sin(ang), math.cos(ang), 0.0))
            rows.append((
                bm_l.verts.new(p_c - side * w),
                bm_l.verts.new(p_c + Vector((0, 0, 0.005 * (1.0 - u)))),
                bm_l.verts.new(p_c + side * w),
            ))
        for s in range(len(rows) - 1):
            bm_l.faces.new((rows[s][0], rows[s][1], rows[s + 1][1], rows[s + 1][0]))
            bm_l.faces.new((rows[s][1], rows[s][2], rows[s + 1][2], rows[s + 1][1]))
    leaves = _new_mesh("Prop_PlantPot_Leaves", bm_l, leaf_mat, col)
    leaves.modifiers.new("Solid", 'SOLIDIFY').thickness = 0.003
    leaves.parent = root

    return root


def _build_soil_spill(soil_mat, leaf_mat, col):
    """Build dark spilled potting soil mound + 22 scattered clods & broken leaf sprigs (hidden until Shot 11!)."""
    root = bpy.data.objects.new("Prop_SoilSpill", None)
    link_to_collection(root, col)

    # Organic uneven flat mound of spilled potting dirt
    bm = bmesh.new()
    bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1.0)
    rng = random.Random(404)
    for v in bm.verts:
        r2 = v.co.x ** 2 + v.co.y ** 2
        if v.co.z < 0:
            v.co.z = 0.0
        else:
            v.co.z = max(0.002, v.co.z * 0.038 * math.exp(-r2 * 0.65) + rng.uniform(-0.004, 0.006))
        v.co.x *= 0.24 + rng.uniform(-0.02, 0.02)
        v.co.y *= 0.19 + rng.uniform(-0.02, 0.02)
    mound = _new_mesh("Prop_SoilMound", bm, soil_mat, col)
    mound.parent = root

    # 22 scattered dark dirt clods around the spilled mound
    bm_c = bmesh.new()
    for _ in range(22):
        ang = rng.uniform(0, 2 * math.pi)
        rad = rng.uniform(0.14, 0.48)
        sz = rng.uniform(0.008, 0.022)
        ret = bmesh.ops.create_icosphere(bm_c, subdivisions=1, radius=sz)
        for v in ret['verts']:
            v.co.x *= rng.uniform(0.7, 1.3)
            v.co.y *= rng.uniform(0.7, 1.3)
            v.co.z = max(0.001, v.co.z * 0.65 + sz * 0.45)
        bmesh.ops.translate(bm_c, vec=(math.cos(ang) * rad, math.sin(ang) * rad, 0.0), verts=ret['verts'])
    clods = _new_mesh("Prop_SoilClods", bm_c, soil_mat, col, smooth=False)
    clods.parent = root

    # 3 detached green leaves lying next to the spilled dirt!
    bm_dl = bmesh.new()
    for lx, ly, lrot in [(0.18, 0.12, 0.4), (-0.22, 0.08, 2.2), (0.06, -0.24, -1.1)]:
        ret = bmesh.ops.create_uvsphere(bm_dl, u_segments=8, v_segments=6, radius=1.0)
        bmesh.ops.scale(bm_dl, vec=(0.048, 0.018, 0.004), verts=ret['verts'])
        bmesh.ops.rotate(bm_dl, matrix=Euler((0.05, 0.05, lrot)).to_matrix(), verts=ret['verts'])
        bmesh.ops.translate(bm_dl, vec=(lx, ly, 0.006), verts=ret['verts'])
    dleaves = _new_mesh("Prop_SpilledLeaves", bm_dl, leaf_mat, col)
    dleaves.parent = root

    return root


def _build_paper_towels(wood_mat, paper_mat, col):
    """Build wooden paper towel holder + sculpted crinkled unspooled ribbons + hero Shot-18 head sheet!"""
    # 1. Paper Towel Roll on Wooden Stand
    stand = bpy.data.objects.new("Prop_TowelStand", None)
    stand.rotation_mode = 'XYZ'
    link_to_collection(stand, col)

    bm_b = bmesh.new()
    bmesh.ops.create_cone(bm_b, cap_ends=True, segments=28, radius1=0.075, radius2=0.072, depth=0.018)
    bmesh.ops.translate(bm_b, vec=(0, 0, 0.009), verts=bm_b.verts)
    bmesh.ops.create_cone(bm_b, cap_ends=True, segments=16, radius1=0.012, radius2=0.012, depth=0.30)
    bmesh.ops.translate(bm_b, vec=(0, 0, 0.16), verts=bm_b.verts)
    base = _new_mesh("Prop_TowelStand_Wood", bm_b, wood_mat, col)
    base.parent = stand

    bm_r = bmesh.new()
    bmesh.ops.create_cone(bm_r, cap_ends=True, segments=28, radius1=0.062, radius2=0.062, depth=0.255)
    bmesh.ops.translate(bm_r, vec=(0, 0, 0.146), verts=bm_r.verts)
    roll = _new_mesh("Prop_TowelStand_Roll", bm_r, paper_mat, col)
    roll.parent = stand

    # 2. Unspooled Crinkled White Paper Towel Ribbons strewn across island & oak floor!
    ribbons = []
    ribbon_specs = [
        # (name, points along center ribbon, width)
        ("Prop_TowelRibbon_A", [(1.42, 0.72, 0.908), (1.10, 0.45, 0.908), (0.78, 0.25, 0.89), (0.62, 0.12, 0.48), (0.50, -0.05, 0.012), (0.25, -0.30, 0.010)], 0.22),
        ("Prop_TowelRibbon_B", [(-0.20, 0.45, 0.014), (-0.48, 0.22, 0.025), (-0.78, 0.05, 0.012), (-1.10, -0.15, 0.018)], 0.22),
        ("Prop_TowelRibbon_C", [(0.42, 0.88, 0.014), (0.12, 1.05, 0.032), (-0.18, 0.92, 0.012)], 0.21),
    ]
    for rname, pts, wid in ribbon_specs:
        bm_t = bmesh.new()
        n_sub = 26
        rows = []
        for k in range(n_sub + 1):
            u = k / n_sub
            # Piecewise linear interpolation + gentle crinkle wave
            seg_f = u * (len(pts) - 1)
            si = min(len(pts) - 2, int(seg_f))
            frac = seg_f - si
            p = Vector(pts[si]).lerp(Vector(pts[si + 1]), frac)
            tang = (Vector(pts[si + 1]) - Vector(pts[si])).normalized()
            side = Vector((-tang.y, tang.x, 0.0))
            if side.length < 1e-4:
                side = Vector((1, 0, 0))
            side.normalize()
            crinkle_z = 0.008 * math.sin(u * 19.0) + 0.005 * math.cos(u * 31.0)
            row = []
            for j in range(5):
                sv = (j / 4.0) - 0.5
                cz = crinkle_z + 0.006 * math.sin(sv * 7.0 + u * 11.0)
                pt_v = p + side * (sv * wid) + Vector((0, 0, max(0.0, cz) if p.z < 0.04 else cz))
                row.append(bm_t.verts.new(pt_v))
            rows.append(row)
        for k in range(len(rows) - 1):
            for j in range(4):
                bm_t.faces.new((rows[k][j], rows[k][j + 1], rows[k + 1][j + 1], rows[k + 1][j]))
        robj = _new_mesh(rname, bm_t, paper_mat, col)
        robj.modifiers.new("Solid", 'SOLIDIFY').thickness = 0.0022
        ribbons.append(robj)

    # 3. Hero Comedic Floating Single Paper Towel Sheet (softly draped napkin resting cleanly ON TOP of Milo's crown in Shot 18!)
    bm_h = bmesh.new()
    nx, ny = 10, 10
    grid = []
    for iy in range(ny + 1):
        row = []
        v = (iy / ny) - 0.5
        for ix in range(nx + 1):
            u = (ix / nx) - 0.5
            # Soft dome drape with natural crinkled corners so it sits cleanly ABOVE skull & ears (ZERO clipping!)
            z_cup = -0.026 * (u * u + v * v) + 0.0045 * math.sin(u * 10.0) * math.cos(v * 9.0)
            row.append(bm_h.verts.new(Vector((u * 0.135, v * 0.125, z_cup))))
        grid.append(row)
    for iy in range(ny):
        for ix in range(nx):
            bm_h.faces.new((grid[iy][ix], grid[iy][ix + 1], grid[iy + 1][ix + 1], grid[iy + 1][ix]))
    head_sheet = _new_mesh("Prop_HeadTowelSheet", bm_h, paper_mat, col)
    head_sheet.modifiers.new("Solid", 'SOLIDIFY').thickness = 0.0018
    head_sheet.rotation_mode = 'XYZ'

    return stand, ribbons, head_sheet


def _build_suction_vortex(paper_mat, col):
    """Build aerodynamic wind-streamlines + swirling debris pulled into ROBO-V9's turbo-suction nozzle in Shot 12!"""
    wind_mat, _, wbsdf = make_principled_material(
        "Prop_SuctionWind_Mat",
        base_color=(0.88, 0.96, 1.0, 1.0),
        roughness=0.25,
        emission_color=(0.70, 0.90, 1.0, 1.0),
        emission_strength=1.4,
    )
    wbsdf.inputs['Alpha'].default_value = 0.42
    cereal_mat, _, _ = make_principled_material("Prop_FlyCereal_Mat", base_color=(0.80, 0.48, 0.12, 1.0), roughness=0.65)

    vortex_items = []
    # 6 curved tapered aerodynamic wind streaks!
    for i in range(6):
        cd = bpy.data.curves.new(f"Prop_WindStreak_{i}_C", type='CURVE')
        cd.dimensions = '3D'
        cd.bevel_depth = 0.0045
        cd.bevel_resolution = 2
        sp = cd.splines.new('POLY')
        n_p = 8
        sp.points.add(n_p - 1)
        for k in range(n_p):
            u = k / (n_p - 1)
            # Local curve along +Y (length ~0.34m) with subtle spiral wiggle
            ang = i * 1.05 + u * 2.4
            sp.points[k].co = (0.016 * math.cos(ang), (u - 0.5) * 0.34, 0.016 * math.sin(ang), 1.0)
            sp.points[k].radius = math.sin(u * math.pi) ** 0.7
        wobj = bpy.data.objects.new(f"Prop_WindStreak_{i}", cd)
        wobj.data.materials.append(wind_mat)
        wobj.location = (0, 0, -4.0)
        wobj.rotation_mode = 'XYZ'
        link_to_collection(wobj, col)
        vortex_items.append(("wind", wobj))

    # 3 fluttering crumpled paper scraps + 5 flying cereal O-rings getting sucked off the shelf!
    rng = random.Random(1212)
    for i in range(3):
        bm_p = bmesh.new()
        bmesh.ops.create_grid(bm_p, x_segments=3, y_segments=3, size=0.045)
        for v in bm_p.verts:
            v.co.z += rng.uniform(-0.014, 0.014)
        pobj = _new_mesh(f"Prop_FlyPaper_{i}", bm_p, paper_mat, col)
        pobj.modifiers.new("Solid", 'SOLIDIFY').thickness = 0.0018
        pobj.location = (0, 0, -4.0)
        pobj.rotation_mode = 'XYZ'
        vortex_items.append(("paper", pobj))

    for i in range(5):
        bm_c = bmesh.new()
        bmesh.ops.create_icosphere(bm_c, subdivisions=1, radius=0.011)
        bmesh.ops.scale(bm_c, vec=(1.0, 1.0, 0.55), verts=bm_c.verts)
        cobj = _new_mesh(f"Prop_FlyCereal_{i}", bm_c, cereal_mat, col)
        cobj.location = (0, 0, -4.0)
        cobj.rotation_mode = 'XYZ'
        vortex_items.append(("cereal", cobj))

    return vortex_items


def _build_cereal_box_and_rings(col):
    """Build textured 'HONEY CRISP!' cereal box + 40 golden torus cereal O's."""
    box_mat, nt, bsdf = make_principled_material("Prop_CerealBox_Mat", roughness=0.42, coat_weight=0.15)
    cpath = os.path.join(TEX_DIR, "cereal_box.png")
    if os.path.exists(cpath):
        t = nt.nodes.new('ShaderNodeTexImage')
        t.image = load_image_cached(cpath, 'sRGB')
        uv = nt.nodes.new('ShaderNodeTexCoord')
        nt.links.new(uv.outputs['UV'], t.inputs['Vector'])
        nt.links.new(t.outputs['Color'], bsdf.inputs['Base Color'])

    # Box dimensions: 0.19m wide x 0.068m deep x 0.275m tall (origin at bottom center)
    w, d, h = 0.19, 0.068, 0.275
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=(w, d, h), verts=bm.verts)
    bmesh.ops.translate(bm, vec=(0, 0, h * 0.5), verts=bm.verts)
    mesh = bpy.data.meshes.new("Prop_CerealBox_Mesh")
    bm.to_mesh(mesh)
    bm.free()

    # Map front & back faces to front artwork (u: 0..0.74), side panels to side artwork (u: 0.75..1.0)!
    uvl = mesh.uv_layers.new(name="UVMap")
    for poly in mesh.polygons:
        nrm = poly.normal
        is_front_back = abs(nrm.y) > 0.5
        for li in poly.loop_indices:
            v = mesh.vertices[mesh.loops[li].vertex_index].co
            if is_front_back:
                u = (0.5 + v.x / w) * 0.74
                vv = v.z / h
            else:
                u = 0.75 + (0.5 + v.y / d) * 0.24
                vv = v.z / h
            uvl.data[li].uv = (u, vv)

    cereal_box = bpy.data.objects.new("Prop_CerealBox", mesh)
    cereal_box.data.materials.append(box_mat)
    cereal_box.rotation_mode = 'XYZ'
    b = cereal_box.modifiers.new("Bevel", 'BEVEL')
    b.width = 0.002
    b.segments = 2
    set_smooth_shading(cereal_box)
    link_to_collection(cereal_box, col)

    # Golden toasted oat cereal rings!
    ring_mat, _, _ = make_principled_material("Prop_CerealRing_Mat", base_color=(0.76, 0.44, 0.10, 1.0), roughness=0.72)
    rng = random.Random(505)
    bm_o = bmesh.new()
    for _ in range(42):
        cx = rng.uniform(-0.85, 0.75)
        cy = rng.uniform(-0.35, 1.35)
        rot_z = rng.uniform(0, 6.28)
        # Mini torus ring (outer r = 0.007m, tube r = 0.0026m)
        r_m, r_t = 0.0068, 0.0026
        trings = []
        for i in range(10):
            a = 2.0 * math.pi * i / 10
            ca, sa = math.cos(a), math.sin(a)
            ring = []
            for j in range(6):
                b_ang = 2.0 * math.pi * j / 6
                rr = r_m + r_t * math.cos(b_ang)
                ring.append(bm_o.verts.new(Vector((cx + ca * rr, cy + sa * rr, r_t + r_t * math.sin(b_ang)))))
            trings.append(ring)
        for i in range(10):
            inext = (i + 1) % 10
            for j in range(6):
                jnext = (j + 1) % 6
                bm_o.faces.new((trings[i][j], trings[inext][j], trings[inext][jnext], trings[i][jnext]))
    rings_obj = _new_mesh("Prop_CerealRings", bm_o, ring_mat, col)
    return cereal_box, rings_obj


def _build_metal_bowl(col):
    """Build shiny brushed stainless steel mixing bowl (tumbles & spins on floor in Shot 11!)."""
    steel_mat, _, _ = make_principled_material(
        "Prop_SteelBowl_Mat", base_color=(0.74, 0.76, 0.78, 1.0), roughness=0.22, metallic=0.96
    )
    bm = bmesh.new()
    n_seg = 32
    prof = [
        (0.001, 0.0), (0.068, 0.0), (0.095, 0.025), (0.116, 0.068),
        (0.124, 0.105), (0.130, 0.108), (0.122, 0.108),
        (0.112, 0.068), (0.090, 0.026), (0.064, 0.005), (0.001, 0.005),
    ]
    rings = []
    for r, z in prof:
        rings.append([bm.verts.new(Vector((math.cos(2 * math.pi * i / n_seg) * r, math.sin(2 * math.pi * i / n_seg) * r, z))) for i in range(n_seg)])
    for k in range(len(rings) - 1):
        for i in range(n_seg):
            inext = (i + 1) % n_seg
            bm.faces.new((rings[k][i], rings[k][inext], rings[k + 1][inext], rings[k + 1][i]))
    bowl = _new_mesh("Prop_MetalBowl", bm, steel_mat, col)
    bowl.rotation_mode = 'XYZ'
    return bowl


def _build_books_and_vase(col):
    """Build colorful hardcover books & teal ceramic vase on credenza (knocked over in Shot 13!)."""
    vase_mat, _, _ = make_principled_material(
        "Prop_TealVase_Mat", base_color=(0.14, 0.38, 0.42, 1.0), roughness=0.14, coat_weight=0.75
    )
    bm_v = bmesh.new()
    n_seg = 28
    prof = [
        (0.001, 0.0), (0.048, 0.0), (0.072, 0.065), (0.068, 0.135),
        (0.036, 0.195), (0.042, 0.235), (0.036, 0.238), (0.028, 0.190),
    ]
    rings = [[bm_v.verts.new(Vector((math.cos(2 * math.pi * i / n_seg) * r, math.sin(2 * math.pi * i / n_seg) * r, z))) for i in range(n_seg)] for r, z in prof]
    for k in range(len(rings) - 1):
        for i in range(n_seg):
            inext = (i + 1) % n_seg
            bm_v.faces.new((rings[k][i], rings[k][inext], rings[k + 1][inext], rings[k + 1][i]))
    vase = _new_mesh("Prop_CredenzaVase", bm_v, vase_mat, col)
    vase.rotation_mode = 'XYZ'

    book_colors = [
        (0.58, 0.14, 0.11, 1.0),
        (0.14, 0.26, 0.44, 1.0),
        (0.72, 0.52, 0.16, 1.0),
        (0.18, 0.36, 0.24, 1.0),
        (0.46, 0.22, 0.34, 1.0),
    ]
    books = []
    for i, bcol in enumerate(book_colors):
        bmat, _, _ = make_principled_material(f"Prop_BookMat_{i}", base_color=bcol, roughness=0.62)
        bm_b = bmesh.new()
        bmesh.ops.create_cube(bm_b, size=1.0)
        bmesh.ops.scale(bm_b, vec=(0.17, 0.034, 0.23 + (i % 3) * 0.015), verts=bm_b.verts)
        bmesh.ops.translate(bm_b, vec=(0, 0, (0.23 + (i % 3) * 0.015) * 0.5), verts=bm_b.verts)
        bobj = _new_mesh(f"Prop_Book_{i}", bm_b, bmat, col, bevel_w=0.002)
        bobj.rotation_mode = 'XYZ'
        books.append(bobj)
    return vase, books


def _build_kitchen_dressing(col):
    """Build charming background kitchen dressing (plates, coffee kettle, cutting board, fruit bowl, extra mugs)."""
    cream_cer, _, _ = make_principled_material("Prop_CreamCer_Mat", base_color=(0.88, 0.85, 0.78, 1.0), roughness=0.14, coat_weight=0.7)
    mustard_cer, _, _ = make_principled_material("Prop_MustardCer_Mat", base_color=(0.76, 0.54, 0.12, 1.0), roughness=0.16, coat_weight=0.65)
    copper_m, _, _ = make_principled_material("Prop_KettleCopper_Mat", base_color=(0.78, 0.40, 0.20, 1.0), roughness=0.20, metallic=0.95)
    wood_m, _, _ = make_principled_material("Prop_CutBoard_Mat", base_color=(0.45, 0.28, 0.14, 1.0), roughness=0.45)
    lemon_m, _, _ = make_principled_material("Prop_Lemon_Mat", base_color=(0.88, 0.72, 0.10, 1.0), roughness=0.38)
    apple_m, _, _ = make_principled_material("Prop_Apple_Mat", base_color=(0.62, 0.10, 0.07, 1.0), roughness=0.24, coat_weight=0.5)

    # Stack of 4 ceramic dinner plates on upper kitchen shelf (Z = 2.08)
    for k in range(4):
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, segments=28, radius1=0.095, radius2=0.125, depth=0.018)
        p = _new_mesh(f"Dress_Plate_{k}", bm, cream_cer, col)
        p.location = (0.55, 2.58, 2.09 + k * 0.020)

    # Extra mustard & cream mugs on upper shelf
    m1 = _build_mug("Dress_Mug_Upper1", mustard_cer, col)
    m1.location = (1.15, 2.56, 2.08)
    m1.rotation_euler = (0, 0, 0.6)
    m2 = _build_mug("Dress_Mug_Upper2", cream_cer, col)
    m2.location = (1.32, 2.57, 2.08)
    m2.rotation_euler = (0, 0, -0.8)

    # Copper stovetop kettle on back marble counter (Z = 0.90)
    bm_k = bmesh.new()
    bmesh.ops.create_cone(bm_k, cap_ends=True, segments=28, radius1=0.095, radius2=0.062, depth=0.14)
    bmesh.ops.translate(bm_k, vec=(0, 0, 0.07), verts=bm_k.verts)
    kettle = _new_mesh("Dress_CopperKettle", bm_k, copper_m, col, bevel_w=0.005)
    kettle.location = (2.35, 2.48, 0.90)

    # Wooden cutting board leaning on backsplash
    bm_cb = bmesh.new()
    bmesh.ops.create_cube(bm_cb, size=1.0)
    bmesh.ops.scale(bm_cb, vec=(0.34, 0.022, 0.24), verts=bm_cb.verts)
    cb = _new_mesh("Dress_CuttingBoard", bm_cb, wood_m, col, bevel_w=0.006)
    cb.location = (1.72, 2.71, 1.02)
    cb.rotation_euler = (math.radians(-12), 0, 0)

    # Fruit bowl with bright lemons & red apples on back counter!
    bm_fb = bmesh.new()
    bmesh.ops.create_cone(bm_fb, cap_ends=True, segments=24, radius1=0.075, radius2=0.13, depth=0.075)
    bmesh.ops.translate(bm_fb, vec=(0, 0, 0.038), verts=bm_fb.verts)
    fb = _new_mesh("Dress_FruitBowl", bm_fb, cream_cer, col)
    fb.location = (0.35, 2.46, 0.90)
    for fx, fy, fz, fm, rx in [
        (0.32, 2.45, 0.97, apple_m, 0.038),
        (0.39, 2.48, 0.97, apple_m, 0.036),
        (0.35, 2.42, 0.98, lemon_m, 0.032),
        (0.36, 2.49, 1.01, lemon_m, 0.030),
    ]:
        bm_f = bmesh.new()
        bmesh.ops.create_uvsphere(bm_f, u_segments=14, v_segments=10, radius=rx)
        fr = _new_mesh(f"Dress_Fruit_{fx:.2f}_{fz:.2f}", bm_f, fm, col)
        fr.location = (fx, fy, fz)


def _build_owner(col):
    """Build cinematic silhouetted Owner figure (sculpted wool trench coat draping over cuffed jeans & sneakers + kraft grocery bag).

    Framed cinematically from knees/mid-coat down in the backlit doorway (classic Pixar/cinema framing, zero mannequin seams!).
    """
    owner = bpy.data.objects.new("Prop_Owner", None)
    owner.rotation_mode = 'XYZ'
    link_to_collection(owner, col)

    denim_mat, _, _ = make_principled_material("Owner_Denim_Mat", base_color=(0.06, 0.09, 0.16, 1.0), roughness=0.88, sheen_weight=0.55)
    cuff_mat, _, _ = make_principled_material("Owner_DenimCuff_Mat", base_color=(0.20, 0.25, 0.34, 1.0), roughness=0.90)
    coat_mat, _, _ = make_principled_material("Owner_TrenchCoat_Mat", base_color=(0.12, 0.11, 0.095, 1.0), roughness=0.86, sheen_weight=0.60)
    shoe_mat, _, _ = make_principled_material("Owner_Sneaker_Mat", base_color=(0.08, 0.10, 0.14, 1.0), roughness=0.70)
    sole_mat, _, _ = make_principled_material("Owner_ShoeSole_Mat", base_color=(0.86, 0.84, 0.78, 1.0), roughness=0.55)
    skin_mat, _, _ = make_principled_material("Owner_HandSkin_Mat", base_color=(0.68, 0.46, 0.34, 1.0), roughness=0.58, subsurface_weight=0.25)
    kraft_mat, _, _ = make_principled_material("Owner_GroceryBag_Mat", base_color=(0.54, 0.38, 0.21, 1.0), roughness=0.90)
    bread_mat, _, _ = make_principled_material("Owner_Baguette_Mat", base_color=(0.74, 0.45, 0.15, 1.0), roughness=0.72)
    greens_mat, _, _ = make_principled_material("Owner_Greens_Mat", base_color=(0.14, 0.40, 0.12, 1.0), roughness=0.52)

    # 1. Relaxed cuffed indigo denim trouser legs with subtle organic fabric wrinkles (ankle Z=0.07 -> thigh Z=0.72)
    for side, sy, x_step, yaw_f in [("L", 0.105, 0.07, 0.06), ("R", -0.105, -0.04, -0.08)]:
        bm_l = bmesh.new()
        n_ring, n_h = 20, 10
        rings = []
        for ih in range(n_h + 1):
            u = ih / n_h
            z = 0.08 + u * 0.68
            r = 0.066 + 0.026 * (u ** 0.8)
            ring = []
            for ir in range(n_ring):
                a = 2.0 * math.pi * ir / n_ring
                # Subtle organic denim knee/ankle folds!
                fold = 0.0045 * math.sin(a * 3.0 + u * 9.0) * math.sin(u * math.pi)
                rx = (r + fold) * 1.05
                ry = (r + fold) * 0.94
                ring.append(bm_l.verts.new(Vector((x_step * (1.0 - 0.55 * u) + math.cos(a) * rx, sy + math.sin(a) * ry, z))))
            rings.append(ring)
        for ih in range(n_h):
            for ir in range(n_ring):
                irn = (ir + 1) % n_ring
                bm_l.faces.new((rings[ih][ir], rings[ih][irn], rings[ih + 1][irn], rings[ih + 1][ir]))
        leg = _new_mesh(f"Owner_Leg_{side}", bm_l, denim_mat, col)
        leg.parent = owner

        # Turned-up denim cuff
        bm_cf = bmesh.new()
        bmesh.ops.create_cone(bm_cf, cap_ends=True, segments=22, radius1=0.070, radius2=0.071, depth=0.040)
        bmesh.ops.translate(bm_cf, vec=(x_step, sy, 0.095), verts=bm_cf.verts)
        cuff = _new_mesh(f"Owner_Cuff_{side}", bm_cf, cuff_mat, col)
        cuff.parent = owner

        # Sculpted retro canvas sneaker (upper + crisp cream toe cap & rubber sole!)
        bm_sn = bmesh.new()
        bmesh.ops.create_uvsphere(bm_sn, u_segments=20, v_segments=12, radius=1.0)
        for v in bm_sn.verts:
            v.co.z = max(0.0, v.co.z)
            # Natural sneaker arch tapering cleanly toward rounded toe (+X)
            z_prof = 0.074 * (1.0 - 0.35 * max(0.0, v.co.x))
            v.co = Vector((x_step + 0.048 + v.co.x * 0.140, sy + v.co.y * 0.056, 0.022 + v.co.z * z_prof))
        sn = _new_mesh(f"Owner_Sneaker_{side}", bm_sn, shoe_mat, col)
        sn.parent = owner

        bm_so = bmesh.new()
        bmesh.ops.create_cone(bm_so, cap_ends=True, segments=24, radius1=0.145, radius2=0.145, depth=0.024)
        bmesh.ops.scale(bm_so, vec=(1.0, 0.41, 1.0), verts=bm_so.verts)
        bmesh.ops.translate(bm_so, vec=(x_step + 0.048, sy, 0.012), verts=bm_so.verts)
        sole = _new_mesh(f"Owner_Sole_{side}", bm_so, sole_mat, col, bevel_w=0.002)
        sole.parent = owner

    # 2. Tailored Dark-Wool Coat with real human waist, sloped shoulders, collar & warm knit scarf (Z = 0.56 .. 1.44)!
    scarf_mat, _, _ = make_principled_material("Owner_Scarf_Mat", base_color=(0.56, 0.34, 0.18, 1.0), roughness=0.92, sheen_weight=0.7)
    hair_mat, _, _ = make_principled_material("Owner_Hair_Mat", base_color=(0.09, 0.055, 0.032, 1.0), roughness=0.68)

    bm_ct = bmesh.new()
    n_c, n_z = 32, 16
    crings = []
    for iz in range(n_z + 1):
        u = iz / n_z  # 0 = mid-thigh coat hem (Z=0.58), 1 = sculpted sloped shoulders/collar base (Z=1.44)
        z = 0.58 + u * 0.86
        # Realistic human coat silhouette: soft A-line hem -> tailored waist (u=0.45) -> broad shoulders (u=0.86) -> tapered neckline (u=1.0)!
        if u < 0.84:
            su = u / 0.84
            rx = 0.185 - 0.032 * math.sin(su * math.pi)
            ry = 0.240 - 0.025 * math.sin(su * math.pi * 0.9) + 0.024 * su
        else:
            su = (u - 0.84) / 0.16
            # Clean curved shoulder slope into collar!
            rx = 0.155 * (1.0 - 0.52 * (su ** 1.6))
            ry = 0.258 * (1.0 - 0.66 * (su ** 1.45))
        ring = []
        for ic in range(n_c):
            a = 2.0 * math.pi * ic / n_c
            pleat = (0.012 * math.sin(a * 5.0 + 0.4) + 0.006 * math.cos(a * 8.0)) * ((1.0 - u) ** 1.6)
            ring.append(bm_ct.verts.new(Vector((math.cos(a) * (rx + pleat), math.sin(a) * (ry + pleat), z))))
        crings.append(ring)
    for iz in range(n_z):
        for ic in range(n_c):
            icn = (ic + 1) % n_c
            bm_ct.faces.new((crings[iz][ic], crings[iz][icn], crings[iz + 1][icn], crings[iz + 1][ic]))
    # Cap shoulder collar top cleanly!
    top_c = bm_ct.verts.new(Vector((0.0, 0.0, 1.445)))
    for ic in range(n_c):
        icn = (ic + 1) % n_c
        bm_ct.faces.new((crings[-1][ic], crings[-1][icn], top_c))
    coat = _new_mesh("Owner_LongCoat", bm_ct, coat_mat, col)
    coat.modifiers.new("Solid", 'SOLIDIFY').thickness = 0.010
    coat.parent = owner

    # Cozy autumn knit scarf wrapped around coat collar (Z = 1.42) — gives instant human warmth & silhouette read!
    bm_sc = bmesh.new()
    n_s = 24
    srings = []
    for i in range(n_s):
        a = 2.0 * math.pi * i / n_s
        ca, sa = math.cos(a), math.sin(a)
        ring = []
        for j in range(10):
            b = 2.0 * math.pi * j / 10
            rr = 0.095 + 0.036 * math.cos(b)
            ring.append(bm_sc.verts.new(Vector((ca * rr * 0.92, sa * rr * 1.05, 1.43 + 0.042 * math.sin(b)))))
        srings.append(ring)
    for i in range(n_s):
        inext = (i + 1) % n_s
        for j in range(10):
            jn = (j + 1) % 10
            bm_sc.faces.new((srings[i][j], srings[inext][j], srings[inext][jn], srings[i][jn]))
    scarf = _new_mesh("Owner_Scarf", bm_sc, scarf_mat, col)
    scarf.parent = owner

    # Sculpted neck + silhouetted human head & tousled hair (Z = 1.46 .. 1.74 — realistic full human proportion!)
    bm_nk = bmesh.new()
    bmesh.ops.create_cone(bm_nk, cap_ends=True, segments=18, radius1=0.056, radius2=0.052, depth=0.10)
    bmesh.ops.translate(bm_nk, vec=(0.0, 0.0, 1.49), verts=bm_nk.verts)
    neck = _new_mesh("Owner_Neck", bm_nk, skin_mat, col)
    neck.parent = owner

    bm_hd_h = bmesh.new()
    bmesh.ops.create_uvsphere(bm_hd_h, u_segments=22, v_segments=16, radius=1.0)
    for v in bm_hd_h.verts:
        # Clean human cranial oval + tapered jaw/chin!
        chin_t = 0.80 if v.co.z < 0 else 1.0
        v.co = Vector((v.co.x * 0.096 * chin_t, v.co.y * 0.082 * chin_t, 1.62 + v.co.z * 0.115))
    head_o = _new_mesh("Owner_Head", bm_hd_h, skin_mat, col)
    head_o.parent = owner

    bm_hr = bmesh.new()
    bmesh.ops.create_uvsphere(bm_hr, u_segments=20, v_segments=14, radius=1.0)
    for v in bm_hr.verts:
        if v.co.x > 0.35 and v.co.z < 0.35:
            v.co.x *= 0.65
        v.co = Vector((-0.012 + v.co.x * 0.104, v.co.y * 0.092, 1.645 + v.co.z * 0.108))
    hair_o = _new_mesh("Owner_Hair", bm_hr, hair_mat, col)
    hair_o.parent = owner

    # Left arm & shoulder cap hanging naturally beside doorway (rounded shoulder joint, ZERO sharp tube top!)
    bm_la = bmesh.new()
    bmesh.ops.create_uvsphere(bm_la, u_segments=16, v_segments=12, radius=0.068)
    bmesh.ops.translate(bm_la, vec=(0.01, 0.22, 1.32), verts=bm_la.verts)
    ret_la = bmesh.ops.create_cone(bm_la, cap_ends=True, segments=18, radius1=0.048, radius2=0.064, depth=0.54)
    bmesh.ops.rotate(bm_la, matrix=Euler((0.08, 0.04, 0)).to_matrix(), verts=ret_la['verts'])
    bmesh.ops.translate(bm_la, vec=(0.02, 0.23, 1.05), verts=ret_la['verts'])
    larm = _new_mesh("Owner_LeftSleeve", bm_la, coat_mat, col)
    larm.parent = owner

    bm_lh = bmesh.new()
    bmesh.ops.create_uvsphere(bm_lh, u_segments=12, v_segments=10, radius=0.038)
    bmesh.ops.translate(bm_lh, vec=(0.05, 0.26, 0.76), verts=bm_lh.verts)
    lhand = _new_mesh("Owner_LeftHand", bm_lh, skin_mat, col)
    lhand.parent = owner

    # 3. Right sleeve & hand holding crinkled Kraft Paper Grocery Bag (drops 6cm in stunned silence!)
    bag_piv = bpy.data.objects.new("Owner_GroceryBagPivot", None)
    bag_piv.parent = owner
    bag_piv.location = (0.09, -0.27, 0.56)
    bag_piv.rotation_mode = 'XYZ'
    link_to_collection(bag_piv, col)

    bm_ra = bmesh.new()
    bmesh.ops.create_uvsphere(bm_ra, u_segments=16, v_segments=12, radius=0.068)
    bmesh.ops.translate(bm_ra, vec=(0.02, -0.22, 1.32), verts=bm_ra.verts)
    ret_ra = bmesh.ops.create_cone(bm_ra, cap_ends=True, segments=18, radius1=0.050, radius2=0.064, depth=0.55)
    bmesh.ops.rotate(bm_ra, matrix=Euler((-0.06, -0.06, 0)).to_matrix(), verts=ret_ra['verts'])
    bmesh.ops.translate(bm_ra, vec=(0.05, -0.23, 1.04), verts=ret_ra['verts'])
    rarm = _new_mesh("Owner_RightSleeve", bm_ra, coat_mat, col)
    rarm.parent = owner

    bm_hd = bmesh.new()
    bmesh.ops.create_uvsphere(bm_hd, u_segments=14, v_segments=10, radius=0.040)
    bmesh.ops.scale(bm_hd, vec=(1.1, 0.8, 1.0), verts=bm_hd.verts)
    bmesh.ops.translate(bm_hd, vec=(0.0, 0.0, 0.18), verts=bm_hd.verts)
    hand = _new_mesh("Owner_RightHand", bm_hd, skin_mat, col)
    hand.parent = bag_piv

    # Crinkled organic brown paper grocery bag (slightly tapered & subtly rumpled!)
    bm_bg = bmesh.new()
    bmesh.ops.create_cube(bm_bg, size=1.0)
    bmesh.ops.subdivide_edges(bm_bg, edges=bm_bg.edges, cuts=4, use_grid_fill=True)
    rng_b = random.Random(612)
    for v in bm_bg.verts:
        flare = 1.0 + 0.14 * (v.co.z + 0.5)
        crink = rng_b.uniform(-0.005, 0.005)
        v.co = Vector((v.co.x * 0.25 * flare + crink, v.co.y * 0.17 * flare + crink, v.co.z * 0.36))
    bag = _new_mesh("Owner_PaperBag", bm_bg, kraft_mat, col, bevel_w=0.004)
    bag.parent = bag_piv

    # Crusty golden French baguette poking diagonally out of bag!
    bm_br = bmesh.new()
    bmesh.ops.create_uvsphere(bm_br, u_segments=16, v_segments=12, radius=1.0)
    bmesh.ops.scale(bm_br, vec=(0.036, 0.032, 0.25), verts=bm_br.verts)
    bmesh.ops.rotate(bm_br, matrix=Euler((0.18, 0.24, 0.0)).to_matrix(), verts=bm_br.verts)
    bmesh.ops.translate(bm_br, vec=(0.05, 0.02, 0.21), verts=bm_br.verts)
    bread = _new_mesh("Owner_Baguette", bm_br, bread_mat, col)
    bread.parent = bag_piv

    # Leafy green scallions/celery poking out beside baguette!
    bm_gr = bmesh.new()
    for gi in range(6):
        a = gi * 0.55 - 0.9
        ret = bmesh.ops.create_cone(bm_gr, cap_ends=True, segments=8, radius1=0.011, radius2=0.024, depth=0.19)
        bmesh.ops.rotate(bm_gr, matrix=Euler((0.26 * math.cos(a), -0.26 * math.sin(a), a)).to_matrix(), verts=ret['verts'])
        bmesh.ops.translate(bm_gr, vec=(-0.04 + 0.014 * gi, -0.02, 0.21), verts=ret['verts'])
    greens = _new_mesh("Owner_BagGreens", bm_gr, greens_mat, col)
    greens.parent = bag_piv

    return owner, bag_piv


def _build_dust_motes(col):
    """Build ultra-fine translucent sunlit dust motes (subtle atmospheric shimmer, never distracting dots)."""
    mote_mat, _, bsdf = make_principled_material(
        "Prop_DustMote_Mat",
        base_color=(1.0, 0.94, 0.78, 1.0),
        roughness=0.6,
        emission_color=(1.0, 0.90, 0.68, 1.0),
        emission_strength=0.35,
    )
    bsdf.inputs['Alpha'].default_value = 0.18
    rng = random.Random(808)
    bm = bmesh.new()
    for _ in range(60):
        x = rng.uniform(-1.4, 1.6)
        y = rng.uniform(-0.6, 1.6)
        z = rng.uniform(0.35, 1.95)
        r = rng.uniform(0.0009, 0.0018)
        ret = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=r)
        bmesh.ops.translate(bm, vec=(x, y, z), verts=ret['verts'])
    motes = _new_mesh("Prop_DustMotes", bm, mote_mat, col, smooth=False)
    motes.hide_render = True  # Enabled ONLY in dusty fight climax / finale shots if desired!
    return motes


def create_props(collection_name="House_Props"):
    """Build all interactive destructible props, kitchen dressing, dust motes, and Owner."""
    col = get_or_create_collection(collection_name)

    terra_mug_mat, _, _ = make_principled_material(
        "Prop_HeroMug_Mat", base_color=(0.74, 0.22, 0.11, 1.0), roughness=0.12, coat_weight=0.85, coat_roughness=0.05
    )
    terra_pot_mat, _, _ = make_principled_material(
        "Prop_TerraPot_Mat", base_color=(0.64, 0.27, 0.14, 1.0), roughness=0.78
    )
    soil_mat, _, _ = make_principled_material(
        "Prop_PottingSoil_Mat", base_color=(0.065, 0.042, 0.025, 1.0), roughness=0.96
    )
    leaf_mat, _, _ = make_principled_material(
        "Prop_PlantLeaf_Mat", base_color=(0.14, 0.38, 0.15, 1.0), roughness=0.38, coat_weight=0.25, subsurface_weight=0.22
    )
    wood_mat, _, _ = make_principled_material(
        "Prop_TowelWood_Mat", base_color=(0.48, 0.30, 0.15, 1.0), roughness=0.40
    )
    paper_mat, _, _ = make_principled_material(
        "Prop_PaperTowel_Mat", base_color=(0.94, 0.92, 0.88, 1.0), roughness=0.88, subsurface_weight=0.18
    )

    # 1. Hero Terracotta Mug (starts on Kitchen Island edge: X=0.78, Y=0.45, Z=0.90) + 14 Shards
    hero_mug = _build_mug("Prop_HeroMug", terra_mug_mat, col)
    hero_mug.location = (0.78, 0.45, 0.90)
    mug_shards = _build_mug_shards(terra_mug_mat, col, count=14)
    for sh in mug_shards:
        sh.location = (0.20, 0.20, -2.0)  # tucked below floor until smash frame!

    # 2. Potted Succulent Plant (starts on Kitchen Lower Shelf: X=1.12, Y=2.52, Z=1.45) + Spilled Soil
    plant_pot = _build_potted_plant(terra_pot_mat, soil_mat, leaf_mat, col)
    plant_pot.location = (1.12, 2.52, 1.45)
    soil_spill = _build_soil_spill(soil_mat, leaf_mat, col)
    soil_spill.location = (0.68, 1.38, -2.0)

    # 3. Paper Towel Stand (starts on Kitchen Island: X=1.68, Y=0.78, Z=0.90) + Unrolled Ribbons + Hero Head Sheet
    towel_stand, towel_ribbons, head_sheet = _build_paper_towels(wood_mat, paper_mat, col)
    towel_stand.location = (1.68, 0.78, 0.90)
    for r in towel_ribbons:
        r.location = (0, 0, -3.0)
    head_sheet.location = (-0.65, -0.25, -3.0)

    # 4. Retro "HONEY CRISP!" Cereal Box (starts on Kitchen Shelf: X=1.82, Y=2.52, Z=1.45) + Scattered Rings
    cereal_box, cereal_rings = _build_cereal_box_and_rings(col)
    cereal_box.location = (1.82, 2.52, 1.45)
    cereal_box.rotation_euler = (0, 0, math.radians(-165))
    cereal_rings.location = (0, 0, -3.0)

    # 5. Stainless Steel Mixing Bowl (starts on Kitchen Shelf: X=0.45, Y=2.52, Z=1.45)
    metal_bowl = _build_metal_bowl(col)
    metal_bowl.location = (0.45, 2.52, 1.45)

    # 6. Credenza Teal Vase & Colorful Hardcover Books (West Wall Credenza top Z = 0.83)
    vase, books = _build_books_and_vase(col)
    vase.location = (-2.90, 2.02, 0.83)
    for i, b in enumerate(books):
        b.location = (-2.92, 1.50 + i * 0.042, 0.83)

    # 7. Background Kitchen Dressing
    _build_kitchen_dressing(col)

    # 8. Owner & Grocery Bag (waiting just outside Front Door at X = -3.75, Y = 0.08!)
    owner, bag_piv = _build_owner(col)
    owner.location = (-3.80, 0.08, 0.0)

    # 9. Floating Sunlit Dust Motes & Shot 12 Turbo-Suction Vortex Debris
    dust_motes = _build_dust_motes(col)
    suction_vortex = _build_suction_vortex(paper_mat, col)

    return {
        "collection": col,
        "hero_mug": hero_mug,
        "mug_shards": mug_shards,
        "plant_pot": plant_pot,
        "soil_spill": soil_spill,
        "towel_stand": towel_stand,
        "towel_ribbons": towel_ribbons,
        "head_sheet": head_sheet,
        "cereal_box": cereal_box,
        "cereal_rings": cereal_rings,
        "metal_bowl": metal_bowl,
        "vase": vase,
        "books": books,
        "owner": owner,
        "owner_bag": bag_piv,
        "dust_motes": dust_motes,
        "suction_vortex": suction_vortex,
    }
