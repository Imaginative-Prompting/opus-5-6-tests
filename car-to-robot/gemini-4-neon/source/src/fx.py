"""Procedural cinematic physical FX:
  - High-velocity ballistic emissive metal spark streaks (with gravity & asphalt bounce!)
    at mechanical lock-in beats (F128 ankle lock, F212 chest lock, F226 shoulder/wing lock, F296 footstomp!)
  - Crisp translucent liquid water-spray droplets (clear glass refraction catching streetlamps!)
    splashing radially off the wet puddle on the Frame 296 20-ton footstomp (ZERO opaque mist blobs!)
"""

import math
import random
import bpy
import bmesh
from mathutils import Vector, Euler

from src.rig_and_anim import HERO_YAW_DEG, FPS


def _create_streak_mesh(name, length=0.14, radius=0.008):
    """Build a crisp tapered ballistic streak aligned along local +Z."""
    mesh = bpy.data.meshes.new(name + "_m")
    bm = bmesh.new()
    v_bot = bm.verts.new((0.0, 0.0, -length * 0.5))
    v_top = bm.verts.new((0.0, 0.0, length * 0.5))
    ring = []
    for k in range(6):
        a = 2.0 * math.pi * k / 6.0
        ring.append(bm.verts.new((radius * math.cos(a), radius * math.sin(a), 0.0)))
    for k in range(6):
        kn = (k + 1) % 6
        bm.faces.new((v_bot, ring[kn], ring[k]))
        bm.faces.new((v_top, ring[k], ring[kn]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    for f in bm.faces:
        f.smooth = True
    bm.to_mesh(mesh)
    bm.free()
    return mesh


def _spawn_ballistic_burst(prefix, origin_world, start_frame, n_parts, speed_range,
                           up_bias, lifetime_frames, mat, col, seed,
                           length=0.16, radius=0.007, bounce=0.42, spawn_rad=0.14):
    """Spawn gravity-driven ballistic streaks (sparks or glossy water-spray droplets!)
    that orient along instantaneous velocity and bounce cleanly off the wet asphalt."""
    rng = random.Random(seed)
    base_mesh = _create_streak_mesh(f"{prefix}_proto", length=length, radius=radius)
    g = 9.81
    dt = 1.0 / float(FPS)

    for i in range(n_parts):
        obj = bpy.data.objects.new(f"{prefix}_{i}", base_mesh)
        col.objects.link(obj)
        obj.data.materials.append(mat)
        obj.rotation_mode = 'QUATERNION'

        az = rng.uniform(0.0, 2.0 * math.pi)
        spd = rng.uniform(speed_range[0], speed_range[1])
        vz0 = rng.uniform(up_bias[0], up_bias[1])
        vx0 = spd * math.cos(az)
        vy0 = spd * math.sin(az)

        life = rng.randint(max(6, lifetime_frames - 4), lifetime_frames + 6)
        r_off = rng.uniform(0.02, spawn_rad)
        p = Vector(origin_world) + Vector((r_off * math.cos(az), r_off * math.sin(az), rng.uniform(0.01, 0.07)))
        v = Vector((vx0, vy0, vz0))

        obj.location = p
        obj.scale = (0.0001, 0.0001, 0.0001)
        obj.keyframe_insert("location", frame=max(1, start_frame - 1))
        obj.keyframe_insert("scale", frame=max(1, start_frame - 1))

        for step in range(life + 1):
            f = start_frame + step
            if step > 0:
                v.z -= g * dt
                v *= 0.96
                p = p + v * dt
                if p.z < 0.015:
                    p.z = 0.015
                    if bounce > 0.0:
                        v.z = abs(v.z) * bounce
                        v.x *= 0.72
                        v.y *= 0.72
                    else:
                        # Water droplet lands and vanishes back into puddle!
                        v *= 0.05

            u = step / float(life)
            vdir = v.normalized() if v.length > 0.05 else Vector((0, 0, 1))
            q = Vector((0, 0, 1)).rotation_difference(vdir)

            sc_len = max(0.0005, (1.0 - u) * min(2.4, 0.35 + v.length * 0.19))
            sc_rad = max(0.0005, (1.0 - u * u) * 1.05)

            obj.location = p
            obj.rotation_quaternion = q
            obj.scale = (sc_rad, sc_rad, sc_len)
            obj.keyframe_insert("location", frame=f)
            obj.keyframe_insert("rotation_quaternion", frame=f)
            obj.keyframe_insert("scale", frame=f)

        obj.scale = (0.0001, 0.0001, 0.0001)
        obj.keyframe_insert("scale", frame=start_frame + life + 1)


def build_all_fx(scene, mats):
    """Build all timed ballistic metal spark bursts & glossy footstomp puddle spray FX."""
    fx_col = bpy.data.collections.new("FX")
    scene.collection.children.link(fx_col)

    hero_rot = Euler((0.0, 0.0, math.radians(HERO_YAW_DEG)), 'XYZ').to_matrix()

    # 1. F128: Feet/Ankles planting & locking onto wet asphalt!
    p_fl = hero_rot @ Vector((-0.62, -0.44, 0.14))
    p_fr = hero_rot @ Vector(( 0.62, -0.44, 0.14))
    _spawn_ballistic_burst("Spark_FootL", p_fl, 128, 10, (2.2, 5.4), (1.0, 3.0), 16, mats["spark_emissive"], fx_col, 101)
    _spawn_ballistic_burst("Spark_FootR", p_fr, 130, 10, (2.2, 5.4), (1.0, 3.0), 16, mats["spark_emissive"], fx_col, 102)

    # 2. F212: Chest & Split Hood locking around blazing cyan Power Core!
    p_chest = hero_rot @ Vector((0.0, 0.38, 4.10))
    _spawn_ballistic_burst("Spark_Chest", p_chest, 212, 14, (2.4, 5.6), (0.6, 3.2), 18, mats["spark_emissive"], fx_col, 201)

    # 3. F226: Shoulder pauldrons & scissor-door wings snapping into place!
    p_sh_l = hero_rot @ Vector((-1.10, 0.0, 4.65))
    p_sh_r = hero_rot @ Vector(( 1.10, 0.0, 4.65))
    _spawn_ballistic_burst("Spark_ShL", p_sh_l, 224, 8, (2.0, 4.8), (0.5, 2.5), 15, mats["spark_emissive"], fx_col, 301)
    _spawn_ballistic_burst("Spark_ShR", p_sh_r, 226, 8, (2.0, 4.8), (0.5, 2.5), 15, mats["spark_emissive"], fx_col, 302)

    # 4. F296: MASSIVE 20-TON RIGHT-FOOT STOMP IMPACT ON WET ASPHALT!
    # 36 blazing golden asphalt-bouncing sparks + 44 crisp glassy translucent water-spray streaks!
    p_stomp = hero_rot @ Vector((0.72, 0.34, 0.04))
    _spawn_ballistic_burst(
        "Spark_Stomp", p_stomp, 296, 36, (3.4, 8.8), (1.4, 4.8), 22,
        mats["spark_emissive"], fx_col, 401, length=0.18, radius=0.008, bounce=0.45, spawn_rad=0.28
    )
    _spawn_ballistic_burst(
        "Spray_Stomp", p_stomp, 296, 44, (2.2, 6.2), (1.8, 5.2), 16,
        mats["headlight_lens"], fx_col, 402, length=0.14, radius=0.016, bounce=0.0, spawn_rad=0.38
    )

    return fx_col
