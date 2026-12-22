import bpy, time, sys

print("Blender version:", bpy.app.version_string)
print("Python version:", sys.version)
for mod in ['numpy', 'mathutils', 'bmesh']:
    try:
        __import__(mod)
        print("bpy mod:", mod, "OK")
    except Exception as e:
        print("bpy mod:", mod, "NO", e)

# Check Cycles Metal
prefs = bpy.context.preferences.addons['cycles'].preferences
prefs.compute_device_type = 'METAL'
prefs.get_devices()
for d in prefs.devices:
    print("Cycles device:", d.name, d.type, d.use)
    d.use = (d.type == 'METAL')

# Check render engines
print("Engines:", [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items])

# Check Principled BSDF inputs
mat = bpy.data.materials.new("Test")
mat.use_nodes = True
bsdf = mat.node_tree.nodes.get("Principled BSDF")
print("Principled inputs:", [i.name for i in bsdf.inputs])

# Check Compositor in Blender 5.2
scene = bpy.context.scene
print("Scene has use_nodes:", hasattr(scene, 'use_nodes'), "compositing_node_group:", hasattr(scene, 'compositing_node_group'))

# Quick 1-frame Metal Cycles benchmark at 1920x1080, 32 samples with denoiser
scene.render.engine = 'CYCLES'
scene.cycles.device = 'GPU'
scene.cycles.samples = 32
scene.cycles.use_denoising = True
scene.render.resolution_x = 1920
scene.render.resolution_y = 1080
scene.render.filepath = "//work/probe.png"
t0 = time.time()
bpy.ops.render.render(write_still=True)
print(f"Cycles Metal 1080p 32spp render took {time.time()-t0:.2f}s")
