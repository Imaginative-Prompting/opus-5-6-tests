"""
Candlelit Italian Trattoria environment, table, hero ceramic pasta bowl,
4-tine stainless steel dinner fork, mouthwatering static pasta bed with
rich marinara sauce, chunky tomatoes, fresh basil leaves, grated parmesan,
red wine glass, flickering votive candle, warm booth & bokeh background,
and animated delicate rising steam wisps!

World coordinate system (1 unit = 1 meter, Z up):
  Floor = 0.000
  Tabletop = 0.750
  Hero pasta bowl center = (0.0, 0.020, 0.750)
  Will Smith sits on +Y side facing -Y.
"""

import math
import random
import numpy as np
import bpy
import bmesh
from mathutils import Vector, Matrix, Euler

from will_head import srgb_to_lin


TABLE_Z = 0.750
BOWL_CENTER = Vector((0.0, 0.020, TABLE_Z))


def create_spaghetti_material(name="Mat_Spaghetti"):
    """
    Mouthwatering al-dente golden durum-wheat spaghetti generously coated
    in glossy ruby-red marinara sauce, olive-oil sheen, dark herb flecks & parmesan!
    """
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()

    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Subsurface Weight"].default_value = 0.0
    bsdf.inputs["Specular IOR Level"].default_value = 0.58
    bsdf.inputs["Coat Weight"].default_value = 0.88
    bsdf.inputs["Coat Roughness"].default_value = 0.075
    bsdf.inputs["Coat IOR"].default_value = 1.46  # olive-oil slick gloss!
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    tc = nt.nodes.new("ShaderNodeTexCoord")

    # Sauce coating variation along strands (rich glistening deep ruby marinara glazing golden egg-pasta!)
    sauce_n = nt.nodes.new("ShaderNodeTexNoise")
    sauce_n.inputs["Scale"].default_value = 48.0
    sauce_n.inputs["Detail"].default_value = 7.0
    sauce_n.inputs["Roughness"].default_value = 0.62
    sauce_n.inputs["Distortion"].default_value = 0.55
    nt.links.new(tc.outputs["Object"], sauce_n.inputs["Vector"])

    # Fine herb/pepper/tomato-pulp speckling
    speck_n = nt.nodes.new("ShaderNodeTexVoronoi")
    speck_n.inputs["Scale"].default_value = 340.0
    nt.links.new(tc.outputs["Object"], speck_n.inputs["Vector"])

    # High-contrast golden-semolina vs deep glossy ruby-red San Marzano marinara (NEVER pale salmon-pink!)
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    cr = ramp.color_ramp
    cr.elements[0].position = 0.43
    cr.elements[0].color = srgb_to_lin(0.92, 0.64, 0.09)   # vibrant golden durum-wheat semolina pasta!
    cr.elements[1].position = 0.50
    cr.elements[1].color = srgb_to_lin(0.76, 0.24, 0.025)  # glossy oil-marinara amber glaze edge
    e2 = cr.elements.new(0.55)
    e2.color = srgb_to_lin(0.40, 0.016, 0.005)             # rich deep ruby-crimson marinara sauce!
    e3 = cr.elements.new(0.68)
    e3.color = srgb_to_lin(0.20, 0.007, 0.003)             # dark roasted San Marzano tomato depth
    nt.links.new(sauce_n.outputs["Fac"], ramp.inputs["Fac"])

    # Add tiny dark oregano flecks (when Voronoi distance < 0.14)
    herb_mask = nt.nodes.new("ShaderNodeMapRange")
    herb_mask.inputs["From Min"].default_value = 0.10
    herb_mask.inputs["From Max"].default_value = 0.16
    herb_mask.inputs["To Min"].default_value = 0.85
    herb_mask.inputs["To Max"].default_value = 0.0
    nt.links.new(speck_n.outputs["Distance"], herb_mask.inputs["Value"])

    mix_herb = nt.nodes.new("ShaderNodeMix")
    mix_herb.data_type = 'RGBA'
    nt.links.new(ramp.outputs["Color"], mix_herb.inputs["A"])
    mix_herb.inputs["B"].default_value = srgb_to_lin(0.06, 0.14, 0.04)  # dark green oregano fleck
    nt.links.new(herb_mask.outputs["Result"], mix_herb.inputs["Factor"])
    nt.links.new(mix_herb.outputs["Result"], bsdf.inputs["Base Color"])

    # Wet glossy roughness (0.14 on sauced spots, 0.28 on lightly oiled pasta)
    rmap = nt.nodes.new("ShaderNodeMapRange")
    rmap.inputs["From Min"].default_value = 0.30
    rmap.inputs["From Max"].default_value = 0.68
    rmap.inputs["To Min"].default_value = 0.27
    rmap.inputs["To Max"].default_value = 0.13
    nt.links.new(sauce_n.outputs["Fac"], rmap.inputs["Value"])
    nt.links.new(rmap.outputs["Result"], bsdf.inputs["Roughness"])

    # Subtle glossy tomato pulp micro-bump
    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.14
    bump.inputs["Distance"].default_value = 0.0006
    nt.links.new(sauce_n.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])

    return mat


