import bpy, time, math, numpy as np, sys
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.engine='CYCLES'
prefs = bpy.context.preferences.addons['cycles'].preferences
prefs.compute_device_type='METAL'; prefs.get_devices()
for d in prefs.devices: d.use = d.type=='METAL'
try: print('hwrt', prefs.metalrt)
except Exception as e: print(e)
sc.cycles.device='GPU'
sc.render.resolution_x=1920; sc.render.resolution_y=1080
sc.cycles.samples=128
sc.cycles.use_denoising=True
sc.cycles.denoiser='OPENIMAGEDENOISE'
try: sc.cycles.denoising_use_gpu=True
except Exception as e: print(e)
# room
def mat(name,col,rough=.5):
    m=bpy.data.materials.new(name); m.use_nodes=True
    b=m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough
    return m
bpy.ops.mesh.primitive_plane_add(size=8); f=bpy.context.object; f.data.materials.append(mat('fl',(.35,.2,.1),.3))
for loc,rot in [((0,4,1.5),(math.pi/2,0,0)),((-4,0,1.5),(0,math.pi/2,0)),((0,0,3),(0,0,0)),((0,-4,1.5),(math.pi/2,0,0))]:
    bpy.ops.mesh.primitive_plane_add(size=8,location=loc,rotation=rot); bpy.context.object.data.materials.append(mat('w',(.8,.78,.74),.8))
bpy.ops.object.light_add(type='SUN',rotation=(0,math.radians(60),math.radians(20))); bpy.context.object.data.energy=6
bpy.ops.object.light_add(type='AREA',location=(3.9,0,1.5),rotation=(0,math.radians(90),0)); L=bpy.context.object.data; L.energy=100; L.size=2.5
# fur ball
bpy.ops.mesh.primitive_uv_sphere_add(radius=.2,location=(0,0,.25),segments=64,ring_count=32); bpy.context.object.data.materials.append(mat('s',(.6,.3,.1)))
N=250000; K=6
rng=np.random.default_rng(0)
d=rng.normal(size=(N,3)); d/=np.linalg.norm(d,axis=1)[:,None]
root=d*.2+np.array([0,0,.25])
t=np.linspace(0,1,K)[None,:,None]
dirv=d+np.array([.8,0,-.4]); dirv/=np.linalg.norm(dirv,axis=1)[:,None]
P=root[:,None,:]+ (d[:,None,:]*(t-0.5*t**2)+dirv[:,None,:]*0.6*t**2)*0.025
cu=bpy.data.hair_curves.new('h'); cu.add_curves([K]*N)
cu.points.foreach_set('position',P.astype(np.float32).ravel())
r=np.broadcast_to((0.0001*(1-t*0.8)),(N,K,1)).astype(np.float32).ravel()
ra=cu.attributes.new('radius','FLOAT','POINT'); ra.data.foreach_set('value',r)
o=bpy.data.objects.new('h',cu); sc.collection.objects.link(o)
m=bpy.data.materials.new('hair'); m.use_nodes=True; nt=m.node_tree; nt.nodes.clear()
h=nt.nodes.new('ShaderNodeBsdfHairPrincipled'); h.inputs['Color'].default_value=(.6,.28,.08,1)
ou=nt.nodes.new('ShaderNodeOutputMaterial'); nt.links.new(h.outputs[0],ou.inputs[0]); cu.materials.append(m)
sc.cycles_curves.shape='RIBBONS' if len(sys.argv)<0 else 'RIBBONS'
bpy.ops.object.camera_add(location=(0.9,-1.1,.5)); c=bpy.context.object; sc.camera=c
from mathutils import Vector
c.rotation_euler=(Vector((0,0,.25))-c.location).to_track_quat('-Z','Y').to_euler(); c.data.lens=50
sc.render.filepath='//../test/bench.png'
sc.render.filepath='./test/bench.png'
sc.render.use_persistent_data=True
for i in range(3):
    t0=time.time(); bpy.ops.render.render(write_still=True); print('RENDER',i,time.time()-t0)
sc.render.use_motion_blur=True
t0=time.time(); bpy.ops.render.render(write_still=True); print('RENDER MB',time.time()-t0)
