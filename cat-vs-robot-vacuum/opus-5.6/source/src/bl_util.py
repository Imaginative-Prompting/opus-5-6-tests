"""Blender helpers: render setup, meshes from arrays, node shortcuts."""
import bpy, numpy as np, math, os
from mathutils import Vector, Matrix
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def reset(res=(1920,1080),spp=128,fps=24):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc=bpy.context.scene; sc.render.engine='CYCLES'
    p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices()
    for d in p.devices: d.use=d.type=='METAL'
    if os.environ.get('MRT'): p.metalrt=os.environ['MRT']
    print('METALRT',getattr(p,'metalrt','?'),flush=True)
    c=sc.cycles; c.device='GPU'; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=.015; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'
    try: c.denoising_use_gpu=True; c.denoising_input_passes='RGB_ALBEDO_NORMAL'; c.denoising_prefilter='ACCURATE'
    except Exception as e: print(e)
    c.max_bounces=8; c.diffuse_bounces=3; c.glossy_bounces=4; c.transmission_bounces=8; c.transparent_max_bounces=24; c.volume_bounces=0; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=6; c.sample_clamp_direct=0; c.blur_glossy=.5
    r=sc.render; r.resolution_x,r.resolution_y=res; r.fps=fps; r.use_persistent_data=True; r.image_settings.file_format='PNG'; r.film_transparent=False
    try: sc.cycles_curves.shape='RIBBONS'; sc.cycles_curves.subdivisions=2
    except Exception as e: print(e)
    sc.view_settings.view_transform='AgX'; sc.view_settings.look='AgX - Medium High Contrast'; return sc
def mesh(name,V,F,mats=(),matidx=None,smooth=True,uv=None,col=None,coll=None,link=True):
    me=bpy.data.meshes.new(name); V=np.asarray(V,np.float32); F=np.asarray(F,np.int32); k=F.shape[1]; me.vertices.add(len(V)); me.vertices.foreach_set('co',V.ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index',F.ravel()); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start',np.arange(0,F.size,k,dtype=np.int32))
    try: me.polygons.foreach_set('loop_total',np.full(len(F),k,np.int32))
    except Exception: pass
    for m in mats: me.materials.append(m)
    if matidx is not None: me.polygons.foreach_set('material_index',np.asarray(matidx,np.int32))
    me.update(calc_edges=True); me.shade_smooth() if smooth else me.shade_flat()
    if uv is not None: l=me.uv_layers.new(name='UVMap'); u=np.asarray(uv,np.float32); u=u[F.ravel()] if len(u)==len(V) and u.ndim==2 else u.reshape(-1,2); l.data.foreach_set('uv',u.ravel())
    if col is not None: a=me.color_attributes.new('Col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.concatenate([col,np.ones((len(col),1))],1).astype(np.float32).ravel())
    o=bpy.data.objects.new(name,me)
    if link: (coll or bpy.context.scene.collection).objects.link(o)
    return o
class N:
    """tiny node-graph helper"""
    def __init__(s,mat): mat.use_nodes=True; s.t=mat.node_tree; s.t.nodes.clear(); s.o=s.n('ShaderNodeOutputMaterial')
    def n(s,ty,**k):
        x=s.t.nodes.new(ty)
        for a,b in k.items(): setattr(x,a,b)
        return x
    def set(s,node,**k):
        for a,b in k.items():
            i=node.inputs[a.replace('_',' ')] if a.replace('_',' ') in node.inputs else node.inputs[a]
            if hasattr(b,'is_output') or 'NodeSocket' in type(b).__name__: s.t.links.new(b,i)
            else: i.default_value=(*b,1) if isinstance(b,(tuple,list)) and len(b)==3 and i.type=='RGBA' else b
        return node
    def link(s,a,b): s.t.links.new(a,b)
    def m(s,op,a,b=None,c=None,clamp=False):
        x=s.n('ShaderNodeMath',operation=op,use_clamp=clamp)
        for i,v in enumerate((a,b,c)):
            if v is None: continue
            if isinstance(v,(int,float)): x.inputs[i].default_value=v
            else: s.link(v,x.inputs[i])
        return x.outputs[0]
    def ramp(s,f,stops,interp='LINEAR'):
        x=s.n('ShaderNodeValToRGB'); e=x.color_ramp.elements; x.color_ramp.interpolation=interp
        while len(e)<len(stops): e.new(.5)
        for q,(p,c) in zip(e,stops): q.position=p; q.color=(*c,1) if len(c)==3 else c
        s.link(f,x.inputs[0]); return x.outputs[0]
    def mix(s,f,a,b,mode='MIX'):
        x=s.n('ShaderNodeMix',data_type='RGBA',blend_type=mode); 
        for i,v in ((0,f),(6,a),(7,b)):
            if isinstance(v,(int,float)): x.inputs[i].default_value=v
            elif isinstance(v,(tuple,list)): x.inputs[i].default_value=(*v,1) if len(v)==3 else v
            else: s.link(v,x.inputs[i])
        return x.outputs[2]
    def out(s,sh,disp=None): s.link(sh,s.o.inputs[0]); 
def pbr(name,color=(.8,.8,.8),rough=.5,metal=0,spec=.5,coat=0,emit=None,estr=0,trans=0,sss=0,ssc=(1,.4,.2),sheen=0,alpha=1,ior=1.5):
    m=bpy.data.materials.new(name); g=N(m); b=g.n('ShaderNodeBsdfPrincipled'); g.set(b,**{'Base Color':color,'Roughness':rough,'Metallic':metal,'Specular IOR Level':spec,'Coat Weight':coat,'Transmission Weight':trans,'IOR':ior,'Subsurface Weight':sss,'Sheen Weight':sheen,'Alpha':alpha})
    if sss: b.inputs['Subsurface Radius'].default_value=ssc; b.inputs['Subsurface Scale'].default_value=.004
    if emit: g.set(b,**{'Emission Color':emit,'Emission Strength':estr})
    g.out(b.outputs[0]); m['b']=b.name; return m
def look(o,target,roll=0): d=Vector(target)-o.location; o.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); 
def cam(loc,target,lens=50,fstop=None,focus=None,name='Cam'):
    c=bpy.data.cameras.new(name); o=bpy.data.objects.new(name,c); bpy.context.scene.collection.objects.link(o); o.location=loc; look(o,target); c.lens=lens; c.clip_start=.01
    if fstop: c.dof.use_dof=True; c.dof.aperture_fstop=fstop; c.dof.focus_distance=focus or (Vector(target)-Vector(loc)).length
    bpy.context.scene.camera=o; return o
