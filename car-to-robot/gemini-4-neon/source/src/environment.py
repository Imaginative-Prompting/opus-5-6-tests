"""Wet blue-hour urban boulevard, monumental concrete overpass viaduct,
6.5m scale-reference streetlamps, 2.75m street signs, Jersey barriers,
crosswalk/road markings, distant glowing city skyline, and twilight sky."""

import math
import random
import bpy
import bmesh
from mathutils import Vector, Matrix, Euler

from src.car_panels import _join_objects
from src.robot_skeleton import _add_chamfer_box, _add_cylinder


def _make_plane_strip(name, x0, x1, y0, y1, z, mat, col):
    mesh = bpy.data.meshes.new(name + "_m")
    bm = bmesh.new()
    v0 = bm.verts.new((x0, y0, z))
    v1 = bm.verts.new((x1, y0, z))
    v2 = bm.verts.new((x1, y1, z))
    v3 = bm.verts.new((x0, y1, z))
    bm.faces.new((v0, v1, v2, v3))
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    col.objects.link(obj)
    obj.data.materials.append(mat)
    return obj


def _build_road_and_markings(mats, col):
    """Build wet rain-slicked 4-lane boulevard, raised curbs, sidewalks, lane markings & crosswalk."""
    # Main wide asphalt roadway & surrounding ground plane (Z = 0.000)
    mesh = bpy.data.meshes.new("BoulevardAsphalt_m")
    bm = bmesh.new()
    # Subdivided plane for clean lighting & reflections
    bmesh.ops.create_grid(bm, x_segments=24, y_segments=64, size=1.0)
    for v in bm.verts:
        v.co.x *= 120.0
        v.co.y *= 160.0
        v.co.z = 0.0
    bm.to_mesh(mesh)
    bm.free()
    road = bpy.data.objects.new("BoulevardAsphalt", mesh)
    col.objects.link(road)
    road.data.materials.append(mats["wet_asphalt"])

    # Raised concrete sidewalks & chamfered 16cm curbs along X = ±7.8m
    curb_parts = []
    for side in (-1, 1):
        # Sidewalk slab (X from 7.8 to 14.5, Y from -95 to +65, Z=0..0.16)
        curb_parts.append(_add_chamfer_box(
            f"sidewalk_{side}", (side * 11.2, -15.0, 0.08),
            (6.8, 160.0, 0.16), mats["weathered_concrete"], bevel=0.025, col=col
        ))
        # Concrete Jersey barriers lining outer edge (height = 0.85m — authentic scale cue!)
        for yb in range(-64, 38, 6):
            # Leave clear gap right around camera track on right side (+X, Y in -18..+14)
            if side > 0 and -20 <= yb <= 16:
                continue
            curb_parts.append(_add_chamfer_box(
                f"jersey_{side}_{yb}", (side * 8.15, float(yb), 0.425),
                (0.56, 4.8, 0.85), mats["weathered_concrete"], bevel=0.03, taper_top=(0.42, 0.96), col=col
            ))
            # Subtle glowing amber safety reflector atop barrier
            curb_parts.append(_add_chamfer_box(
                f"jersey_ref_{side}_{yb}", (side * 7.98, float(yb), 0.72),
                (0.06, 0.18, 0.09), mats["sign_amber_reflect"], bevel=0.005, col=col
            ))
    _join_objects(curb_parts, "Env_CurbsAndBarriers", col)

    # Crisp painted road markings (raised 3mm above asphalt so zero Z-fighting!)
    z_m = 0.003
    mark_white = []
    mark_yellow = []

    # Double yellow centerlines (breaking cleanly before crosswalk at Y=+3.4 and resuming after +8.2)
    for sx in (-0.14, 0.14):
        mark_yellow.append(_make_plane_strip(f"yl_s_{sx}", sx - 0.055, sx + 0.055, -85.0, 3.2, z_m, mats["road_paint_yellow"], col))
        mark_yellow.append(_make_plane_strip(f"yl_n_{sx}", sx - 0.055, sx + 0.055, 8.6, 55.0, z_m, mats["road_paint_yellow"], col))

    # Dashed white lane dividers at X = ±3.8m
    for side in (-1, 1):
        lx = side * 3.8
        for y0 in range(-80, 50, 9):
            if 2 <= y0 <= 9:
                continue
            mark_white.append(_make_plane_strip(f"dash_{side}_{y0}", lx - 0.06, lx + 0.06, float(y0), float(y0 + 3.4), z_m, mats["road_paint_white"], col))
        # Solid white road shoulder edge line at X = ±7.25m
        mark_white.append(_make_plane_strip(f"edge_{side}", side * 7.25 - 0.07, side * 7.25 + 0.07, -85.0, 55.0, z_m, mats["road_paint_white"], col))

    # White zebra crosswalk stripes at Y ∈ [4.2, 7.6] & stop bar at Y = 3.2 (classic urban scale anchor!)
    mark_white.append(_make_plane_strip("stop_bar", -7.0, -0.4, 3.1, 3.55, z_m, mats["road_paint_white"], col))
    for k in range(-6, 7):
        xc = k * 1.10
        mark_white.append(_make_plane_strip(f"xwalk_{k}", xc - 0.28, xc + 0.28, 4.3, 7.5, z_m, mats["road_paint_white"], col))

    _join_objects(mark_white, "Env_RoadPaintWhite", col)
    _join_objects(mark_yellow, "Env_RoadPaintYellow", col)


