"""Blazing-fast studio-crisp Cycles MetalRT + GPU OIDN 1080p chunk renderer."""
import sys, os, argparse, time
import bpy

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
p = argparse.ArgumentParser()
p.add_argument("--start", type=int, required=True)
p.add_argument("--end", type=int, required=True)
p.add_argument("--step", type=int, default=1)
p.add_argument("--res", default="1920x1080")
p.add_argument("--samples", type=int, default=28)
p.add_argument("--thresh", type=float, default=0.030)
p.add_argument("--out_dir", default="frames_hd")
p.add_argument("--overwrite", action="store_true")
args = p.parse_args(argv)

w, h = [int(x) for x in args.res.split("x")]
os.makedirs(args.out_dir, exist_ok=True)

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
scene.cycles.adaptive_threshold = args.thresh
scene.cycles.use_denoising = True
scene.cycles.denoiser = 'OPENIMAGEDENOISE'
scene.cycles.denoising_input_passes = 'RGB_ALBEDO_NORMAL'
if hasattr(scene.cycles, "denoising_use_gpu"):
    scene.cycles.denoising_use_gpu = True

scene.cycles.max_bounces = 4
scene.cycles.diffuse_bounces = 1
scene.cycles.glossy_bounces = 2
scene.cycles.transmission_bounces = 3
scene.cycles.transparent_max_bounces = 2
scene.cycles.caustics_reflective = False
scene.cycles.caustics_refractive = False
scene.cycles.sample_clamp_indirect = 7.0
scene.render.use_persistent_data = True
scene.render.use_motion_blur = False
scene.render.use_compositing = False  # Optical bloom & vignette applied cleanly in multi-core post!

if scene.camera and scene.camera.data:
    scene.camera.data.dof.use_dof = False

scene.render.resolution_x = w
scene.render.resolution_y = h
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = 'PNG'
scene.render.image_settings.compression = 15

frames_to_render = []
for f in range(args.start, args.end + 1, args.step):
    fp = os.path.abspath(os.path.join(args.out_dir, f"f_{f:04d}.png"))
    if args.overwrite or not os.path.exists(fp):
        frames_to_render.append((f, fp))

t0 = time.time()
for f, fp in frames_to_render:
    scene.frame_set(f)
    scene.render.filepath = fp
    bpy.ops.render.render(write_still=True)

dt = time.time() - t0
n_f = len(frames_to_render)
print(f"[chunk] Rendered {n_f} frames ({args.start}..{args.end}) at {w}x{h} {args.samples}spp in {dt:.1f}s ({dt/max(1,n_f):.2f}s/frame)")
