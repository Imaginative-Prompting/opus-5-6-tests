"""World state, colliders and simulation runs. State: name -> (p, q[xyzw]) for everything loose, or missing when destroyed."""
import numpy as np, json, subprocess, os
from scipy.spatial.transform import Rotation as Ro
import fracture as fr
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
_h=_p=None
def house():
    global _h
    if _h is None: d=np.load(f'{ROOT}/data/house.npz'); _h=(d,json.loads(str(d['meta'])))
    return _h
def pieces():
    global _p
    if _p is None: d=np.load(f'{ROOT}/data/pieces.npz'); _p=({k:d[k] for k in d.files if k!='meta'},json.loads(str(d['meta'])))
    return _p
def fresh():
    """the tidy house"""
    d,m=house(); o={}
    for n,q in m.items():
        if n.startswith('owner'): continue
        R=np.array(q['R']) if q['R'] else Ro.from_euler('z',q['rot']).as_matrix(); o[n]=(np.array(q['loc'],float),Ro.from_matrix(R).as_quat())
    return o
def box(c,h,name='static',rot=None,**k): return dict(box=[float(x) for x in h],p=[float(x) for x in c],name=name,**({'q':Ro.from_euler('xyz',rot,degrees=True).as_quat().tolist()} if rot else {}),**k)
def bx(x0,x1,y0,y1,z0,z1,name='static',**k): return box(((x0+x1)/2,(y0+y1)/2,(z0+z1)/2),((x1-x0)/2,(y1-y0)/2,(z1-z0)/2),name,**k)
def furniture(skip=()):
    S=[bx(-6,6,-5,5,-1,0,'floor',fr=.6,re=.18),bx(-5,5,-4,-2.6,0,3,'wall'),bx(-5,5,3,4,0,3,'wall'),bx(-5.2,-4.2,-1.55+.98,4,0,3,'wall'),bx(-5.2,-4.2,-4,-1.56,0,3,'wall'),bx(4.6,5.6,-4,4,0,3,'wall')]
    F=dict(credenza=[bx(-2.0,.6,-2.58,-2.16,.17,.72,'credenza')],sofa=[bx(-1.98,.18,1.38,2.22,.12,.43,'sofa',fr=.9,re=.02),bx(-1.98,.18,2.02,2.3,.3,.84,'sofa',fr=.9,re=.02),bx(-2.1,-1.85,1.36,2.25,.12,.6,'sofa',fr=.9,re=.02),bx(.06,.3,1.36,2.25,.12,.6,'sofa',fr=.9,re=.02)],island=[bx(2.62,3.28,-1.17,.87,0,.88,'island'),bx(2.53,3.35,-1.23,.93,.88,.92,'island')],counter=[bx(3.98,4.6,-2.6,1.62,0,.9,'counter')],coffee=[bx(-1.44,-.36,.09,.67,.36,.388,'coffee')],bookcase=[bx(.88,1.92,-2.58,-2.24,z-.024,z,'bookcase') for z in (.10,.47,.84,1.21,1.58,1.95)]+[bx(.88,1.92,-2.59,-2.57,0,1.99,'bookcase')],plantBig=[bx(-3.74,-3.36,2.16,2.54,0,.32,'plantBig')],fridge=[bx(3.96,4.6,1.72,2.42,0,1.95,'fridge')])
    for k,v in F.items():
        if k not in skip: S+=v
    return S
def hulls(name):
    """convex pieces for an item: one hull per solid part, so tables have legs"""
    d,m=house(); V=d[name+'|V']; F=d[name+'|F']
    if name=='bookcase': return [dict(hull=fr.hull(np.array([(x,y,z) for x in (a,b) for y in (c,e) for z in (f,g)],float),8).ravel().tolist()) for a,b,c,e,f,g in [(-.5,.5,0,.33,z-.024,z) for z in (.10,.47,.84,1.21,1.58,1.95)]+[(x-.01,x+.01,y-.01,y+.01,0,1.99) for x in (-.51,.51) for y in (.02,.31)]]
    if name.startswith('orange'): return [dict(ball=.0355)]
    return [dict(hull=fr.hull(V,36).ravel().tolist())]
