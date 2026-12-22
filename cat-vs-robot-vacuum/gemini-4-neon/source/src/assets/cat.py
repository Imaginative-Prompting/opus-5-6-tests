"""Anatomically sculpted, rigged, and groomed 3D ginger mackerel tabby cat (Milo).

Coordinate convention (Rest Pose):
  +Y = forward (nose), -Y = backward (tail), +Z = up, X = left(-)/right(+)
  Floor = Z = 0.0
"""
import os
import sys
import math

_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
if _ROOT not in sys.path:
    sys.path.insert(0, _ROOT)

import numpy as np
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


# Exact anatomical joint coordinates in meters (real domestic shorthair proportions)
CAT_JOINTS = {
    "pelvis":      Vector((0.0, -0.125, 0.222)),
    "spine_1":     Vector((0.0, -0.055, 0.232)),
    "spine_2":     Vector((0.0,  0.025, 0.232)),
    "chest":       Vector((0.0,  0.105, 0.226)),
    "withers":     Vector((0.0,  0.158, 0.232)),
    "neck_1":      Vector((0.0,  0.184, 0.246)),
    "neck_2":      Vector((0.0,  0.212, 0.268)),
    "head":        Vector((0.0,  0.238, 0.286)),
    "nose_tip":    Vector((0.0,  0.312, 0.274)),
    "jaw":         Vector((0.0,  0.252, 0.260)),
    "jaw_tip":     Vector((0.0,  0.298, 0.252)),
    # Eyes & ears (positive X = right side of cat; mirrored for left)
    "eye_R":       Vector(( 0.0215, 0.274, 0.289)),
    "eye_L":       Vector((-0.0215, 0.274, 0.289)),
    "ear_base_R":  Vector(( 0.025,  0.226, 0.314)),
    "ear_tip_R":   Vector(( 0.047,  0.234, 0.368)),
    "ear_base_L":  Vector((-0.025,  0.226, 0.314)),
    "ear_tip_L":   Vector((-0.047,  0.234, 0.368)),
    # Forelimbs (digitigrade: scapula -> shoulder -> elbow -> wrist -> paw)
    "scapula_R":   Vector(( 0.033,  0.118, 0.254)),
    "shoulder_R":  Vector(( 0.044,  0.152, 0.194)),
    "elbow_R":     Vector(( 0.042,  0.104, 0.132)),
    "wrist_R":     Vector(( 0.040,  0.128, 0.052)),
    "paw_R":       Vector(( 0.040,  0.144, 0.015)),
    "paw_tip_R":   Vector(( 0.040,  0.168, 0.012)),
    # Hindlimbs (digitigrade: hip -> knee/stifle -> hock/tarsus -> paw)
    "hip_R":       Vector(( 0.044, -0.115, 0.214)),
    "knee_R":      Vector(( 0.052, -0.068, 0.154)),
    "hock_R":      Vector(( 0.044, -0.158, 0.094)),
    "hpaw_R":      Vector(( 0.044, -0.136, 0.015)),
    "hpaw_tip_R":  Vector(( 0.044, -0.112, 0.012)),
    # Tail (7 smooth segments extending back along -Y for clean rigging)
    "tail_base":   Vector((0.0, -0.160, 0.228)),
    "tail_len":    0.305,
    "tail_segs":   7,
}


def _add_ellipsoid(bm, center, radii, rot_euler=(0, 0, 0), u_segs=20, v_segs=14):
    """Add a smooth UV-sphere scaled/rotated as an anatomical sculpting volume."""
    ret = bmesh.ops.create_uvsphere(bm, u_segments=u_segs, v_segments=v_segs, radius=1.0)
    verts = ret['verts']
    rot = Euler(rot_euler, 'XYZ').to_matrix().to_4x4()
    scl = Matrix.Diagonal((radii[0], radii[1], radii[2], 1.0))
    mat = Matrix.Translation(Vector(center)) @ rot @ scl
    bmesh.ops.transform(bm, matrix=mat, verts=verts)
    return verts


def _add_loft_tube(bm, points, radii_xz, n_ring=18, cap_start=True, cap_end=True):
    """Build a smooth organic tapered tube along 3D centerline points with (rx, rz) cross-sections."""
    rings = []
    n = len(points)
    prev_up = Vector((0, 0, 1))

    for i, pt in enumerate(points):
        p = Vector(pt)
        if i == 0:
            tangent = (Vector(points[1]) - p).normalized()
        elif i == n - 1:
            tangent = (p - Vector(points[i - 1])).normalized()
        else:
            tangent = (Vector(points[i + 1]) - Vector(points[i - 1])).normalized()

        # Construct stable Frenet-like frame aligned with world X/Z
        if abs(tangent.dot(Vector((1, 0, 0)))) < 0.92:
            side = Vector((1, 0, 0))
            side = (side - tangent * side.dot(tangent)).normalized()
            up = tangent.cross(side).normalized()
            if up.z < 0 and abs(tangent.z) < 0.7:
                up = -up
                side = up.cross(tangent).normalized()
        else:
            up = (prev_up - tangent * prev_up.dot(tangent)).normalized()
            side = up.cross(tangent).normalized()
        prev_up = up

        rx, rz = radii_xz[i] if isinstance(radii_xz[i], (tuple, list)) else (radii_xz[i], radii_xz[i])
        ring = []
        for k in range(n_ring):
            ang = 2.0 * math.pi * k / n_ring
            offset = side * (math.cos(ang) * rx) + up * (math.sin(ang) * rz)
            ring.append(bm.verts.new(p + offset))
        rings.append(ring)

    for i in range(n - 1):
        r0, r1 = rings[i], rings[i + 1]
        for k in range(n_ring):
            kn = (k + 1) % n_ring
            try:
                bm.faces.new((r0[k], r0[kn], r1[kn], r1[k]))
            except ValueError:
                pass

    if cap_start:
        c = bm.verts.new(Vector(points[0]))
        for k in range(n_ring):
            kn = (k + 1) % n_ring
            try:
                bm.faces.new((rings[0][kn], rings[0][k], c))
            except ValueError:
                pass
    if cap_end:
        c = bm.verts.new(Vector(points[-1]))
        for k in range(n_ring):
            kn = (k + 1) % n_ring
            try:
                bm.faces.new((rings[-1][k], rings[-1][kn], c))
            except ValueError:
                pass


def _build_body_mesh(col):
    """Sculpt seamless anatomical feline body mesh via anatomical lofts + voxel remesh + smooth."""
    bm = bmesh.new()

    # 1. TORSO + NECK LOFT (pelvis -> waist -> ribcage -> chest -> sleek neck -> cranium)
    torso_pts = [
        (0.0, -0.178, 0.222),  # tail root transition
        (0.0, -0.155, 0.214),  # rear rump
        (0.0, -0.120, 0.205),  # pelvis / haunches
        (0.0, -0.075, 0.208),  # lumbar tuck
        (0.0, -0.020, 0.208),  # slender waist (tucked belly!)
        (0.0,  0.040, 0.198),  # rear ribcage
        (0.0,  0.095, 0.192),  # deep chest
        (0.0,  0.145, 0.202),  # front chest / shoulders
        (0.0,  0.180, 0.228),  # lower neck (smooth full transition, zero crease!)
        (0.0,  0.208, 0.256),  # mid neck
        (0.0,  0.230, 0.280),  # upper neck into cranium
    ]
    torso_rad = [
        (0.028, 0.026),
        (0.052, 0.048),
        (0.064, 0.064),
        (0.058, 0.056),
        (0.052, 0.050),
        (0.058, 0.062),
        (0.062, 0.068),
        (0.058, 0.064),
        (0.053, 0.054),
        (0.049, 0.048),
        (0.047, 0.045),
    ]
    _add_loft_tube(bm, torso_pts, torso_rad, n_ring=22)

    # Prominent feline chest ruff / sternum & sleek anatomical shoulder/haunch contours
    _add_ellipsoid(bm, (0.0, 0.154, 0.184), (0.044, 0.038, 0.044), (0.25, 0, 0))
    for s in (-1, 1):
        # Smooth integrated shoulder blades (scapulae) blending cleanly into upper back
        _add_ellipsoid(bm, (s * 0.032, 0.124, 0.222), (0.022, 0.038, 0.026), (0.25, s * 0.12, 0))
        # Muscular haunch curve blending into thigh
        _add_ellipsoid(bm, (s * 0.040, -0.116, 0.200), (0.030, 0.054, 0.050), (-0.12, s * 0.08, 0))

    # 2. FELINE HEAD & FACE SCULPT (wide cheekbones, domed cranium, classic domestic shorthair muzzle!)
    # Cranium (rounded wide feline skull)
    _add_ellipsoid(bm, (0.0, 0.238, 0.289), (0.049, 0.054, 0.045), (-0.06, 0, 0))
    # Forehead dome transitioning gently to nose bridge
    _add_ellipsoid(bm, (0.0, 0.264, 0.301), (0.038, 0.034, 0.028), (0.18, 0, 0))
    # Cheek puffs / zygomatic fullness
    for s in (-1, 1):
        _add_ellipsoid(bm, (s * 0.035, 0.254, 0.273), (0.027, 0.031, 0.025), (0.0, 0.0, s * -0.25))
        # Subtle brow ridge framing top of orbit
        _add_ellipsoid(bm, (s * 0.021, 0.273, 0.305), (0.017, 0.016, 0.011), (0.15, s * -0.25, s * -0.2))
        # Lower cheek rim framing bottom of orbit
        _add_ellipsoid(bm, (s * 0.023, 0.273, 0.271), (0.017, 0.016, 0.011), (-0.1, s * 0.15, 0))
    # Classic domestic shorthair nose bridge (extends gracefully forward!)
    _add_ellipsoid(bm, (0.0, 0.290, 0.284), (0.015, 0.028, 0.015), (-0.30, 0, 0))
    # Twin plump :3 whisker pads (muzzle pillows!)
    for s in (-1, 1):
        _add_ellipsoid(bm, (s * 0.0145, 0.298, 0.266), (0.016, 0.0195, 0.014), (-0.10, 0, s * -0.18))
    # Delicate rounded lower jaw & chin
    _add_ellipsoid(bm, (0.0, 0.276, 0.254), (0.024, 0.028, 0.014), (0.08, 0, 0))
    _add_ellipsoid(bm, (0.0, 0.295, 0.253), (0.014, 0.016, 0.0105), (0.10, 0, 0))

    # 3. FORELIMBS (Digitigrade: shoulder -> tucked elbow -> slender forearm -> wrist -> 4-toed paw)
    for s in (-1, 1):
        arm_pts = [
            (s * 0.044, 0.146, 0.200),  # shoulder
            (s * 0.044, 0.126, 0.164),  # mid humerus
            (s * 0.042, 0.106, 0.132),  # elbow (tucked back!)
            (s * 0.041, 0.118, 0.094),  # upper forearm
            (s * 0.040, 0.128, 0.056),  # wrist / carpus
            (s * 0.040, 0.138, 0.026),  # metacarpal
            (s * 0.040, 0.149, 0.016),  # paw center
        ]
        arm_rad = [
            (0.028, 0.032),
            (0.024, 0.027),
            (0.020, 0.023),
            (0.017, 0.019),
            (0.0135, 0.0145),
            (0.014, 0.013),
            (0.018, 0.014),
        ]
        _add_loft_tube(bm, arm_pts, arm_rad, n_ring=16)
        # Compact rounded feline front paw + 4 subtle toes
        _add_ellipsoid(bm, (s * 0.040, 0.151, 0.015), (0.020, 0.022, 0.013))
        for ti, (tx, ty) in enumerate([(-0.011, 0.014), (-0.004, 0.019), (0.004, 0.019), (0.011, 0.014)]):
            _add_ellipsoid(bm, (s * 0.040 + tx, 0.151 + ty, 0.012), (0.0068, 0.0095, 0.0085))

    # 4. HINDLIMBS (Digitigrade: thigh -> forward knee -> curved calf -> prominent sharp hock -> paw)
    for s in (-1, 1):
        leg_pts = [
            (s * 0.046, -0.114, 0.212),  # hip
            (s * 0.052, -0.088, 0.182),  # upper thigh
            (s * 0.052, -0.072, 0.152),  # knee / stifle (angles forward!)
            (s * 0.048, -0.114, 0.126),  # muscular calf
            (s * 0.044, -0.156, 0.094),  # sharp feline hock / calcaneus!
            (s * 0.044, -0.148, 0.056),  # slender metatarsal
            (s * 0.044, -0.136, 0.024),  # ankle
            (s * 0.044, -0.126, 0.015),  # hind paw
        ]
        leg_rad = [
            (0.034, 0.042),
            (0.030, 0.036),
            (0.025, 0.028),
            (0.021, 0.025),
            (0.0145, 0.018),
            (0.013, 0.014),
            (0.014, 0.013),
            (0.018, 0.014),
        ]
        _add_loft_tube(bm, leg_pts, leg_rad, n_ring=16)
        # Compact rounded feline hind paw + 4 toes
        _add_ellipsoid(bm, (s * 0.044, -0.124, 0.015), (0.019, 0.024, 0.013))
        for tx, ty in [(-0.010, 0.016), (-0.0035, 0.021), (0.0035, 0.021), (0.010, 0.016)]:
            _add_ellipsoid(bm, (s * 0.044 + tx, -0.124 + ty, 0.012), (0.0066, 0.0095, 0.0085))

    # 5. TAIL (Gracefully tapered 7-section feline tail extending along -Y)
    t_base = CAT_JOINTS["tail_base"]
    t_len = CAT_JOINTS["tail_len"]
    n_t = 14
    tail_pts = []
    tail_rad = []
    for i in range(n_t + 1):
        u = i / n_t
        y = t_base.y - u * t_len
        # Very gentle rest-pose lift so it's clean to rig and never clips legs
        z = t_base.z + 0.012 * math.sin(u * math.pi * 0.8)
        r = 0.021 * (1.0 - 0.38 * u) if u < 0.85 else 0.013 * (1.0 - 0.55 * (u - 0.85) / 0.15)
        tail_pts.append((0.0, y, z))
        tail_rad.append((r, r))
    _add_loft_tube(bm, tail_pts, tail_rad, n_ring=14)

    mesh = bpy.data.meshes.new("Milo_Body_Mesh")
    bm.to_mesh(mesh)
    bm.free()

    body = bpy.data.objects.new("Milo_Body", mesh)
    link_to_collection(body, col)

    # Create temporary eye-socket & subtle mouth-cleft cutters so eyes sit deeply in real orbits
    cut_bm = bmesh.new()
    for s in (-1, 1):
        eye_c = Vector((s * 0.0215, 0.277, 0.289))
        _add_ellipsoid(cut_bm, eye_c, (0.0148, 0.017, 0.0142), u_segs=16, v_segs=12)
    # Subtle mouth cavity recess between whisker pads and chin (allows clean jaw opening for HISS!)
    _add_ellipsoid(cut_bm, (0.0, 0.288, 0.258), (0.019, 0.018, 0.0055), (0.12, 0, 0), u_segs=16, v_segs=10)
    cut_mesh = bpy.data.meshes.new("Milo_Cutter_Tmp")
    cut_bm.to_mesh(cut_mesh)
    cut_bm.free()
    cutter = bpy.data.objects.new("Milo_Cutter_Tmp", cut_mesh)
    link_to_collection(cutter, col)

    # Apply Voxel Remesh FIRST to fuse all anatomical volumes into one seamless manifold skin
    bpy.context.view_layer.objects.active = body
    body.select_set(True)

    rem1 = body.modifiers.new("Fuse", 'REMESH')
    rem1.mode = 'VOXEL'
    rem1.voxel_size = 0.0040
    rem1.use_smooth_shade = True
    bpy.ops.object.modifier_apply(modifier=rem1.name)

    # Carve eye sockets and mouth recess cleanly
    bool_mod = body.modifiers.new("CarveSockets", 'BOOLEAN')
    bool_mod.operation = 'DIFFERENCE'
    bool_mod.object = cutter
    bool_mod.solver = 'EXACT' if hasattr(bool_mod, 'solver') else 'FAST'
    try:
        bpy.ops.object.modifier_apply(modifier=bool_mod.name)
    except Exception:
        body.modifiers.remove(bool_mod)
    bpy.data.objects.remove(cutter, do_unlink=True)
    bpy.data.meshes.remove(cut_mesh, do_unlink=True)

    # Second light voxel remesh + smooth to round eye rims & soften all anatomical transitions
    rem2 = body.modifiers.new("CleanVoxel", 'REMESH')
    rem2.mode = 'VOXEL'
    rem2.voxel_size = 0.0044
    rem2.adaptivity = 0.0008
    rem2.use_smooth_shade = True
    bpy.ops.object.modifier_apply(modifier=rem2.name)

    sm = body.modifiers.new("OrganicSmooth", 'SMOOTH')
    sm.factor = 0.55
    sm.iterations = 8
    bpy.ops.object.modifier_apply(modifier=sm.name)

    # Clean decimate down to ~16k-20k smooth faces (fast skinning & UV unwrap while super smooth)
    n_polys = len(body.data.polygons)
    if n_polys > 20000:
        dec = body.modifiers.new("TargetPoly", 'DECIMATE')
        dec.ratio = 18000.0 / float(n_polys)
        bpy.ops.object.modifier_apply(modifier=dec.name)

    set_smooth_shading(body)

    # Create clean non-overlapping UV map required by DeformCurvesOnSurface
    bpy.ops.object.select_all(action='DESELECT')
    body.select_set(True)
    bpy.context.view_layer.objects.active = body
    bpy.ops.object.mode_set(mode='EDIT')
    bpy.ops.mesh.select_all(action='SELECT')
    bpy.ops.uv.smart_project(angle_limit=math.radians(66.0), island_margin=0.015)
    bpy.ops.object.mode_set(mode='OBJECT')

    # Store rest_position & bake rich tabby undercoat colors AFTER exiting Edit Mode so nothing resets them!
    verts = body.data.vertices
    n_v = len(verts)
    co_arr = np.empty(n_v * 3, dtype=np.float32)
    verts.foreach_get('co', co_arr)
    if 'rest_position' in body.data.attributes:
        body.data.attributes.remove(body.data.attributes['rest_position'])
    a = body.data.attributes.new('rest_position', 'FLOAT_VECTOR', 'POINT')
    a.data.foreach_set('vector', co_arr)
    _bake_tabby_vertex_colors(body.data, co_arr.reshape(-1, 3))

    return body


