import bpy, math, os, sys, time, json, random
from mathutils import Vector as V, Matrix as M, Quaternion as Q, Euler
from math import sin,cos,sqrt,pi,tau,atan2,acos,exp,radians as rad
from collections import defaultdict
P=os.getcwd()
def source(name):
    path=os.path.join(P,'src',name+'.py')
    exec(compile(open(path).read(),path,'exec'),globals())
start=time.time()
bpy.ops.wm.read_factory_settings(use_empty=True)
sc=bpy.context.scene
sc.render.engine='CYCLES'
prefs=bpy.context.preferences.addons['cycles'].preferences
prefs.compute_device_type='METAL'
prefs.get_devices()
for d in prefs.devices: d.use=d.type=='METAL'
sc.cycles.device='GPU'
sc.cycles.use_denoising=True
sc.cycles.denoiser='OPENIMAGEDENOISE'
sc.cycles.denoising_use_gpu=True
sc.cycles.max_bounces=4
sc.cycles.diffuse_bounces=1
sc.cycles.glossy_bounces=3
sc.cycles.transparent_max_bounces=5
sc.cycles.sample_clamp_indirect=5
sc.cycles.blur_glossy=.55
sc.cycles.use_adaptive_sampling=False
sc.render.use_persistent_data=True
sc.render.resolution_x=1920
sc.render.resolution_y=1080
sc.render.resolution_percentage=100
sc.render.fps=24
sc.render.image_settings.media_type='MULTI_LAYER_IMAGE'
sc.render.image_settings.file_format='OPEN_EXR_MULTILAYER'
sc.view_layers[0].use_pass_z=True
sc.render.image_settings.color_mode='RGB'
sc.render.image_settings.exr_codec='PIZ'
sc.render.image_settings.color_depth='16'
sc.render.use_motion_blur=True
sc.render.motion_blur_shutter=.46
sc.world=bpy.data.worlds.new('Dawn')
sc.world.use_nodes=True
random.seed(39)
def noise(a):
    return random.uniform(-a,a)
def clamp(t,a=0,b=1):return min(b,max(a,t))
def lerp(a,b,f):return a+(b-a)*f
def smooth(t):
    t=clamp(t)
    return t*t*(3-2*t)
def ramp(t,a,b):return smooth((t-a)/(b-a))
def spline(t,keys):
    if t<=keys[0][0]:return keys[0][1]
    if t>=keys[-1][0]:return keys[-1][1]
    for i in range(1,len(keys)):
        ta,a=keys[i-1]; tb,b=keys[i]
        if t<=tb:
            pre,p=keys[max(0,i-2)]; nex,n=keys[min(len(keys)-1,i+1)]
            k=(t-ta)/(tb-ta)
            return lerp(a,b,smooth(k))+k*(1-k)*(tb-ta)*((1-k)*(b-p)/(tb-pre)-k*(n-a)/(nex-ta))
def euler(x=0,y=0,z=0):
    return Euler((rad(x),rad(y),rad(z))).to_quaternion()
def vec(p):return V(p)
unit=Q()
Z=V((0,0,1));Y=V((0,1,0));X=V((1,0,0))
def mirror(p,s):
    return V((p[0]*s,p[1],p[2]))
def reflect(q,s):
    return Q((q.w,q.x,q.y*s,q.z*s))
def align(p):
    return V(p).to_track_quat('Z','Y')
materials={}
def node(nt,kind,**attr):
    n=nt.nodes.new('ShaderNode'+kind)
    for k,v in attr.items(): setattr(n,k,v)
    return n
def setin(nt,n,k,value):
    if isinstance(value,bpy.types.NodeSocket):nt.links.new(value,n.inputs[k])
    else:n.inputs[k].default_value=value
