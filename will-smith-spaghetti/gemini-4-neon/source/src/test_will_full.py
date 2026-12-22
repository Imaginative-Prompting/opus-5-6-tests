"""
Quick verification render of full rigged Will Smith (head + shirt + forearms +
hands + watch + IK arm pose + head tilt + jaw open + eye look)!
"""

import os
import sys
import math
import bpy
from mathutils import Vector, Euler

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from will_body import build_complete_will_smith, HEAD_EYE_POS


def main():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = 'CYCLES'
    prefs = bpy.context.preferences.addons['cycles'].preferences
    prefs.compute_device_type = 'METAL'
    prefs.get_devices()
    for d in prefs.devices:
        d.use = (d.type == 'METAL')
    scene.cycles.device = 'GPU'
    scene.cycles.samples = 48
    scene.cycles.use_denoising = True
    scene.cycles.denoiser = 'OPENIMAGEDENOISE'
    scene.render.resolution_x = 960
    scene.render.resolution_y = 540
    scene.view_settings.view_transform = 'AgX'
    try:
        scene.view_settings.look = 'AgX - Punchy'
    except Exception:
        pass
    scene.view_settings.exposure = 0.25

    world = bpy.data.worlds.new("W")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    bg.inputs["Color"].default_value = (0.04, 0.032, 0.028, 1.0)
    bg.inputs["Strength"].default_value = 0.6

    def add_light(name, loc, tgt, energy, size, col):
        ld = bpy.data.lights.new(name, 'AREA')
        ld.energy = energy; ld.size = size; ld.color = col
        lo = bpy.data.objects.new(name, ld)
        bpy.context.collection.objects.link(lo)
        lo.location = Vector(loc)
        lo.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()

    tgt = (0.0, 0.25, 1.08)
    add_light("Key", (-0.65, -0.75, 1.65), tgt, 85.0, 0.55, (1.0, 0.90, 0.78))
    add_light("Fill", (0.75, -0.55, 1.15), tgt, 25.0, 0.85, (0.85, 0.90, 1.0))
    add_light("Rim", (0.55, 0.95, 1.50), tgt, 55.0, 0.45, (1.0, 0.82, 0.58))

    will = build_complete_will_smith()
    rig = will["rig"]
    hp = will["head_parts"]

    # Test Pose: natural head turn/tilt, big Will Smith grin, right hand raised cleanly via World-Space IK!
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode='POSE')
    rig.pose.bones["Head"].rotation_mode = 'XYZ'
    rig.pose.bones["Head"].rotation_euler = (math.radians(-4), math.radians(4), math.radians(-10))
    rig.pose.bones["Neck"].rotation_mode = 'XYZ'
    rig.pose.bones["Neck"].rotation_euler = (math.radians(-3), 0.0, math.radians(-4))
    bpy.ops.object.mode_set(mode='OBJECT')

    # Move right hand smoothly upward & inward toward pasta/mouth using world-space Empty!
    will["ik_targets"]["hand_R"].location = Vector((-0.11, 0.02, 0.90))
    will["ik_targets"]["hand_L"].location = Vector(( 0.21, 0.07, 0.78))

    # Apply radiant Will Smith grin!
    sks = hp["head"].data.shape_keys.key_blocks
    sks["SmileWide"].value = 0.95
    sks["EyeSquint"].value = 0.35
    sks["BrowUp"].value = 0.20
    hp["teeth_lower"].rotation_euler = (math.radians(3.0), 0.0, 0.0)

    # Render medium shot of seated Will Smith!
    cd = bpy.data.cameras.new("Cam")
    cd.lens = 50.0
    co = bpy.data.objects.new("Cam", cd)
    bpy.context.collection.objects.link(co)
    co.location = Vector((-0.24, -1.15, 1.12))
    co.rotation_euler = (Vector((0.0, 0.25, 1.02)) - co.location).to_track_quat('-Z', 'Y').to_euler()
    scene.camera = co

    out_path = os.path.abspath("previews/will_full_v2.png")
    scene.render.filepath = out_path
    bpy.ops.render.render(write_still=True)
    print("Saved", out_path)


if __name__ == "__main__":
    main()