def _build_streetlamps_and_signs(mats, col):
    """Build 6.5m tall urban streetlamps (with real warm practical Spot/Area lights!)
    and 2.75m human-scale street signs & reflective bollards."""
    lamp_parts = []
    # Placed along both curbs; (-8.2, -3.5) and (+8.2, -16.5) & (-8.2, -20) frame the hero dramatically!
    lamp_positions = [
        (-8.2, -38.0,  1),
        ( 8.2, -38.0, -1),
        (-8.2, -16.0,  1),
        ( 8.2, -16.0, -1),
        (-8.2,  -2.2,  1),   # Hero scale-reference 6.5m streetlamp right beside the giant robot!
        ( 8.2,   4.5, -1),   # Opposite hero key-side 6.5m streetlamp!
        (-8.2,  18.0,  1),
        ( 8.2,  22.0, -1),
    ]

    for idx, (lx, ly, arm_dir) in enumerate(lamp_positions):
        H_POLE = 6.55
        # Concrete pedestal base
        lamp_parts.append(_add_chamfer_box(f"lamp_base_{idx}", (lx, ly, 0.30), (0.44, 0.44, 0.60), mats["weathered_concrete"], bevel=0.02, col=col))
        # Tapered dark metal lamp post rising to 6.55m
        lamp_parts.append(_add_cylinder(f"lamp_pole_{idx}", (lx, ly, 0.55), (lx, ly, H_POLE), 0.085, mats["streetlamp_metal"], segs=12, bevel=0.0, col=col))
        # Swept cantilevered horizontal luminaire arm extending 2.2m over roadway
        arm_end_x = lx + arm_dir * 2.25
        lamp_parts.append(_add_cylinder(f"lamp_arm_{idx}", (lx, ly, H_POLE - 0.10), (arm_end_x, ly, H_POLE + 0.18), 0.055, mats["streetlamp_metal"], segs=10, bevel=0.0, col=col))
        # Sleek cobra-head housing & glowing warm sodium/LED emitter lens!
        lamp_parts.append(_add_chamfer_box(f"lamp_head_{idx}", (arm_end_x + arm_dir * 0.18, ly, H_POLE + 0.15), (0.68, 0.30, 0.12), mats["streetlamp_metal"], bevel=0.015, col=col))
        lamp_parts.append(_add_chamfer_box(f"lamp_bulb_{idx}", (arm_end_x + arm_dir * 0.18, ly, H_POLE + 0.08), (0.52, 0.20, 0.04), mats["streetlamp_bulb"], bevel=0.004, col=col))

        # Practical Cycles Warm Sodium/Amber Streetlamp Spot Light!
        if -42.0 <= ly <= 24.0:
            ld = bpy.data.lights.new(f"StreetLampLight_{idx}", 'SPOT')
            ld.energy = 3800.0 if abs(ly) < 12.0 else 2400.0
            ld.color = (1.0, 0.76, 0.44)
            ld.spot_size = math.radians(96.0)
            ld.spot_blend = 0.58
            ld.shadow_soft_size = 0.35
            lo = bpy.data.objects.new(f"StreetLampLight_{idx}", ld)
            col.objects.link(lo)
            lo.location = (arm_end_x + arm_dir * 0.18, ly, H_POLE - 0.05)
            # Tilt slightly inward toward road center for dramatic glossy reflections
            lo.rotation_euler = (0.0, math.radians(-arm_dir * 16.0), 0.0)

    # Human-scale 2.75m street signs & 0.95m traffic bollards (classic instant size reference!)
    sign_spots = [
        (-7.45, -5.2,  1),   # Right behind-left of hero — car is half its height, robot is 2x taller!
        (-7.45,  3.8,  1),   # Crosswalk sign post
        ( 7.55, -8.5, -1),
    ]
    for s_idx, (sx, sy, sdir) in enumerate(sign_spots):
        lamp_parts.append(_add_cylinder(f"sign_post_{s_idx}", (sx, sy, 0.16), (sx, sy, 2.75), 0.042, mats["brushed_titanium"], segs=10, bevel=0.0, col=col))
        # Diamond urban warning/street sign plate (0.68m x 0.68m rotated 45 deg!)
        lamp_parts.append(_add_chamfer_box(
            f"sign_plate_{s_idx}", (sx, sy + 0.06, 2.38),
            (0.58, 0.03, 0.58), mats["sign_amber_reflect"], bevel=0.006,
            rot=(0.0, math.radians(45.0), 0.0), col=col
        ))
        # Sleek lower sidewalk traffic bollards (0.95m tall with cyan LED collar!)
        for by_off in (-1.4, 1.4):
            lamp_parts.append(_add_cylinder(f"bollard_{s_idx}_{by_off}", (sx + sdir * 0.20, sy + by_off, 0.16), (sx + sdir * 0.20, sy + by_off, 0.95), 0.075, mats["streetlamp_metal"], segs=12, bevel=0.008, col=col))
            lamp_parts.append(_add_cylinder(f"bollard_ring_{s_idx}_{by_off}", (sx + sdir * 0.20, sy + by_off, 0.80), (sx + sdir * 0.20, sy + by_off, 0.86), 0.079, mats["sign_cyan_strip"], segs=12, bevel=0.0, col=col))

    _join_objects(lamp_parts, "Env_StreetlampsAndSigns", col)


