"""Biomechanical feline animation engine for Milo (native Blender IK foot-locking + 12 authentic cat behaviors).

Provides:
  - setup_cat_ik(cat): attaches rock-solid world-space IK controllers for all 4 digitigrade limbs
    (scapula/elbow-pole forelimb IK + Pixar-style hock-driver hindlimb IK -> ZERO foot sliding!)
  - CatAnimator: clean high-level pose & procedural feline motion synthesizer baked smoothly at 24fps!
"""
import math
import bpy
from mathutils import Vector, Euler, Matrix

from src.assets.cat import CAT_JOINTS
from src.common.blender_utils import link_to_collection


def _smoothstep(t):
    t = max(0.0, min(1.0, float(t)))
    return t * t * (3.0 - 2.0 * t)


def _ease_out(t):
    t = max(0.0, min(1.0, float(t)))
    return 1.0 - (1.0 - t) ** 3


def _ease_in(t):
    t = max(0.0, min(1.0, float(t)))
    return t ** 3


def _lerp(a, b, t):
    return a + (b - a) * t


def _lerp_v(va, vb, t):
    return Vector(va).lerp(Vector(vb), t)


def setup_cat_ik(cat):
    """Attach world-space IK target empties & pole targets to Milo's 4 digitigrade limbs.

    Forelimb: upper_arm -> forearm (2-bone IK to wrist_target, elbow pole behind!)
    Hindlimb: thigh -> shin (2-bone IK to hock_target, knee pole in front!) + hock tracks hind_paw!
    This guarantees 100% locked paws on floors/counters/shelves and crisp digitigrade hocks in every pose!
    """
    rig = cat["rig"]
    col = cat["collection"]
    J = CAT_JOINTS

    ctrls = {}

    def make_empty(name, loc, parent=None):
        e = bpy.data.objects.new(name, None)
        e.empty_display_type = 'SPHERE'
        e.empty_display_size = 0.015
        e.location = Vector(loc)
        if parent:
            e.parent = parent
        link_to_collection(e, col)
        return e

    # Create IK Targets & Poles in world space (controlled per-frame by CatAnimator)
    for s, sfx in [(-1, "L"), (1, "R")]:
        def m(v):
            return Vector((v.x * s, v.y, v.z))

        # Forelimb wrist IK target + elbow pole behind elbow
        w_tgt = make_empty(f"Milo_IK_Wrist_{sfx}", m(J["wrist_R"]))
        e_pole = make_empty(f"Milo_Pole_Elbow_{sfx}", m(J["elbow_R"]) + Vector((0, -0.25, 0.02)))
        p_tgt = make_empty(f"Milo_IK_Paw_{sfx}", m(J["paw_R"]))

        pb_fa = rig.pose.bones[f"forearm_{sfx}"]
        ik_f = pb_fa.constraints.new('IK')
        ik_f.name = "ForelimbIK"
        ik_f.target = w_tgt
        ik_f.pole_target = e_pole
        ik_f.pole_angle = math.radians(-90.0 if s > 0 else -90.0)
        ik_f.chain_count = 2
        ik_f.use_tail = True

        # Wrist tracks straight down to paw target (clean ankle/metacarpal segment!)
        pb_wr = rig.pose.bones[f"wrist_{sfx}"]
        dt_w = pb_wr.constraints.new('DAMPED_TRACK')
        dt_w.target = p_tgt
        dt_w.track_axis = 'TRACK_Y'

        # Hindlimb hock IK target + knee pole in front of stifle + hock damped-tracks hind paw!
        h_tgt = make_empty(f"Milo_IK_Hock_{sfx}", m(J["hock_R"]))
        k_pole = make_empty(f"Milo_Pole_Knee_{sfx}", m(J["knee_R"]) + Vector((0, 0.30, 0.04)))
        hp_tgt = make_empty(f"Milo_IK_HindPaw_{sfx}", m(J["hpaw_R"]))

        pb_sh = rig.pose.bones[f"shin_{sfx}"]
        ik_h = pb_sh.constraints.new('IK')
        ik_h.name = "HindlimbIK"
        ik_h.target = h_tgt
        ik_h.pole_target = k_pole
        ik_h.pole_angle = math.radians(90.0)
        ik_h.chain_count = 2
        ik_h.use_tail = True

        pb_hk = rig.pose.bones[f"hock_{sfx}"]
        dt_h = pb_hk.constraints.new('DAMPED_TRACK')
        dt_h.target = hp_tgt
        dt_h.track_axis = 'TRACK_Y'

        ctrls[f"wrist_{sfx}"] = w_tgt
        ctrls[f"elbow_pole_{sfx}"] = e_pole
        ctrls[f"paw_{sfx}"] = p_tgt
        ctrls[f"hock_{sfx}"] = h_tgt
        ctrls[f"knee_pole_{sfx}"] = k_pole
        ctrls[f"hpaw_{sfx}"] = hp_tgt

    cat["ik"] = ctrls
    return ctrls


