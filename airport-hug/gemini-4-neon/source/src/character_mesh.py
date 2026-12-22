"""Sculpted studio-grade BMesh character builders for Arthur and Maya.
Refined anatomical proportions, soulful open eyes with clean sculpted eyelids,
cohesive sculpted hair volumes + flowing accent locks, soft sculpted beard for Arthur,
anatomical 5-finger hands with knuckles & fingernails, and tailored wool coats with
smooth natural shoulders, folded lapels, plush knit scarves, trousers, and leather footwear.
"""
import math
import numpy as np
import bpy
import bmesh
from mathutils import Vector, Matrix


def _set_smooth(mesh):
    mesh.polygons.foreach_set("use_smooth", [True] * len(mesh.polygons))
    mesh.update()


def _create_obj(name, mesh, collection, mat=None):
    obj = bpy.data.objects.new(name, mesh)
    collection.objects.link(obj)
    if mat is not None:
        obj.data.materials.append(mat)
    return obj


def _gauss(x, mu, sig):
    return math.exp(-0.5 * ((x - mu) / (sig + 1e-9)) ** 2)


def _gauss2(x, y, mx, my, sx, sy):
    return math.exp(-0.5 * (((x - mx) / (sx + 1e-9)) ** 2 + ((y - my) / (sy + 1e-9)) ** 2))


def _smoothstep(edge0, edge1, x):
    t = max(0.0, min(1.0, (x - edge0) / (edge1 - edge0 + 1e-8)))
    return t * t * (3.0 - 2.0 * t)


def get_char_specs(role):
    """Exact harmonious studio proportions (meters, Z up, facing +Y)."""
    if role == "arthur":
        return {
            "role": "arthur",
            "height": 1.78,
            "ankle_z": 0.088,
            "knee_z": 0.49,
            "hip_z": 0.94,
            "hip_x": 0.098,
            "waist_z": 1.09,
            "chest_z": 1.32,
            "shoulder_z": 1.435,
            "shoulder_x": 0.205,
            "neck_base_z": 1.475,
            "neck_top_z": 1.545,
            "head_center_z": 1.648,
            "head_rx": 0.089,
            "head_ry": 0.104,
            "head_rz": 0.114,
            "eye_x": 0.0325,
            "eye_y": 0.0855,
            "eye_z_rel": -0.002,
            "eye_r": 0.0138,
            "upper_arm_len": 0.305,
            "forearm_len": 0.265,
            "hand_len": 0.188,
            "arm_dir": Vector((0.64, 0.08, -0.76)).normalized(),
            "torso_rx_hips": 0.175,
            "torso_ry_hips": 0.125,
            "torso_rx_waist": 0.168,
            "torso_ry_waist": 0.122,
            "torso_rx_chest": 0.198,
            "torso_ry_chest": 0.130,
            "coat_hem_z": 0.68,
            "coat_flare": 0.042,
            "coat_thick": 0.018,
            "sleeve_r_top": 0.068,
            "sleeve_r_elbow": 0.056,
            "sleeve_r_cuff": 0.047,
            "jaw_square": 0.95,
            "nose_len": 0.038,
            "nose_proj": 0.021,
            "nose_width": 0.017,
            "lip_full": 0.0056,
            "lip_width": 0.027,
            "foot_len": 0.265,
            "foot_w": 0.096,
            "hand_scale": 1.05,
        }
    else:  # maya
        return {
            "role": "maya",
            "height": 1.64,
            "ankle_z": 0.082,
            "knee_z": 0.45,
            "hip_z": 0.87,
            "hip_x": 0.088,
            "waist_z": 1.01,
            "chest_z": 1.225,
            "shoulder_z": 1.325,
            "shoulder_x": 0.168,
            "neck_base_z": 1.365,
            "neck_top_z": 1.432,
            "head_center_z": 1.525,
            "head_rx": 0.083,
            "head_ry": 0.097,
            "head_rz": 0.105,
            "eye_x": 0.0305,
            "eye_y": 0.0805,
            "eye_z_rel": -0.004,
            "eye_r": 0.0138,
            "upper_arm_len": 0.275,
            "forearm_len": 0.242,
            "hand_len": 0.168,
            "arm_dir": Vector((0.64, 0.08, -0.76)).normalized(),
            "torso_rx_hips": 0.162,
            "torso_ry_hips": 0.114,
            "torso_rx_waist": 0.136,
            "torso_ry_waist": 0.102,
            "torso_rx_chest": 0.166,
            "torso_ry_chest": 0.114,
            "coat_hem_z": 0.66,
            "coat_flare": 0.064,
            "coat_thick": 0.026,
            "sleeve_r_top": 0.056,
            "sleeve_r_elbow": 0.047,
            "sleeve_r_cuff": 0.041,
            "jaw_square": 0.25,
            "nose_len": 0.031,
            "nose_proj": 0.0165,
            "nose_width": 0.0138,
            "lip_full": 0.0068,
            "lip_width": 0.0245,
            "foot_len": 0.235,
            "foot_w": 0.084,
            "hand_scale": 0.90,
        }


