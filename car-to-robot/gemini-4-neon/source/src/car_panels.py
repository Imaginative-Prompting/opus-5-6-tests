"""Sculpted exotic hypercar exterior body panels with parametric C2 surfaces,
shared boundary curves, and concentric wheel-arch quad topology.

Coordinate system (Car Mode, resting at origin):
  +Y : Forward (nose at Y=+2.34, tail at Y=-2.30)
  +X : Right   (half-width ~1.04 at rear haunches, ~1.01 at front fenders)
  +Z : Up      (ground plane at Z=0.00, roof apex at Z=1.14)
"""

import math
import bpy
import bmesh
from mathutils import Vector


# ---------------------------------------------------------------------------
# Shared Master Automotive Dimensions & Parametric Profile Functions
# ---------------------------------------------------------------------------
FRONT_AXLE_Y = 1.36
FRONT_WHEEL_R = 0.345
FRONT_ARCH_R = 0.398

REAR_AXLE_Y = -1.34
REAR_WHEEL_R = 0.365
REAR_ARCH_R = 0.422


def clamp(v, lo, hi):
    return lo if v < lo else (hi if v > hi else v)


def smoothstep(t):
    t = clamp(t, 0.0, 1.0)
    return t * t * (3.0 - 2.0 * t)


def lerp(a, b, t):
    return a + (b - a) * t


def eval_poly_curve(pts, y):
    """Smooth piecewise cubic Hermite interpolation over sorted (y, val) pairs."""
    if y <= pts[0][0]:
        return pts[0][1]
    if y >= pts[-1][0]:
        return pts[-1][1]
    for i in range(len(pts) - 1):
        y0, v0 = pts[i]
        y1, v1 = pts[i + 1]
        if y0 <= y <= y1:
            dy = y1 - y0
            t = (y - y0) / dy
            if i == 0:
                m0 = (v1 - v0) / dy
            else:
                ym, vm = pts[i - 1]
                m0 = 0.5 * ((v1 - v0) / dy + (v0 - vm) / (y0 - ym))
            if i == len(pts) - 2:
                m1 = (v1 - v0) / dy
            else:
                y2, v2 = pts[i + 2]
                m1 = 0.5 * ((v2 - v1) / (y2 - y1) + (v1 - v0) / dy)
            t2 = t * t
            t3 = t2 * t
            h00 = 2 * t3 - 3 * t2 + 1
            h10 = t3 - 2 * t2 + t
            h01 = -2 * t3 + 3 * t2
            h11 = t3 - t2
            return h00 * v0 + h10 * dy * m0 + h01 * v1 + h11 * dy * m1
    return pts[-1][1]


# Master longitudinal profile curves (sorted ascending by Y from tail -2.30 to nose +2.34)
BELT_X_PTS = [
    (-2.28, 0.89),
    (-2.05, 0.98),
    (-1.55, 1.045),
    (-1.15, 1.040),
    (-0.70, 0.990),
    (-0.25, 0.945),   # sculpted waist pinch
    (0.35,  0.960),
    (0.76,  0.982),
    (1.25,  1.012),   # front fender flare
    (1.68,  0.985),
    (2.02,  0.860),
    (2.26,  0.560),
]

BELT_Z_PTS = [
    (-2.28, 0.855),
    (-1.90, 0.920),
    (-1.35, 0.955),   # muscular rear haunch crest
    (-0.70, 0.910),
    (-0.15, 0.845),
    (0.45,  0.805),
    (0.84,  0.795),
    (1.36,  0.818),   # peaked front fender arch crest
    (1.75,  0.715),
    (2.04,  0.565),
    (2.26,  0.435),
]

SILL_X_PTS = [
    (-2.28, 0.87),
    (-1.80, 0.99),
    (-1.25, 1.035),
    (-0.65, 0.975),
    (0.00,  0.962),
    (0.76,  0.978),
    (1.35,  0.998),
    (1.85,  0.945),
    (2.14,  0.790),
    (2.30,  0.480),
]

CENTER_Z_PTS = [
    (-2.24, 0.845),
    (-1.85, 0.895),
    (-1.20, 0.995),
    (-0.55, 1.115),   # rear roof edge
    (0.05,  1.135),   # roof apex
    (0.48,  0.970),   # windshield mid
    (0.88,  0.775),   # cowl / windshield base
    (1.25,  0.695),   # hood valley
    (1.72,  0.592),
    (2.08,  0.490),
    (2.27,  0.430),   # sharp wedge nose tip
]

CABIN_X_PTS = [
    (-2.10, 0.56),
    (-1.45, 0.58),
    (-0.58, 0.59),
    (0.05,  0.60),
    (0.55,  0.67),
    (0.88,  0.76),    # windshield base
    (1.36,  0.68),    # hood-fender cutline
    (1.85,  0.60),
    (2.24,  0.38),
]


def belt_x(y):
    return eval_poly_curve(BELT_X_PTS, y)


def belt_z(y):
    return eval_poly_curve(BELT_Z_PTS, y)


def sill_x(y):
    return eval_poly_curve(SILL_X_PTS, y)


def center_z(y):
    return eval_poly_curve(CENTER_Z_PTS, y)


def cabin_x(y):
    return eval_poly_curve(CABIN_X_PTS, y)


def door_seam_profile(y, v):
    """Exact shared side body X(y, v) and Z(y, v) for v in [0, 1] (0=sill, 1=belt).
    Used by front fender rear edge, door, side intake, and rear quarter front edge
    so ALL adjacent body seams fit together with sub-millimeter perfection!
    """
    z_bot = 0.255
    z_top = belt_z(y)
    z = lerp(z_bot, z_top, v)
    x_bot = sill_x(y) - 0.008
    x_top = belt_x(y)
    # Smooth convex automotive tumblehome side profile + shoulder ridge
    shoulder_flare = 0.028 * math.exp(-(((v - 0.84) / 0.19) ** 2))
    x = lerp(x_bot, x_top, v) + shoulder_flare
    return x, z


def nose_curve_y(sa):
    """Exact plan-view front bumper/nose Y contour for normalized |X| sa in [0, 1]."""
    return lerp(2.27, 1.88, sa ** 1.45)


# ---------------------------------------------------------------------------
# Mesh Helper Utilities
# ---------------------------------------------------------------------------
def _make_grid_mesh(name, grid, material, solidify=0.014, bevel=0.004,
                    flip_normals=False, collection=None):
    nu = len(grid)
    nv = len(grid[0])
    mesh = bpy.data.meshes.new(name + "_mesh")
    bm = bmesh.new()

    verts = [[bm.verts.new(grid[i][j]) for j in range(nv)] for i in range(nu)]

    for i in range(nu - 1):
        for j in range(nv - 1):
            v00 = verts[i][j]
            v10 = verts[i + 1][j]
            v11 = verts[i + 1][j + 1]
            v01 = verts[i][j + 1]
            try:
                if flip_normals:
                    bm.faces.new((v00, v01, v11, v10))
                else:
                    bm.faces.new((v00, v10, v11, v01))
            except ValueError:
                pass

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces:
        f.smooth = True

    bm.to_mesh(mesh)
    bm.free()

    obj = bpy.data.objects.new(name, mesh)
    (collection or bpy.context.scene.collection).objects.link(obj)
    if material is not None:
        obj.data.materials.append(material)

    if solidify and solidify > 0.0:
        mod = obj.modifiers.new("Solidify", 'SOLIDIFY')
        mod.thickness = solidify
        mod.offset = -1.0
        mod.use_even_offset = True
        mod.use_rim = True

    if bevel and bevel > 0.0:
        bmod = obj.modifiers.new("Bevel", 'BEVEL')
        bmod.width = bevel
        bmod.segments = 2
        bmod.limit_method = 'ANGLE'
        bmod.angle_limit = math.radians(32.0)

    return obj