def create_marinara_material(name="Mat_Marinara"):
    """Deep, glossy, rich San Marzano tomato marinara sauce with olive oil shine & pulp texture!"""
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()

    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Subsurface Weight"].default_value = 0.0
    bsdf.inputs["Roughness"].default_value = 0.11
    bsdf.inputs["Specular IOR Level"].default_value = 0.62
    bsdf.inputs["Coat Weight"].default_value = 0.95
    bsdf.inputs["Coat Roughness"].default_value = 0.055
    bsdf.inputs["Coat IOR"].default_value = 1.47
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    tc = nt.nodes.new("ShaderNodeTexCoord")
    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 55.0
    noise.inputs["Detail"].default_value = 8.0
    noise.inputs["Roughness"].default_value = 0.68
    nt.links.new(tc.outputs["Object"], noise.inputs["Vector"])

    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.25
    ramp.color_ramp.elements[0].color = srgb_to_lin(0.18, 0.008, 0.004)
    ramp.color_ramp.elements[1].position = 0.78
    ramp.color_ramp.elements[1].color = srgb_to_lin(0.44, 0.022, 0.008)
    nt.links.new(noise.outputs["Fac"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bsdf.inputs["Base Color"])

    bump = nt.nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value = 0.22
    bump.inputs["Distance"].default_value = 0.0012
    nt.links.new(noise.outputs["Fac"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def create_basil_material(name="Mat_Basil"):
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = srgb_to_lin(0.055, 0.22, 0.038)
    bsdf.inputs["Roughness"].default_value = 0.28
    bsdf.inputs["Coat Weight"].default_value = 0.35
    bsdf.inputs["Coat Roughness"].default_value = 0.18
    bsdf.inputs["Subsurface Weight"].default_value = 0.0
    return mat


def create_parmesan_material(name="Mat_Parmesan"):
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = srgb_to_lin(0.95, 0.90, 0.72)
    bsdf.inputs["Roughness"].default_value = 0.62
    bsdf.inputs["Subsurface Weight"].default_value = 0.0
    return mat


def create_stainless_fork_material(name="Mat_SilverFork"):
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (0.86, 0.87, 0.89, 1.0)
    bsdf.inputs["Metallic"].default_value = 1.0
    bsdf.inputs["Roughness"].default_value = 0.13
    bsdf.inputs["Coat Weight"].default_value = 0.25
    bsdf.inputs["Coat Roughness"].default_value = 0.06
    return mat


def create_ceramic_bowl_material(name="Mat_CeramicBowl"):
    """Warm hand-thrown cream stoneware ceramic with classic Italian terracotta/cobalt rim accent!"""
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()

    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.15
    bsdf.inputs["Coat Weight"].default_value = 0.75
    bsdf.inputs["Coat Roughness"].default_value = 0.06
    bsdf.inputs["Specular IOR Level"].default_value = 0.55
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Object"], sep.inputs["Vector"])

    # Stoneware subtle speckle
    speck = nt.nodes.new("ShaderNodeTexNoise")
    speck.inputs["Scale"].default_value = 180.0
    speck.inputs["Detail"].default_value = 6.0
    nt.links.new(tc.outputs["Object"], speck.inputs["Vector"])

    # Warm cream base + subtle terracotta stripe near rim (z in [0.048, 0.055] local!)
    base_ramp = nt.nodes.new("ShaderNodeValToRGB")
    base_ramp.color_ramp.elements[0].position = 0.30
    base_ramp.color_ramp.elements[0].color = srgb_to_lin(0.84, 0.80, 0.73)
    base_ramp.color_ramp.elements[1].position = 0.75
    base_ramp.color_ramp.elements[1].color = srgb_to_lin(0.93, 0.90, 0.84)
    nt.links.new(speck.outputs["Fac"], base_ramp.inputs["Fac"])

    # Rim accent stripe (z > 0.049 in bowl local space)
    rim_mask = nt.nodes.new("ShaderNodeMapRange")
    rim_mask.inputs["From Min"].default_value = 0.049
    rim_mask.inputs["From Max"].default_value = 0.052
    nt.links.new(sep.outputs["Z"], rim_mask.inputs["Value"])

    mix_rim = nt.nodes.new("ShaderNodeMix")
    mix_rim.data_type = 'RGBA'
    nt.links.new(base_ramp.outputs["Color"], mix_rim.inputs["A"])
    mix_rim.inputs["B"].default_value = srgb_to_lin(0.58, 0.18, 0.12)  # artisanal terracotta rim!
    nt.links.new(rim_mask.outputs["Result"], mix_rim.inputs["Factor"])
    nt.links.new(mix_rim.outputs["Result"], bsdf.inputs["Base Color"])

    return mat


def build_hero_pasta_bowl():
    """Lathed handcrafted shallow ceramic pasta bowl seated on TABLE_Z at BOWL_CENTER."""
    # Profile (radius, local_z) from outer foot -> belly -> rim -> inner concave dish -> inner floor
    prof = [
        (0.000, 0.000),
        (0.064, 0.000),
        (0.068, 0.004),
        (0.074, 0.008),
        (0.098, 0.022),
        (0.118, 0.039),
        (0.130, 0.052),
        (0.133, 0.056),
        (0.129, 0.0575),
        (0.123, 0.055),
        (0.111, 0.041),
        (0.091, 0.025),
        (0.065, 0.0155),
        (0.032, 0.0135),
        (0.000, 0.0130),
    ]
    segs = 64
    bm = bmesh.new()
    rings = []
    for r, lz in prof:
        if r < 1e-5:
            rings.append([bm.verts.new((0.0, 0.0, lz))])
        else:
            ring = []
            for i in range(segs):
                a = 2.0 * math.pi * i / segs
                ring.append(bm.verts.new((r * math.cos(a), r * math.sin(a), lz)))
            rings.append(ring)

    for k in range(len(rings) - 1):
        r0, r1 = rings[k], rings[k + 1]
        if len(r0) == 1 and len(r1) > 1:
            for i in range(segs):
                ni = (i + 1) % segs
                bm.faces.new((r0[0], r1[ni], r1[i]))
        elif len(r0) > 1 and len(r1) == 1:
            for i in range(segs):
                ni = (i + 1) % segs
                bm.faces.new((r0[i], r0[ni], r1[0]))
        else:
            for i in range(segs):
                ni = (i + 1) % segs
                bm.faces.new((r0[i], r0[ni], r1[ni], r1[i]))

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new("Hero_PastaBowl_Mesh")
    bm.to_mesh(mesh)
    bm.free()
    mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))

    bowl = bpy.data.objects.new("Hero_PastaBowl", mesh)
    bpy.context.collection.objects.link(bowl)
    bowl.location = BOWL_CENTER.copy()
    bowl.data.materials.append(create_ceramic_bowl_material())
    sub = bowl.modifiers.new("Subsurf", 'SUBSURF')
    sub.levels = 1
    sub.render_levels = 1
    return bowl


def build_static_pasta_bed():
    """
    Build a lush, appetizing mound of ~165 intertwined cooked spaghetti strands
    resting inside the bowl, topped with glossy marinara sauce pool, 36 crushed
    tomato chunks, 5 sculpted fresh basil leaves, and ~300 grated parmesan flakes!
    """
    rng = random.Random(42)
    bm = bmesh.new()

    # 1. INTERTWINED SPAGHETTI MOUND (270 ultra-smooth al-dente strands filling the ceramic bowl!)
    n_strands = 270
    n_pts = 38
    tube_segs = 6

    for s in range(n_strands):
        layer = s / n_strands  # 0 bottom -> 1 top of mound!
        r_max = 0.100 * (1.0 - 0.30 * (layer ** 1.15))
        base_z = 0.0165 + 0.048 * (layer ** 0.88)
        r_tube = rng.uniform(0.00148, 0.00172)

        ang0 = rng.uniform(0.0, 2.0 * math.pi)
        sweep = rng.uniform(1.8, 4.4) * rng.choice([-1.0, 1.0])
        r_start = rng.uniform(0.10, 0.94) * r_max
        r_end = rng.uniform(0.10, 0.94) * r_max
        wob_f1 = rng.uniform(2.0, 4.5)
        wob_p1 = rng.uniform(0.0, 2.0 * math.pi)
        wob_a = rng.uniform(0.006, 0.017)
        z_arch = rng.uniform(0.004, 0.013)

        pts = []
        for k in range(n_pts):
            t = k / (n_pts - 1)
            ang = ang0 + sweep * t
            rad = (r_start * (1.0 - t) + r_end * t) + wob_a * math.sin(wob_f1 * math.pi * t + wob_p1)
            rad = max(0.004, min(0.102, rad))
            x = rad * math.cos(ang)
            y = rad * math.sin(ang)
            dome_z = base_z + z_arch * math.sin(math.pi * t) - 0.022 * ((rad / 0.100) ** 2.0)
            dome_z += 0.0024 * math.sin(5.0 * math.pi * t + wob_p1)
            bowl_floor = 0.014 + 0.026 * ((rad / 0.105) ** 2.0)
            z = max(bowl_floor + r_tube, dome_z)
            pts.append(Vector((x, y, z)))

        # Build smooth tubular mesh along pts
        rings = []
        for k in range(n_pts):
            if k == 0:
                tdir = (pts[1] - pts[0]).normalized()
            elif k == n_pts - 1:
                tdir = (pts[-1] - pts[-2]).normalized()
            else:
                tdir = (pts[k + 1] - pts[k - 1]).normalized()
            ref = Vector((0, 0, 1)) if abs(tdir.z) < 0.9 else Vector((1, 0, 0))
            u_ax = ref.cross(tdir).normalized()
            v_ax = tdir.cross(u_ax).normalized()
            ring = []
            for j in range(tube_segs):
                a = 2.0 * math.pi * j / tube_segs
                co = pts[k] + (u_ax * math.cos(a) + v_ax * math.sin(a)) * r_tube
                ring.append(bm.verts.new(co))
            rings.append(ring)

        for k in range(n_pts - 1):
            for j in range(tube_segs):
                nj = (j + 1) % tube_segs
                f = bm.faces.new((rings[k][j], rings[k][nj], rings[k + 1][nj], rings[k + 1][j]))
                f.material_index = 0

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new("PastaBed_Mesh")
    bm.to_mesh(mesh)
    bm.free()
    mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))

    bed = bpy.data.objects.new("Hero_PastaBed", mesh)
    bpy.context.collection.objects.link(bed)
    bed.location = BOWL_CENTER.copy()
    bed.data.materials.append(create_spaghetti_material())

    # 2. RICH GLOSSY MARINARA SAUCE LADLED INTO THE CENTER + ROUGH CRUSHED TOMATO CHUNKS!
    bm_s = bmesh.new()
    # Sculpted organic sauce ladle generously pooled across the pasta crown (radius 6.8cm, weaving over strands!)
    n_ang = 36
    n_rad = 12
    s_rings = []
    for jr in range(1, n_rad + 1):
        rr = (jr / n_rad) * 0.068
        ring = []
        for ia in range(n_ang):
            a = 2.0 * math.pi * ia / n_ang
            r_mod = rr * (1.0 + 0.22 * math.sin(3 * a + 0.5) + 0.14 * math.cos(5 * a - 1.1))
            px = r_mod * math.cos(a)
            py = r_mod * math.sin(a)
            und = 0.0040 * math.sin(5 * a + jr * 0.9) + 0.0028 * math.cos(8 * a - 0.8 * jr)
            pz = 0.068 - 0.030 * ((r_mod / 0.072) ** 1.65) + und
            ring.append(bm_s.verts.new((px, py, pz)))
        s_rings.append(ring)
    center_v = bm_s.verts.new((0.0, 0.0, 0.0705))
    for ia in range(n_ang):
        nia = (ia + 1) % n_ang
        bm_s.faces.new((center_v, s_rings[0][ia], s_rings[0][nia]))
    for jr in range(n_rad - 1):
        for ia in range(n_ang):
            nia = (ia + 1) % n_ang
            bm_s.faces.new((s_rings[jr][ia], s_rings[jr + 1][ia], s_rings[jr + 1][nia], s_rings[jr][nia]))

    # Add 45 rough irregular crushed San Marzano tomato chunks nestled across the pasta!
    for _ in range(45):
        r = rng.uniform(0.004, 0.068)
        a = rng.uniform(0.0, 2.0 * math.pi)
        px, py = r * math.cos(a), r * math.sin(a)
        pz = 0.067 - 0.025 * ((r / 0.082) ** 1.7) + rng.uniform(-0.003, 0.003)
        ret = bmesh.ops.create_icosphere(bm_s, subdivisions=2, radius=rng.uniform(0.0035, 0.0065))
        sx, sy, sz = rng.uniform(0.75, 1.4), rng.uniform(0.7, 1.35), rng.uniform(0.35, 0.65)
        for v in ret["verts"]:
            # Organic jagged tomato chunk displacement (NOT smooth spheres!)
            jag = 1.0 + 0.30 * math.sin(v.co.x * 650 + px * 90) * math.cos(v.co.y * 650 - py * 80)
            v.co.x *= sx * jag; v.co.y *= sy * jag; v.co.z *= sz * jag
            v.co += Vector((px, py, pz))

    bmesh.ops.recalc_face_normals(bm_s, faces=bm_s.faces)
    smesh = bpy.data.meshes.new("MarinaraSauce_Mesh")
    bm_s.to_mesh(smesh)
    bm_s.free()
    smesh.polygons.foreach_set("use_smooth", [True] * len(smesh.polygons))
    sauce_obj = bpy.data.objects.new("Hero_MarinaraPool", smesh)
    bpy.context.collection.objects.link(sauce_obj)
    sauce_obj.location = BOWL_CENTER.copy()
    sauce_obj.data.materials.append(create_marinara_material())

    # 3. 5 FRESH SCULPTED EMERALD BASIL LEAVES PERCHED ON TOP!
    bm_b = bmesh.new()
    basil_spots = [
        (( 0.022,  0.015, 0.069), (0.35, -0.25, 0.6), 0.024),
        (( 0.036, -0.008, 0.065), (0.28,  0.30, 2.1), 0.021),
        ((-0.028,  0.026, 0.064), (-0.30, 0.20, -1.2), 0.022),
        (( 0.008, -0.032, 0.063), (0.40, -0.15, 3.8), 0.019),
        ((-0.012,  0.042, 0.060), (-0.20, -0.35, 1.5), 0.018),
    ]
    for pos, rot_e, l_len in basil_spots:
        mat_l = Euler(rot_e, 'XYZ').to_matrix().to_4x4()
        mat_l.translation = Vector(pos)
        # Sculpted cupped basil leaf with center vein crease!
        nu_l, nv_l = 7, 10
        lgrid = []
        for j in range(nv_l):
            v = j / (nv_l - 1)  # 0 stem -> 1 tip
            w = l_len * 0.42 * math.sin(math.pi * (v ** 0.72))
            row = []
            for i in range(nu_l):
                u = (i / (nu_l - 1)) * 2.0 - 1.0  # -1 .. +1
                lx = u * w
                ly = v * l_len
                # Cupped leaf curve + crisp central vein crease + gentle arch
                lz = 0.0032 * math.sin(math.pi * v) + 0.0022 * (abs(u) ** 1.4) - 0.0010 * math.exp(-0.5 * (u / 0.18) ** 2)
                row.append(bm_b.verts.new(mat_l @ Vector((lx, ly, lz))))
            lgrid.append(row)
        for j in range(nv_l - 1):
            for i in range(nu_l - 1):
                bm_b.faces.new((lgrid[j][i], lgrid[j][i + 1], lgrid[j + 1][i + 1], lgrid[j + 1][i]))

    bmesh.ops.recalc_face_normals(bm_b, faces=bm_b.faces)
    bmesh_d = bpy.data.meshes.new("BasilLeaves_Mesh")
    bm_b.to_mesh(bmesh_d)
    bm_b.free()
    bmesh_d.polygons.foreach_set("use_smooth", [True] * len(bmesh_d.polygons))
    basil_obj = bpy.data.objects.new("Hero_BasilLeaves", bmesh_d)
    bpy.context.collection.objects.link(basil_obj)
    basil_obj.location = BOWL_CENTER.copy()
    basil_obj.data.materials.append(create_basil_material())
    solid = basil_obj.modifiers.new("Solidify", 'SOLIDIFY')
    solid.thickness = 0.0007

    # 4. ~280 GRATED PARMIGIANO-REGGIANO FLAKES DUSTED OVER THE MOUND!
    bm_p = bmesh.new()
    for _ in range(280):
        r = abs(rng.gauss(0.0, 0.036))
        if r > 0.085:
            continue
        a = rng.uniform(0.0, 2.0 * math.pi)
        px, py = r * math.cos(a), r * math.sin(a)
        pz = 0.0695 - 0.026 * ((r / 0.086) ** 1.8) + rng.uniform(-0.0015, 0.0025)
        ret = bmesh.ops.create_icosphere(bm_p, subdivisions=1, radius=rng.uniform(0.0010, 0.0024))
        rm = Euler((rng.uniform(0, 6.28), rng.uniform(0, 6.28), rng.uniform(0, 6.28))).to_matrix()
        sx, sy, sz = rng.uniform(0.6, 1.5), rng.uniform(0.5, 1.3), rng.uniform(0.25, 0.55)
        for v in ret["verts"]:
            v.co = rm @ Vector((v.co.x * sx, v.co.y * sy, v.co.z * sz)) + Vector((px, py, pz))
    pmesh = bpy.data.meshes.new("ParmesanFlakes_Mesh")
    bm_p.to_mesh(pmesh)
    bm_p.free()
    parm_obj = bpy.data.objects.new("Hero_Parmesan", pmesh)
    bpy.context.collection.objects.link(parm_obj)
    parm_obj.location = BOWL_CENTER.copy()
    parm_obj.data.materials.append(create_parmesan_material())

    return {
        "bed": bed,
        "sauce": sauce_obj,
        "basil": basil_obj,
        "parmesan": parm_obj,
    }