def build_head_and_neck(spec, col, mat_skin):
    """Build sculpted anatomical head with recessed orbital sockets, crisp nose & lips, blush, and expression shape keys."""
    rx, ry, rz = spec["head_rx"], spec["head_ry"], spec["head_rz"]
    cz = spec["head_center_z"]
    is_arthur = spec["role"] == "arthur"

    n_lon = 80
    n_lat = 58
    bm = bmesh.new()

    ex = spec["eye_x"]
    ey = spec["eye_y"]
    ez = spec["eye_z_rel"]
    er = spec["eye_r"]
    mouth_z = ez - spec["nose_len"] - 0.022

    verts_grid = []
    v_colors = []

    for j in range(n_lat):
        t = j / (n_lat - 1)
        phi = -0.47 * math.pi + t * 0.96 * math.pi
        sin_p = math.sin(phi)
        cos_p = math.cos(phi)
        row = []
        for i in range(n_lon):
            th = 2.0 * math.pi * i / n_lon
            cos_t = math.cos(th)
            sin_t = math.sin(th)  # +1 front face (+Y), -1 back (-Y)

            # Harmonious cranial & jaw oval silhouette
            jaw_taper = 1.0
            if sin_p < 0.0:
                t_low = -sin_p
                jaw_w = 0.72 + 0.10 * spec["jaw_square"]
                jaw_taper = 1.0 - (1.0 - jaw_w) * (t_low ** 1.45)
                if sin_t > 0.0:
                    jaw_taper += 0.05 * sin_t * _gauss(sin_p, -0.45, 0.24)
            else:
                # Subtle temple sculpt + natural rounded crown
                temple = _gauss(sin_p, 0.22, 0.18) * _gauss(sin_t, 0.38, 0.35)
                jaw_taper = 1.0 + 0.025 * math.sin(phi * 2.0) - 0.045 * temple

            x = rx * cos_p * cos_t * jaw_taper
            y = ry * cos_p * sin_t
            z = rz * sin_p

            # Occipital back-of-skull fullness
            if sin_t < -0.2:
                y -= 0.011 * (-sin_t - 0.2) * _gauss(sin_p, 0.10, 0.44)

            if sin_t > 0.25:
                front_w = _smoothstep(0.25, 0.80, sin_t)

                # Soft chin contour
                chin_z = -0.088 * (rz / 0.110)
                chin = _gauss2(x, z, 0.0, chin_z, 0.023, 0.016)
                y += front_w * (0.008 + 0.003 * spec["jaw_square"]) * chin
                z -= front_w * 0.006 * chin

                # Soft warm cheekbones
                cheek = _gauss2(abs(x), z, ex * 1.42, ez - 0.026, 0.026, 0.021)
                y += front_w * (0.0085 if not is_arthur else 0.0065) * cheek
                x += math.copysign(1.0, x) * front_w * 0.0045 * cheek

                # Soft lower cheek fullness (gives Maya a warm youthful Pixar appeal!)
                cheek_low = _gauss2(abs(x), z, ex * 1.12, ez - 0.048, 0.026, 0.022)
                y += front_w * (0.0065 if not is_arthur else 0.0025) * cheek_low

                # Gentle brow bone
                brow_ridge = _gauss2(abs(x), z, ex * 0.95, ez + 0.024, 0.024, 0.009)
                y += front_w * (0.0065 if is_arthur else 0.0038) * brow_ridge

                # DEEP CLEAN EYE ORBITS: push face mesh smoothly BEHIND the front of each eyeball!
                for sx in (-1.0, 1.0):
                    d_eye = math.sqrt(((x - sx * ex) / (er * 1.32)) ** 2 + ((z - ez) / (er * 1.02)) ** 2)
                    if d_eye < 1.85:
                        # Deep smooth cavity inside eye opening so eyeball + eyelids sit 100% cleanly proud!
                        recess = math.exp(-0.5 * (d_eye / 0.72) ** 2.4)
                        target_y = ey - er * 0.22
                        if y > target_y:
                            y = y * (1.0 - recess * front_w) + target_y * (recess * front_w)

                # Sculpted delicate nose (clean bridge -> soft tip -> subtle wings & nostrils)
                nose_z_top = ez + 0.006
                nose_z_tip = ez - spec["nose_len"]
                if nose_z_tip - 0.018 < z < nose_z_top + 0.015:
                    t_n = (nose_z_top - z) / (spec["nose_len"] + 1e-6)
                    if -0.15 < t_n < 1.25:
                        dorsum_env = _smoothstep(-0.15, 0.16, t_n) * (1.0 - _smoothstep(0.90, 1.20, t_n))
                        bridge_w = 0.0062 + 0.0035 * max(0.0, min(1.0, t_n))
                        ridge = math.exp(-0.5 * (x / bridge_w) ** 2)
                        proj = spec["nose_proj"] * (0.30 + 0.70 * max(0.0, min(1.0, t_n))) * dorsum_env * ridge
                        tip = _gauss2(x, z, 0.0, nose_z_tip + 0.002, 0.0080, 0.0072)
                        proj += spec["nose_proj"] * 0.26 * tip
                        wing = _gauss2(abs(x), z, spec["nose_width"] * 0.62, nose_z_tip - 0.001, 0.0052, 0.0046)
                        proj += spec["nose_proj"] * 0.26 * wing
                        nostril = _gauss2(abs(x), z, spec["nose_width"] * 0.42, nose_z_tip - 0.0055, 0.0028, 0.0022)
                        proj -= 0.0060 * nostril
                        y += front_w * proj

                # Philtrum
                philtrum = _gauss2(x, z, 0.0, mouth_z + 0.012, 0.0038, 0.0065)
                y -= front_w * 0.0022 * philtrum

                # Crisp warm sculpted lips
                mw = spec["lip_width"]
                lf = spec["lip_full"]
                if abs(x) < mw * 1.45 and abs(z - mouth_z) < 0.022:
                    arch_z = -0.0026 * (x / mw) ** 2
                    zm = z - (mouth_z + arch_z)
                    cupid = 1.0 - 0.22 * math.exp(-0.5 * (x / 0.0042) ** 2)
                    ulip = _gauss(zm, 0.0042 * cupid, 0.0032) * math.exp(-0.5 * (abs(x) / (mw * 0.72)) ** 2.4)
                    llip = _gauss(zm, -0.0048, 0.0038) * math.exp(-0.5 * (abs(x) / (mw * 0.60)) ** 2.2)
                    seam = _gauss(zm, -0.0003, 0.0014) * math.exp(-0.5 * (abs(x) / (mw * 0.90)) ** 2.6)
                    corner = _gauss2(abs(x), zm, mw * 0.96, 0.0, 0.0048, 0.0042)
                    mento = _gauss2(x, zm, 0.0, -0.013, 0.014, 0.0042)
                    y += front_w * (lf * ulip + lf * 1.15 * llip - 0.0062 * seam - 0.0028 * corner - 0.0034 * mento)

                # Gentle warm nasolabial fold on Arthur
                if is_arthur:
                    nl_x = spec["nose_width"] * 1.05 + max(0.0, (nose_z_tip - z)) * 0.45
                    if mouth_z - 0.010 < z < nose_z_tip + 0.005:
                        nl = _gauss(abs(x), nl_x, 0.0045)
                        y -= front_w * 0.0018 * nl

            # Smooth cylindrical neck transition on bottom 9 rings
            if j < 9:
                t_nk = 1.0 - j / 8.0
                neck_r = 0.056 if is_arthur else 0.045
                nx_t = neck_r * cos_t
                ny_t = -0.016 + neck_r * 1.02 * sin_t
                nz_t = (spec["neck_base_z"] - cz) - 0.052 * t_nk
                blend = _smoothstep(0.0, 1.0, t_nk)
                if sin_t > 0.25:
                    blend = _smoothstep(0.30, 1.0, t_nk)
                x = x * (1.0 - blend) + nx_t * blend
                y = y * (1.0 - blend) + ny_t * blend
                z = z * (1.0 - blend) + nz_t * blend

            v = bm.verts.new((x, y, cz + z))
            row.append(v)

            # Anatomical vertex color: cheek blush, natural rosy lips, warm socket/nostril/mouth AO
            c = [1.0, 1.0, 1.0]
            if sin_t > 0.30:
                fw = _smoothstep(0.30, 0.82, sin_t)
                blush = _gauss2(abs(x), z, ex * 1.38, ez - 0.028, 0.026, 0.019) * fw
                b_amt = 0.16 if not is_arthur else 0.11
                c[0] = min(1.04, c[0] + b_amt * 0.25 * blush)
                c[1] -= b_amt * 0.72 * blush
                c[2] -= b_amt * 0.80 * blush

                ntip = _gauss2(x, z, 0.0, ez - spec["nose_len"], 0.012, 0.010) * fw
                c[1] -= 0.06 * ntip
                c[2] -= 0.08 * ntip

                lip_mask = _gauss2(x, z, 0.0, mouth_z, spec["lip_width"] * 0.80, 0.0086) * fw
                if not is_arthur:
                    c[0] = c[0] * (1 - 0.12 * lip_mask) + 0.88 * (0.12 * lip_mask)
                    c[1] -= 0.64 * lip_mask
                    c[2] -= 0.60 * lip_mask
                else:
                    c[1] -= 0.28 * lip_mask
                    c[2] -= 0.28 * lip_mask

                seam_ao = _gauss2(x, z, 0.0, mouth_z - 0.0003, spec["lip_width"] * 0.94, 0.0020) * fw
                nos_ao = _gauss2(abs(x), z, spec["nose_width"] * 0.42, ez - spec["nose_len"] - 0.0055, 0.0034, 0.0028) * fw
                orb_ao = _gauss2(abs(x), z, ex, ez, er * 1.15, er * 0.85) * fw
                ao_dark = min(0.75, 0.68 * seam_ao + 0.55 * nos_ao + 0.22 * orb_ao)
                c = [ch * (1.0 - ao_dark) for ch in c]
            v_colors.append(c)
        verts_grid.append(row)

    for j in range(n_lat - 1):
        for i in range(n_lon):
            i2 = (i + 1) % n_lon
            bm.faces.new((verts_grid[j][i], verts_grid[j][i2], verts_grid[j + 1][i2], verts_grid[j + 1][i]))

    top_v = bm.verts.new((0.0, 0.0, cz + rz * 1.004))
    v_colors.append([1.0, 1.0, 1.0])
    for i in range(n_lon):
        i2 = (i + 1) % n_lon
        bm.faces.new((verts_grid[-1][i], verts_grid[-1][i2], top_v))

    uv_layer = bm.loops.layers.uv.new("UVMap")
    col_layer = bm.loops.layers.color.new("Col")
    bm.verts.ensure_lookup_table()
    for f in bm.faces:
        for lp in f.loops:
            v = lp.vert
            lx, ly, lz = v.co.x, v.co.y, v.co.z - cz
            u = 0.5 + math.atan2(lx, ly) / (2.0 * math.pi)
            vv = 0.5 + lz / (2.4 * rz)
            lp[uv_layer].uv = (u, vv)
            vc = v_colors[v.index] if v.index < len(v_colors) else [1.0, 1.0, 1.0]
            lp[col_layer] = (vc[0], vc[1], vc[2], 1.0)

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new(f"{spec['role']}_HeadMesh")
    bm.to_mesh(mesh)
    bm.free()
    _set_smooth(mesh)
    obj = _create_obj(f"{spec['role'].title()}_Head", mesh, col, mat_skin)

    # Expression shape keys (explicitly from_mix=False & value=0.0 for Blender 5.2!)
    obj.shape_key_add(name="Basis", from_mix=False)
    mw = spec["lip_width"]

    def add_sk(sk_name, deform_fn):
        sk = obj.shape_key_add(name=sk_name, from_mix=False)
        sk.value = 0.0
        for v_i, v in enumerate(mesh.vertices):
            co = v.co
            dx, dy, dz = deform_fn(co.x, co.y, co.z - cz)
            sk.data[v_i].co = Vector((co.x + dx, co.y + dy, co.z + dz))
        return sk

    def _smile(x, y, z, strength=1.0):
        if y < 0.025:
            return (0.0, 0.0, 0.0)
        fw = _smoothstep(0.025, 0.068, y)
        mc = _gauss2(abs(x), z, mw * 0.92, mouth_z, 0.016, 0.013) * fw
        dx = math.copysign(0.0038 * strength, x) * mc
        dy = -0.0046 * strength * mc
        dz = 0.0068 * strength * mc
        chk = _gauss2(abs(x), z, ex * 1.32, ez - 0.028, 0.024, 0.018) * fw
        dy += 0.0032 * strength * chk
        dz += 0.0042 * strength * chk
        return (dx, dy, dz)

    add_sk("smile_warm", lambda x, y, z: _smile(x, y, z, 0.85))
    add_sk("smile_big", lambda x, y, z: _smile(x, y, z, 1.50))

    def _mouth_part(x, y, z):
        if y < 0.03:
            return (0.0, 0.0, 0.0)
        fw = _smoothstep(0.03, 0.07, y)
        ll = _gauss2(x, z, 0.0, mouth_z - 0.005, mw * 0.82, 0.009) * fw
        ul = _gauss2(x, z, 0.0, mouth_z + 0.005, mw * 0.72, 0.007) * fw
        jaw = _gauss2(x, z, 0.0, mouth_z - 0.024, 0.032, 0.024) * fw
        return (0.0, -0.002 * ll, -0.0052 * ll - 0.0038 * jaw + 0.0016 * ul)

    add_sk("mouth_part", _mouth_part)

    def _brow_furrow(x, y, z):
        if y < 0.03:
            return (0.0, 0.0, 0.0)
        fw = _smoothstep(0.03, 0.07, y)
        in_b = _gauss2(abs(x), z, ex * 0.52, ez + 0.022, 0.017, 0.010) * fw
        return (-math.copysign(0.0028, x) * in_b, 0.0012 * in_b, -0.0038 * in_b)

    add_sk("brow_furrow", _brow_furrow)

    def _brow_up_inner(x, y, z):
        if y < 0.03:
            return (0.0, 0.0, 0.0)
        fw = _smoothstep(0.03, 0.07, y)
        in_b = _gauss2(abs(x), z, ex * 0.48, ez + 0.023, 0.016, 0.010) * fw
        return (-math.copysign(0.0012, x) * in_b, 0.0005 * in_b, 0.0046 * in_b)

    add_sk("brow_up_inner", _brow_up_inner)

    def _brow_surprise(x, y, z):
        if y < 0.03:
            return (0.0, 0.0, 0.0)
        fw = _smoothstep(0.03, 0.07, y)
        b = _gauss2(abs(x), z, ex * 0.95, ez + 0.024, 0.023, 0.011) * fw
        return (0.0, 0.001 * b, 0.0055 * b)

    add_sk("brow_surprise", _brow_surprise)

    def _eye_squeeze(x, y, z):
        if y < 0.03:
            return (0.0, 0.0, 0.0)
        fw = _smoothstep(0.03, 0.07, y)
        lo = _gauss2(abs(x), z, ex, ez - 0.015, 0.018, 0.011) * fw
        hi = _gauss2(abs(x), z, ex, ez + 0.018, 0.018, 0.010) * fw
        return (0.0, 0.0015 * lo, 0.0038 * lo - 0.0028 * hi)

    add_sk("eye_squeeze_shut", _eye_squeeze)

    def _cheek_press(x, y, z, side=1.0):
        chk = _gauss2(x, z, side * ex * 1.48, ez - 0.030, 0.030, 0.028) * _smoothstep(0.0, 0.065, y)
        rim = _gauss2(x, z, side * ex * 1.18, ez - 0.013, 0.022, 0.012) * _smoothstep(0.01, 0.07, y)
        return (-side * 0.0075 * chk, -0.0055 * chk, 0.0040 * rim)

    add_sk("cheek_press_R", lambda x, y, z: _cheek_press(x, y, z, 1.0))
    add_sk("cheek_press_L", lambda x, y, z: _cheek_press(x, y, z, -1.0))

    sub = obj.modifiers.new("Subsurf", "SUBSURF")
    sub.levels = 1
    sub.render_levels = 2
    return obj