def _make_box_bevel(name, verts_8, material, bevel=0.006, collection=None):
    mesh = bpy.data.meshes.new(name + "_mesh")
    bm = bmesh.new()
    vs = [bm.verts.new(v) for v in verts_8]
    faces = [
        (0, 3, 2, 1),
        (4, 5, 6, 7),
        (0, 1, 5, 4),
        (2, 3, 7, 6),
        (1, 2, 6, 5),
        (3, 0, 4, 7),
    ]
    for fidx in faces:
        bm.faces.new([vs[k] for k in fidx])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces:
        f.smooth = True
    bm.to_mesh(mesh)
    bm.free()

    obj = bpy.data.objects.new(name, mesh)
    (collection or bpy.context.scene.collection).objects.link(obj)
    if material is not None:
        obj.data.materials.append(material)
    if bevel > 0:
        bmod = obj.modifiers.new("Bevel", 'BEVEL')
        bmod.width = bevel
        bmod.segments = 2
        bmod.limit_method = 'ANGLE'
        bmod.angle_limit = math.radians(28.0)
    return obj


def _join_objects(objs, final_name, collection=None):
    bpy.ops.object.select_all(action='DESELECT')
    for o in objs:
        bpy.context.view_layer.objects.active = o
        o.select_set(True)
        for m in list(o.modifiers):
            try:
                bpy.ops.object.modifier_apply(modifier=m.name)
            except Exception:
                pass
        o.select_set(False)
    for o in objs:
        o.select_set(True)
    bpy.context.view_layer.objects.active = objs[0]
    if len(objs) > 1:
        bpy.ops.object.join()
    res = bpy.context.view_layer.objects.active
    res.name = final_name
    res.data.name = final_name + "_mesh"
    return res


def set_origin_to_point(obj, world_pt):
    pt = Vector(world_pt)
    mesh = obj.data
    delta = pt - obj.location
    for v in mesh.vertices:
        v.co -= delta
    mesh.update()
    obj.location = pt


# ---------------------------------------------------------------------------
# Individual Exotic Supercar Panels (Seamless Automotive Surfacing!)
# ---------------------------------------------------------------------------

def build_hood_half(side, mats, col):
    """Build left/right half of the sculpted supercar hood with flush recessed NACA aero vents."""
    nu, nv = 24, 14
    y_min, y_max = 0.87, 2.25
    grid = []
    for i in range(nu):
        u = i / (nu - 1)
        y = lerp(y_min, y_max, u)
        x_outer = cabin_x(y) - 0.003
        z_c = center_z(y)
        z_edge = min(belt_z(y) - 0.025 * smoothstep((y - 0.87) / 0.8), z_c + 0.022)

        row = []
        for j in range(nv):
            v = j / (nv - 1)
            x_abs = lerp(0.004, x_outer, v)
            ridge = 0.020 * math.sin(v * math.pi) * (1.0 - 0.40 * u)
            center_dip = -0.018 * math.exp(-((v / 0.22) ** 2)) * math.sin(u * math.pi)
            # Subtle recessed vent channel flush inside hood
            vent_u = math.exp(-(((u - 0.45) / 0.11) ** 2))
            vent_v = math.exp(-(((v - 0.40) / 0.14) ** 2))
            vent_dip = -0.028 * vent_u * vent_v
            z = lerp(z_c, z_edge, v * v * 0.65 + v * 0.35) + ridge + center_dip + vent_dip
            row.append((side * x_abs, y, z))
        grid.append(row)

    tag = "R" if side > 0 else "L"
    hood_obj = _make_grid_mesh(
        f"car_hood_{tag}_shell", grid, mats["car_paint_crimson"],
        solidify=0.015, bevel=0.003, flip_normals=(side < 0), collection=col
    )

    # Flush dark carbon louver slats recessed cleanly INSIDE the hood scoop depression!
    vent_objs = [hood_obj]
    for k in range(3):
        yv = 1.40 + k * 0.075
        u_approx = (yv - y_min) / (y_max - y_min)
        zv = center_z(yv) - 0.018  # strictly recessed inside the hood scoop
        x0, x1 = side * 0.16, side * 0.34
        xa, xb = min(x0, x1), max(x0, x1)
        pts = [
            (xa, yv,        zv - 0.008), (xb, yv - 0.018, zv - 0.008),
            (xb, yv + 0.022, zv - 0.012), (xa, yv + 0.036, zv - 0.012),
            (xa, yv,        zv - 0.001), (xb, yv - 0.018, zv - 0.001),
            (xb, yv + 0.022, zv - 0.005), (xa, yv + 0.036, zv - 0.005),
        ]
        vent_objs.append(_make_box_bevel(f"hood_vent_{tag}_{k}", pts, mats["carbon_fiber"], bevel=0.002, collection=col))

    obj = _join_objects(vent_objs, f"car_hood_{tag}", col)
    set_origin_to_point(obj, (side * 0.28, 1.50, 0.63))
    return obj