def build_hero_fork(name="Hero_Fork"):
    """
    Build a gleaming, ergonomically contoured 4-tine stainless steel dinner fork!
    Local coordinate convention (CRITICAL for clean twirling & physics!):
      Origin (0, 0, 0) = center of the 4 tines (where the coiled spaghetti nest sits!)
      -Z = toward tine tips (z = -0.022m)
      +Z = up along neck & ergonomic handle (z = +0.022m to +0.185m -> total length ~20.7cm!)
      +X / -X = across the width of the 4 tines (~21mm wide)
      -Y = concave inner face of fork bowl (facing upward when scooping!)
    """
    bm = bmesh.new()

    # 1. HANDLE & NECK (z from +0.024 up to +0.185)
    handle_stations = [
        # (z, y_curve, half_w, half_thick)
        (0.024,  0.0005, 0.0105, 0.0014),  # tine shoulder base
        (0.036,  0.0032, 0.0062, 0.0016),  # tapered neck
        (0.055,  0.0040, 0.0036, 0.0018),  # slim waist
        (0.085,  0.0020, 0.0048, 0.0020),  # mid handle
        (0.125, -0.0010, 0.0072, 0.0022),  # palm swell
        (0.165, -0.0035, 0.0086, 0.0021),  # wide ergonomic end
        (0.182, -0.0042, 0.0068, 0.0017),  # rounded tail
        (0.186, -0.0044, 0.0028, 0.0010),  # tip
    ]
    segs = 14
    rings = []
    for z, yc, hw, ht in handle_stations:
        ring = []
        for i in range(segs):
            a = 2.0 * math.pi * i / segs
            ca, sa = math.cos(a), math.sin(a)
            # Rounded rectangular cross section
            rx = math.copysign(abs(ca) ** 0.72, ca) * hw
            ry = math.copysign(abs(sa) ** 0.78, sa) * ht
            ring.append(bm.verts.new((rx, yc + ry, z)))
        rings.append(ring)
    for k in range(len(rings) - 1):
        for i in range(segs):
            ni = (i + 1) % segs
            bm.faces.new((rings[k][i], rings[k][ni], rings[k + 1][ni], rings[k + 1][i]))
    # Cap handle end
    c_top = bm.verts.new((0.0, -0.0044, 0.188))
    for i in range(segs):
        ni = (i + 1) % segs
        bm.faces.new((rings[-1][i], rings[-1][ni], c_top))

    # 2. CURVED FORK SHOULDER BRIDGE (connects neck z=+0.024 down to tine roots z=+0.015)
    sh_rings = []
    for z, yc, hw, ht in [(0.024, 0.0005, 0.0105, 0.0014), (0.015, -0.0012, 0.0112, 0.0013)]:
        ring = []
        for i in range(segs):
            a = 2.0 * math.pi * i / segs
            ca, sa = math.cos(a), math.sin(a)
            rx = math.copysign(abs(ca) ** 0.72, ca) * hw
            ry = math.copysign(abs(sa) ** 0.78, sa) * ht
            # Subtle concave curve across width of shoulder
            cup = 0.0018 * ((rx / 0.011) ** 2)
            ring.append(bm.verts.new((rx, yc + ry - cup, z)))
        sh_rings.append(ring)
    for i in range(segs):
        ni = (i + 1) % segs
        bm.faces.new((sh_rings[1][i], sh_rings[1][ni], sh_rings[0][ni], sh_rings[0][i]))
    # Close front shoulder face cleanly
    c_sh = bm.verts.new((0.0, -0.0012, 0.0145))
    for i in range(segs):
        ni = (i + 1) % segs
        bm.faces.new((sh_rings[1][ni], sh_rings[1][i], c_sh))

    # 3. FOUR SLEEK TAPERED CURVED TINES (z from +0.016 down to -0.024 -> 40mm long!)
    tine_xs = [-0.0090, -0.0030, 0.0030, 0.0090]
    tine_z = [0.017, 0.006, -0.005, -0.015, -0.022, -0.025]
    t_segs = 10
    for tx in tine_xs:
        t_rings = []
        cup_x = 0.0018 * ((tx / 0.011) ** 2)
        for k, tz in enumerate(tine_z):
            u = k / (len(tine_z) - 1)  # 0 root -> 1 tip
            # Gentle graceful forward-scooping curve toward tips (-Y)
            ty = -0.0010 - cup_x - 0.0038 * (u ** 1.8)
            hw = 0.00135 * (1.0 - 0.65 * (u ** 1.3))
            ht = 0.00115 * (1.0 - 0.65 * (u ** 1.3))
            ring = []
            for j in range(t_segs):
                a = 2.0 * math.pi * j / t_segs
                ring.append(bm.verts.new((tx + hw * math.cos(a), ty + ht * math.sin(a), tz)))
            t_rings.append(ring)
        for k in range(len(t_rings) - 1):
            for j in range(t_segs):
                nj = (j + 1) % t_segs
                bm.faces.new((t_rings[k][nj], t_rings[k][j], t_rings[k + 1][j], t_rings[k + 1][nj]))
        tip_v = bm.verts.new((tx, -0.0050 - cup_x, -0.0265))
        for j in range(t_segs):
            nj = (j + 1) % t_segs
            bm.faces.new((t_rings[-1][nj], t_rings[-1][j], tip_v))

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new(name + "_Mesh")
    bm.to_mesh(mesh)
    bm.free()
    mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))

    fork = bpy.data.objects.new(name, mesh)
    bpy.context.collection.objects.link(fork)
    fork.data.materials.append(create_stainless_fork_material())
    sub = fork.modifiers.new("Subsurf", 'SUBSURF')
    sub.levels = 1
    sub.render_levels = 1
    return fork