def build_eyes_and_lids(spec, col, mat_eye, mat_skin, mat_lash, mat_brow):
    """Build luminous wide-open eyeballs, crisp hugging upper/lower eyelids + dark lash line, and expressive 3D eyebrows."""
    cz = spec["head_center_z"]
    ex = spec["eye_x"]
    ey = spec["eye_y"]
    ez = cz + spec["eye_z_rel"]
    er = spec["eye_r"]
    is_arthur = spec["role"] == "arthur"

    eye_objs = []
    for side_name, sx in (("L", -1.0), ("R", 1.0)):
        bm = bmesh.new()
        bmesh.ops.create_uvsphere(bm, u_segments=36, v_segments=24, radius=er)
        bmesh.ops.rotate(bm, cent=(0, 0, 0), matrix=Matrix.Rotation(math.radians(-90), 3, 'X'), verts=bm.verts)
        uv_layer = bm.loops.layers.uv.new("UVMap")
        for f in bm.faces:
            for lp in f.loops:
                co = lp.vert.co
                if co.y >= -0.001:
                    # Rich soulful iris size (~58% of visible front eyeball width so upper lid naturally grazes top edge!)
                    u = 0.5 + (co.x / er) * 0.37
                    v = 0.5 + (co.z / er) * 0.37
                else:
                    u, v = 0.04, 0.04
                lp[uv_layer].uv = (max(0.0, min(1.0, u)), max(0.0, min(1.0, v)))

        mesh = bpy.data.meshes.new(f"{spec['role']}_Eye_{side_name}")
        bm.to_mesh(mesh)
        bm.free()
        _set_smooth(mesh)
        eobj = _create_obj(f"{spec['role'].title()}_Eye_{side_name}", mesh, col, mat_eye)
        eobj.location = (sx * ex, ey, ez)
        eye_objs.append(eobj)

    # Clean, sculpted almond eyelids wrapping smoothly around each eyeball with wide clear eye opening!
    # Parameterization: for each eye center (cx, ey, ez), azimuth alpha in [-64°, +64°] (left-to-right across eye),
    # elevation beta from lid margin edge outward into socket!
    bm = bmesh.new()
    uv_layer = bm.loops.layers.uv.new("UVMap")
    col_layer = bm.loops.layers.color.new("Col")
    lid_r = er * 1.12
    lid_meta = []

    for sx in (-1.0, 1.0):
        cx = sx * ex
        for is_upper in (True, False):
            nu, nv = 24, 9
            grid = []
            for j in range(nv):
                vt = j / (nv - 1)  # 0 at lid margin, 1 at socket crease
                row = []
                for i in range(nu):
                    ut = i / (nu - 1)  # 0 inner canthus -> 1 outer canthus
                    # Azimuth from inner corner (-58°*sx) to outer corner (+64°*sx)
                    alpha = math.radians(-56.0 + 118.0 * ut) * sx
                    almond = math.sin(math.pi * ut) ** 0.72
                    if is_upper:
                        # Natural relaxed upper lid gracefully grazing the top ~15% of the iris!
                        open_beta = math.radians(2.0 + (26.5 if not is_arthur else 21.5) * almond)
                        outer_beta = math.radians(78.0)
                        beta = open_beta + vt * (outer_beta - open_beta)
                    else:
                        open_beta = math.radians(-2.0 - 24.0 * almond)
                        outer_beta = math.radians(-68.0)
                        beta = open_beta + vt * (outer_beta - open_beta)

                    # Lid rim lip is slightly thicker, then tucks back cleanly into orbital socket
                    r_here = lid_r + 0.0020 * (1.0 - 0.65 * vt)
                    lx = r_here * math.cos(beta) * math.sin(alpha)
                    ly = r_here * math.cos(beta) * math.cos(alpha)
                    lz = r_here * math.sin(beta)
                    # Tuck outer socket edge smoothly inward toward skull so zero floating lip!
                    ly -= 0.0045 * (vt ** 1.6)
                    v = bm.verts.new((cx + lx, ey + ly, ez + lz))
                    row.append(v)
                    lid_meta.append((sx, is_upper, ut, vt, cx, alpha, beta, almond, r_here))
                grid.append(row)
            for j in range(nv - 1):
                for i in range(nu - 1):
                    v00, v10, v11, v01 = grid[j][i], grid[j][i + 1], grid[j + 1][i + 1], grid[j + 1][i]
                    bm.faces.new((v00, v10, v11, v01))

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces:
        for lp in f.loops:
            lp[uv_layer].uv = (0.5, 0.5)
            lp[col_layer] = (0.95, 0.87, 0.84, 1.0)
    lid_mesh = bpy.data.meshes.new(f"{spec['role']}_EyelidsMesh")
    bm.to_mesh(lid_mesh)
    bm.free()
    _set_smooth(lid_mesh)
    lid_obj = _create_obj(f"{spec['role'].title()}_Eyelids", lid_mesh, col, mat_skin)

    # Eyelid Shape Keys using exact stored (alpha, beta) — explicitly zero-initialized!
    lid_obj.shape_key_add(name="Basis", from_mix=False)

    def add_lid_sk(sk_name, side_filter, upper_drop_deg, lower_lift_deg):
        sk = lid_obj.shape_key_add(name=sk_name, from_mix=False)
        sk.value = 0.0
        for idx, v in enumerate(lid_mesh.vertices):
            sx, is_upper, ut, vt, cx, alpha, beta, almond, r_here = lid_meta[idx]
            if side_filter != 0 and sx != side_filter:
                sk.data[idx].co = v.co.copy()
                continue
            falloff = ((1.0 - vt) ** 1.1) * (0.20 + 0.80 * almond)
            if is_upper:
                nbeta = beta - math.radians(upper_drop_deg) * falloff
            else:
                nbeta = beta + math.radians(lower_lift_deg) * falloff
            lx = r_here * math.cos(nbeta) * math.sin(alpha)
            ly = r_here * math.cos(nbeta) * math.cos(alpha) - 0.0045 * (vt ** 1.6)
            lz = r_here * math.sin(nbeta)
            sk.data[idx].co = Vector((cx + lx, ey + ly, ez + lz))
        return sk

    add_lid_sk("blink_L", -1.0, upper_drop_deg=56.0, lower_lift_deg=12.0)
    add_lid_sk("blink_R",  1.0, upper_drop_deg=56.0, lower_lift_deg=12.0)
    add_lid_sk("squint_happy", 0, upper_drop_deg=9.0, lower_lift_deg=16.0)
    add_lid_sk("eye_squeeze_shut", 0, upper_drop_deg=60.0, lower_lift_deg=26.0)

    solid_l = lid_obj.modifiers.new("Solidify", "SOLIDIFY")
    solid_l.thickness = 0.0022
    solid_l.offset = -1.0
    sub_l = lid_obj.modifiers.new("Subsurf", "SUBSURF")
    sub_l.levels = 1
    sub_l.render_levels = 1

    # Crisp dark upper eyelash line hugging the exact upper lid margin!
    bm_la = bmesh.new()
    lash_meta = []
    for sx in (-1.0, 1.0):
        cx = sx * ex
        nu = 20
        pts_in, pts_out = [], []
        for i in range(nu):
            ut = i / (nu - 1)
            alpha = math.radians(-50.0 + 108.0 * ut) * sx
            almond = math.sin(math.pi * ut) ** 0.72
            beta = math.radians(2.0 + (26.5 if not is_arthur else 21.5) * almond)
            r0 = lid_r + 0.0014
            r1 = r0 + (0.0038 if not is_arthur else 0.0018) * (0.25 + 0.75 * almond) * (0.7 + 0.4 * ut)
            v0 = bm_la.verts.new((cx + r0 * math.cos(beta) * math.sin(alpha),
                                  ey + r0 * math.cos(beta) * math.cos(alpha),
                                  ez + r0 * math.sin(beta)))
            v1 = bm_la.verts.new((cx + r1 * math.cos(beta + 0.10) * math.sin(alpha),
                                  ey + r1 * math.cos(beta + 0.10) * math.cos(alpha),
                                  ez + r1 * math.sin(beta + 0.10)))
            pts_in.append(v0)
            pts_out.append(v1)
            lash_meta.append((sx, cx, alpha, beta, almond, r0, 0.0))
            lash_meta.append((sx, cx, alpha, beta + 0.10, almond, r1, 1.0))
        for i in range(nu - 1):
            bm_la.faces.new((pts_in[i], pts_in[i + 1], pts_out[i + 1], pts_out[i]))
    bmesh.ops.recalc_face_normals(bm_la, faces=bm_la.faces)
    lash_mesh = bpy.data.meshes.new(f"{spec['role']}_LashesMesh")
    bm_la.to_mesh(lash_mesh)
    bm_la.free()
    _set_smooth(lash_mesh)
    lash_obj = _create_obj(f"{spec['role'].title()}_Lashes", lash_mesh, col, mat_lash)
    lash_obj.shape_key_add(name="Basis", from_mix=False)
    for sk_n, sf, drop_deg in [("blink_L", -1.0, 56.0), ("blink_R", 1.0, 56.0),
                               ("squint_happy", 0, 9.0), ("eye_squeeze_shut", 0, 60.0)]:
        sk = lash_obj.shape_key_add(name=sk_n, from_mix=False)
        sk.value = 0.0
        for idx, v in enumerate(lash_mesh.vertices):
            sx, cx, alpha, beta, almond, r_h, _ = lash_meta[idx]
            if sf != 0 and sx != sf:
                sk.data[idx].co = v.co.copy()
                continue
            nbeta = beta - math.radians(drop_deg) * (0.20 + 0.80 * almond)
            sk.data[idx].co = Vector((cx + r_h * math.cos(nbeta) * math.sin(alpha),
                                      ey + r_h * math.cos(nbeta) * math.cos(alpha),
                                      ez + r_h * math.sin(nbeta)))

    # Expressive 3D Eyebrows sitting clearly proud along the brow bone!
    bm_b = bmesh.new()
    brow_meta = []
    for sx in (-1.0, 1.0):
        nu = 16
        ring_verts = []
        for i in range(nu):
            t = i / (nu - 1)  # 0 inner -> 1 outer tail
            bx = sx * (ex * 0.40 + t * ex * 1.18)
            arch = math.sin(math.pi * (t ** 0.80)) * (0.0062 if not is_arthur else 0.0038)
            bz = ez + er * 1.58 + arch - 0.0025 * t
            # Place clearly OUTSIDE the forehead surface along curved skull arc!
            by = spec["head_ry"] * math.sqrt(max(0.1, 1.0 - (bx / (spec["head_rx"] * 1.05)) ** 2 - ((bz - cz) / spec["head_rz"]) ** 2)) + 0.0045
            rad_z = (0.0046 if is_arthur else 0.0031) * (0.35 + 0.82 * math.sin(math.pi * (0.12 + 0.82 * t)))
            rad_y = rad_z * 0.72
            ring = []
            for k in range(8):
                a = 2.0 * math.pi * k / 8
                v = bm_b.verts.new((bx, by + rad_y * math.cos(a), bz + rad_z * math.sin(a)))
                ring.append(v)
                brow_meta.append((sx, t))
            ring_verts.append(ring)
        for i in range(nu - 1):
            for k in range(8):
                k2 = (k + 1) % 8
                bm_b.faces.new((ring_verts[i][k], ring_verts[i][k2], ring_verts[i + 1][k2], ring_verts[i + 1][k]))
        bm_b.faces.new(ring_verts[0][::-1])
        bm_b.faces.new(ring_verts[-1])

    bmesh.ops.recalc_face_normals(bm_b, faces=bm_b.faces)
    uv_b = bm_b.loops.layers.uv.new("UVMap")
    for f in bm_b.faces:
        for lp in f.loops:
            lp[uv_b].uv = (0.5, 0.5)
    brow_mesh = bpy.data.meshes.new(f"{spec['role']}_BrowsMesh")
    bm_b.to_mesh(brow_mesh)
    bm_b.free()
    _set_smooth(brow_mesh)
    brow_obj = _create_obj(f"{spec['role'].title()}_Brows", brow_mesh, col, mat_brow)
    brow_obj.shape_key_add(name="Basis", from_mix=False)
    for sk_n, fn in [
        ("brow_furrow", lambda sx, t: (-sx * 0.0045 * (1 - t), 0.001, -0.0052 * (1 - 0.65 * t))),
        ("brow_up_inner", lambda sx, t: (-sx * 0.0018 * (1 - t), 0.0, 0.0068 * ((1 - t) ** 1.25) - 0.0018 * (t ** 1.5))),
        ("brow_surprise", lambda sx, t: (0.0, 0.0005, 0.0072 * (0.65 + 0.35 * math.sin(math.pi * t)))),
        ("eye_squeeze_shut", lambda sx, t: (-sx * 0.002 * (1 - t), 0.0, -0.0042 * (0.5 + 0.5 * (1 - t)))),
    ]:
        sk = brow_obj.shape_key_add(name=sk_n, from_mix=False)
        sk.value = 0.0
        for idx, v in enumerate(brow_mesh.vertices):
            sx, t = brow_meta[idx]
            dx, dy, dz = fn(sx, t)
            sk.data[idx].co = v.co + Vector((dx, dy, dz))

    return eye_objs, lid_obj, lash_obj, brow_obj


