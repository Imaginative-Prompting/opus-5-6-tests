# Blender helpers: node DSL, meshes, curves, lights, cameras.  Scene unit = 1 cm.  Head space (mm, y up, z forward) -> (x,-z,y)/10.
import bpy, numpy as np, math
from mathutils import Matrix, Vector
S=.1
def B(V): V=np.asarray(V,dtype=np.float32); return np.stack([V[...,0]*S,-V[...,2]*S,V[...,1]*S],-1)
class NT:
    def __init__(s,nt,clear=True):
        s.t=nt
        if clear: nt.nodes.clear()
    def __call__(s,typ,_i=None,_o=0,**kw):
        n=s.t.nodes.new(typ)
        for k,v in kw.items(): setattr(n,k,v)
        for k,v in (_i or {}).items(): s.set(n,k,v)
        return n if _o is None else n.outputs[_o]
    def set(s,n,k,v):
        try: so=n.inputs[k]
        except KeyError:
            so=next((q for q in n.inputs if q.name==k or q.identifier==k),None)
            if so is None: print('!! no socket',n.bl_idname,k,[q.name for q in n.inputs]); return
        if isinstance(v,bpy.types.NodeSocket): s.t.links.new(v,so)
        elif isinstance(v,bpy.types.Node): s.t.links.new(v.outputs[0],so)
        else:
            if so.type=='RGBA' and not np.isscalar(v) and len(v)==3: v=(*v,1.)
            so.default_value=v
    # shorthand
    def attr(s,name,o='Fac'): return s('ShaderNodeAttribute',None,o,attribute_name=name)
    def m(s,op,a,b=0.,c=0.,clamp=False): return s('ShaderNodeMath',{0:a,1:b,2:c},0,operation=op,use_clamp=clamp)
    def mul(s,a,b): return s.m('MULTIPLY',a,b)
    def add(s,a,b): return s.m('ADD',a,b)
    def rng(s,v,a,b,c=0.,d=1.,smooth=True): return s('ShaderNodeMapRange',{'Value':v,'From Min':a,'From Max':b,'To Min':c,'To Max':d},0,interpolation_type='SMOOTHSTEP' if smooth else 'LINEAR',clamp=True)
    def mix(s,f,a,b,mode='MIX'):
        n=s('ShaderNodeMix',None,None,data_type='RGBA',blend_type=mode,clamp_factor=True); s.set(n,0,f); s.set(n,6,a); s.set(n,7,b); return n.outputs[2]
    def vscale(s,v,k):
        if np.isscalar(k): k=(k,k,k)
        return s('ShaderNodeVectorMath',{0:v,1:k},0,operation='MULTIPLY')
    def noise(s,v,scale,detail=3.,rough=.55,dist=0.,o=0,**kw): return s('ShaderNodeTexNoise',{'Vector':v,'Scale':scale,'Detail':detail,'Roughness':rough,'Distortion':dist},o,**kw)
    def voro(s,v,scale,o=0,rand=1.,**kw): return s('ShaderNodeTexVoronoi',{'Vector':v,'Scale':scale,'Randomness':rand},o,**kw)
    def ramp(s,f,stops,interp='LINEAR'):
        n=s('ShaderNodeValToRGB',{0:f},None); r=n.color_ramp; r.interpolation=interp
        while len(r.elements)<len(stops): r.elements.new(.5)
        for e,(p,c) in zip(r.elements,stops): e.position=p; e.color=(*c,1.) if len(c)==3 else c
        return n.outputs[0]
    def bump(s,h,dist,strength=1.,normal=None):
        d={'Height':h,'Distance':dist,'Strength':strength}
        if normal is not None: d['Normal']=normal
        return s('ShaderNodeBump',d,0)
    def out(s,shader,disp=None,vol=None):
        o=s('ShaderNodeOutputMaterial',None,None)
        if shader is not None: s.set(o,'Surface',shader)
        if disp is not None: s.set(o,'Displacement',disp)
        if vol is not None: s.set(o,'Volume',vol)
        return o