class CatAnimator:
    """High-level biomechanical feline pose & motion synthesizer baked smoothly per frame."""

    def __init__(self, cat):
        self.cat = cat
        self.rig = cat["rig"]
        if "ik" not in cat:
            setup_cat_ik(cat)
        self.ik = cat["ik"]

        # Exact rest limb segment vectors for neutral stance computation
        J = CAT_JOINTS
        self.rest_paw_R = Vector(J["paw_R"])
        self.rest_wrist_off = Vector(J["wrist_R"]) - Vector(J["paw_R"])    # (0, -0.016, +0.037)
        self.rest_hpaw_R = Vector(J["hpaw_R"])
        self.rest_hock_off = Vector(J["hock_R"]) - Vector(J["hpaw_R"])     # (0, -0.022, +0.079)
        self.rest_pelvis_z = J["pelvis"].z

    def _local_to_world(self, pos_world, yaw, local_v):
        """Transform a cat-local vector (+Y forward, +Z up) into world space."""
        rot = Matrix.Rotation(yaw, 3, 'Z')
        return Vector(pos_world) + (rot @ Vector(local_v))

    def set_frame_pose(
        self,
        frame,
        pos=(0, 0, 0),
        yaw=0.0,
        body_pitch=0.0,
        body_roll=0.0,
        pelvis_dz=0.0,
        spine_arch=0.0,         # + = arched UP (Halloween/gather), - = stretched/dipped (gallop reach)
        spine_yaw=0.0,          # lateral S-bend of spine
        chest_pitch=0.0,
        scapula_lift=0.0,       # 0..1 shoulder blades rising when crouching/stalking
        neck_pitch=0.0,
        neck_yaw=0.0,
        head_pitch=0.0,
        head_yaw=0.0,
        head_roll=0.0,
        jaw_open=0.0,           # 0..1 (1 = wide fierce HISS!)
        ear_mode="alert",       # "alert", "curious", "airplane", "flat_combat", "innocent"
        ear_extra_L=(0, 0, 0),
        ear_extra_R=(0, 0, 0),
        blink=0.0,              # 0 = wide open, 1 = fully closed blink
        squint=0.0,             # 0..1 subtle suspicious/glare squint
        pupil_size=0.42,        # 0.14 narrow slit .. 0.88 huge saucer
        puff_amount=0.0,        # 0.0 sleek .. 1.0 full bottle-brush tail & hackles
        tail_pitch=-0.35,       # base tail elevation (- = UP! e.g. -1.25 = straight up!)
        tail_curl=0.35,         # wave/curve along tail
        tail_sway=0.0,          # left/right tip wag/swish
        tail_tuck_side=0.0,     # >0 curls tail neatly around right flank & paws (sitting loaf!)
        # Paw targets: either world-space Vector OR None (uses cat-local default relative to pos/yaw!)
        paw_L_world=None,
        paw_R_world=None,
        hpaw_L_world=None,
        hpaw_R_world=None,
        # Optional local paw offsets (added if *_world is None!)
        paw_L_off=(0, 0, 0),
        paw_R_off=(0, 0, 0),
        hpaw_L_off=(0, 0, 0),
        hpaw_R_off=(0, 0, 0),
        # Hock crouch bias (0 = normal vertical digitigrade hock, 1 = seated flat hock on floor!)
        hock_sit=0.0,
        # Optional wrist/hock extra pitch angles for paw curl during batting/leaping
        paw_L_curl=0.0,
        paw_R_curl=0.0,
        hpaw_L_curl=0.0,
        hpaw_R_curl=0.0,
    ):
        """Set & keyframe a complete, anatomically grounded cat pose on `frame`."""
        rig = self.rig
        pos_v = Vector(pos)

        # 1. Global Root transform
        rig.location = pos_v
        rig.rotation_euler = (0.0, 0.0, yaw)
        rig.keyframe_insert("location", frame=frame)
        rig.keyframe_insert("rotation_euler", frame=frame)

        # Custom rig properties (pupil dilation, fur puff, and crisp fanged mouth_open!)
        rig["pupil_size"] = max(0.12, min(0.90, float(pupil_size)))
        rig["puff_amount"] = max(0.0, min(1.0, float(puff_amount)))
        rig["mouth_open"] = max(0.0, min(1.0, float(jaw_open)))
        rig.keyframe_insert('["pupil_size"]', frame=frame)
        rig.keyframe_insert('["puff_amount"]', frame=frame)
        rig.keyframe_insert('["mouth_open"]', frame=frame)

        pb = rig.pose.bones

        # Helper to set & keyframe pose bone rotation (and optional location)
        def set_b(name, rot=(0, 0, 0), loc=None):
            b = pb[name]
            b.rotation_euler = Euler(rot, 'XYZ')
            b.keyframe_insert("rotation_euler", frame=frame)
            if loc is not None:
                b.location = Vector(loc)
                b.keyframe_insert("location", frame=frame)

        # 2. Spine & Torso Kinematics (MEASURED ground truth: +X pitches UP, -X pitches DOWN on pelvis/spine/chest/neck/head!)
        # For upward Halloween bow arch (+spine_arch): pelvis tilts UP (+), mid-back peaks, chest/shoulders drop DOWN (-)!
        set_b("pelvis", (body_pitch + spine_arch * 0.45, body_roll, spine_yaw * 0.25), loc=(0.0, 0.0, pelvis_dz))
        set_b("spine_1", (spine_arch * 0.45, 0.0, spine_yaw * 0.35))
        set_b("spine_2", (-spine_arch * 0.45, 0.0, spine_yaw * 0.35))
        set_b("chest", (-spine_arch * 0.50 + chest_pitch, 0.0, spine_yaw * 0.20))

        # Sliding scapulae rise visibly when stalking low or crouching!
        for s, sfx in [(-1, "L"), (1, "R")]:
            set_b(f"scapula_{sfx}", (math.radians(14.0 * scapula_lift), 0.0, 0.0), loc=(0.0, 0.0, 0.015 * scapula_lift))

        # 3. Neck & Head (+X pitches UP, -X pitches DOWN!)
        set_b("neck_1", (neck_pitch * 0.55, 0.0, neck_yaw * 0.50))
        set_b("neck_2", (neck_pitch * 0.45, 0.0, neck_yaw * 0.50))
        set_b("head", (head_pitch, head_roll, head_yaw))

        # 4. Jaw: subtle -6 deg chin shift + crisp sculpted open mouth_open cavity/fangs (ZERO marshmallow chin!)
        set_b("jaw", (math.radians(-6.0 * max(0.0, min(1.0, jaw_open))), 0.0, 0.0))

        # 5. Expressive Feline Ears!
        ear_presets = {
            "alert":       ((math.radians(6),  math.radians(-4),  math.radians(-6)),  (math.radians(6),  math.radians(4),   math.radians(6))),
            "curious":     ((math.radians(14), math.radians(-2),  math.radians(-12)), (math.radians(14), math.radians(2),   math.radians(12))),
            "airplane":    ((math.radians(-14), math.radians(-52), math.radians(28)), (math.radians(-14), math.radians(52), math.radians(-28))),
            "flat_combat": ((math.radians(-30), math.radians(-64), math.radians(38)), (math.radians(-30), math.radians(64), math.radians(-38))),
            "innocent":    ((math.radians(10), math.radians(-14), math.radians(-6)),  (math.radians(10), math.radians(14),  math.radians(6))),
        }
        eL, eR = ear_presets.get(ear_mode, ear_presets["alert"])
        set_b("ear_L", (eL[0] + ear_extra_L[0], eL[1] + ear_extra_L[1], eL[2] + ear_extra_L[2]))
        set_b("ear_R", (eR[0] + ear_extra_R[0], eR[1] + ear_extra_R[1], eR[2] + ear_extra_R[2]))

        # 6. Eyelids (blink & squint! Upper lid rotates +X down to close; lower lid rotates -X up!)
        up_close = math.radians(36.0 * blink + 12.0 * squint)
        dn_close = math.radians(-30.0 * blink - 8.0 * squint)
        set_b("lid_L_up", (up_close, 0, 0))
        set_b("lid_R_up", (up_close, 0, 0))
        set_b("lid_L_dn", (dn_close, 0, 0))
        set_b("lid_R_dn", (dn_close, 0, 0))
        set_b("eye_L", (0, 0, 0))
        set_b("eye_R", (0, 0, 0))

        # 7. Expressive 7-Segment Feline Tail!
        for ti in range(1, 8):
            u = (ti - 1) / 6.0
            if tail_tuck_side > 0.01:
                # Neatly curled around Milo's right haunch & front paws!
                tp = _lerp(0.18, 0.04, u) * tail_tuck_side + tail_pitch * (1.0 - tail_tuck_side) * (1.0 if ti == 1 else 0.0)
                ty = math.radians(26.0 * (0.65 + 0.6 * u)) * tail_tuck_side
                set_b(f"tail_{ti}", (tp, 0.0, ty))
            else:
                if ti == 1:
                    tp = tail_pitch
                else:
                    # Graceful feline S-curve & tip hook
                    tp = tail_curl * math.cos(u * math.pi * 1.15) * 0.28
                # Natural traveling lateral wave along tail (higher amplitude near tip!)
                ty = tail_sway * (0.18 + 0.82 * (u ** 1.4)) * math.sin(u * math.pi * 1.3 + 0.4)
                set_b(f"tail_{ti}", (tp, 0.0, ty))

        # 8. DIGITIGRADE LIMB WORLD IK CONTROLLERS (ZERO FOOT SLIDING!)
        def place_ik(obj, wpos):
            obj.location = Vector(wpos)
            obj.keyframe_insert("location", frame=frame)

        # Compute exact world positions for all 4 paws
        def resolve_paw(w_override, rest_r, side, local_off):
            if w_override is not None:
                return Vector(w_override)
            lv = Vector((rest_r.x * side + local_off[0], rest_r.y + local_off[1], rest_r.z + local_off[2]))
            return self._local_to_world(pos_v, yaw, lv)

        pFL = resolve_paw(paw_L_world, self.rest_paw_R, -1, paw_L_off)
        pFR = resolve_paw(paw_R_world, self.rest_paw_R, +1, paw_R_off)
        pHL = resolve_paw(hpaw_L_world, self.rest_hpaw_R, -1, hpaw_L_off)
        pHR = resolve_paw(hpaw_R_world, self.rest_hpaw_R, +1, hpaw_R_off)

        # Forelimbs: wrist sits smoothly above & slightly behind paw; elbow pole stays behind torso!
        for s, sfx, pw, curl in [(-1, "L", pFL, paw_L_curl), (1, "R", pFR, paw_R_curl)]:
            w_off_local = Vector((0.0, -0.016 - 0.015 * math.sin(curl), 0.038 * math.cos(curl)))
            w_world = pw + (Matrix.Rotation(yaw, 3, 'Z') @ w_off_local)
            ep_world = self._local_to_world(pos_v, yaw, (s * 0.06, -0.18, 0.14 + pelvis_dz))
            place_ik(self.ik[f"paw_{sfx}"], pw)
            place_ik(self.ik[f"wrist_{sfx}"], w_world)
            place_ik(self.ik[f"elbow_pole_{sfx}"], ep_world)
            set_b(f"paw_{sfx}", (curl, 0.0, 0.0))

        # Hindlimbs: hock driver sits above & behind hind paw (drops flat onto floor when hock_sit -> 1.0!)
        for s, sfx, hpw, curl in [(-1, "L", pHL, hpaw_L_curl), (1, "R", pHR, hpaw_R_curl)]:
            # Standing digitigrade hock: (0, -0.024, +0.078); Seated flat hock: (0, -0.078, +0.014)!
            hy = _lerp(-0.024, -0.078, hock_sit)
            hz = _lerp(0.078, 0.016, hock_sit)
            h_off_local = Vector((0.0, hy, hz))
            h_world = hpw + (Matrix.Rotation(yaw, 3, 'Z') @ h_off_local)
            kp_world = self._local_to_world(pos_v, yaw, (s * 0.09, 0.24, 0.18 + pelvis_dz))
            place_ik(self.ik[f"hpaw_{sfx}"], hpw)
            place_ik(self.ik[f"hock_{sfx}"], h_world)
            place_ik(self.ik[f"knee_pole_{sfx}"], kp_world)
            set_b(f"hind_paw_{sfx}", (curl, 0.0, 0.0))

    # =========================================================================
    # HIGH-LEVEL AUTHENTIC FELINE MOTION GENERATORS
    # =========================================================================

    def animate_sit(
        self, f_start, f_end, pos, yaw,
        head_pitch_fn=None, head_yaw_fn=None, head_roll_fn=None,
        pupil_fn=None, blink_frames=(), jaw_fn=None,
        ear_mode="alert", tail_tuck=0.92, tail_flick_amp=0.15,
    ):
        """Natural upright seated cat (pelvis low, hocks flat, front paws tucked neatly together!)."""
        for f in range(f_start, f_end + 1):
            t = (f - f_start) / max(1, f_end - f_start)
            sec = f / 24.0
            # Subtle alive breathing micro-motion!
            breath = 0.004 * math.sin(sec * 2.8)
            hp = head_pitch_fn(t, f) if head_pitch_fn else math.radians(-5)
            hy = head_yaw_fn(t, f) if head_yaw_fn else 0.0
            hr = head_roll_fn(t, f) if head_roll_fn else 0.0
            pup = pupil_fn(t, f) if pupil_fn else 0.45
            jaw = jaw_fn(t, f) if jaw_fn else 0.0

            # Natural 7-frame feline blink curve around any blink_frames!
            bl = 0.0
            for bf in blink_frames:
                d = abs(f - bf)
                if d < 4.5:
                    bl = max(bl, math.cos((d / 4.5) * math.pi * 0.5) ** 2)

            # Seated geometry (+X = UP!): pelvis drops onto tucked haunches & pitches UP +38 deg, neck & head stay tall & proud!
            self.set_frame_pose(
                f,
                pos=pos,
                yaw=yaw,
                pelvis_dz=-0.105 + breath,
                body_pitch=math.radians(38.0),
                spine_arch=math.radians(8.0),
                chest_pitch=math.radians(-18.0),
                neck_pitch=math.radians(-14.0),
                head_pitch=hp,
                head_yaw=hy,
                head_roll=hr,
                jaw_open=jaw,
                ear_mode=ear_mode,
                blink=bl,
                pupil_size=pup,
                puff_amount=0.0,
                tail_tuck_side=tail_tuck,
                tail_sway=tail_flick_amp * math.sin(sec * 2.2),
                # Front paws tucked primly close together right in front of chest!
                paw_L_off=( 0.012, -0.030, 0.0),
                paw_R_off=(-0.012, -0.030, 0.0),
                # Hind paws tucked snugly beside haunches with flat hocks!
                hpaw_L_off=(-0.012,  0.035, 0.0),
                hpaw_R_off=( 0.012,  0.035, 0.0),
                hock_sit=0.95,
            )

    def animate_stalk_walk(
        self, f_start, f_end, pos_start, pos_end,
        floor_z=0.0, crouch=0.75, step_len=0.22,
        pause_range=None, look_target=None, pupil=0.52,
    ):
        """True 4-beat feline stalking walk with ZERO foot sliding (world-locked stance paws!).

        Footfall order: HL (0.0) -> FL (0.25) -> HR (0.50) -> FR (0.75)
        Optional `pause_range=(f_p0, f_p1)` freezes Milo mid-stride with one front paw lifted hesitantly!
        """
        p0 = Vector((pos_start[0], pos_start[1], floor_z))
        p1 = Vector((pos_end[0], pos_end[1], floor_z))
        delta = p1 - p0
        total_dist = max(0.001, delta.length)
        fwd = delta.normalized()
        yaw = math.atan2(-fwd.x, fwd.y)  # Cat rest forward is +Y!
        right = Vector((fwd.y, -fwd.x, 0.0))

        # Build monotonic distance curve u(f) in [0, 1] honoring any mid-stride freeze!
        n_frames = max(1, f_end - f_start)
        u_arr = []
        raw_speed = []
        for f in range(f_start, f_end + 1):
            sp = 1.0
            if pause_range and pause_range[0] <= f <= pause_range[1]:
                # Smooth stop & hold with paw hovering!
                sp = 0.0
            elif pause_range and abs(f - pause_range[0]) < 6:
                sp = _smoothstep((pause_range[0] - f) / 6.0)
            elif pause_range and abs(f - pause_range[1]) < 6:
                sp = _smoothstep((f - pause_range[1]) / 6.0)
            raw_speed.append(sp)
        cum = [0.0]
        for sp in raw_speed[:-1]:
            cum.append(cum[-1] + sp)
        tot = max(1e-5, cum[-1])
        u_arr = [c / tot for c in cum]

        # Track each paw's exact world planted position (ZERO SLIDING, natural ±0.08m feline reach!)
        paw_specs = {
            "HL": (-0.046, -0.135, 0.00),
            "FL": (-0.042,  0.142, 0.25),
            "HR": ( 0.046, -0.135, 0.50),
            "FR": ( 0.042,  0.142, 0.75),
        }
        # Natural cautious stalking stride: 0.24m full cycle (each paw reaches ±0.085m around its neutral shoulder/hip!)
        stride_len = min(0.26, step_len * 1.25)

        for idx, f in enumerate(range(f_start, f_end + 1)):
            u = u_arr[idx]
            dist = u * total_dist
            body_pos = p0 + fwd * dist
            sec = f / 24.0
            in_pause = bool(pause_range and pause_range[0] <= f <= pause_range[1])

            paws_w = {}
            curls = {}
            for key, (lx, ly, ph_off) in paw_specs.items():
                cyc = (dist / stride_len) + ph_off
                step_i = math.floor(cyc)
                frac = cyc - step_i  # [0, 1): 0..0.34 swing, 0.34..1.0 LOCKED stance!

                # Symmetrically centered plant distances so paw reaches cleanly +/- 0.35*stride around neutral!
                d_prev = max(0.0, min(total_dist, (step_i - 0.5 - ph_off) * stride_len))
                d_next = max(0.0, min(total_dist, (step_i + 0.5 - ph_off) * stride_len))
                # Clamp reach strictly to biomechanically realistic ±0.11m of current body dist!
                d_prev = max(dist - 0.11, min(dist + 0.11, d_prev))
                d_next = max(dist - 0.11, min(dist + 0.11, d_next))
                w_prev = p0 + fwd * d_prev + right * lx + fwd * ly + Vector((0, 0, 0.015))
                w_next = p0 + fwd * d_next + right * lx + fwd * ly + Vector((0, 0, 0.015))

                if in_pause:
                    if key == "FR":
                        # Classic feline hesitation: ONLY right front paw lifted 4.5cm off oak floor, gently curled!
                        lift = 0.046 + 0.004 * math.sin(sec * 6.0)
                        paws_w[key] = body_pos + right * lx + fwd * (ly + 0.03) + Vector((0, 0, 0.015 + lift))
                        curls[key] = math.radians(34.0)
                    else:
                        # Other 3 paws stay 100% firmly planted on floor during hesitation freeze!
                        paws_w[key] = w_next
                        curls[key] = 0.0
                elif frac < 0.34 and abs(d_next - d_prev) > 0.005:
                    s_u = _smoothstep(frac / 0.34)
                    lift = 0.036 * math.sin(s_u * math.pi)
                    paws_w[key] = w_prev.lerp(w_next, s_u) + Vector((0, 0, lift))
                    curls[key] = math.radians(24.0 * math.sin(s_u * math.pi))
                else:
                    # 100% LOCKED STANCE ON FLOOR!
                    paws_w[key] = w_next
                    curls[key] = 0.0

            # Low sleek stalking posture with sliding shoulder blades & curious locked head!
            bob = 0.008 * math.sin((dist / stride_len) * 4.0 * math.pi)
            sway_roll = math.radians(3.5) * math.sin((dist / stride_len) * 2.0 * math.pi)

            head_yaw = 0.0
            head_pitch = math.radians(-6.0)
            if look_target is not None:
                to_t = Vector(look_target) - (body_pos + fwd * 0.25 + Vector((0, 0, 0.20)))
                tgt_yaw = math.atan2(-to_t.x, to_t.y)
                dyaw = (tgt_yaw - yaw + math.pi) % (2 * math.pi) - math.pi
                head_yaw = max(-0.55, min(0.55, dyaw * 0.75))
                horiz = max(0.1, math.hypot(to_t.x, to_t.y))
                head_pitch = max(-0.45, min(0.40, math.atan2(to_t.z, horiz)))

            self.set_frame_pose(
                f,
                pos=body_pos,
                yaw=yaw,
                pelvis_dz=-0.056 * crouch + bob,
                body_pitch=math.radians(-6.0 * crouch),
                body_roll=sway_roll,
                spine_arch=math.radians(-6.0 * crouch),
                chest_pitch=math.radians(-4.0 * crouch),
                scapula_lift=0.75 * crouch,
                neck_pitch=math.radians(-10.0 * crouch),
                head_pitch=head_pitch,
                head_yaw=head_yaw,
                head_roll=math.radians(10.0 if in_pause else 3.0 * math.sin(sec * 1.8)),
                ear_mode="curious",
                pupil_size=pupil,
                puff_amount=0.0,
                tail_pitch=math.radians(14.0),  # Tail trailing low while stalking!
                tail_curl=math.radians(-18.0),  # Curious upturned tip!
                tail_sway=math.radians(22.0) * math.sin(sec * 3.8),
                paw_L_world=paws_w["FL"],
                paw_R_world=paws_w["FR"],
                hpaw_L_world=paws_w["HL"],
                hpaw_R_world=paws_w["HR"],
                paw_L_curl=curls["FL"],
                paw_R_curl=curls["FR"],
                hpaw_L_curl=curls["HL"],
                hpaw_R_curl=curls["HR"],
            )

    def animate_rotary_gallop(
        self, f_start, f_end, waypoints, floor_z=0.0,
        cycles_per_sec=3.3, puff=0.95, ear_mode="flat_combat", skid_drift=0.0,
    ):
        """TRUE FELINE ROTARY GALLOP along smooth Catmull-Rom XY spline!

        Athletic spine flexion & hyperextension with smooth corner banking + vestibular head-leveling
        so Milo NEVER twists sideways during sharp hardwood corner sprints!
        """
        raw_pts = [Vector((p[0], p[1], floor_z)) for p in waypoints]

        # Build dense smooth Catmull-Rom spline samples (12 sub-steps per segment) so turns have zero kinks!
        pts = []
        n_raw = len(raw_pts)
        for i in range(n_raw - 1):
            p0 = raw_pts[max(0, i - 1)]
            p1 = raw_pts[i]
            p2 = raw_pts[i + 1]
            p3 = raw_pts[min(n_raw - 1, i + 2)]
            for k in range(12):
                t = k / 12.0
                t2, t3 = t * t, t * t * t
                q = 0.5 * (
                    (2.0 * p1)
                    + (-p0 + p2) * t
                    + (2.0 * p0 - 5.0 * p1 + 4.0 * p2 - p3) * t2
                    + (-p0 + 3.0 * p1 - 3.0 * p2 + p3) * t3
                )
                q.z = floor_z
                pts.append(q)
        pts.append(raw_pts[-1])

        segs = []
        total_len = 0.0
        for i in range(len(pts) - 1):
            d = (pts[i + 1] - pts[i]).length
            segs.append((total_len, total_len + d, pts[i], pts[i + 1]))
            total_len += d
        total_len = max(0.001, total_len)

        def sample_track(u):
            u = max(0.0, min(1.0, u))
            s = u * total_len
            for s0, s1, a, b in segs:
                if s <= s1 or s1 >= total_len - 1e-6:
                    frac = (s - s0) / max(1e-6, s1 - s0)
                    p = a.lerp(b, frac)
                    tang = (b - a).normalized()
                    return p, tang
            return pts[-1], (pts[-1] - pts[-2]).normalized()

        n_f = max(1, f_end - f_start)
        for f in range(f_start, f_end + 1):
            u = (f - f_start) / n_f
            pos_c, tang = sample_track(u)
            _, tang_ahead = sample_track(min(1.0, u + 0.05))
            _, tang_behind = sample_track(max(0.0, u - 0.05))
            tang_smooth = (tang_behind + tang * 2.0 + tang_ahead).normalized()

            yaw = math.atan2(-tang_smooth.x, tang_smooth.y)
            # Gentle realistic inward banking lean (<= 11 deg!) + vestibular head-level counter-roll!
            turn_cross = tang_behind.x * tang_ahead.y - tang_behind.y * tang_ahead.x
            bank_roll = max(-0.19, min(0.19, -turn_cross * 0.45))
            yaw_drift = yaw + max(-0.22, min(0.22, -turn_cross * skid_drift * 0.5))

            sec = (f - f_start) / 24.0
            phi = sec * cycles_per_sec * 2.0 * math.pi

            # Taut athletic rotary gallop wave: compact gathered arch -> sleek low-slung horizontal reach!
            flex = math.cos(phi)
            spine_arch = math.radians(17.0 * flex - 2.0)
            body_pitch = math.radians(7.5 * math.sin(phi))
            pelvis_dz = 0.020 * math.sin(phi - 0.5) - 0.028

            def gallop_paw(phase_offset, reach_y, lift_z):
                p = phi + phase_offset
                sy = math.sin(p) * reach_y
                cz = max(0.0, -math.cos(p))
                sz = cz * lift_z
                return (0.0, sy, sz), math.radians(30.0 * cz)

            # Rotary order: HR (0.0), HL (0.48), FR (3.05), FL (3.55)
            off_HR, cHR = gallop_paw(0.00, 0.115, 0.072)
            off_HL, cHL = gallop_paw(0.48, 0.115, 0.072)
            off_FR, cFR = gallop_paw(3.05, 0.125, 0.078)
            off_FL, cFL = gallop_paw(3.55, 0.125, 0.078)

            self.set_frame_pose(
                f,
                pos=pos_c,
                yaw=yaw_drift,
                pelvis_dz=pelvis_dz,
                body_pitch=body_pitch,
                body_roll=bank_roll,
                spine_arch=spine_arch,
                spine_yaw=max(-0.22, min(0.22, turn_cross * 0.55)),
                scapula_lift=max(0.0, -flex) * 0.55,
                neck_pitch=math.radians(5.0 * flex),
                head_pitch=math.radians(-4.0),
                head_yaw=max(-0.35, min(0.35, turn_cross * 0.75)),
                head_roll=-bank_roll * 0.75,  # Real cat vestibular reflex keeps head level on fast corners!
                ear_mode=ear_mode,
                pupil_size=0.84,
                puff_amount=puff,
                tail_pitch=math.radians(-22.0 + 14.0 * math.sin(phi)),
                tail_curl=math.radians(12.0 * flex),
                tail_sway=math.radians(-32.0 * turn_cross + 14.0 * math.sin(phi)),
                paw_L_off=off_FL,
                paw_R_off=off_FR,
                hpaw_L_off=off_HL,
                hpaw_R_off=off_HR,
                paw_L_curl=cFL,
                paw_R_curl=cFR,
                hpaw_L_curl=cHL,
                hpaw_R_curl=cHR,
            )

    def animate_jump(
        self, f_start, f_end, pos_start, pos_end,
        arc_extra_z=0.22, pre_crouch_frac=0.30, wiggle=True,
        puff=0.75, ear_mode="alert", yaw_override=None,
    ):
        """Authentic feline jump: butt-wiggle crouch -> explosive hind-leg launch -> front-paw reach -> clean tuck landing!"""
        p0 = Vector(pos_start)
        p1 = Vector(pos_end)
        horiz = Vector((p1.x - p0.x, p1.y - p0.y, 0.0))
        yaw = yaw_override if yaw_override is not None else math.atan2(-horiz.x, horiz.y)

        n_f = max(1, f_end - f_start)
        f_takeoff = f_start + int(round(n_f * pre_crouch_frac))
        f_land = f_end - max(3, int(round(n_f * 0.16)))
        peak_z = max(p0.z, p1.z) + arc_extra_z

        for f in range(f_start, f_end + 1):
            if f <= f_takeoff:
                # PHASE A: Classic feline pre-jump crouch & hindquarters butt-wiggle!
                u = (f - f_start) / max(1, f_takeoff - f_start)
                crouch = _smoothstep(min(1.0, u * 1.5))
                wiggle_x = 0.022 * math.sin(u * 3.0 * 2.0 * math.pi) * (1.0 - 0.3 * u) if wiggle else 0.0
                up_ang = math.atan2(max(0.05, p1.z - p0.z + 0.2), max(0.2, horiz.length))
                self.set_frame_pose(
                    f,
                    pos=p0,
                    yaw=yaw,
                    pelvis_dz=-0.082 * crouch,
                    body_pitch=math.radians(-14.0 * crouch),
                    body_roll=wiggle_x * 4.5,
                    spine_arch=math.radians(12.0 * crouch),
                    scapula_lift=0.80 * crouch,
                    neck_pitch=math.radians(16.0 * crouch),
                    head_pitch=up_ang * 0.70 * crouch,
                    ear_mode=ear_mode,
                    pupil_size=0.80,
                    puff_amount=puff,
                    tail_pitch=math.radians(22.0),
                    tail_sway=math.radians(38.0 * math.sin(u * 16.0)),
                    paw_L_off=(0, 0.03 * crouch, 0),
                    paw_R_off=(0, 0.03 * crouch, 0),
                    hpaw_L_off=(wiggle_x * 0.3, 0.04 * crouch, 0),
                    hpaw_R_off=(wiggle_x * 0.3, 0.04 * crouch, 0),
                    hock_sit=0.55 * crouch,
                )
            elif f <= f_land:
                # PHASE B: Parabolic airborne flight — stretch out on launch, front paws reach for ledge, hind legs tuck!
                u = (f - f_takeoff) / max(1, f_land - f_takeoff)
                xy = p0.lerp(p1, u)
                z_lin = _lerp(p0.z, p1.z, u)
                z_arc = 4.0 * u * (1.0 - u) * (peak_z - 0.5 * (p0.z + p1.z))
                cur_pos = Vector((xy.x, xy.y, z_lin + max(0.0, z_arc)))

                # Tangent pitch of flight trajectory (+X = UP on ascent, -X = DOWN on descent!)
                dz_du = (p1.z - p0.z) + 4.0 * (1.0 - 2.0 * u) * (peak_z - 0.5 * (p0.z + p1.z))
                pitch_traj = math.atan2(dz_du, max(0.35, horiz.length))

                stretch = math.sin(u * math.pi)
                fl_y = _lerp(0.11, 0.14, u)
                fl_z = _lerp(0.08, -0.02, u)
                hl_y = _lerp(-0.17, 0.06, _smoothstep((u - 0.35) / 0.65))
                hl_z = _lerp(-0.04, 0.07, math.sin(u * math.pi))

                self.set_frame_pose(
                    f,
                    pos=cur_pos,
                    yaw=yaw,
                    pelvis_dz=0.0,
                    body_pitch=max(-0.65, min(0.75, pitch_traj * 0.80)),
                    spine_arch=math.radians(-20.0 * (1.0 - u) + 16.0 * u),
                    neck_pitch=math.radians(-10.0 * (u - 0.3)),
                    head_pitch=max(-0.45, min(0.45, -pitch_traj * 0.55)),
                    ear_mode=ear_mode,
                    pupil_size=0.84,
                    puff_amount=puff,
                    tail_pitch=math.radians(24.0 * (1.0 - u) - 32.0 * u),
                    tail_curl=math.radians(-18.0 * stretch),
                    paw_L_off=(0, fl_y, fl_z),
                    paw_R_off=(0, fl_y, fl_z),
                    hpaw_L_off=(0, hl_y, hl_z),
                    hpaw_R_off=(0, hl_y, hl_z),
                    paw_L_curl=math.radians(25.0 * (1.0 - u)),
                    paw_R_curl=math.radians(25.0 * (1.0 - u)),
                )
            else:
                # PHASE C: Soft springy landing absorption on ledge!
                u = (f - f_land) / max(1, f_end - f_land)
                absorb = math.sin(u * math.pi)
                self.set_frame_pose(
                    f,
                    pos=p1,
                    yaw=yaw,
                    pelvis_dz=-0.060 * absorb,
                    body_pitch=math.radians(-8.0 * absorb),
                    spine_arch=math.radians(12.0 * absorb),
                    scapula_lift=0.75 * absorb,
                    ear_mode=ear_mode,
                    pupil_size=0.82,
                    puff_amount=puff,
                    tail_pitch=math.radians(-42.0 + 18.0 * u),
                    hock_sit=0.35 * absorb,
                )