def _build_ear_mesh(name, side, col):
    """Build a sculpted, cupped, softly rounded-tip feline pinna with furry outer shell & recessed pink concha."""
    bm = bmesh.new()
    n_u = 18
    n_v = 12
    rings = []
    height = 0.058

    for iv in range(n_v + 1):
        v = iv / n_v
        # Soft broad base tapering smoothly to gently rounded feline tip
        w = 0.029 * ((1.0 - v) ** 0.62) + 0.0045 * (1.0 - v * 0.7)
        depth = 0.014 * (1.0 - 0.72 * v)
        thick = 0.0068 * (1.0 - 0.52 * v)  # substantial furry ear cartilage thickness!
        z = -0.008 + v * (height + 0.008)  # root buried 8mm inside skull so zero seam!
        x_shift = side * (0.018 * v + 0.005 * v * v)
        y_shift = 0.007 * math.sin(v * math.pi * 0.75)

        ring = []
        for iu in range(n_u):
            ang = 2.0 * math.pi * iu / n_u
            ca, sa = math.cos(ang), math.sin(ang)
            lx = ca * w
            cup = -depth * (1.0 - ca * ca)
            if sa > 0:
                ly = cup + thick * 0.36 * sa
            else:
                ly = cup + thick * 0.95 * sa
            rot_z = side * -0.45
            rx = lx * math.cos(rot_z) - ly * math.sin(rot_z)
            ry = lx * math.sin(rot_z) + ly * math.cos(rot_z)
            ring.append(bm.verts.new(Vector((x_shift + rx, y_shift + ry, z))))
        rings.append(ring)

    for iv in range(n_v):
        r0, r1 = rings[iv], rings[iv + 1]
        for iu in range(n_u):
            iun = (iu + 1) % n_u
            bm.faces.new((r0[iu], r0[iun], r1[iun], r1[iu]))

    tip_c = bm.verts.new(Vector((side * 0.023, 0.003, height + 0.003)))
    for iu in range(n_u):
        iun = (iu + 1) % n_u
        bm.faces.new((rings[-1][iu], rings[-1][iun], tip_c))

    mesh = bpy.data.meshes.new(name + "_Mesh")
    bm.to_mesh(mesh)
    bm.free()

    ear = bpy.data.objects.new(name, mesh)
    link_to_collection(ear, col)

    base_pos = CAT_JOINTS["ear_base_R"] if side > 0 else CAT_JOINTS["ear_base_L"]
    ear.location = base_pos

    # Bake warm marmalade ginger color onto outer ear (avoid dark brown ear border!)
    wpts = np.array([base_pos + v.co for v in mesh.vertices], dtype=np.float32)
    rgba = np.tile(np.array([[0.48, 0.145, 0.028, 1.0]], dtype=np.float32), (len(wpts), 1))
    ca = mesh.color_attributes.new('SkinTabby', 'FLOAT_COLOR', 'POINT')
    ca.data.foreach_set('color', rgba.ravel())

    # Restrict soft dusty-pink inner concha strictly to the recessed center bowl!
    # Thick outer ear rim & tip remain warm ginger!
    for poly in mesh.polygons:
        nrm = poly.normal
        c = poly.center
        # Un-rotate into ear local width coordinate
        rot_z = side * 0.45
        cx = (c.x - side * (0.018 * max(0.0, c.z / height)))
        cy = c.y
        lx = cx * math.cos(rot_z) - cy * math.sin(rot_z)
        v_frac = max(0.0, min(1.0, c.z / height))
        w_local = 0.029 * ((1.0 - v_frac) ** 0.62) + 0.0045
        in_bowl = (nrm.y > 0.55) and (0.10 < v_frac < 0.76) and (abs(lx) < w_local * 0.58)
        poly.material_index = 1 if in_bowl else 0

    sub = ear.modifiers.new("Subsurf", 'SUBSURF')
    sub.levels = 1
    sub.render_levels = 2
    set_smooth_shading(ear)
    return ear


def _build_eye_assembly(side, col, iris_mat, cornea_mat, lid_mat):
    """Build 2-layer realistic feline eyeball (iris+pupil + glossy cornea) + upper/lower eyelids."""
    suffix = "R" if side > 0 else "L"
    eye_center = CAT_JOINTS["eye_R"] if side > 0 else CAT_JOINTS["eye_L"]
    r_eye = 0.0124

    # 1. Inner Eyeball (Iris oriented along +Y forward)
    bm = bmesh.new()
    bmesh.ops.create_uvsphere(bm, u_segments=32, v_segments=20, radius=r_eye)
    # Rotate sphere so north pole (+Z) points along +Y (forward), giving polar radial UVs centered on pupil!
    bmesh.ops.rotate(bm, matrix=Euler((-math.pi / 2.0, 0, 0), 'XYZ').to_matrix(), verts=bm.verts)
    mesh = bpy.data.meshes.new(f"Milo_Eye_{suffix}_Mesh")
    bm.to_mesh(mesh)
    bm.free()

    # Create planar front UV centered on the pupil (+Y pole) so iris texture & vertical slit shader align cleanly
    uv_layer = mesh.uv_layers.new(name="UVMap")
    for poly in mesh.polygons:
        for li in poly.loop_indices:
            v = mesh.vertices[mesh.loops[li].vertex_index].co
            # Map X and Z on front hemisphere to [0, 1] centered at (0.5, 0.5)
            u = 0.5 + (v.x / (r_eye * 1.42))
            vv = 0.5 + (v.z / (r_eye * 1.42))
            uv_layer.data[li].uv = (u, vv)

    eye_obj = bpy.data.objects.new(f"Milo_Eye_{suffix}", mesh)
    eye_obj.location = eye_center
    # Slight realistic outward angle (~12 deg)
    eye_obj.rotation_euler = (0.0, 0.0, side * -0.18)
    eye_obj.data.materials.append(iris_mat)
    set_smooth_shading(eye_obj)
    link_to_collection(eye_obj, col)

    # 2. Outer Glossy Wet Cornea Dome (gives sparkling studio catchlights!)
    bm_c = bmesh.new()
    bmesh.ops.create_uvsphere(bm_c, u_segments=28, v_segments=18, radius=r_eye * 1.045)
    # Slightly bulge the front cornea (+Y) like a real feline lens
    for v in bm_c.verts:
        if v.co.y > 0.003:
            v.co.y += 0.0014 * ((v.co.y / r_eye) ** 2)
    cmesh = bpy.data.meshes.new(f"Milo_Cornea_{suffix}_Mesh")
    bm_c.to_mesh(cmesh)
    bm_c.free()
    cornea_obj = bpy.data.objects.new(f"Milo_Cornea_{suffix}", cmesh)
    cornea_obj.parent = eye_obj
    cornea_obj.data.materials.append(cornea_mat)
    set_smooth_shading(cornea_obj)
    link_to_collection(cornea_obj, col)

    # 3. Articulated Upper & Lower Eyelid Shells (WIDE OPEN in neutral pose! Crisp dark feline eyeliner!)
    lids = {}
    for which, lat_min, lat_max in [("Up", 0.56, 1.48), ("Dn", -1.42, -0.52)]:
        bm_l = bmesh.new()
        r_in = r_eye * 1.055
        r_out = r_eye * 1.135
        nu, nv = 24, 6
        grid_in, grid_out = [], []
        for iv in range(nv + 1):
            t = iv / nv
            lat = lat_min + t * (lat_max - lat_min)
            row_in, row_out = [], []
            for iu in range(nu + 1):
                s_u = iu / nu
                lon = -1.35 + s_u * 2.70
                # Classic feline almond slant (outer corner slightly lifted!)
                almond = 0.12 * (s_u - 0.5) * side * (1.0 - abs(2.0 * t - 1.0) * 0.35)
                clat = lat + almond
                dx = math.cos(clat) * math.sin(lon)
                dy = math.cos(clat) * math.cos(lon)
                dz = math.sin(clat)
                row_in.append(bm_l.verts.new(Vector((dx, dy, dz)) * r_in))
                row_out.append(bm_l.verts.new(Vector((dx, dy, dz)) * r_out))
            grid_in.append(row_in)
            grid_out.append(row_out)

        for iv in range(nv):
            for iu in range(nu):
                bm_l.faces.new((grid_out[iv][iu], grid_out[iv][iu + 1], grid_out[iv + 1][iu + 1], grid_out[iv + 1][iu]))
                bm_l.faces.new((grid_in[iv][iu], grid_in[iv + 1][iu], grid_in[iv + 1][iu + 1], grid_in[iv][iu + 1]))
        rim_iv = 0 if which == "Up" else nv
        for iu in range(nu):
            if which == "Up":
                bm_l.faces.new((grid_in[rim_iv][iu], grid_in[rim_iv][iu + 1], grid_out[rim_iv][iu + 1], grid_out[rim_iv][iu]))
            else:
                bm_l.faces.new((grid_out[rim_iv][iu], grid_out[rim_iv][iu + 1], grid_in[rim_iv][iu + 1], grid_in[rim_iv][iu]))

        lmesh = bpy.data.meshes.new(f"Milo_Lid_{suffix}_{which}_Mesh")
        bm_l.to_mesh(lmesh)
        bm_l.free()
        lid_obj = bpy.data.objects.new(f"Milo_Lid_{suffix}_{which}", lmesh)
        lid_obj.location = eye_center
        lid_obj.rotation_euler = (0.0, 0.0, side * -0.18)
        lid_obj.data.materials.append(lid_mat)
        set_smooth_shading(lid_obj)
        link_to_collection(lid_obj, col)
        lids[which] = lid_obj

    return eye_obj, cornea_obj, lids


