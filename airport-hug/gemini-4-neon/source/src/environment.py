"""International Airport Arrivals Hall (rainy blue-hour winter evening):
- Polished terrazzo floor with expansion seams & specular reflections
- Floor-to-ceiling steel & rainy glass curtain wall looking onto twilight tarmac & bokeh apron lights
- Slatted warm timber/metal architectural ceiling with linear tungsten light troughs & recessed cans
- Animated automatic frosted sliding glass Arrivals doors + Customs/Baggage vestibule
- Illuminated overhead 'Arrivals' wayfinding signage & glowing FIDS flight board ('BA 283 ARRIVED')
- Stainless steel & tempered glass crowd barrier railing
- Airport beam benches, luggage trolley, planter boxes, coffee kiosk glow
- Stylized background waiting greeters & distant passing travelers (animated subtly!).
"""
import math
import numpy as np
import bpy
import bmesh
from mathutils import Vector, Matrix, Euler
from config import WORLD, BEAT, TOTAL_FRAMES
from materials import (
    make_terrazzo_mat, make_rain_glass_mat, make_emissive_tex_mat, make_simple_pbr
)


def _add_box(col, name, center, size, mat, rot_z=0.0, bevel=0.0):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    bmesh.ops.scale(bm, vec=size, verts=bm.verts)
    if bevel > 0.0:
        bmesh.ops.bevel(bm, geom=list(bm.edges), offset=bevel, segments=2, affect='EDGES', clamp_overlap=True)
    # Clean box UV projection
    uv_l = bm.loops.layers.uv.new("UVMap")
    for f in bm.faces:
        n = f.normal
        for lp in f.loops:
            c = lp.vert.co
            if abs(n.z) > 0.6:
                lp[uv_l].uv = (c.x / max(0.2, size[0]) + 0.5, c.y / max(0.2, size[1]) + 0.5)
            elif abs(n.y) > 0.6:
                lp[uv_l].uv = (c.x / max(0.2, size[0]) + 0.5, c.z / max(0.2, size[2]) + 0.5)
            else:
                lp[uv_l].uv = (c.y / max(0.2, size[1]) + 0.5, c.z / max(0.2, size[2]) + 0.5)
    mesh = bpy.data.meshes.new(name + "_M")
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    col.objects.link(obj)
    obj.location = center
    obj.rotation_euler = (0, 0, rot_z)
    if mat:
        obj.data.materials.append(mat)
    return obj


def _add_cyl(col, name, center, radius, depth, mat, segs=24, rot=(0, 0, 0)):
    bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=segs,
                          radius1=radius, radius2=radius, depth=depth)
    mesh = bpy.data.meshes.new(name + "_M")
    bm.to_mesh(mesh)
    bm.free()
    mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))
    obj = bpy.data.objects.new(name, mesh)
    col.objects.link(obj)
    obj.location = center
    obj.rotation_euler = rot
    if mat:
        obj.data.materials.append(mat)
    return obj


def _add_uv_plane(col, name, center, width, height, mat, rot_euler=(math.radians(90), 0, 0)):
    """Flat quad with exact [0..1] UV coordinates facing -Y when rot_euler=(90°,0,0)."""
    bm = bmesh.new()
    hw, hh = width * 0.5, height * 0.5
    v0 = bm.verts.new((-hw, -hh, 0))
    v1 = bm.verts.new(( hw, -hh, 0))
    v2 = bm.verts.new(( hw,  hh, 0))
    v3 = bm.verts.new((-hw,  hh, 0))
    f = bm.faces.new((v0, v1, v2, v3))
    uv_l = bm.loops.layers.uv.new("UVMap")
    for lp, uv in zip(f.loops, [(0, 0), (1, 0), (1, 1), (0, 1)]):
        lp[uv_l].uv = uv
    mesh = bpy.data.meshes.new(name + "_M")
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    col.objects.link(obj)
    obj.location = center
    obj.rotation_euler = rot_euler
    obj.data.materials.append(mat)
    return obj


