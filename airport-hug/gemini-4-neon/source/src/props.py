"""Hero storytelling props:
1. Arthur's Kraft-Paper Wrapped Bouquet of Sunlit Golden & Ivory Blooms with Jute Twine
2. Maya's Scuffed Deep-Teal Hardshell Rolling Suitcase (4 spinner wheels, telescoping handle, LHR baggage tag)
3. Maya's Small Cognac Leather Crossbody Travel Satchel.
"""
import math
import numpy as np
import bpy
import bmesh
from mathutils import Vector, Matrix, Euler
from materials import make_kraft_paper_mat, make_suitcase_mat, make_simple_pbr


def _smooth(mesh):
    mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))
    mesh.update()


def build_flower_bouquet(collection):
    """Sculpted kraft-paper wrapped bouquet of warm golden-yellow & ivory blooms with eucalyptus stems & twine."""
    root = bpy.data.objects.new("Prop_Bouquet", None)
    collection.objects.link(root)

    mat_kraft = make_kraft_paper_mat()
    mat_twine = make_simple_pbr("Mat_Twine", (0.48, 0.36, 0.22), roughness=0.88, noise_bump=0.14)
    mat_stem = make_simple_pbr("Mat_Stem", (0.10, 0.24, 0.11), roughness=0.58)
    mat_petal_gold = make_simple_pbr("Mat_PetalGold", (0.96, 0.72, 0.12), roughness=0.45)
    mat_petal_cream = make_simple_pbr("Mat_PetalCream", (0.97, 0.92, 0.80), roughness=0.42)
    mat_center = make_simple_pbr("Mat_FlowerCenter", (0.28, 0.14, 0.04), roughness=0.72)

    # 1. Conical crinkled kraft-paper wrap (origin at grip waist Z = 0, stems down to -0.14, blooms at +0.16..+0.26)
    bm = bmesh.new()
    uv_l = bm.loops.layers.uv.new("UVMap")
    n_r, n_v = 28, 16
    rings = []
    for j in range(n_v):
        t = j / (n_v - 1)  # 0 bottom stem wrap -> 1 flared upper paper collar
        z = -0.14 + t * 0.36
        # Pinched narrow around grip waist (t ~ 0.35), flaring wide gracefully around flowers at top!
        waist_pinch = 1.0 - 0.38 * math.exp(-((t - 0.36) / 0.18) ** 2)
        rad = (0.036 + 0.115 * (t ** 1.35)) * waist_pinch
        ring = []
        for i in range(n_r):
            a = 2.0 * math.pi * i / n_r
            # Organic paper pleats & high back paper cuff!
            pleat = 1.0 + 0.09 * math.sin(7.0 * a + 2.0 * t) * t
            back_cuff = 0.055 * (t ** 2) * max(0.0, -math.sin(a))
            px = rad * pleat * math.cos(a)
            py = rad * pleat * math.sin(a)
            ring.append(bm.verts.new((px, py, z + back_cuff)))
        rings.append(ring)
    for j in range(n_v - 1):
        for i in range(n_r):
            i2 = (i + 1) % n_r
            f = bm.faces.new((rings[j][i], rings[j][i2], rings[j + 1][i2], rings[j + 1][i]))
            for lp in f.loops:
                lp[uv_l].uv = (i / n_r * 2.0, j / n_v)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    m_wrap = bpy.data.meshes.new("Bouquet_Wrap_M")
    bm.to_mesh(m_wrap)
    bm.free()
    _smooth(m_wrap)
    o_wrap = bpy.data.objects.new("Bouquet_Wrap", m_wrap)
    collection.objects.link(o_wrap)
    o_wrap.data.materials.append(mat_kraft)
    o_wrap.parent = root
    sol = o_wrap.modifiers.new("Solidify", "SOLIDIFY")
    sol.thickness = 0.0022

    # 2. Twisted jute twine wrap around grip waist
    bm_t = bmesh.new()
    for tz in (-0.012, -0.004, 0.004, 0.012):
        pts = [Vector((0.039 * math.cos(2 * math.pi * k / 24), 0.039 * math.sin(2 * math.pi * k / 24), tz)) for k in range(24)]
        for k in range(24):
            p0, p1 = pts[k], pts[(k + 1) % 24]
            mid = 0.5 * (p0 + p1)
            d = (p1 - p0)
            rot = d.to_track_quat('Z', 'Y').to_matrix().to_4x4()
            bmesh.ops.create_cone(bm_t, cap_ends=False, segments=6, radius1=0.0028, radius2=0.0028,
                                  depth=d.length * 1.1, matrix=Matrix.Translation(mid) @ rot)
    m_tw = bpy.data.meshes.new("Bouquet_Twine_M")
    bm_t.to_mesh(m_tw)
    bm_t.free()
    _smooth(m_tw)
    o_tw = bpy.data.objects.new("Bouquet_Twine", m_tw)
    collection.objects.link(o_tw)
    o_tw.data.materials.append(mat_twine)
    o_tw.parent = root

    # 3. Sculpted Multi-Petal Blooms (9 golden-yellow & ivory warm blooms + green stems/leaves!)
    rng = np.random.default_rng(19)
    bm_st = bmesh.new()
    bm_pg = bmesh.new()
    bm_pc = bmesh.new()
    bm_ct = bmesh.new()

    bloom_coords = [
        (0.0, 0.0, 0.255, True),
        (0.055, 0.032, 0.235, False),
        (-0.058, 0.025, 0.238, True),
        (0.022, -0.058, 0.245, False),
        (-0.032, -0.052, 0.242, True),
        (0.072, -0.022, 0.215, True),
        (-0.074, -0.018, 0.218, False),
        (0.018, 0.068, 0.215, True),
        (-0.028, 0.062, 0.212, False),
    ]

    for bx, by, bz, is_gold in bloom_coords:
        p_top = Vector((bx, by, bz))
        p_bot = Vector((bx * 0.22, by * 0.22, -0.15))
        d = p_top - p_bot
        rot_s = d.to_track_quat('Z', 'Y').to_matrix().to_4x4()
        bmesh.ops.create_cone(bm_st, cap_ends=True, segments=6, radius1=0.0032, radius2=0.0028,
                              depth=d.length, matrix=Matrix.Translation(0.5 * (p_top + p_bot)) @ rot_s)

        # Flower center dome
        bmesh.ops.create_uvsphere(bm_ct, u_segments=10, v_segments=6, radius=0.011,
                                  matrix=Matrix.Translation(p_top) @ rot_s)

        # 2 layered rings of curved petals (10 outer, 7 inner)
        bm_target = bm_pg if is_gold else bm_pc
        for layer, (n_pet, p_len, tilt_deg) in enumerate([(10, 0.036, 56), (7, 0.024, 34)]):
            for k in range(n_pet):
                ang = (2.0 * math.pi * k / n_pet) + layer * 0.35 + rng.uniform(-0.1, 0.1)
                m_pet = (Matrix.Translation(p_top) @ rot_s
                         @ Matrix.Rotation(ang, 4, 'Z')
                         @ Matrix.Rotation(math.radians(tilt_deg), 4, 'X')
                         @ Matrix.Translation((0, p_len * 0.55, 0))
                         @ Matrix.Diagonal((p_len * 0.36, p_len * 0.62, 0.0035, 1.0)))
                bmesh.ops.create_uvsphere(bm_target, u_segments=8, v_segments=6, radius=1.0, matrix=m_pet)

    # Foliage leaves peeking around edges
    for k in range(10):
        ang = 2.0 * math.pi * k / 10.0 + 0.25
        lx, ly = 0.088 * math.cos(ang), 0.088 * math.sin(ang)
        m_lf = (Matrix.Translation((lx, ly, 0.215))
                @ Matrix.Rotation(ang, 4, 'Z')
                @ Matrix.Rotation(math.radians(48), 4, 'Y')
                @ Matrix.Diagonal((0.032, 0.014, 0.0025, 1.0)))
        bmesh.ops.create_uvsphere(bm_st, u_segments=8, v_segments=5, radius=1.0, matrix=m_lf)

    for nm, bmx, mt in [
        ("Bouquet_Stems", bm_st, mat_stem),
        ("Bouquet_GoldPetals", bm_pg, mat_petal_gold),
        ("Bouquet_CreamPetals", bm_pc, mat_petal_cream),
        ("Bouquet_Centers", bm_ct, mat_center),
    ]:
        me = bpy.data.meshes.new(nm + "_M")
        bmx.to_mesh(me)
        bmx.free()
        _smooth(me)
        ob = bpy.data.objects.new(nm, me)
        collection.objects.link(ob)
        ob.data.materials.append(mt)
        ob.parent = root

    return root