def build_ears(spec, col, mat_skin):
    """Sculpted anatomical ears."""
    cz = spec["head_center_z"]
    rx = spec["head_rx"]
    bm = bmesh.new()
    uv_l = bm.loops.layers.uv.new("UVMap")
    col_l = bm.loops.layers.color.new("Col")

    for sx in (-1.0, 1.0):
        nu, nv = 16, 10
        grid = []
        for j in range(nv):
            vt = j / (nv - 1)
            row = []
            for i in range(nu):
                ang = 2.0 * math.pi * i / nu
                rz_e = 0.028 if spec["role"] == "arthur" else 0.023
                ry_e = 0.016 if spec["role"] == "arthur" else 0.0135
                lobe = 0.72 if math.sin(ang) < 0 else 1.0
                r_fac = 0.25 + 0.75 * vt
                ey_loc = -0.012 + ry_e * lobe * r_fac * math.cos(ang)
                ez_loc = -0.008 + rz_e * r_fac * math.sin(ang)
                flare = 0.014 * (vt ** 0.7) * (0.55 - 0.45 * math.cos(ang))
                if j >= nv - 2:
                    flare -= 0.003 * (j - (nv - 3))
                ex_loc = sx * (rx * 0.94 + flare)
                row.append(bm.verts.new((ex_loc, ey_loc, cz + ez_loc)))
            grid.append(row)
        for j in range(nv - 1):
            for i in range(nu):
                i2 = (i + 1) % nu
                if sx > 0:
                    bm.faces.new((grid[j][i], grid[j][i2], grid[j + 1][i2], grid[j + 1][i]))
                else:
                    bm.faces.new((grid[j][i], grid[j + 1][i], grid[j + 1][i2], grid[j][i2]))

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces:
        for lp in f.loops:
            lp[uv_l].uv = (0.5, 0.5)
            lp[col_l] = (0.96, 0.87, 0.83, 1.0)
    mesh = bpy.data.meshes.new(f"{spec['role']}_EarsMesh")
    bm.to_mesh(mesh)
    bm.free()
    _set_smooth(mesh)
    obj = _create_obj(f"{spec['role'].title()}_Ears", mesh, col, mat_skin)
    s = obj.modifiers.new("Solidify", "SOLIDIFY")
    s.thickness = 0.0045
    return obj


def _add_tapered_lock(bm, uv_layer, pts, widths, thicks):
    """Smooth closed tapered 3D sculpted hair lock (pinched cleanly at root & tip so zero blocky caps!)."""
    n_seg = len(pts)
    n_ring = 8
    rings = []
    for i in range(n_seg):
        p = pts[i]
        if i == 0:
            tang = (pts[1] - pts[0]).normalized()
        elif i == n_seg - 1:
            tang = (pts[-1] - pts[-2]).normalized()
        else:
            tang = (pts[i + 1] - pts[i - 1]).normalized()
        ref = Vector((p.x, p.y, 0.0))
        if ref.length < 1e-4:
            ref = Vector((0.0, 1.0, 0.0))
        out_n = (ref - tang * ref.dot(tang))
        if out_n.length < 1e-4:
            out_n = Vector((0.0, 0.0, 1.0))
        out_n.normalize()
        side = tang.cross(out_n).normalized()
        out_n = side.cross(tang).normalized()

        # Smooth taper at both root (i=0) and tip (i=n_seg-1)!
        w = widths[i]
        th = thicks[i]
        ring = []
        for k in range(n_ring):
            a = 2.0 * math.pi * k / n_ring
            off = side * (w * math.cos(a)) + out_n * (th * math.sin(a))
            ring.append(bm.verts.new(p + off))
        rings.append(ring)

    for i in range(n_seg - 1):
        v0, v1 = i / (n_seg - 1), (i + 1) / (n_seg - 1)
        for k in range(n_ring):
            k2 = (k + 1) % n_ring
            f = bm.faces.new((rings[i][k], rings[i][k2], rings[i + 1][k2], rings[i + 1][k]))
            u0, u1 = k / n_ring, (k + 1) / n_ring
            for lp, uv in zip(f.loops, [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]):
                lp[uv_layer].uv = uv
    # Close root and tip seamlessly to single pole vertices
    r_pole = bm.verts.new(pts[0])
    t_pole = bm.verts.new(pts[-1])
    for k in range(n_ring):
        k2 = (k + 1) % n_ring
        f0 = bm.faces.new((rings[0][k2], rings[0][k], r_pole))
        f1 = bm.faces.new((rings[-1][k], rings[-1][k2], t_pole))
        for lp in f0.loops:
            lp[uv_layer].uv = (k / n_ring, 0.0)
        for lp in f1.loops:
            lp[uv_layer].uv = (k / n_ring, 1.0)


def build_hair(spec, col, mat_hair):
    """Pixar-inspired cohesive sculpted hair volume + graceful curved layered locks (+ Arthur's sculpted soft beard)."""
    cz = spec["head_center_z"]
    rx, ry, rz = spec["head_rx"], spec["head_ry"], spec["head_rz"]
    is_arthur = spec["role"] == "arthur"
    rng = np.random.default_rng(77 if is_arthur else 88)

    bm = bmesh.new()
    uv_layer = bm.loops.layers.uv.new("UVMap")

    if is_arthur:
        # ARTHUR: Cohesive, softly swept-back sculpted silver hair volume (natural hairline, soft side-part waves, thick & smooth!)
        nu, nv = 52, 28
        grid = []
        for j in range(nv):
            vt = j / (nv - 1)  # 0 bottom hairline -> 1 crown apex
            row = []
            for i in range(nu):
                u = i / nu
                th = 2.0 * math.pi * u  # 0=+X, pi/2=+Y(front), -pi/2=-Y(back)
                cos_t = math.cos(th)
                sin_t = math.sin(th)

                # Natural receding-gentle mature hairline curve (clean forehead, sideburns above ears, tapered nape!)
                if sin_t > 0.0:
                    # Warm mature forehead hairline (balanced natural proportions, slightly softened at temples)
                    temple_dip = 0.06 * _gauss(abs(cos_t), 0.58, 0.22)
                    phi_bot = 0.44 + 0.14 * _smoothstep(0.0, 0.85, sin_t) + temple_dip
                else:
                    phi_bot = 0.44 - 0.84 * _smoothstep(0.0, -0.78, sin_t)
                phi = phi_bot + vt * (0.495 * math.pi - phi_bot)

                # Plush sculpted hair thickness (tapers smoothly to 0 right at hairline edge so ZERO helmet ledge!)
                edge_soft = _smoothstep(0.0, 0.18, vt)
                # Slightly fuller swept-back wave across top-front & crown
                pomp = 0.014 * _gauss(sin_t, 0.45, 0.55) * math.sin(math.pi * vt)
                # Subtle organic hair wave grooves flowing front-to-back!
                wave = 0.0042 * math.sin(10.0 * cos_t + 3.0 * sin_t) * edge_soft * (1.0 - 0.5 * vt)
                # Side-part gentle valley at x ~ -0.032 (cos_t ~ -0.45)
                part_dip = 0.0075 * _gauss(cos_t, -0.42, 0.14) * _smoothstep(0.25, 0.75, vt) * (1.0 - _smoothstep(0.85, 1.0, vt))

                thick = (0.001 + (0.0155 + pomp) * edge_soft) + wave - part_dip
                r_x = rx + thick
                r_y = ry + thick
                r_z = rz + thick * 1.08

                px = r_x * math.cos(phi) * cos_t
                py = r_y * math.cos(phi) * sin_t
                if sin_t < -0.2:
                    py -= 0.011 * (-sin_t - 0.2) * math.cos(phi)
                pz = cz + r_z * math.sin(phi)
                row.append(bm.verts.new((px, py, pz)))
            grid.append(row)

        for j in range(nv - 1):
            for i in range(nu):
                i2 = (i + 1) % nu
                f = bm.faces.new((grid[j][i], grid[j][i2], grid[j + 1][i2], grid[j + 1][i]))
                for lp in f.loops:
                    lp[uv_layer].uv = (i / nu * 2.0, j / nv)
        top_p = bm.verts.new((0.0, -0.005, cz + rz + 0.019))
        for i in range(nu):
            i2 = (i + 1) % nu
            f = bm.faces.new((grid[-1][i], grid[-1][i2], top_p))
            for lp in f.loops:
                lp[uv_layer].uv = (i / nu * 2.0, 1.0)

        # Cohesive sculpted volume has natural soft wave grooves (zero protruding forehead root pips)

    else:
        # MAYA: Lush, ultra-smooth Pixar sculpted shoulder-length wavy bob (continuous sculpted waves, zero blocky seams!)
        nu, nv = 68, 42
        grid = []
        for j in range(nv):
            vt = j / (nv - 1)
            row = []
            for i in range(nu):
                u = i / nu
                th = 2.0 * math.pi * u
                cos_t = math.cos(th)
                sin_t = math.sin(th)

                face_open = _smoothstep(0.28, 0.82, sin_t)
                z_crown = cz + rz + 0.020
                if sin_t > 0.30:
                    part_d = abs(cos_t + 0.35)
                    sweep = 0.018 * _smoothstep(-0.35, 0.55, cos_t)
                    z_bottom = cz + rz * (0.44 + 0.13 * _smoothstep(0.30, 0.88, sin_t)) - 0.030 * (part_d ** 1.15) - sweep
                else:
                    side_t = _smoothstep(0.30, -0.15, sin_t)
                    z_bottom = (cz + rz * 0.32) * (1.0 - side_t) + (cz - 0.158 - 0.014 * max(0.0, -sin_t)) * side_t

                z_here = z_bottom + vt * (z_crown - z_bottom)
                lz = z_here - cz

                if lz > 0.0:
                    sn = min(0.995, lz / (rz + 0.020))
                    cs = math.sqrt(max(0.0, 1.0 - sn * sn))
                    thick = 0.019 * _smoothstep(0.0, 0.25, vt) * (1.0 - 0.18 * face_open)
                    part_cleft = 0.0085 * _gauss(cos_t, -0.35, 0.11) * _smoothstep(0.32, 0.85, vt) * (1.0 - _smoothstep(0.92, 1.0, vt))
                    wave = 0.0042 * math.sin(14.0 * th + 4.0 * vt) * _smoothstep(0.05, 0.35, vt)
                    px = (rx + thick + wave - part_cleft) * cs * cos_t
                    py = (ry + thick + wave - part_cleft) * cs * sin_t
                    if sin_t < -0.2:
                        py -= 0.012 * (-sin_t - 0.2) * cs
                else:
                    drop = -lz / 0.20
                    # Silky continuous vertical strand waves + gentle blowout inward curl at tips!
                    wave_r = (0.0065 * math.sin(drop * 6.0 + 3.0 * cos_t) + 0.0038 * math.sin(16.0 * th)) * drop
                    flare = 0.032 * (drop ** 1.35)
                    tip_curl = -0.015 * _smoothstep(0.70, 1.0, drop)
                    rad_x = rx + 0.020 + flare + wave_r + tip_curl
                    rad_y = ry + 0.018 + flare * 0.85 + wave_r * 0.6 + tip_curl
                    px = rad_x * cos_t
                    py = rad_y * sin_t - (0.014 * (-sin_t) if sin_t < 0 else 0.0)
                    z_here += 0.004 * math.sin(8.0 * th) * (1.0 - _smoothstep(0.0, 0.20, vt))

                row.append(bm.verts.new((px, py, z_here)))
            grid.append(row)

        for j in range(nv - 1):
            for i in range(nu):
                i2 = (i + 1) % nu
                f = bm.faces.new((grid[j][i], grid[j][i2], grid[j + 1][i2], grid[j + 1][i]))
                for lp in f.loops:
                    lp[uv_layer].uv = (i / nu * 3.0, j / nv * 1.5)
        top_p = bm.verts.new((-0.022, 0.0, cz + rz + 0.020))
        for i in range(nu):
            i2 = (i + 1) % nu
            f = bm.faces.new((grid[-1][i], grid[-1][i2], top_p))
            for lp in f.loops:
                lp[uv_layer].uv = (i / nu * 3.0, 1.5)
        # Continuous smooth hair shell carries sculpted strand waves cleanly from all 360° angles!

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new(f"{spec['role']}_HairMesh")
    bm.to_mesh(mesh)
    bm.free()
    _set_smooth(mesh)
    hair_obj = _create_obj(f"{spec['role'].title()}_Hair", mesh, col, mat_hair)
    sub_h = hair_obj.modifiers.new("Subsurf", "SUBSURF")
    sub_h.levels = 1
    sub_h.render_levels = 1

    # Arthur's warm, cohesive, softly sculpted close-cropped silver beard & mustache (ZERO blocky spikes!)
    beard_obj = None
    if is_arthur:
        bm_bd = bmesh.new()
        uv_bd = bm_bd.loops.layers.uv.new("UVMap")
        ez = spec["eye_z_rel"]
        mouth_z = cz + ez - spec["nose_len"] - 0.022
        mw = spec["lip_width"]

        # 1. Sculpted soft mustache arch hugging upper lip smoothly
        nu_m, nv_m = 24, 8
        m_rings = []
        for i in range(nu_m):
            t = (i / (nu_m - 1)) * 2.0 - 1.0  # -1..+1
            bx = t * mw * 1.18
            bz_c = mouth_z + 0.0095 - 0.0068 * (t ** 2)
            # Follow dental arch curvature snugly
            by_c = ry * 0.905 - 0.026 * (bx / 0.044) ** 2 + 0.004
            rad_z = 0.0062 * math.sqrt(max(0.06, 1.0 - 0.88 * (t ** 2)))
            rad_y = 0.0055 * math.sqrt(max(0.06, 1.0 - 0.88 * (t ** 2)))
            ring = []
            for k in range(nv_m):
                a = 2.0 * math.pi * k / nv_m
                ring.append(bm_bd.verts.new((bx, by_c + rad_y * math.cos(a), bz_c + rad_z * math.sin(a))))
            m_rings.append(ring)
        for i in range(nu_m - 1):
            for k in range(nv_m):
                k2 = (k + 1) % nv_m
                f = bm_bd.faces.new((m_rings[i][k], m_rings[i][k2], m_rings[i + 1][k2], m_rings[i + 1][k]))
                for lp in f.loops:
                    lp[uv_bd].uv = (i / nu_m * 2.0, k / nv_m)
        bm_bd.faces.new(m_rings[0][::-1])
        bm_bd.faces.new(m_rings[-1])

        # 2. Smooth cohesive close-cropped chin & jawline beard shell (tapered seamlessly into cheeks & jaw!)
        nu_b, nv_b = 34, 14
        b_grid = []
        for j in range(nv_b):
            vt = j / (nv_b - 1)  # 0 bottom under-chin -> 1 upper cheek/lower-lip trim line
            row = []
            for i in range(nu_b):
                t = (i / (nu_b - 1)) * 2.0 - 1.0  # -1 left jaw -> 0 chin -> +1 right jaw
                ang = math.pi * 0.5 - t * 1.24
                # Top contour dips neatly below lower lip and rises cleanly toward sideburns
                z_top = (mouth_z - 0.011) + 0.030 * (abs(t) ** 1.35)
                # Bottom contour cradles the chin gently and follows jawline back
                z_bot = (cz - rz * 0.96) + 0.022 * (abs(t) ** 1.3)
                z_h = z_bot + vt * (z_top - z_bot)
                lz = z_h - cz
                # Match skull jaw taper and add soft plush beard thickness (fading smoothly to 0 at edges!)
                t_low = max(0.0, min(1.0, -lz / rz))
                jaw_taper = 1.0 - (1.0 - 0.82) * (t_low ** 1.45)
                edge_fade = math.sin(math.pi * vt) ** 0.55 * math.cos(math.pi * 0.48 * t) ** 0.45
                b_thick = 0.0085 * edge_fade * (1.0 + 0.35 * (1.0 - abs(t)))
                rad_base = math.sqrt(max(0.08, 1.0 - (lz / (rz * 1.04)) ** 2))
                px = (rx * jaw_taper * rad_base + b_thick) * math.cos(ang)
                py = (ry * rad_base + b_thick * 1.15) * math.sin(ang) + 0.005 * (1.0 - abs(t)) * edge_fade
                row.append(bm_bd.verts.new((px, py, z_h)))
            b_grid.append(row)
        for j in range(nv_b - 1):
            for i in range(nu_b - 1):
                f = bm_bd.faces.new((b_grid[j][i], b_grid[j][i + 1], b_grid[j + 1][i + 1], b_grid[j + 1][i]))
                for lp in f.loops:
                    lp[uv_bd].uv = (i / nu_b * 3.0, j / nv_b)

        bmesh.ops.recalc_face_normals(bm_bd, faces=bm_bd.faces)
        bd_mesh = bpy.data.meshes.new("arthur_BeardMesh")
        bm_bd.to_mesh(bd_mesh)
        bm_bd.free()
        _set_smooth(bd_mesh)
        beard_obj = _create_obj("Arthur_Beard", bd_mesh, col, mat_hair)
        solid_b = beard_obj.modifiers.new("Solidify", "SOLIDIFY")
        solid_b.thickness = 0.004
        solid_b.offset = -1.0
        sub_b = beard_obj.modifiers.new("Subsurf", "SUBSURF")
        sub_b.levels = 1
        sub_b.render_levels = 1

        beard_obj.shape_key_add(name="Basis", from_mix=False)
        for sk_n, strength in [("smile_warm", 0.85), ("smile_big", 1.50)]:
            sk = beard_obj.shape_key_add(name=sk_n, from_mix=False)
            sk.value = 0.0
            for idx, v in enumerate(bd_mesh.vertices):
                co = v.co
                lz = co.z - cz
                mc = _gauss2(abs(co.x), lz, mw * 0.92, ez - spec["nose_len"] - 0.022, 0.018, 0.015)
                sk.data[idx].co = co + Vector((math.copysign(0.0036 * strength, co.x) * mc,
                                               -0.0042 * strength * mc,
                                               0.0060 * strength * mc))
        sk_mp = beard_obj.shape_key_add(name="mouth_part", from_mix=False)
        sk_mp.value = 0.0
        for idx, v in enumerate(bd_mesh.vertices):
            co = v.co
            drop = _smoothstep(mouth_z + 0.002, mouth_z - 0.015, co.z)
            sk_mp.data[idx].co = co + Vector((0.0, -0.0015 * drop, -0.0048 * drop))

    return hair_obj, beard_obj