def mat(name,fn,**kw):
    m=bpy.data.materials.new(name); m.use_nodes=True; n=NT(m.node_tree); fn(n)
    for k,v in kw.items(): setattr(m,k,v)
    return m
def pbsdf(n,**kw):
    al=dict(color='Base Color',rough='Roughness',metal='Metallic',ior='IOR',alpha='Alpha',normal='Normal',sss='Subsurface Weight',sssr='Subsurface Radius',ssss='Subsurface Scale',sssa='Subsurface Anisotropy',spec='Specular IOR Level',trans='Transmission Weight',coat='Coat Weight',coatr='Coat Roughness',coatn='Coat Normal',coati='Coat IOR',sheen='Sheen Weight',sheenr='Sheen Roughness',sheent='Sheen Tint',emit='Emission Color',emits='Emission Strength',dr='Diffuse Roughness',aniso='Anisotropic')
    p=n('ShaderNodeBsdfPrincipled',None,None)
    if 'method' in kw: p.subsurface_method=kw.pop('method')
    for k,v in kw.items(): n.set(p,al[k],v)
    return p.outputs[0]
def link(o,coll=None): (coll or bpy.context.scene.collection).objects.link(o); return o
def mesh(name,V,F,mats=(),smooth=True,attrs=None,conv=True,coll=None,uv=None):
    V=B(V) if conv else np.asarray(V,np.float32); me=bpy.data.meshes.new(name); F=np.asarray(F,np.int32); n,k=F.shape; me.vertices.add(len(V)); me.vertices.foreach_set('co',V.ravel()); me.loops.add(n*k); me.loops.foreach_set('vertex_index',F.ravel()); me.polygons.add(n); me.polygons.foreach_set('loop_start',np.arange(n,dtype=np.int32)*k)
    try: me.polygons.foreach_set('loop_total',np.full(n,k,np.int32))
    except Exception: pass
    if smooth: me.polygons.foreach_set('use_smooth',np.ones(n,bool))
    me.update(calc_edges=True)
    for a,v in (attrs or {}).items():
        v=np.asarray(v,np.float32); ty='FLOAT' if v.ndim==1 else ('FLOAT_VECTOR' if v.shape[1]==3 else 'FLOAT_COLOR'); at=me.attributes.new(a,ty,'POINT'); at.data.foreach_set({'FLOAT':'value','FLOAT_VECTOR':'vector','FLOAT_COLOR':'color'}[ty],v.ravel())
    if uv is not None: l=me.uv_layers.new(name='UVMap'); l.data.foreach_set('uv',np.asarray(uv,np.float32)[F.ravel()].ravel())
    o=bpy.data.objects.new(name,me)
    for m in (mats if isinstance(mats,(list,tuple)) else [mats]): me.materials.append(m)
    return link(o,coll)
def setv(o,V,vel=None,conv=True):
    me=o.data; me.vertices.foreach_set('co',(B(V) if conv else np.asarray(V,np.float32)).ravel()); 
    if vel is not None:
        a=me.attributes.get('velocity') or me.attributes.new('velocity','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',(B(vel) if conv else np.asarray(vel,np.float32)).ravel())
    me.update(); me.update_tag()
def curves(name,P,rad,mats=(),attrs=None,conv=True,coll=None):
    # P: (n,k,3); rad: (n,k) in mm
    n,k=P.shape[:2]; c=bpy.data.hair_curves.new(name); c.add_curves([k]*n); setc(c,P,rad,conv=conv)
    for a,(dom,v) in (attrs or {}).items(): at=c.attributes.new(a,'FLOAT',dom); at.data.foreach_set('value',np.asarray(v,np.float32).ravel())
    try: c.set_types(type='CATMULL_ROM')
    except Exception: pass
    o=bpy.data.objects.new(name,c)
    for m in (mats if isinstance(mats,(list,tuple)) else [mats]): c.materials.append(m)
    return link(o,coll)