def build_front_bumper_half(side, mats, col):
    """Build left (side=-1) or right (side=+1) half of the seamless sculpted front nose fascia,
    recessed LED headlights, tucked carbon intake strakes, and front aero splitter.
    Meets cleanly at X=0 in Car Mode and wraps symmetrically around the chest in Robot Mode!
    """
    tag = "R" if side > 0 else "L"
    parts = []

    # 1. Sculpted wraparound painted half-nose fascia (sa from 0.004 to 1.0)
    nu, nv = 18, 14
    grid = []
    for i in range(nu):
        u = i / (nu - 1)
        sa = lerp(0.003, 1.0, u)
        if sa <= 0.85:
            t = sa / 0.85
            x_outer = side * (sa * (0.94 / 0.85))
            y_outer = lerp(2.28, 1.90, t ** 1.45)
        else:
            t = (sa - 0.85) / 0.15
            x_outer = side * lerp(0.94, 0.978, t)
            y_outer = lerp(1.90, 1.755, t)

        z_top = lerp(0.435, 0.565, smoothstep((sa - 0.12) / 0.78))
        z_bot = lerp(0.165, 0.185, sa)

        row = []
        for j in range(nv):
            v = j / (nv - 1)
            crease = 0.036 * math.sin(v * math.pi) * (1.0 - 0.45 * sa)
            in_duct = smoothstep((sa - 0.14) / 0.08) * (1.0 - smoothstep((sa - 0.72) / 0.09))
            in_v = smoothstep((v - 0.06) / 0.12) * (1.0 - smoothstep((v - 0.56) / 0.14))
            duct_recess = -0.14 * in_duct * in_v

            y = y_outer + crease + duct_recess - 0.025 * (1.0 - v) * (1.0 - sa)
            z = lerp(z_bot, z_top, v)
            x = x_outer * lerp(1.0, 0.965, v * 0.6)
            row.append((x, y, z))
        grid.append(row)

    parts.append(_make_grid_mesh(
        f"front_bumper_fascia_{tag}", grid, mats["car_paint_crimson"],
        solidify=0.016, bevel=0.003, flip_normals=(side < 0), collection=col
    ))

    # 2. Recessed dark air-dam backing grille
    nu2, nv2 = 12, 6
    grid_back = []
    for i in range(nu2):
        sa = lerp(0.004, 1.0, i / (nu2 - 1))
        y_b = lerp(2.11, 1.80, sa ** 1.45)
        row = [(side * sa * 0.90, y_b, lerp(0.13, 0.45, j / (nv2 - 1))) for j in range(nv2)]
        grid_back.append(row)
    parts.append(_make_grid_mesh(
        f"front_intake_backing_{tag}", grid_back, mats["chassis_black"],
        solidify=0.012, bevel=0.0, flip_normals=(side < 0), collection=col
    ))

    # 3. Horizontal carbon intake strakes tucked cleanly inside the recessed duct
    for k, zh in enumerate((0.235, 0.305)):
        st_grid = []
        for i in range(8):
            t = i / 7.0
            sa_pt = lerp(0.20, 0.68, t)
            x = side * (sa_pt * 0.94 / 0.85)
            y_front_local = lerp(2.22, 1.90, (sa_pt / 0.85) ** 1.45) - 0.045
            st_grid.append([(x, y_front_local - 0.10, zh), (x, y_front_local, zh)])
        parts.append(_make_grid_mesh(
            f"intake_strake_{tag}_{k}", st_grid, mats["carbon_fiber"],
            solidify=0.014, bevel=0.002, flip_normals=(side < 0), collection=col
        ))

    # 4. Gloss Carbon Fiber Front Aero Splitter half with contoured corner endplate
    nu3, nv3 = 15, 8
    grid_sp = []
    for i in range(nu3):
        sa = lerp(0.003, 1.0, i / (nu3 - 1))
        y_front = lerp(2.33, 1.94, sa ** 1.45) if sa <= 0.88 else lerp(1.94, 1.755, (sa - 0.88) / 0.12)
        y_rear = lerp(1.88, 1.72, sa ** 1.2)
        row = []
        for j in range(nv3):
            v = j / (nv3 - 1)
            x = side * sa * lerp(0.985, 0.955, v)
            y = lerp(y_front, y_rear, v)
            z = 0.115 + 0.010 * sa * sa + 0.008 * v
            row.append((x, y, z))
        grid_sp.append(row)
    parts.append(_make_grid_mesh(
        f"front_splitter_{tag}", grid_sp, mats["carbon_fiber"],
        solidify=0.020, bevel=0.003, flip_normals=(side < 0), collection=col
    ))

    xa, xb = side * 0.975, side * 0.992
    x0, x1 = min(xa, xb), max(xa, xb)
    pts = [
        (x0, 1.75, 0.115), (x1, 1.75, 0.115), (x1, 1.94, 0.125), (x0, 1.94, 0.125),
        (x0, 1.76, 0.245), (x1, 1.76, 0.245), (x1, 1.91, 0.195), (x0, 1.91, 0.195),
    ]
    parts.append(_make_box_bevel(f"splitter_endplate_{tag}", pts, mats["carbon_fiber"], bevel=0.003, collection=col))

    # 5. Recessed Sculpted Supercar Headlight Pod (housing + DRL + dual projectors + flush lens)
    h_grid = []
    for i in range(12):
        t = i / 11.0
        x_in = side * lerp(0.42, 0.84, t)
        y_c = lerp(2.14, 1.83, t)
        z_c = lerp(0.445, 0.545, t)
        row = []
        for j in range(5):
            v = j / 4.0
            dx = side * lerp(-0.035, 0.038, v)
            dy = -0.048 * math.sin(v * math.pi)
            dz = lerp(-0.026, 0.026, v)
            row.append((x_in + dx, y_c + dy, z_c + dz))
        h_grid.append(row)
    parts.append(_make_grid_mesh(
        f"headlight_pocket_{tag}", h_grid, mats["chassis_black"],
        solidify=0.010, bevel=0.002, flip_normals=(side < 0), collection=col
    ))

    drl_grid = []
    for i in range(14):
        t = i / 13.0
        x = side * lerp(0.42, 0.85, t)
        y = lerp(2.185, 1.885, t) + 0.012 * math.sin(t * math.pi)
        zb = lerp(0.456, 0.560, t)
        row = [(x, y, zb + (j / 2.0 - 0.5) * 0.016) for j in range(3)]
        drl_grid.append(row)
    parts.append(_make_grid_mesh(
        f"headlight_drl_main_{tag}", drl_grid, mats["led_headlight"],
        solidify=0.012, bevel=0.002, flip_normals=(side < 0), collection=col
    ))

    hook_grid = []
    for i in range(7):
        t = i / 6.0
        x = side * lerp(0.56, 0.44, t)
        y = lerp(2.125, 2.175, t)
        zb = lerp(0.486, 0.432, t)
        hook_grid.append([(x, y, zb - 0.007), (x, y, zb + 0.007)])
    parts.append(_make_grid_mesh(
        f"headlight_drl_hook_{tag}", hook_grid, mats["led_headlight"],
        solidify=0.010, bevel=0.002, flip_normals=(side > 0), collection=col
    ))

    for p_idx, (px, py, pz) in enumerate([(0.56, 2.09, 0.495), (0.71, 1.97, 0.530)]):
        xa, xb = side * (px - 0.026), side * (px + 0.026)
        p0, p1 = min(xa, xb), max(xa, xb)
        pts = [
            (p0, py - 0.03, pz - 0.016), (p1, py - 0.03, pz - 0.016),
            (p1, py + 0.012, pz - 0.016), (p0, py + 0.012, pz - 0.016),
            (p0, py - 0.03, pz + 0.016), (p1, py - 0.03, pz + 0.016),
            (p1, py + 0.012, pz + 0.016), (p0, py + 0.012, pz + 0.016),
        ]
        parts.append(_make_box_bevel(f"headlight_proj_{tag}_{p_idx}", pts, mats["led_headlight"], bevel=0.004, collection=col))

    lens_grid = []
    for i in range(12):
        t = i / 11.0
        x_in = side * lerp(0.41, 0.85, t)
        y_c = lerp(2.155, 1.855, t)
        z_c = lerp(0.448, 0.548, t)
        row = [(x_in + side * lerp(-0.035, 0.042, j / 3.0), y_c + 0.004, z_c + lerp(-0.024, 0.024, j / 3.0)) for j in range(4)]
        lens_grid.append(row)
    parts.append(_make_grid_mesh(
        f"headlight_lens_{tag}", lens_grid, mats["headlight_lens"],
        solidify=0.004, bevel=0.001, flip_normals=(side < 0), collection=col
    ))

    obj = _join_objects(parts, f"car_front_bumper_{tag}", col)
    set_origin_to_point(obj, (side * 0.48, 2.02, 0.36))
    return obj


def build_front_fender(side, mats, col):
    """Build left/right front fender with concentric circular wheel-arch topology.
    Rear edge at Y=0.73 matches `door_seam_profile(0.73, v)` EXACTLY (zero gap!)."""
    tag = "R" if side > 0 else "L"
    parts = []

    n_theta = 30
    n_rad = 10
    grid = []
    th_start = math.radians(-16.0)
    th_end = math.radians(196.0)

    for i in range(n_theta):
        u = i / (n_theta - 1)
        th = lerp(th_start, th_end, u)
        ct, st = math.cos(th), math.sin(th)

        # Inner circular wheel arch cutout
        y_in = FRONT_AXLE_Y + FRONT_ARCH_R * ct
        z_in = max(0.14, FRONT_WHEEL_R + FRONT_ARCH_R * st)
        x_in = belt_x(clamp(y_in, 0.73, 1.94)) + 0.010 * max(0.0, st)

        # Outer boundary: meets front bumper (u<0.22), hood seam (0.22..0.72), door front edge (0.72..1.0)!
        if u < 0.22:
            k = u / 0.22
            y_out = lerp(1.76, 1.88, k)
            z_out = lerp(0.19, 0.585, k)
            x_out = lerp(0.975, 0.84, k)
        elif u < 0.72:
            k = (u - 0.22) / 0.50
            y_out = lerp(1.88, 0.73, k)
            # Sweeps smoothly along hood seam up to cowl/A-pillar base
            z_hood = min(belt_z(y_out) - 0.015 * smoothstep((y_out - 0.87) / 0.8), center_z(y_out) + 0.025)
            z_out = lerp(0.585, belt_z(0.73), smoothstep(k)) if y_out < 0.90 else max(z_hood, lerp(0.585, 0.80, k))
            x_out = lerp(cabin_x(y_out) + 0.006, belt_x(0.73) + 0.026, smoothstep((k - 0.80) / 0.20))
        else:
            # EXACT match to door front seam at Y = 0.73!
            k = (u - 0.72) / 0.28  # 0=top beltline, 1=bottom sill
            v_seam = 1.0 - k
            y_out = 0.73
            x_out, z_out = door_seam_profile(0.73, v_seam)

        row = []
        for j in range(n_rad):
            v = j / (n_rad - 1)
            y = lerp(y_in, y_out, v)
            z_lin = lerp(z_in, z_out, v)
            # Smoothly taper bulge to 0 at v=1 so door seam is 100% flush!
            crown_z = 0.058 * math.sin(v * math.pi) * max(0.0, st) * (1.0 - smoothstep((u - 0.68) / 0.12))
            flare_x = 0.032 * math.sin(v * math.pi) * (0.35 + 0.65 * max(0.0, st))
            x = lerp(x_in, x_out, v ** 1.08) + flare_x
            z = z_lin + crown_z
            row.append((side * x, y, z))
        grid.append(row)

    parts.append(_make_grid_mesh(
        f"fender_F{tag}_outer", grid, mats["car_paint_crimson"],
        solidify=0.016, bevel=0.004, flip_normals=(side > 0), collection=col
    ))

    # Flush cowl bridge filling neatly between hood corner, fender, and A-pillar base
    cowl_grid = []
    for i in range(8):
        u = i / 7.0
        y = lerp(0.74, 1.04, u)
        x_in = cabin_x(y) - 0.005
        x_out = belt_x(y) - 0.010
        z_in = center_z(y) - 0.012
        z_out = min(belt_z(y) - 0.014, center_z(y) + 0.008)
        row = []
        for j in range(5):
            v = j / 4.0
            row.append((side * lerp(x_in, x_out, v), y, lerp(z_in, z_out, v)))
        cowl_grid.append(row)
    parts.append(_make_grid_mesh(
        f"fender_F{tag}_cowl", cowl_grid, mats["car_paint_crimson"],
        solidify=0.012, bevel=0.003, flip_normals=(side < 0), collection=col
    ))

    # Rolled inner dark carbon wheel-well arch liner
    liner_grid = []
    for i in range(n_theta):
        u = i / (n_theta - 1)
        th = lerp(th_start, th_end, u)
        ct, st = math.cos(th), math.sin(th)
        y_a = FRONT_AXLE_Y + FRONT_ARCH_R * ct
        z_a = max(0.14, FRONT_WHEEL_R + FRONT_ARCH_R * st)
        x_outer = belt_x(clamp(y_a, 0.73, 1.94)) + 0.005
        row = [(side * lerp(x_outer, 0.64, j / 3.0), y_a, z_a) for j in range(4)]
        liner_grid.append(row)
    parts.append(_make_grid_mesh(
        f"fender_F{tag}_liner", liner_grid, mats["chassis_black"],
        solidify=0.010, bevel=0.0, flip_normals=(side < 0), collection=col
    ))

    obj = _join_objects(parts, f"car_fender_F{tag}", col)
    set_origin_to_point(obj, (side * 0.88, 1.36, 0.64))
    return obj