def shader(name,color=(.1,.11,.13),metal=0,rough=.28,coat=0,glow=None):
    mat=bpy.data.materials.new(name)
    materials[name]=mat
    mat.use_nodes=True
    nt=mat.node_tree
    bs=nt.nodes.get('Principled BSDF')
    bs.inputs['Base Color'].default_value=(*color,1)
    bs.inputs['Metallic'].default_value=metal
    bs.inputs['Roughness'].default_value=rough
    if coat:
        bs.inputs['Coat Weight'].default_value=coat
        bs.inputs['Coat Roughness'].default_value=.105
    if glow:
        bs.inputs['Emission Color'].default_value=(*glow[:3],1)
        bs.inputs['Emission Strength'].default_value=glow[3]
    return nt,bs
def luminous(name,c,v):
    nt,b=shader(name,c,0,.24,0,(*c,v))
    return b
def surface(nt,bs,scale,amp,rough1,rough2,detail=3,coord=None):
    if coord is None:coord=node(nt,'TexCoord').outputs['Object']
    tex=node(nt,'TexNoise')
    for x,y in [('Vector',coord),('Scale',scale),('Detail',detail),('Roughness',.72)]:setin(nt,tex,x,y)
    def blend(a,b):
        mr=node(nt,'MapRange')
        setin(nt,mr,0,tex.outputs['Fac'])
        setin(nt,mr,'To Min',a)
        setin(nt,mr,'To Max',b)
        return mr.outputs[0]
    setin(nt,bs,'Roughness',blend(rough1,rough2))
    if amp>0:
        bump=node(nt,'Bump')
        setin(nt,bump,'Distance',amp)
        setin(nt,bump,'Strength',.34)
        setin(nt,bump,'Height',tex.outputs[0])
        setin(nt,bs,'Normal',bump.outputs[0])
    return tex.outputs[0]
nt,bs=shader('red',(.54,.012,.014),.58,.235,.66)
surface(nt,bs,180,.000045,.19,.285,2)
shader('scarlet',(.72,.024,.012),.51,.245,.55)
shader('maroon',(.18,.005,.009),.62,.27,.4)
shader('black',(.009,.013,.019),.67,.24,.29)
shader('void',(.003,.004,.006),.2,.47)
shader('visor',(.006,.014,.021),.38,.104,.8)
shader('glass',(.012,.028,.043),.57,.135,.64)
nt,bs=shader('rubber',(.014,.016,.018),.05,.51)
surface(nt,bs,75,.00027,.4,.66,2)
shader('tireprint',(.031,.033,.036),.05,.47)
shader('steel',(.148,.17,.191),.86,.28,.18)
nt,bs=shader('gun',(.058,.074,.092),.76,.325)
surface(nt,bs,47,.00014,.19,.48,3)
shader('carbon',(.021,.029,.039),.61,.34)
shader('brushed',(.355,.393,.406),.91,.285)
shader('edge',(.61,.68,.76),.94,.173)
shader('bronze',(.34,.19,.093),.79,.255)
shader('brass',(.85,.38,.073),.74,.21)
shader('amber',(.95,.16,.008),.44,.232,.35)
shader('ivory',(.8,.77,.63),.47,.24)
shader('ice',(.07,.27,.36),.83,.182)
optic=luminous('optic',(.053,.64,1),7)
lamp=luminous('led',(.47,.86,1),9)
small=luminous('blue',(.055,.56,1),4)
heart=luminous('arc',(.22,.81,1),16)
luminous('yellow',(1,.21,.012),5)
luminous('tail',(1,.009,.002),4)
luminous('white',(1,.68,.38),6)
# Rigid parts are built in one local coordinate system per joint.
groups={}
data=defaultdict(lambda:[[],[],[]])
o=V();sign=1
def group(name,origin=(0,0,0),side=1):
    global g,o,sign
    o=V(origin);sign=side
    g=(name,side)
    if g not in groups:
        obj=bpy.data.objects.new(name+('.R' if side<0 else ''),None)
        sc.collection.objects.link(obj)
        obj.rotation_mode='QUATERNION'
        obj.location=mirror(o,side)
        groups[g]=obj
    return groups[g]