def _build_overpass_viaduct(mats, col):
    """Build monumental architectural concrete highway overpass spanning the boulevard at Y = -28m
    with tall 10.6m clearance so the 5.56m giant robot's head & wings silhouette cleanly in the dark
    shadowed archway and blue-hour twilight gap below the girder!
    """
    parts = []
    Y_BR = -28.0
    H_CLEAR = 10.8

    # Massive chamfered concrete viaduct bridge deck spanning X = -48 .. +48m
    parts.append(_add_chamfer_box("bridge_deck_main", (0.0, Y_BR, H_CLEAR + 1.35), (96.0, 9.5, 2.7), mats["weathered_concrete"], bevel=0.14, col=col))
    # Sculpted underside ribbed longitudinal box-girder beams
    for k, y_off in enumerate((-3.2, 0.0, 3.2)):
        parts.append(_add_chamfer_box(f"bridge_rib_{k}", (0.0, Y_BR + y_off, H_CLEAR - 0.15), (96.0, 1.15, 0.9), mats["weathered_concrete"], bevel=0.06, col=col))
    # Upper concrete safety parapet wall & steel top railing
    for y_edge in (-4.55, 4.55):
        parts.append(_add_chamfer_box(f"bridge_parapet_{y_edge}", (0.0, Y_BR + y_edge, H_CLEAR + 3.25), (96.0, 0.45, 1.15), mats["weathered_concrete"], bevel=0.04, col=col))
        parts.append(_add_cylinder(f"bridge_rail_{y_edge}", (-48.0, Y_BR + y_edge, H_CLEAR + 4.15), (48.0, Y_BR + y_edge, H_CLEAR + 4.15), 0.045, mats["streetlamp_metal"], segs=8, bevel=0.0, col=col))

    # Monumental tapered concrete bridge support piers at X = ±10.2m and ±24.0m
    for px in (-24.0, -10.2, 10.2, 24.0):
        for py_off in (-2.8, 2.8):
            parts.append(_add_chamfer_box(
                f"bridge_pier_{px}_{py_off}", (px, Y_BR + py_off, H_CLEAR * 0.5),
                (1.65, 1.65, H_CLEAR + 0.4), mats["weathered_concrete"], bevel=0.09, taper_top=(1.15, 1.15), col=col
            ))
        # Pier cross-cap hammerhead beam
        parts.append(_add_chamfer_box(
            f"bridge_cap_{px}", (px, Y_BR, H_CLEAR - 0.45),
            (2.2, 8.6, 1.1), mats["weathered_concrete"], bevel=0.08, col=col
        ))

    # Sleek glowing cool-cyan architectural LED accent strip along bridge soffit edge!
    # Casts gorgeous cool cyan rim reflections on wet asphalt & glossy crimson car/robot!
    parts.append(_add_chamfer_box("bridge_led_strip", (0.0, Y_BR + 4.65, H_CLEAR + 0.18), (38.0, 0.14, 0.16), mats["sign_cyan_strip"], bevel=0.01, col=col))
    for px in (-10.2, 10.2):
        parts.append(_add_chamfer_box(f"pier_led_{px}", (px, Y_BR + 3.68, 3.6), (0.14, 0.10, 5.2), mats["sign_cyan_strip"], bevel=0.01, col=col))

    _join_objects(parts, "Env_ConcreteOverpass", col)


