"""Assembles the robot in Blender: rigid parts driven by per-frame matrices, materials with animated glow."""
import bpy, numpy as np
from bl_util import *
from mathutils import Matrix, Quaternion
def prop(g,name): return g.n('ShaderNodeAttribute',attribute_type='OBJECT',attribute_name=name).outputs['Fac']
def grime(g,scale,lo,hi,det=6,seed=0.0):
    tc=g.n('ShaderNodeTexCoord'); mp=g.n('ShaderNodeMapping'); mp.inputs['Location'].default_value=(seed,seed,seed); g.link(tc.outputs['Object'],mp.inputs[0]); n=g.n('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=det; n.inputs['Roughness'].default_value=.6; g.link(mp.outputs[0],n.inputs['Vector']); return g.ramp(n.outputs[0],[(.35,(lo,)*3),(.68,(hi,)*3)])
def glow(name,base,col,key,gain,rough=.3,col0=None,key0=None,gain0=0.0,trans=0.0):
    """emissive material: colour0*key0 (friendly) + colour*key (angry)"""
    m=bpy.data.materials.new(name); g=N(m); b=g.n('ShaderNodeBsdfPrincipled'); g.set(b,**{'Base Color':base,'Roughness':rough,'Specular IOR Level':.5,'Coat Weight':.5,'Coat Roughness':.05}); e=g.n('ShaderNodeEmission'); g.set(e,Color=col); g.link(g.m('MULTIPLY',prop(g,key),gain),e.inputs['Strength']); a=g.n('ShaderNodeAddShader'); g.link(b.outputs[0],a.inputs[0]); g.link(e.outputs[0],a.inputs[1]); o=a.outputs[0]
    if col0 is not None: e2=g.n('ShaderNodeEmission'); g.set(e2,Color=col0); g.link(g.m('MULTIPLY',prop(g,key0),gain0),e2.inputs['Strength']); a2=g.n('ShaderNodeAddShader'); g.link(o,a2.inputs[0]); g.link(e2.outputs[0],a2.inputs[1]); o=a2.outputs[0]
    g.out(o); return m
EYEG=1.15
def eyemat():
    """monster eye: dark glass dome, hot ring and a slit of brighter red, brightness from object property 'eye'"""
    m=bpy.data.materials.new('VacEye'); g=N(m); b=g.n('ShaderNodeBsdfPrincipled'); g.set(b,**{'Base Color':(.03,.004,.004),'Roughness':.08,'Specular IOR Level':.6,'Coat Weight':1.0,'Coat Roughness':.02}); lw=g.n('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.38; r=g.ramp(lw.outputs['Facing'],[(0,(1,.17,.050)),(.12,(1,.060,.018)),(.42,(.85,.015,.006)),(.8,(.20,.003,.002))]); e=g.n('ShaderNodeEmission'); g.set(e,Color=r); tc=g.n('ShaderNodeTexCoord'); sx=g.n('ShaderNodeSeparateXYZ'); g.link(tc.outputs['Object'],sx.inputs[0]); od=g.m('MULTIPLY',g.m('ADD',g.m('DIVIDE',sx.outputs[1],.23),.5),6.0); on=g.m('SUBTRACT',g.m('MULTIPLY',prop(g,'eye'),7.0),od,clamp=True); g.link(g.m('MULTIPLY',on,EYEG),e.inputs['Strength']); a=g.n('ShaderNodeAddShader'); g.link(b.outputs[0],a.inputs[0]); g.link(e.outputs[0],a.inputs[1]); g.out(a.outputs[0]); return m
def rmat(name,col,rough,metal,spec=.5,coat=0.,scale=60,lo=.8,hi=1.25,bump=0.0):
    m=bpy.data.materials.new(name); g=N(m); b=g.n('ShaderNodeBsdfPrincipled'); rr=grime(g,scale,lo,hi); g.set(b,**{'Base Color':col,'Metallic':metal,'Specular IOR Level':spec,'Coat Weight':coat,'Coat Roughness':.06}); g.link(g.m('MULTIPLY',rr,rough,clamp=True),b.inputs['Roughness']); g.out(b.outputs[0]); m['b']=b.name; return m
def materials():
    M={}; M['shell']=rmat('VShell',(.80,.80,.785),.24,0,.5,.35,30,.85,1.2); M['dark']=rmat('VDark',(.018,.018,.020),.36,0,.5); M['glass']=rmat('VTop',(.60,.61,.62),.10,0,.55,.8,20,.7,1.4); M['black']=rmat('VBlack',(.010,.010,.011),.22,0,.5,.4); M['icon']=rmat('VIcon',(.10,.10,.11),.4,0)
    M['core']=rmat('VCore',(.030,.031,.034),.42,.7); M['metal']=rmat('VMetal',(.26,.265,.28),.34,1.0,.5,0,90,.7,1.4); M['bumper']=rmat('VBumper',(.016,.016,.018),.38,0,.5); M['belly']=rmat('VBelly',(.045,.047,.052),.45,0,.5,0,50); M['rubber']=rmat('VRubber',(.020,.020,.021),.62,0,.4); M['bristle']=rmat('VBristle',(.42,.045,.030),.55,0,.4)
    M['fang']=rmat('VFang',(.70,.72,.76),.16,1.0,.5,0,70,.6,1.6); M['joint']=rmat('VJoint',(.040,.040,.044),.35,.8); M['chrome']=rmat('VChrome',(.72,.73,.76),.12,1.0,.5,0,60,.6,1.6)
    M['led']=glow('VLed',(.55,.60,.62),(1,.030,.012),'red',2.6,.25,(.45,.83,1.0),'led',5); M['seam']=glow('VSeam',(.05,.01,.01),(1,.045,.014),'seam',2.8); M['lens']=glow('VLens',(.012,.012,.014),(1,.030,.012),'lens',3.5,.05); M['frontlens']=glow('VFLens',(.012,.012,.014),(1,.030,.012),'lens',4.0,.05); M['glow']=glow('VGlow',(.05,.01,.01),(1,.050,.016),'eye',1.7); M['eye']=eyemat(); return M
_M=None
def load(path,tag='Bot'):
    """path: npz from vacrig.save"""
    global _M
    try: _M['shell'].name
    except Exception: _M=materials()
    import vacnames as vn
    d=np.load(f'{ROOT}/data/vac_parts.npz'); a=np.load(path); Mt=a['M']; s0=float(a['start']); n=len(Mt); fr=np.arange(n)+s0; col=bpy.data.collections.new(tag); bpy.context.scene.collection.children.link(col); me={}; O={}
    for k,(name,part) in enumerate(vn.NM):
        sc=np.linalg.norm(Mt[:,k,:3,0],axis=1)
        if sc.max()<1e-3: continue
        if part not in me: ms=[_M[str(m)] for m in d[part+'|N']]; o=mesh(tag+'_'+part,d[part+'|V'],d[part+'|F'],ms,d[part+'|M'],link=False); me[part]=o.data; sm=auto_smooth(o.data); bpy.data.objects.remove(o)
        o=bpy.data.objects.new(f'{tag}.{name}',me[part]); col.objects.link(o); o.rotation_mode='QUATERNION'; q=np.empty((n,4)); prev=None
        for i in range(n):
            R=Mt[i,k,:3,:3]/max(sc[i],1e-9); u=Matrix(R.tolist()).to_quaternion() if sc[i]>1e-4 else (prev or Quaternion())
            if prev is not None and u.dot(prev)<0: u=-u
            q[i]=u[:]; prev=u.copy()
        P=Mt[:,k,:3,3]
        if n>1:
            for j in range(3): fcurve_set(o,'location',j,fr,P[:,j]); fcurve_set(o,'scale',j,fr,sc)
            for j in range(4): fcurve_set(o,'rotation_quaternion',j,fr,q[:,j])
        else: o.location=P[0]; o.scale=(sc[0],)*3; o.rotation_quaternion=q[0]
        for c in ('eye','led','red','lens','seam'):
            v=a['c_'+c]; o[c]=float(v[0])
            if n>1 and np.ptp(v)>1e-5 and any(m.name in dict(led=('VLed',),red=('VLed',),lens=('VLens','VFLens'),seam=('VSeam',),eye=('VEye','VacEye','VGlow'))[c] for m in me[part].materials): fcurve_set(o,f'["{c}"]',0,fr,v)
        O[name]=o
    return dict(objs=O,coll=col,frames=fr)
def auto_smooth(me,ang=36):
    """split shading at real creases"""
    import bmesh; bm=bmesh.new(); bm.from_mesh(me); c=math.radians(ang)
    for e in bm.edges: e.smooth=not (len(e.link_faces)==2 and e.calc_face_angle(0)>c)
    bm.to_mesh(me); bm.free()
