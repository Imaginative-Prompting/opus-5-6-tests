"""Blender-side helpers: meshes, curves, materials, render settings. Scene units: metres."""
import bpy, numpy as np, math, os
from mathutils import Matrix, Vector

def reset():
    for c in (bpy.data.objects,bpy.data.meshes,bpy.data.materials,bpy.data.lights,bpy.data.cameras,bpy.data.hair_curves):
        for x in list(c): c.remove(x)
def link(o,col=None): (col or bpy.context.scene.collection).objects.link(o); return o

def mesh(name,V,F,mat=None,smooth=True,uv=None,attrs=None,col=None):
    """V (n,3) metres, F (m,3|4) uniform polygons"""
    V=np.asarray(V,np.float32); F=np.asarray(F,np.int32); k=F.shape[1]; m=bpy.data.meshes.new(name)
    m.vertices.add(len(V)); m.vertices.foreach_set('co',V.ravel())
    m.loops.add(F.size); m.loops.foreach_set('vertex_index',F.ravel())
    m.polygons.add(len(F)); m.polygons.foreach_set('loop_start',np.arange(0,F.size,k,dtype=np.int32))
    m.polygons.foreach_set('use_smooth',np.full(len(F),bool(smooth)))      # new meshes are smooth unless told otherwise
    m.update(calc_edges=True)
    for n,a in (attrs or {}).items(): attr(m,n,a)
    if uv is not None:
        l=m.uv_layers.new(name='UVMap'); l.uv.foreach_set('vector',np.asarray(uv,np.float32)[F.ravel()].ravel() if len(uv)==len(V) else np.asarray(uv,np.float32).ravel())
    o=bpy.data.objects.new(name,m); link(o,col)
    if mat: m.materials.append(mat)
    return o
def attr(m,name,a,domain='POINT'):
    a=np.asarray(a,np.float32)
    if a.ndim==1: m.attributes.new(name,'FLOAT',domain).data.foreach_set('value',a)
    elif a.shape[1]==3: m.attributes.new(name,'FLOAT_VECTOR',domain).data.foreach_set('vector',a.ravel())
    elif a.shape[1]==4: m.attributes.new(name,'FLOAT_COLOR',domain).data.foreach_set('color',a.ravel())
def hair(name,G,R,mat=None,col=None):
    """G (n,k,3) metres, R (n,k) metres"""
    n,k=G.shape[:2]; c=bpy.data.hair_curves.new(name); c.add_curves([k]*n)
    c.attributes['position'].data.foreach_set('vector',np.asarray(G,np.float32).ravel())
    (c.attributes.get('radius') or c.attributes.new('radius','FLOAT','POINT')).data.foreach_set('value',np.asarray(R,np.float32).ravel())
    o=bpy.data.objects.new(name,c); link(o,col)
    if mat: c.materials.append(mat)
    return o