def _build_city_skyline(mats, col):
    """Build moody atmospheric blue-hour downtown skyline behind the overpass (Y = -58 .. -145m)
    with procedural grids of glowing warm & cool office windows for genuine cinematic depth!"""
    rng = random.Random(42)
    bldg_parts = []
    win_warm_parts = []
    win_cool_parts = []

    # Arrange ~36 stepped modern skyscraper silhouettes framing the horizon (leaving dramatic center canyon!)
    specs = []
    for i in range(36):
        # Spread across X = -88 .. +88m, Y = -58 .. -140m
        bx = rng.uniform(-86.0, 86.0)
        by = rng.uniform(-138.0, -56.0)
        # Keep the center road corridor clear near Y > -78 so boulevard vanishes cleanly into the city!
        if abs(bx) < 13.0 and by > -88.0:
            bx = math.copysign(rng.uniform(14.5, 32.0), bx if bx != 0 else 1.0)
        bw = rng.uniform(7.5, 16.5)
        bd = rng.uniform(7.5, 16.0)
        bh = rng.uniform(26.0, 88.0) * (1.15 if abs(bx) > 18.0 else 0.92)
        specs.append((bx, by, bw, bd, bh))

    # Add a few iconic towering hero skyscrapers framing left/right of our robot silhouette!
    specs.extend([
        (-28.0, -72.0, 14.0, 14.0, 74.0),
        ( 30.0, -76.0, 15.0, 14.0, 82.0),
        (-16.0, -108.0, 13.0, 13.0, 96.0),
        ( 15.0, -112.0, 14.0, 14.0, 88.0),
        (  0.0, -135.0, 16.0, 14.0, 108.0),
    ])

    for idx, (bx, by, bw, bd, bh) in enumerate(specs):
        # Main dark tower body
        bldg_parts.append(_add_chamfer_box(f"tower_{idx}", (bx, by, bh * 0.5), (bw, bd, bh), mats["building_dark"], bevel=0.18, col=col))
        # Stepped mechanical penthouse crown
        if bh > 45.0:
            bldg_parts.append(_add_chamfer_box(f"tower_top_{idx}", (bx, by, bh + 2.5), (bw * 0.65, bd * 0.65, 5.0), mats["building_dark"], bevel=0.12, col=col))

        # Horizontal glowing office window bands facing +Y (toward our camera!)
        n_floors = int(bh / 4.2)
        use_warm = (idx % 3 != 0)
        target_list = win_warm_parts if use_warm else win_cool_parts
        mat_w = mats["building_window_warm"] if use_warm else mats["building_window_cool"]

        for fl in range(2, n_floors - 1):
            if rng.random() > 0.36:
                continue
            fz = fl * 3.8
            n_seg = rng.randint(2, 4)
            for s in range(n_seg):
                seg_w = rng.uniform(1.4, 3.2)
                sx = bx + rng.uniform(-bw * 0.40, bw * 0.40)
                sx = max(bx - bw * 0.44 + seg_w * 0.5, min(bx + bw * 0.44 - seg_w * 0.5, sx))
                target_list.append(_add_chamfer_box(
                    f"win_{idx}_{fl}_{s}", (sx, by + bd * 0.5 + 0.05, fz),
                    (seg_w, 0.12, 0.85), mat_w, bevel=0.0, col=col
                ))

    _join_objects(bldg_parts, "Env_CityTowers", col)
    if win_warm_parts:
        _join_objects(win_warm_parts, "Env_CityWindowsWarm", col)
    if win_cool_parts:
        _join_objects(win_cool_parts, "Env_CityWindowsCool", col)


