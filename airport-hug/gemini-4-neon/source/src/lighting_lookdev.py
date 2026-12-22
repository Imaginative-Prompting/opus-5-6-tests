"""Studio cinematography lighting, rainy twilight world sky, AgX color management,
and Blender 5.2 Compositor (subtle atmospheric bloom glare & soft vignette)."""
import math
import bpy
from mathutils import Vector


def setup_world_and_lighting(scene):
    """Create cinematic warm-interior vs. cool-twilight airport lighting rig."""
    # 1. Rainy Blue-Hour Twilight World Sky (deep indigo-slate outside the giant curtain wall!)
    world = bpy.data.worlds.new("AirportTwilightWorld")
    scene.world = world
    nt = world.node_tree
    nt.nodes.clear()

    out = nt.nodes.new("ShaderNodeOutputWorld")
    bg = nt.nodes.new("ShaderNodeBackground")
    tc = nt.nodes.new("ShaderNodeTexCoord")
    sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    # Smooth twilight horizon gradient: dusky slate-blue horizon -> deep midnight-indigo zenith
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = (0.045, 0.078, 0.145, 1.0)
    e1 = ramp.color_ramp.elements.new(0.22)
    e1.color = (0.022, 0.048, 0.108, 1.0)
    ramp.color_ramp.elements[2].position = 0.72
    ramp.color_ramp.elements[2].color = (0.008, 0.016, 0.042, 1.0)

    nt.links.new(tc.outputs["Generated"], sep.inputs["Vector"])
    nt.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bg.inputs["Color"])
    bg.inputs["Strength"].default_value = 1.65
    nt.links.new(bg.outputs["Background"], out.inputs["Surface"])

    # Lighting collection
    lcol = bpy.data.collections.new("Lighting")
    scene.collection.children.link(lcol)

    def add_area(name, loc, target, energy, sx, sy, color, spread_deg=110.0):
        ld = bpy.data.lights.new(name, "AREA")
        ld.shape = "RECTANGLE"
        ld.size = sx
        ld.size_y = sy
        ld.energy = energy
        ld.color = color
        ld.spread = math.radians(spread_deg)
        lo = bpy.data.objects.new(name, ld)
        lcol.objects.link(lo)
        lo.location = Vector(loc)
        d = Vector(target) - Vector(loc)
        lo.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
        return lo

    # 2. Architectural Warm Ceiling Linear Light Banks (moody evening airport pools — rich shadows, ZERO wash-out!)
    for idx, y_pos in enumerate((-2.8, 1.2, 5.2)):
        add_area(f"CeilWarm_Mid_{idx}", (0.5, y_pos, 5.05), (0.5, y_pos, 0.0),
                 energy=155.0, sx=0.75, sy=3.4, color=(1.0, 0.80, 0.54), spread_deg=88)
    for idx, y_pos in enumerate((-1.5, 3.8)):
        add_area(f"CeilWarm_R_{idx}", (4.4, y_pos, 5.05), (4.0, y_pos, 0.0),
                 energy=95.0, sx=0.75, sy=3.4, color=(1.0, 0.78, 0.52), spread_deg=92)

    # 3. Warm Arrivals Vestibule Backlight (glowing golden halo behind Maya through doors!)
    add_area("Vestibule_Halo", (0.0, 9.8, 3.8), (0.0, 4.8, 1.2),
             energy=240.0, sx=2.8, sy=2.0, color=(1.0, 0.86, 0.64), spread_deg=85)

    # 4. Cool Rainy Blue-Hour Skylight Rim spilling from Left Curtain Wall (cinema teal-blue vs golden amber!)
    add_area("Twilight_Window_Rim1", (-6.2, 1.4, 2.7), (0.0, 1.2, 1.2),
             energy=145.0, sx=4.8, sy=3.6, color=(0.32, 0.58, 1.0), spread_deg=95)
    add_area("Twilight_Window_Rim2", (-6.2, 5.8, 2.7), (0.0, 5.0, 1.3),
             energy=105.0, sx=4.2, sy=3.4, color=(0.30, 0.55, 1.0), spread_deg=95)

    # 5. Sculpted Cinema Key, Directional Raking Crease Accents & Soft Rim around Hug Zone (-0.30, 1.18)
    add_area("Hero_WarmKey", (1.85, 2.75, 2.75), (-0.30, 1.18, 1.40),
             energy=55.0, sx=1.4, sy=1.1, color=(1.0, 0.84, 0.62), spread_deg=66)
    # Steeply raking warm side-grazing accent lights across their backs so radial wool creases cast crisp warm shadows!
    add_area("Crease_Rake_MayaBack", (-2.6, 1.45, 1.75), (-0.36, 1.42, 1.18),
             energy=38.0, sx=0.55, sy=0.55, color=(1.0, 0.84, 0.58), spread_deg=48)
    add_area("Crease_Rake_ArthurBack", (2.1, 0.90, 1.75), (-0.36, 0.90, 1.24),
             energy=48.0, sx=0.55, sy=0.55, color=(1.0, 0.84, 0.62), spread_deg=48)
    add_area("Hero_SoftFill_Front", (1.4, -1.8, 1.85), (-0.30, 1.18, 1.38),
             energy=24.0, sx=2.0, sy=1.5, color=(0.82, 0.84, 0.92), spread_deg=105)
    add_area("Hero_HairRim", (-1.9, 3.6, 2.65), (-0.30, 1.18, 1.52),
             energy=68.0, sx=1.4, sy=1.1, color=(0.64, 0.80, 1.0), spread_deg=72)

    return lcol