def _build_bg_person(col, name, pos, rot_z, height, coat_color, hair_color, skin_color,
                     holding_phone=False, has_bag=False, walk_path=None):
    """Clean stylized background traveler / greeter silhouette (soft sculpted proportions, zero uncanny detail)."""
    mat_c = make_simple_pbr(f"Mat_BG_{name}_Coat", coat_color, roughness=0.82, noise_bump=0.05)
    mat_p = make_simple_pbr(f"Mat_BG_{name}_Pant", (0.07, 0.075, 0.085), roughness=0.78)
    mat_s = make_simple_pbr(f"Mat_BG_{name}_Skin", skin_color, roughness=0.50)
    mat_h = make_simple_pbr(f"Mat_BG_{name}_Hair", hair_color, roughness=0.45)

    root = bpy.data.objects.new(f"BG_{name}", None)
    col.objects.link(root)
    root.location = Vector(pos)
    root.rotation_euler = (0, 0, rot_z)
    sc = height / 1.72

    def part(p_obj, loc, scale=(1, 1, 1), rot=(0, 0, 0), mat=None):
        p_obj.parent = root
        p_obj.location = Vector(loc) * sc
        p_obj.scale = Vector(scale) * sc
        p_obj.rotation_euler = rot
        if mat:
            p_obj.data.materials.append(mat)

    def make_sphere(nm):
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=16, v_segments=12, radius=1.0)
        m = bpy.data.meshes.new(nm)
        bm.to_mesh(m)
        bm.free()
        m.polygons.foreach_set("use_smooth", [True] * len(m.polygons))
        o = bpy.data.objects.new(nm, m)
        col.objects.link(o)
        return o

    def make_cone(nm, r1, r2, h):
        bm = bmesh.new()
        bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=16, radius1=r1, radius2=r2, depth=h)
        m = bpy.data.meshes.new(nm)
        bm.to_mesh(m)
        bm.free()
        m.polygons.foreach_set("use_smooth", [True] * len(m.polygons))
        o = bpy.data.objects.new(nm, m)
        col.objects.link(o)
        return o

    # Coat body (tapered rounded capsule torso — zero blocky shoulder corners!)
    part(make_cone(f"{name}_Torso", 0.21, 0.165, 0.68), (0, 0, 1.02), mat=mat_c)
    part(make_sphere(f"{name}_ShDome",), (0, 0, 1.35), (0.20, 0.12, 0.10), mat=mat_c)
    # Scarf/collar & real neck connecting head seamlessly to torso!
    part(make_sphere(f"{name}_Scarf"), (0, 0, 1.43), (0.095, 0.095, 0.048), mat=mat_p)
    part(make_cone(f"{name}_Neck", 0.052, 0.046, 0.12), (0, -0.005, 1.48), mat=mat_s)
    # Legs
    for sx in (-1, 1):
        part(make_cone(f"{name}_Leg{sx}", 0.058, 0.072, 0.74), (sx * 0.092, 0, 0.37), mat=mat_p)
        # Rounded shoulder cap + smooth arm
        part(make_sphere(f"{name}_ArmCap{sx}"), (sx * 0.185, 0.0, 1.34), (0.062, 0.062, 0.065), mat=mat_c)
        if holding_phone and sx > 0:
            part(make_cone(f"{name}_Arm{sx}", 0.044, 0.052, 0.42), (sx * 0.20, 0.13, 1.15), rot=(math.radians(-50), 0, 0), mat=mat_c)
        else:
            part(make_cone(f"{name}_Arm{sx}", 0.044, 0.054, 0.54), (sx * 0.20, 0.01, 1.08), rot=(0, math.radians(-sx * 6), 0), mat=mat_c)
    # Head & Hair cap
    part(make_sphere(f"{name}_Head"), (0, 0.01, 1.58), (0.084, 0.096, 0.106), mat=mat_s)
    part(make_sphere(f"{name}_Hair"), (0, -0.010, 1.615), (0.092, 0.102, 0.094), mat=mat_h)

    if has_bag:
        mat_bag = make_simple_pbr(f"Mat_BG_{name}_Bag", (0.14, 0.10, 0.08), roughness=0.4)
        b_obj = _add_box(col, f"{name}_Suitcase", (0.36 * sc, 0.0, 0.28 * sc), (0.20 * sc, 0.36 * sc, 0.54 * sc), mat_bag, bevel=0.02)
        b_obj.parent = root

    # Subtle life motion (gentle waiting sway or slow background walk!)
    if walk_path is not None:
        (f0, p0), (f1, p1) = walk_path
        root.location = Vector(p0)
        root.keyframe_insert(data_path="location", frame=f0)
        root.location = Vector(p1)
        root.keyframe_insert(data_path="location", frame=f1)
        # Gentle vertical walk bob
        for fr in range(f0, f1 + 1, 14):
            t = (fr - f0) / max(1, f1 - f0)
            p_cur = Vector(p0).lerp(Vector(p1), t)
            p_cur.z += 0.018 * abs(math.sin(t * math.pi * 16.0))
            root.location = p_cur
            root.keyframe_insert(data_path="location", frame=fr)
    else:
        # Subtle weight-shift & slight head glance over timeline
        base_p = Vector(pos)
        for fr in range(1, TOTAL_FRAMES + 1, 60):
            phase = fr * 0.018 + pos[0] * 1.7
            root.location = base_p + Vector((0.025 * math.sin(phase), 0.0, 0.0))
            root.rotation_euler = (0, 0, rot_z + 0.08 * math.sin(phase * 0.7))
            root.keyframe_insert(data_path="location", frame=fr)
            root.keyframe_insert(data_path="rotation_euler", frame=fr)
    return root