def setc(c,P,rad=None,vel=None,conv=True):
    p=(B(P) if conv else np.asarray(P,np.float32)).ravel(); at=c.attributes.get('position') or c.attributes.new('position','FLOAT_VECTOR','POINT'); at.data.foreach_set('vector',p)
    if rad is not None: r=c.attributes.get('radius') or c.attributes.new('radius','FLOAT','POINT'); r.data.foreach_set('value',(np.asarray(rad,np.float32)*(S if conv else 1)).ravel())
    if vel is not None: a=c.attributes.get('velocity') or c.attributes.new('velocity','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',(B(vel) if conv else np.asarray(vel,np.float32)).ravel())
    c.update_tag()
def look(o,loc,tgt,roll=0.):
    loc=Vector(loc); d=(Vector(tgt)-loc); q=d.to_track_quat('-Z','Y'); o.matrix_world=Matrix.Translation(loc)@q.to_matrix().to_4x4()@Matrix.Rotation(roll,4,'Z')
def area(name,loc,tgt,size,power,col=(1,1,1),sy=None,spread=math.pi,vis=False,coll=None):
    l=bpy.data.lights.new(name,'AREA'); l.energy=power*1e4*1e-4*1e4 if False else power; l.color=col; l.size=size; l.shape='RECTANGLE' if sy else 'DISK'; l.spread=spread
    if sy: l.size_y=sy
    o=bpy.data.objects.new(name,l); look(o,loc,tgt); o.visible_camera=vis; return link(o,coll)
KL=25.
def setlens(o,mm,f): c=o.data; c.sensor_width=36*KL; c.sensor_fit='HORIZONTAL'; c.lens=mm*KL; c.dof.aperture_fstop=f*KL/100.
def camera(name='cam',lens=50,clip=(.5,5000)):
    c=bpy.data.cameras.new(name); c.lens=lens; c.clip_start,c.clip_end=clip; c.sensor_width=36; o=bpy.data.objects.new(name,c); link(o); bpy.context.scene.camera=o; return o
def setup(w=1920,h=1080,spp=128,noise=.02,bounces=8,denoise=True,look_='AgX - Medium High Contrast',exposure=0.):
    sc=bpy.context.scene; sc.render.engine='CYCLES'; sc.render.resolution_x,sc.render.resolution_y,sc.render.resolution_percentage=w,h,100; c=sc.cycles; c.device='GPU'; p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices()
    for d in p.devices: d.use=d.type=='METAL'
    c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=noise; c.use_denoising=denoise; c.denoiser='OPENIMAGEDENOISE'
    try: c.denoising_use_gpu=True
    except Exception: pass
    c.max_bounces=bounces; c.diffuse_bounces=4; c.glossy_bounces=4; c.transmission_bounces=8; c.transparent_max_bounces=16; c.caustics_reflective=False; c.caustics_refractive=False; c.sample_clamp_indirect=6.; c.sample_clamp_direct=0.; sc.render.film_transparent=False
    try: sc.cycles_curves.shape='RIBBONS'; sc.cycles_curves.subdivisions=3
    except Exception: pass
    sc.render.use_persistent_data=True; sc.view_settings.view_transform='AgX'; sc.view_settings.look=look_; sc.view_settings.exposure=exposure; sc.render.image_settings.file_format='PNG'; sc.render.image_settings.color_depth='8'; return sc
def clean():
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
def world(col,strength=1.):
    w=bpy.data.worlds.new('w'); bpy.context.scene.world=w; w.use_nodes=True; n=NT(w.node_tree); b=n('ShaderNodeBackground',{'Color':col,'Strength':strength}); o=n('ShaderNodeOutputWorld',{'Surface':b},None); return w