def build_door(side, mats, col):
    """Build left/right sculpted scissor door seamlessly meeting the front fender at Y=0.725
    and tapering smoothly back into the mid-engine side air intake cove at Y=-0.56!"""
    tag = "R" if side > 0 else "L"
    parts = []

    # 1. Painted door body panel (Y from -0.56 to +0.725)
    nu, nv = 24, 14
    grid = []
    for i in range(nu):
        u = i / (nu - 1)  # 0=rear (-0.56), 1=front (+0.725)
        y = lerp(-0.56, 0.725, u)

        row = []
        for j in range(nv):
            v = j / (nv - 1)
            x_base, z = door_seam_profile(y, v)
            # Sculpted Lamborghini/McLaren side air-intake cove carving cleanly inward near rear of door!
            # Fades to 0 smoothly at u=1 (front fender seam) so front seam is 100% flush!
            cove_u = (1.0 - smoothstep((u - 0.05) / 0.75))
            cove_v = math.exp(-(((v - 0.45) / 0.27) ** 2))
            cove_depth = 0.088 * cove_u * cove_v
            # Sweep trailing edge cleanly back slightly at the top for dynamic coupe styling
            y_mod = y - 0.06 * (1.0 - u) * (1.0 - v)
            row.append((side * (x_base - cove_depth), y_mod, z))
        grid.append(row)

    parts.append(_make_grid_mesh(
        f"door_{tag}_body", grid, mats["car_paint_crimson"],
        solidify=0.018, bevel=0.004, flip_normals=(side < 0), collection=col
    ))

    # 2. Frameless tinted side door window — meets A-pillar cleanly all the way to Y=0.80!
    nu_g, nv_g = 18, 8
    g_grid = []
    for i in range(nu_g):
        u = i / (nu_g - 1)  # 0=B-pillar rear (-0.54), 1=A-pillar front (+0.74)
        y_bot = lerp(-0.54, 0.74, u)
        # Window top sweeps along roof rail from -0.52 up to A-pillar +0.06 and down A-pillar to +0.74!
        if u < 0.70:
            k = u / 0.70
            y_top = lerp(-0.52, 0.06, k)
        else:
            k = (u - 0.70) / 0.30
            y_top = lerp(0.06, 0.74, k)
        z_b = belt_z(y_bot) - 0.004
        z_t = center_z(y_top) - 0.024
        x_b = belt_x(y_bot) - 0.010
        x_t = cabin_x(y_top) - 0.006

        row = []
        for j in range(nv_g):
            v = j / (nv_g - 1)
            y = lerp(y_bot, y_top, v)
            z = lerp(z_b, z_t, v) + 0.012 * math.sin(v * math.pi)
            x = lerp(x_b, x_t, v ** 0.94) + 0.016 * math.sin(v * math.pi)
            row.append((side * x, y, z))
        g_grid.append(row)

    parts.append(_make_grid_mesh(
        f"door_{tag}_glass", g_grid, mats["tinted_glass"],
        solidify=0.008, bevel=0.002, flip_normals=(side < 0), collection=col
    ))

    # 3. Sculpted aerodynamic carbon-stalk wing mirror
    sx0, sx1 = side * 0.93, side * 1.09
    xa, xb = min(sx0, sx1), max(sx0, sx1)
    stalk_pts = [
        (xa, 0.48, 0.79), (xb, 0.43, 0.84), (xb, 0.49, 0.84), (xa, 0.56, 0.79),
        (xa, 0.48, 0.81), (xb, 0.43, 0.862), (xb, 0.49, 0.862), (xa, 0.56, 0.81),
    ]
    parts.append(_make_box_bevel(f"mirror_stalk_{tag}", stalk_pts, mats["carbon_fiber"], bevel=0.003, collection=col))

    mx0, mx1 = side * 1.05, side * 1.18
    ma, mb = min(mx0, mx1), max(mx0, mx1)
    pod_pts = [
        (ma, 0.39, 0.835), (mb, 0.36, 0.845), (mb, 0.49, 0.850), (ma, 0.53, 0.840),
        (ma, 0.40, 0.895), (mb, 0.38, 0.892), (mb, 0.47, 0.892), (ma, 0.51, 0.900),
    ]
    parts.append(_make_box_bevel(f"mirror_pod_{tag}", pod_pts, mats["car_paint_crimson"], bevel=0.008, collection=col))

    obj = _join_objects(parts, f"car_door_{tag}", col)
    set_origin_to_point(obj, (side * 0.92, 0.65, 0.72))
    return obj


def build_side_skirt(side, mats, col):
    """Build glossy carbon fiber aerodynamic rocker skirt seamlessly spanning wheel-to-wheel."""
    tag = "R" if side > 0 else "L"
    parts = []
    nu, nv = 20, 6
    grid = []
    for i in range(nu):
        u = i / (nu - 1)
        y = lerp(-0.92, 0.95, u)
        x_s = sill_x(y) + 0.015
        row = []
        for j in range(nv):
            v = j / (nv - 1)
            if v < 0.45:
                k = v / 0.45
                x = lerp(x_s - 0.14, x_s + 0.018, k)
                z = lerp(0.115, 0.125, k)
            else:
                k = (v - 0.45) / 0.55
                x = lerp(x_s + 0.018, x_s - 0.022, k)
                z = lerp(0.125, 0.268, k)
            row.append((side * x, y, z))
        grid.append(row)

    parts.append(_make_grid_mesh(
        f"skirt_{tag}_blade", grid, mats["carbon_fiber"],
        solidify=0.015, bevel=0.003, flip_normals=(side < 0), collection=col
    ))

    # Swept rear aero winglet strake ahead of rear tire
    xa, xb = side * 0.975, side * 1.015
    x0, x1 = min(xa, xb), max(xa, xb)
    fin_pts = [
        (x0, -0.90, 0.12), (x1, -0.90, 0.12), (x1, -0.62, 0.12), (x0, -0.62, 0.12),
        (x0, -0.90, 0.31), (x1, -0.90, 0.29), (x1, -0.68, 0.23), (x0, -0.68, 0.23),
    ]
    parts.append(_make_box_bevel(f"skirt_fin_{tag}", fin_pts, mats["carbon_fiber"], bevel=0.003, collection=col))

    obj = _join_objects(parts, f"car_skirt_{tag}", col)
    set_origin_to_point(obj, (side * 0.95, 0.02, 0.19))
    return obj