def _build_facial_details(col, nose_mat, tooth_mat, tongue_mat, whisker_mat, bean_mat):
    """Build sculpted rose-pink cat nose, fangs, tongue, curved whiskers, and paw toe beans."""
    # 1. Triangular sculpted rose-pink rhinarium (clean sculpted feline nose leather + subtle nostrils)
    bm = bmesh.new()
    # Sculpted rounded upside-down triangle / T-shape feline nose
    bmesh.ops.create_uvsphere(bm, u_segments=24, v_segments=16, radius=1.0)
    for v in bm.verts:
        x, y, z = v.co.x, v.co.y, v.co.z
        # Flatten front/back, taper bottom smoothly into classic cat-nose triangle
        w = 0.0082 * (0.58 + 0.45 * max(-0.8, z))
        h = 0.0056
        d = 0.0046
        # Slight central dip on top bridge & subtle philtrum indentation on lower edge
        dip_top = -0.0008 * max(0.0, z) * math.exp(-((x / 0.35) ** 2))
        dip_bot = -0.0009 * max(0.0, -z) * math.exp(-((x / 0.25) ** 2))
        # Soft subtle recessed nostril dimples (clean heart/triangle silhouette!)
        nostril = 0.0
        for sx in (-0.42, 0.42):
            dist2 = ((x - sx) / 0.24) ** 2 + ((z + 0.04) / 0.24) ** 2
            if y > 0.25:
                nostril -= 0.00085 * math.exp(-dist2)
        v.co = Vector((x * w, 0.311 + y * d + nostril, 0.275 + z * h + dip_top + dip_bot))
    nmesh = bpy.data.meshes.new("Milo_Nose_Mesh")
    bm.to_mesh(nmesh)
    bm.free()
    nose = bpy.data.objects.new("Milo_Nose", nmesh)
    nose.data.materials.append(nose_mat)
    set_smooth_shading(nose)
    link_to_collection(nose, col)

    # 1b. Delicate Sculpted ':3' Feline Mouth Smile & Philtrum Line right below nose!
    m_lip = bpy.data.curves.new("Milo_LipLine_Curve", type='CURVE')
    m_lip.dimensions = '3D'
    m_lip.bevel_depth = 0.00085
    m_lip.bevel_resolution = 2
    # Vertical philtrum cleft from nose bottom -> upper lip center
    sp_p = m_lip.splines.new('POLY')
    sp_p.points.add(1)
    sp_p.points[0].co = (0.0, 0.3125, 0.2705, 1.0)
    sp_p.points[1].co = (0.0, 0.3118, 0.2640, 1.0)
    # Curved ':3' feline smile wings left & right!
    for s in (-1, 1):
        sp_w = m_lip.splines.new('POLY')
        pts_w = [
            (0.0, 0.3118, 0.2640),
            (s * 0.0055, 0.3105, 0.2615),
            (s * 0.0115, 0.3065, 0.2620),
            (s * 0.0165, 0.3005, 0.2648),
        ]
        sp_w.points.add(len(pts_w) - 1)
        for idx, pt in enumerate(pts_w):
            sp_w.points[idx].co = (*pt, 1.0)
    lip_mat, _, _ = make_principled_material("Milo_Lip_Mat", base_color=(0.12, 0.045, 0.035, 1.0), roughness=0.45)
    lip_obj = bpy.data.objects.new("Milo_LipLine", m_lip)
    lip_obj.data.materials.append(lip_mat)
    link_to_collection(lip_obj, col)

    # 2. Dark Sculpted Open-Mouth Interior + Forward White Fangs + Pink Tongue (crisp fierce HISS!)
    mouth_dark_mat, _, _ = make_principled_material("Milo_MouthCav_Mat", base_color=(0.09, 0.012, 0.015, 1.0), roughness=0.35)
    bm_mc = bmesh.new()
    _add_ellipsoid(bm_mc, (0.0, 0.3055, 0.2595), (0.0185, 0.0085, 0.0102), (0.14, 0, 0), u_segs=16, v_segs=10)
    mc_mesh = bpy.data.meshes.new("Milo_MouthCav_Mesh")
    bm_mc.to_mesh(mc_mesh)
    bm_mc.free()
    mouth_cav = bpy.data.objects.new("Milo_MouthCav", mc_mesh)
    mouth_cav.data.materials.append(mouth_dark_mat)
    set_smooth_shading(mouth_cav)
    link_to_collection(mouth_cav, col)

    def make_fangs(name, z_base, direction):
        bm_f = bmesh.new()
        for s in (-1, 1):
            pts = [
                (s * 0.0092, 0.3145, z_base),
                (s * 0.0088, 0.3168, z_base + direction * 0.0040),
                (s * 0.0084, 0.3176, z_base + direction * 0.0078),
            ]
            _add_loft_tube(bm_f, pts, [(0.0023, 0.0023), (0.0014, 0.0014), (0.00030, 0.00030)], n_ring=8)
        fmesh = bpy.data.meshes.new(name + "_Mesh")
        bm_f.to_mesh(fmesh)
        bm_f.free()
        obj = bpy.data.objects.new(name, fmesh)
        obj.data.materials.append(tooth_mat)
        set_smooth_shading(obj)
        link_to_collection(obj, col)
        return obj

    upper_fangs = make_fangs("Milo_UpperFangs", 0.2665, -1.0)
    lower_fangs = make_fangs("Milo_LowerFangs", 0.2535, +1.0)

    # 3. Pink Tongue (parented to mouth_open group!)
    bm_t = bmesh.new()
    _add_ellipsoid(bm_t, (0.0, 0.3118, 0.2555), (0.0105, 0.0085, 0.0032), (0.22, 0, 0), u_segs=14, v_segs=10)
    tmesh = bpy.data.meshes.new("Milo_Tongue_Mesh")
    bm_t.to_mesh(tmesh)
    bm_t.free()
    tongue = bpy.data.objects.new("Milo_Tongue", tmesh)
    tongue.data.materials.append(tongue_mat)
    set_smooth_shading(tongue)
    link_to_collection(tongue, col)

    # 4. Graceful Translucent Curved Whiskers (delicate curved feline vibrissae: 3 rows on muzzle pads + 3 eyebrow wisps)
    wdata = bpy.data.curves.new("Milo_Whiskers_Curve", type='CURVE')
    wdata.dimensions = '3D'
    wdata.bevel_depth = 0.00028
    wdata.bevel_resolution = 2
    wdata.resolution_u = 8

    def add_whisker(p0, direction, length, droop):
        sp = wdata.splines.new('POLY')
        n_pts = 7
        sp.points.add(n_pts - 1)
        d = Vector(direction).normalized()
        for k in range(n_pts):
            u = k / (n_pts - 1)
            pt = Vector(p0) + d * (u * length) + Vector((0.0, -0.017 * u * u, -droop * (u ** 1.85)))
            sp.points[k].co = (pt.x, pt.y, pt.z, 1.0)
            sp.points[k].radius = max(0.10, 1.0 - 0.88 * u)

    for s in (-1, 1):
        rows = [
            (0.297, 0.2700, 0.066, 0.014,  0.11),
            (0.301, 0.2668, 0.074, 0.019,  0.02),
            (0.300, 0.2632, 0.062, 0.021, -0.08),
        ]
        for ry, rz, base_len, droop, z_pitch in rows:
            for col_i, (dx, dy, len_m) in enumerate([(0.017, 0.003, 0.90), (0.021, -0.002, 1.04), (0.024, -0.007, 0.86)]):
                p0 = (s * dx, ry + dy, rz)
                direction = (s * 0.93, 0.14 - col_i * 0.11, z_pitch)
                add_whisker(p0, direction, base_len * len_m, droop)
        # 3 delicate eyebrow (superciliary) whiskers arching up gracefully!
        for k in range(3):
            p0 = (s * (0.015 + k * 0.0045), 0.281 - k * 0.002, 0.307 - k * 0.001)
            direction = (s * (0.52 + k * 0.14), 0.25, 0.72 - k * 0.07)
            add_whisker(p0, direction, 0.034 + k * 0.004, 0.015)

    whiskers = bpy.data.objects.new("Milo_Whiskers", wdata)
    whiskers.data.materials.append(whisker_mat)
    link_to_collection(whiskers, col)

    # 5. Paw Pads ("Toe Beans") under all 4 paws
    paws_info = [
        ("FL", (-0.040,  0.151, 0.0035)),
        ("FR", ( 0.040,  0.151, 0.0035)),
        ("HL", (-0.044, -0.124, 0.0035)),
        ("HR", ( 0.044, -0.124, 0.0035)),
    ]
    paw_beans = {}
    for key, (px, py, pz) in paws_info:
        bm_p = bmesh.new()
        _add_ellipsoid(bm_p, (px, py - 0.002, pz), (0.0095, 0.009, 0.003), u_segs=10, v_segs=8)
        for tx, ty in [(-0.010, 0.011), (-0.0035, 0.015), (0.0035, 0.015), (0.010, 0.011)]:
            _add_ellipsoid(bm_p, (px + tx, py + ty, pz), (0.0042, 0.0052, 0.0028), u_segs=8, v_segs=6)
        pmesh = bpy.data.meshes.new(f"Milo_Beans_{key}_Mesh")
        bm_p.to_mesh(pmesh)
        bm_p.free()
        pobj = bpy.data.objects.new(f"Milo_Beans_{key}", pmesh)
        pobj.data.materials.append(bean_mat)
        set_smooth_shading(pobj)
        link_to_collection(pobj, col)
        paw_beans[key] = pobj

    return {
        "nose": nose,
        "lip_line": lip_obj,
        "mouth_cav": mouth_cav,
        "upper_fangs": upper_fangs,
        "lower_fangs": lower_fangs,
        "tongue": tongue,
        "whiskers": whiskers,
        "paw_beans": paw_beans,
    }