def build_airport_environment(scene):
    """Build the entire International Airport Arrivals Hall & animated sliding doors."""
    col = bpy.data.collections.new("Airport_Environment")
    scene.collection.children.link(col)

    door_y = WORLD["door_y"]          # 7.4
    bar_y = WORLD["barrier_y"]        # 1.85
    left_x = WORLD["curtain_wall_x"]  # -6.8
    right_x = WORLD["right_wall_x"]   # +8.5
    ceil_z = WORLD["ceiling_z"]       # 5.4

    # Materials
    mat_floor = make_terrazzo_mat()
    mat_rain_glass = make_rain_glass_mat()
    mat_steel_dark = make_simple_pbr("Mat_SteelDark", (0.06, 0.068, 0.082), roughness=0.34, metallic=0.82)
    mat_steel_brush = make_simple_pbr("Mat_SteelBrush", (0.58, 0.60, 0.63), roughness=0.26, metallic=0.92)
    mat_wall_warm = make_simple_pbr("Mat_WallWarm", (0.24, 0.23, 0.22), roughness=0.58, noise_bump=0.05)
    mat_wood_slat = make_simple_pbr("Mat_CeilingWood", (0.24, 0.15, 0.09), roughness=0.50, noise_bump=0.06)
    mat_ceil_dark = make_simple_pbr("Mat_CeilPlenum", (0.04, 0.045, 0.055), roughness=0.75)
    mat_glass_clear = make_simple_pbr("Mat_GlassClear", (0.86, 0.93, 0.96), roughness=0.04, transmission=0.90, ior=1.50)
    mat_glass_frost = make_simple_pbr("Mat_GlassFrost", (0.76, 0.80, 0.84), roughness=0.32, transmission=0.72, ior=1.48)
    mat_light_warm = make_simple_pbr("Mat_LightTrough", (1.0, 0.84, 0.60), roughness=0.2,
                                     emission=(1.0, 0.80, 0.52), emission_strength=6.5)
    mat_light_vest = make_simple_pbr("Mat_VestibuleLight", (1.0, 0.90, 0.72), roughness=0.2,
                                     emission=(1.0, 0.88, 0.68), emission_strength=6.0)
    mat_leather = make_simple_pbr("Mat_BenchLeather", (0.06, 0.062, 0.07), roughness=0.38, coat=0.25, noise_bump=0.04)
    mat_fids = make_emissive_tex_mat("Mat_FIDS", "fids_arrivals.png", strength=1.8, roughness=0.14)
    mat_sign_arr = make_emissive_tex_mat("Mat_SignArrivals", "sign_arrivals.png", strength=1.9, roughness=0.22)
    mat_sign_bag = make_emissive_tex_mat("Mat_SignBaggage", "sign_baggage.png", strength=1.7, roughness=0.22)
    mat_tarmac = make_simple_pbr("Mat_WetTarmac", (0.025, 0.032, 0.048), roughness=0.16, coat=0.65, noise_bump=0.08)

    # 1. Polished Terrazzo Concourse Floor (from Y=-12 to Y=+16, X=-7 to +9)
    _add_uv_plane(col, "Floor_Terrazzo", (0.8, 2.0, 0.0), 17.5, 30.0, mat_floor, rot_euler=(0, 0, 0))

    # 2. Architectural Ceiling + Warm Acoustic Wood Baffles + Linear Warm Light Troughs
    _add_box(col, "Ceiling_Plenum", (0.8, 2.0, ceil_z + 0.25), (17.5, 30.0, 0.2), mat_ceil_dark)
    # Slatted acoustic timber ceiling ribs running along X across concourse
    for idx, y_slat in enumerate(np.arange(-8.0, 14.0, 0.55)):
        _add_box(col, f"Ceil_Slat_{idx}", (0.8, float(y_slat), ceil_z - 0.05), (15.0, 0.10, 0.16), mat_wood_slat)
    # 3 long recessed architectural linear warm light troughs running along Y (creates awesome leading reflections on floor!)
    for idx, x_lt in enumerate((-3.2, 0.5, 4.4)):
        _add_box(col, f"Light_Trough_Housing_{idx}", (x_lt, 1.2, ceil_z - 0.14), (0.36, 20.0, 0.08), mat_steel_dark)
        _add_box(col, f"Light_Trough_Emit_{idx}", (x_lt, 1.2, ceil_z - 0.19), (0.24, 19.6, 0.03), mat_light_warm)

    # 3. Giant Floor-to-Ceiling Rainy Twilight Glass Curtain Wall (Left side, X = -6.8)
    _add_uv_plane(col, "CurtainWall_Glass", (left_x, 2.0, ceil_z * 0.5), 28.0, ceil_z,
                  mat_rain_glass, rot_euler=(math.radians(90), 0, math.radians(-90)))
    # Dark steel mullions & horizontal transoms
    for idx, ym in enumerate(np.arange(-10.0, 16.0, 2.4)):
        _add_box(col, f"Mullion_V_{idx}", (left_x + 0.06, float(ym), ceil_z * 0.5), (0.14, 0.10, ceil_z), mat_steel_dark)
    for idx, zm in enumerate((0.12, 1.05, 2.85, 4.35, ceil_z - 0.08)):
        _add_box(col, f"Transom_H_{idx}", (left_x + 0.05, 2.0, zm), (0.12, 28.0, 0.09), mat_steel_dark)

    # 4. Exterior Rainy Twilight Tarmac, Distant Terminal Wing & Glowing Bokeh Apron Lights (X < -7.5)
    _add_box(col, "Exterior_Tarmac", (-26.0, 4.0, -0.05), (38.0, 52.0, 0.1), mat_tarmac)
    # Distant opposing airport concourse / pier silhouette
    mat_ext_bldg = make_simple_pbr("Mat_ExtBldg", (0.03, 0.04, 0.065), roughness=0.6)
    _add_box(col, "Distant_Terminal", (-34.0, 8.0, 4.2), (6.0, 44.0, 8.4), mat_ext_bldg)
    mat_win_warm = make_simple_pbr("Mat_ExtWinWarm", (1.0, 0.68, 0.30), emission=(1.0, 0.66, 0.26), emission_strength=1.45)
    mat_bokeh_amber = make_simple_pbr("Mat_BokehAmber", (1.0, 0.65, 0.15), emission=(1.0, 0.62, 0.12), emission_strength=22.0)
    mat_bokeh_red = make_simple_pbr("Mat_BokehRed", (1.0, 0.14, 0.08), emission=(1.0, 0.12, 0.06), emission_strength=24.0)
    mat_bokeh_blue = make_simple_pbr("Mat_BokehBlue", (0.22, 0.55, 1.0), emission=(0.20, 0.52, 1.0), emission_strength=18.0)

    for i, wy in enumerate(np.arange(-8.0, 24.0, 3.6)):
        _add_box(col, f"Dist_Win_{i}", (-30.9, float(wy), 3.6), (0.15, 2.5, 1.8), mat_win_warm)
    # Runway / taxiway bokeh light orbs at varied depths!
    rng = np.random.default_rng(42)
    for i in range(28):
        lx = -11.0 - rng.uniform(0.5, 22.0)
        ly = rng.uniform(-6.0, 22.0)
        lz = rng.choice([0.35, 0.45, 2.8, 4.2, 5.1])
        m_orb = [mat_bokeh_amber, mat_bokeh_amber, mat_bokeh_blue, mat_bokeh_red][i % 4]
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=10, v_segments=8, radius=0.14 if lz > 1.0 else 0.09)
        me = bpy.data.meshes.new(f"ApronLight_{i}_M")
        bm.to_mesh(me)
        bm.free()
        lo = bpy.data.objects.new(f"ApronLight_{i}", me)
        col.objects.link(lo)
        lo.location = (lx, ly, lz)
        lo.data.materials.append(m_orb)

    # 5. Right Interior Wall, Structural Brushed Steel Columns & Warm Cafe/Shop Niche
    _add_box(col, "Right_Wall", (right_x, 2.0, ceil_z * 0.5), (0.3, 30.0, ceil_z), mat_wall_warm)
    _add_box(col, "Back_Wall_BehindCam", (0.8, -11.5, ceil_z * 0.5), (17.5, 0.3, ceil_z), mat_wall_warm)
    # Warm glowing airport coffee/newsstand portal recessed on far right wall (creates warm background bokeh!)
    mat_cafe = make_simple_pbr("Mat_CafeGlow", (1.0, 0.80, 0.52), emission=(1.0, 0.78, 0.46), emission_strength=3.6)
    _add_box(col, "Cafe_Backlit", (right_x - 0.22, -1.2, 2.1), (0.1, 4.6, 2.8), mat_cafe)
    _add_box(col, "Cafe_Counter", (right_x - 0.85, -1.2, 0.55), (0.9, 4.8, 1.1), mat_wood_slat)

    # Brushed steel structural columns lining concourse
    for idx, (cx, cy) in enumerate([(-5.2, -3.5), (-5.2, 2.2), (-5.2, 7.4),
                                    (5.6, -3.5), (5.6, 2.2), (5.6, 7.4)]):
        _add_cyl(col, f"Column_{idx}", (cx, cy, ceil_z * 0.5), 0.24, ceil_z, mat_steel_brush, segs=32)
        _add_cyl(col, f"Col_Base_{idx}", (cx, cy, 0.08), 0.28, 0.16, mat_steel_dark, segs=32)

    # 6. ARRIVALS PARTITION WALL + ANIMATED FROSTED SLIDING GLASS DOORS (Y = 7.4m)
    # Fixed side glass partition walls left (X=-6.8..-1.5) and right (X=+1.5..+8.5)
    _add_box(col, "Part_Wall_L", (-4.15, door_y, ceil_z * 0.5), (5.3, 0.10, ceil_z), mat_glass_frost)
    _add_box(col, "Part_Wall_R", (5.0, door_y, ceil_z * 0.5), (7.0, 0.10, ceil_z), mat_glass_frost)
    # Transom header above sliding door opening (X=-1.5..+1.5, Z=2.75..5.4)
    _add_box(col, "Door_Header_Box", (0.0, door_y, 2.88), (3.4, 0.26, 0.26), mat_steel_dark)
    _add_box(col, "Door_Upper_Glass", (0.0, door_y, 4.20), (3.2, 0.08, 2.40), mat_glass_clear)
    # Vertical steel door portal jambs
    for sx in (-1.55, 1.55):
        _add_box(col, f"Door_Jamb_{sx}", (sx, door_y, ceil_z * 0.5), (0.14, 0.18, ceil_z), mat_steel_dark)

    # TWO ANIMATED SLIDING GLASS DOORS (Left & Right panels)
    def make_sliding_door(name, closed_x, open_x):
        root = bpy.data.objects.new(name, None)
        col.objects.link(root)
        root.location = (closed_x, door_y - 0.05, 0.0)
        # Main clear glass panel
        g = _add_box(col, name + "_Glass", (0, 0, 1.37), (1.46, 0.03, 2.68), mat_glass_clear)
        g.parent = root
        # Authentic frosted privacy stripe band across midsection!
        fr = _add_box(col, name + "_FrostBand", (0, -0.018, 1.25), (1.40, 0.008, 0.95), mat_glass_frost)
        fr.parent = root
        # Aluminum frame rails
        for ox in (-0.72, 0.72):
            r = _add_box(col, name + f"_Rail{ox}", (ox, 0, 1.37), (0.06, 0.06, 2.72), mat_steel_brush)
            r.parent = root
        top_r = _add_box(col, name + "_TopRail", (0, 0, 2.71), (1.48, 0.06, 0.08), mat_steel_brush)
        top_r.parent = root
        bot_r = _add_box(col, name + "_BotRail", (0, 0, 0.05), (1.48, 0.06, 0.10), mat_steel_brush)
        bot_r.parent = root

        # Animate smooth pneumatic slide open between door_open_start (56) and door_open_end (104)!
        # Stay open through Maya's exit and gently slide partly closed way later or stay open for passengers!
        root.location = (closed_x, door_y - 0.05, 0.0)
        root.keyframe_insert(data_path="location", frame=1)
        root.keyframe_insert(data_path="location", frame=BEAT["door_open_start"])
        root.location = (open_x, door_y - 0.05, 0.0)
        root.keyframe_insert(data_path="location", frame=BEAT["door_open_end"])
        root.keyframe_insert(data_path="location", frame=520)
        # Slowly close halfway then open again for distant passenger in Shot 9
        root.location = (closed_x * 0.4 + open_x * 0.6, door_y - 0.05, 0.0)
        root.keyframe_insert(data_path="location", frame=640)
        root.location = (open_x, door_y - 0.05, 0.0)
        root.keyframe_insert(data_path="location", frame=720)
        return root

    make_sliding_door("SlidingDoor_L", closed_x=-0.74, open_x=-2.02)
    make_sliding_door("SlidingDoor_R", closed_x= 0.74, open_x= 2.02)

    # Bright warm Customs / Baggage Claim Vestibule behind sliding doors (Y = 7.4..14.0) with rich architectural detail!
    _add_box(col, "Vest_BackWall", (0.0, 14.2, ceil_z * 0.5), (12.0, 0.25, ceil_z), mat_wall_warm)
    # Vertical architectural timber acoustic panels & glowing warm accent light strips on back wall!
    for vi, vx in enumerate(np.arange(-3.6, 3.8, 0.72)):
        _add_box(col, f"Vest_Panel_{vi}", (float(vx), 13.95, 2.2), (0.38, 0.08, 4.2), mat_wood_slat)
    for vx in (-2.4, 2.4):
        _add_box(col, f"Vest_AccentLight_{vx}", (vx, 13.92, 2.3), (0.08, 0.04, 3.4), mat_light_warm)
    # Recessed Customs Booth glass & frosted screen in vestibule depth (soft bokeh behind Maya!)
    _add_box(col, "Vest_CustomsCounter", (-2.2, 11.4, 0.55), (2.2, 0.8, 1.1), mat_steel_dark)
    _add_box(col, "Vest_CustomsGlass", (-2.2, 11.4, 1.65), (2.1, 0.05, 1.1), mat_glass_frost)
    _add_box(col, "Vest_SideL", (-4.8, 10.8, ceil_z * 0.5), (0.2, 6.8, ceil_z), mat_wall_warm)
    _add_box(col, "Vest_SideR", ( 4.8, 10.8, ceil_z * 0.5), (0.2, 6.8, ceil_z), mat_wall_warm)
    _add_box(col, "Vest_CeilLight", (0.0, 10.4, ceil_z - 0.22), (3.4, 4.8, 0.06), mat_light_vest)
    # Baggage Claim glowing sign framed cleanly inside doorway at Z = 2.48!
    _add_box(col, "Sign_Baggage_Case", (0.0, 12.6, 2.52), (3.45, 0.16, 0.76), mat_steel_dark)
    _add_uv_plane(col, "Sign_Baggage", (0.0, 12.51, 2.52), 3.36, 0.70, mat_sign_bag, rot_euler=(math.radians(90), 0, 0))

    # 7. OVERHEAD GLOWING WAYFINDING 'ARRIVALS' SIGN & FIDS ARRIVALS BOARD!
    # Main Arrivals illuminated lightbox suspended right above the doors
    _add_box(col, "Sign_Arrivals_Case", (0.0, door_y - 0.45, 3.65), (3.85, 0.18, 0.88), mat_steel_dark, bevel=0.015)
    _add_uv_plane(col, "Sign_Arrivals_Face", (0.0, door_y - 0.545, 3.65), 3.76, 0.82, mat_sign_arr,
                  rot_euler=(math.radians(90), 0, 0))
    for rx in (-1.55, 1.55):
        _add_cyl(col, f"Sign_Rod_{rx}", (rx, door_y - 0.45, 4.75), 0.018, 1.4, mat_steel_brush, segs=12)

    # Large glowing FIDS International Arrivals Board (visible clearly right-of-doors in Shot 1, 4, 9!)
    fids_pos = (3.45, door_y - 0.35, 2.55)
    fids_rot = math.radians(-14)
    fids_case = _add_box(col, "FIDS_Case", fids_pos, (2.68, 0.14, 1.38), mat_steel_dark, rot_z=fids_rot, bevel=0.02)
    fids_face = _add_uv_plane(col, "FIDS_Screen", (0.0, -0.075, 0.0), 2.56, 1.28, mat_fids,
                              rot_euler=(math.radians(90), 0, 0))
    fids_face.parent = fids_case
    # Support stanchions under FIDS
    for ox in (-1.0, 1.0):
        st = _add_cyl(col, f"FIDS_Post_{ox}", (ox, 0.0, -1.3), 0.04, 2.5, mat_steel_dark, segs=16)
        st.parent = fids_case

    # 8. STAINLESS STEEL & TEMPERED GLASS WAITING BARRIER RAILING (Y = 1.85m)
    # Left section: X = -6.4 .. -0.95  |  Open exit lane: -0.95 .. +2.10  |  Right section: +2.10 .. +7.6
    def add_barrier_run(prefix, x_start, x_end):
        length = x_end - x_start
        xm = 0.5 * (x_start + x_end)
        # Top brushed stainless cylindrical handrail (Z = 1.02m)
        _add_cyl(col, f"{prefix}_TopRail", (xm, bar_y, 1.02), 0.026, length + 0.04, mat_steel_brush,
                 segs=20, rot=(0, math.radians(90), 0))
        # Bottom kick rail
        _add_box(col, f"{prefix}_BotRail", (xm, bar_y, 0.12), (length, 0.04, 0.06), mat_steel_brush)
        # Tempered clear glass panels
        _add_box(col, f"{prefix}_Glass", (xm, bar_y, 0.56), (length - 0.06, 0.016, 0.84), mat_glass_clear)
        # Posts every ~1.35m
        n_posts = max(2, int(round(length / 1.35)) + 1)
        for pi in range(n_posts):
            px = x_start + (pi / (n_posts - 1)) * length
            _add_cyl(col, f"{prefix}_Post_{pi}", (px, bar_y, 0.51), 0.025, 1.02, mat_steel_brush, segs=16)
            _add_cyl(col, f"{prefix}_Base_{pi}", (px, bar_y, 0.015), 0.065, 0.03, mat_steel_dark, segs=16)

    add_barrier_run("Barrier_L", -6.4, -0.95)
    add_barrier_run("Barrier_R",  2.15, 7.6)

    # Exit lane guide stanchions with dark retractable belt lining sides of Arrivals Exit Corridor (Y=2.1..6.8)
    for side_x in (-1.55, 2.05):
        for sy in (3.2, 5.2):
            _add_cyl(col, f"Stanchion_{side_x}_{sy}", (side_x, sy, 0.46), 0.024, 0.92, mat_steel_brush, segs=16)
            _add_cyl(col, f"StanchBase_{side_x}_{sy}", (side_x, sy, 0.015), 0.14, 0.03, mat_steel_dark, segs=20)
        _add_box(col, f"Belt_{side_x}", (side_x, 4.2, 0.84), (0.01, 2.0, 0.05), mat_steel_dark)

    # 9. AIRPORT BEAM BENCHES, PLANTER BOXES & LUGGAGE TROLLEY
    def add_bench(name, x, y, rot_z=0.0):
        root = bpy.data.objects.new(name, None)
        col.objects.link(root)
        root.location = (x, y, 0.0)
        root.rotation_euler = (0, 0, rot_z)
        beam = _add_box(col, name + "_Beam", (0, 0, 0.34), (2.4, 0.09, 0.08), mat_steel_dark)
        beam.parent = root
        for lx in (-1.0, 1.0):
            leg = _add_box(col, name + f"_Leg{lx}", (lx, 0, 0.17), (0.07, 0.52, 0.34), mat_steel_brush)
            leg.parent = root
        for si in range(4):
            sx = -0.87 + si * 0.58
            seat = _add_box(col, name + f"_Seat{si}", (sx, 0.02, 0.43), (0.50, 0.46, 0.07), mat_leather, bevel=0.018)
            back = _add_box(col, name + f"_Back{si}", (sx, -0.20, 0.68), (0.50, 0.07, 0.42), mat_leather, bevel=0.018)
            seat.parent = root
            back.parent = root

    add_bench("Bench_L1", -5.2, -1.6, rot_z=math.radians(-90))
    add_bench("Bench_L2", -5.2,  4.4, rot_z=math.radians(-90))
    add_bench("Bench_R1",  6.2, -1.2, rot_z=math.radians(90))

    # Potted modern indoor architectural planters (adds subtle organic warmth!)
    mat_planter = make_simple_pbr("Mat_Planter", (0.16, 0.17, 0.19), roughness=0.55)
    mat_leaf = make_simple_pbr("Mat_Leaf", (0.07, 0.18, 0.08), roughness=0.45)
    for pi, (px, py) in enumerate([(-5.2, 1.45), (5.2, 4.8)]):
        _add_box(col, f"Planter_{pi}", (px, py, 0.32), (0.68, 0.68, 0.64), mat_planter, bevel=0.02)
        _add_cyl(col, f"Trunk_{pi}", (px, py, 0.95), 0.035, 0.85, mat_wood_slat, segs=10)
        for li in range(7):
            a = li * 0.95
            bm = bmesh.new()
            bmesh.ops.create_icosphere(bm, subdivisions=2, radius=0.22 + 0.05 * (li % 3))
            me = bpy.data.meshes.new(f"Foliage_{pi}_{li}_M")
            bm.to_mesh(me)
            bm.free()
            me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
            fo = bpy.data.objects.new(f"Foliage_{pi}_{li}", me)
            col.objects.link(fo)
            fo.location = (px + 0.16 * math.cos(a), py + 0.16 * math.sin(a), 1.38 + 0.14 * (li % 3))
            fo.data.materials.append(mat_leaf)

    # Airport stainless luggage trolley parked near right barrier
    t_root = bpy.data.objects.new("Airport_Trolley", None)
    col.objects.link(t_root)
    t_root.location = (3.45, 0.85, 0.0)
    t_root.rotation_euler = (0, 0, math.radians(-22))
    _add_box(col, "Trolley_Deck", (0, 0, 0.18), (0.58, 0.92, 0.04), mat_steel_brush).parent = t_root
    _add_cyl(col, "Trolley_Handle", (0, -0.44, 0.98), 0.018, 0.56, mat_steel_dark, segs=12, rot=(0, math.radians(90), 0)).parent = t_root
    for ox in (-0.26, 0.26):
        _add_cyl(col, f"Trolley_Upright{ox}", (ox, -0.44, 0.58), 0.014, 0.82, mat_steel_brush, segs=10).parent = t_root
        for oy in (-0.36, 0.36):
            _add_cyl(col, f"Trolley_Wheel{ox}_{oy}", (ox, oy, 0.08), 0.08, 0.03, mat_steel_dark, segs=16, rot=(0, math.radians(90), 0)).parent = t_root

    # 10. BACKGROUND WAITING CROWD & PASSING TRAVELERS (muted coats, positioned out of hero sightlines!)
    # Waiting greeters lined peacefully along left & right glass barriers (all facing +Y toward doors!)
    bg_greeters = [
        ("Greeter_L1", (-3.15, 1.32, 0), math.radians(-16), 1.74, (0.14, 0.16, 0.14), (0.08, 0.06, 0.05), (0.76, 0.58, 0.48), False, False),
        ("Greeter_L2", (-4.15, 1.25, 0), math.radians(-20), 1.65, (0.34, 0.27, 0.21), (0.15, 0.10, 0.06), (0.80, 0.62, 0.52), False, False),
        ("Greeter_L3", (-4.95, 1.05, 0), math.radians(-24), 1.80, (0.12, 0.13, 0.16), (0.28, 0.27, 0.26), (0.74, 0.55, 0.45), False, False),
        ("Greeter_R1", ( 4.05, 1.35, 0), math.radians(18),  1.70, (0.24, 0.12, 0.14), (0.04, 0.03, 0.03), (0.58, 0.41, 0.32), False, False),
        ("Greeter_R2", ( 5.05, 1.22, 0), math.radians(22),  1.76, (0.16, 0.18, 0.21), (0.12, 0.09, 0.06), (0.78, 0.60, 0.50), True, False),
        ("Greeter_R3", ( 5.95, 0.85, 0), math.radians(26),  1.64, (0.42, 0.38, 0.33), (0.22, 0.16, 0.10), (0.82, 0.64, 0.54), False, True),
    ]
    for g in bg_greeters:
        _build_bg_person(col, *g)

    # Distant background travelers crossing far concourse (deep out of hero focus plane!)
    _build_bg_person(col, "Passer_Far1", (-3.2, -5.0, 0), math.radians(-90), 1.75,
                     (0.16, 0.17, 0.18), (0.09, 0.07, 0.05), (0.76, 0.58, 0.48), has_bag=True,
                     walk_path=((1, (-4.5, -5.2, 0)), (260, (5.5, -5.0, 0))))
    _build_bg_person(col, "Passer_BackExit", (1.65, 11.4, 0), math.radians(180), 1.72,
                     (0.16, 0.18, 0.15), (0.06, 0.05, 0.04), (0.72, 0.54, 0.44), has_bag=True,
                     walk_path=((1, (1.65, 12.2, 0)), (240, (2.25, 9.2, 0))))
    _build_bg_person(col, "Passer_LateExit", (1.15, 11.5, 0), math.radians(180), 1.69,
                     (0.22, 0.19, 0.17), (0.14, 0.10, 0.07), (0.78, 0.60, 0.50), has_bag=True,
                     walk_path=((650, (1.25, 11.8, 0)), (816, (1.75, 4.6, 0))))

    return col