def _arm_frame(arm_dir, side_sign):
    u = arm_dir.normalized()
    fwd = Vector((0.0, 1.0, 0.0))
    up_n = u.cross(fwd) * side_sign
    if up_n.length < 1e-4:
        up_n = Vector((0.0, 0.0, 1.0))
    up_n.normalize()
    fwd_n = (up_n.cross(u) * side_sign).normalized()
    return u, fwd_n, up_n


def build_hands(spec, col, mat_skin, mat_nail):
    """Detailed anatomical 5-finger hands with sculpted palm, thumb pad, knuckles, and fingernails."""
    sc = spec["hand_scale"]
    u_base = spec["arm_dir"]

    bm = bmesh.new()
    uv_layer = bm.loops.layers.uv.new("UVMap")
    col_layer = bm.loops.layers.color.new("Col")

    bm_nails = bmesh.new()
    uv_n = bm_nails.loops.layers.uv.new("UVMap")
    hand_joints = {}

    for side_name, sx in (("L", -1.0), ("R", 1.0)):
        arm_dir = Vector((sx * abs(u_base.x), u_base.y, u_base.z)).normalized()
        u, fwd, up_n = _arm_frame(arm_dir, sx)
        palm_out = up_n       # dorsal (back of hand)
        thumb_dir = fwd       # thumb side (+Y forward)

        sh_pos = Vector((sx * spec["shoulder_x"], 0.0, spec["shoulder_z"]))
        wrist_pos = sh_pos + arm_dir * (spec["upper_arm_len"] + spec["forearm_len"])

        def to_world(lx, ly, lz):
            return wrist_pos + u * (lx * sc) + thumb_dir * (ly * sc) + palm_out * (lz * sc)

        # Sculpted Palm
        n_len, n_ring = 12, 18
        palm_rings = []
        for j in range(n_len):
            t = j / (n_len - 1)
            lx = -0.015 + t * 0.107
            w_rad = 0.029 + 0.0145 * _smoothstep(0.05, 0.85, t) - 0.002 * (t ** 3)
            th_rad = 0.022 - 0.0075 * _smoothstep(0.0, 0.8, t)
            ring = []
            for i in range(n_ring):
                ang = 2.0 * math.pi * i / n_ring
                ly = w_rad * math.cos(ang)
                lz = th_rad * math.sin(ang)
                if math.cos(ang) > 0.0 and math.sin(ang) < 0.0:
                    thenar = _gauss(t, 0.42, 0.25) * math.cos(ang) * (-math.sin(ang))
                    lz -= 0.0095 * thenar
                    ly += 0.0055 * thenar
                if math.sin(ang) < -0.3:
                    hollow = _gauss(t, 0.65, 0.22) * _gauss(math.cos(ang), -0.1, 0.45)
                    lz += 0.0032 * hollow
                if t > 0.78:
                    lz += 0.004 * (1.0 - math.cos(ang) ** 2) * (t - 0.78) / 0.22
                ring.append(bm.verts.new(to_world(lx, ly, lz)))
            palm_rings.append(ring)

        for j in range(n_len - 1):
            for i in range(n_ring):
                i2 = (i + 1) % n_ring
                f = bm.faces.new((palm_rings[j][i], palm_rings[j][i2], palm_rings[j + 1][i2], palm_rings[j + 1][i]))
                for lp in f.loops:
                    lp[uv_layer].uv = (i / n_ring, j / n_len)
                    lp[col_layer] = (1.0, 0.96, 0.94, 1.0)
        c_end = bm.verts.new(to_world(0.095, 0.0, 0.0))
        for i in range(n_ring):
            i2 = (i + 1) % n_ring
            f = bm.faces.new((palm_rings[-1][i], palm_rings[-1][i2], c_end))
            for lp in f.loops:
                lp[uv_layer].uv = (0.5, 1.0)
                lp[col_layer] = (1.0, 0.95, 0.93, 1.0)

        # Five sculpted fingers (seated cleanly 6mm inside metacarpal palm arch for seamless MCP bend!)
        finger_defs = [
            ("thumb",  0.022,  0.027, -0.008, Vector((0.68, 0.68, -0.26)).normalized(), (0.035, 0.028, 0.024), 0.0120),
            ("index",  0.080,  0.030,  0.001, Vector((0.99, 0.08, -0.04)).normalized(), (0.043, 0.025, 0.021), 0.0102),
            ("middle", 0.083,  0.010,  0.003, Vector((1.00, 0.01, -0.04)).normalized(), (0.048, 0.028, 0.022), 0.0106),
            ("ring",   0.080, -0.011,  0.001, Vector((0.99, -0.05, -0.05)).normalized(), (0.044, 0.026, 0.021), 0.0100),
            ("pinky",  0.075, -0.030, -0.002, Vector((0.98, -0.12, -0.06)).normalized(), (0.036, 0.021, 0.018), 0.0088),
        ]

        hand_joints[side_name] = {}
        for fname, bx, by, bz, fdir, slens, brad in finger_defs:
            tot_l = sum(slens)
            j0 = Vector((bx, by, bz))
            j1 = j0 + fdir * slens[0]
            j2 = j1 + fdir * slens[1]
            j3 = j2 + fdir * slens[2]
            hand_joints[side_name][fname] = [to_world(p.x, p.y, p.z) for p in (j0, j1, j2, j3)]

            fz_up = Vector((0.0, 0.0, 1.0)) if fname != "thumb" else Vector((-0.3, 0.45, 0.84)).normalized()
            f_side = fdir.cross(fz_up).normalized()
            f_up = f_side.cross(fdir).normalized()

            n_fseg, n_fring = 15, 12
            f_rings = []
            for s in range(n_fseg):
                st = s / (n_fseg - 1)
                dist = st * tot_l
                drop_c = -0.0045 * (st ** 1.8)
                center = j0 + fdir * dist + f_up * drop_c
                t1 = slens[0] / tot_l
                t2 = (slens[0] + slens[1]) / tot_l
                knuckle = 1.0 + 0.095 * _gauss(st, t1, 0.055) + 0.075 * _gauss(st, t2, 0.05)
                taper = (1.0 - 0.28 * st) * knuckle
                if st > 0.88:
                    tip_t = (st - 0.88) / 0.12
                    taper *= math.sqrt(max(0.06, 1.0 - 0.88 * (tip_t ** 2)))
                r_w = brad * taper
                r_h = brad * taper * 0.90
                ring = []
                for k in range(n_fring):
                    a = 2.0 * math.pi * k / n_fring
                    pad = 0.0018 * _gauss(st, 0.86, 0.10) * max(0.0, -math.sin(a))
                    p_loc = center + f_side * (r_w * math.cos(a)) + f_up * (r_h * math.sin(a) - pad)
                    ring.append(bm.verts.new(to_world(p_loc.x, p_loc.y, p_loc.z)))
                f_rings.append(ring)

            for s in range(n_fseg - 1):
                for k in range(n_fring):
                    k2 = (k + 1) % n_fring
                    f = bm.faces.new((f_rings[s][k], f_rings[s][k2], f_rings[s + 1][k2], f_rings[s + 1][k]))
                    for lp in f.loops:
                        lp[uv_layer].uv = (k / n_fring, s / n_fseg)
                        kn_flush = 0.06 * _gauss(s / n_fseg, 0.9, 0.14)
                        lp[col_layer] = (1.0, 0.95 - kn_flush, 0.93 - kn_flush, 1.0)
            tip_c = bm.verts.new(to_world(*(j0 + fdir * (tot_l + 0.002) - f_up * 0.0045)))
            for k in range(n_fring):
                k2 = (k + 1) % n_fring
                f = bm.faces.new((f_rings[-1][k], f_rings[-1][k2], tip_c))
                for lp in f.loops:
                    lp[uv_layer].uv = (0.5, 1.0)
                    lp[col_layer] = (1.0, 0.90, 0.87, 1.0)

            # Fingernail plate
            nail_grid = []
            for ns in range(4):
                nt = ns / 3.0
                st_n = 0.72 + nt * 0.25
                center = j0 + fdir * (st_n * tot_l) - f_up * (0.0045 * st_n ** 1.8)
                nrow = []
                for nk in range(5):
                    na = math.radians(42 + nk * 24)
                    nw = brad * (0.76 - 0.14 * nt)
                    nh = brad * 0.88 * (0.86 - 0.18 * (nt ** 2))
                    p_loc = center + f_side * (nw * math.cos(na)) + f_up * (nh * math.sin(na) + 0.0008)
                    nrow.append(bm_nails.verts.new(to_world(p_loc.x, p_loc.y, p_loc.z)))
                nail_grid.append(nrow)
            for ns in range(3):
                for nk in range(4):
                    f = bm_nails.faces.new((nail_grid[ns][nk], nail_grid[ns][nk + 1], nail_grid[ns + 1][nk + 1], nail_grid[ns + 1][nk]))
                    for lp in f.loops:
                        lp[uv_n].uv = (nk / 4.0, ns / 3.0)

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new(f"{spec['role']}_HandsMesh")
    bm.to_mesh(mesh)
    bm.free()
    _set_smooth(mesh)
    hands_obj = _create_obj(f"{spec['role'].title()}_Hands", mesh, col, mat_skin)
    sub = hands_obj.modifiers.new("Subsurf", "SUBSURF")
    sub.levels = 1
    sub.render_levels = 1

    bmesh.ops.recalc_face_normals(bm_nails, faces=bm_nails.faces)
    n_mesh = bpy.data.meshes.new(f"{spec['role']}_NailsMesh")
    bm_nails.to_mesh(n_mesh)
    bm_nails.free()
    _set_smooth(n_mesh)
    nails_obj = _create_obj(f"{spec['role'].title()}_Nails", n_mesh, col, mat_nail)

    return hands_obj, nails_obj, hand_joints