def build_side_intake(side, mats, col):
    """Build seamless sculpted carbon mid-engine side air-intake scoop & splitter vane
    connecting the door cove cleanly into the muscular rear haunch!"""
    tag = "R" if side > 0 else "L"
    parts = []

    # Sculpted curved carbon intake throat nestled cleanly between door (-0.56) and rear quarter (-0.86)
    nu, nv = 14, 10
    grid = []
    for i in range(nu):
        u = i / (nu - 1)  # 0=bottom sill, 1=beltline
        y_front = lerp(-0.62, -0.55, u)
        y_back = lerp(-0.88, -0.78, u)
        x_front, z = door_seam_profile(y_front, u)
        x_back, _ = door_seam_profile(y_back, u)
        row = []
        for j in range(nv):
            v = j / (nv - 1)  # 0=deep inner intake throat, 1=outer flared scoop lip
            y = lerp(y_front, y_back, v)
            # Sweeps smoothly from recessed door cove (-0.09 inward) out to rear haunch flare!
            x_in = x_front - 0.125 * math.sin(u * math.pi)
            x_out = x_back + 0.006 * math.sin(u * math.pi)
            x = lerp(x_in, x_out, smoothstep(v))
            row.append((side * x, y, z))
        grid.append(row)

    parts.append(_make_grid_mesh(
        f"intake_{tag}_scoop", grid, mats["carbon_fiber"],
        solidify=0.016, bevel=0.003, flip_normals=(side < 0), collection=col
    ))

    # Gloss crimson painted upper intake boomerang blade framing the top of the scoop
    blade_grid = []
    for i in range(10):
        u = i / 9.0
        y = lerp(-0.82, -0.54, u)
        x_b, z_b = door_seam_profile(y, 0.96)
        row = []
        for j in range(4):
            v = j / 3.0
            row.append((side * lerp(x_b - 0.04, x_b + 0.015, v), y, lerp(z_b - 0.04, z_b + 0.015, v)))
        blade_grid.append(row)
    parts.append(_make_grid_mesh(
        f"intake_{tag}_brow", blade_grid, mats["car_paint_crimson"],
        solidify=0.015, bevel=0.003, flip_normals=(side < 0), collection=col
    ))

    # Horizontal carbon intake aero splitter vane recessed inside the scoop
    xa, xb = side * 0.85, side * 0.975
    x0, x1 = min(xa, xb), max(xa, xb)
    vane = [
        (x0, -0.84, 0.54), (x1, -0.80, 0.54), (x1, -0.58, 0.56), (x0, -0.58, 0.56),
        (x0, -0.84, 0.562), (x1, -0.80, 0.562), (x1, -0.58, 0.582), (x0, -0.58, 0.582),
    ]
    parts.append(_make_box_bevel(f"intake_vane_{tag}", vane, mats["carbon_fiber"], bevel=0.002, collection=col))

    # Recessed dark radiator grille deep inside intake (never sticks out!)
    rad = [
        (side * 0.84 if side > 0 else side * 0.88, -0.86, 0.27),
        (side * 0.88 if side > 0 else side * 0.84, -0.86, 0.27),
        (side * 0.88 if side > 0 else side * 0.84, -0.58, 0.27),
        (side * 0.84 if side > 0 else side * 0.88, -0.58, 0.27),
        (side * 0.84 if side > 0 else side * 0.88, -0.86, 0.86),
        (side * 0.88 if side > 0 else side * 0.84, -0.86, 0.86),
        (side * 0.88 if side > 0 else side * 0.84, -0.58, 0.86),
        (side * 0.84 if side > 0 else side * 0.88, -0.58, 0.86),
    ]
    parts.append(_make_box_bevel(f"intake_rad_{tag}", rad, mats["chassis_black"], bevel=0.002, collection=col))

    obj = _join_objects(parts, f"car_intake_{tag}", col)
    set_origin_to_point(obj, (side * 0.94, -0.70, 0.56))
    return obj


def build_roof_canopy(mats, col):
    """Build steeply raked wraparound windshield, double-bubble roof, flush A-pillars,
    tinted rear quarter windows, and sweeping crimson flying buttresses."""
    parts = []

    # 1. Steeply raked wraparound windshield glass
    nu, nv = 18, 22
    w_grid = []
    for i in range(nu):
        u = i / (nu - 1)
        y_c = lerp(0.06, 0.88, u)
        z_c = center_z(y_c)
        x_w = cabin_x(y_c) - 0.022
        row = []
        for j in range(nv):
            s = (j / (nv - 1) - 0.5) * 2.0
            sa = abs(s)
            y = y_c - 0.13 * (sa ** 2) * (1.0 - 0.25 * u)
            z = z_c - 0.032 * (sa ** 2)
            row.append((s * x_w, y, z))
        w_grid.append(row)

    parts.append(_make_grid_mesh(
        "canopy_windshield", w_grid, mats["tinted_glass"],
        solidify=0.010, bevel=0.002, collection=col
    ))

    # 2. Double-bubble painted crimson roof panel
    nu_r, nv_r = 14, 22
    r_grid = []
    for i in range(nu_r):
        u = i / (nu_r - 1)
        y_c = lerp(-0.62, 0.08, u)
        z_c = center_z(y_c)
        x_w = cabin_x(y_c) - 0.008
        row = []
        for j in range(nv_r):
            s = (j / (nv_r - 1) - 0.5) * 2.0
            sa = abs(s)
            bubble = 0.012 * math.sin(sa * math.pi) * math.sin(u * math.pi)
            z = z_c - 0.030 * (sa ** 2) + bubble
            y = y_c - 0.055 * (sa ** 2)
            row.append((s * x_w, y, z))
        r_grid.append(row)

    parts.append(_make_grid_mesh(
        "canopy_roof", r_grid, mats["car_paint_crimson"],
        solidify=0.018, bevel=0.004, collection=col
    ))

    # 3. Flush carbon A-pillars, sleek tinted B/C quarter windows & sweeping crimson flying buttresses!
    for side in (-1, 1):
        # A-pillar seamlessly linking windshield edge down to fender cowl!
        ap_grid = []
        for i in range(14):
            u = i / 13.0
            y_c = lerp(0.06, 0.87, u)
            x_e = cabin_x(y_c)
            z_e = center_z(y_c) - 0.028
            row = []
            for j in range(5):
                v = j / 4.0
                row.append((side * lerp(x_e - 0.042, x_e + 0.038, v),
                            y_c - 0.125 * (1.0 - 0.25 * u),
                            z_e - 0.018 * v))
            ap_grid.append(row)
        parts.append(_make_grid_mesh(
            f"canopy_apillar_{side}", ap_grid, mats["carbon_fiber"],
            solidify=0.022, bevel=0.003, flip_normals=(side < 0), collection=col
        ))

        # Tinted rear quarter-window panel closing the triangular gap behind the door glass!
        qw_grid = []
        for i in range(10):
            u = i / 9.0
            y = lerp(-1.25, -0.50, u)
            z_bot = belt_z(y) - 0.015
            z_top = center_z(y) - 0.025
            x_bot = belt_x(y) - 0.08
            x_top = cabin_x(y) - 0.01
            row = []
            for j in range(5):
                v = j / 4.0
                row.append((side * lerp(x_bot, x_top, v), y, lerp(z_bot, z_top, v)))
            qw_grid.append(row)
        parts.append(_make_grid_mesh(
            f"canopy_qwindow_{side}", qw_grid, mats["tinted_glass"],
            solidify=0.010, bevel=0.002, flip_normals=(side < 0), collection=col
        ))

        # Rear crimson flying buttress sweeping gracefully from roof back to tail haunch
        fb_grid = []
        for i in range(16):
            u = i / 15.0
            y = lerp(-2.06, -0.54, u)
            z_top = center_z(y) - 0.010
            x_in = cabin_x(y) - 0.04
            x_out = lerp(belt_x(y) - 0.14, cabin_x(y) + 0.05, smoothstep(u))
            row = []
            for j in range(5):
                v = j / 4.0
                x = lerp(x_in, x_out, v)
                z = z_top - 0.040 * (v ** 1.4)
                row.append((side * x, y, z))
            fb_grid.append(row)
        parts.append(_make_grid_mesh(
            f"canopy_buttress_{side}", fb_grid, mats["car_paint_crimson"],
            solidify=0.022, bevel=0.004, flip_normals=(side < 0), collection=col
        ))

    obj = _join_objects(parts, "car_roof_canopy", col)
    set_origin_to_point(obj, (0.0, -0.25, 1.05))
    return obj


