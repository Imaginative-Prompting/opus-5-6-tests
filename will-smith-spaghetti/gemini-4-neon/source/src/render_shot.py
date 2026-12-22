"""
Clean, resumable Cycles Metal frame-range renderer for Will Smith Eating Spaghetti.
Explicitly activates timeline-marker cameras and supports custom resolution/samples/step.
"""

import os
import sys
import time
import argparse
import bpy


def get_camera_for_frame(scene, fr):
    best_cam = scene.camera
    best_f = -10**9
    for m in scene.timeline_markers:
        if m.camera and m.frame <= fr and m.frame >= best_f:
            best_f = m.frame
            best_cam = m.camera
    return best_cam


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    parser = argparse.ArgumentParser()
    parser.add_argument("--start", type=int, required=True)
    parser.add_argument("--end", type=int, required=True)
    parser.add_argument("--step", type=int, default=1)
    parser.add_argument("--samples", type=int, default=64)
    parser.add_argument("--res_x", type=int, default=1920)
    parser.add_argument("--res_y", type=int, default=1080)
    parser.add_argument("--out", default="frames")
    parser.add_argument("--force", action="store_true")
    args = parser.parse_args(argv)

    scene = bpy.context.scene
    scene.render.engine = 'CYCLES'
    prefs = bpy.context.preferences.addons['cycles'].preferences
    prefs.compute_device_type = 'METAL'
    prefs.get_devices()
    for d in prefs.devices:
        d.use = (d.type == 'METAL')
    scene.cycles.device = 'GPU'
    scene.cycles.samples = args.samples
    scene.cycles.use_adaptive_sampling = True
    scene.cycles.adaptive_threshold = 0.035
    scene.cycles.use_denoising = True
    scene.cycles.denoiser = 'OPENIMAGEDENOISE'
    if hasattr(scene.cycles, "denoising_use_gpu"):
        scene.cycles.denoising_use_gpu = True
    scene.cycles.max_bounces = 4
    scene.cycles.diffuse_bounces = 2
    scene.cycles.glossy_bounces = 2
    scene.cycles.transmission_bounces = 2
    scene.cycles.transparent_max_bounces = 6
    scene.cycles.caustics_reflective = False
    scene.cycles.caustics_refractive = False
    scene.cycles.sample_clamp_indirect = 6.0
    scene.render.use_motion_blur = False  # Keep Apple M5 Ultra hardware MetalRT ON!
    scene.render.use_persistent_data = False

    # Drop head subsurf from 2 -> 1 (12,288 base quads -> 49,152 smooth quads, 4x faster CPU hair/subsurf rebuild!)
    head_obj = bpy.data.objects.get("Will_Head")
    if head_obj and "Subsurf" in head_obj.modifiers:
        head_obj.modifiers["Subsurf"].render_levels = 1

    scene.render.resolution_x = args.res_x
    scene.render.resolution_y = args.res_y
    scene.render.resolution_percentage = 100
    scene.render.image_settings.file_format = 'PNG'
    scene.render.image_settings.color_mode = 'RGB'

    out_dir = os.path.abspath(args.out)
    os.makedirs(out_dir, exist_ok=True)

    t_all = time.time()
    rendered = 0
    for fr in range(args.start, args.end + 1, args.step):
        fpath = os.path.join(out_dir, f"f_{fr:04d}.png")
        if (not args.force) and os.path.exists(fpath) and os.path.getsize(fpath) > 10000:
            continue
        t0 = time.time()
        scene.frame_set(fr)
        scene.camera = get_camera_for_frame(scene, fr)
        scene.render.filepath = fpath
        bpy.ops.render.render(write_still=True)
        rendered += 1
        if rendered == 1 or rendered % 12 == 0 or fr == args.end:
            print(f"[render_shot] f={fr:04d} ({scene.camera.name}) {time.time()-t0:.2f}s | done={rendered}", flush=True)

    print(f"[render_shot] Completed {rendered} frames ({args.start}..{args.end}) in {time.time()-t_all:.1f}s", flush=True)


if __name__ == "__main__":
    main()