def _build_tabby_color_nodes(nt, pos_socket, x_off=-900):
    """Build procedural 3D ginger mackerel tabby coat color graph driven by rest_position.

    Returns an output RGB socket with:
      - Rich golden-ginger base coat
      - Dark burnt-sienna mackerel vertical flank stripes & dorsal spine stripe
      - Classic forehead 'M' markings & cheek mascara stripes
      - Crisp dark ringed tail bands
      - Warm cream-white whisker pads, chin, chest bib, belly, and 4 white 'socks' paws
    """
    sep = nt.nodes.new('ShaderNodeSeparateXYZ')
    sep.location = (x_off, 200)
    nt.links.new(pos_socket, sep.inputs['Vector'])

    # Organic distortion noise so stripes wiggle like real feline fur
    noise_warp = nt.nodes.new('ShaderNodeTexNoise')
    noise_warp.location = (x_off, -60)
    noise_warp.inputs['Scale'].default_value = 9.5
    noise_warp.inputs['Detail'].default_value = 5.0
    noise_warp.inputs['Roughness'].default_value = 0.55
    nt.links.new(pos_socket, noise_warp.inputs['Vector'])

    noise_fine = nt.nodes.new('ShaderNodeTexNoise')
    noise_fine.location = (x_off, -280)
    noise_fine.inputs['Scale'].default_value = 42.0
    noise_fine.inputs['Detail'].default_value = 4.0
    nt.links.new(pos_socket, noise_fine.inputs['Vector'])

    # --- 1. FLANK MACKEREL STRIPES & RINGED TAIL (along Y with curved Z droop + warp) ---
    # stripe_phase = Y * 52 + abs(X) * 14 - Z * 12 + warp * 4.5
    m_y = nt.nodes.new('ShaderNodeMath')
    m_y.operation = 'MULTIPLY'
    m_y.inputs[1].default_value = 54.0
    nt.links.new(sep.outputs['Y'], m_y.inputs[0])

    m_w = nt.nodes.new('ShaderNodeMath')
    m_w.operation = 'MULTIPLY'
    m_w.inputs[1].default_value = 4.2
    nt.links.new(noise_warp.outputs['Fac'], m_w.inputs[0])

    m_z = nt.nodes.new('ShaderNodeMath')
    m_z.operation = 'MULTIPLY'
    m_z.inputs[1].default_value = -10.0
    nt.links.new(sep.outputs['Z'], m_z.inputs[0])

    add1 = nt.nodes.new('ShaderNodeMath')
    add1.operation = 'ADD'
    nt.links.new(m_y.outputs['Value'], add1.inputs[0])
    nt.links.new(m_w.outputs['Value'], add1.inputs[1])

    add2 = nt.nodes.new('ShaderNodeMath')
    add2.operation = 'ADD'
    nt.links.new(add1.outputs['Value'], add2.inputs[0])
    nt.links.new(m_z.outputs['Value'], add2.inputs[1])

    sin_stripe = nt.nodes.new('ShaderNodeMath')
    sin_stripe.operation = 'SINE'
    nt.links.new(add2.outputs['Value'], sin_stripe.inputs[0])

    ramp_stripe = nt.nodes.new('ShaderNodeValToRGB')
    ramp_stripe.color_ramp.elements[0].position = 0.25
    ramp_stripe.color_ramp.elements[0].color = (0, 0, 0, 1)
    ramp_stripe.color_ramp.elements[1].position = 0.72
    ramp_stripe.color_ramp.elements[1].color = (1, 1, 1, 1)
    nt.links.new(sin_stripe.outputs['Value'], ramp_stripe.inputs['Fac'])

    # --- 2. DORSAL SPINE DARK STRIPE (|X| < 0.025 and Z > 0.215) ---
    abs_x = nt.nodes.new('ShaderNodeMath')
    abs_x.operation = 'ABSOLUTE'
    nt.links.new(sep.outputs['X'], abs_x.inputs[0])

    dorsal_x = nt.nodes.new('ShaderNodeMapRange')
    dorsal_x.inputs['From Min'].default_value = 0.008
    dorsal_x.inputs['From Max'].default_value = 0.032
    dorsal_x.inputs['To Min'].default_value = 1.0
    dorsal_x.inputs['To Max'].default_value = 0.0
    nt.links.new(abs_x.outputs['Value'], dorsal_x.inputs['Value'])

    dorsal_z = nt.nodes.new('ShaderNodeMapRange')
    dorsal_z.inputs['From Min'].default_value = 0.220
    dorsal_z.inputs['From Max'].default_value = 0.250
    dorsal_z.inputs['To Min'].default_value = 0.0
    dorsal_z.inputs['To Max'].default_value = 1.0
    nt.links.new(sep.outputs['Z'], dorsal_z.inputs['Value'])

    dorsal_mask = nt.nodes.new('ShaderNodeMath')
    dorsal_mask.operation = 'MULTIPLY'
    nt.links.new(dorsal_x.outputs['Result'], dorsal_mask.inputs[0])
    nt.links.new(dorsal_z.outputs['Result'], dorsal_mask.inputs[1])

    # Forehead tabby M stripes (Y > 0.23 and Z > 0.315): sin(|X| * 145)
    fh_y = nt.nodes.new('ShaderNodeMapRange')
    fh_y.inputs['From Min'].default_value = 0.230
    fh_y.inputs['From Max'].default_value = 0.265
    nt.links.new(sep.outputs['Y'], fh_y.inputs['Value'])

    fh_z = nt.nodes.new('ShaderNodeMapRange')
    fh_z.inputs['From Min'].default_value = 0.312
    fh_z.inputs['From Max'].default_value = 0.332
    nt.links.new(sep.outputs['Z'], fh_z.inputs['Value'])

    fh_zone = nt.nodes.new('ShaderNodeMath')
    fh_zone.operation = 'MULTIPLY'
    nt.links.new(fh_y.outputs['Result'], fh_zone.inputs[0])
    nt.links.new(fh_z.outputs['Result'], fh_zone.inputs[1])

    fh_freq = nt.nodes.new('ShaderNodeMath')
    fh_freq.operation = 'MULTIPLY'
    fh_freq.inputs[1].default_value = 165.0
    nt.links.new(abs_x.outputs['Value'], fh_freq.inputs[0])

    fh_sin = nt.nodes.new('ShaderNodeMath')
    fh_sin.operation = 'COSINE'
    nt.links.new(fh_freq.outputs['Value'], fh_sin.inputs[0])

    fh_sharp = nt.nodes.new('ShaderNodeMapRange')
    fh_sharp.inputs['From Min'].default_value = 0.2
    fh_sharp.inputs['From Max'].default_value = 0.8
    nt.links.new(fh_sin.outputs['Value'], fh_sharp.inputs['Value'])

    fh_stripe = nt.nodes.new('ShaderNodeMath')
    fh_stripe.operation = 'MULTIPLY'
    nt.links.new(fh_zone.outputs['Value'], fh_stripe.inputs[0])
    nt.links.new(fh_sharp.outputs['Result'], fh_stripe.inputs[1])

    # Combine tabby stripes (flank + dorsal + forehead)
    comb_s1 = nt.nodes.new('ShaderNodeMath')
    comb_s1.operation = 'MAXIMUM'
    nt.links.new(ramp_stripe.outputs['Color'], comb_s1.inputs[0])
    nt.links.new(dorsal_mask.outputs['Value'], comb_s1.inputs[1])

    comb_stripes = nt.nodes.new('ShaderNodeMath')
    comb_stripes.operation = 'MAXIMUM'
    nt.links.new(comb_s1.outputs['Value'], comb_stripes.inputs[0])
    nt.links.new(fh_stripe.outputs['Value'], comb_stripes.inputs[1])

    # Base ginger -> rich burnt-sienna mackerel stripe mix (high-contrast cinematic tabby!)
    mix_ginger = nt.nodes.new('ShaderNodeMix')
    mix_ginger.data_type = 'RGBA'
    mix_ginger.inputs['A'].default_value = (0.62, 0.175, 0.030, 1.0)  # Rich warm marmalade ginger
    mix_ginger.inputs['B'].default_value = (0.12, 0.022, 0.004, 1.0)  # Deep chestnut-sienna tabby stripe
    nt.links.new(comb_stripes.outputs['Value'], mix_ginger.inputs['Factor'])

    # Subtle golden-apricot micro variation across coat
    mix_var = nt.nodes.new('ShaderNodeMix')
    mix_var.data_type = 'RGBA'
    mix_var.inputs['B'].default_value = (0.76, 0.28, 0.060, 1.0)
    var_fac = nt.nodes.new('ShaderNodeMath')
    var_fac.operation = 'MULTIPLY'
    var_fac.inputs[1].default_value = 0.22
    nt.links.new(noise_fine.outputs['Fac'], var_fac.inputs[0])
    nt.links.new(var_fac.outputs['Value'], mix_var.inputs['Factor'])
    nt.links.new(mix_ginger.outputs['Result'], mix_var.inputs['A'])

    # --- 3. CREAM-WHITE MARKINGS: Paws ("socks"), Whisker Pads/Chin, Chest Bib & Belly ---
    # 3a. White socks on all 4 paws (Z < 0.052)
    sock_mask = nt.nodes.new('ShaderNodeMapRange')
    sock_mask.inputs['From Min'].default_value = 0.034
    sock_mask.inputs['From Max'].default_value = 0.058
    sock_mask.inputs['To Min'].default_value = 1.0
    sock_mask.inputs['To Max'].default_value = 0.0
    nt.links.new(sep.outputs['Z'], sock_mask.inputs['Value'])

    # 3b. Cream muzzle puffs + chin ONLY (strictly below eyes: Y > 0.276, Z < 0.274, |X| < 0.025)
    muz_y = nt.nodes.new('ShaderNodeMapRange')
    muz_y.inputs['From Min'].default_value = 0.274
    muz_y.inputs['From Max'].default_value = 0.294
    nt.links.new(sep.outputs['Y'], muz_y.inputs['Value'])

    muz_z = nt.nodes.new('ShaderNodeMapRange')
    muz_z.inputs['From Min'].default_value = 0.262
    muz_z.inputs['From Max'].default_value = 0.276
    muz_z.inputs['To Min'].default_value = 1.0
    muz_z.inputs['To Max'].default_value = 0.0
    nt.links.new(sep.outputs['Z'], muz_z.inputs['Value'])

    muz_x = nt.nodes.new('ShaderNodeMapRange')
    muz_x.inputs['From Min'].default_value = 0.014
    muz_x.inputs['From Max'].default_value = 0.028
    muz_x.inputs['To Min'].default_value = 1.0
    muz_x.inputs['To Max'].default_value = 0.0
    nt.links.new(abs_x.outputs['Value'], muz_x.inputs['Value'])

    muz_1 = nt.nodes.new('ShaderNodeMath')
    muz_1.operation = 'MULTIPLY'
    nt.links.new(muz_y.outputs['Result'], muz_1.inputs[0])
    nt.links.new(muz_z.outputs['Result'], muz_1.inputs[1])

    muz_mask = nt.nodes.new('ShaderNodeMath')
    muz_mask.operation = 'MULTIPLY'
    nt.links.new(muz_1.outputs['Value'], muz_mask.inputs[0])
    nt.links.new(muz_x.outputs['Result'], muz_mask.inputs[1])

    # 3c. Fluffy cream front chest bib & throat ONLY (strictly front-underside so back of neck stays rich ginger!)
    bib_x = nt.nodes.new('ShaderNodeMapRange')
    bib_x.inputs['From Min'].default_value = 0.012
    bib_x.inputs['From Max'].default_value = 0.036
    bib_x.inputs['To Min'].default_value = 1.0
    bib_x.inputs['To Max'].default_value = 0.0
    nt.links.new(abs_x.outputs['Value'], bib_x.inputs['Value'])

    bib_y = nt.nodes.new('ShaderNodeMapRange')
    bib_y.inputs['From Min'].default_value = 0.165
    bib_y.inputs['From Max'].default_value = 0.205
    nt.links.new(sep.outputs['Y'], bib_y.inputs['Value'])

    bib_z = nt.nodes.new('ShaderNodeMapRange')
    bib_z.inputs['From Min'].default_value = 0.205
    bib_z.inputs['From Max'].default_value = 0.242
    bib_z.inputs['To Min'].default_value = 1.0
    bib_z.inputs['To Max'].default_value = 0.0
    nt.links.new(sep.outputs['Z'], bib_z.inputs['Value'])

    bib_1 = nt.nodes.new('ShaderNodeMath')
    bib_1.operation = 'MULTIPLY'
    nt.links.new(bib_x.outputs['Result'], bib_1.inputs[0])
    nt.links.new(bib_y.outputs['Result'], bib_1.inputs[1])

    bib_mask = nt.nodes.new('ShaderNodeMath')
    bib_mask.operation = 'MULTIPLY'
    nt.links.new(bib_1.outputs['Value'], bib_mask.inputs[0])
    nt.links.new(bib_z.outputs['Result'], bib_mask.inputs[1])

    # 3d. Soft cream belly underside (Z < 0.165 and Y between -0.10 and 0.15 and |X| < 0.032)
    bel_z = nt.nodes.new('ShaderNodeMapRange')
    bel_z.inputs['From Min'].default_value = 0.130
    bel_z.inputs['From Max'].default_value = 0.168
    bel_z.inputs['To Min'].default_value = 0.85
    bel_z.inputs['To Max'].default_value = 0.0
    nt.links.new(sep.outputs['Z'], bel_z.inputs['Value'])

    bel_mask = nt.nodes.new('ShaderNodeMath')
    bel_mask.operation = 'MULTIPLY'
    nt.links.new(bib_x.outputs['Result'], bel_mask.inputs[0])
    nt.links.new(bel_z.outputs['Result'], bel_mask.inputs[1])

    # Combine all cream-white masks
    w1 = nt.nodes.new('ShaderNodeMath')
    w1.operation = 'MAXIMUM'
    nt.links.new(sock_mask.outputs['Result'], w1.inputs[0])
    nt.links.new(muz_mask.outputs['Value'], w1.inputs[1])

    w2 = nt.nodes.new('ShaderNodeMath')
    w2.operation = 'MAXIMUM'
    nt.links.new(bib_mask.outputs['Value'], w2.inputs[0])
    nt.links.new(bel_mask.outputs['Value'], w2.inputs[1])

    white_mask = nt.nodes.new('ShaderNodeMath')
    white_mask.operation = 'MAXIMUM'
    nt.links.new(w1.outputs['Value'], white_mask.inputs[0])
    nt.links.new(w2.outputs['Value'], white_mask.inputs[1])

    # Final coat color: Ginger tabby blended with warm ivory-cream markings
    mix_final = nt.nodes.new('ShaderNodeMix')
    mix_final.data_type = 'RGBA'
    mix_final.inputs['B'].default_value = (0.86, 0.76, 0.62, 1.0)  # Warm natural cream-white
    nt.links.new(white_mask.outputs['Value'], mix_final.inputs['Factor'])
    nt.links.new(mix_var.outputs['Result'], mix_final.inputs['A'])

    return mix_final.outputs['Result']


