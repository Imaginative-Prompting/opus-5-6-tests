import bpy, sys, time
print("VERSION", bpy.app.version_string, sys.version)
prefs = bpy.context.preferences.addons['cycles'].preferences
prefs.compute_device_type='METAL'
prefs.get_devices()
for d in prefs.devices: print("DEV", d.name, d.type, d.use, d.id)
import numpy; print("numpy", numpy.__version__)
try:
    import scipy; print("scipy", scipy.__version__)
except Exception as e: print("no scipy", e)
try:
    import numba; print("numba", numba.__version__)
except Exception as e: print("no numba", e)
print(sys.executable, sys.path)
print([e.identifier for e in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items])
