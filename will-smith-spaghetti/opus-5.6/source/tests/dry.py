# run film.py's per-frame code without Blender (stubs), to catch plain Python errors before a render ticket
import sys,os,types; from unittest.mock import MagicMock; sys.path.insert(0,'src'); bpy=MagicMock(); sys.modules['bpy']=bpy; mu=MagicMock(); sys.modules['mathutils']=mu
class Sock:
    type='VALUE'; default_value=0.; name='x'; identifier='x'
    def __init__(s,node): s.node=node
class Outs:
    def __init__(s,node): s.n=node
    def __getitem__(s,k): return Sock(s.n)
    def __iter__(s): return iter([Sock(s.n)]*3)
class Ins:
    def __getitem__(s,k): return MagicMock(type='VALUE')
    def __iter__(s): return iter([])
class Node:
    def __init__(s,ty): s.bl_idname=ty; s.outputs=Outs(s); s.inputs=Ins(); s.name=''; s.color_ramp=MagicMock(); s.color_ramp.elements.__len__=lambda q:99; s.color_ramp.elements.__iter__=lambda q:iter([MagicMock()]*20)
class Tree:
    def __init__(s): s.links=MagicMock(); s.nodes=MagicMock(); s.nodes.new=lambda ty:Node(ty)
bpy.types.NodeSocket=Sock; bpy.types.Node=Node
import numpy as np, bl; rec={}
class O(MagicMock): pass
def fmesh(name,V,F,mats=(),**k): o=MagicMock(); o.name=name; V=np.asarray(V,float); F=np.asarray(F); assert V.ndim==2 and V.shape[1]==3,(name,V.shape); assert F.min()>=0 and F.max()<len(V),(name,F.min(),F.max(),len(V)); o._n=len(V); o._name=name
def m2(name,V,F,mats=(),**k):
    o=MagicMock(); V=np.asarray(V,float); F=np.asarray(F); assert V.ndim==2 and V.shape[1]==3,(name,V.shape); assert F.min()>=0 and F.max()<len(V),(name,F.min(),F.max(),len(V)); o._n=len(V); o._nm=name
    for a,v in (k.get('attrs') or {}).items(): assert len(v)==len(V),(name,a,len(v),len(V))
    return o
def sv(o,V,vel=None,conv=True):
    V=np.asarray(V,float); assert V.shape==(o._n,3),(o._nm,V.shape,o._n); assert np.isfinite(V).all(),o._nm
    if vel is not None: vel=np.asarray(vel,float); assert vel.shape==V.shape,(o._nm,'vel',vel.shape,V.shape); rec[o._nm]=(float(np.abs(V).max()),float(np.linalg.norm(vel,axis=1).max()))
bl.mesh=m2; bl.setv=sv; 
def runmat(name,f,**k):
    n=bl.NT(Tree(),clear=False)
    try: f(n)
    except Exception as e: print('SHADER ERROR',name,type(e).__name__,e); raise
    return MagicMock()
bl.mat=runmat; bl.curves=lambda *a,**k:MagicMock(); bl.setc=lambda *a,**k:None; bl.B=lambda V:np.asarray(V,float)*.1
import film, setdress as sd, actor as ac, pastamesh as pm, window, insert
for m in(film,sd,ac,window,insert): m.mesh=m2; m.setv=sv; m.mat=bl.mat; m.curves=bl.curves; m.setc=bl.setc; m.B=bl.B
import garment_geo as gg; gg_mesh=gg.garment_object; film.gg.garment_object=lambda V,m,mt:(lambda o:(setattr(o,'_n',len(V)),setattr(o,'_nm','sweater'),o)[2])(MagicMock())
os.environ.update(JOBS=sys.argv[1] if len(sys.argv)>1 else 'twirl:50 lift:60 bite:30 slurp:36,40 chew:66 worth:52',OUT='/tmp/dry',FORCE='1'); film.os.replace=lambda a,b:None; window.area=insert.area=lambda *a,**k:MagicMock(); window.look=insert.look=lambda *a,**k:None; insert.setlens=lambda *a,**k:None; film.setup=lambda *a,**k:MagicMock(); film.world=lambda *a,**k:None; film.clean=lambda:None; film.look=lambda *a,**k:None; film.setlens=lambda *a,**k:None; film.camera=lambda *a,**k:MagicMock();  film.sd.room=lambda *a,**k:None; film.sd.lights=lambda:None; None
film.main()
for k,v in rec.items(): print('%-12s extent %.0f mm, fastest vertex %.0f mm/s'%(k,*v))