def build_table_and_props():
    """
    Build the dining table with draped woven Italian linen tablecloth,
    red wine glass with refractive Chianti, flickering amber votive candle,
    bread plate + crusty ciabatta slices, grated parmesan side bowl, and folded linen napkin!
    """
    objs = {}

    # 1. TABLE & DRAPED NATURAL IVORY LINEN TABLECLOTH (subtle terracotta Italian weave stripe!)
    bm_t = bmesh.new()
    # Tabletop plane + soft rounded overhanging apron skirt
    w, d = 0.68, 0.50
    nx, ny = 24, 20
    xs = np.linspace(-w, w, nx)
    ys = np.linspace(-d, d, ny)
    tgrid = [[bm_t.verts.new((float(x), float(y), TABLE_Z - 0.001 + 0.0012 * math.sin(9 * x) * math.cos(8 * y)))
              for x in xs] for y in ys]
    for j in range(ny - 1):
        for i in range(nx - 1):
            bm_t.faces.new((tgrid[j][i], tgrid[j][i + 1], tgrid[j + 1][i + 1], tgrid[j + 1][i]))

    # Skirt draping down sides
    border = (
        [tgrid[0][i] for i in range(nx)]
        + [tgrid[j][-1] for j in range(1, ny)]
        + [tgrid[-1][i] for i in range(nx - 2, -1, -1)]
        + [tgrid[j][0] for j in range(ny - 2, 0, -1)]
    )
    prev_b = border
    for drop_z, flare in [(TABLE_Z - 0.03, 1.015), (TABLE_Z - 0.14, 1.035), (TABLE_Z - 0.32, 1.06)]:
        curr_b = []
        for idx, v in enumerate(border):
            pleat = 0.008 * math.sin(idx * 0.85)
            curr_b.append(bm_t.verts.new((v.co.x * flare + pleat, v.co.y * flare, drop_z)))
        L = len(prev_b)
        for idx in range(L):
            nidx = (idx + 1) % L
            bm_t.faces.new((prev_b[idx], prev_b[nidx], curr_b[nidx], curr_b[idx]))
        prev_b = curr_b

    bmesh.ops.recalc_face_normals(bm_t, faces=bm_t.faces)
    tmesh = bpy.data.meshes.new("Tablecloth_Mesh")
    bm_t.to_mesh(tmesh)
    bm_t.free()
    tmesh.polygons.foreach_set("use_smooth", [True] * len(tmesh.polygons))
    cloth = bpy.data.objects.new("Trattoria_Tablecloth", tmesh)
    bpy.context.collection.objects.link(cloth)

    # Woven warm cream linen tablecloth material with subtle classic crimson-terracotta edge stripe!
    cmat = bpy.data.materials.new("Mat_Tablecloth")
    cmat.use_nodes = True
    nt = cmat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    bsdf.inputs["Roughness"].default_value = 0.88
    bsdf.inputs["Sheen Weight"].default_value = 0.35
    nt.links.new(bsdf.outputs["BSDF"], out.inputs["Surface"])

    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Object"], sep.inputs["Vector"])

    wu = nt.nodes.new("ShaderNodeTexWave"); wu.bands_direction = 'X'; wu.inputs["Scale"].default_value = 180.0
    nt.links.new(tc.outputs["Object"], wu.inputs["Vector"])
    wv = nt.nodes.new("ShaderNodeTexWave"); wv.bands_direction = 'Y'; wv.inputs["Scale"].default_value = 180.0
    nt.links.new(tc.outputs["Object"], wv.inputs["Vector"])
    wsum = nt.nodes.new("ShaderNodeMath"); wsum.operation = 'ADD'
    nt.links.new(wu.outputs["Fac"], wsum.inputs[0]); nt.links.new(wv.outputs["Fac"], wsum.inputs[1])

    # Subtle woven stripe along x = +/-0.34m
    abs_x = nt.nodes.new("ShaderNodeMath"); abs_x.operation = 'ABSOLUTE'
    nt.links.new(sep.outputs["X"], abs_x.inputs[0])
    dist_st = nt.nodes.new("ShaderNodeMath"); dist_st.operation = 'SUBTRACT'; dist_st.inputs[1].default_value = 0.34
    nt.links.new(abs_x.outputs["Value"], dist_st.inputs[0])
    ad_st = nt.nodes.new("ShaderNodeMath"); ad_st.operation = 'ABSOLUTE'
    nt.links.new(dist_st.outputs["Value"], ad_st.inputs[0])
    st_mask = nt.nodes.new("ShaderNodeMapRange")
    st_mask.inputs["From Min"].default_value = 0.012
    st_mask.inputs["From Max"].default_value = 0.016
    st_mask.inputs["To Min"].default_value = 1.0
    st_mask.inputs["To Max"].default_value = 0.0
    nt.links.new(ad_st.outputs["Value"], st_mask.inputs["Value"])

    base_c = nt.nodes.new("ShaderNodeMix"); base_c.data_type = 'RGBA'
    base_c.inputs["A"].default_value = srgb_to_lin(0.84, 0.78, 0.69)  # warm antique ivory linen
    base_c.inputs["B"].default_value = srgb_to_lin(0.54, 0.14, 0.11)  # classic trattoria crimson stripe
    nt.links.new(st_mask.outputs["Result"], base_c.inputs["Factor"])
    nt.links.new(base_c.outputs["Result"], bsdf.inputs["Base Color"])

    bump = nt.nodes.new("ShaderNodeBump"); bump.inputs["Strength"].default_value = 0.25; bump.inputs["Distance"].default_value = 0.001
    nt.links.new(wsum.outputs["Value"], bump.inputs["Height"])
    nt.links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    cloth.data.materials.append(cmat)
    objs["tablecloth"] = cloth

    # 2. STEMMED CRYSTAL WINE GLASS + DEEP RUBY CHIANTI WINE at (+0.23, -0.05, TABLE_Z)
    wine_pos = Vector((0.235, -0.055, TABLE_Z))
    def build_lathe(name, prof, loc, mat, segs=40):
        bm = bmesh.new()
        rings = []
        for r, lz in prof:
            if r < 1e-5:
                rings.append([bm.verts.new((0, 0, lz))])
            else:
                rings.append([bm.verts.new((r * math.cos(2 * math.pi * i / segs),
                                            r * math.sin(2 * math.pi * i / segs), lz)) for i in range(segs)])
        for k in range(len(rings) - 1):
            r0, r1 = rings[k], rings[k + 1]
            if len(r0) == 1:
                for i in range(segs): bm.faces.new((r0[0], r1[(i + 1) % segs], r1[i]))
            elif len(r1) == 1:
                for i in range(segs): bm.faces.new((r0[i], r0[(i + 1) % segs], r1[0]))
            else:
                for i in range(segs):
                    ni = (i + 1) % segs
                    bm.faces.new((r0[i], r0[ni], r1[ni], r1[i]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        m = bpy.data.meshes.new(name + "_Mesh")
        bm.to_mesh(m); bm.free()
        m.polygons.foreach_set("use_smooth", [True] * len(m.polygons))
        o = bpy.data.objects.new(name, m)
        bpy.context.collection.objects.link(o)
        o.location = loc
        o.data.materials.append(mat)
        return o

    # Fast architectural crystal glass (Transparent + Fresnel Glossy: crystal sparkling, ZERO caustic fireflies!)
    glass_mat = bpy.data.materials.new("Mat_CrystalGlass")
    glass_mat.use_nodes = True
    gnt = glass_mat.node_tree; gnt.nodes.clear()
    gout = gnt.nodes.new("ShaderNodeOutputMaterial")
    gmix = gnt.nodes.new("ShaderNodeMixShader")
    gtr = gnt.nodes.new("ShaderNodeBsdfTransparent")
    gtr.inputs["Color"].default_value = (0.96, 0.97, 0.99, 1.0)
    ggl = gnt.nodes.new("ShaderNodeBsdfGlossy")
    ggl.inputs["Roughness"].default_value = 0.02
    glw = gnt.nodes.new("ShaderNodeLayerWeight"); glw.inputs["Blend"].default_value = 0.14
    gnt.links.new(glw.outputs["Fresnel"], gmix.inputs["Fac"])
    gnt.links.new(gtr.outputs["BSDF"], gmix.inputs[1])
    gnt.links.new(ggl.outputs["BSDF"], gmix.inputs[2])
    gnt.links.new(gmix.outputs["Shader"], gout.inputs["Surface"])

    # Deep rich glossy ruby Chianti wine (ZERO caustic noise!)
    wine_mat = bpy.data.materials.new("Mat_RedWine")
    wine_mat.use_nodes = True
    wb = wine_mat.node_tree.nodes.get("Principled BSDF")
    wb.inputs["Base Color"].default_value = srgb_to_lin(0.16, 0.006, 0.012)
    wb.inputs["Roughness"].default_value = 0.03
    wb.inputs["Coat Weight"].default_value = 1.0
    wb.inputs["Coat Roughness"].default_value = 0.015

    glass_prof = [
        (0.000, 0.000), (0.036, 0.000), (0.036, 0.003), (0.012, 0.008),
        (0.0045, 0.015), (0.0042, 0.092), (0.008, 0.098), (0.034, 0.112),
        (0.042, 0.138), (0.041, 0.165), (0.034, 0.198), (0.033, 0.199),
        (0.032, 0.197), (0.0385, 0.164), (0.0395, 0.138), (0.031, 0.114),
        (0.008, 0.102), (0.000, 0.100),
    ]
    wine_prof = [
        (0.000, 0.102), (0.012, 0.105), (0.030, 0.115), (0.0382, 0.138),
        (0.0385, 0.148), (0.036, 0.147), (0.000, 0.146),
    ]
    objs["wine_glass"] = build_lathe("Prop_WineGlass", glass_prof, wine_pos, glass_mat)
    objs["wine_glass"].visible_shadow = False
    objs["red_wine"] = build_lathe("Prop_RedWine", wine_prof, wine_pos, wine_mat)

    # 3. FLICKERING AMBER GLASS VOTIVE CANDLE at (-0.285, -0.065, TABLE_Z)
    candle_pos = Vector((-0.285, -0.065, TABLE_Z))
    # Clean glowing translucent amber votive (no trapped-light caustic noise!)
    amber_glass = bpy.data.materials.new("Mat_AmberVotive")
    amber_glass.use_nodes = True
    ant = amber_glass.node_tree; ant.nodes.clear()
    aout = ant.nodes.new("ShaderNodeOutputMaterial")
    amix = ant.nodes.new("ShaderNodeMixShader")
    atr = ant.nodes.new("ShaderNodeBsdfTransparent")
    atr.inputs["Color"].default_value = srgb_to_lin(0.95, 0.54, 0.16)
    agl = ant.nodes.new("ShaderNodeBsdfGlossy")
    agl.inputs["Color"].default_value = srgb_to_lin(1.0, 0.72, 0.34)
    agl.inputs["Roughness"].default_value = 0.14
    alw = ant.nodes.new("ShaderNodeLayerWeight"); alw.inputs["Blend"].default_value = 0.28
    ant.links.new(alw.outputs["Fresnel"], amix.inputs["Fac"])
    ant.links.new(atr.outputs["BSDF"], amix.inputs[1])
    ant.links.new(agl.outputs["BSDF"], amix.inputs[2])
    ant.links.new(amix.outputs["Shader"], aout.inputs["Surface"])

    votive_prof = [
        (0.000, 0.000), (0.028, 0.000), (0.033, 0.064), (0.031, 0.066),
        (0.029, 0.064), (0.025, 0.006), (0.000, 0.006),
    ]
    objs["votive"] = build_lathe("Prop_VotiveGlass", votive_prof, candle_pos, amber_glass, segs=24)
    objs["votive"].visible_shadow = False

    wax_mat = bpy.data.materials.new("Mat_CandleWax")
    wax_mat.use_nodes = True
    wxb = wax_mat.node_tree.nodes.get("Principled BSDF")
    wxb.inputs["Base Color"].default_value = srgb_to_lin(0.96, 0.88, 0.72)
    wxb.inputs["Subsurface Weight"].default_value = 0.0
    wxb.inputs["Roughness"].default_value = 0.35
    objs["wax"] = build_lathe("Prop_CandleWax", [(0, 0.006), (0.025, 0.006), (0.026, 0.044), (0.012, 0.041), (0, 0.040)],
                              candle_pos, wax_mat, segs=24)

    # Glowing teardrop candle flame!
    flame_mat = bpy.data.materials.new("Mat_CandleFlame")
    flame_mat.use_nodes = True
    fnt = flame_mat.node_tree
    fnt.nodes.clear()
    fout = fnt.nodes.new("ShaderNodeOutputMaterial")
    fem = fnt.nodes.new("ShaderNodeEmission")
    fem.inputs["Color"].default_value = (1.0, 0.56, 0.14, 1.0)
    fem.inputs["Strength"].default_value = 38.0
    fnt.links.new(fem.outputs["Emission"], fout.inputs["Surface"])

    flame_prof = [
        (0.000, 0.042), (0.0042, 0.047), (0.0046, 0.054),
        (0.0028, 0.064), (0.0008, 0.072), (0.000, 0.075),
    ]
    objs["flame"] = build_lathe("Prop_CandleFlame", flame_prof, candle_pos, flame_mat, segs=16)

    # Practical warm flickering Point Light inside candle flame!
    cl_data = bpy.data.lights.new("Light_Candle", 'POINT')
    cl_data.energy = 6.5
    cl_data.color = (1.0, 0.50, 0.14)
    cl_data.shadow_soft_size = 0.028
    cl_obj = bpy.data.objects.new("Light_Candle", cl_data)
    bpy.context.collection.objects.link(cl_obj)
    cl_obj.location = candle_pos + Vector((0, 0, 0.068))
    objs["candle_light"] = cl_obj

    # 4. SMALL PARMESAN SIDE BOWL & FOLDED LINEN NAPKIN (right side background of table)
    pbowl_pos = Vector((0.29, 0.17, TABLE_Z))
    p_prof = [(0, 0), (0.032, 0), (0.046, 0.020), (0.048, 0.036), (0.044, 0.036), (0.041, 0.020), (0.024, 0.007), (0, 0.006)]
    objs["parm_bowl"] = build_lathe("Prop_ParmBowl", p_prof, pbowl_pos, create_ceramic_bowl_material(), segs=32)
    objs["parm_mound"] = build_lathe("Prop_ParmMound", [(0, 0.008), (0.040, 0.022), (0.030, 0.034), (0, 0.044)],
                                     pbowl_pos, create_parmesan_material(), segs=24)

    # Folded crisp linen napkin resting to Will's left-front
    bm_n = bmesh.new()
    bmesh.ops.create_cube(bm_n, size=1.0)
    for v in bm_n.verts:
        v.co.x *= 0.11; v.co.y *= 0.18; v.co.z *= 0.009
    bmesh.ops.bevel(bm_n, geom=bm_n.edges[:], offset=0.003, segments=3, affect='EDGES')
    nmesh = bpy.data.meshes.new("Napkin_Mesh")
    bm_n.to_mesh(nmesh); bm_n.free()
    nmesh.polygons.foreach_set("use_smooth", [True] * len(nmesh.polygons))
    nap = bpy.data.objects.new("Prop_Napkin", nmesh)
    bpy.context.collection.objects.link(nap)
    nap.location = Vector((-0.26, 0.15, TABLE_Z + 0.0045))
    nap.rotation_euler = (0, 0, math.radians(14))
    nap.data.materials.append(cmat)
    objs["napkin"] = nap

    return objs


def build_trattoria_room_and_lighting():
    """
    Build the cozy, cinematic, deeply atmospheric Italian trattoria interior behind Will:
      - Tufted dark oxblood-leather dining booth seat & backrest right behind him
      - Rustic warm terracotta plaster & aged wood wainscoting back wall
      - Wooden wine rack shelf with 16 dark-green refractive Chianti bottles (gorgeous bokeh!)
      - Warm glowing vintage Edison pendant lamps & fairy-bulb garland creating cinema bokeh orbs!
      - 4-point cinema trattoria lighting rig (Warm overhead pendant key, dancing candlelight,
        warm golden-amber rim lighting Will's hairline/ears/steam, cool twilight window fill!)
    """
    objs = {}

    # 1. TUFTED OXBLOOD-LEATHER BOOTH BACKREST behind Will (y = +0.58, height 1.06m so Edison bokeh orbs sparkle above!)
    bm_b = bmesh.new()
    nx_b, nz_b = 32, 16
    xs = np.linspace(-0.85, 0.85, nx_b)
    zs = np.linspace(0.45, 1.07, nz_b)
    bgrid = []
    for z in zs:
        row = []
        for x in xs:
            rib = 0.016 * abs(math.sin(x * math.pi / 0.13))
            top_roll = 0.04 * max(0.0, (z - 0.96) / 0.11) ** 2
            y = 0.59 - rib + top_roll
            row.append(bm_b.verts.new((float(x), float(y), float(z))))
        bgrid.append(row)
    for j in range(nz_b - 1):
        for i in range(nx_b - 1):
            bm_b.faces.new((bgrid[j][i], bgrid[j][i + 1], bgrid[j + 1][i + 1], bgrid[j + 1][i]))
    bmesh.ops.recalc_face_normals(bm_b, faces=bm_b.faces)
    bmesh_d = bpy.data.meshes.new("BoothBack_Mesh")
    bm_b.to_mesh(bmesh_d); bm_b.free()
    bmesh_d.polygons.foreach_set("use_smooth", [True] * len(bmesh_d.polygons))
    booth = bpy.data.objects.new("Trattoria_Booth", bmesh_d)
    bpy.context.collection.objects.link(booth)

    leather = bpy.data.materials.new("Mat_BoothLeather")
    leather.use_nodes = True
    lb = leather.node_tree.nodes.get("Principled BSDF")
    lb.inputs["Base Color"].default_value = srgb_to_lin(0.16, 0.035, 0.030)  # deep rich oxblood burgundy
    lb.inputs["Roughness"].default_value = 0.42
    lb.inputs["Coat Weight"].default_value = 0.18
    lb.inputs["Coat Roughness"].default_value = 0.35
    booth.data.materials.append(leather)
    objs["booth"] = booth

    # 2. RUSTIC WARM TERRACOTTA PLASTER BACK WALL + DARK WALNUT WOOD PANELING (y = +2.05)
    bm_w = bmesh.new()
    bmesh.ops.create_grid(bm_w, x_segments=4, y_segments=4, size=3.2)
    for v in bm_w.verts:
        v.co = Vector((v.co.x, 2.05, v.co.y + 1.45))
    wmesh = bpy.data.meshes.new("BackWall_Mesh")
    bm_w.to_mesh(wmesh); bm_w.free()
    wall = bpy.data.objects.new("Trattoria_BackWall", wmesh)
    bpy.context.collection.objects.link(wall)

    wmat = bpy.data.materials.new("Mat_TrattoriaWall")
    wmat.use_nodes = True
    nt = wmat.node_tree
    bsdf = nt.nodes.get("Principled BSDF")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    wn = nt.nodes.new("ShaderNodeTexNoise"); wn.inputs["Scale"].default_value = 3.5; wn.inputs["Detail"].default_value = 8.0
    nt.links.new(tc.outputs["Object"], wn.inputs["Vector"])
    wr = nt.nodes.new("ShaderNodeValToRGB")
    wr.color_ramp.elements[0].color = srgb_to_lin(0.14, 0.075, 0.048)
    wr.color_ramp.elements[1].color = srgb_to_lin(0.28, 0.145, 0.085)
    nt.links.new(wn.outputs["Fac"], wr.inputs["Fac"])
    nt.links.new(wr.outputs["Color"], bsdf.inputs["Base Color"])
    bsdf.inputs["Roughness"].default_value = 0.88
    wall.data.materials.append(wmat)
    objs["wall"] = wall

    # Dark walnut wooden shelf & 16 vintage wine bottles along the back wall (lush warm bokeh!)
    wood_mat = bpy.data.materials.new("Mat_DarkWood")
    wood_mat.use_nodes = True
    wd = wood_mat.node_tree.nodes.get("Principled BSDF")
    wd.inputs["Base Color"].default_value = srgb_to_lin(0.11, 0.055, 0.030)
    wd.inputs["Roughness"].default_value = 0.55

    for sz in (1.12, 1.54):
        bm_sh = bmesh.new()
        bmesh.ops.create_cube(bm_sh, size=1.0)
        for v in bm_sh.verts:
            v.co.x *= 3.4; v.co.y *= 0.24; v.co.z *= 0.04
            v.co += Vector((0.0, 1.92, sz))
        sm = bpy.data.meshes.new(f"Shelf_{sz}_Mesh")
        bm_sh.to_mesh(sm); bm_sh.free()
        sh_o = bpy.data.objects.new(f"Trattoria_Shelf_{sz}", sm)
        bpy.context.collection.objects.link(sh_o)
        sh_o.data.materials.append(wood_mat)

    # Fast glossy dark-emerald Italian wine bottles (looks identical in bokeh, 5x faster than transmission!)
    bottle_mat = bpy.data.materials.new("Mat_WineBottleGlass")
    bottle_mat.use_nodes = True
    bb = bottle_mat.node_tree.nodes.get("Principled BSDF")
    bb.inputs["Base Color"].default_value = srgb_to_lin(0.03, 0.09, 0.03)
    bb.inputs["Roughness"].default_value = 0.06
    bb.inputs["Coat Weight"].default_value = 0.95
    bb.inputs["Coat Roughness"].default_value = 0.04

    rng = random.Random(77)
    for row_z in (1.14, 1.56):
        for k in range(-6, 7):
            if rng.random() < 0.25:
                continue
            bx = k * 0.20 + rng.uniform(-0.04, 0.04)
            by = 1.90 + rng.uniform(-0.04, 0.04)
            bh = rng.uniform(0.28, 0.32)
            bm_bt = bmesh.new()
            bmesh.ops.create_cone(bm_bt, cap_ends=True, segments=16, radius1=0.038, radius2=0.036, depth=bh * 0.65)
            for v in bm_bt.verts:
                v.co.z += bh * 0.325
            ret = bmesh.ops.create_cone(bm_bt, cap_ends=True, segments=14, radius1=0.015, radius2=0.013, depth=bh * 0.38)
            for v in ret["verts"]:
                v.co.z += bh * 0.80
            btm = bpy.data.meshes.new(f"Bottle_{row_z}_{k}_Mesh")
            bm_bt.to_mesh(btm); bm_bt.free()
            btm.polygons.foreach_set("use_smooth", [True] * len(btm.polygons))
            bto = bpy.data.objects.new(f"Trattoria_Bottle_{row_z}_{k}", btm)
            bpy.context.collection.objects.link(bto)
            bto.location = Vector((bx, by, row_z))
            bto.data.materials.append(bottle_mat)

    # 3. WARM GLOWING EDISON BOKEH BULBS & PENDANT LAMPS IN BACKGROUND!
    # Out of focus in 65mm-85mm f/2.0 DOF, these create DREAMY golden-amber Italian cinema bokeh!!
    bulb_mat = bpy.data.materials.new("Mat_EdisonBokeh")
    bulb_mat.use_nodes = True
    bnt = bulb_mat.node_tree; bnt.nodes.clear()
    bout = bnt.nodes.new("ShaderNodeOutputMaterial")
    bem = bnt.nodes.new("ShaderNodeEmission")
    bem.inputs["Color"].default_value = (1.0, 0.62, 0.18, 1.0)
    bem.inputs["Strength"].default_value = 18.0
    bnt.links.new(bem.outputs["Emission"], bout.inputs["Surface"])

    # Warm Edison bulbs & cozy distant trattoria sconces shining clearly ABOVE booth backrest!
    bokeh_positions = [
        (-0.92, 1.82, 1.34, 0.032),
        (-0.62, 1.84, 1.22, 0.028),
        (-0.42, 1.86, 1.40, 0.024),
        (-0.34, 1.86, 1.14, 0.022),
        ( 0.34, 1.86, 1.36, 0.024),
        ( 0.52, 1.84, 1.20, 0.028),
        ( 0.78, 1.82, 1.32, 0.026),
        ( 0.96, 1.80, 1.14, 0.030),
        (-0.74, 1.65, 1.12, 0.020),
        ( 0.66, 1.65, 1.12, 0.022),
    ]
    for idx, (lx, ly, lz, lr) in enumerate(bokeh_positions):
        bm_l = bmesh.new()
        bmesh.ops.create_uvsphere(bm_l, u_segments=14, v_segments=10, radius=lr)
        lm = bpy.data.meshes.new(f"BokehBulb_{idx}_Mesh")
        bm_l.to_mesh(lm); bm_l.free()
        lo = bpy.data.objects.new(f"BokehBulb_{idx}", lm)
        bpy.context.collection.objects.link(lo)
        lo.location = Vector((lx, ly, lz))
        lo.data.materials.append(bulb_mat)

    # 4. CINEMATIC CANDLELIT TRATTORIA LIGHTING RIG (Rich moody filmic balance!)
    world = bpy.data.worlds.new("TrattoriaWorld")
    bpy.context.scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    bg.inputs["Color"].default_value = (0.014, 0.010, 0.009, 1.0)
    bg.inputs["Strength"].default_value = 0.08

    def add_area(name, loc, tgt, energy, size, col, spread_deg=100.0):
        ld = bpy.data.lights.new(name, 'AREA')
        ld.energy = energy; ld.size = size; ld.color = col
        ld.spread = math.radians(spread_deg)
        lo = bpy.data.objects.new(name, ld)
        bpy.context.collection.objects.link(lo)
        lo.location = Vector(loc)
        lo.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
        return lo

    # Warm overhead trattoria pendant Key (sculpts Will's face with rich shadow modeling!)
    objs["light_key"] = add_area("Light_PendantKey", (-0.48, -0.62, 1.68), (0.0, 0.22, 1.10),
                                 energy=24.0, size=0.48, col=(1.0, 0.83, 0.60), spread_deg=78.0)
    # Appetizing overhead food accent (makes marinara & silver fork sparkle without blowing out tablecloth!)
    objs["light_food"] = add_area("Light_FoodSparkle", (0.14, -0.32, 1.42), (0.0, 0.02, 0.80),
                                  energy=6.5, size=0.22, col=(1.0, 0.88, 0.72), spread_deg=55.0)
    # Moody cool twilight window fill from camera-left (rich warm-vs-cool cinema contrast!)
    objs["light_fill"] = add_area("Light_WindowFill", (1.15, -0.65, 1.25), (0.0, 0.25, 1.12),
                                  energy=6.0, size=1.05, col=(0.62, 0.78, 1.0), spread_deg=110.0)
    # Warm golden trattoria Rim lights (carves out fade hairline, ears, shoulders & backlit steam!)
    objs["light_rim_L"] = add_area("Light_RimL", (0.62, 1.05, 1.60), (0.0, 0.26, 1.14),
                                   energy=22.0, size=0.40, col=(1.0, 0.72, 0.36), spread_deg=85.0)
    objs["light_rim_R"] = add_area("Light_RimR", (-0.68, 1.00, 1.50), (0.0, 0.26, 1.12),
                                   energy=12.0, size=0.38, col=(1.0, 0.78, 0.48), spread_deg=85.0)
    # Subtle warm sconce glow on back wall/wine bottles
    objs["light_wall"] = add_area("Light_WallWash", (0.0, 1.25, 1.90), (0.0, 2.02, 1.28),
                                  energy=9.5, size=0.80, col=(1.0, 0.68, 0.32), spread_deg=105.0)

    return objs


def build_rising_steam(frame_end=576):
    """
    Create 4 delicate, animated, curling translucent wisps of warm steam rising lazily
    above the hot pasta mound (subtle procedural noise opacity, catches golden backlight!).
    """
    steam_mat = bpy.data.materials.new("Mat_SteamWisp")
    steam_mat.use_nodes = True
    nt = steam_mat.node_tree
    nt.nodes.clear()

    out = nt.nodes.new("ShaderNodeOutputMaterial")
    mix = nt.nodes.new("ShaderNodeMixShader")
    transp = nt.nodes.new("ShaderNodeBsdfTransparent")
    # Ultra-fast lightweight soft glowing steam (Emission + Transparent = ZERO diffuse/specular ray bouncing!)
    bsdf = nt.nodes.new("ShaderNodeEmission")
    bsdf.inputs["Color"].default_value = (1.0, 0.94, 0.85, 1.0)
    bsdf.inputs["Strength"].default_value = 0.42

    tc = nt.nodes.new("ShaderNodeTexCoord")
    mapping = nt.nodes.new("ShaderNodeMapping")
    nt.links.new(tc.outputs["UV"], mapping.inputs["Vector"])

    # Animate mapping Y downward so steam flows smoothly UPWARD over time!
    mapping.inputs["Location"].default_value = (0.0, 0.0, 0.0)
    mapping.inputs["Location"].keyframe_insert(data_path="default_value", frame=1)
    mapping.inputs["Location"].default_value = (0.0, -3.6, 0.0)
    mapping.inputs["Location"].keyframe_insert(data_path="default_value", frame=frame_end)

    noise = nt.nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = 4.2
    noise.inputs["Detail"].default_value = 2.0
    noise.inputs["Roughness"].default_value = 0.55
    nt.links.new(mapping.outputs["Vector"], noise.inputs["Vector"])

    # Soft UV radial/vertical fade mask so edges NEVER show hard ribbon borders!
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["UV"], sep.inputs["Vector"])
    # Horizontal fade: sin(pi * u)^2 -> 0 at edges, 1 in center
    u_pi = nt.nodes.new("ShaderNodeMath"); u_pi.operation = 'MULTIPLY'; u_pi.inputs[1].default_value = math.pi
    nt.links.new(sep.outputs["X"], u_pi.inputs[0])
    u_sin = nt.nodes.new("ShaderNodeMath"); u_sin.operation = 'SINE'
    nt.links.new(u_pi.outputs["Value"], u_sin.inputs[0])
    u_sq = nt.nodes.new("ShaderNodeMath"); u_sq.operation = 'MULTIPLY'
    nt.links.new(u_sin.outputs["Value"], u_sq.inputs[0]); nt.links.new(u_sin.outputs["Value"], u_sq.inputs[1])

    # Vertical fade: soft fade in at bottom (v=0..0.2) and fade out at top (v=0.45..1.0)
    v_pi = nt.nodes.new("ShaderNodeMath"); v_pi.operation = 'MULTIPLY'; v_pi.inputs[1].default_value = math.pi
    nt.links.new(sep.outputs["Y"], v_pi.inputs[0])
    v_sin = nt.nodes.new("ShaderNodeMath"); v_sin.operation = 'SINE'
    nt.links.new(v_pi.outputs["Value"], v_sin.inputs[0])

    env = nt.nodes.new("ShaderNodeMath"); env.operation = 'MULTIPLY'
    nt.links.new(u_sq.outputs["Value"], env.inputs[0]); nt.links.new(v_sin.outputs["Value"], env.inputs[1])

    # Threshold soft wisps from noise
    n_ramp = nt.nodes.new("ShaderNodeMapRange")
    n_ramp.inputs["From Min"].default_value = 0.44
    n_ramp.inputs["From Max"].default_value = 0.78
    n_ramp.inputs["To Min"].default_value = 0.0
    n_ramp.inputs["To Max"].default_value = 0.14  # super delicate wispy cinema steam!
    nt.links.new(noise.outputs["Fac"], n_ramp.inputs["Value"])

    alpha = nt.nodes.new("ShaderNodeMath"); alpha.operation = 'MULTIPLY'
    nt.links.new(env.outputs["Value"], alpha.inputs[0]); nt.links.new(n_ramp.outputs["Result"], alpha.inputs[1])

    nt.links.new(alpha.outputs["Value"], mix.inputs["Fac"])
    nt.links.new(transp.outputs["BSDF"], mix.inputs[1])
    nt.links.new(bsdf.outputs["Emission"], mix.inputs[2])
    nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])

    # Create 3 gently curved intersecting translucent steam sheets above the pasta!
    steam_objs = []
    for idx, (ang_deg, ox, oy, h) in enumerate([(0, 0.0, 0.0, 0.24), (58, 0.015, -0.01, 0.22), (-52, -0.018, 0.012, 0.20)]):
        bm = bmesh.new()
        nu, nv = 8, 12
        grid = []
        for j in range(nv):
            v = j / (nv - 1)
            row = []
            for i in range(nu):
                u = i / (nu - 1)
                lx = (u - 0.5) * 0.14
                ly = 0.012 * math.sin(v * 5.0 + idx) + 0.008 * math.cos(u * 4.0)
                lz = v * h
                row.append(bm.verts.new((lx, ly, lz)))
            grid.append(row)
        uv_layer = bm.loops.layers.uv.new("UVMap")
        for j in range(nv - 1):
            for i in range(nu - 1):
                f = bm.faces.new((grid[j][i], grid[j][i + 1], grid[j + 1][i + 1], grid[j + 1][i]))
                uvs = [(i / (nu - 1), j / (nv - 1)), ((i + 1) / (nu - 1), j / (nv - 1)),
                       ((i + 1) / (nu - 1), (j + 1) / (nv - 1)), (i / (nu - 1), (j + 1) / (nv - 1))]
                for loop, uv in zip(f.loops, uvs):
                    loop[uv_layer].uv = uv
        m = bpy.data.meshes.new(f"Steam_{idx}_Mesh")
        bm.to_mesh(m); bm.free()
        m.polygons.foreach_set("use_smooth", [True] * len(m.polygons))
        so = bpy.data.objects.new(f"SteamWisp_{idx}", m)
        bpy.context.collection.objects.link(so)
        so.location = BOWL_CENTER + Vector((ox, oy, 0.058))
        so.rotation_euler = (0, 0, math.radians(ang_deg))
        so.data.materials.append(steam_mat)
        # Never cast shadows onto pasta or Will's face!
        so.visible_shadow = False
        steam_objs.append(so)

    return steam_objs


def build_complete_trattoria(frame_end=576):
    bowl = build_hero_pasta_bowl()
    pasta_bed = build_static_pasta_bed()
    fork = build_hero_fork("Hero_Fork")
    table_props = build_table_and_props()
    room = build_trattoria_room_and_lighting()
    steam = build_rising_steam(frame_end=frame_end)
    return {
        "bowl": bowl,
        "pasta_bed": pasta_bed,
        "fork": fork,
        "table_props": table_props,
        "room": room,
        "steam": steam,
    }
