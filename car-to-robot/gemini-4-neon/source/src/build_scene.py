"""Master scene builder: assembles the exotic hypercar, 5.56m giant robot,
384-frame single-shot transformation rig, wet twilight city boulevard,
ballistic FX, continuous cinema camera, and Cycles/Compositor settings,
and saves `scene.blend`.

Usage:
  render -- -P src/build_scene.py -- --save scene.blend --keyframes
"""

import sys
import os
import argparse

sys.path.insert(0, os.getcwd())

import bpy

from src.materials import create_all_materials
from src.car_panels import build_all_car_panels
from src.car_details import build_all_wheels
from src.robot_skeleton import build_all_robot_skeleton
from src.rig_and_anim import bake_full_animation, TOTAL_FRAMES
from src.environment import build_environment
from src.fx import build_all_fx
from src.camera_and_render import build_camera_and_animate, configure_cycles_render


def parse_args():
    argv = sys.argv
    if "--" in argv:
        argv = argv[argv.index("--") + 1:]
    else:
        argv = []
    p = argparse.ArgumentParser()
    p.add_argument("--save", default="scene.blend", help="Output .blend path")
    p.add_argument("--res", default="1920x1080", help="Render resolution WxH")
    p.add_argument("--samples", type=int, default=72, help="Cycles samples")
    p.add_argument("--keyframes", action="store_true", help="Render 9 keyframe story-beat checks")
    p.add_argument("--frames", default="", help="Comma-separated list of specific frames to preview")
    p.add_argument("--key_res", default="1280x720", help="Keyframe preview resolution")
    p.add_argument("--key_samples", type=int, default=40, help="Keyframe preview samples")
    return p.parse_args(argv)


def main():
    args = parse_args()
    w, h = [int(x) for x in args.res.split("x")]

    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene

    print("[build] Creating procedural PBR materials...")
    mats = create_all_materials()

    col_car = bpy.data.collections.new("Hero_Car")
    col_rob = bpy.data.collections.new("Hero_Robot")
    scene.collection.children.link(col_car)
    scene.collection.children.link(col_rob)

    print("[build] Building sculpted exotic hypercar panels & forged wheels...")
    panels = build_all_car_panels(mats, col_car)
    wheels = build_all_wheels(mats, col_car)

    print("[build] Building 5.56m giant robot mechanical endoskeleton...")
    skel = build_all_robot_skeleton(mats, col_rob)

    print("[build] Baking 384-frame single-shot transformation & analytical leg IK...")
    bake_full_animation(panels, wheels, skel, mats)

    print("[build] Building wet blue-hour urban boulevard, overpass, streetlamps & skyline...")
    build_environment(scene, mats, panels)

    print("[build] Generating ballistic spark bursts & footstomp puddle mist FX...")
    build_all_fx(scene, mats)

    print("[build] Baking continuous single-shot cinema camera & Cycles/Compositor config...")
    build_camera_and_animate(scene)
    configure_cycles_render(scene, res_x=w, res_y=h, samples=args.samples, use_motion_blur=True)

    # Save full production .blend file!
    save_path = os.path.abspath(args.save)
    bpy.ops.wm.save_as_mainfile(filepath=save_path)
    print(f"[build] Saved complete scene to {save_path} ({TOTAL_FRAMES} frames @ 24fps)")

    if args.keyframes or args.frames:
        kw, kh = [int(x) for x in args.key_res.split("x")]
        scene.render.resolution_x = kw
        scene.render.resolution_y = kh
        scene.cycles.samples = args.key_samples
        os.makedirs("previews/beats", exist_ok=True)
        if args.frames:
            beats = [int(x) for x in args.frames.split(",") if x.strip()]
        else:
            beats = [15, 62, 96, 134, 178, 218, 268, 298, 360]
        for f in beats:
            scene.frame_set(f)
            scene.render.filepath = os.path.abspath(f"previews/beats/beat_{f:03d}.png")
            bpy.ops.render.render(write_still=True)
        print(f"[build] Finished rendering {len(beats)} preview keyframes!")


if __name__ == "__main__":
    main()
