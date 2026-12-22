import bpy
prefs=bpy.context.preferences.addons['cycles'].preferences
prefs.compute_device_type='METAL'
prefs.get_devices()
print([(d.name,d.type) for d in prefs.devices])
print(bpy.context.scene.view_settings.view_transform)
for p in bpy.context.scene.render.image_settings.bl_rna.properties:
    if p.type=='ENUM':print(p.identifier,[i.identifier for i in p.enum_items])
