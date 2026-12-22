"""High-detail forged alloy wheels, profiled treaded tires, ceramic brake rotors,
and 6-piston calipers for the exotic hypercar."""

import math
import bpy
import bmesh
from mathutils import Vector, Matrix

from src.car_panels import (
    FRONT_AXLE_Y, FRONT_WHEEL_R,
    REAR_AXLE_Y, REAR_WHEEL_R,
    _join_objects,
)


def _build_lathe_mesh(name, profile_rx, n_seg, material, col, smooth=True):
    """Revolve a 2D profile [(r, x_local), ...] around the local X axis!
    Local X = wheel axle (outward = +X for right side, -X for left side via sign).
    """
    mesh = bpy.data.meshes.new(name + "_mesh")
    bm = bmesh.new()
    rings = []
    for r, x in profile_rx:
        ring = []
        for i in range(n_seg):
            ang = 2.0 * math.pi * i / n_seg
            y = r * math.cos(ang)
            z = r * math.sin(ang)
            ring.append(bm.verts.new((x, y, z)))
        rings.append(ring)

    for k in range(len(rings) - 1):
        r0 = rings[k]
        r1 = rings[k + 1]
        for i in range(n_seg):
            inext = (i + 1) % n_seg
            bm.faces.new((r0[i], r0[inext], r1[inext], r1[i]))

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces:
        f.smooth = smooth
    bm.to_mesh(mesh)
    bm.free()
    obj = bpy.data.objects.new(name, mesh)
    col.objects.link(obj)
    obj.data.materials.append(material)
    return obj