# ---------- node helper
class NT:
    def __init__(s,mat):
        s.m=mat; s.t=mat.node_tree; s.t.nodes.clear(); s.n=s.t.nodes; s.l=s.t.links
        s.out=s.n.new('ShaderNodeOutputMaterial')
    def add(s,typ,inp=None,**props):
        nd=s.n.new(typ)
        for k,v in props.items(): setattr(nd,k,v)
        for k,v in (inp or {}).items(): s.set(nd,k,v)
        return nd
    def set(s,nd,k,v):
        i=nd.inputs[k]
        if isinstance(v,bpy.types.NodeSocket): s.l.new(v,i)
        elif isinstance(v,bpy.types.Node): s.l.new(v.outputs[0],i)
        else: i.default_value=v
    def math(s,op,a,b=0.0,c=None,clamp=False):
        nd=s.n.new('ShaderNodeMath'); nd.operation=op; nd.use_clamp=clamp; s.set(nd,0,a); s.set(nd,1,b)
        if c is not None: s.set(nd,2,c)
        return nd.outputs[0]
    def vmath(s,op,a,b=(0,0,0),scale=None):
        nd=s.n.new('ShaderNodeVectorMath'); nd.operation=op; s.set(nd,0,a)
        if scale is not None: nd.inputs['Scale'].default_value=scale
        else: s.set(nd,1,b)
        return nd.outputs[0] if op not in ('LENGTH','DOT_PRODUCT') else nd.outputs['Value']
    def mix(s,f,a,b,mode='MIX'):
        nd=s.n.new('ShaderNodeMix'); nd.data_type='RGBA'; nd.blend_type=mode; s.set(nd,0,f)
        for i,v in ((6,a),(7,b)):
            if isinstance(v,(bpy.types.NodeSocket,bpy.types.Node)): s.set(nd,i,v)
            else: nd.inputs[i].default_value=tuple(v)+((1,) if len(v)==3 else ())
        return nd.outputs[2]
    def ramp(s,f,stops,interp='LINEAR'):
        nd=s.n.new('ShaderNodeValToRGB'); s.set(nd,0,f); e=nd.color_ramp; e.interpolation=interp
        while len(e.elements)<len(stops): e.elements.new(0.5)
        for el,(p,c) in zip(e.elements,stops):
            el.position=p; el.color=(tuple(c)+(1,))[:4] if hasattr(c,'__len__') else (c,c,c,1)
        return nd.outputs[0]
    def noise(s,vec,scale,detail=4,rough=0.55,dist=0.0):
        nd=s.add('ShaderNodeTexNoise',dict(Vector=vec,Scale=scale,Detail=detail,Roughness=rough,Distortion=dist)); return nd.outputs[0]
    def attr(s,name): return s.add('ShaderNodeAttribute',attribute_name=name)
    def bump(s,h,strength,dist,normal=None):
        nd=s.add('ShaderNodeBump',dict(Height=h,Strength=strength,Distance=dist))
        if normal is not None: s.set(nd,'Normal',normal)
        return nd.outputs[0]
    def surf(s,sh): s.l.new(sh.outputs[0] if isinstance(sh,bpy.types.Node) else sh,s.out.inputs['Surface'])
def mat(name):
    m=bpy.data.materials.new(name); m.use_nodes=True; return m
def principled(name,color=(.8,.8,.8),rough=0.5,metal=0.0,**inp):
    m=mat(name); t=NT(m); b=t.add('ShaderNodeBsdfPrincipled',{'Base Color':tuple(color)+(1,),'Roughness':rough,'Metallic':metal})
    for k,v in inp.items(): t.set(b,k,v)
    t.surf(b); return m

