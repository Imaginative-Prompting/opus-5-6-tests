"""High-detail 5.55-meter giant robot mechanical endoskeleton & articulated limbs.

All parts are constructed in clean anatomical local joint coordinates so the
transformation rig can drive FK/IK cleanly with zero drift or floating feet.

Robot Standing Coordinate Frame:
  +Y : Forward
  +X : Right
  +Z : Up (soles rest strictly at Z = 0.000 when ankle_z = FOOT_ANKLE_Z = 0.36)
"""

import math
import bpy
import bmesh
from mathutils import Vector, Matrix, Euler

from src.car_panels import _join_objects

# Master Anatomical Constants (Heroic 5.56m Giant Mech Proportions)
FOOT_ANKLE_Z = 0.36
L_SHIN = 1.52         # Knee Z = 1.88
L_THIGH = 1.28        # Hip Z = 3.16
HIP_HALF_X = 0.50
PELVIS_Z = 3.16
WAIST_OFFSET_Z = 0.42   # Chest pivot Z = 3.58
SHOULDER_LOCAL = (1.04, 0.02, 1.04)  # World Z = 4.62
L_UPPER_ARM = 0.96
L_FOREARM = 1.00
NECK_LOCAL = (0.0, 0.05, 1.28)       # World Z = 4.86
HEAD_OFFSET_Z = 0.22                 # World Z = 5.08, crown at ~5.56m!


# ---------------------------------------------------------------------------
# Procedural Mechanical Primitives (Chamfered Armor, Pistons, Geared Drums)
# ---------------------------------------------------------------------------

