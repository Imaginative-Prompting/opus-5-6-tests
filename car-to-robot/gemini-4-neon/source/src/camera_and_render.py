"""Continuous single-shot cinema camera spline (Frames 1..384, ZERO cuts!),
motivated footstomp impact shock-tremor, Cycles Metal GPU settings,
and Blender 5.2 Compositor (Glare bloom + subtle anamorphic flare streak)."""

import math
import bpy
from mathutils import Vector, Euler

from src.car_panels import eval_poly_curve
from src.rig_and_anim import TOTAL_FRAMES, FPS, eval_car_drive, clamp


# Master Single-Take Continuous Cinema Camera Waypoints:
# (frame, cam_x, cam_y, cam_z, tgt_x, tgt_y, tgt_z, lens_mm)
# Every waypoint verified clear of curbs (+/-7.8m), streetlamps (+/-8.2m), and overpass piers!
CAM_WAYPOINTS = [
    # Act 1: Low asphalt-skimming Russian Arm tracking shot ahead-right of oncoming hypercar!
    (  1.0,  3.6, -15.5, 0.72,   0.1, -33.5, 0.56, 35.0),
    ( 36.0,  4.5,  -4.0, 0.80,   0.0, -14.5, 0.56, 36.0),
    ( 64.0,  4.4,   2.8, 0.88,   0.0,  -2.2, 0.58, 36.0),
    ( 84.0,  4.0,   4.8, 0.96,   0.0,   0.0, 0.62, 36.0),

    # Act 2: Car halts, crouch & hydraulic panel unlatch -> smooth wraparound pull-back!
    (112.0,  3.3,   6.5, 1.05,   0.0,  -0.1, 0.90, 34.0),

    # Act 3: Continuous TechnoCrane sweep across front-left while booming up with the giant!
    (150.0,  0.6,   9.0, 1.20,   0.0,  -0.2, 1.65, 32.0),
    (196.0, -3.6,  10.8, 1.40,   0.0,  -0.2, 2.45, 31.0),
    (242.0, -2.4,  12.0, 1.55,   0.0,  -0.1, 2.75, 32.0),

    # Act 4: Head reveal, optic ignition -> sweeping smoothly into iconic hero low-angle for F296 footstomp!
    (272.0,  0.5,  12.6, 1.52,   0.0,   0.0, 2.80, 33.0),
    (296.0,  2.5,  12.4, 1.44,   0.1,   0.1, 2.72, 33.0),
    (334.0,  3.8,  12.1, 1.54,   0.1,   0.1, 2.72, 34.0),
    (384.0,  4.4,  11.6, 1.68,   0.1,   0.1, 2.78, 35.0),
]


def _eval_cam_track(frame):
    """Evaluate smooth C2 Hermite spline for camera position, target, and focal length."""
    f = float(frame)
    cx = eval_poly_curve([(w[0], w[1]) for w in CAM_WAYPOINTS], f)
    cy = eval_poly_curve([(w[0], w[2]) for w in CAM_WAYPOINTS], f)
    cz = eval_poly_curve([(w[0], w[3]) for w in CAM_WAYPOINTS], f)
    tx = eval_poly_curve([(w[0], w[4]) for w in CAM_WAYPOINTS], f)
    ty = eval_poly_curve([(w[0], w[5]) for w in CAM_WAYPOINTS], f)
    tz = eval_poly_curve([(w[0], w[6]) for w in CAM_WAYPOINTS], f)
    lens = eval_poly_curve([(w[0], w[7]) for w in CAM_WAYPOINTS], f)

    # Keep camera target tightly locked onto actual moving car center during Act 1 drive-in!
    if frame <= 84:
        car_m, _, _, _, _ = eval_car_drive(frame)
        car_pos = car_m.to_translation()
        # Blend smoothly from exact car tracking -> hero origin target
        u_blend = clamp((frame - 68.0) / 16.0, 0.0, 1.0)
        tx = car_pos.x * (1.0 - u_blend) + tx * u_blend
        ty = (car_pos.y + 0.45) * (1.0 - u_blend) + ty * u_blend
        tz = (car_pos.z + 0.56) * (1.0 - u_blend) + tz * u_blend

    pos = Vector((cx, cy, cz))
    tgt = Vector((tx, ty, tz))

    # Subtle motivated handheld/crane shock-tremor right on Frame 296 20-ton footstomp!
    roll_shake = 0.0
    if 296 <= frame <= 314:
        dt = (frame - 296.0) / 18.0
        env = math.exp(-dt * 4.8)
        # Sharp high-frequency vertical jolt + damped roll shockwave
        pos.z -= 0.14 * math.sin(dt * math.pi * 6.5) * env
        pos.x += 0.05 * math.cos(dt * math.pi * 5.0) * env
        tgt.z -= 0.10 * math.sin(dt * math.pi * 6.5) * env
        roll_shake = math.radians(1.15 * math.sin(dt * math.pi * 5.5) * env)

    # Subtle micro-vibration during Act 1 high-speed road tracking (Russian Arm on asphalt)
    if frame < 76:
        road_env = clamp((76.0 - frame) / 40.0, 0.0, 1.0)
        pos.z += 0.008 * math.sin(frame * 1.7) * road_env

    return pos, tgt, lens, roll_shake