# ---------- people materials
def skin(name,age=0.0,tint=(1,1,1),scalp=None):
    """expects point attributes 'col' (rgb), 'rest' (metres, neutral head space)"""
    m=mat(name); t=NT(m); rest=t.attr('rest').outputs['Vector']; col=t.attr('col').outputs['Color']
    blot=t.noise(rest,55,5,0.6); mott=t.noise(rest,240,3,0.6)
    c=t.mix(t.ramp(blot,[(0.40,0.0),(0.68,0.42)]),col,(0.62,0.25,0.18),'MIX')
    c=t.mix(0.75,col,c)
    c=t.mix(t.ramp(mott,[(0.35,0.10),(0.7,0.0)]),c,(0.36,0.17,0.11),'MIX')
    if age>0:
        sp=t.noise(rest,78,3,0.55,0.4); sp2=t.noise(rest,26,2,0.5)
        k=t.math('MULTIPLY',t.ramp(sp,[(0.60,0.0),(0.72,1.0)]),t.ramp(sp2,[(0.46,0.0),(0.66,0.36*age)]))
        c=t.mix(k,c,(0.27,0.13,0.075))
    pores=t.add('ShaderNodeTexVoronoi',dict(Vector=rest,Scale=1150.0),feature='F1').outputs[0]
    fine=t.noise(rest,1500,3,0.6); cr=t.noise(rest,420,4,0.65)
    h=t.math('ADD',t.math('MULTIPLY',pores,0.55),t.math('ADD',t.math('MULTIPLY',fine,0.35),t.math('MULTIPLY',cr,0.6+0.8*age)))
    b=t.bump(h,0.22+0.12*age,0.0009)
    oil=t.ramp(t.noise(rest,90,3,0.5),[(0.3,0.36),(0.75,0.50)])
    wet=t.attr('wet').outputs['Fac']; r=t.math('SUBTRACT',oil,t.math('MULTIPLY',wet,0.30))
    sw=1.0
    if scalp: sc=t.attr('scalp').outputs['Fac']; c=t.mix(sc,c,scalp); sw=t.math('MULTIPLY',t.attr('sss').outputs['Fac'],t.math('SUBTRACT',1.0,sc))
    p=t.add('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':r,'Subsurface Weight':sw,'Subsurface Radius':(1.0,0.32,0.15),'Subsurface Scale':0.0062,'Specular IOR Level':0.45,'Normal':b,'Coat Weight':t.math('ADD',0.05,t.math('MULTIPLY',wet,0.8)),'Coat Roughness':0.16,'Sheen Weight':0.10,'Sheen Roughness':0.4})
    try: p.subsurface_method='RANDOM_WALK_SKIN'; p.inputs['Subsurface IOR'].default_value=1.4
    except Exception: pass
    t.surf(p); return m
def hairmat(name,melanin=0.8,red=0.5,rough=0.3,radial=0.35,rand=0.25,tint=None,coat=0.0,mixed=None):
    m=mat(name); t=NT(m); h=t.add('ShaderNodeBsdfHairPrincipled');
    if tint is None: h.parametrization='MELANIN'; h.inputs['Melanin'].default_value=melanin; h.inputs['Melanin Redness'].default_value=red
    else: h.parametrization='COLOR'; h.inputs['Color'].default_value=tuple(tint)+(1,)
    for k,v in (('Roughness',rough),('Radial Roughness',radial),('Random Color',rand),('Random Roughness',0.2),('Coat',coat)):
        if k in h.inputs: h.inputs[k].default_value=v
    inf=t.add('ShaderNodeHairInfo');
    if 'Random' in h.inputs: t.l.new(inf.outputs['Random'],h.inputs['Random'])
    if mixed: t.l.new(t.ramp(inf.outputs['Random'],mixed),h.inputs['Color'])          # grey hair is dark and white strands side by side, not one pale colour
    t.surf(h); return m