def build_tailored_coat(spec, col, mat_coat, mat_button):
    """High-density tailored wool coat with smooth natural rounded shoulders, snug folded lapels, and dense quad grid for cloth creasing."""
    is_arthur = spec["role"] == "arthur"
    bm = bmesh.new()
    uv_layer = bm.loops.layers.uv.new("UVMap")

    # 1. Coat Torso Body (smoothly rounded shoulders -> ZERO vampire spikes!)
    z0 = spec["coat_hem_z"]
    z1 = spec["neck_base_z"] + 0.005
    n_circ = 76
    n_vert = 56
    cth = spec["coat_thick"]

    rings = []
    for j in range(n_vert):
        vt = j / (n_vert - 1)
        z = z0 + vt * (z1 - z0)

        if z < spec["hip_z"]:
            t = (z - z0) / (spec["hip_z"] - z0 + 1e-6)
            fl = spec["coat_flare"] * (1.0 - t)
            rx = spec["torso_rx_hips"] + cth + fl
            ry = spec["torso_ry_hips"] + cth + fl * 0.85
        elif z < spec["waist_z"]:
            t = _smoothstep(spec["hip_z"], spec["waist_z"], z)
            rx = spec["torso_rx_hips"] * (1 - t) + spec["torso_rx_waist"] * t + cth
            ry = spec["torso_ry_hips"] * (1 - t) + spec["torso_ry_waist"] * t + cth
        elif z < spec["chest_z"]:
            t = _smoothstep(spec["waist_z"], spec["chest_z"], z)
            rx = spec["torso_rx_waist"] * (1 - t) + spec["torso_rx_chest"] * t + cth
            ry = spec["torso_ry_waist"] * (1 - t) + spec["torso_ry_chest"] * t + cth
        elif z < spec["shoulder_z"] - 0.015:
            t = _smoothstep(spec["chest_z"], spec["shoulder_z"] - 0.015, z)
            rx = (spec["torso_rx_chest"] + cth) * (1 - t) + (spec["shoulder_x"] + 0.006) * t
            ry = (spec["torso_ry_chest"] + cth) * (1 - 0.14 * t)
        else:
            # Smooth rounded shoulder trapezius dome tapering organically into neck base!
            t = _smoothstep(spec["shoulder_z"] - 0.015, z1, z)
            dome = math.sqrt(max(0.02, 1.0 - (t ** 1.75)))
            rx = (0.080 if is_arthur else 0.070) + ((spec["shoulder_x"] + 0.006) - (0.080 if is_arthur else 0.070)) * dome
            ry = (0.078 if is_arthur else 0.068) + ((spec["torso_ry_chest"] + cth) * 0.86 - (0.078 if is_arthur else 0.068)) * dome

        ring = []
        for i in range(n_circ):
            th = 2.0 * math.pi * i / n_circ
            cos_t, sin_t = math.cos(th), math.sin(th)
            sq = 0.88
            px = rx * math.copysign(abs(cos_t) ** sq, cos_t)
            py = ry * math.copysign(abs(sin_t) ** sq, sin_t)

            if sin_t < -0.5:
                py += _gauss(cos_t, 0.0, 0.07) * 0.0038
            if z < spec["hip_z"]:
                hem_t = 1.0 - (z - z0) / (spec["hip_z"] - z0 + 1e-6)
                drape = 0.007 * (hem_t ** 1.6) * math.sin(6.0 * th + 0.5)
                px += drape * cos_t
                py += drape * sin_t
            if sin_t > 0.85 and z < spec["chest_z"] + 0.05:
                placket = _smoothstep(-0.08, 0.02, cos_t) * _smoothstep(0.18, 0.08, cos_t)
                py += 0.0055 * placket
            if not is_arthur and abs(z - (spec["chest_z"] - 0.02)) < 0.085 and sin_t > 0.35:
                bust = _gauss(z, spec["chest_z"] - 0.025, 0.044) * _gauss(abs(cos_t), 0.36, 0.28)
                py += 0.016 * bust

            z_mod = z
            if sin_t > 0.45 and vt > 0.78:
                v_cut = _smoothstep(0.78, 1.0, vt) * _gauss(cos_t, 0.0, 0.35)
                z_mod -= 0.078 * v_cut
            ring.append(bm.verts.new((px, py, z_mod)))
        rings.append(ring)

    for j in range(n_vert - 1):
        v0, v1 = j / (n_vert - 1) * 1.4, (j + 1) / (n_vert - 1) * 1.4
        for i in range(n_circ):
            i2 = (i + 1) % n_circ
            f = bm.faces.new((rings[j][i], rings[j][i2], rings[j + 1][i2], rings[j + 1][i]))
            u0, u1 = i / n_circ * 2.0, (i + 1) / n_circ * 2.0
            for lp, uv in zip(f.loops, [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]):
                lp[uv_layer].uv = uv

    # 2. Tailored Sleeves with smooth rounded deltoid shoulder cap (ZERO spiky corners!)
    u_base = spec["arm_dir"]
    for sx in (-1.0, 1.0):
        arm_dir = Vector((sx * abs(u_base.x), u_base.y, u_base.z)).normalized()
        u, fwd, up_n = _arm_frame(arm_dir, sx)
        sh_pos = Vector((sx * (spec["shoulder_x"] - 0.032), 0.0, spec["shoulder_z"] - 0.014))
        arm_tot = spec["upper_arm_len"] + spec["forearm_len"] + 0.012

        n_s, n_r = 36, 28
        s_rings = []
        for j in range(n_s):
            t = j / (n_s - 1)
            dist = -0.072 + t * (arm_tot + 0.072)
            p_c = sh_pos + arm_dir * dist
            if t < 0.18:
                cap_t = t / 0.18
                rad = spec["sleeve_r_top"] * (0.58 + 0.42 * math.sin(math.pi * 0.5 * cap_t))
            elif t < 0.55:
                ft = (t - 0.14) / 0.41
                rad = spec["sleeve_r_top"] * (1 - ft) + spec["sleeve_r_elbow"] * ft
            else:
                ft = (t - 0.55) / 0.45
                rad = spec["sleeve_r_elbow"] * (1 - ft) + spec["sleeve_r_cuff"] * ft
            # Snug tailored cuff lip tapering smoothly onto the wrist (zero hollow gap!)
            if t > 0.90:
                c_t = (t - 0.90) / 0.10
                rad *= (1.0 - 0.22 * (c_t ** 1.8))

            ring = []
            for i in range(n_r):
                a = 2.0 * math.pi * i / n_r
                p = p_c + fwd * (rad * math.cos(a)) + up_n * (rad * math.sin(a))
                ring.append(bm.verts.new(p))
            s_rings.append(ring)

        for j in range(n_s - 1):
            v0, v1 = j / (n_s - 1) * 1.2, (j + 1) / (n_s - 1) * 1.2
            for i in range(n_r):
                i2 = (i + 1) % n_r
                u0, u1 = i / n_r, (i + 1) / n_r
                if sx > 0:
                    f = bm.faces.new((s_rings[j][i], s_rings[j][i2], s_rings[j + 1][i2], s_rings[j + 1][i]))
                    uvs = [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]
                else:
                    f = bm.faces.new((s_rings[j][i], s_rings[j + 1][i], s_rings[j + 1][i2], s_rings[j][i2]))
                    uvs = [(u0, v0), (u0, v1), (u1, v1), (u1, v0)]
                for lp, uv in zip(f.loops, uvs):
                    lp[uv_layer].uv = uv

    # 3. Snug, Tailored Folded Collar & Flat Notched Lapels (lies cleanly against shoulders & chest!)
    col_z0 = spec["neck_base_z"] - 0.015
    nu_c, nv_c = 40, 8
    c_grid = []
    for j in range(nv_c):
        vt = j / (nv_c - 1)  # 0 inner neck seam -> 1 outer folded collar/lapel edge
        row = []
        for i in range(nu_c):
            ut = i / (nu_c - 1)
            ang = math.radians(66) - ut * math.radians(312)
            front_dist = min(ut, 1.0 - ut)
            is_lapel = 1.0 - _smoothstep(0.0, 0.28, front_dist)
            rad_base = (0.088 if is_arthur else 0.076) + 0.024 * is_lapel
            # Rise gently first (vt 0..0.45), then fold cleanly DOWN onto shoulder/chest!
            fold_out = (0.022 + 0.036 * is_lapel) * vt
            rise = 0.042 * (1.0 - 0.65 * is_lapel) * math.sin(math.pi * 0.85 * vt)
            lapel_drop = -0.140 * is_lapel * (0.25 + 0.75 * (1.0 - front_dist / 0.28))
            z_here = col_z0 + rise - 0.018 * (vt ** 2) + lapel_drop
            px = (rad_base + fold_out) * 1.08 * math.cos(ang)
            py = (rad_base + fold_out) * 1.12 * math.sin(ang) + 0.016 + 0.008 * is_lapel
            row.append(bm.verts.new((px, py, z_here)))
        c_grid.append(row)
    for j in range(nv_c - 1):
        v0, v1 = j / (nv_c - 1) * 0.4, (j + 1) / (nv_c - 1) * 0.4
        for i in range(nu_c - 1):
            u0, u1 = i / (nu_c - 1) * 1.5, (i + 1) / (nu_c - 1) * 1.5
            f = bm.faces.new((c_grid[j][i], c_grid[j][i + 1], c_grid[j + 1][i + 1], c_grid[j + 1][i]))
            for lp, uv in zip(f.loops, [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]):
                lp[uv_layer].uv = uv

    # 4. Welt Pocket Flaps
    for sx in (-1.0, 1.0):
        pz_mid = spec["hip_z"] + 0.035
        p_grid = []
        for j in range(3):
            row = []
            for i in range(6):
                t = i / 5.0
                ang = math.radians(90 - sx * (38 + t * 38))
                rad_x = spec["torso_rx_hips"] + cth + 0.010
                rad_y = spec["torso_ry_hips"] + cth + 0.010
                z_p = pz_mid - 0.022 * t - j * 0.013
                row.append(bm.verts.new((rad_x * math.cos(ang), rad_y * math.sin(ang), z_p)))
            p_grid.append(row)
        for j in range(2):
            for i in range(5):
                f = bm.faces.new((p_grid[j][i], p_grid[j][i + 1], p_grid[j + 1][i + 1], p_grid[j + 1][i]))
                for lp in f.loops:
                    lp[uv_layer].uv = (i / 5.0 * 0.3, j / 2.0 * 0.15)

    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new(f"{spec['role']}_CoatMesh")
    bm.to_mesh(mesh)
    bm.free()
    _set_smooth(mesh)
    coat_obj = _create_obj(f"{spec['role'].title()}_Coat", mesh, col, mat_coat)

    # 5. Double-breasted horn buttons
    bm_btn = bmesh.new()
    btn_zs = [spec["chest_z"] - 0.03, spec["waist_z"] + 0.08, spec["waist_z"] - 0.03, spec["hip_z"] + 0.04]
    for bz in btn_zs:
        t_w = _smoothstep(spec["hip_z"], spec["chest_z"], bz)
        ry_here = spec["torso_ry_hips"] * (1 - t_w) + spec["torso_ry_chest"] * t_w + cth + 0.007
        for bx in (0.022, -0.042):
            mat_t = Matrix.Translation((bx, ry_here, bz)) @ Matrix.Rotation(math.radians(90), 4, 'X')
            bmesh.ops.create_cone(bm_btn, cap_ends=True, cap_tris=False, segments=16,
                                  radius1=0.011, radius2=0.010, depth=0.0045, matrix=mat_t)
    btn_mesh = bpy.data.meshes.new(f"{spec['role']}_ButtonsMesh")
    bm_btn.to_mesh(btn_mesh)
    bm_btn.free()
    _set_smooth(btn_mesh)
    btn_obj = _create_obj(f"{spec['role'].title()}_Buttons", btn_mesh, col, mat_button)

    return coat_obj, btn_obj


