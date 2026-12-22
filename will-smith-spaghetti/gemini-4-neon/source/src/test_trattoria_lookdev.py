"""
Lookdev verification of the complete Italian Trattoria set + Will Smith + hero pasta bowl + fork!
"""

import os
import sys
import math
import bpy
from mathutils import Vector, Euler

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from will_body import build_complete_will_smith
from trattoria_set import build_complete_trattoria, BOWL_CENTER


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
    scene.cycles.samples = 64
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.adaptive_threshold = 0.02
    scene.cycles.use_denoising = True
    scene.cycles.denoiser = 'OPENIMAGEDENOISE'
    scene.cycles.max_bounces = 8
    scene.cycles.transmission_bounces = 8
    scene.cycles.transparent_max_bounces = 8

    scene.render.resolution_x = 1280
    scene.render.resolution_y = 720
    scene.view_settings.view_transform = 'AgX'
    try:
        scene.view_settings.look = 'AgX - Punchy'
    except Exception:
        pass
    scene.view_settings.exposure = -0.25

    will = build_complete_will_smith()
    tratt = build_complete_trattoria(frame_end=576)

    # Pose Will naturally leaning FORWARD (+X!) looking warmly down at his steaming pasta!
    rig = will["rig"]
    hp = will["head_parts"]
    bpy.context.view_layer.objects.active = rig
    bpy.ops.object.mode_set(mode='POSE')
    rig.pose.bones["Spine"].rotation_mode = 'XYZ'
    rig.pose.bones["Spine"].rotation_euler = (math.radians(5), 0, 0)
    rig.pose.bones["Neck"].rotation_mode = 'XYZ'
    rig.pose.bones["Neck"].rotation_euler = (math.radians(6), 0, math.radians(-4))
    rig.pose.bones["Head"].rotation_mode = 'XYZ'
    rig.pose.bones["Head"].rotation_euler = (math.radians(8), math.radians(-3), math.radians(-6))
    bpy.ops.object.mode_set(mode='OBJECT')

    # Position right hand holding the silver fork poised just above the pasta bowl!
    will["ik_targets"]["hand_R"].location = Vector((-0.14, 0.04, 0.89))
    will["ik_targets"]["hand_L"].location = Vector(( 0.21, 0.09, 0.78))

    fork = tratt["fork"]
    fork.location = BOWL_CENTER + Vector((-0.015, 0.0, 0.072))
    fork.rotation_euler = (math.radians(-22), math.radians(38), math.radians(15))

    # Warm anticipating Will Smith half-grin!
    sks = hp["head"].data.shape_keys.key_blocks
    sks["SmileSoft"].value = 0.75
    sks["EyeSquint"].value = 0.20
    sks["BrowUp"].value = 0.15
    # Eyes looking warmly down toward the steaming spaghetti!
    hp["eye_L"].rotation_euler = (math.radians(10), 0, 0)
    hp["eye_R"].rotation_euler = (math.radians(10), 0, 0)

    def render_cam(fname, loc, tgt, lens, fstop):
        cd = bpy.data.cameras.new("Cam_" + fname)
        cd.lens = lens
        cd.dof.use_dof = True
        cd.dof.focus_distance = (Vector(tgt) - Vector(loc)).length
        cd.dof.aperture_fstop = fstop
        co = bpy.data.objects.new("Cam_" + fname, cd)
        bpy.context.collection.objects.link(co)
        co.location = Vector(loc)
        co.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler()
        scene.camera = co
        scene.render.filepath = os.path.abspath(os.path.join("previews", fname))
        bpy.ops.render.render(write_still=True)
        bpy.data.objects.remove(co, do_unlink=True)

    # 1. Hero Cinema Medium Shot (Will Smith + steaming bowl + candle + wine + Edison bokeh!)
    render_cam("set_hero_medium.png", (-0.22, -1.16, 1.12), (0.0, 0.20, 1.04), lens=50.0, fstop=2.0)

    # 2. Mouthwatering Food Macro Shot (spaghetti bowl, marinara, basil, parmesan, silver fork!)
    render_cam("set_food_macro.png", (-0.18, -0.44, 1.02), (0.0, 0.02, 0.81), lens=70.0, fstop=2.8)


if __name__ == "__main__":
    main()
