"""Nine cinematic cameras with subtle handheld breathing, dynamic target tracking,
and exact per-frame Depth-of-Field focus tracking onto eyes, hands, and faces."""
import math
import bpy
from mathutils import Vector
from config import SHOTS, TOTAL_FRAMES, FPS


def _clamp01(x):
    return 0.0 if x < 0.0 else (1.0 if x > 1.0 else x)


def _ss(a, b, x):
    t = _clamp01((x - a) / (b - a + 1e-9))
    return t * t * (3.0 - 2.0 * t)


def _bone_w(rig, bname, use_tail=False):
    pb = rig.pose.bones[bname]
    return rig.matrix_world @ (pb.tail if use_tail else pb.head)


def _handheld_drift(t_sec, amp=0.008, seed=0.0):
    """Organic low-frequency cinema handheld breathing micro-motion (never jittery!)."""
    return Vector((
        amp * (0.65 * math.sin(t_sec * 0.95 + seed) + 0.35 * math.sin(t_sec * 2.1 + seed * 1.7)),
        amp * 0.5 * math.cos(t_sec * 0.78 + seed * 2.3),
        amp * (0.70 * math.sin(t_sec * 1.25 + seed * 0.6) + 0.30 * math.cos(t_sec * 2.4 + seed)),
    ))