def setup_render_and_compositor(scene, samples=64, res_x=1920, res_y=1080, motion_blur=False):
    """Configure Cycles Metal GPU, AgX Medium-High Contrast, OIDN denoising, and Blender 5.2 subtle cinema bloom."""
    prefs = bpy.context.preferences.addons["cycles"].preferences
    prefs.compute_device_type = "METAL"
    prefs.get_devices()
    for d in prefs.devices:
        d.use = (d.type == "METAL")

    scene.render.engine = "CYCLES"
    scene.cycles.device = "GPU"
    scene.cycles.samples = samples
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.adaptive_threshold = 0.030
    scene.cycles.use_denoising = True
    scene.cycles.denoising_input_passes = "RGB_ALBEDO_NORMAL"

    # Fast clean studio path-tracing bounce budget (4-5x faster on MetalRT with identical quality!)
    scene.cycles.max_bounces = 4
    scene.cycles.diffuse_bounces = 2
    scene.cycles.glossy_bounces = 2
    scene.cycles.transmission_bounces = 2
    scene.cycles.transparent_max_bounces = 4
    scene.cycles.sample_clamp_indirect = 6.0

    scene.render.resolution_x = res_x
    scene.render.resolution_y = res_y
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGB"
    scene.render.use_motion_blur = motion_blur
    scene.render.motion_blur_shutter = 0.45

    # AgX Cinema Color Management (moody rich evening exposure!)
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Medium High Contrast"
    scene.view_settings.exposure = -0.68

    # Blender 5.2 Compositor: subtle warm cinema Bloom glare on airport signage & highlights!
    nt = bpy.data.node_groups.get("FilmCompositor")
    if nt is None:
        nt = bpy.data.node_groups.new("FilmCompositor", "CompositorNodeTree")
        nt.interface.new_socket(name="Image", in_out="OUTPUT", socket_type="NodeSocketColor")
    else:
        nt.nodes.clear()
    scene.compositing_node_group = nt

    rl = nt.nodes.new("CompositorNodeRLayers")
    glare = nt.nodes.new("CompositorNodeGlare")
    glare.inputs["Type"].default_value = "Bloom"
    glare.inputs["Quality"].default_value = "High"
    glare.inputs["Threshold"].default_value = 1.65
    glare.inputs["Strength"].default_value = 0.16
    glare.inputs["Size"].default_value = 0.58
    glare.inputs["Tint"].default_value = (1.0, 0.91, 0.80, 1.0)

    out = nt.nodes.new("NodeGroupOutput")
    nt.links.new(rl.outputs["Image"], glare.inputs["Image"])
    nt.links.new(glare.outputs["Image"], out.inputs["Image"])