def _bake_tabby_vertex_colors(mesh, pts_xyz):
    """Bake warm mackerel ginger tabby undercoat color directly into a FLOAT_COLOR attribute.

    Immune to Armature/CorrectiveSmooth modifiers, eliminating any pale scalp peeking through fur!
    """
    x, y, z = pts_xyz[:, 0], pts_xyz[:, 1], pts_xyz[:, 2]
    abs_x = np.abs(x)
    stripe = 0.5 + 0.5 * np.sin(y * 54.0 - z * 10.0 + 1.8 * np.sin(x * 22.0 + y * 15.0))
    stripe = np.clip((stripe - 0.28) / 0.44, 0.0, 1.0)
    dorsal = np.clip((0.032 - abs_x) / 0.024, 0.0, 1.0) * np.clip((z - 0.215) / 0.030, 0.0, 1.0)
    s_fac = np.maximum(stripe, dorsal)[:, None]

    # Slightly deeper warm ginger undercoat so hair partings look naturally plush!
    c_ginger = np.array([[0.46, 0.13, 0.022]], dtype=np.float32)
    c_dark = np.array([[0.12, 0.025, 0.005]], dtype=np.float32)
    c_cream = np.array([[0.76, 0.66, 0.54]], dtype=np.float32)
    col = c_ginger * (1.0 - s_fac) + c_dark * s_fac

    # Cream masks matching fur shader: socks, whisker pads/chin, front chest bib
    sock = np.clip((0.055 - z) / 0.022, 0.0, 1.0)
    muz = (
        np.clip((y - 0.276) / 0.018, 0.0, 1.0)
        * np.clip((0.273 - z) / 0.013, 0.0, 1.0)
        * np.clip((0.026 - abs_x) / 0.012, 0.0, 1.0)
    )
    bib = (
        np.clip((0.035 - abs_x) / 0.020, 0.0, 1.0)
        * np.clip((y - 0.168) / 0.035, 0.0, 1.0)
        * np.clip((0.238 - z) / 0.032, 0.0, 1.0)
    )
    wmask = np.maximum(sock, np.maximum(muz, bib))[:, None]
    col = col * (1.0 - wmask) + c_cream * wmask

    rgba = np.concatenate([col, np.ones((len(pts_xyz), 1), dtype=np.float32)], axis=1)
    if 'SkinTabby' in mesh.color_attributes:
        mesh.color_attributes.remove(mesh.color_attributes['SkinTabby'])
    ca = mesh.color_attributes.new('SkinTabby', 'FLOAT_COLOR', 'POINT')
    ca.data.foreach_set('color', rgba.ravel())


def _create_cat_materials(rig_obj):
    """Create all studio-grade materials for Milo: tabby skin, Principled Hair fur, animatable pupil eyes, wet cornea, pink nose, whiskers."""
    # 1. Undercoat Skin Material (rich warm tabby undercoat matching fur 100% — slot 0 cleared cleanly!)
    skin_mat, snt, sbsdf = make_principled_material(
        "Milo_Skin_Mat",
        base_color=(0.38, 0.105, 0.020, 1.0),
        roughness=0.92,
        sheen_weight=0.0,
        specular_ior_level=0.12,
        subsurface_weight=0.0,
    )
    vc = snt.nodes.new('ShaderNodeAttribute')
    vc.attribute_name = 'SkinTabby'
    snt.links.new(vc.outputs['Color'], sbsdf.inputs['Base Color'])

    # 2. Inner Ear Soft Dusty-Rose Skin
    ear_inner_mat, _, _ = make_principled_material(
        "Milo_EarInner_Mat",
        base_color=(0.58, 0.30, 0.25, 1.0),
        roughness=0.72,
        subsurface_weight=0.35,
        subsurface_scale=0.010,
        sheen_weight=0.45,
    )

    # 3. Real Groomed Fur Material (Plush Pixar-style mix: 62% Principled Hair + 38% Velvety Diffuse -> ZERO harsh white fireflies!)
    fur_mat = bpy.data.materials.new("Milo_Fur_Mat")
    fur_mat.use_nodes = True
    fnt = fur_mat.node_tree
    fnt.nodes.clear()
    fout = fnt.nodes.new('ShaderNodeOutputMaterial')
    fout.location = (620, 0)

    hair_bsdf = fnt.nodes.new('ShaderNodeBsdfHairPrincipled')
    hair_bsdf.location = (120, 120)
    hair_bsdf.parametrization = 'COLOR'
    hair_bsdf.inputs['Roughness'].default_value = 0.56
    hair_bsdf.inputs['Radial Roughness'].default_value = 0.62
    hair_bsdf.inputs['Coat'].default_value = 0.0
    hair_bsdf.inputs['IOR'].default_value = 1.38  # Soft natural feline hair cuticle (zero plastic white glare!)
    hair_bsdf.inputs['Random Roughness'].default_value = 0.14

    diff_bsdf = fnt.nodes.new('ShaderNodeBsdfDiffuse')
    diff_bsdf.location = (120, -140)
    diff_bsdf.inputs['Roughness'].default_value = 0.72

    mix_sh = fnt.nodes.new('ShaderNodeMixShader')
    mix_sh.location = (400, 0)
    mix_sh.inputs['Fac'].default_value = 0.38
    fnt.links.new(hair_bsdf.outputs['BSDF'], mix_sh.inputs[1])
    fnt.links.new(diff_bsdf.outputs['BSDF'], mix_sh.inputs[2])
    fnt.links.new(mix_sh.outputs['Shader'], fout.inputs['Surface'])

    attr_fur_rp = fnt.nodes.new('ShaderNodeAttribute')
    attr_fur_rp.attribute_name = 'cat_rest_pos'
    fur_tabby = _build_tabby_color_nodes(fnt, attr_fur_rp.outputs['Vector'])

    # Subtle root darkening & sunlit tip warmth via Hair Info -> Intercept
    hinfo = fnt.nodes.new('ShaderNodeHairInfo')
    hinfo.location = (-280, -320)
    tip_ramp = fnt.nodes.new('ShaderNodeValToRGB')
    tip_ramp.location = (-80, -320)
    tip_ramp.color_ramp.elements[0].position = 0.0
    tip_ramp.color_ramp.elements[0].color = (0.48, 0.42, 0.38, 1.0)  # slightly darker roots for plush depth
    e_mid = tip_ramp.color_ramp.elements.new(0.55)
    e_mid.color = (1.0, 0.98, 0.95, 1.0)
    tip_ramp.color_ramp.elements[-1].position = 1.0
    tip_ramp.color_ramp.elements[-1].color = (1.08, 1.04, 0.96, 1.0)  # warm luminous fur tips
    fnt.links.new(hinfo.outputs['Intercept'], tip_ramp.inputs['Fac'])

    mul_fur = fnt.nodes.new('ShaderNodeMix')
    mul_fur.data_type = 'RGBA'
    mul_fur.blend_type = 'MULTIPLY'
    mul_fur.inputs['Factor'].default_value = 1.0
    fnt.links.new(fur_tabby, mul_fur.inputs['A'])
    fnt.links.new(tip_ramp.outputs['Color'], mul_fur.inputs['B'])
    fnt.links.new(mul_fur.outputs['Result'], hair_bsdf.inputs['Color'])
    fnt.links.new(mul_fur.outputs['Result'], diff_bsdf.inputs['Color'])

    # 4. Expressive Cat Eye Material (emerald-gold iris image + animatable vertical slit -> round saucer pupil!)
    iris_mat = bpy.data.materials.new("Milo_EyeIris_Mat")
    iris_mat.use_nodes = True
    ent = iris_mat.node_tree
    ent.nodes.clear()
    eout = ent.nodes.new('ShaderNodeOutputMaterial')
    eout.location = (600, 0)
    ebsdf = ent.nodes.new('ShaderNodeBsdfPrincipled')
    ebsdf.location = (320, 0)
    ebsdf.inputs['Roughness'].default_value = 0.14
    ebsdf.inputs['Coat Weight'].default_value = 0.8
    ebsdf.inputs['Coat Roughness'].default_value = 0.02
    ent.links.new(ebsdf.outputs['BSDF'], eout.inputs['Surface'])

    uv_node = ent.nodes.new('ShaderNodeTexCoord')
    sep_uv = ent.nodes.new('ShaderNodeSeparateXYZ')
    ent.links.new(uv_node.outputs['UV'], sep_uv.inputs['Vector'])

    # Center UV at (0.5, 0.5) -> dx, dy
    sub_u = ent.nodes.new('ShaderNodeMath')
    sub_u.operation = 'SUBTRACT'
    sub_u.inputs[1].default_value = 0.5
    ent.links.new(sep_uv.outputs['X'], sub_u.inputs[0])

    sub_v = ent.nodes.new('ShaderNodeMath')
    sub_v.operation = 'SUBTRACT'
    sub_v.inputs[1].default_value = 0.5
    ent.links.new(sep_uv.outputs['Y'], sub_v.inputs[0])

    # Animatable pupil_size node (driven by Milo_Rig["pupil_size"] from 0.15 slit to 0.85 saucer!)
    pupil_val = ent.nodes.new('ShaderNodeValue')
    pupil_val.name = "PupilSize"
    pupil_val.outputs[0].default_value = 0.42

    drv = pupil_val.outputs[0].driver_add("default_value").driver
    drv.type = 'SCRIPTED'
    var = drv.variables.new()
    var.name = "p"
    var.type = 'SINGLE_PROP'
    var.targets[0].id = rig_obj
    var.targets[0].data_path = '["pupil_size"]'
    drv.expression = "max(0.10, min(0.92, p))"

    # Cat pupil geometry: rx = 0.045 + 0.255 * p (narrow vertical slit when p small, wide circle when p large!)
    # ry = 0.245 + 0.065 * p (stays tall vertically like a real feline pupil!)
    rx_mul = ent.nodes.new('ShaderNodeMath')
    rx_mul.operation = 'MULTIPLY_ADD'
    rx_mul.inputs[1].default_value = 0.265
    rx_mul.inputs[2].default_value = 0.032
    ent.links.new(pupil_val.outputs[0], rx_mul.inputs[0])

    ry_mul = ent.nodes.new('ShaderNodeMath')
    ry_mul.operation = 'MULTIPLY_ADD'
    ry_mul.inputs[1].default_value = 0.075
    ry_mul.inputs[2].default_value = 0.235
    ent.links.new(pupil_val.outputs[0], ry_mul.inputs[0])

    # Elliptical slit distance: (dx/rx)^2 + (dy/ry)^2
    div_x = ent.nodes.new('ShaderNodeMath')
    div_x.operation = 'DIVIDE'
    ent.links.new(sub_u.outputs['Value'], div_x.inputs[0])
    ent.links.new(rx_mul.outputs['Value'], div_x.inputs[1])

    div_y = ent.nodes.new('ShaderNodeMath')
    div_y.operation = 'DIVIDE'
    ent.links.new(sub_v.outputs['Value'], div_y.inputs[0])
    ent.links.new(ry_mul.outputs['Value'], div_y.inputs[1])

    sq_x = ent.nodes.new('ShaderNodeMath')
    sq_x.operation = 'POWER'
    sq_x.inputs[1].default_value = 2.0
    ent.links.new(div_x.outputs['Value'], sq_x.inputs[0])

    sq_y = ent.nodes.new('ShaderNodeMath')
    sq_y.operation = 'POWER'
    sq_y.inputs[1].default_value = 2.0
    ent.links.new(div_y.outputs['Value'], sq_y.inputs[0])

    p_dist = ent.nodes.new('ShaderNodeMath')
    p_dist.operation = 'ADD'
    ent.links.new(sq_x.outputs['Value'], p_dist.inputs[0])
    ent.links.new(sq_y.outputs['Value'], p_dist.inputs[1])

    # Crisp smooth edge of vertical slit pupil (0 inside pupil -> 1 outside in iris)
    pupil_mask = ent.nodes.new('ShaderNodeMapRange')
    pupil_mask.inputs['From Min'].default_value = 0.88
    pupil_mask.inputs['From Max'].default_value = 1.12
    ent.links.new(p_dist.outputs['Value'], pupil_mask.inputs['Value'])

    # Iris texture
    iris_tex = ent.nodes.new('ShaderNodeTexImage')
    iris_path = os.path.join(TEX_DIR, "cat_eye_iris.png")
    if os.path.exists(iris_path):
        iris_tex.image = load_image_cached(iris_path, 'sRGB')
    ent.links.new(uv_node.outputs['UV'], iris_tex.inputs['Vector'])

    # Mix jet-black deep pupil with luminous emerald-gold iris
    mix_eye = ent.nodes.new('ShaderNodeMix')
    mix_eye.data_type = 'RGBA'
    mix_eye.inputs['A'].default_value = (0.004, 0.004, 0.005, 1.0)
    ent.links.new(pupil_mask.outputs['Result'], mix_eye.inputs['Factor'])
    ent.links.new(iris_tex.outputs['Color'], mix_eye.inputs['B'])
    ent.links.new(mix_eye.outputs['Result'], ebsdf.inputs['Base Color'])

    # Subtle internal tapetum glow (tiny 0.08 emission on iris so cat eyes stay vibrant & readable even in shadow!)
    ent.links.new(mix_eye.outputs['Result'], ebsdf.inputs['Emission Color'])
    ebsdf.inputs['Emission Strength'].default_value = 0.10

    # 5. Wet Translucent Cornea Glass
    cornea_mat, _, _ = make_principled_material(
        "Milo_Cornea_Mat",
        base_color=(1.0, 1.0, 1.0, 1.0),
        roughness=0.008,
        transmission_weight=1.0,
        ior=1.38,
        coat_weight=1.0,
        coat_roughness=0.005,
        specular_ior_level=0.8,
    )

    # 6. Eyelid Material (warm dark espresso eyeliner rim — sleek and subtle around glowing emerald eyes!)
    lid_mat, _, _ = make_principled_material(
        "Milo_Eyelid_Mat",
        base_color=(0.055, 0.022, 0.012, 1.0),
        roughness=0.38,
        sheen_weight=0.25,
    )

    # 7. Wet Rose-Pink Nose Leather (velvety matte-moist feline leather)
    nose_mat, _, _ = make_principled_material(
        "Milo_Nose_Mat",
        base_color=(0.74, 0.29, 0.28, 1.0),
        roughness=0.42,
        coat_weight=0.22,
        coat_roughness=0.25,
        subsurface_weight=0.30,
        subsurface_scale=0.006,
    )

    # 8. Teeth, Tongue, Whiskers, Paw Beans
    tooth_mat, _, _ = make_principled_material(
        "Milo_Tooth_Mat", base_color=(0.94, 0.92, 0.85, 1.0), roughness=0.16, coat_weight=0.5
    )
    tongue_mat, _, _ = make_principled_material(
        "Milo_Tongue_Mat", base_color=(0.86, 0.34, 0.36, 1.0), roughness=0.32, coat_weight=0.35, subsurface_weight=0.4
    )
    whisker_mat, _, _ = make_principled_material(
        "Milo_Whisker_Mat",
        base_color=(0.96, 0.94, 0.90, 1.0),
        roughness=0.22,
        transmission_weight=0.35,
        subsurface_weight=0.3,
        ior=1.5,
    )
    bean_mat, _, _ = make_principled_material(
        "Milo_PawBean_Mat",
        base_color=(0.68, 0.32, 0.30, 1.0),
        roughness=0.55,
        subsurface_weight=0.25,
    )

    return {
        "skin": skin_mat,
        "ear_inner": ear_inner_mat,
        "fur": fur_mat,
        "iris": iris_mat,
        "cornea": cornea_mat,
        "lid": lid_mat,
        "nose": nose_mat,
        "tooth": tooth_mat,
        "tongue": tongue_mat,
        "whisker": whisker_mat,
        "bean": bean_mat,
    }


