import bpy, sys, time
print(bpy.app.version_string, sys.version)
import numpy; print('numpy', numpy.__version__)
p = bpy.context.preferences.addons['cycles'].preferences
p.compute_device_type='METAL'
p.get_devices()
for d in p.devices: print(d.name, d.type, d.use)
print([x for x in dir(p) if 'metal' in x.lower()])
print('metalrt', getattr(p,'metalrt',None), getattr(p,'use_metalrt',None))
print([e.identifier for e in bpy.types.CyclesRenderSettings.bl_rna.properties['denoiser'].enum_items] if hasattr(bpy.types,'CyclesRenderSettings') else None)
try:
    import scipy; print('scipy', scipy.__version__)
except Exception as e: print(e)