def area(loc,target,size,power,color=(1,1,1),sizey=None,name='Area',spread=180):
    l=bpy.data.lights.new(name,'AREA'); l.energy=power; l.color=color; l.size=size; l.spread=math.radians(spread)
    if sizey: l.shape='RECTANGLE'; l.size_y=sizey
    o=bpy.data.objects.new(name,l); bpy.context.scene.collection.objects.link(o); o.location=loc; look(o,target); return o
def world(col=(.05,.06,.07),s=1):
    w=bpy.data.worlds.new('W'); bpy.context.scene.world=w; w.use_nodes=True; b=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value=(*col,1); b.inputs[1].default_value=s; return w
def fcurve_set(idblock,path,idx,frames,vals,interp='LINEAR'):
    """fast keyframes through the layered action API"""
    ad=idblock.animation_data or idblock.animation_data_create()
    if ad.action is None:
        ac=bpy.data.actions.new(idblock.name+'_act'); ad.action=ac; slot=ac.slots.new(id_type=idblock.id_type,name=idblock.name); ad.action_slot=slot; lay=ac.layers.new('L'); st=lay.strips.new(type='KEYFRAME')
    ac=ad.action; st=ac.layers[0].strips[0]; cb=st.channelbag(ad.action_slot,ensure=True); fc=cb.fcurves.find(path,index=idx) or cb.fcurves.new(path,index=idx); n=len(frames); fc.keyframe_points.clear(); fc.keyframe_points.add(n); co=np.empty(2*n,np.float32); co[0::2]=frames; co[1::2]=vals; fc.keyframe_points.foreach_set('co',co)
    fc.keyframe_points.foreach_set('interpolation',np.full(n,{'CONSTANT':0,'LINEAR':1,'BEZIER':2}[interp],np.int32)); fc.update(); return fc
def pc2(o,path,start=1):
    m=o.modifiers.new('cache','MESH_CACHE'); m.cache_format='PC2'; m.filepath=path; m.interpolation='LINEAR'; m.play_mode='SCENE'; m.deform_mode='OVERWRITE'; m.forward_axis='POS_Y'; m.up_axis='POS_Z'; m.frame_start=start; return m