def build_rear_quarter(side, mats, col):
    """Build muscular rear haunch with concentric rear wheel-arch topology,
    seamless rear tail wraparound, and razor-sharp recessed LED blade taillights!"""
    tag = "R" if side > 0 else "L"
    parts = []

    n_theta = 30
    n_rad = 10
    grid = []
    th_start = math.radians(-16.0)
    th_end = math.radians(196.0)

    for i in range(n_theta):
        u = i / (n_theta - 1)
        th = lerp(th_start, th_end, u)
        ct, st = math.cos(th), math.sin(th)

        y_in = REAR_AXLE_Y + REAR_ARCH_R * ct
        z_in = max(0.14, REAR_WHEEL_R + REAR_ARCH_R * st)
        x_in = belt_x(clamp(y_in, -2.26, -0.60)) + 0.015 * max(0.0, st)

        if u < 0.24:
            # Front edge meeting side intake cleanly
            k = u / 0.24
            y_out = lerp(-0.88, -0.76, k)
            x_out, z_out = door_seam_profile(y_out, k)
        elif u < 0.74:
            # Upper haunch crest sweeping along flying buttress to sharp Kammback tail
            k = (u - 0.24) / 0.50
            y_out = lerp(-0.76, -2.24, k)
            z_out = lerp(belt_z(-0.76), 0.855, k) + 0.048 * math.sin(k * math.pi)
            x_out = lerp(0.82, 0.78, k)
        else:
            # Rear tail outer corner curving cleanly down into rear bumper
            k = (u - 0.74) / 0.26
            y_out = lerp(-2.24, -2.18, k)
            z_out = lerp(0.855, 0.26, k)
            x_out = lerp(0.82, 0.88, smoothstep(k))

        row = []
        for j in range(n_rad):
            v = j / (n_rad - 1)
            y = lerp(y_in, y_out, v)
            z_lin = lerp(z_in, z_out, v)
            crown_z = 0.070 * math.sin(v * math.pi) * (0.25 + 0.75 * max(0.0, st))
            flare_x = 0.044 * math.sin(v * math.pi) * (0.35 + 0.65 * max(0.0, st))
            x = lerp(x_in, x_out, v ** 1.1) + flare_x
            z = z_lin + crown_z
            row.append((side * x, y, z))
        grid.append(row)

    parts.append(_make_grid_mesh(
        f"rear_quarter_{tag}_outer", grid, mats["car_paint_crimson"],
        solidify=0.018, bevel=0.004, flip_normals=(side > 0), collection=col
    ))

    # Sculpted rear upper tail deck lip & razor-thin glowing LED taillight blade
    # (kept strictly within the haunch outer profile X in [0.58, 0.86] so zero bar protrudes between knees in Robot Mode!)
    tail_top = []
    for i in range(8):
        u = i / 7.0
        x = side * lerp(0.56, 0.85, u)
        y_rear = lerp(-2.25, -2.21, u ** 1.4)
        row = [
            (x, y_rear + 0.14, lerp(0.850, 0.865, u)),
            (x, y_rear,        lerp(0.842, 0.855, u)),
            (x, y_rear + 0.01, lerp(0.795, 0.805, u)),
        ]
        tail_top.append(row)
    parts.append(_make_grid_mesh(
        f"rear_tail_lip_{tag}", tail_top, mats["car_paint_crimson"],
        solidify=0.016, bevel=0.003, flip_normals=(side > 0), collection=col
    ))

    cav_grid = []
    for i in range(8):
        u = i / 7.0
        x = side * lerp(0.56, 0.86, u)
        y_c = lerp(-2.20, -2.17, u ** 1.4)
        cav_grid.append([(x, y_c, 0.61), (x, y_c, 0.795)])
    parts.append(_make_grid_mesh(
        f"rear_taillight_cavity_{tag}", cav_grid, mats["chassis_black"],
        solidify=0.014, bevel=0.002, flip_normals=(side > 0), collection=col
    ))

    # Outer half of LED taillight blade + diagonal chevron slash on rear haunch
    blade_grid = []
    for i in range(8):
        u = i / 7.0
        x = side * lerp(0.56, 0.82, u)
        y_b = lerp(-2.225, -2.202, u ** 1.4)
        z_mid = lerp(0.742, 0.752, u)
        blade_grid.append([(x, y_b, z_mid - 0.008), (x, y_b, z_mid + 0.008)])
    parts.append(_make_grid_mesh(
        f"taillight_blade_{tag}", blade_grid, mats["led_taillight"],
        solidify=0.014, bevel=0.002, flip_normals=(side > 0), collection=col
    ))

    slash_grid = []
    for i in range(8):
        u = i / 7.0
        x = side * lerp(0.70, 0.82, u)
        y_b = lerp(-2.215, -2.200, u)
        z_mid = lerp(0.655, 0.748, u)
        slash_grid.append([(x - side * 0.007, y_b, z_mid), (x + side * 0.007, y_b, z_mid)])
    parts.append(_make_grid_mesh(
        f"taillight_slash_{tag}", slash_grid, mats["led_taillight"],
        solidify=0.012, bevel=0.002, flip_normals=(side > 0), collection=col
    ))

    # Inner dark rear wheel-well arch liner
    liner_grid = []
    for i in range(n_theta):
        u = i / (n_theta - 1)
        th = lerp(th_start, th_end, u)
        ct, st = math.cos(th), math.sin(th)
        y_a = REAR_AXLE_Y + REAR_ARCH_R * ct
        z_a = max(0.14, REAR_WHEEL_R + REAR_ARCH_R * st)
        x_outer = belt_x(clamp(y_a, -2.26, -0.60)) + 0.008
        row = [(side * lerp(x_outer, 0.56, j / 3.0), y_a, z_a) for j in range(4)]
        liner_grid.append(row)
    parts.append(_make_grid_mesh(
        f"rear_quarter_{tag}_liner", liner_grid, mats["chassis_black"],
        solidify=0.010, bevel=0.0, flip_normals=(side < 0), collection=col
    ))

    obj = _join_objects(parts, f"car_rear_quarter_{tag}", col)
    set_origin_to_point(obj, (side * 0.88, -1.42, 0.64))
    return obj