def _build_armature(col):
    """Build clean 38-bone anatomical feline armature with animatable custom rig properties."""
    arm_data = bpy.data.armatures.new("Milo_Armature")
    arm_data.display_type = 'STICK'
    rig = bpy.data.objects.new("Milo_Rig", arm_data)
    link_to_collection(rig, col)

    # Custom animatable properties on Milo_Rig
    rig["pupil_size"] = 0.42
    rig["puff_amount"] = 0.0

    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode='EDIT')
    eb = arm_data.edit_bones

    def add_bone(name, head, tail, parent=None, connect=False, deform=True):
        b = eb.new(name)
        b.head = Vector(head)
        b.tail = Vector(tail)
        if (b.tail - b.head).length < 1e-4:
            b.tail = b.head + Vector((0, 0.01, 0))
        if parent is not None:
            b.parent = eb[parent]
            b.use_connect = connect
        b.use_deform = deform
        return b

    J = CAT_JOINTS
    # Root control on floor
    add_bone("root", (0, 0, 0), (0, 0.08, 0), parent=None, deform=False)

    # Spine & Neck & Head
    add_bone("pelvis",  J["pelvis"],  J["spine_1"], parent="root")
    add_bone("spine_1", J["spine_1"], J["spine_2"], parent="pelvis", connect=True)
    add_bone("spine_2", J["spine_2"], J["chest"],   parent="spine_1", connect=True)
    add_bone("chest",   J["chest"],   J["withers"], parent="spine_2", connect=True)
    add_bone("neck_1",  J["withers"], J["neck_2"],  parent="chest", connect=True)
    add_bone("neck_2",  J["neck_2"],  J["head"],    parent="neck_1", connect=True)
    add_bone("head",    J["head"],    J["nose_tip"], parent="neck_2", connect=True)

    # Jaw & Ears & Eyes & Eyelids (facial bones marked deform=False except jaw so body skinning stays crisp)
    add_bone("jaw", J["jaw"], J["jaw_tip"], parent="head", deform=True)
    for s, sfx in [(1, "R"), (-1, "L")]:
        add_bone(f"ear_{sfx}", J[f"ear_base_{sfx}"], J[f"ear_tip_{sfx}"], parent="head", deform=False)
        ec = J[f"eye_{sfx}"]
        add_bone(f"eye_{sfx}", ec, ec + Vector((0, 0.016, 0)), parent="head", deform=False)
        add_bone(f"lid_{sfx}_up", ec, ec + Vector((0, 0.014, 0.008)), parent="head", deform=False)
        add_bone(f"lid_{sfx}_dn", ec, ec + Vector((0, 0.014, -0.008)), parent="head", deform=False)

    # Tail (7 flexible segments!)
    tb = J["tail_base"]
    tlen = J["tail_len"]
    nsegs = J["tail_segs"]
    prev = "pelvis"
    for i in range(nsegs):
        u0 = i / nsegs
        u1 = (i + 1) / nsegs
        p0 = Vector((0.0, tb.y - u0 * tlen, tb.z + 0.012 * math.sin(u0 * math.pi * 0.8)))
        p1 = Vector((0.0, tb.y - u1 * tlen, tb.z + 0.012 * math.sin(u1 * math.pi * 0.8)))
        add_bone(f"tail_{i + 1}", p0, p1, parent=prev, connect=(i > 0))
        prev = f"tail_{i + 1}"

    # Forelimbs & Hindlimbs (mirrored symmetrically for L/R)
    for s, sfx in [(1, "R"), (-1, "L")]:
        def m(v):
            return Vector((v.x * s, v.y, v.z))

        # Forelimb
        add_bone(f"scapula_{sfx}",   m(J["scapula_R"]),  m(J["shoulder_R"]), parent="chest", connect=False)
        add_bone(f"upper_arm_{sfx}", m(J["shoulder_R"]), m(J["elbow_R"]),    parent=f"scapula_{sfx}", connect=True)
        add_bone(f"forearm_{sfx}",   m(J["elbow_R"]),    m(J["wrist_R"]),    parent=f"upper_arm_{sfx}", connect=True)
        add_bone(f"wrist_{sfx}",     m(J["wrist_R"]),    m(J["paw_R"]),      parent=f"forearm_{sfx}", connect=True)
        add_bone(f"paw_{sfx}",       m(J["paw_R"]),      m(J["paw_tip_R"]),  parent=f"wrist_{sfx}", connect=True)

        # Hindlimb
        add_bone(f"thigh_{sfx}",     m(J["hip_R"]),   m(J["knee_R"]),     parent="pelvis", connect=False)
        add_bone(f"shin_{sfx}",      m(J["knee_R"]),  m(J["hock_R"]),     parent=f"thigh_{sfx}", connect=True)
        add_bone(f"hock_{sfx}",      m(J["hock_R"]),  m(J["hpaw_R"]),     parent=f"shin_{sfx}", connect=True)
        add_bone(f"hind_paw_{sfx}",  m(J["hpaw_R"]),  m(J["hpaw_tip_R"]), parent=f"hock_{sfx}", connect=True)

    bpy.ops.object.mode_set(mode='OBJECT')

    # Use XYZ Euler on all pose bones for super clean, predictable procedural animation
    for pb in rig.pose.bones:
        pb.rotation_mode = 'XYZ'

    return rig


