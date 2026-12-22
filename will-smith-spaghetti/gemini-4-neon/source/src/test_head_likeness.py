"""
Fast multi-angle studio likeness test for Will Smith's sculpted head.
Renders front calm, front broad grin, 3/4 calm, right profile, and wide-open bite
so we can visually compare side-by-side against reference/ photos and iterate!
"""

import os
import sys
import math
import bpy
from mathutils import Vector

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from will_head import build_complete_will_head


def setup_cycles_metal(samples=64, res_x=640, res_y=640):
    scene = bpy.context.scene
    scene.render.engine = 'CYCLES'
    prefs = bpy.context.preferences.addons['cycles'].preferences
    prefs.compute_device_type = 'METAL'
    prefs.get_devices()
    for d in prefs.devices:
        d.use = (d.type == 'METAL')
    scene.cycles.device = 'GPU'
    scene.cycles.samples = samples
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.adaptive_threshold = 0.02
    scene.cycles.use_denoising = True
    scene.cycles.denoiser = 'OPENIMAGEDENOISE'
    scene.cycles.max_bounces = 8
    scene.cycles.diffuse_bounces = 4
    scene.cycles.glossy_bounces = 4
    scene.cycles.transmission_bounces = 6
    scene.cycles.transparent_max_bounces = 8

    scene.render.resolution_x = res_x
    scene.render.resolution_y = res_y
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'

    scene.view_settings.view_transform = 'AgX'
    try:
        scene.view_settings.look = 'AgX - Punchy'
    except Exception:
        scene.view_settings.look = 'None'
    scene.view_settings.exposure = 0.15


def clear_scene():
    bpy.ops.wm.read_factory_settings(use_empty=True)


def add_area_light(name, loc, target, energy, size, color=(1.0, 0.96, 0.90)):
    ldata = bpy.data.lights.new(name, type='AREA')
    ldata.energy = energy
    ldata.size = size
    ldata.color = color
    lobj = bpy.data.objects.new(name, ldata)
    bpy.context.collection.objects.link(lobj)
    lobj.location = Vector(loc)
    direction = Vector(target) - Vector(loc)
    lobj.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()
    return lobj


def setup_studio_lights():
    # Neutral warm-grey studio background
    world = bpy.data.worlds.new("StudioWorld")
    bpy.context.scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    bg.inputs["Color"].default_value = (0.045, 0.048, 0.055, 1.0)
    bg.inputs["Strength"].default_value = 0.55

    target = (0.0, -0.02, -0.01)
    # Warm key light (front-right-above, classic portrait butterfly/Rembrandt)
    add_area_light("Key", (-0.55, -0.85, 0.45), target, energy=55.0, size=0.45, color=(1.0, 0.93, 0.84))
    # Soft cool-neutral fill light (left)
    add_area_light("Fill", (0.70, -0.65, 0.10), target, energy=18.0, size=0.80, color=(0.86, 0.92, 1.0))
    # Warm rim light (behind-left to show ear translucency & hair edge!)
    add_area_light("RimL", (0.55, 0.60, 0.35), target, energy=38.0, size=0.35, color=(1.0, 0.88, 0.72))
    # Subtle second rim on right ear
    add_area_light("RimR", (-0.55, 0.55, 0.25), target, energy=22.0, size=0.35, color=(1.0, 0.92, 0.82))


def make_camera(name, loc, target, lens=85.0):
    cdata = bpy.data.cameras.new(name)
    cdata.lens = lens
    cdata.sensor_width = 36.0
    cobj = bpy.data.objects.new(name, cdata)
    bpy.context.collection.objects.link(cobj)
    cobj.location = Vector(loc)
    direction = Vector(target) - Vector(loc)
    cobj.rotation_euler = direction.to_track_quat('-Z', 'Y').to_euler()
    return cobj


def set_expression(parts, jaw_open=0.0, smile_wide=0.0, smile_soft=0.0, squint=0.0, brow_up=0.0, purse=0.0):
    head = parts["head"]
    sks = head.data.shape_keys.key_blocks
    for k in sks:
        if k.name != "Basis":
            k.value = 0.0
    sks["JawOpen"].value = jaw_open
    sks["SmileWide"].value = smile_wide
    sks["SmileSoft"].value = smile_soft
    sks["EyeSquint"].value = squint
    sks["BrowUp"].value = brow_up
    sks["LipsPurse"].value = purse

    # Sync lower teeth & tongue rotation to jaw angle!
    jaw_deg = jaw_open * 28.0 + smile_wide * 3.2
    parts["teeth_lower"].rotation_euler = (math.radians(jaw_deg), 0.0, 0.0)
    parts["tongue"].rotation_euler = (math.radians(jaw_deg * 0.72), 0.0, 0.0)


def main():
    clear_scene()
    setup_cycles_metal(samples=64, res_x=640, res_y=640)
    setup_studio_lights()

    parts = build_complete_will_head("Will")
    scene = bpy.context.scene
    target = (0.0, -0.02, -0.012)

    out_dir = os.path.abspath("previews")
    os.makedirs(out_dir, exist_ok=True)

    shots = [
        ("head_front_calm.png",    (0.0, -0.82, -0.005), target, 85.0, dict(smile_soft=0.25)),
        ("head_front_grin.png",    (0.0, -0.82, -0.005), target, 85.0, dict(smile_wide=1.0, squint=0.55, brow_up=0.25)),
        ("head_three_quarter.png", (-0.42, -0.72, 0.01), target, 85.0, dict(smile_soft=0.15)),
        ("head_profile.png",       (-0.85, -0.01, -0.005), (0.0, -0.01, -0.012), 85.0, dict(smile_soft=0.0)),
        ("head_mouth_open.png",    (-0.22, -0.80, -0.01), target, 85.0, dict(jaw_open=0.92, brow_up=0.45)),
    ]

    for fname, loc, tgt, lens, expr in shots:
        set_expression(parts, **expr)
        cam = make_camera("Cam_" + fname, loc, tgt, lens=lens)
        scene.camera = cam
        scene.render.filepath = os.path.join(out_dir, fname)
        bpy.ops.render.render(write_still=True)
        bpy.data.objects.remove(cam, do_unlink=True)

    print("Rendered all 5 likeness test views to", out_dir)


if __name__ == "__main__":
    main()