def _setup_twilight_world_and_cinema_lights(scene, col):
    """Create rich blue-hour dusk twilight sky shader (warm subtle horizon glow fading into
    deep cinema indigo sky) + motivated hero key, cool skyline rim, and wet-asphalt bounce fill!"""
    world = bpy.data.worlds.new("TwilightCityWorld")
    scene.world = world
    nt = world.node_tree
    nt.nodes.clear()

    out = nt.nodes.new("ShaderNodeOutputWorld")
    bg = nt.nodes.new("ShaderNodeBackground")
    bg.inputs["Strength"].default_value = 1.05
    nt.links.new(bg.outputs["Background"], out.inputs["Surface"])

    # Vertical sky elevation gradient (warm dusk band at horizon -> deep twilight cobalt-indigo overhead!)
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    nt.links.new(tc.outputs["Generated"], sep.inputs["Vector"])

    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = (0.015, 0.022, 0.038, 1.0)    # dark ground hemisphere
    e1 = ramp.color_ramp.elements.new(0.012)
    e1.color = (0.34, 0.16, 0.10, 1.0)                                 # rich dusk horizon glow behind city!
    e2 = ramp.color_ramp.elements.new(0.065)
    e2.color = (0.095, 0.145, 0.28, 1.0)                               # atmospheric blue-hour skyline band
    e3 = ramp.color_ramp.elements.new(0.24)
    e3.color = (0.032, 0.060, 0.135, 1.0)                              # deep cinematic twilight indigo sky
    ramp.color_ramp.elements[1].position = 1.0
    ramp.color_ramp.elements[1].color = (0.010, 0.018, 0.044, 1.0)     # night zenith
    nt.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bg.inputs["Color"])

    # Motivated Hero Cinema Lighting Rig (blends seamlessly with streetlamps + sky!)
    def add_area(name, loc, rot_deg, energy, sx, sy, color):
        ld = bpy.data.lights.new(name, 'AREA')
        ld.energy = energy
        ld.shape = 'RECTANGLE'
        ld.size = sx
        ld.size_y = sy
        ld.color = color
        lo = bpy.data.objects.new(name, ld)
        col.objects.link(lo)
        lo.location = loc
        lo.rotation_euler = tuple(math.radians(a) for a in rot_deg)
        return lo

    # 1. Warm Golden-Amber Streetlamp Hero Key (rich cinematic contrast, zero puddle blowout!)
    add_area("Cinema_WarmHeroKey", (8.8, 7.2, 8.2), (50, 0, 134), 3600, 5.0, 4.0, (1.0, 0.80, 0.55))
    # 2. Cool Electric-Cyan Skyline / Overpass Rim Light (razor-sharp blue-cyan silhouette edge!)
    add_area("Cinema_CoolRimBackL", (-8.5, -6.8, 6.4), (62, 0, -52), 3400, 4.8, 6.2, (0.28, 0.72, 1.0))
    # 3. Secondary Cool Right-Rear Edge Kicker (catches right crimson door-wing & shoulder pauldron!)
    add_area("Cinema_CoolRimBackR", (8.2, -6.2, 5.8), (65, 0, 52), 2200, 3.8, 4.8, (0.40, 0.74, 1.0))
    # 4. Soft Overhead Sky Reflection Strip (sweeping automotive specular over crimson hood & roof!)
    add_area("Cinema_SkyReflectStrip", (0.0, -4.0, 12.5), (0, 0, 0), 1750, 2.8, 24.0, (0.55, 0.75, 1.0))
    # 5. Subtle Front-Left Low Fill so dark gunmetal endoskeleton detail reads cleanly without crushing!
    add_area("Cinema_SoftFrontFill", (-5.5, 9.5, 2.4), (78, 0, -148), 980, 4.5, 2.8, (0.60, 0.78, 1.0))


def attach_dynamic_headlight_spots(panels, col):
    """Attach 2 real physical Cycles SPOT headlight beams to the car's left & right front bumper halves!"""
    spots = []
    for side, tag in [(-1, "L"), (1, "R")]:
        bumper = panels[f"car_front_bumper_{tag}"]
        ld = bpy.data.lights.new(f"HeadlightSpot_{tag}", 'SPOT')
        ld.energy = 850.0
        ld.color = (0.88, 0.95, 1.0)
        ld.spot_size = math.radians(48.0)
        ld.spot_blend = 0.52
        ld.shadow_soft_size = 0.08
        lo = bpy.data.objects.new(f"HeadlightSpot_{tag}", ld)
        col.objects.link(lo)
        lo.parent = bumper
        lo.location = (side * 0.17, 0.16, 0.14)
        lo.rotation_euler = (math.radians(85.0), 0.0, 0.0)
        spots.append(lo)
    return spots


def build_environment(scene, mats, panels):
    """Build complete wet blue-hour urban boulevard environment + lighting + dynamic headlights."""
    env_col = bpy.data.collections.new("Environment")
    scene.collection.children.link(env_col)

    _build_road_and_markings(mats, env_col)
    _build_streetlamps_and_signs(mats, env_col)
    _build_overpass_viaduct(mats, env_col)
    _build_city_skyline(mats, env_col)
    _setup_twilight_world_and_cinema_lights(scene, env_col)
    attach_dynamic_headlight_spots(panels, env_col)
    return env_col
