import bpy, sys, time
print("VERSION", bpy.app.version_string, sys.version)
import numpy; print("numpy", numpy.__version__)
try:
    import scipy; print("scipy", scipy.__version__)
except Exception as e: print("no scipy", e)
prefs = bpy.context.preferences.addons['cycles'].preferences
prefs.compute_device_type='METAL'
prefs.refresh_devices()
for d in prefs.devices: print(d.name, d.type, d.use)
print([p for p in dir(prefs) if 'metal' in p.lower() or 'kernel' in p.lower()])
s=bpy.context.scene
print("engines", [e.identifier for e in s.render.bl_rna.properties['engine'].enum_items])
s.render.engine='CYCLES'
c=s.cycles
for p in c.bl_rna.properties:
    if p.identifier in ('rna_type','name'): continue
    try: print(p.identifier, getattr(c,p.identifier))
    except Exception as e: print(p.identifier,'ERR')