def build_scarf_and_sweater(spec, col, mat_scarf, mat_sweater):
    """Plush knit scarf looping organically around neck + sweater inner collar."""
    is_arthur = spec["role"] == "arthur"
    z_nk = spec["neck_base_z"] + 0.015

    # Sweater inner turtleneck/crewneck with soft snugly rolled collar lip hugging neck!
    bm_sw = bmesh.new()
    uv_sw = bm_sw.loops.layers.uv.new("UVMap")
    sw_rings = []
    for j in range(14):
        t = j / 13.0
        if t < 0.78:
            u = t / 0.78
            z = (spec["chest_z"] - 0.06) + u * (spec["neck_top_z"] - 0.022 - (spec["chest_z"] - 0.06))
            r_x = (0.140 if is_arthur else 0.112) * (1 - u) + (0.056 if is_arthur else 0.045) * u
            r_y = (0.112 if is_arthur else 0.092) * (1 - u) + (0.055 if is_arthur else 0.044) * u
        else:
            # Smooth rounded rolled-in rib rim tucking cleanly into neck!
            rt = (t - 0.78) / 0.22
            ang_r = rt * math.pi
            z = (spec["neck_top_z"] - 0.022) + 0.011 * math.sin(ang_r)
            in_r = 0.008 * (1.0 - math.cos(ang_r)) * 0.5
            r_x = (0.056 if is_arthur else 0.045) - in_r
            r_y = (0.055 if is_arthur else 0.044) - in_r
        ring = [bm_sw.verts.new((r_x * math.cos(2 * math.pi * i / 28),
                                 r_y * math.sin(2 * math.pi * i / 28) - 0.012 * min(1.0, t * 1.25), z)) for i in range(28)]
        sw_rings.append(ring)
    for j in range(13):
        for i in range(28):
            i2 = (i + 1) % 28
            f = bm_sw.faces.new((sw_rings[j][i], sw_rings[j][i2], sw_rings[j + 1][i2], sw_rings[j + 1][i]))
            for lp in f.loops:
                lp[uv_sw].uv = (i / 28 * 2.0, j / 13 * 1.0)
    bmesh.ops.recalc_face_normals(bm_sw, faces=bm_sw.faces)
    sw_mesh = bpy.data.meshes.new(f"{spec['role']}_SweaterMesh")
    bm_sw.to_mesh(sw_mesh)
    bm_sw.free()
    _set_smooth(sw_mesh)
    sw_obj = _create_obj(f"{spec['role'].title()}_Sweater", sw_mesh, col, mat_sweater)

    bm_sc = bmesh.new()
    uv_sc = bm_sc.loops.layers.uv.new("UVMap")
    pts = []
    n_loop = 56
    rad_x = 0.088 if is_arthur else 0.076
    rad_y = 0.094 if is_arthur else 0.082
    for i in range(n_loop):
        t = i / (n_loop - 1)
        ang = math.radians(70) - t * math.radians(410)
        z_off = 0.022 * math.sin(t * math.pi * 1.7) - 0.015 * t
        r_var = 1.0 + 0.08 * t + 0.04 * math.sin(ang * 2.0)
        px = rad_x * r_var * math.cos(ang)
        py = rad_y * r_var * math.sin(ang) + 0.003
        pz = z_nk + z_off
        pts.append(Vector((px, py, pz)))

    last_p = pts[-1]
    n_tail = 24
    for i in range(1, n_tail + 1):
        dt = i / n_tail
        if is_arthur:
            tx = last_p.x - 0.015 * dt + 0.008 * math.sin(dt * 4.0)
            ty = last_p.y + 0.048 * _smoothstep(0.0, 0.4, dt)
            tz = last_p.z - 0.24 * dt
        else:
            tx = last_p.x - 0.042 * dt + 0.010 * math.sin(dt * 4.5)
            ty = last_p.y + 0.044 * _smoothstep(0.0, 0.45, dt)
            tz = last_p.z - 0.28 * dt
        pts.append(Vector((tx, ty, tz)))

    n_ring = 16
    s_rings = []
    n_tot = len(pts)
    for i in range(n_tot):
        p = pts[i]
        tang = (pts[min(n_tot - 1, i + 1)] - pts[max(0, i - 1)]).normalized()
        up_ref = Vector((0.0, 0.0, 1.0)) if abs(tang.z) < 0.92 else Vector((0.0, 1.0, 0.0))
        out_n = tang.cross(up_ref).normalized()
        v_up = out_n.cross(tang).normalized()
        is_tail = _smoothstep(n_loop - 4, n_loop + 6, i)
        w_rib = (0.042 if is_arthur else 0.038) * (1.0 - 0.14 * is_tail)
        th_rib = (0.023 if is_arthur else 0.020) * (1.0 - 0.36 * is_tail)
        fold = 1.0 + 0.10 * math.sin(i * 0.65)
        ring = [bm_sc.verts.new(p + out_n * (th_rib * fold * math.cos(2 * math.pi * k / n_ring))
                                + v_up * (w_rib * math.sin(2 * math.pi * k / n_ring))) for k in range(n_ring)]
        s_rings.append(ring)

    for i in range(n_tot - 1):
        v0, v1 = i / n_tot * 5.0, (i + 1) / n_tot * 5.0
        for k in range(n_ring):
            k2 = (k + 1) % n_ring
            f = bm_sc.faces.new((s_rings[i][k], s_rings[i][k2], s_rings[i + 1][k2], s_rings[i + 1][k]))
            u0, u1 = k / n_ring, (k + 1) / n_ring
            for lp, uv in zip(f.loops, [(u0, v0), (u1, v0), (u1, v1), (u0, v1)]):
                lp[uv_sc].uv = uv
    bm_sc.faces.new(s_rings[0][::-1])
    bm_sc.faces.new(s_rings[-1])

    bmesh.ops.recalc_face_normals(bm_sc, faces=bm_sc.faces)
    sc_mesh = bpy.data.meshes.new(f"{spec['role']}_ScarfMesh")
    bm_sc.to_mesh(sc_mesh)
    bm_sc.free()
    _set_smooth(sc_mesh)
    sc_obj = _create_obj(f"{spec['role'].title()}_Scarf", sc_mesh, col, mat_scarf)
    return sc_obj, sw_obj