def build_rolling_suitcase(collection):
    """Scuffed vintage deep-teal hardshell carry-on rolling suitcase with 4 spinner wheels,
    extended aluminum telescoping pull-handle (top grip at Z = 0.93m), and airline baggage tag!"""
    root = bpy.data.objects.new("Prop_Suitcase", None)
    collection.objects.link(root)

    mat_shell = make_suitcase_mat()
    mat_dark = make_simple_pbr("Mat_CaseTrim", (0.04, 0.045, 0.05), roughness=0.45)
    mat_metal = make_simple_pbr("Mat_CaseAlum", (0.68, 0.70, 0.74), roughness=0.22, metallic=0.92)
    mat_tag = make_simple_pbr("Mat_BaggageTag", (0.94, 0.93, 0.90), roughness=0.55)

    # Main rounded ribbed hardshell body (centered at X=0, Y=0, bottom at Z=0.075, top at Z=0.585)
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=(0.35, 0.22, 0.51), verts=bm.verts)
    bmesh.ops.bevel(bm, geom=list(bm.edges), offset=0.042, segments=4, affect='EDGES', clamp_overlap=True)
    # Add horizontal grip grooves cleanly via UV
    uv_l = bm.loops.layers.uv.new("UVMap")
    for f in bm.faces:
        for lp in f.loops:
            c = lp.vert.co
            lp[uv_l].uv = (c.x * 2.0 + 0.5, c.z * 1.6 + 0.5)
    m_body = bpy.data.meshes.new("Suitcase_Body_M")
    bm.to_mesh(m_body)
    bm.free()
    _smooth(m_body)
    o_body = bpy.data.objects.new("Suitcase_Body", m_body)
    collection.objects.link(o_body)
    o_body.location = (0, 0, 0.33)
    o_body.data.materials.append(mat_shell)
    o_body.parent = root

    # Decorative molded horizontal shell ribs (front & back faces)
    for rz in (0.19, 0.28, 0.37, 0.46):
        bm_r = bmesh.new()
        bmesh.ops.create_cube(bm_r, size=1.0)
        bmesh.ops.scale(bm_r, vec=(0.27, 0.228, 0.016), verts=bm_r.verts)
        bmesh.ops.bevel(bm_r, geom=list(bm_r.edges), offset=0.005, segments=2, affect='EDGES', clamp_overlap=True)
        mr = bpy.data.meshes.new(f"CaseRib_{rz}_M")
        bm_r.to_mesh(mr)
        bm_r.free()
        _smooth(mr)
        orib = bpy.data.objects.new(f"CaseRib_{rz}", mr)
        collection.objects.link(orib)
        orib.location = (0, 0, rz)
        orib.data.materials.append(mat_shell)
        orib.parent = root

    # Dark rubber center zipper frame track
    bm_z = bmesh.new()
    bmesh.ops.create_cube(bm_z, size=1.0)
    bmesh.ops.scale(bm_z, vec=(0.356, 0.022, 0.516), verts=bm_z.verts)
    bmesh.ops.bevel(bm_z, geom=list(bm_z.edges), offset=0.04, segments=3, affect='EDGES', clamp_overlap=True)
    mz = bpy.data.meshes.new("CaseZip_M")
    bm_z.to_mesh(mz)
    bm_z.free()
    _smooth(mz)
    oz = bpy.data.objects.new("CaseZip", mz)
    collection.objects.link(oz)
    oz.location = (0, 0, 0.33)
    oz.data.materials.append(mat_dark)
    oz.parent = root

    # 4 Spinner wheels resting cleanly on Z = 0.0!
    for sx in (-0.125, 0.125):
        for sy in (-0.072, 0.072):
            bm_w = bmesh.new()
            bmesh.ops.create_cone(bm_w, cap_ends=True, segments=16, radius1=0.028, radius2=0.028, depth=0.024,
                                  matrix=Matrix.Rotation(math.radians(90), 4, 'Y'))
            mw = bpy.data.meshes.new(f"Wheel_{sx}_{sy}_M")
            bm_w.to_mesh(mw)
            bm_w.free()
            _smooth(mw)
            ow = bpy.data.objects.new(f"Wheel_{sx}_{sy}", mw)
            collection.objects.link(ow)
            ow.location = (sx, sy, 0.028)
            ow.data.materials.append(mat_dark)
            ow.parent = root
            # Caster housing bracket
            bm_b = bmesh.new()
            bmesh.ops.create_cone(bm_b, cap_ends=True, segments=10, radius1=0.016, radius2=0.022, depth=0.045)
            mb = bpy.data.meshes.new(f"Caster_{sx}_{sy}_M")
            bm_b.to_mesh(mb)
            bm_b.free()
            ob = bpy.data.objects.new(f"Caster_{sx}_{sy}", mb)
            collection.objects.link(ob)
            ob.location = (sx, sy, 0.062)
            ob.data.materials.append(mat_dark)
            ob.parent = root

    # Extended telescoping twin aluminum pull-rods + ergonomic top grip handle (at Z = 0.92m!)
    for sx in (-0.072, 0.072):
        bm_t = bmesh.new()
        bmesh.ops.create_cone(bm_t, cap_ends=True, segments=12, radius1=0.008, radius2=0.008, depth=0.36)
        mt = bpy.data.meshes.new(f"HandleRod_{sx}_M")
        bm_t.to_mesh(mt)
        bm_t.free()
        _smooth(mt)
        ot = bpy.data.objects.new(f"HandleRod_{sx}", mt)
        collection.objects.link(ot)
        ot.location = (sx, -0.055, 0.74)
        ot.data.materials.append(mat_metal)
        ot.parent = root

    bm_g = bmesh.new()
    bmesh.ops.create_cube(bm_g, size=1.0)
    bmesh.ops.scale(bm_g, vec=(0.175, 0.028, 0.028), verts=bm_g.verts)
    bmesh.ops.bevel(bm_g, geom=list(bm_g.edges), offset=0.010, segments=3, affect='EDGES', clamp_overlap=True)
    mg = bpy.data.meshes.new("HandleGrip_M")
    bm_g.to_mesh(mg)
    bm_g.free()
    _smooth(mg)
    og = bpy.data.objects.new("HandleGrip", mg)
    collection.objects.link(og)
    og.location = (0, -0.055, 0.92)
    og.data.materials.append(mat_dark)
    og.parent = root

    # Crisp folded white paper airline baggage tag looped on top handle!
    bm_tg = bmesh.new()
    bmesh.ops.create_cube(bm_tg, size=1.0)
    bmesh.ops.scale(bm_tg, vec=(0.042, 0.004, 0.115), verts=bm_tg.verts)
    mtg = bpy.data.meshes.new("BaggageTag_M")
    bm_tg.to_mesh(mtg)
    bm_tg.free()
    otg = bpy.data.objects.new("BaggageTag", mtg)
    collection.objects.link(otg)
    otg.location = (0.11, 0.0, 0.56)
    otg.rotation_euler = (0, math.radians(16), math.radians(24))
    otg.data.materials.append(mat_tag)
    otg.parent = root

    return root