def _generate_groomed_fur(body, rig, fur_mat, col, n_curves=48000):
    """Generate biologically groomed cat fur curves deformed cleanly on the animated body mesh!

    Includes TWO curve states blended via Geometry Nodes by `Milo_Rig["puff_amount"]`:
      - pos_sleek: sleek combed domestic shorthair coat flowing naturally along anatomy
      - pos_puffed: Halloween bottle-brush tail + raised dorsal spine hackles!
    """
    mesh = body.data
    mesh.calc_loop_triangles()
    uv_layer = mesh.uv_layers.active.data

    # Extract triangle geometry & areas for uniform surface sampling
    tris = mesh.loop_triangles
    n_tris = len(tris)
    v_co = np.empty(len(mesh.vertices) * 3, dtype=np.float32)
    mesh.vertices.foreach_get('co', v_co)
    v_co = v_co.reshape(-1, 3)

    v_nrm = np.empty(len(mesh.vertices) * 3, dtype=np.float32)
    mesh.vertices.foreach_get('normal', v_nrm)
    v_nrm = v_nrm.reshape(-1, 3)

    tri_vi = np.empty(n_tris * 3, dtype=np.int32)
    tris.foreach_get('vertices', tri_vi)
    tri_vi = tri_vi.reshape(-1, 3)

    tri_li = np.empty(n_tris * 3, dtype=np.int32)
    tris.foreach_get('loops', tri_li)
    tri_li = tri_li.reshape(-1, 3)

    uv_all = np.empty(len(mesh.loops) * 2, dtype=np.float32)
    uv_layer.foreach_get('uv', uv_all)
    uv_all = uv_all.reshape(-1, 2)

    p0 = v_co[tri_vi[:, 0]]
    p1 = v_co[tri_vi[:, 1]]
    p2 = v_co[tri_vi[:, 2]]
    areas = 0.5 * np.linalg.norm(np.cross(p1 - p0, p2 - p0), axis=1)

    # Mask out eye sockets, nose tip, mouth interior, and bottom of paw pads!
    centers = (p0 + p1 + p2) / 3.0
    eye_L = np.array([-0.0215, 0.274, 0.289], dtype=np.float32)
    eye_R = np.array([ 0.0215, 0.274, 0.289], dtype=np.float32)
    nose_c = np.array([0.0, 0.311, 0.275], dtype=np.float32)
    mouth_c = np.array([0.0, 0.290, 0.258], dtype=np.float32)

    d_el = np.linalg.norm(centers - eye_L, axis=1)
    d_er = np.linalg.norm(centers - eye_R, axis=1)
    d_no = np.linalg.norm(centers - nose_c, axis=1)
    d_mo = np.linalg.norm(centers - mouth_c, axis=1)

    valid = (d_el > 0.0132) & (d_er > 0.0132) & (d_no > 0.0068) & (d_mo > 0.0095) & (centers[:, 2] > 0.008)
    # Extra lush fur density on face/nose-bridge and tail so close-ups look velvety plush!
    weight = areas * valid.astype(np.float32)
    head_boost = np.where(centers[:, 1] > 0.20, 2.8, 1.0)
    tail_boost = np.where(centers[:, 1] < -0.155, 1.55, 1.0)
    probs = weight * head_boost * tail_boost
    probs /= probs.sum()

    rng = np.random.default_rng(1337)
    chosen = rng.choice(n_tris, size=n_curves, p=probs)

    # Random barycentric coordinates
    r1 = np.sqrt(rng.random(n_curves, dtype=np.float32))
    r2 = rng.random(n_curves, dtype=np.float32)
    w0 = 1.0 - r1
    w1 = r1 * (1.0 - r2)
    w2 = r1 * r2

    vi = tri_vi[chosen]
    li = tri_li[chosen]

    roots = (w0[:, None] * v_co[vi[:, 0]] + w1[:, None] * v_co[vi[:, 1]] + w2[:, None] * v_co[vi[:, 2]])
    nrms = (w0[:, None] * v_nrm[vi[:, 0]] + w1[:, None] * v_nrm[vi[:, 1]] + w2[:, None] * v_nrm[vi[:, 2]])
    nrms /= np.maximum(np.linalg.norm(nrms, axis=1, keepdims=True), 1e-6)
    uvs = (w0[:, None] * uv_all[li[:, 0]] + w1[:, None] * uv_all[li[:, 1]] + w2[:, None] * uv_all[li[:, 2]])

    # --- ANATOMICAL FUR FLOW DIRECTION & LENGTH MAP ---
    x, y, z = roots[:, 0], roots[:, 1], roots[:, 2]
    abs_x = np.abs(x)

    # Default coat flows smoothly backward along -Y with gentle lateral wrap (NO center spine parting!)
    flow = np.zeros_like(roots)
    flow[:, 0] = np.clip(x * 2.5, -0.14, 0.14)
    flow[:, 1] = -0.94
    flow[:, 2] = -0.32

    # Head & face: smoothly blends into radial flow away from nose tip (ZERO hard neck collar seam!)
    head_w = np.clip((y - 0.175) / 0.065, 0.0, 1.0).astype(np.float32)
    head_w = head_w * head_w * (3.0 - 2.0 * head_w)
    from_nose = roots - np.array([0.0, 0.312, 0.275], dtype=np.float32)
    from_nose[:, 1] *= 1.15
    from_nose[:, 2] -= 0.015  # sweeps softly back-and-down across cheeks
    fn_len = np.maximum(np.linalg.norm(from_nose, axis=1, keepdims=True), 1e-5)
    head_flow = from_nose / fn_len
    flow = flow * (1.0 - head_w[:, None]) + head_flow * head_w[:, None]
    flow /= np.maximum(np.linalg.norm(flow, axis=1, keepdims=True), 1e-5)

    # Legs (below belly Z < 0.165 and Y between -0.175 and 0.175): flows smoothly DOWNWARD along leg!
    is_leg = (z < 0.165) & (y > -0.175) & (y < 0.180) & (abs_x > 0.018)
    if np.any(is_leg):
        flow[is_leg, 0] = np.clip(x[is_leg] * 1.5, -0.08, 0.08)
        flow[is_leg, 1] = -0.22
        flow[is_leg, 2] = -0.96

    # Tail (strictly Y < -0.165 AND Z > 0.190 so hind-leg hocks NEVER puff!): flows cleanly backward along -Y
    is_tail = (y < -0.165) & (z > 0.190)
    if np.any(is_tail):
        flow[is_tail, 0] = 0.0
        flow[is_tail, 1] = -1.0
        flow[is_tail, 2] = -0.08

    # Project flow onto surface tangent plane so fur lies smoothly along skin!
    dot_fn = np.sum(flow * nrms, axis=1, keepdims=True)
    tang = flow - dot_fn * nrms
    tang_len = np.linalg.norm(tang, axis=1, keepdims=True)
    tang = np.where(tang_len > 1e-4, tang / np.maximum(tang_len, 1e-4), np.array([0.0, -1.0, 0.0], dtype=np.float32))

    # Biological fur length per region (in meters — realistic sleek shorthair tabby!)
    length = np.full(n_curves, 0.0165, dtype=np.float32)
    # Short velvety fur on muzzle, chin & nose bridge (3.5mm -> 9mm — sleek adorable cat muzzle, no puffy beard!)
    d_face = np.linalg.norm(roots - np.array([0.0, 0.300, 0.274], dtype=np.float32), axis=1)
    length = np.where(d_face < 0.058, 0.0036 + 0.125 * d_face, length)
    # Cheek ruffs softly fuller!
    is_cheek = (y > 0.225) & (y < 0.275) & (z < 0.290) & (abs_x > 0.027)
    length = np.where(is_cheek, 0.0135, length)
    # Keep lower chin sleek & trim
    is_chin = (y > 0.268) & (z < 0.264)
    length = np.where(is_chin, 0.0055, length)
    # Fluffy chest ruff & belly (smoothly tapered across neck boundary so ZERO crease line!)
    chest_w = np.clip((y - 0.115) / 0.035, 0.0, 1.0) * np.clip((0.235 - y) / 0.045, 0.0, 1.0) * np.clip((0.255 - z) / 0.040, 0.0, 1.0)
    length = length * (1.0 - chest_w) + 0.020 * chest_w
    is_belly = (y > -0.11) & (y < 0.14) & (z < 0.165) & (abs_x < 0.036)
    length = np.where(is_belly, 0.018, length)
    # Sleek tapered legs (14mm upper leg -> 5.5mm velvety paws!)
    length = np.where(is_leg, 0.0055 + 0.0095 * np.clip(z / 0.165, 0.0, 1.0), length)
    # Lush tail fur!
    length = np.where(is_tail, 0.023, length)
    # Natural length variation
    length *= rng.uniform(0.82, 1.18, size=n_curves).astype(np.float32)

    # Random natural clumping / frizz jitter
    jitter = rng.normal(0.0, 0.14, size=(n_curves, 3)).astype(np.float32)

    # SLEEK direction: hugs skin at ~28° elevation (smooth blend over chest ruff!)
    elev_sleek = np.where(is_tail, 0.42, 0.30 + 0.14 * chest_w).astype(np.float32)
    dir_sleek = tang * (1.0 - elev_sleek[:, None]) + nrms * elev_sleek[:, None] + jitter * 0.25
    dir_sleek /= np.maximum(np.linalg.norm(dir_sleek, axis=1, keepdims=True), 1e-6)

    # PUFFED direction (realistic bristling Halloween bottle-brush tail + raised dorsal spine hackles!):
    is_hackles = (abs_x < 0.032) & (z > 0.218) & (y > -0.16) & (y < 0.17)
    puff_zone = np.where(is_tail, 0.88, np.where(is_hackles, 0.72, 0.04)).astype(np.float32)
    dir_puffed = dir_sleek * (1.0 - puff_zone[:, None]) + (nrms * 0.85 + tang * 0.25 + jitter * 0.30) * puff_zone[:, None]
    dir_puffed /= np.maximum(np.linalg.norm(dir_puffed, axis=1, keepdims=True), 1e-6)
    len_puffed = length * (1.0 + 0.28 * puff_zone)

    # Build 4 points per curve (root -> mid1 -> mid2 -> curved tip) for BOTH sleek & puffed states
    pts_per = 4
    t_vals = np.array([0.0, 0.33, 0.67, 1.0], dtype=np.float32)[None, :, None]
    gravity = np.array([0.0, 0.0, -0.0020], dtype=np.float32)[None, None, :]

    # Slight sleek curve bending closer to tangent toward the tip (scaled strictly by fur length!)
    curve_bend = (tang[:, None, :] * (0.26 * length[:, None, None]) + gravity * (length[:, None, None] / 0.018)) * (t_vals ** 2)
    pos_sleek = roots[:, None, :] + dir_sleek[:, None, :] * (length[:, None, None] * t_vals) + curve_bend
    pos_puffed = roots[:, None, :] + dir_puffed[:, None, :] * (len_puffed[:, None, None] * t_vals) + curve_bend * (1.0 - puff_zone[:, None, None])

    # Fine silky tapered hair radius (plush root -> delicate sharp tip)
    rad_profile = np.array([1.0, 0.78, 0.44, 0.12], dtype=np.float32)[None, :]
    base_rad = np.where(d_face < 0.055, 0.00046, np.where(is_tail, 0.00086, 0.00072)).astype(np.float32)[:, None]
    radii = (base_rad * rad_profile).ravel()

    # Create Hair Curves Datablock
    cdata = bpy.data.hair_curves.new("Milo_Fur_Curves")
    cdata.surface = body
    cdata.surface_uv_map = body.data.uv_layers.active.name
    cdata.add_curves([pts_per] * n_curves)

    cdata.points.foreach_set('position', pos_sleek.reshape(-1).astype(np.float32))
    rad_attr = cdata.attributes.new('radius', 'FLOAT', 'POINT')
    rad_attr.data.foreach_set('value', radii.astype(np.float32))

    uv_attr = cdata.attributes.new('surface_uv_coordinate', 'FLOAT2', 'CURVE')
    uv_attr.data.foreach_set('vector', uvs.reshape(-1).astype(np.float32))

    rp_attr = cdata.attributes.new('cat_rest_pos', 'FLOAT_VECTOR', 'CURVE')
    rp_attr.data.foreach_set('vector', roots.reshape(-1).astype(np.float32))

    ps_attr = cdata.attributes.new('pos_sleek', 'FLOAT_VECTOR', 'POINT')
    ps_attr.data.foreach_set('vector', pos_sleek.reshape(-1).astype(np.float32))

    pp_attr = cdata.attributes.new('pos_puffed', 'FLOAT_VECTOR', 'POINT')
    pp_attr.data.foreach_set('vector', pos_puffed.reshape(-1).astype(np.float32))

    fur_obj = bpy.data.objects.new("Milo_Fur", cdata)
    fur_obj.data.materials.append(fur_mat)
    link_to_collection(fur_obj, col)
    fur_obj.parent = body

    # Geometry Nodes Modifier: Blend(pos_sleek, pos_puffed, puff_amount) -> DeformCurvesOnSurface!
    mod = fur_obj.modifiers.new("FurDeformAndPuff", 'NODES')
    ng = bpy.data.node_groups.new("Milo_Fur_GN", 'GeometryNodeTree')
    ng.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry')
    ng.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry')

    gi = ng.nodes.new('NodeGroupInput')
    go = ng.nodes.new('NodeGroupOutput')
    a_sleek = ng.nodes.new('GeometryNodeInputNamedAttribute')
    a_sleek.data_type = 'FLOAT_VECTOR'
    a_sleek.inputs['Name'].default_value = 'pos_sleek'

    a_puff = ng.nodes.new('GeometryNodeInputNamedAttribute')
    a_puff.data_type = 'FLOAT_VECTOR'
    a_puff.inputs['Name'].default_value = 'pos_puffed'

    puff_val = ng.nodes.new('ShaderNodeValue')
    puff_val.name = "PuffVal"
    puff_val.outputs[0].default_value = 0.0
    drv = puff_val.outputs[0].driver_add("default_value").driver
    drv.type = 'SCRIPTED'
    var = drv.variables.new()
    var.name = "p"
    var.type = 'SINGLE_PROP'
    var.targets[0].id = rig
    var.targets[0].data_path = '["puff_amount"]'
    drv.expression = "max(0.0, min(1.0, p))"

    mix_pos = ng.nodes.new('ShaderNodeMix')
    mix_pos.data_type = 'VECTOR'
    ng.links.new(puff_val.outputs[0], mix_pos.inputs['Factor'])
    ng.links.new(a_sleek.outputs['Attribute'], mix_pos.inputs['A'])
    ng.links.new(a_puff.outputs['Attribute'], mix_pos.inputs['B'])

    set_pos = ng.nodes.new('GeometryNodeSetPosition')
    ng.links.new(gi.outputs['Geometry'], set_pos.inputs['Geometry'])
    ng.links.new(mix_pos.outputs['Result'], set_pos.inputs['Position'])

    deform = ng.nodes.new('GeometryNodeDeformCurvesOnSurface')
    ng.links.new(set_pos.outputs['Geometry'], deform.inputs['Curves'])
    ng.links.new(deform.outputs['Curves'], go.inputs['Geometry'])
    mod.node_group = ng

    return fur_obj


def _add_ear_fur(ear_obj, fur_mat, col, side):
    """Add short velvety ginger fur along the outer ear shell + soft wispy cream inner-ear tufts."""
    mesh = ear_obj.data
    mesh.calc_loop_triangles()
    tris = mesh.loop_triangles
    v_co = np.empty(len(mesh.vertices) * 3, dtype=np.float32)
    mesh.vertices.foreach_get('co', v_co)
    v_co = v_co.reshape(-1, 3)
    v_nrm = np.empty(len(mesh.vertices) * 3, dtype=np.float32)
    mesh.vertices.foreach_get('normal', v_nrm)
    v_nrm = v_nrm.reshape(-1, 3)

    tri_vi = np.empty(len(tris) * 3, dtype=np.int32)
    tris.foreach_get('vertices', tri_vi)
    tri_vi = tri_vi.reshape(-1, 3)
    tri_mat = np.array([mesh.polygons[t.polygon_index].material_index for t in tris], dtype=np.int32)

    p0, p1, p2 = v_co[tri_vi[:, 0]], v_co[tri_vi[:, 1]], v_co[tri_vi[:, 2]]
    areas = 0.5 * np.linalg.norm(np.cross(p1 - p0, p2 - p0), axis=1)
    # Mostly dense short fur on outer ginger ear (mat 0), plus sparse wispy tufts on inner edge (mat 1)
    weights = areas * np.where(tri_mat == 0, 1.0, 0.14)
    probs = weights / weights.sum()

    n_curves = 2200
    rng = np.random.default_rng(77 if side > 0 else 88)
    chosen = rng.choice(len(tris), size=n_curves, p=probs)
    r1 = np.sqrt(rng.random(n_curves, dtype=np.float32))
    r2 = rng.random(n_curves, dtype=np.float32)
    w0, w1, w2 = 1.0 - r1, r1 * (1.0 - r2), r1 * r2
    vi = tri_vi[chosen]
    is_inner = (tri_mat[chosen] == 1)

    roots = w0[:, None] * v_co[vi[:, 0]] + w1[:, None] * v_co[vi[:, 1]] + w2[:, None] * v_co[vi[:, 2]]
    nrms = w0[:, None] * v_nrm[vi[:, 0]] + w1[:, None] * v_nrm[vi[:, 1]] + w2[:, None] * v_nrm[vi[:, 2]]
    nrms /= np.maximum(np.linalg.norm(nrms, axis=1, keepdims=True), 1e-6)

    # Outer ear fur sweeps smoothly upward toward ear tip; inner tufts sweep gently inward-upward
    tip_dir = np.array([side * 0.30, 0.10, 0.94], dtype=np.float32)[None, :]
    in_dir = np.array([-side * 0.45, 0.55, 0.65], dtype=np.float32)[None, :]
    flow = np.where(is_inner[:, None], in_dir, tip_dir)
    tang = flow - np.sum(flow * nrms, axis=1, keepdims=True) * nrms
    tang /= np.maximum(np.linalg.norm(tang, axis=1, keepdims=True), 1e-5)

    jitter = rng.normal(0.0, 0.12, size=(n_curves, 3)).astype(np.float32)
    d = tang * 0.78 + nrms * 0.22 + jitter * 0.15
    d /= np.maximum(np.linalg.norm(d, axis=1, keepdims=True), 1e-6)

    length = np.where(is_inner, 0.0115, 0.0055).astype(np.float32) * rng.uniform(0.75, 1.25, size=n_curves).astype(np.float32)
    t_vals = np.array([0.0, 0.5, 1.0], dtype=np.float32)[None, :, None]
    pts = roots[:, None, :] + d[:, None, :] * (length[:, None, None] * t_vals)

    rad_prof = np.array([1.0, 0.60, 0.12], dtype=np.float32)[None, :]
    radii = (np.where(is_inner, 0.00032, 0.00044).astype(np.float32)[:, None] * rad_prof).ravel()

    cdata = bpy.data.hair_curves.new(ear_obj.name + "_FurCurves")
    cdata.add_curves([3] * n_curves)
    cdata.points.foreach_set('position', pts.reshape(-1).astype(np.float32))
    rad_a = cdata.attributes.new('radius', 'FLOAT', 'POINT')
    rad_a.data.foreach_set('value', radii.astype(np.float32))

    # Color inner wisps cream & outer ear fur pure warm marmalade ginger (seamless with forehead!)
    rp_world = np.where(
        is_inner[:, None],
        np.array([[0.0, 0.285, 0.268]], dtype=np.float32),
        np.array([[0.032, 0.220, 0.295]], dtype=np.float32),
    )
    rp_a = cdata.attributes.new('cat_rest_pos', 'FLOAT_VECTOR', 'CURVE')
    rp_a.data.foreach_set('vector', rp_world.reshape(-1).astype(np.float32))

    efur = bpy.data.objects.new(ear_obj.name + "_Fur", cdata)
    efur.data.materials.append(fur_mat)
    efur.parent = ear_obj
    link_to_collection(efur, col)
    return efur