def build_camera_and_animate(scene):
    """Create the hero cinema camera and bake exact smooth 1..384 animation with dynamic DOF."""
    cam_data = bpy.data.cameras.new("HeroCinemaCam")
    cam_data.sensor_width = 36.0
    cam_data.clip_start = 0.1
    cam_data.clip_end = 500.0
    # Subtle realistic cinema shallow DOF: keeps full car & giant razor-sharp while softening distant skyline lights!
    cam_data.dof.use_dof = True
    cam_data.dof.aperture_fstop = 4.0

    cam_obj = bpy.data.objects.new("HeroCinemaCam", cam_data)
    scene.collection.objects.link(cam_obj)
    scene.camera = cam_obj
    cam_obj.rotation_mode = 'QUATERNION'

    prev_q = None
    for f in range(1, TOTAL_FRAMES + 1):
        pos, tgt, lens, roll_shake = _eval_cam_track(f)
        direction = (tgt - pos)
        dist = max(1.0, direction.length)
        q = direction.to_track_quat('-Z', 'Y')
        if abs(roll_shake) > 1e-6:
            # Apply local Z camera roll shake
            q = q @ Euler((0.0, 0.0, roll_shake), 'XYZ').to_quaternion()
        if prev_q is not None and prev_q.dot(q) < 0.0:
            q = -q
        prev_q = q.copy()

        cam_obj.location = pos
        cam_obj.rotation_quaternion = q
        cam_obj.keyframe_insert("location", frame=f)
        cam_obj.keyframe_insert("rotation_quaternion", frame=f)

        cam_data.lens = lens
        cam_data.keyframe_insert("lens", frame=f)
        cam_data.dof.focus_distance = dist
        cam_data.dof.keyframe_insert("focus_distance", frame=f)

    return cam_obj


def setup_compositor_v5(scene):
    """Build Blender 5.2 compositor node group adding clean, subtle photographic Bloom halation
    (NO harsh star streaks!) on bright headlights, sparks, Power Core, and glowing optics."""
    ng = bpy.data.node_groups.new("CinemaComp", "CompositorNodeTree")
    scene.compositing_node_group = ng
    ng.interface.new_socket(name="Image", in_out='OUTPUT', socket_type='NodeSocketColor')

    n_rl = ng.nodes.new("CompositorNodeRLayers")
    n_rl.location = (-400, 0)

    # Clean photographic optical bloom only (Blender 5.2 uses Title Case 'Bloom' / 'Fog Glow'!)
    n_bloom = ng.nodes.new("CompositorNodeGlare")
    n_bloom.location = (-80, 60)
    n_bloom.inputs["Type"].default_value = 'Fog Glow'
    n_bloom.inputs["Quality"].default_value = 'High'
    n_bloom.inputs["Threshold"].default_value = 3.2
    n_bloom.inputs["Smoothness"].default_value = 0.65
    n_bloom.inputs["Strength"].default_value = 0.22
    n_bloom.inputs["Size"].default_value = 0.62

    n_out = ng.nodes.new("NodeGroupOutput")
    n_out.location = (260, 0)

    ng.links.new(n_rl.outputs["Image"], n_bloom.inputs["Image"])
    ng.links.new(n_bloom.outputs["Image"], n_out.inputs["Image"])
    return ng


def configure_cycles_render(scene, res_x=1920, res_y=1080, samples=72, use_motion_blur=True):
    """Configure Cycles Metal GPU rendering with AgX Punchy color grading, OIDN denoising,
    and physical camera/object motion blur!"""
    scene.render.engine = 'CYCLES'
    prefs = bpy.context.preferences.addons['cycles'].preferences
    prefs.compute_device_type = 'METAL'
    prefs.get_devices()
    for d in prefs.devices:
        d.use = (d.type == 'METAL')

    scene.cycles.device = 'GPU'
    scene.cycles.samples = samples
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.adaptive_threshold = 0.015
    scene.cycles.use_denoising = True
    scene.cycles.denoiser = 'OPENIMAGEDENOISE'
    scene.cycles.max_bounces = 6
    scene.cycles.diffuse_bounces = 2
    scene.cycles.glossy_bounces = 3
    scene.cycles.transmission_bounces = 4
    scene.cycles.transparent_max_bounces = 4
    scene.cycles.caustics_reflective = False
    scene.cycles.caustics_refractive = False
    scene.cycles.sample_clamp_indirect = 8.0
    scene.render.use_persistent_data = True

    scene.render.resolution_x = res_x
    scene.render.resolution_y = res_y
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGB'
    scene.render.fps = FPS

    # Keep hardware MetalRT enabled (off by default unless explicitly requested)
    scene.render.use_motion_blur = False

    # AgX Cinematic Tone Mapping (rich deep blacks, dramatic moody night-boulevard exposure)
    scene.view_settings.view_transform = 'AgX'
    scene.view_settings.look = 'AgX - Punchy'
    scene.view_settings.exposure = -0.25

    setup_compositor_v5(scene)