class Sim:
    def __init__(s,state,T,hz=240,every=2,seed=7): s.st=state; s.T=T; s.hz=hz; s.every=every; s.b=[]; s.k=[]; s.imp=[]; s.brk=[]; s.S=[]; s.seed=seed; s.seen=set()
    def room(s,skip=()): s.S+=furniture(skip); return s
    def item(s,n,mass=None,brk=None,burst=.6,awake=False,fr_=.55,re=.12,**k):
        if n not in s.st or n in s.seen: return s
        s.seen.add(n); p,q=s.st[n]; D,PM=pieces()
        if n in PM: sh=[dict(hull=D[n+'|H'].ravel().tolist(),fr=.6,re=.15)]; mass=mass or PM[n]['mass']; s.b.append(dict(name=n,p=list(map(float,p)),q=list(map(float,q)),mass=mass,shapes=sh,awake=awake,**k)); return s
        d,m=house(); mass=mass or m[n]['dyn'] or 1.0; sh=[dict(h,fr=fr_,re=re) for h in hulls(n)]; P=[k_ for k_ in PM if PM[k_]['item']==n]; b=dict(name=n,p=list(map(float,p)),q=list(map(float,q)),mass=mass,shapes=sh,awake=awake,burst=burst,**k)
        if P: b['shards']=[dict(name=k_,c=PM[k_]['c'],mass=PM[k_]['mass'],shapes=[dict(hull=D[k_+'|H'].ravel().tolist(),fr=.6,re=.15)]) for k_ in P]
        if brk: b['brk']=brk
        s.b.append(b); return s
    def pieces(s,awake=False):
        """fragments already lying about"""
        for n in list(s.st):
            if '#' in n: s.item(n,awake=awake)
        return s
    def kin(s,name,shapes,P,Q,hz=120): s.k.append(dict(name=name,shapes=shapes,track=np.concatenate([P,Q],1).ravel().tolist())); s.khz=hz; return s
    def run(s,tag):
        import hashlib; os.makedirs(f'{ROOT}/data/sim',exist_ok=True); X=json.dumps(dict(T=s.T,hz=s.hz,every=s.every,khz=getattr(s,'khz',120),statics=s.S,bodies=s.b,kin=s.k,impulses=s.imp,breaks=s.brk,seed=s.seed)); h=hashlib.md5((X+open(f'{ROOT}/phys/sim.js').read()).encode()).hexdigest()[:10]; full=f'{tag}_{h}'; a,b,c=(f'{ROOT}/data/sim/{full}.{e}' for e in ('in.json','bin','ev.json'))
        if not os.path.exists(c):
            u=f'.{os.getpid()}'; open(a+u,'w').write(X); r=subprocess.run(['node',f'{ROOT}/phys/sim.js',a+u,b+u,c+u],capture_output=True,text=True)
            if r.returncode: raise RuntimeError('sim '+tag+': '+r.stderr[-900:])
            os.replace(a+u,a); os.replace(b+u,b); os.replace(c+u,c); print(tag,r.stdout.strip())
        return Result(full,s.st)
class Result:
    def __init__(s,tag,state0): j=json.load(open(f'{ROOT}/data/sim/{tag}.ev.json')); s.names=j['names']; s.hz=j['ohz']; s.D=np.fromfile(f'{ROOT}/data/sim/{tag}.bin',np.float32).reshape(len(s.names),j['nt'],8); s.events=j['events']; s.st0=state0; s.ix={n:i for i,n in enumerate(s.names)}
    def at(s,t):
        """full state at time t"""
        st={k:v for k,v in s.st0.items()}; x=min(max(t*s.hz,0),s.D.shape[1]-1.001); i=int(x); u=x-i
        for n,k in s.ix.items():
            a,b=s.D[k,i],s.D[k,i+1]
            if a[7]<.5 and b[7]<.5: st.pop(n,None); continue
            if a[7]<.5: a=b
            if b[7]<.5: b=a
            q=a[3:7]*(1-u)+b[3:7]*u*(1 if a[3:7]@b[3:7]>=0 else -1); st[n]=(a[:3]*(1-u)+b[:3]*u,q/np.linalg.norm(q))
        return st
    def end(s): return s.at(1e9)