def _bind_object_to_bone(obj, rig, bone_name):
    """Parent a rigid detail mesh cleanly to a specific armature bone while preserving exact world transform."""
    bpy.context.view_layer.update()
    mw = obj.matrix_world.copy()
    pbone = rig.pose.bones[bone_name]
    bone = rig.data.bones[bone_name]
    # Bone parenting attaches to bone TAIL in Blender: rig.matrix_world @ pbone.matrix @ Translate(0, bone.length, 0)
    bone_tail_world = rig.matrix_world @ pbone.matrix @ Matrix.Translation((0.0, bone.length, 0.0))
    obj.parent = rig
    obj.parent_type = 'BONE'
    obj.parent_bone = bone_name
    obj.matrix_parent_inverse = bone_tail_world.inverted()
    obj.matrix_world = mw


def create_cat(name="Milo", collection_name="Cat_Milo", fur_count=75000):
    """Build complete rigged, furred, expressive cat character Milo and return asset handle dict."""
    col = get_or_create_collection(collection_name)

    rig = _build_armature(col)
    mats = _create_cat_materials(rig)
    body = _build_body_mesh(col)
    body.data.materials.clear()  # Clear any empty slot left by Boolean/Remesh so slot 0 IS Milo_Skin_Mat!
    body.data.materials.append(mats["skin"])

    # Automatic Biharmonic Heat Diffusion skinning of seamless organic body to 38-bone armature!
    bpy.ops.object.select_all(action='DESELECT')
    body.select_set(True)
    rig.select_set(True)
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.parent_set(type='ARMATURE_AUTO')

    # Clean weight refinement: ensure jaw weights stay strictly on lower chin/jaw below mouth cleft
    # so opening the mouth to hiss NEVER pulls down the nose or whisker pads!
    vg_jaw = body.vertex_groups.get("jaw")
    vg_head = body.vertex_groups.get("head")
    if vg_jaw and vg_head:
        for v in body.data.vertices:
            co = v.co
            if co.y > 0.250 and co.z > 0.260:
                try:
                    w = vg_jaw.weight(v.index)
                    if w > 0.0:
                        vg_jaw.remove([v.index])
                        vg_head.add([v.index], w, 'ADD')
                except RuntimeError:
                    pass

    # Add subtle Corrective Smooth after Armature for creamy natural shoulder/hip/neck folds
    cs = body.modifiers.new("CorrectiveSmooth", 'CORRECTIVE_SMOOTH')
    cs.factor = 0.55
    cs.iterations = 6
    cs.smooth_type = 'LENGTH_WEIGHTED'

    # Ears + velvety ear fur & cream inner-ear wisps!
    ear_R = _build_ear_mesh("Milo_Ear_R", +1, col)
    ear_L = _build_ear_mesh("Milo_Ear_L", -1, col)
    for e_obj, bname, side in [(ear_R, "ear_R", +1), (ear_L, "ear_L", -1)]:
        e_obj.data.materials.append(mats["skin"])
        e_obj.data.materials.append(mats["ear_inner"])
        _bind_object_to_bone(e_obj, rig, bname)
        _add_ear_fur(e_obj, mats["fur"], col, side)

    # Eyes & Eyelids
    eye_R, cornea_R, lids_R = _build_eye_assembly(+1, col, mats["iris"], mats["cornea"], mats["lid"])
    eye_L, cornea_L, lids_L = _build_eye_assembly(-1, col, mats["iris"], mats["cornea"], mats["lid"])
    _bind_object_to_bone(eye_R, rig, "eye_R")
    _bind_object_to_bone(eye_L, rig, "eye_L")
    _bind_object_to_bone(lids_R["Up"], rig, "lid_R_up")
    _bind_object_to_bone(lids_R["Dn"], rig, "lid_R_dn")
    _bind_object_to_bone(lids_L["Up"], rig, "lid_L_up")
    _bind_object_to_bone(lids_L["Dn"], rig, "lid_L_dn")

    # Nose, ':3' Lip Line, Open-Mouth Hiss Assembly (driven cleanly by jaw_open without ballooning chin!), Whiskers, Paw Beans
    details = _build_facial_details(
        col, mats["nose"], mats["tooth"], mats["tongue"], mats["whisker"], mats["bean"]
    )
    _bind_object_to_bone(details["nose"], rig, "head")
    _bind_object_to_bone(details["lip_line"], rig, "head")
    _bind_object_to_bone(details["whiskers"], rig, "head")

    # Group open-mouth cavity + sharp fangs + pink tongue under a MouthOpen pivot driven smoothly by rig["mouth_open"]!
    rig["mouth_open"] = 0.0
    m_piv = bpy.data.objects.new("Milo_MouthOpen_Pivot", None)
    m_piv.location = (0.0, 0.305, 0.260)
    link_to_collection(m_piv, col)
    _bind_object_to_bone(m_piv, rig, "head")
    for mpart in (details["mouth_cav"], details["upper_fangs"], details["lower_fangs"], details["tongue"]):
        mw = mpart.matrix_world.copy()
        mpart.parent = m_piv
        mpart.matrix_world = mw
    # Scale mouth opening cleanly from invisible (0.001) when closed -> full open fanged hiss (1.0)!
    for ax_i in range(3):
        mdrv = m_piv.driver_add("scale", ax_i).driver
        mdrv.type = 'SCRIPTED'
        mv = mdrv.variables.new()
        mv.name = "m"
        mv.type = 'SINGLE_PROP'
        mv.targets[0].id = rig
        mv.targets[0].data_path = '["mouth_open"]'
        mdrv.expression = "0.001 if m < 0.05 else (0.55 + 0.45 * min(1.0, m))" if ax_i != 2 else "0.001 if m < 0.05 else min(1.2, m * 1.15)"

    _bind_object_to_bone(details["paw_beans"]["FL"], rig, "paw_L")
    _bind_object_to_bone(details["paw_beans"]["FR"], rig, "paw_R")
    _bind_object_to_bone(details["paw_beans"]["HL"], rig, "hind_paw_L")
    _bind_object_to_bone(details["paw_beans"]["HR"], rig, "hind_paw_R")

    # Real Groomed Fur deformed smoothly on body surface!
    fur = _generate_groomed_fur(body, rig, mats["fur"], col, n_curves=fur_count)

    return {
        "rig": rig,
        "body": body,
        "fur": fur,
        "ears": (ear_L, ear_R),
        "eyes": (eye_L, eye_R),
        "lids": (lids_L, lids_R),
        "details": details,
        "materials": mats,
        "collection": col,
    }


def _render_lookdev():
    """Render a 4-panel studio lookdev test of Milo (standing 3/4, face CU, side profile, puffed Halloween hiss!)."""
    from src.common.blender_utils import clear_scene
    clear_scene()
    configure_cycles_metal(width=960, height=540, samples=32, motion_blur=False)

    cat = create_cat(fur_count=75000)
    rig = cat["rig"]

    # Clean warm studio cyclorama + sunlit 3-point lighting
    bpy.ops.mesh.primitive_plane_add(size=8.0, location=(0, 0, 0))
    floor = bpy.context.active_object
    fmat, _, _ = make_principled_material("LookdevFloor", base_color=(0.35, 0.24, 0.15, 1.0), roughness=0.42)
    floor.data.materials.append(fmat)

    # Warm sunlight key + cool sky fill + crisp golden rim light (shows off fur silhouette!)
    world = bpy.data.worlds.new("LookdevWorld")
    bpy.context.scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    bg.inputs["Color"].default_value = (0.14, 0.16, 0.20, 1.0)
    bg.inputs["Strength"].default_value = 0.55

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
        return lo

    add_area("Key",  (1.2, 1.4, 1.3), (0, 0.08, 0.20), 140.0, 0.9, (1.0, 0.90, 0.76))
    add_area("Fill", (-1.4, 0.8, 0.9), (0, 0.08, 0.20), 40.0, 1.4, (0.72, 0.84, 1.0))
    add_area("Rim",  (-0.8, -1.3, 0.85), (0, 0.05, 0.22), 110.0, 0.7, (1.0, 0.82, 0.58))

    cam_d = bpy.data.cameras.new("Cam")
    cam = bpy.data.objects.new("Cam", cam_d)
    bpy.context.scene.collection.objects.link(cam)
    bpy.context.scene.camera = cam

    os.makedirs(LOOKDEV_DIR, exist_ok=True)
    views = [
        ("cat_01_hero34",    (0.68, 0.78, 0.34), (0.0, 0.06, 0.19), 48, 0.42, 0.0, False),
        ("cat_02_face_cu",   (0.08, 0.62, 0.295), (0.0, 0.27, 0.282), 85, 0.30, 0.0, False),
        ("cat_03_side",      (1.05, -0.02, 0.21), (0.0, -0.02, 0.18), 50, 0.45, 0.0, False),
        ("cat_04_hiss_puff", (0.58, 0.68, 0.32), (0.0, 0.04, 0.20), 46, 0.85, 1.0, True),
    ]

    for tag, pos, tgt, lens, pupil, puff, hiss in views:
        # Reset pose
        for pb in rig.pose.bones:
            pb.location = (0, 0, 0)
            pb.rotation_euler = (0, 0, 0)
        rig["pupil_size"] = pupil
        rig["puff_amount"] = puff

        if hiss:
            # Test Halloween arch + airplane ears + puffed bottle-brush tail + open hissing jaw!
            rig.pose.bones["spine_1"].rotation_euler = (math.radians(-24), 0, 0)
            rig.pose.bones["spine_2"].rotation_euler = (math.radians(-22), 0, 0)
            rig.pose.bones["chest"].rotation_euler = (math.radians(26), 0, 0)
            rig.pose.bones["neck_1"].rotation_euler = (math.radians(15), 0, 0)
            rig.pose.bones["head"].rotation_euler = (math.radians(-8), 0, math.radians(-18))
            rig.pose.bones["jaw"].rotation_euler = (math.radians(34), 0, 0)
            rig.pose.bones["ear_L"].rotation_euler = (math.radians(-18), math.radians(-48), math.radians(25))
            rig.pose.bones["ear_R"].rotation_euler = (math.radians(-18), math.radians(48), math.radians(-25))
            rig.pose.bones["tail_1"].rotation_euler = (math.radians(-68), 0, 0)
            rig.pose.bones["tail_2"].rotation_euler = (math.radians(-18), 0, 0)
            rig.pose.bones["tail_4"].rotation_euler = (math.radians(15), 0, 0)
        else:
            # Natural curious head tilt & relaxed S-curve tail
            rig.pose.bones["head"].rotation_euler = (math.radians(-4), math.radians(8), math.radians(-8))
            rig.pose.bones["tail_1"].rotation_euler = (math.radians(-25), 0, 0)
            rig.pose.bones["tail_3"].rotation_euler = (math.radians(-18), 0, 0)
            rig.pose.bones["tail_5"].rotation_euler = (math.radians(20), 0, 0)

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
