import bpy, time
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
scene.cycles.use_denoising = True
print("Denoisers:", [i.identifier for i in scene.cycles.bl_rna.properties['denoiser'].enum_items])
print("Current denoiser:", scene.cycles.denoiser)
for vt in ['AgX', 'Filmic', 'Standard']:
    try:
        scene.view_settings.view_transform = vt
        print("View transform OK:", vt)
    except Exception as e:
        print("View transform FAIL:", vt, e)
scene.view_settings.view_transform = 'AgX'
for lk in ['AgX - High Contrast', 'AgX - Punchy', 'AgX - Medium High Contrast', 'None']:
    try:
        scene.view_settings.look = lk
        print("Look OK:", lk)
    except Exception as e:
        print("Look FAIL:", lk, e)

# Check compositor in Blender 5.2
ng = bpy.data.node_groups.new("CompTree", "CompositorNodeTree")
scene.compositing_node_group = ng
print("Compositor node group OK:", scene.compositing_node_group.name)
try:
    n_rl = ng.nodes.new("CompositorNodeRLayers")
    n_glare = ng.nodes.new("CompositorNodeGlare")
    print("Glare props:", [p.identifier for p in n_glare.bl_rna.properties])
    print("Glare inputs:", [i.name for i in n_glare.inputs])
    # Check output node type in 5.2
    for t in ["CompositorNodeComposite", "NodeGroupOutput"]:
        try:
            n = ng.nodes.new(t)
            print("Comp out OK:", t)
        except Exception as e:
            print("Comp out FAIL:", t, e)
except Exception as e:
    print("Comp error:", e)

# Quick benchmark of 1920x1080 Cycles Metal render
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.filepath = "//previews/bench.png"
bpy.ops.mesh.primitive_monkey_add(location=(0,0,0))
cam_data = bpy.data.cameras.new("Cam")
cam = bpy.data.objects.new("Cam", cam_data)
scene.collection.objects.link(cam)
cam.location = (0, -4, 1)
cam.rotation_euler = (1.35, 0, 0)
scene.camera = cam
t0 = time.time()
bpy.ops.render.render(write_still=True)
print(f"Cycles 1080p 64spp render time: {time.time()-t0:.2f}s")
