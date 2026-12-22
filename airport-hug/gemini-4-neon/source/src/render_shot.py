"""Shot & storyboard preview render driver using Blender Cycles Metal GPU.
Usage:
  render -- work/scene.blend -P src/render_shot.py -- --mode storyboard
  render -- work/scene.blend -P src/render_shot.py -- --mode shot --shot 6 --samples 64 --res 1920x1080
"""
import sys
import os
import time
import argparse

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import bpy
from config import SHOTS, FRAMES_DIR, WORK_DIR


def _parse_args():
    argv = sys.argv
    if "--" in argv:
        argv = argv[argv.index("--") + 1:]
    else:
        argv = []
    p = argparse.ArgumentParser()
    p.add_argument("--mode", choices=["storyboard", "shot", "frames"], default="storyboard")
    p.add_argument("--shot", type=int, default=1)
    p.add_argument("--samples", type=int, default=48)
    p.add_argument("--res", type=str, default="1920x1080")
    p.add_argument("--step", type=int, default=1)
    p.add_argument("--no-mblur", action="store_true")
    p.add_argument("--frames", type=str, default="")  # comma list of shot:frame pairs
    return p.parse_args(argv)


def _setup_gpu(scene, samples, rx, ry, mblur=False):
    prefs = bpy.context.preferences.addons["cycles"].preferences
    prefs.compute_device_type = "METAL"
    prefs.get_devices()
    for d in prefs.devices:
        d.use = (d.type == "METAL")
    scene.render.engine = "CYCLES"
    scene.cycles.device = "GPU"
    scene.cycles.samples = samples
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.adaptive_threshold = 0.034
    scene.cycles.use_denoising = True
    scene.cycles.denoising_input_passes = "RGB_ALBEDO"
    scene.cycles.max_bounces = 4
    scene.cycles.diffuse_bounces = 2
    scene.cycles.glossy_bounces = 2
    scene.cycles.transmission_bounces = 2
    scene.cycles.transparent_max_bounces = 4
    scene.render.resolution_x = rx
    scene.render.resolution_y = ry
    scene.render.resolution_percentage = 100
    scene.render.use_motion_blur = mblur


def main():
    args = _parse_args()
    rx, ry = [int(x) for x in args.res.lower().split("x")]
    scene = bpy.context.scene
    _setup_gpu(scene, args.samples, rx, ry, mblur=(not args.no_mblur))

    shot_map = {s[0]: s for s in SHOTS}

    if args.mode == "storyboard":
        # Render key moment of all 9 shots + 3 close-up action beats (12 panels total!)
        picks = [
            (1, 78,  "sb_01_wait"),
            (2, 148, "sb_02_arthur_spot"),
            (3, 212, "sb_03_maya_drop"),
            (4, 266, "sb_04a_bouquet_drop"),
            (4, 296, "sb_04b_impact"),
            (4, 308, "sb_04c_catch_step"),
            (5, 342, "sb_05_embrace_flush"),
            (6, 430, "sb_06a_hand_land"),
            (6, 486, "sb_06b_hand_clench"),
            (7, 568, "sb_07_face_shoulder"),
            (8, 668, "sb_08_her_hands"),
            (9, 770, "sb_09_holding_on"),
        ]
        sb_dir = os.path.join(WORK_DIR, "storyboard")
        os.makedirs(sb_dir, exist_ok=True)
        t0 = time.time()
        for sid, fr, label in picks:
            _, _, _, _, cname, _ = shot_map[sid]
            scene.camera = bpy.data.objects[cname]
            scene.frame_set(fr)
            out_p = os.path.join(sb_dir, f"{label}.png")
            scene.render.filepath = out_p
            bpy.ops.render.render(write_still=True)
            print(f"Rendered {label} (Shot {sid} f{fr})")
        print(f"Storyboard (12 panels) done in {time.time() - t0:.1f}s")

    elif args.mode == "frames":
        # Custom shot:frame pairs, e.g. "6:484,7:570,8:670"
        sb_dir = os.path.join(WORK_DIR, "inspect")
        os.makedirs(sb_dir, exist_ok=True)
        for item in args.frames.split(","):
            sid_s, fr_s = item.strip().split(":")
            sid, fr = int(sid_s), int(fr_s)
            _, _, _, _, cname, _ = shot_map[sid]
            scene.camera = bpy.data.objects[cname]
            scene.frame_set(fr)
            out_p = os.path.join(sb_dir, f"s{sid:02d}_f{fr:04d}.png")
            scene.render.filepath = out_p
            bpy.ops.render.render(write_still=True)

    elif args.mode == "shot":
        sid, sname, f0, f1, cname, _ = shot_map[args.shot]
        scene.camera = bpy.data.objects[cname]
        out_dir = os.path.join(FRAMES_DIR, sname)
        os.makedirs(out_dir, exist_ok=True)
        t0 = time.time()
        frames = list(range(f0, f1 + 1, args.step))
        for idx, fr in enumerate(frames):
            scene.frame_set(fr)
            out_p = os.path.join(out_dir, f"f_{fr:04d}.png")
            scene.render.filepath = out_p
            bpy.ops.render.render(write_still=True)
            if (idx + 1) % 12 == 0 or idx == len(frames) - 1:
                el = time.time() - t0
                print(f"[Shot {sid} {sname}] {idx + 1}/{len(frames)} frames done ({el:.1f}s, {el/(idx+1):.2f}s/f)")


if __name__ == "__main__":
    main()
