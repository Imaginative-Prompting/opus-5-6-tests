import bpy, time, sys
print(bpy.app.version_string, sys.version)
prefs = bpy.context.preferences.addons['cycles'].preferences
prefs.compute_device_type='METAL'
prefs.get_devices()
for d in prefs.devices:
    print(d.name, d.type, d.use)
    d.use = (d.type=='METAL')
import numpy; print('numpy', numpy.__version__)
try:
    import scipy; print('scipy', scipy.__version__)
except Exception as e: print('no scipy', e)
sc=bpy.context.scene
sc.render.engine='CYCLES'
sc.cycles.device='GPU'
for e in ('BLENDER_EEVEE','BLENDER_EEVEE_NEXT','BLENDER_WORKBENCH'):
    try:
        sc.render.engine=e; print('ok engine',e)
    except Exception as ex: print('no engine', e)
sc.render.engine='CYCLES'
# clear
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
import math, random
random.seed(1)
bpy.ops.mesh.primitive_plane_add(size=20)
for i in range(200):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,radius=0.2+random.random()*0.3,location=(random.uniform(-4,4),random.uniform(-4,4),0.4))
    o=bpy.context.object
    m=bpy.data.materials.new('m'); 
    b=m.node_tree.nodes['Principled BSDF'] if m.node_tree else None
    if b: 
        b.inputs['Base Color'].default_value=(random.random(),random.random(),random.random(),1)
        b.inputs['Subsurface Weight'].default_value=1.0
    o.data.materials.append(m)
cam=bpy.data.cameras.new('c'); co=bpy.data.objects.new('c',cam); sc.collection.objects.link(co)
co.location=(0,-9,5); co.rotation_euler=(math.radians(62),0,0); sc.camera=co
w=bpy.data.worlds.new('w'); sc.world=w; w.color=(0.6,0.7,0.9)
sc.render.resolution_x=1920; sc.render.resolution_y=1080
sc.cycles.samples=128; sc.cycles.use_denoising=True
try: sc.cycles.denoising_use_gpu=True
except Exception as e: print(e)
sc.render.filepath='//work/_t.png'
import os
sc.render.filepath=os.path.join(os.getcwd(),'work','_t.png')
for i in range(3):
    t=time.time(); bpy.ops.render.render(write_still=True); print('render time', time.time()-t)