def build_wheel_assembly(name_prefix, side, is_front, mats, col):
    """Build one complete forged wheel + tire + ceramic rotor + stationary gold caliper,
    positioned in world space at its exact axle center, with local origin at axle center.

    Returns (wheel_spin_obj, caliper_obj, axle_pos).
    """
    radius = FRONT_WHEEL_R if is_front else REAR_WHEEL_R
    width = 0.275 if is_front else 0.345
    hw = width * 0.5
    rim_r = radius * 0.725  # low-profile 20"/21" supercar rim!
    axle_x = side * (0.855 if is_front else 0.850)
    axle_y = FRONT_AXLE_Y if is_front else REAR_AXLE_Y
    axle_z = radius - 0.004  # 4mm loaded tire contact patch compression!
    axle_pos = Vector((axle_x, axle_y, axle_z))

    spin_parts = []

    # 1. Sculpted Performance Tire with rounded shoulder & 3 circumferential tread grooves
    # Profile loops from inner bead -> inner sidewall -> tread (with 3 grooves) -> outer sidewall -> outer bead
    t_prof = [
        (rim_r - 0.008, -hw * 0.90),
        (rim_r + 0.015, -hw * 0.98),
        (rim_r + (radius - rim_r) * 0.55, -hw * 1.02),
        (radius - 0.016, -hw * 0.96),
        (radius,         -hw * 0.82),
        # Groove 1
        (radius,         -hw * 0.48),
        (radius - 0.008, -hw * 0.44),
        (radius - 0.008, -hw * 0.36),
        (radius,         -hw * 0.32),
        # Center rib + Groove 2
        (radius,         -hw * 0.06),
        (radius - 0.009, -hw * 0.03),
        (radius - 0.009,  hw * 0.03),
        (radius,          hw * 0.06),
        # Groove 3
        (radius,          hw * 0.32),
        (radius - 0.008,  hw * 0.36),
        (radius - 0.008,  hw * 0.44),
        (radius,          hw * 0.48),
        (radius,          hw * 0.82),
        (radius - 0.016,  hw * 0.96),
        (rim_r + (radius - rim_r) * 0.55,  hw * 1.02),
        (rim_r + 0.015,   hw * 0.98),
        (rim_r - 0.008,   hw * 0.90),
        (rim_r - 0.018,  -hw * 0.90),
    ]
    spin_parts.append(_build_lathe_mesh(f"{name_prefix}_tire", t_prof, 48, mats["tire_rubber"], col))

    # 2. Deep-Concave Forged Alloy Barrel & Stepped Outer Rim Lip
    s = float(side)
    # Outer face is on side `s * hw`
    rim_prof = [
        (rim_r + 0.004,  s * hw * 0.93),
        (rim_r - 0.006,  s * hw * 0.97),
        (rim_r - 0.016,  s * hw * 0.91),
        (rim_r - 0.022,  s * hw * 0.62),
        (rim_r - 0.026, -s * hw * 0.85),
        (rim_r - 0.006, -s * hw * 0.92),
        (rim_r + 0.004, -s * hw * 0.88),
    ]
    spin_parts.append(_build_lathe_mesh(f"{name_prefix}_barrel", rim_prof, 48, mats["alloy_wheel"], col))

    # 3. Center Hub & Anodized Crimson Center-Lock Nut
    hub_prof = [
        (0.068,  s * hw * 0.25),
        (0.072,  s * hw * 0.58),
        (0.056,  s * hw * 0.66),
        (0.052,  s * hw * 0.25),
    ]
    spin_parts.append(_build_lathe_mesh(f"{name_prefix}_hub", hub_prof, 24, mats["alloy_wheel"], col))

    nut_prof = [
        (0.044,  s * hw * 0.56),
        (0.044,  s * hw * 0.72),
        (0.032,  s * hw * 0.78),
        (0.002,  s * hw * 0.78),
    ]
    spin_parts.append(_build_lathe_mesh(f"{name_prefix}_centerlock", nut_prof, 18, mats["car_paint_crimson"], col))

    # 4. 5 Forged Concave Y-Spokes (10 sculpted radial blades fanning from hub to rim lip!)
    bm = bmesh.new()
    mesh_sp = bpy.data.meshes.new(f"{name_prefix}_spokes_mesh")
    n_y = 5
    r_in = 0.062
    r_mid = rim_r * 0.46
    r_out = rim_r - 0.015
    x_hub = s * hw * 0.42     # recessed concave hub!
    x_mid = s * hw * 0.64
    x_lip = s * hw * 0.86     # sweeps out to lip!

    def add_spoke_beam(p0, p1, w_tang, thick_x):
        v0 = Vector(p0)
        v1 = Vector(p1)
        d = (v1 - v0)
        # Tangential direction in YZ plane perpendicular to d
        t_yz = Vector((0.0, -d.z, d.y)).normalized()
        ax = Vector((1.0, 0.0, 0.0))
        o_t = t_yz * (w_tang * 0.5)
        o_x = ax * (thick_x * 0.5)
        pts = [
            v0 - o_t - o_x, v0 + o_t - o_x, v1 + o_t * 0.75 - o_x, v1 - o_t * 0.75 - o_x,
            v0 - o_t + o_x, v0 + o_t + o_x, v1 + o_t * 0.75 + o_x, v1 - o_t * 0.75 + o_x,
        ]
        vs = [bm.verts.new(p) for p in pts]
        for fidx in [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (2, 3, 7, 6), (1, 2, 6, 5), (3, 0, 4, 7)]:
            bm.faces.new([vs[k] for k in fidx])

    for k in range(n_y):
        base_a = 2.0 * math.pi * k / n_y
        # Inner stem splits into a sharp Y pair!
        p_in = (x_hub, r_in * math.cos(base_a), r_in * math.sin(base_a))
        for branch in (-1, 1):
            a_mid = base_a + branch * 0.14
            a_out = base_a + branch * 0.30
            p_m = (x_mid, r_mid * math.cos(a_mid), r_mid * math.sin(a_mid))
            p_o = (x_lip, r_out * math.cos(a_out), r_out * math.sin(a_out))
            add_spoke_beam(p_in, p_m, 0.022, 0.024)
            add_spoke_beam(p_m, p_o, 0.018, 0.020)

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces:
        f.smooth = True
    bm.to_mesh(mesh_sp)
    bm.free()
    spokes_obj = bpy.data.objects.new(f"{name_prefix}_spokes", mesh_sp)
    col.objects.link(spokes_obj)
    spokes_obj.data.materials.append(mats["alloy_wheel"])
    bmod = spokes_obj.modifiers.new("Bevel", 'BEVEL')
    bmod.width = 0.003
    bmod.segments = 2
    spin_parts.append(spokes_obj)

    # 5. Large Carbon-Ceramic Brake Rotor Disc tucked behind the concave spokes
    rotor_r = rim_r * 0.80
    x_rot = s * hw * 0.18
    rot_prof = [
        (0.065,   x_rot - 0.014),
        (rotor_r, x_rot - 0.014),
        (rotor_r, x_rot + 0.014),
        (0.065,   x_rot + 0.014),
    ]
    spin_parts.append(_build_lathe_mesh(f"{name_prefix}_rotor", rot_prof, 36, mats["brake_rotor"], col))

    wheel_spin = _join_objects(spin_parts, f"{name_prefix}", col)
    wheel_spin.location = axle_pos

    # 6. Stationary Gloss Gold 6-Piston Brembo Brake Caliper (arc wrapping rotor!)
    # Front wheels: caliper sits toward rear-top (-Y); Rear wheels: toward front-top (+Y)
    bm_c = bmesh.new()
    mesh_c = bpy.data.meshes.new(f"{name_prefix}_caliper_mesh")
    ang_center = math.radians(160.0 if is_front else 25.0)
    ang_span = math.radians(52.0)
    n_arc = 10
    r_c_in = rotor_r * 0.66
    r_c_out = rotor_r + 0.028
    x_c0 = x_rot - 0.036
    x_c1 = x_rot + 0.044

    rings_c = []
    for i in range(n_arc):
        a = ang_center - 0.5 * ang_span + ang_span * (i / (n_arc - 1))
        ca, sa = math.cos(a), math.sin(a)
        v0 = bm_c.verts.new((x_c0, r_c_in * ca, r_c_in * sa))
        v1 = bm_c.verts.new((x_c1, r_c_in * ca, r_c_in * sa))
        v2 = bm_c.verts.new((x_c1, r_c_out * ca, r_c_out * sa))
        v3 = bm_c.verts.new((x_c0, r_c_out * ca, r_c_out * sa))
        rings_c.append((v0, v1, v2, v3))

    for i in range(n_arc - 1):
        a0, a1, a2, a3 = rings_c[i]
        b0, b1, b2, b3 = rings_c[i + 1]
        bm_c.faces.new((a0, a1, b1, b0))
        bm_c.faces.new((a1, a2, b2, b1))
        bm_c.faces.new((a2, a3, b3, b2))
        bm_c.faces.new((a3, a0, b0, b3))
    bm_c.faces.new(rings_c[0][::-1])
    bm_c.faces.new(rings_c[-1])

    bmesh.ops.recalc_face_normals(bm_c, faces=bm_c.faces)
    for f in bm_c.faces:
        f.smooth = True
    bm_c.to_mesh(mesh_c)
    bm_c.free()

    caliper_obj = bpy.data.objects.new(f"{name_prefix}_caliper", mesh_c)
    col.objects.link(caliper_obj)
    caliper_obj.data.materials.append(mats["caliper_gold"])
    cmod = caliper_obj.modifiers.new("Bevel", 'BEVEL')
    cmod.width = 0.008
    cmod.segments = 2
    caliper_obj = _join_objects([caliper_obj], f"{name_prefix}_caliper", col)
    caliper_obj.location = axle_pos

    return wheel_spin, caliper_obj, axle_pos


def build_all_wheels(mats, col):
    """Build all 4 forged wheels + stationary calipers.
    Returns dict mapping wheel keys ('FL', 'FR', 'RL', 'RR') to (wheel_obj, caliper_obj, axle_pos).
    """
    wheels = {}
    specs = [
        ("FL", -1, True),
        ("FR",  1, True),
        ("RL", -1, False),
        ("RR",  1, False),
    ]
    for key, side, is_front in specs:
        w, c, pos = build_wheel_assembly(f"car_wheel_{key}", side, is_front, mats, col)
        wheels[key] = (w, c, pos)
    return wheels
