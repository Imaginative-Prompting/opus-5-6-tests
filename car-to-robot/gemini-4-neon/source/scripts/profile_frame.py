import bpy, time
scene = bpy.context.scene
print("cycles props matching denois:", [p.identifier for p in scene.cycles.bl_rna.properties if 'denois' in p.identifier])
print("render props matching comp:", [p.identifier for p in scene.render.bl_rna.properties if 'comp' in p.identifier])
print("Current denoising_use_gpu:", getattr(scene.cycles, "denoising_use_gpu", "N/A"))
print("Current compositor_device:", getattr(scene.render, "compositor_device", "N/A"))
print("Current compositor_denoise_device:", getattr(scene.render, "compositor_denoise_device", "N/A"))

prefs = bpy.context.preferences.addons['cycles'].preferences
prefs.compute_device_type = 'METAL'
prefs.get_devices()
for d in prefs.devices:
    d.use = (d.type == 'METAL')
scene.cycles.device = 'GPU'
scene.cycles.samples = 24
scene.cycles.use_adaptive_sampling = True
scene.cycles.adaptive_threshold = 0.035
scene.cycles.max_bounces = 4
scene.cycles.diffuse_bounces = 1
scene.cycles.glossy_bounces = 2
scene.render.use_motion_blur = False
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.frame_set(20)

# Test 1: GPU OIDN + GPU Compositor!
if hasattr(scene.cycles, "denoising_use_gpu"):
    scene.cycles.denoising_use_gpu = True
if hasattr(scene.render, "compositor_device"):
    scene.render.compositor_device = 'GPU'
scene.render.filepath = "//previews/prof_gpu_all.png"
t0 = time.time()
bpy.ops.render.render(write_still=True)
print(f"TEST 1 (GPU OIDN + GPU Comp): {time.time()-t0:.2f}s")

# Test 2: GPU OIDN + NO Compositor (we can do photographic bloom in 0.02s/frame or GPU comp!)
scene.render.use_compositing = False
scene.render.filepath = "//previews/prof_nocomp.png"
t0 = time.time()
bpy.ops.render.render(write_still=True)
print(f"TEST 2 (GPU OIDN + No Comp): {time.time()-t0:.2f}s")
