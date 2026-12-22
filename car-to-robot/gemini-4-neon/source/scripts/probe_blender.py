import bpy, sys
print("Blender version:", bpy.app.version_string)
print("Python version:", sys.version)
prefs = bpy.context.preferences.addons['cycles'].preferences
prefs.compute_device_type = 'METAL'
prefs.get_devices()
for d in prefs.devices:
    print("Device:", d.name, d.type, d.use)
scene = bpy.context.scene
print("Render engines:", [e.identifier for e in scene.render.bl_rna.properties['engine'].enum_items])
print("Color mgmt view transforms:", [v.name for v in scene.view_settings.bl_rna.properties['view_transform'].enum_items])
print("Compositor attr:", hasattr(scene, 'compositing_node_group'), hasattr(scene, 'node_tree'), hasattr(scene, 'use_nodes'))
# Check Principled BSDF inputs
mat = bpy.data.materials.new("Test")
mat.use_nodes = True
bsdf = mat.node_tree.nodes.get("Principled BSDF")
print("Principled BSDF inputs:", [i.name for i in bsdf.inputs])
# Check World Sky texture types
world = bpy.data.worlds.new("W")
world.use_nodes = True
sky = world.node_tree.nodes.new("ShaderNodeTexSky")
print("Sky types:", [e.identifier for e in sky.bl_rna.properties['sky_type'].enum_items])