def geo(vs,fs,mat,bv=0,sm=False,rev=False):
    verts,faces,attrs=data[g,bv]
    a=len(verts)
    verts.extend(mirror(V(p)-o,sign) for p in vs)
    if rev!=(sign<0):faces.extend(tuple(i+a for i in reversed(f)) for f in fs)
    else:faces.extend(tuple(i+a for i in f) for f in fs)
    attrs.extend([(mat,sm)]*len(fs))
def flush():
    for (key,bv),(vs,fs,attr) in data.items():
        name=key[0]
        me=bpy.data.meshes.new(name)
        me.from_pydata(vs,[],fs)
        slots={}
        for a,sm in attr:
            if a not in slots:
                slots[a]=len(slots)
                me.materials.append(materials[a])
        me.polygons.foreach_set('material_index',[slots[a] for a,sm in attr])
        me.polygons.foreach_set('use_smooth',[sm for a,sm in attr])
        me.update()
        obj=bpy.data.objects.new(name,me)
        sc.collection.objects.link(obj)
        obj.parent=groups[key]
        if bv>0:
            md=obj.modifiers.new('Rolled edges','BEVEL')
            md.segments=2 if bv<.009 else 3
            md.width=bv
            md.limit_method='ANGLE'
            md.angle_limit=rad(24)
            md.harden_normals=True
            md=obj.modifiers.new('Normals','WEIGHTED_NORMAL')
            md.keep_sharp=True
        elif bv<0:
            md=obj.modifiers.new('Skin','SOLIDIFY')
            md.thickness=-bv;md.offset=0
            md=obj.modifiers.new('Pinch','BEVEL')
            md.segments=2;md.width=-bv*.31;md.limit_method='ANGLE';md.angle_limit=.65;md.harden_normals=True
        if name.startswith('sky') or name.startswith('card'):
            obj.visible_shadow=False
            obj.visible_diffuse=False
            obj.visible_camera=name.startswith('sky')
        if name.startswith('mist'):
            obj.visible_shadow=False
            obj.visible_diffuse=False
    data.clear()