def build_rear_decklid_and_wing(mats, col):
    """Build louvered mid-engine glass cover, sculpted twin-bank V10 engine bay,
    and sleek active swan-neck carbon rear wing."""
    deck_parts = []

    for k in range(5):
        y0 = -0.64 - k * 0.27
        y1 = y0 - 0.20
        z0 = center_z(y0) - 0.014
        z1 = center_z(y1) - 0.026
        xw = lerp(0.50, 0.44, k / 4.0)
        pts = [
            (-xw, y1, z1 - 0.010), (xw, y1, z1 - 0.010), (xw, y0, z0 - 0.014), (-xw, y0, z0 - 0.014),
            (-xw, y1, z1 + 0.004), (xw, y1, z1 + 0.004), (xw, y0, z0 + 0.006), (-xw, y0, z0 + 0.006),
        ]
        deck_parts.append(_make_box_bevel(f"deck_louver_{k}", pts, mats["tinted_glass"], bevel=0.003, collection=col))

        for side in (-1, 1):
            ra, rb = side * (xw - 0.01), side * (xw + 0.065)
            x0, x1 = min(ra, rb), max(ra, rb)
            rpts = [
                (x0, y1 - 0.04, z1 - 0.018), (x1, y1 - 0.04, z1 - 0.018),
                (x1, y0 + 0.04, z0 - 0.018), (x0, y0 + 0.04, z0 - 0.018),
                (x0, y1 - 0.04, z1 + 0.010), (x1, y1 - 0.04, z1 + 0.010),
                (x1, y0 + 0.04, z0 + 0.010), (x0, y0 + 0.04, z0 + 0.010),
            ]
            deck_parts.append(_make_box_bevel(f"deck_rail_{k}_{side}", rpts, mats["carbon_fiber"], bevel=0.003, collection=col))

    for side in (-1, 1):
        ea, eb = side * 0.08, side * 0.27
        x0, x1 = min(ea, eb), max(ea, eb)
        bank = [
            (x0, -1.80, 0.64), (x1, -1.80, 0.64), (x1, -0.78, 0.72), (x0, -0.78, 0.72),
            (x0, -1.80, 0.75), (x1, -1.80, 0.75), (x1, -0.78, 0.85), (x0, -0.78, 0.85),
        ]
        deck_parts.append(_make_box_bevel(f"v10_bank_{side}", bank, mats["brushed_titanium"], bevel=0.006, collection=col))

        ca, cb = side * 0.26, side * 0.34
        c0, c1 = min(ca, cb), max(ca, cb)
        cam = [
            (c0, -1.76, 0.66), (c1, -1.76, 0.66), (c1, -0.84, 0.73), (c0, -0.84, 0.73),
            (c0, -1.76, 0.74), (c1, -1.76, 0.74), (c1, -0.84, 0.81), (c0, -0.84, 0.81),
        ]
        deck_parts.append(_make_box_bevel(f"v10_cam_{side}", cam, mats["car_paint_crimson"], bevel=0.004, collection=col))

    glow_bar = [
        (-0.04, -1.72, 0.68), (0.04, -1.72, 0.68), (0.04, -0.86, 0.76), (-0.04, -0.86, 0.76),
        (-0.04, -1.72, 0.73), (0.04, -1.72, 0.73), (0.04, -0.86, 0.81), (-0.04, -0.86, 0.81),
    ]
    deck_parts.append(_make_box_bevel("v10_glow_strip", glow_bar, mats["engine_glow_amber"], bevel=0.002, collection=col))

    # Center rear tail lip, dark taillight fascia & center crimson LED lightbar (belongs to decklid
    # so car tail stays 100% full-width AND robot lumbar pack glows crimson with ZERO knee-bar!)
    c_top = []
    for i in range(14):
        s = (i / 13.0 - 0.5) * 2.0
        x = s * 0.56
        y_r = lerp(-2.27, -2.248, abs(s) ** 1.6)
        c_top.append([(x, y_r + 0.16, 0.850), (x, y_r, 0.840), (x, y_r + 0.01, 0.795)])
    deck_parts.append(_make_grid_mesh("center_tail_lip", c_top, mats["car_paint_crimson"], solidify=0.016, bevel=0.003, collection=col))

    c_cav = [[((i / 11.0 - 0.5) * 1.12, -2.215, 0.61), ((i / 11.0 - 0.5) * 1.12, -2.215, 0.795)] for i in range(12)]
    deck_parts.append(_make_grid_mesh("center_taillight_cav", c_cav, mats["chassis_black"], solidify=0.014, bevel=0.002, collection=col))

    c_bar = []
    for i in range(16):
        s = (i / 15.0 - 0.5) * 2.0
        x = s * 0.56
        y_b = lerp(-2.248, -2.225, abs(s) ** 1.6)
        zm = lerp(0.730, 0.742, abs(s))
        c_bar.append([(x, y_b, zm - 0.008), (x, y_b, zm + 0.008)])
    deck_parts.append(_make_grid_mesh("center_taillight_bar", c_bar, mats["led_taillight"], solidify=0.014, bevel=0.002, collection=col))

    deck_obj = _join_objects(deck_parts, "car_rear_decklid", col)
    set_origin_to_point(deck_obj, (0.0, -1.25, 0.86))

    # Active Swan-Neck Carbon Rear Wing with slim sculpted aero endplates
    wing_parts = []
    nu_w, nv_w = 24, 6
    w_grid = []
    for i in range(nu_w):
        s = (i / (nu_w - 1) - 0.5) * 2.0
        sa = abs(s)
        x = s * 0.88
        y_lead = -2.04 - 0.08 * (sa ** 1.5)
        y_trail = -2.27 - 0.04 * (sa ** 1.5)
        z_curve = 1.020 - 0.032 * (sa ** 2)
        row = []
        for j in range(nv_w):
            v = j / (nv_w - 1)
            y = lerp(y_lead, y_trail, v)
            z = z_curve + 0.022 * v - 0.014 * math.sin(v * math.pi)
            row.append((x, y, z))
        w_grid.append(row)
    wing_parts.append(_make_grid_mesh(
        "wing_blade", w_grid, mats["carbon_fiber"],
        solidify=0.015, bevel=0.003, collection=col
    ))

    for side in (-1, 1):
        xa, xb = side * 0.875, side * 0.892
        x0, x1 = min(xa, xb), max(xa, xb)
        ep = [
            (x0, -2.30, 0.945), (x1, -2.30, 0.945), (x1, -2.10, 0.960), (x0, -2.10, 0.960),
            (x0, -2.29, 1.035), (x1, -2.29, 1.035), (x1, -2.12, 1.015), (x0, -2.12, 1.015),
        ]
        wing_parts.append(_make_box_bevel(f"wing_endplate_{side}", ep, mats["car_paint_crimson"], bevel=0.002, collection=col))

        pa, pb = side * 0.34, side * 0.368
        p0, p1 = min(pa, pb), max(pa, pb)
        pylon = [
            (p0, -2.14, 0.83), (p1, -2.14, 0.83), (p1, -1.98, 0.83), (p0, -1.98, 0.83),
            (p0, -2.20, 1.01), (p1, -2.20, 1.01), (p1, -2.08, 1.01), (p0, -2.08, 1.01),
        ]
        wing_parts.append(_make_box_bevel(f"wing_pylon_{side}", pylon, mats["dark_gunmetal"], bevel=0.003, collection=col))

    wing_obj = _join_objects(wing_parts, "car_rear_wing", col)
    set_origin_to_point(wing_obj, (0.0, -2.12, 0.94))
    return deck_obj, wing_obj


def build_rear_bumper_half(side, mats, col):
    """Build flush sculpted rear bumper half, sleek tucked carbon diffuser strakes,
    and twin heat-blued titanium exhaust tips (becomes Robot Armored Foot!)."""
    tag = "R" if side > 0 else "L"
    parts = []

    # 1. Flush sculpted rear lower bumper & diffuser contour
    nu, nv = 14, 8
    d_grid = []
    for i in range(nu):
        u = i / (nu - 1)
        x = side * lerp(0.005, 0.88, u)
        y_rear = lerp(-2.27, -2.18, u ** 1.6)
        row = []
        for j in range(nv):
            v = j / (nv - 1)
            if v < 0.55:
                k = v / 0.55
                y = lerp(-1.88, y_rear, k)
                z = lerp(0.135, 0.325, k ** 1.35)
            else:
                k = (v - 0.55) / 0.45
                y = lerp(y_rear, y_rear + 0.03, k)
                z = lerp(0.325, 0.615, k)
            row.append((x, y, z))
        d_grid.append(row)

    parts.append(_make_grid_mesh(
        f"rear_diffuser_{tag}", d_grid, mats["carbon_fiber"],
        solidify=0.016, bevel=0.003, flip_normals=(side < 0), collection=col
    ))

    # 2. Three sleek contoured diffuser fins tucked flush under the rear diffuser angle!
    for k, xf in enumerate((0.20, 0.44, 0.68)):
        xa, xb = side * (xf - 0.008), side * (xf + 0.008)
        x0, x1 = min(xa, xb), max(xa, xb)
        u_f = xf / 0.88
        yb = lerp(-2.26, -2.18, u_f ** 1.6)
        fin = [
            (x0, yb + 0.02, 0.145), (x1, yb + 0.02, 0.145), (x1, -1.88, 0.125), (x0, -1.88, 0.125),
            (x0, yb + 0.01, 0.315), (x1, yb + 0.01, 0.315), (x1, -1.90, 0.215), (x0, -1.90, 0.215),
        ]
        parts.append(_make_box_bevel(f"diffuser_fin_{tag}_{k}", fin, mats["carbon_fiber"], bevel=0.002, collection=col))

    # 3. Quad heat-blued titanium exhaust tips (2 per side, cleanly recessed in tail diffuser)
    for k, xe in enumerate((0.082, 0.215)):
        bm = bmesh.new()
        mesh = bpy.data.meshes.new(f"exhaust_{tag}_{k}_mesh")
        n_seg = 24
        r_out, r_in = 0.048, 0.040
        y0, y1 = -2.295, -2.14
        ring_o0, ring_o1, ring_i0, ring_i1 = [], [], [], []
        for s_i in range(n_seg):
            ang = 2.0 * math.pi * s_i / n_seg
            ca, sa = math.cos(ang), math.sin(ang)
            cx = side * xe
            cz = 0.49
            ring_o0.append(bm.verts.new((cx + r_out * ca, y0, cz + r_out * sa)))
            ring_o1.append(bm.verts.new((cx + r_out * ca, y1, cz + r_out * sa)))
            ring_i0.append(bm.verts.new((cx + r_in * ca, y0 + 0.004, cz + r_in * sa)))
            ring_i1.append(bm.verts.new((cx + r_in * ca, y1, cz + r_in * sa)))
        for s_i in range(n_seg):
            sn = (s_i + 1) % n_seg
            bm.faces.new((ring_o0[s_i], ring_o0[sn], ring_o1[sn], ring_o1[s_i]))
            bm.faces.new((ring_i0[s_i], ring_i1[s_i], ring_i1[sn], ring_i0[sn]))
            bm.faces.new((ring_o0[s_i], ring_i0[s_i], ring_i0[sn], ring_o0[sn]))
        bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
        for f in bm.faces:
            f.smooth = True
        bm.to_mesh(mesh)
        bm.free()
        eobj = bpy.data.objects.new(f"exhaust_{tag}_{k}", mesh)
        col.objects.link(eobj)
        eobj.data.materials.append(mats["heat_titanium"])
        parts.append(eobj)

    obj = _join_objects(parts, f"car_rear_bumper_{tag}", col)
    set_origin_to_point(obj, (side * 0.44, -2.16, 0.36))
    return obj