def build_legs_and_shoes(spec, col, mat_pants, mat_shoe):
    """Tailored trousers/jeans and sculpted leather shoes/boots resting flat on Z=0."""
    is_arthur = spec["role"] == "arthur"
    bm_p = bmesh.new()
    uv_p = bm_p.loops.layers.uv.new("UVMap")

    for sx in (-1.0, 1.0):
        hx = sx * spec["hip_x"]
        n_v, n_r = 26, 22
        rings = []
        for j in range(n_v):
            t = j / (n_v - 1)
            z = (spec["ankle_z"] - 0.01) + t * (spec["hip_z"] + 0.10 - (spec["ankle_z"] - 0.01))
            if is_arthur:
                rad_x = 0.058 + 0.032 * (t ** 1.1)
                rad_y = 0.062 + 0.034 * (t ** 1.1)
            else:
                rad_x = 0.042 + 0.035 * (t ** 1.25)
                rad_y = 0.044 + 0.037 * (t ** 1.25)
            if 0.25 < t < 0.72:
                rad_y += 0.006 * math.sin(math.pi * (t - 0.25) / 0.47)
            cx = hx * (0.94 + 0.06 * t)
            ring = [bm_p.verts.new((cx + rad_x * math.cos(2 * math.pi * i / n_r),
                                    rad_y * math.sin(2 * math.pi * i / n_r), z)) for i in range(n_r)]
            rings.append(ring)
        for j in range(n_v - 1):
            for i in range(n_r):
                i2 = (i + 1) % n_r
                f = bm_p.faces.new((rings[j][i], rings[j][i2], rings[j + 1][i2], rings[j + 1][i]))
                for lp in f.loops:
                    lp[uv_p].uv = (i / n_r, j / n_v * 2.0)

    bmesh.ops.recalc_face_normals(bm_p, faces=bm_p.faces)
    p_mesh = bpy.data.meshes.new(f"{spec['role']}_PantsMesh")
    bm_p.to_mesh(p_mesh)
    bm_p.free()
    _set_smooth(p_mesh)
    pants_obj = _create_obj(f"{spec['role'].title()}_Pants", p_mesh, col, mat_pants)

    bm_s = bmesh.new()
    uv_s = bm_s.loops.layers.uv.new("UVMap")
    fl = spec["foot_len"]
    fw = spec["foot_w"] * 0.5
    for sx in (-1.0, 1.0):
        cx = sx * spec["hip_x"] * 0.94
        n_l, n_r = 16, 16
        s_rings = []
        for j in range(n_l):
            t = j / (n_l - 1)
            y = -0.062 + t * fl
            w_env = 0.72 + 0.34 * math.sin(math.pi * (t ** 0.72))
            if t > 0.82:
                w_env *= math.sqrt(max(0.05, 1.0 - ((t - 0.82) / 0.18) ** 2))
            w_h = fw * w_env
            top_z = (0.105 if is_arthur else 0.135) * (1.0 - _smoothstep(0.18, 0.62, t)) + 0.042 * _smoothstep(0.18, 0.62, t)
            if t > 0.75:
                top_z *= (1.0 - 0.52 * ((t - 0.75) / 0.25) ** 1.6)
            top_z = max(0.016, top_z)
            bot_z = 0.0 + (0.007 * ((t - 0.82) / 0.18) ** 2 if t > 0.82 else 0.0)
            if 0.24 < t < 0.48:
                bot_z += (0.008 if is_arthur else 0.014) * math.sin(math.pi * (t - 0.24) / 0.24)
            mid_z = 0.5 * (top_z + bot_z)
            half_h = 0.5 * (top_z - bot_z)
            ring = []
            for i in range(n_r):
                a = 2.0 * math.pi * i / n_r
                s_a = math.sin(a)
                pz = mid_z + half_h * (s_a if s_a >= 0 else -((-s_a) ** 0.45))
                ring.append(bm_s.verts.new((cx + w_h * math.cos(a), y, max(0.0, pz))))
            s_rings.append(ring)
        for j in range(n_l - 1):
            for i in range(n_r):
                i2 = (i + 1) % n_r
                f = bm_s.faces.new((s_rings[j][i], s_rings[j][i2], s_rings[j + 1][i2], s_rings[j + 1][i]))
                for lp in f.loops:
                    lp[uv_s].uv = (i / n_r, j / n_l)
        bm_s.faces.new(s_rings[0][::-1])
        bm_s.faces.new(s_rings[-1])

    bmesh.ops.recalc_face_normals(bm_s, faces=bm_s.faces)
    s_mesh = bpy.data.meshes.new(f"{spec['role']}_ShoesMesh")
    bm_s.to_mesh(s_mesh)
    bm_s.free()
    _set_smooth(s_mesh)
    shoes_obj = _create_obj(f"{spec['role'].title()}_Shoes", s_mesh, col, mat_shoe)
    return pants_obj, shoes_obj


def build_character_meshes(role, collection):
    """Build complete sculpted character meshes + PBR materials for 'arthur' or 'maya'."""
    from materials import (
        make_wool_fabric_mat, make_skin_mat, make_eye_mat, make_hair_mat, make_simple_pbr
    )
    spec = get_char_specs(role)
    is_arthur = role == "arthur"

    if is_arthur:
        mat_skin = make_skin_mat("Mat_Skin_Arthur", "skin_arthur_color.png",
                                 base_tint=(0.93, 0.84, 0.76), roughness=0.50, sss_weight=0.28, sss_scale=0.012, bump_strength=0.075)
        mat_eye = make_eye_mat("Mat_Eye_Arthur", "iris_arthur.png")
        mat_hair = make_hair_mat("Mat_Hair_Arthur", base_rgb=(0.24, 0.25, 0.28), tip_rgb=(0.48, 0.49, 0.52),
                                 roughness=0.44, silver_noise=0.45)
        mat_brow = make_hair_mat("Mat_Brow_Arthur", base_rgb=(0.20, 0.21, 0.24), tip_rgb=(0.38, 0.39, 0.42),
                                 roughness=0.52, silver_noise=0.30)
        mat_lash = make_simple_pbr("Mat_Lash_Arthur", (0.11, 0.10, 0.10), roughness=0.55)
        mat_coat = make_wool_fabric_mat("Mat_Coat_Arthur", "wool_navy_color.png", "wool_navy_bump.png",
                                        "wool_navy_rough.png", uv_scale=5.5, bump_strength=0.34,
                                        sheen_weight=0.16, sheen_tint=(0.35, 0.42, 0.58))
        mat_scarf = make_wool_fabric_mat("Mat_Scarf_Arthur", "knit_burgundy_color.png", "knit_burgundy_bump.png",
                                         uv_scale=4.5, bump_strength=0.46, sheen_weight=0.22,
                                         sheen_tint=(0.62, 0.22, 0.25))
        mat_sweater = make_wool_fabric_mat("Mat_Sweater_Arthur", "knit_cream_color.png", "knit_cream_bump.png",
                                           uv_scale=5.0, bump_strength=0.35, sheen_weight=0.25)
        mat_pants = make_wool_fabric_mat("Mat_Pants_Arthur", "wool_charcoal_color.png", "wool_charcoal_bump.png",
                                         "wool_charcoal_rough.png", uv_scale=6.0, bump_strength=0.18, sheen_weight=0.14)
        mat_shoe = make_simple_pbr("Mat_Shoe_Arthur", (0.13, 0.075, 0.045), roughness=0.32, coat=0.35, noise_bump=0.05)
        mat_btn = make_simple_pbr("Mat_Btn_Arthur", (0.04, 0.035, 0.03), roughness=0.22, coat=0.5)
        mat_nail = make_simple_pbr("Mat_Nail_Arthur", (0.78, 0.62, 0.56), roughness=0.24, coat=0.4)
    else:
        mat_skin = make_skin_mat("Mat_Skin_Maya", "skin_maya_color.png",
                                 base_tint=(1.0, 0.97, 0.94), roughness=0.48, sss_weight=0.38, sss_scale=0.015,
                                 bump_strength=0.040, tear_sheen=False)
        mat_eye = make_eye_mat("Mat_Eye_Maya", "iris_maya.png")
        mat_hair = make_hair_mat("Mat_Hair_Maya", base_rgb=(0.028, 0.016, 0.010), tip_rgb=(0.088, 0.050, 0.028),
                                 roughness=0.44, silver_noise=0.0)
        mat_brow = make_hair_mat("Mat_Brow_Maya", base_rgb=(0.050, 0.028, 0.018), tip_rgb=(0.10, 0.062, 0.038),
                                 roughness=0.45)
        mat_lash = make_simple_pbr("Mat_Lash_Maya", (0.018, 0.014, 0.012), roughness=0.38)
        mat_coat = make_wool_fabric_mat("Mat_Coat_Maya", "wool_ochre_color.png", "wool_ochre_bump.png",
                                        "wool_ochre_rough.png", uv_scale=5.5, bump_strength=0.36,
                                        sheen_weight=0.24, sheen_tint=(0.95, 0.75, 0.38))
        mat_scarf = make_wool_fabric_mat("Mat_Scarf_Maya", "knit_cream_color.png", "knit_cream_bump.png",
                                         uv_scale=4.5, bump_strength=0.42, sheen_weight=0.26,
                                         sheen_tint=(0.95, 0.90, 0.80))
        mat_sweater = make_wool_fabric_mat("Mat_Sweater_Maya", "knit_cream_color.png", "knit_cream_bump.png",
                                           uv_scale=5.0, bump_strength=0.32, sheen_weight=0.22,
                                           color_mult=(0.35, 0.25, 0.22))
        mat_pants = make_wool_fabric_mat("Mat_Pants_Maya", "wool_navy_color.png", "wool_navy_bump.png",
                                         uv_scale=8.0, bump_strength=0.16, sheen_weight=0.14,
                                         color_mult=(0.75, 0.82, 0.95))
        mat_shoe = make_simple_pbr("Mat_Shoe_Maya", (0.14, 0.072, 0.042), roughness=0.30, coat=0.4, noise_bump=0.05)
        mat_btn = make_simple_pbr("Mat_Btn_Maya", (0.08, 0.045, 0.025), roughness=0.22, coat=0.5)
        mat_nail = make_simple_pbr("Mat_Nail_Maya", (0.86, 0.68, 0.62), roughness=0.20, coat=0.5)

    head = build_head_and_neck(spec, collection, mat_skin)
    eyes, lids, lashes, brows = build_eyes_and_lids(spec, collection, mat_eye, mat_skin, mat_lash, mat_brow)
    ears = build_ears(spec, collection, mat_skin)
    hair, beard = build_hair(spec, collection, mat_hair)
    hands, nails, hand_joints = build_hands(spec, collection, mat_skin, mat_nail)
    coat, buttons = build_tailored_coat(spec, collection, mat_coat, mat_btn)
    scarf, sweater = build_scarf_and_sweater(spec, collection, mat_scarf, mat_sweater)
    pants, shoes = build_legs_and_shoes(spec, collection, mat_pants, mat_shoe)

    return {
        "spec": spec,
        "head": head,
        "eye_L": eyes[0],
        "eye_R": eyes[1],
        "lids": lids,
        "lashes": lashes,
        "brows": brows,
        "ears": ears,
        "hair": hair,
        "beard": beard,
        "hands": hands,
        "nails": nails,
        "hand_joints": hand_joints,
        "coat": coat,
        "buttons": buttons,
        "scarf": scarf,
        "sweater": sweater,
        "pants": pants,
        "shoes": shoes,
    }