def lattice(m,n,wrap=False):
    return [(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(m-1) for j in range(n if wrap else n-1)]
def loft(loops,mat,bv=0,caps=True,sm=False,rev=False):
    m=len(loops);n=len(loops[0])
    faces=lattice(m,n,True)
    if caps:faces.extend([list(reversed(range(n))),list(range(n*(m-1),n*m))])
    geo([p for loop in loops for p in loop],faces,mat,bv,sm,rev)
def grid(rows,mat,thick=.009,rev=False,sm=True):
    geo([pt for row in rows for pt in row],lattice(len(rows),len(rows[0])),mat,-thick,sm,rev)
def poly(pts,offset,mat,bv=.005):
    pts=list(map(V,pts));offset=V(offset)
    loft([pts,[p+offset for p in pts]],mat,bv,True,False,(pts[1]-pts[0]).cross(pts[2]-pts[1]).dot(offset)<0)
def face(pts,y,thick,mat,bv=.006,slope=0):
    poly([(x,y+slope*z,z) for x,z in pts],(0,thick,0),mat,bv)
def sideface(pts,x,thick,mat,bv=.006):
    poly([(x,y,z) for y,z in pts],(thick,0,0),mat,bv)
def deck(pts,z,thick,mat,bv=.006):
    poly([(x,y,z) for x,y in pts],(0,0,thick),mat,bv)
def tr(p,q,c):return V(c)+q@V(p)
def octagon(x,y,cut):
    if cut==0:return [(-x,-y),(x,-y),(x,y),(-x,y)]
    k=min(x*.92,y*.92,cut)
    return [(-x+k,-y),(x-k,-y),(x,-y+k),(x,y-k),(x-k,y),(-x+k,y),(-x,y-k),(-x,-y+k)]
def block(c,dim,mat,bv=.006,r=unit,k=0,taper=1,shift=(0,0)):
    a,b,h=[d*.5 for d in dim]
    loft([[tr((x*f+shift[0]*j,y*f+shift[1]*j,z),r,c) for x,y in octagon(a,b,k)] for j,(f,z) in enumerate([(1,-h),(taper,h)])],mat,bv)
def beam(a,b,w,d,mat,bv=.004,k=0,tw=0):
    a=V(a);b=V(b)
    block((a+b)*.5,(w,d,(b-a).length),mat,bv,align(b-a)@euler(z=tw),k)
def lathe(c,axis,profile,mat,n=48,bv=0,sm=True,closed=False):
    q=align(axis)
    c=V(c)
    ang=[q@V((cos(j*tau/n),sin(j*tau/n),0)) for j in range(n)]
    axis=V(axis).normalized()
    loops=[[c+axis*z+p*r for p in ang] for z,r in profile]
    if closed:loops.append(loops[0])
    loft(loops,mat,bv,not closed,sm)
def cyl(c,axis,r,h,mat,n=32,bv=.003):
    lathe(c,axis,[(-h*.5,r),(h*.5,r)],mat,n,bv,False if n<16 else True)
def rod(a,b,r,mat,n=16,bv=0):
    a=V(a);b=V(b)
    cyl((a+b)/2,b-a,r,(b-a).length,mat,n,bv)
def ring(c,axis,r,w,h,mat,n=48,bv=.002):
    lathe(c,axis,[(-h*.5,r),(h*.5,r),(h*.5,r-w),(-h*.5,r-w)],mat,n,bv,True,True)
def tube(ps,r,mat,n=8):
    ps=list(map(V,ps))
    loops=[];dir=None
    for i,p in enumerate(ps):
        a=(ps[min(len(ps)-1,i+1)]-ps[max(0,i-1)]).normalized()
        if dir is None:dir=a.orthogonal()
        b=a.cross(dir).normalized()
        dir=b.cross(a).normalized()
        loops.append([p+r*(dir*cos(j*tau/n)+b*sin(j*tau/n)) for j in range(n)])
    loft(loops,mat,0,True,True)
def patch(fn,nu,nv,mat,th=.011,rev=False):
    grid([[fn(i/nu,j/nv) for i in range(nu+1)] for j in range(nv+1)],mat,th,rev)
def path(fn,n,r,mat):
    tube([fn(i/n) for i in range(n+1)],r,mat)
def bolt(c,axis,r=.02):
    cyl(c,axis,r,.012,'void',12,.001)
    cyl(V(c)+V(axis)*.007,axis,.72*r,.012,'brushed',6,.001)
    cyl(V(c)+V(axis)*.014,axis,.32*r,.002,'carbon',6,0)
def hashes(c,w,h,n,mat='ivory',ang=22):
    for j in range(n):
        block((c[0]+w*(j/(n-1)-.5),c[1],c[2]),(w/n*.65,.005,h),mat,0,euler(y=ang))
def piston(a,b,w=.036):
    a=V(a);b=V(b)
    rod(a,b,w*.61,'edge',24)
    for i,j,r,m in [(0,.5,1,'steel'),(.022,.4,1.06,'gun'),(.45,.49,1.14,'bronze'),(.5,.54,.85,'black'),(.91,1,1,'gun')]:
        rod(lerp(a,b,i),lerp(a,b,j),w*r,m,24,.002)
source('enamel')
source('car')
flush()
if os.path.isfile('src/titan.py'):
    source('titan')
    flush()
source('world')
flush()
source('choreography')
print('Build',time.time()-start,len(bpy.data.objects),'objects',sum(len(m.polygons) for m in bpy.data.meshes),'faces',flush=True)
source('run')