def build_underbody_and_cockpit(mats, col):
    """Build dark carbon underbody floor pan & detailed dark cockpit interior."""
    parts = []

    pts_floor = [
        (-0.84, -1.92, 0.12), (0.84, -1.92, 0.12), (0.82, 1.82, 0.12), (-0.82, 1.82, 0.12),
        (-0.84, -1.92, 0.19), (0.84, -1.92, 0.19), (0.82, 1.82, 0.19), (-0.82, 1.82, 0.19),
    ]
    parts.append(_make_box_bevel("car_floor_pan", pts_floor, mats["chassis_black"], bevel=0.01, collection=col))

    pts_fw = [
        (-0.74, 0.72, 0.18), (0.74, 0.72, 0.18), (0.74, 0.84, 0.18), (-0.74, 0.84, 0.18),
        (-0.66, 0.72, 0.73), (0.66, 0.72, 0.73), (0.66, 0.84, 0.73), (-0.66, 0.84, 0.73),
    ]
    parts.append(_make_box_bevel("car_firewall", pts_fw, mats["chassis_black"], bevel=0.01, collection=col))

    pts_rw = [
        (-0.74, -0.68, 0.18), (0.74, -0.68, 0.18), (0.74, -0.52, 0.18), (-0.74, -0.52, 0.18),
        (-0.62, -0.68, 0.90), (0.62, -0.68, 0.90), (0.62, -0.52, 0.90), (-0.62, -0.52, 0.90),
    ]
    parts.append(_make_box_bevel("car_rear_bulkhead", pts_rw, mats["chassis_black"], bevel=0.01, collection=col))

    dash = [
        (-0.64, 0.42, 0.56), (0.64, 0.42, 0.56), (0.66, 0.76, 0.56), (-0.66, 0.76, 0.56),
        (-0.62, 0.44, 0.73), (0.62, 0.44, 0.73), (0.64, 0.76, 0.74), (-0.64, 0.76, 0.74),
    ]
    parts.append(_make_box_bevel("cockpit_dash", dash, mats["cockpit_alcantara"], bevel=0.025, collection=col))

    for side in (-1, 1):
        sx = side * 0.34
        cush = [
            (sx - 0.19, -0.35, 0.22), (sx + 0.19, -0.35, 0.22),
            (sx + 0.19, 0.14, 0.24), (sx - 0.19, 0.14, 0.24),
            (sx - 0.18, -0.35, 0.34), (sx + 0.18, -0.35, 0.34),
            (sx + 0.18, 0.14, 0.35), (sx - 0.18, 0.14, 0.35),
        ]
        parts.append(_make_box_bevel(f"seat_cush_{side}", cush, mats["cockpit_alcantara"], bevel=0.03, collection=col))
        back = [
            (sx - 0.19, -0.44, 0.30), (sx + 0.19, -0.44, 0.30),
            (sx + 0.19, -0.26, 0.30), (sx - 0.19, -0.26, 0.30),
            (sx - 0.15, -0.56, 0.92), (sx + 0.15, -0.56, 0.92),
            (sx + 0.15, -0.42, 0.92), (sx - 0.15, -0.42, 0.92),
        ]
        parts.append(_make_box_bevel(f"seat_back_{side}", back, mats["cockpit_alcantara"], bevel=0.035, collection=col))

    bm = bmesh.new()
    mesh = bpy.data.meshes.new("steering_wheel_mesh")
    n_seg = 24
    r_maj, r_min = 0.145, 0.016
    ring_verts = []
    for i in range(n_seg):
        a = 2.0 * math.pi * i / n_seg
        ca, sa = math.cos(a), math.sin(a)
        row = []
        for j in range(10):
            b = 2.0 * math.pi * j / 10
            cb, sb = math.cos(b), math.sin(b)
            rr = r_maj + r_min * cb
            x = -0.34 + rr * ca
            y = 0.34 + r_min * sb - 0.04 * sa
            z = 0.67 + rr * sa * 0.92
            row.append(bm.verts.new((x, y, z)))
        ring_verts.append(row)
    for i in range(n_seg):
        inext = (i + 1) % n_seg
        for j in range(10):
            jnext = (j + 1) % 10
            bm.faces.new((ring_verts[i][j], ring_verts[inext][j],
                          ring_verts[inext][jnext], ring_verts[i][jnext]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces:
        f.smooth = True
    bm.to_mesh(mesh)
    bm.free()
    sw = bpy.data.objects.new("steering_wheel", mesh)
    col.objects.link(sw)
    sw.data.materials.append(mats["carbon_fiber"])
    parts.append(sw)

    obj = _join_objects(parts, "car_chassis_tub", col)
    set_origin_to_point(obj, (0.0, 0.0, 0.45))
    return obj


def build_all_car_panels(mats, col):
    """Build and return dict of all articulated exotic supercar body panel objects."""
    panels = {}
    panels["car_front_bumper_L"] = build_front_bumper_half(-1, mats, col)
    panels["car_front_bumper_R"] = build_front_bumper_half(1, mats, col)
    panels["car_hood_L"] = build_hood_half(-1, mats, col)
    panels["car_hood_R"] = build_hood_half(1, mats, col)
    panels["car_fender_FL"] = build_front_fender(-1, mats, col)
    panels["car_fender_FR"] = build_front_fender(1, mats, col)
    panels["car_door_L"] = build_door(-1, mats, col)
    panels["car_door_R"] = build_door(1, mats, col)
    panels["car_skirt_L"] = build_side_skirt(-1, mats, col)
    panels["car_skirt_R"] = build_side_skirt(1, mats, col)
    panels["car_intake_L"] = build_side_intake(-1, mats, col)
    panels["car_intake_R"] = build_side_intake(1, mats, col)
    panels["car_roof_canopy"] = build_roof_canopy(mats, col)
    panels["car_rear_quarter_L"] = build_rear_quarter(-1, mats, col)
    panels["car_rear_quarter_R"] = build_rear_quarter(1, mats, col)
    deck, wing = build_rear_decklid_and_wing(mats, col)
    panels["car_rear_decklid"] = deck
    panels["car_rear_wing"] = wing
    panels["car_rear_bumper_L"] = build_rear_bumper_half(-1, mats, col)
    panels["car_rear_bumper_R"] = build_rear_bumper_half(1, mats, col)
    panels["car_chassis_tub"] = build_underbody_and_cockpit(mats, col)
    return panels