def build_and_animate_cameras(scene, rig_a, rig_m):
    """Create all 9 cameras & bake smooth camera motion + exact DoF focus distances."""
    cam_col = bpy.data.collections.new("Cameras")
    scene.collection.children.link(cam_col)

    cams = {}
    for sid, sname, f0, f1, cname, lens in SHOTS:
        cd = bpy.data.cameras.new(cname + "_Data")
        cd.lens = lens
        cd.sensor_width = 36.0
        cd.clip_start = 0.05
        cd.clip_end = 150.0
        cd.dof.use_dof = True
        cd.dof.aperture_blades = 7
        co = bpy.data.objects.new(cname, cd)
        cam_col.objects.link(co)
        cams[cname] = (co, cd, f0, f1, sid)

    # Pre-bind timeline camera markers cleanly for convenience AND allow explicit shot rendering
    scene.timeline_markers.clear()
    for sid, sname, f0, f1, cname, lens in SHOTS:
        m = scene.timeline_markers.new(f"M_{sid:02d}", frame=f0)
        m.camera = cams[cname][0]

    print("Animating 9 cinema cameras with exact tracked DoF...")

    for sid, sname, f0, f1, cname, lens in SHOTS:
        co, cd, _, _, _ = cams[cname]
        step = 1 if sid in (4, 5, 6, 7, 8) else 2
        frames = sorted(set(list(range(f0, f1 + 1, step)) + [f1]))
        for fr in frames:
            scene.frame_set(fr)
            bpy.context.view_layer.update()
            t_u = (fr - f0) / max(1, f1 - f0)
            t_sec = fr / FPS

            a_head = _bone_w(rig_a, "head") + Vector((0, 0, 0.08))
            a_chest = _bone_w(rig_a, "chest")
            a_handR = _bone_w(rig_a, "hand.R", use_tail=True)
            m_head = _bone_w(rig_m, "head") + Vector((0, 0, 0.07))
            m_chest = _bone_w(rig_m, "chest")
            m_handR = _bone_w(rig_m, "hand.R", use_tail=True)
            m_handL = _bone_w(rig_m, "hand.L", use_tail=True)
            hug_mid = 0.5 * (a_chest + m_chest)

            if sid == 1:
                # Shot 1: Wide Establishing — slow push-in past Arthur & bouquet toward Arrivals sign, FIDS & sliding doors!
                loc = Vector((2.45, -2.75, 1.54)).lerp(Vector((1.95, -2.05, 1.50)), _ss(0, 1, t_u))
                tgt = Vector((-0.18, 4.40, 1.72)).lerp(Vector((-0.12, 4.95, 1.66)), _ss(0, 1, t_u))
                fstop = 4.0
                focus_pt = Vector((-0.45, 0.65, 1.45)).lerp(Vector((0.0, 5.6, 1.55)), _ss(0.45, 0.95, t_u))
                loc += _handheld_drift(t_sec, 0.005, 1.1)

            elif sid == 2:
                # Shot 2: Close-Up on Arthur Searching -> Breathless Recognition!
                loc = Vector((0.36, 1.78, 1.66)).lerp(Vector((0.24, 1.60, 1.64)), _ss(0, 1, t_u))
                tgt = a_head + Vector((0.02, 0.04, -0.02))
                fstop = 2.0
                focus_pt = a_head + Vector((0.0, 0.06, 0.0))
                loc += _handheld_drift(t_sec, 0.006, 2.3)

            elif sid == 3:
                # Shot 3: Medium Reverse on Maya Emerging Through Doors -> Spots Him -> Drops Suitcase -> Runs!
                loc = Vector((-0.72, 2.45, 1.46)).lerp(Vector((-0.92, 1.95, 1.38)), _ss(0, 1, t_u))
                tgt = m_head + Vector((-0.02, 0.0, -0.14))
                fstop = 2.4
                focus_pt = m_head
                loc += _handheld_drift(t_sec, 0.007, 3.7)

            elif sid == 4:
                # Shot 4: Side Tracking Two-Shot — starts wide (X=3.45) framing BOTH Arthur+bouquet & Maya sprinting,
                # pushing smoothly in to X=2.48 right onto the full-body impact & back-step!
                mid_x = 0.5 * (a_chest.x + m_chest.x)
                mid_y = 0.5 * (a_chest.y + m_chest.y)
                loc = Vector((3.42 - 0.92 * _ss(0, 1, t_u), mid_y + 0.08, 1.34 - 0.04 * _ss(0, 1, t_u)))
                tgt = Vector((mid_x, mid_y, 1.26))
                fstop = 2.8
                focus_pt = Vector((mid_x, mid_y, 1.32))
                loc += _handheld_drift(t_sec, 0.008, 4.9)

            elif sid == 5:
                # Shot 5: Medium-Tight Orbit Arc — full cinema headroom for Arthur's head resting on Maya's hair + both arms!
                ang = math.radians(-30.0 + 66.0 * _ss(0.0, 1.0, t_u))
                rad = 2.28 - 0.22 * _ss(0.0, 1.0, t_u)
                loc = Vector((hug_mid.x + rad * math.cos(ang),
                              hug_mid.y + rad * math.sin(ang),
                              1.48 - 0.04 * _ss(0.0, 1.0, t_u)))
                tgt = hug_mid + Vector((0.0, 0.0, 0.24))
                fstop = 2.6
                focus_pt = hug_mid + Vector((0.0, 0.0, 0.22))
                loc += _handheld_drift(t_sec, 0.006, 5.5)

            elif sid == 6:
                # Shot 6: Intimate Close-Up on Arthur's Weathered Hand Clenching & Creasing Maya's Honey-Gold Wool Back!
                push = _ss(0.0, 1.0, t_u)
                loc = a_handR + Vector((0.28 - 0.08 * push, 1.28 - 0.14 * push, 0.04 + 0.02 * push))
                tgt = a_handR + Vector((-0.02, -0.02, -0.01))
                fstop = 2.8
                focus_pt = a_handR
                loc += _handheld_drift(t_sec, 0.0035, 6.2)

            elif sid == 7:
                # Shot 7: THE EMOTIONAL CENTERPIECE — Maya's full closed-eye face pressing snugly into Arthur's burgundy knit scarf
                # & collar, while Arthur's cheek & silver beard rest tenderly against her dark hair!
                push = _ss(0.0, 1.0, t_u)
                face_mid = m_head.lerp(a_head, 0.34)
                loc = face_mid + Vector((-1.18 + 0.12 * push, -0.34 + 0.08 * push, 0.10 - 0.02 * push))
                tgt = face_mid + Vector((0.04, 0.03, -0.02))
                fstop = 2.6
                focus_pt = m_head + Vector((-0.02, -0.02, 0.0))
                loc += _handheld_drift(t_sec, 0.0035, 7.8)

            elif sid == 8:
                # Shot 8: Reverse Tight — Maya's Hands Clutching & Creasing Arthur's Navy Wool Back + Arthur's Profile Above!
                push = _ss(0.0, 1.0, t_u)
                hands_mid = 0.55 * m_handR + 0.45 * m_handL
                look_mid = hands_mid.lerp(a_head, 0.34)
                loc = look_mid + Vector((-0.55 + 0.14 * push, -1.38 + 0.10 * push, 0.10 - 0.03 * push))
                tgt = look_mid + Vector((0.02, 0.02, 0.04))
                fstop = 2.8
                focus_pt = hands_mid
                loc += _handheld_drift(t_sec, 0.004, 8.4)

            else:  # sid == 9
                # Shot 9: Slow Graceful Wide Pull-Back Finale — Holding on, bouquet at feet, suitcase behind, glowing airport!
                p_u = _ss(0.0, 1.0, t_u)
                loc = Vector((1.18, -0.58, 1.34)).lerp(Vector((2.65, -2.95, 1.66)), p_u)
                tgt = (hug_mid + Vector((0.0, 0.0, 0.08))).lerp(Vector((-0.22, 1.45, 1.28)), p_u)
                fstop = 2.8 + 1.2 * p_u
                focus_pt = hug_mid + Vector((0.0, 0.0, 0.10))
                loc += _handheld_drift(t_sec, 0.005, 9.1)

            co.location = loc
            d = tgt - loc
            co.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
            cd.dof.focus_distance = max(0.25, (focus_pt - loc).length)
            cd.dof.aperture_fstop = fstop

            co.keyframe_insert(data_path="location", frame=fr)
            co.keyframe_insert(data_path="rotation_euler", frame=fr)
            cd.dof.keyframe_insert(data_path="focus_distance", frame=fr)
            cd.dof.keyframe_insert(data_path="aperture_fstop", frame=fr)

    scene.camera = cams[SHOTS[0][4]][0]
    return cams