def eye_mats(iris=(0.20,0.105,0.045),vein=0.35):
    """eyeball material driven by object-space direction: iris disc at -Y. r = distance from the optical axis / eye radius"""
    m=mat('eye'); t=NT(m); co=t.attr('rest').outputs['Vector']; sep=t.add('ShaderNodeSeparateXYZ',dict(Vector=co))
    x,y,z=sep.outputs; r=t.math('SQRT',t.math('ADD',t.math('MULTIPLY',x,x),t.math('MULTIPLY',z,z)))
    a=t.math('ARCTAN2',z,x); ca=t.add('ShaderNodeCombineXYZ',dict(X=t.math('MULTIPLY',t.math('COSINE',a),4.0),Y=t.math('MULTIPLY',t.math('SINE',a),4.0),Z=t.math('MULTIPLY',r,3.0)))
    fib=t.noise(ca,3.6,6,0.7,0.6); fib2=t.noise(ca,11.0,4,0.7,0.3)
    dark=tuple(v*0.22 for v in iris); light=tuple(min(1,v*2.6+0.03) for v in iris)
    ir=t.mix(t.ramp(fib,[(0.33,0.0),(0.70,1.0)]),dark,light); ir=t.mix(t.ramp(fib2,[(0.4,0.45),(0.7,0.0)]),ir,dark)
    ring=t.ramp(r,[(0.150,0.85),(0.215,0.25),(0.33,0.0),(0.405,0.15),(0.455,0.95)]); ir=t.mix(ring,ir,(0.012,0.008,0.006))
    warm=t.ramp(r,[(0.17,0.0),(0.22,0.20),(0.30,0.0)]); ir=t.mix(warm,ir,(0.42,0.19,0.05))
    pup=t.ramp(r,[(0.152,1.0),(0.168,0.0)]); ir=t.mix(pup,ir,(0.0015,0.0015,0.0015))
    vn=t.noise(co,16,6,0.75,2.2); vv=t.ramp(vn,[(0.485,0.0),(0.50,1.0),(0.515,0.0)]); edge=t.ramp(r,[(0.55,0.0),(0.98,1.0)])
    scl=t.mix(t.math('MULTIPLY',edge,0.42),(0.80,0.765,0.735),(0.74,0.46,0.40)); scl=t.mix(t.math('MULTIPLY',t.math('MULTIPLY',vv,edge),vein),scl,(0.55,0.06,0.04))
    lim=t.ramp(r,[(0.445,0.0),(0.50,1.0)]); c=t.mix(lim,ir,scl)
    p=t.add('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':t.mix(lim,(0.35,)*3,(0.28,)*3),'Subsurface Weight':t.math('MULTIPLY',lim,0.55),'Subsurface Radius':(1,0.45,0.3),'Subsurface Scale':0.0025,'Specular IOR Level':0.3})
    t.surf(p)
    g=mat('cornea'); t=NT(g); gl=t.add('ShaderNodeBsdfPrincipled',{'Base Color':(1,1,1,1),'Roughness':0.015,'IOR':1.25,'Transmission Weight':1.0}); tr=t.add('ShaderNodeBsdfTransparent')
    lp=t.add('ShaderNodeLightPath'); mx=t.add('ShaderNodeMixShader'); t.l.new(t.math('MAXIMUM',lp.outputs['Is Shadow Ray'],lp.outputs['Is Diffuse Ray']),mx.inputs[0]); t.l.new(gl.outputs[0],mx.inputs[1]); t.l.new(tr.outputs[0],mx.inputs[2]); t.surf(mx)
    return m,g
def tear_mat():
    g=mat('tear'); t=NT(g); gl=t.add('ShaderNodeBsdfPrincipled',{'Base Color':(1,1,1,1),'Roughness':0.02,'IOR':1.336,'Transmission Weight':1.0}); tr=t.add('ShaderNodeBsdfTransparent'); lp=t.add('ShaderNodeLightPath'); mx=t.add('ShaderNodeMixShader')
    t.l.new(t.math('MAXIMUM',lp.outputs['Is Shadow Ray'],lp.outputs['Is Diffuse Ray']),mx.inputs[0]); t.l.new(gl.outputs[0],mx.inputs[1]); t.l.new(tr.outputs[0],mx.inputs[2]); t.surf(mx); return g

def eyeball(R,n=64):
    """(sclera+iris mesh with a dished iris, cornea shell) in metres, looking to -Y"""
    u=np.r_[np.linspace(0,0.50,26),np.linspace(0.50,math.pi,40)[1:]]; v=np.linspace(0,2*math.pi,n,endpoint=False)
    def surf(prof):
        P=[];F=[]
        for i,(rr,yy) in enumerate(prof):
            for b in v: P.append((rr*math.cos(b),yy,rr*math.sin(b)))
        for i in range(len(prof)-1):
            for j in range(n): F.append((i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n))
        return np.array(P)*R,np.array(F)
    al=0.475                                   # limbus angle: iris radius = sin(al)*R = 0.457 R
    ball=[]
    for a in u:
        r,y=math.sin(a),-math.cos(a)
        if a<al: k=(r/math.sin(al)); y=-math.cos(al)+0.02+0.055*(1-k*k)*1.0
        ball.append((r,y))
    cor=[]
    for a in u:
        r,y=math.sin(a),-math.cos(a); k=np.clip(a/(al*1.10),0,1); y-=0.105*(1-k*k)**1.5; cor.append((r*1.004,y*1.004))
    cor=[c for c,a in zip(cor,u) if a<2.0]
    return surf(ball),surf(cor)