def _add_chamfer_box(name, center, size, mat, bevel=0.015, rot=(0, 0, 0), taper_top=(1.0, 1.0), col=None):
    """Build a beveled, optionally tapered armored structural block."""
    sx, sy, sz = size[0] * 0.5, size[1] * 0.5, size[2] * 0.5
    tx, ty = taper_top
    pts = [
        Vector((-sx, -sy, -sz)), Vector((sx, -sy, -sz)),
        Vector((sx,  sy, -sz)),  Vector((-sx,  sy, -sz)),
        Vector((-sx * tx, -sy * ty, sz)), Vector((sx * tx, -sy * ty, sz)),
        Vector((sx * tx,  sy * ty, sz)),  Vector((-sx * tx,  sy * ty, sz)),
    ]
    rot_m = Euler(rot, 'XYZ').to_matrix()
    c = Vector(center)
    pts = [c + (rot_m @ p) for p in pts]

    mesh = bpy.data.meshes.new(name + "_m")
    bm = bmesh.new()
    vs = [bm.verts.new(p) for p in pts]
    for fidx in [(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (2, 3, 7, 6), (1, 2, 6, 5), (3, 0, 4, 7)]:
        bm.faces.new([vs[k] for k in fidx])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces:
        f.smooth = True
    bm.to_mesh(mesh)
    bm.free()

    obj = bpy.data.objects.new(name, mesh)
    (col or bpy.context.scene.collection).objects.link(obj)
    obj.data.materials.append(mat)
    if bevel > 0.0:
        bm_mod = obj.modifiers.new("Bevel", 'BEVEL')
        bm_mod.width = bevel
        bm_mod.segments = 2
        bm_mod.limit_method = 'ANGLE'
        bm_mod.angle_limit = math.radians(30.0)
    return obj


def _add_cylinder(name, p0, p1, radius, mat, segs=20, bevel=0.004, col=None):
    """Build a capped cylinder from point p0 to p1."""
    v0 = Vector(p0)
    v1 = Vector(p1)
    d = v1 - v0
    length = d.length
    if length < 1e-5:
        length = 1e-4
        d = Vector((0, 0, 1e-4))
    mid = (v0 + v1) * 0.5
    q = Vector((0, 0, 1)).rotation_difference(d.normalized())

    mesh = bpy.data.meshes.new(name + "_m")
    bm = bmesh.new()
    bmesh.ops.create_cone(
        bm, cap_ends=True, cap_tris=False, segments=segs,
        radius1=radius, radius2=radius, depth=length
    )
    for v in bm.verts:
        v.co = mid + (q @ v.co)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces:
        f.smooth = True
    bm.to_mesh(mesh)
    bm.free()

    obj = bpy.data.objects.new(name, mesh)
    (col or bpy.context.scene.collection).objects.link(obj)
    obj.data.materials.append(mat)
    if bevel > 0.0:
        bm_mod = obj.modifiers.new("Bevel", 'BEVEL')
        bm_mod.width = bevel
        bm_mod.segments = 2
        bm_mod.limit_method = 'ANGLE'
        bm_mod.angle_limit = math.radians(35.0)
    return obj


def _add_piston(prefix, p0, p1, r_outer, mats, col):
    """Build a realistic two-stage hydraulic actuator (gunmetal barrel + gold collar + chrome rod)."""
    v0 = Vector(p0)
    v1 = Vector(p1)
    p_mid = v0.lerp(v1, 0.56)
    p_col0 = v0.lerp(v1, 0.52)
    p_col1 = v0.lerp(v1, 0.62)
    return [
        _add_cylinder(f"{prefix}_barrel", v0, p_mid, r_outer, mats["dark_gunmetal"], segs=16, bevel=0.003, col=col),
        _add_cylinder(f"{prefix}_collar", p_col0, p_col1, r_outer * 1.18, mats["hydraulic_gold"], segs=16, bevel=0.003, col=col),
        _add_cylinder(f"{prefix}_rod", p_col0, v1, r_outer * 0.58, mats["chrome_steel"], segs=16, bevel=0.002, col=col),
    ]


def _add_joint_drum(prefix, center, axis, radius, width, mats, col):
    """Build a detailed mechanical rotary joint drum with outer gunmetal casing,
    brushed titanium rotor core, and gold endcaps/bolts."""
    c = Vector(center)
    ax = Vector(axis).normalized()
    hw = ax * (width * 0.5)
    parts = [
        _add_cylinder(f"{prefix}_core", c - hw, c + hw, radius, mats["dark_gunmetal"], segs=24, bevel=0.008, col=col),
        _add_cylinder(f"{prefix}_ring", c - hw * 1.14, c + hw * 1.14, radius * 0.72, mats["brushed_titanium"], segs=20, bevel=0.006, col=col),
        _add_cylinder(f"{prefix}_cap", c - hw * 1.24, c + hw * 1.24, radius * 0.42, mats["hydraulic_gold"], segs=16, bevel=0.004, col=col),
    ]
    return parts


def _add_polygon_prism(name, xy_pts, z0, z1, mat, bevel=0.012, col=None):
    """Extrude a convex 2D polygon along Z from z0 to z1 with beveled armor edges."""
    mesh = bpy.data.meshes.new(name + "_m")
    bm = bmesh.new()
    v_bot = [bm.verts.new((x, y, z0)) for x, y in xy_pts]
    v_top = [bm.verts.new((x, y, z1)) for x, y in xy_pts]
    n = len(xy_pts)
    bm.faces.new(v_bot[::-1])
    bm.faces.new(v_top)
    for i in range(n):
        inext = (i + 1) % n
        bm.faces.new((v_bot[i], v_bot[inext], v_top[inext], v_top[i]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces:
        f.smooth = True
    bm.to_mesh(mesh)
    bm.free()

    obj = bpy.data.objects.new(name, mesh)
    (col or bpy.context.scene.collection).objects.link(obj)
    obj.data.materials.append(mat)
    if bevel > 0.0:
        bm_mod = obj.modifiers.new("Bevel", 'BEVEL')
        bm_mod.width = bevel
        bm_mod.segments = 2
        bm_mod.limit_method = 'ANGLE'
        bm_mod.angle_limit = math.radians(30.0)
    return obj


# ---------------------------------------------------------------------------
# Detailed Robot Limb Builders (Origin = Anatomical Joint Pivot!)
# ---------------------------------------------------------------------------

def build_foot(side, mats, col):
    """Build heavy wide split-toe armored mech foot.
    Origin = Ankle Joint (0, 0, 0). Sole sits STRICTLY at Z = -FOOT_ANKLE_Z (-0.36)!
    """
    tag = "R" if side > 0 else "L"
    z_sole = -FOOT_ANKLE_Z  # -0.36
    parts = []

    # Central heavy ankle yoke & bridge chassis
    parts.extend(_add_joint_drum(f"ankle_drum_{tag}", (0, 0, 0), (1, 0, 0), 0.145, 0.30, mats, col))
    parts.append(_add_chamfer_box(f"foot_bridge_{tag}", (0, 0.06, -0.17), (0.34, 0.42, 0.20), mats["dark_gunmetal"], bevel=0.018, taper_top=(0.82, 0.85), col=col))
    # Rubberized heavy ground tread pad under arch (bottom at z_sole = -0.360!)
    parts.append(_add_chamfer_box(f"foot_midsole_{tag}", (0, 0.02, z_sole + 0.055), (0.36, 0.44, 0.11), mats["chassis_black"], bevel=0.012, col=col))

    # Dual split articulated front armored toes! (wide stable mech footprint)
    for toe_side in (-1, 1):
        tx = toe_side * 0.155
        # Lower heavy toe pad resting strictly at z_sole = -0.360!
        parts.append(_add_chamfer_box(
            f"foot_toe_base_{tag}_{toe_side}", (tx, 0.38, z_sole + 0.065),
            (0.18, 0.44, 0.13), mats["dark_gunmetal"], bevel=0.014, taper_top=(0.86, 0.80), col=col
        ))
        # Sloped crimson & brushed titanium armored toe cap
        parts.append(_add_chamfer_box(
            f"foot_toe_armor_{tag}_{toe_side}", (tx, 0.34, z_sole + 0.155),
            (0.155, 0.34, 0.10), mats["car_paint_crimson"], bevel=0.014, rot=(math.radians(16), 0, 0), taper_top=(0.82, 0.72), col=col
        ))
        # Toe actuator hydraulic piston
        parts.extend(_add_piston(f"foot_toe_pis_{tag}_{toe_side}", (tx * 0.8, 0.12, -0.06), (tx, 0.36, -0.22), 0.026, mats, col))

    # Heavy rear stabilizer heel spur resting strictly at z_sole = -0.360!
    parts.append(_add_chamfer_box(
        f"foot_heel_{tag}", (0, -0.28, z_sole + 0.065),
        (0.28, 0.30, 0.13), mats["brushed_titanium"], bevel=0.015, taper_top=(0.76, 0.72), col=col
    ))
    parts.extend(_add_piston(f"foot_heel_pis_{tag}", (0, -0.08, -0.02), (0, -0.26, -0.24), 0.032, mats, col))

    # Outer lateral ankle guard fin
    parts.append(_add_chamfer_box(
        f"foot_guard_{tag}", (side * 0.21, 0.02, -0.14),
        (0.08, 0.34, 0.22), mats["brushed_titanium"], bevel=0.012, col=col
    ))

    return _join_objects(parts, f"skel_foot_{tag}", col)


def build_shin(side, mats, col):
    """Build muscular hydraulic lower leg / shin.
    Origin = Knee Joint (0, 0, 0). Extends down to Ankle at (0, 0, -L_SHIN = -1.52).
    """
    tag = "R" if side > 0 else "L"
    parts = []

    # Heavy geared rotary knee joint drum
    parts.extend(_add_joint_drum(f"knee_drum_{tag}", (0, 0, 0), (1, 0, 0), 0.19, 0.36, mats, col))

    # Twin structural forged titanium tibia spars
    for sx in (-0.11, 0.11):
        parts.append(_add_chamfer_box(
            f"shin_spar_{tag}_{sx:.2f}", (sx, -0.02, -L_SHIN * 0.50),
            (0.11, 0.24, L_SHIN * 0.92), mats["dark_gunmetal"], bevel=0.012, taper_top=(0.95, 1.08), col=col
        ))

    # Sculpted aggressive angular armored knee crest & thick shin greave frame!
    parts.append(_add_chamfer_box(
        f"knee_crest_{tag}", (0, 0.24, 0.05),
        (0.34, 0.20, 0.38), mats["car_paint_crimson"], bevel=0.018, rot=(math.radians(-12), 0, 0), taper_top=(0.74, 0.72), col=col
    ))
    parts.append(_add_chamfer_box(
        f"knee_inner_plate_{tag}", (0, 0.19, -0.36),
        (0.32, 0.18, 0.46), mats["brushed_titanium"], bevel=0.015, taper_top=(1.08, 0.88), col=col
    ))
    parts.append(_add_chamfer_box(
        f"shin_lower_plate_{tag}", (0, 0.17, -0.96),
        (0.30, 0.20, 0.72), mats["carbon_fiber"], bevel=0.016, taper_top=(1.14, 0.92), col=col
    ))
    # Inner shin medial crimson armor panel for balanced thick heroic leg mass!
    parts.append(_add_chamfer_box(
        f"shin_medial_armor_{tag}", (-side * 0.17, 0.04, -0.78),
        (0.11, 0.30, 0.92), mats["dark_gunmetal"], bevel=0.014, taper_top=(1.12, 1.05), col=col
    ))

    # Exposed twin front-lateral heavy gold/chrome shock-absorber hydraulics!
    parts.extend(_add_piston(f"shin_pis_f1_{tag}", (-0.14, 0.15, -0.18), (-0.11, 0.12, -1.36), 0.036, mats, col))
    parts.extend(_add_piston(f"shin_pis_f2_{tag}", (0.14, 0.15, -0.18), (0.11, 0.12, -1.36), 0.036, mats, col))
    # Rear Achilles heavy hydraulic actuator!
    parts.extend(_add_piston(f"shin_achilles_{tag}", (0.0, -0.22, -0.16), (0.0, -0.15, -1.42), 0.048, mats, col))

    # Calf mechanical thruster / cooling radiator block
    parts.append(_add_chamfer_box(
        f"shin_calf_{tag}", (0, -0.20, -0.58),
        (0.30, 0.22, 0.56), mats["dark_gunmetal"], bevel=0.016, taper_top=(1.08, 0.85), col=col
    ))
    # Subtle glowing cyan cooling slit on inner shin
    parts.append(_add_chamfer_box(
        f"shin_vent_glow_{tag}", (-side * 0.18, 0.06, -0.62),
        (0.03, 0.10, 0.26), mats["core_cyan"], bevel=0.004, col=col
    ))

    return _join_objects(parts, f"skel_shin_{tag}", col)


def build_thigh(side, mats, col):
    """Build powerful hydraulic upper leg / thigh.
    Origin = Hip Joint (0, 0, 0). Extends down to Knee at (0, 0, -L_THIGH = -1.28).
    """
    tag = "R" if side > 0 else "L"
    parts = []

    # Heavy hip rotary joint ball/drum
    parts.extend(_add_joint_drum(f"hip_drum_{tag}", (0, 0, 0), (1, 0, 0), 0.19, 0.34, mats, col))

    # Central massive forged titanium femur column (muscular heroic mech proportions!)
    parts.append(_add_chamfer_box(
        f"femur_core_{tag}", (0, 0.0, -L_THIGH * 0.50),
        (0.34, 0.40, L_THIGH * 0.92), mats["dark_gunmetal"], bevel=0.020, taper_top=(1.14, 1.12), col=col
    ))

    # Layered beveled front & inner thigh armor plates (brushed titanium + crimson + carbon)
    parts.append(_add_chamfer_box(
        f"thigh_front_armor_{tag}", (0, 0.23, -0.58),
        (0.38, 0.18, 0.92), mats["brushed_titanium"], bevel=0.018, rot=(math.radians(5), 0, 0), taper_top=(1.15, 0.92), col=col
    ))
    parts.append(_add_chamfer_box(
        f"thigh_crimson_plate_{tag}", (side * 0.06, 0.29, -0.44),
        (0.28, 0.09, 0.60), mats["car_paint_crimson"], bevel=0.014, rot=(math.radians(6), 0, 0), taper_top=(1.08, 0.88), col=col
    ))
    parts.append(_add_chamfer_box(
        f"thigh_rear_armor_{tag}", (0, -0.21, -0.60),
        (0.32, 0.18, 0.84), mats["carbon_fiber"], bevel=0.016, taper_top=(1.12, 0.85), col=col
    ))

    # Twin heavy femoral hydraulic cylinders (quadriceps & hamstring actuators)
    parts.extend(_add_piston(f"thigh_pis_out_{tag}", (side * 0.19, 0.06, -0.12), (side * 0.17, 0.08, -1.14), 0.044, mats, col))
    parts.extend(_add_piston(f"thigh_pis_in_{tag}", (-side * 0.17, 0.10, -0.18), (-side * 0.15, 0.08, -1.12), 0.036, mats, col))

    return _join_objects(parts, f"skel_thigh_{tag}", col)


def build_pelvis(mats, col):
    """Build armored mech pelvis, hip-joint crossbar, front codpiece, hip tassets,
    and flexible hydraulic abdominal spine column (origin = pelvis center at Z = 3.16)."""
    parts = []

    # Heavy hip axle crossbar spanning X = -0.52 .. +0.52
    parts.append(_add_cylinder("pelvis_axle", (-HIP_HALF_X, 0, 0), (HIP_HALF_X, 0, 0), 0.135, mats["dark_gunmetal"], segs=22, bevel=0.008, col=col))
    parts.append(_add_chamfer_box("pelvis_core", (0, 0, 0.06), (0.72, 0.54, 0.44), mats["dark_gunmetal"], bevel=0.022, taper_top=(1.08, 0.92), col=col))

    # Sculpted angular crimson + titanium front armored codpiece
    parts.append(_add_chamfer_box("pelvis_cod_main", (0, 0.28, -0.02), (0.34, 0.24, 0.48), mats["car_paint_crimson"], bevel=0.018, rot=(math.radians(-10), 0, 0), taper_top=(1.25, 0.80), col=col))
    parts.append(_add_chamfer_box("pelvis_cod_trim", (0, 0.36, 0.08), (0.20, 0.10, 0.28), mats["brushed_titanium"], bevel=0.010, col=col))

    # Angled left & right armored front hip-skirt tasset plates
    for side in (-1, 1):
        parts.append(_add_chamfer_box(
            f"pelvis_tasset_{side}", (side * 0.44, 0.22, 0.06),
            (0.32, 0.14, 0.36), mats["brushed_titanium"], bevel=0.014,
            rot=(math.radians(-12), side * math.radians(14), -side * math.radians(16)), col=col
        ))
        parts.append(_add_chamfer_box(
            f"pelvis_tasset_red_{side}", (side * 0.46, 0.27, 0.07),
            (0.24, 0.06, 0.24), mats["car_paint_crimson"], bevel=0.010,
            rot=(math.radians(-12), side * math.radians(14), -side * math.radians(16)), col=col
        ))
        # Lateral hip armor fin
        parts.append(_add_chamfer_box(
            f"pelvis_hip_guard_{side}", (side * 0.60, 0.02, 0.12),
            (0.12, 0.44, 0.34), mats["carbon_fiber"], bevel=0.012,
            rot=(0, -side * math.radians(12), 0), col=col
        ))

    # Flexible hydraulic abdominal waist spine rising from Z=0.20 to WAIST_OFFSET_Z+0.12
    parts.append(_add_cylinder("waist_spine", (0, -0.04, 0.18), (0, -0.02, 0.56), 0.18, mats["dark_gunmetal"], segs=20, bevel=0.008, col=col))
    for k in range(3):
        zr = 0.24 + k * 0.12
        parts.append(_add_chamfer_box(f"waist_ab_rib_{k}", (0, 0.14, zr), (0.48 - k * 0.02, 0.28, 0.09), mats["brushed_titanium"], bevel=0.012, col=col))

    # 4 oblique chrome/gold waist hydraulic pistons!
    for side in (-1, 1):
        parts.extend(_add_piston(f"waist_pis_f_{side}", (side * 0.26, 0.18, 0.16), (side * 0.34, 0.14, 0.58), 0.038, mats, col))
        parts.extend(_add_piston(f"waist_pis_r_{side}", (side * 0.24, -0.20, 0.16), (side * 0.30, -0.18, 0.58), 0.042, mats, col))

    return _join_objects(parts, "skel_pelvis", col)


def build_chest(mats, col):
    """Build broad V-taper heroic mech torso, layered ribcage, blazing cyan mechanical Power Core
    with concentric turbine rings, dorsal wing mounts, and armored collar.
    Origin = Waist Pivot (0, 0, 0) at world Z = 3.58. Collar sits at Z = +1.30 (world Z = 4.88).
    """
    parts = []

    # Main heroic V-taper internal thoracic spaceframe
    parts.append(_add_chamfer_box(
        "chest_core_lower", (0, 0.0, 0.34),
        (0.92, 0.66, 0.52), mats["dark_gunmetal"], bevel=0.024, taper_top=(1.32, 1.15), col=col
    ))
    parts.append(_add_chamfer_box(
        "chest_core_upper", (0, -0.04, 0.86),
        (1.32, 0.56, 0.56), mats["dark_gunmetal"], bevel=0.028, taper_top=(1.10, 0.90), col=col
    ))

    # Sculpted interlocking brushed titanium ribcage flanks
    for side in (-1, 1):
        for k in range(3):
            z_rib = 0.28 + k * 0.16
            xw = 0.42 + k * 0.08
            parts.append(_add_chamfer_box(
                f"chest_rib_{side}_{k}", (side * xw, 0.18, z_rib),
                (0.24, 0.34, 0.11), mats["brushed_titanium"], bevel=0.012,
                rot=(0, side * math.radians(-14), side * math.radians(-18)), col=col
            ))
        # Upper pectoral structural frame backing (cleanly recessed behind the split car hood plates!)
        parts.append(_add_chamfer_box(
            f"chest_pec_frame_{side}", (side * 0.42, 0.20, 0.80),
            (0.52, 0.18, 0.40), mats["carbon_fiber"], bevel=0.016,
            rot=(math.radians(-10), side * math.radians(6), -side * math.radians(12)), col=col
        ))
        # Heavy dorsal shoulder-wing & wheel mount pylons on upper back
        parts.append(_add_chamfer_box(
            f"chest_dorsal_mount_{side}", (side * 0.52, -0.40, 0.92),
            (0.26, 0.36, 0.44), mats["dark_gunmetal"], bevel=0.016, col=col
        ))
        parts.extend(_add_joint_drum(f"chest_sh_socket_{side}", (side * 0.86, 0.02, 1.02), (1, 0, 0), 0.22, 0.30, mats, col))
        # Heavy chest-to-collar hydraulic struts
        parts.extend(_add_piston(f"chest_clav_pis_{side}", (side * 0.26, 0.24, 1.12), (side * 0.78, 0.14, 1.06), 0.036, mats, col))

    # --- HERO GLOWING CYAN MECHANICAL POWER CORE (Center Chest: Y=+0.42, Z=0.78) ---
    core_c = Vector((0.0, 0.40, 0.78))
    # Outer beveled gunmetal containment ring
    parts.append(_add_cylinder("core_bezel_out", core_c + Vector((0, -0.08, 0)), core_c + Vector((0, 0.08, 0)), 0.24, mats["dark_gunmetal"], segs=28, bevel=0.008, col=col))
    # Brushed titanium inner turbine ring
    parts.append(_add_cylinder("core_bezel_mid", core_c + Vector((0, -0.04, 0)), core_c + Vector((0, 0.10, 0)), 0.185, mats["brushed_titanium"], segs=24, bevel=0.006, col=col))
    # Blazing recessed cyan energy core lens!
    parts.append(_add_cylinder("core_orb_glow", core_c + Vector((0, 0.01, 0)), core_c + Vector((0, 0.115, 0)), 0.135, mats["core_cyan"], segs=24, bevel=0.006, col=col))
    # 6 radial gold-titanium containment clamps around the glowing core!
    for k in range(6):
        ang = k * (math.pi / 3.0) + math.pi / 6.0
        ca, sa = math.cos(ang), math.sin(ang)
        p_in = core_c + Vector((0.105 * ca, 0.11, 0.105 * sa))
        p_out = core_c + Vector((0.235 * ca, 0.09, 0.235 * sa))
        parts.append(_add_cylinder(f"core_clamp_{k}", p_in, p_out, 0.018, mats["hydraulic_gold"], segs=10, bevel=0.002, col=col))

    # Armored high-tech warrior collar & trapezius hood plates framing the neck!
    parts.append(_add_chamfer_box("chest_collar_back", (0, -0.18, 1.24), (0.68, 0.24, 0.26), mats["brushed_titanium"], bevel=0.016, rot=(math.radians(18), 0, 0), col=col))
    for side in (-1, 1):
        parts.append(_add_chamfer_box(
            f"chest_trap_{side}", (side * 0.48, 0.02, 1.22),
            (0.42, 0.44, 0.20), mats["car_paint_crimson"], bevel=0.016,
            rot=(0, side * math.radians(-22), 0), col=col
        ))
        parts.append(_add_chamfer_box(
            f"chest_collar_vent_{side}", (side * 0.28, 0.22, 1.18),
            (0.20, 0.26, 0.14), mats["brushed_titanium"], bevel=0.010,
            rot=(math.radians(-14), side * math.radians(-16), 0), col=col
        ))

    return _join_objects(parts, "skel_chest", col)


def build_shoulder_and_upper_arm(side, mats, col):
    """Build heavy rotary shoulder joint, deltoid sub-armor, and mechanical hydraulic upper arm.
    Origin = Shoulder Ball Joint (0, 0, 0). Extends down to Elbow at (0, 0, -L_UPPER_ARM = -0.96).
    """
    tag = "R" if side > 0 else "L"
    parts = []

    # Massive shoulder joint assembly + mechanical deltoid cap (the car front fender mounts right over this!)
    parts.extend(_add_joint_drum(f"sh_joint_{tag}", (0, 0, 0), (1, 0, 0), 0.185, 0.34, mats, col))
    parts.append(_add_chamfer_box(
        f"sh_deltoid_frame_{tag}", (side * 0.14, 0.0, 0.06),
        (0.38, 0.44, 0.36), mats["dark_gunmetal"], bevel=0.020, taper_top=(0.86, 0.86), col=col
    ))
    parts.append(_add_chamfer_box(
        f"sh_deltoid_trim_{tag}", (side * 0.22, 0.0, 0.18),
        (0.28, 0.38, 0.12), mats["brushed_titanium"], bevel=0.012, rot=(0, side * math.radians(16), 0), col=col
    ))

    # Humerus core & sculpted bicep/tricep armor
    parts.append(_add_chamfer_box(
        f"uarm_core_{tag}", (0, 0, -L_UPPER_ARM * 0.50),
        (0.22, 0.26, L_UPPER_ARM * 0.84), mats["dark_gunmetal"], bevel=0.016, col=col
    ))
    parts.append(_add_chamfer_box(
        f"uarm_bicep_{tag}", (side * 0.05, 0.14, -0.48),
        (0.22, 0.14, 0.54), mats["brushed_titanium"], bevel=0.014, col=col
    ))
    parts.append(_add_chamfer_box(
        f"uarm_outer_plate_{tag}", (side * 0.15, 0.0, -0.46),
        (0.10, 0.24, 0.58), mats["car_paint_crimson"], bevel=0.012, col=col
    ))

    # Dual hydraulic bicep/tricep pistons
    parts.extend(_add_piston(f"uarm_pis_f_{tag}", (0.0, 0.16, -0.14), (0.0, 0.13, -0.84), 0.032, mats, col))
    parts.extend(_add_piston(f"uarm_pis_r_{tag}", (0.0, -0.15, -0.14), (0.0, -0.13, -0.84), 0.034, mats, col))

    return _join_objects(parts, f"skel_upper_arm_{tag}", col)


def build_forearm(side, mats, col):
    """Build heavy armored mech forearm bracer with rotary elbow joint, wrist pistons,
    and recessed glowing cyan energy conduit.
    Origin = Elbow Joint (0, 0, 0). Extends down to Wrist at (0, 0, -L_FOREARM = -1.00).
    """
    tag = "R" if side > 0 else "L"
    parts = []

    # Rotary geared elbow joint drum
    parts.extend(_add_joint_drum(f"elbow_drum_{tag}", (0, 0, 0), (1, 0, 0), 0.145, 0.28, mats, col))

    # Heavy tapered structural ulna/radius chassis
    parts.append(_add_chamfer_box(
        f"farm_core_{tag}", (0, 0, -L_FOREARM * 0.48),
        (0.24, 0.28, L_FOREARM * 0.88), mats["dark_gunmetal"], bevel=0.018, taper_top=(1.18, 1.15), col=col
    ))
    # Sculpted crimson & carbon outer forearm gauntlet armor!
    parts.append(_add_chamfer_box(
        f"farm_gauntlet_out_{tag}", (side * 0.14, -0.02, -0.46),
        (0.14, 0.30, 0.72), mats["car_paint_crimson"], bevel=0.016, taper_top=(1.12, 1.18), col=col
    ))
    parts.append(_add_chamfer_box(
        f"farm_gauntlet_top_{tag}", (0.0, -0.14, -0.48),
        (0.22, 0.12, 0.78), mats["brushed_titanium"], bevel=0.014, taper_top=(1.15, 1.10), col=col
    ))
    # Wrist cuff ring
    parts.append(_add_chamfer_box(
        f"farm_wrist_cuff_{tag}", (0.0, 0.0, -0.92),
        (0.25, 0.24, 0.14), mats["brushed_titanium"], bevel=0.012, col=col
    ))
    # Glowing cyan forearm power strip!
    parts.append(_add_chamfer_box(
        f"farm_glow_{tag}", (side * 0.215, 0.02, -0.48),
        (0.025, 0.06, 0.42), mats["core_cyan"], bevel=0.004, col=col
    ))
    # Exposed wrist actuator pistons
    parts.extend(_add_piston(f"farm_pis_{tag}", (-side * 0.12, 0.12, -0.18), (-side * 0.10, 0.08, -0.88), 0.028, mats, col))

    return _join_objects(parts, f"skel_forearm_{tag}", col)


def build_articulated_hand(side, mats, col):
    """Build detailed articulated 5-fingered mechanical hand!
    Returns dict: {'palm': palm_obj, 'fingers': [(prox_obj, dist_obj, local_knuckle_pos), ...], 'thumb': (prox, dist, pos)}.
    Origin of palm = Wrist Joint (0, 0, 0), hanging along -Z, palm facing inward (-side * X).
    """
    tag = "R" if side > 0 else "L"
    palm_parts = []
    # Wrist ball joint
    palm_parts.extend(_add_joint_drum(f"wrist_j_{tag}", (0, 0, 0), (0, 1, 0), 0.085, 0.16, mats, col))
    # Armored palm block & crimson back-of-hand knuckle guard
    palm_parts.append(_add_chamfer_box(f"palm_core_{tag}", (0, 0, -0.13), (0.14, 0.22, 0.22), mats["dark_gunmetal"], bevel=0.012, col=col))
    palm_parts.append(_add_chamfer_box(f"palm_guard_{tag}", (side * 0.075, 0, -0.13), (0.055, 0.21, 0.20), mats["car_paint_crimson"], bevel=0.010, col=col))
    palm_parts.append(_add_chamfer_box(f"palm_knuckles_{tag}", (side * 0.05, 0, -0.23), (0.09, 0.23, 0.055), mats["brushed_titanium"], bevel=0.008, col=col))
    palm_obj = _join_objects(palm_parts, f"skel_hand_palm_{tag}", col)

    # 4 articulated fingers (Index, Middle, Ring, Pinky) arranged along Y (+0.085 to -0.085)
    fingers = []
    finger_specs = [
        ("idx",  0.082, 0.115, 0.095),
        ("mid",  0.028, 0.128, 0.105),
        ("rng", -0.028, 0.118, 0.096),
        ("pnk", -0.080, 0.096, 0.080),
    ]
    for fname, fy, l1, l2 in finger_specs:
        # Proximal phalanx (origin at knuckle!)
        p1 = [
            _add_chamfer_box(f"f_{tag}_{fname}_p1", (0, 0, -l1 * 0.5), (0.044, 0.042, l1), mats["dark_gunmetal"], bevel=0.006, col=col),
            _add_chamfer_box(f"f_{tag}_{fname}_p1a", (side * 0.022, 0, -l1 * 0.5), (0.018, 0.036, l1 * 0.85), mats["brushed_titanium"], bevel=0.004, col=col),
        ]
        prox_obj = _join_objects(p1, f"skel_finger_{tag}_{fname}_prox", col)

        # Distal phalanx (origin at mid-finger joint!)
        p2 = [
            _add_chamfer_box(f"f_{tag}_{fname}_p2", (0, 0, -l2 * 0.5), (0.038, 0.036, l2), mats["brushed_titanium"], bevel=0.006, taper_top=(1.0, 1.0), col=col),
        ]
        dist_obj = _join_objects(p2, f"skel_finger_{tag}_{fname}_dist", col)
        fingers.append((prox_obj, dist_obj, Vector((0.0, fy, -0.24)), Vector((0.0, 0.0, -l1))))

    # Articulated opposable thumb (knuckle on forward-inner side of palm: Y=+0.11, Z=-0.12)
    tp1 = [
        _add_chamfer_box(f"thumb_{tag}_p1", (0, 0.05, -0.04), (0.050, 0.095, 0.055), mats["dark_gunmetal"], bevel=0.007, col=col),
    ]
    t_prox = _join_objects(tp1, f"skel_thumb_{tag}_prox", col)
    tp2 = [
        _add_chamfer_box(f"thumb_{tag}_p2", (0, 0.045, -0.02), (0.042, 0.088, 0.045), mats["brushed_titanium"], bevel=0.006, col=col),
    ]
    t_dist = _join_objects(tp2, f"skel_thumb_{tag}_dist", col)
    thumb = (t_prox, t_dist, Vector((-side * 0.04, 0.11, -0.12)), Vector((0.0, 0.095, -0.06)))

    return {"palm": palm_obj, "fingers": fingers, "thumb": thumb}


def build_neck_and_head(mats, col):
    """Build heroic angular mech neck piston column, sculpted samurai/fighter-jet warrior helmet,
    recessed blazing cyan optical eyes, AND separate animated battle-mask cheek faceplates!

    Returns dict: {'neck': neck_obj, 'head': head_obj, 'mask_L': obj, 'mask_R': obj}
    Neck origin = collar base (0, 0, 0) at world Z=4.86.
    Head origin = skull base pivot (0, 0, 0) at world Z=5.08; helmet apex ~ +0.48 (world Z=5.56!).
    """
    # 1. Articulated Mechanical Neck Column with twin front hydraulic tendons
    n_parts = [
        _add_cylinder("neck_spine", (0, -0.02, -0.08), (0, 0.0, 0.28), 0.105, mats["dark_gunmetal"], segs=18, bevel=0.006, col=col),
        _add_cylinder("neck_ring_1", (0, -0.01, 0.04), (0, -0.01, 0.10), 0.13, mats["brushed_titanium"], segs=18, bevel=0.004, col=col),
        _add_cylinder("neck_ring_2", (0, -0.01, 0.14), (0, -0.01, 0.20), 0.12, mats["brushed_titanium"], segs=18, bevel=0.004, col=col),
    ]
    for side in (-1, 1):
        n_parts.extend(_add_piston(f"neck_tendon_{side}", (side * 0.10, 0.08, -0.04), (side * 0.07, 0.06, 0.24), 0.022, mats, col))
    neck_obj = _join_objects(n_parts, "skel_neck", col)

    # 2. Hero Warrior Mech Head (sculpted angular helmet + fierce hooded brow + twin cyan optics!)
    h_parts = []
    # Dark gunmetal inner armored cranium
    h_parts.append(_add_chamfer_box("head_cranium", (0, -0.01, 0.21), (0.31, 0.36, 0.34), mats["dark_gunmetal"], bevel=0.024, taper_top=(0.86, 0.90), col=col))

    # Swept sculpted crimson warrior helmet crown & aggressive overhanging V-brow hood!
    h_parts.append(_add_chamfer_box("head_crown_top", (0, -0.03, 0.36), (0.35, 0.42, 0.16), mats["car_paint_crimson"], bevel=0.022, rot=(math.radians(8), 0, 0), taper_top=(0.74, 0.80), col=col))
    # Central aerodynamic mohawk crest (silver/titanium + crimson spine!)
    h_parts.append(_add_chamfer_box("head_crest_fin", (0, -0.02, 0.44), (0.085, 0.44, 0.13), mats["car_paint_crimson"], bevel=0.010, rot=(math.radians(12), 0, 0), taper_top=(0.55, 0.72), col=col))
    h_parts.append(_add_chamfer_box("head_crest_forehead", (0, 0.19, 0.35), (0.075, 0.10, 0.14), mats["brushed_titanium"], bevel=0.008, rot=(math.radians(-18), 0, 0), taper_top=(0.70, 0.80), col=col))

    # Fierce angled brow plates framing the recessed eyes
    for side in (-1, 1):
        h_parts.append(_add_chamfer_box(
            f"head_brow_{side}", (side * 0.105, 0.18, 0.305),
            (0.155, 0.11, 0.055), mats["car_paint_crimson"], bevel=0.008,
            rot=(math.radians(10), side * math.radians(-16), -side * math.radians(18)), col=col
        ))
        # Swept crimson helmet cheek/temple guards
        h_parts.append(_add_chamfer_box(
            f"head_temple_{side}", (side * 0.185, -0.02, 0.22),
            (0.08, 0.34, 0.28), mats["car_paint_crimson"], bevel=0.014,
            rot=(0, side * math.radians(-8), 0), col=col
        ))
        # Swept brushed-titanium ear sensor pods & combat antennae blades!
        h_parts.append(_add_cylinder(
            f"head_ear_{side}", (side * 0.17, -0.04, 0.22), (side * 0.24, -0.04, 0.22),
            0.068, mats["brushed_titanium"], segs=16, bevel=0.006, col=col
        ))
        h_parts.append(_add_chamfer_box(
            f"head_antenna_{side}", (side * 0.235, -0.09, 0.38),
            (0.028, 0.09, 0.30), mats["brushed_titanium"], bevel=0.005,
            rot=(math.radians(-26), side * math.radians(12), 0), taper_top=(0.55, 0.45), col=col
        ))
        # Recessed dark optical socket
        h_parts.append(_add_chamfer_box(
            f"head_eye_socket_{side}", (side * 0.085, 0.165, 0.245),
            (0.115, 0.06, 0.058), mats["chassis_black"], bevel=0.005,
            rot=(0, side * math.radians(-12), -side * math.radians(16)), col=col
        ))
        # BLAZING SHARP ELECTRIC-CYAN OPTICAL EYE VISOR!
        h_parts.append(_add_chamfer_box(
            f"head_optic_eye_{side}", (side * 0.085, 0.192, 0.244),
            (0.098, 0.028, 0.034), mats["optic_cyan"], bevel=0.004,
            rot=(0, side * math.radians(-14), -side * math.radians(16)), col=col
        ))

    # Recessed metallic nose bridge & inner jaw/chin block
    h_parts.append(_add_chamfer_box("head_nose_bridge", (0, 0.185, 0.22), (0.046, 0.07, 0.11), mats["brushed_titanium"], bevel=0.006, col=col))
    h_parts.append(_add_chamfer_box("head_chin_core", (0, 0.14, 0.10), (0.18, 0.16, 0.12), mats["dark_gunmetal"], bevel=0.012, taper_top=(1.15, 1.05), col=col))
    h_parts.append(_add_chamfer_box("head_chin_guard", (0, 0.195, 0.075), (0.11, 0.08, 0.075), mats["car_paint_crimson"], bevel=0.008, col=col))

    head_obj = _join_objects(h_parts, "skel_head", col)

    # 3. Animated Mechanical Battle-Mask Cheek/Mouth Plates (snap shut on reveal!)
    masks = {}
    for side, tag in [(-1, "L"), (1, "R")]:
        mp = [
            _add_chamfer_box(
                f"mask_plate_{tag}", (side * 0.072, 0.205, 0.145),
                (0.135, 0.055, 0.105), mats["brushed_titanium"], bevel=0.008,
                rot=(math.radians(-12), side * math.radians(10), -side * math.radians(24)), col=col
            ),
            _add_chamfer_box(
                f"mask_vent_{tag}", (side * 0.095, 0.215, 0.140),
                (0.065, 0.035, 0.038), mats["dark_gunmetal"], bevel=0.004,
                rot=(math.radians(-12), side * math.radians(10), -side * math.radians(24)), col=col
            ),
        ]
        masks[f"mask_{tag}"] = _join_objects(mp, f"skel_head_mask_{tag}", col)

    return {"neck": neck_obj, "head": head_obj, "mask_L": masks["mask_L"], "mask_R": masks["mask_R"]}


def build_all_robot_skeleton(mats, col):
    """Build all robot endoskeleton meshes in local joint coordinates."""
    skel = {}
    skel["pelvis"] = build_pelvis(mats, col)
    skel["chest"] = build_chest(mats, col)
    skel["thigh_L"] = build_thigh(-1, mats, col)
    skel["thigh_R"] = build_thigh(1, mats, col)
    skel["shin_L"] = build_shin(-1, mats, col)
    skel["shin_R"] = build_shin(1, mats, col)
    skel["foot_L"] = build_foot(-1, mats, col)
    skel["foot_R"] = build_foot(1, mats, col)
    skel["upper_arm_L"] = build_shoulder_and_upper_arm(-1, mats, col)
    skel["upper_arm_R"] = build_shoulder_and_upper_arm(1, mats, col)
    skel["forearm_L"] = build_forearm(-1, mats, col)
    skel["forearm_R"] = build_forearm(1, mats, col)
    skel["hand_L"] = build_articulated_hand(-1, mats, col)
    skel["hand_R"] = build_articulated_hand(1, mats, col)
    skel["head_parts"] = build_neck_and_head(mats, col)
    return skel