# ---------- render set-up
def gpu():
    p=bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type='METAL'; p.get_devices()
    for d in p.devices: d.use=(d.type=='METAL')
def setup(w=1920,h=1080,spp=128,exr=False,mb=False,thr=0.01,view='AgX',look='AgX - Medium High Contrast',exposure=0.0):
    s=bpy.context.scene; s.render.engine='CYCLES'; gpu(); c=s.cycles; c.device='GPU'; c.samples=spp; c.use_adaptive_sampling=True; c.adaptive_threshold=thr
    c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'
    try: c.denoising_use_gpu=True
    except Exception: pass
    c.max_bounces=8; c.diffuse_bounces=3; c.glossy_bounces=4; c.transmission_bounces=8; c.transparent_max_bounces=12; c.volume_bounces=0
    c.sample_clamp_indirect=6.0; c.caustics_reflective=False; c.caustics_refractive=False; c.blur_glossy=0.6
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.resolution_percentage=100; s.render.fps=24; s.render.use_motion_blur=mb; s.render.motion_blur_shutter=0.5
    s.render.use_persistent_data=True; s.view_settings.view_transform=view
    try: s.view_settings.look=look
    except Exception: pass
    s.view_settings.exposure=exposure; s.render.hair_type='STRIP' if hasattr(s.render,'hair_type') else None
    im=s.render.image_settings
    if exr: im.file_format='OPEN_EXR'; im.color_depth='16'; im.exr_codec='ZIP'
    else: im.file_format='PNG'
    return s
def look_at(o,tgt,roll=0.0):
    d=Vector(tgt)-o.location; o.rotation_euler=d.to_track_quat('-Z','Y').to_euler();
    if roll: o.rotation_euler.rotate_axis('Z',roll)
def camera(loc,tgt,lens=50,fstop=None,focus=None,name='cam'):
    c=bpy.data.cameras.new(name); o=link(bpy.data.objects.new(name,c)); o.location=loc; look_at(o,tgt); c.lens=lens; c.sensor_width=36; c.clip_start=0.01; c.clip_end=400
    if fstop: c.dof.use_dof=True; c.dof.aperture_fstop=fstop; c.dof.focus_distance=focus or (Vector(tgt)-Vector(loc)).length; c.dof.aperture_blades=0
    bpy.context.scene.camera=o; return o
def area(loc,tgt,size,power,color=(1,1,1),sy=None,spread=math.pi,name='area'):
    l=bpy.data.lights.new(name,'AREA'); o=link(bpy.data.objects.new(name,l)); o.location=loc; look_at(o,tgt); l.energy=power; l.color=color; l.size=size
    if sy: l.shape='RECTANGLE'; l.size_y=sy
    l.spread=spread; return o
def notinglass(lights,names=('panes',)):
    """the soft film lights do not show as pale patches in the window panes"""
    c=bpy.data.collections.new('unlit'); [c.objects.link(o) for o in bpy.data.objects if o.name.split('.')[0] in names]
    for x in c.collection_objects: x.light_linking.link_state='EXCLUDE'
    for l in lights: l.light_linking.receiver_collection=c
def world(color=(0.05,0.06,0.08),strength=1.0):
    w=bpy.data.worlds.new('w'); w.use_nodes=True; b=w.node_tree.nodes.get('Background') or w.node_tree.nodes.new('ShaderNodeBackground'); b.inputs[0].default_value=tuple(color)+(1,); b.inputs[1].default_value=strength; bpy.context.scene.world=w; return w
def shoot(path,frame=None):
    s=bpy.context.scene
    if frame is not None: s.frame_set(frame)
    s.render.filepath=os.path.abspath(path); bpy.ops.render.render(write_still=True)
