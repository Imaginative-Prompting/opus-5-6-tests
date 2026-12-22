"""Shot system. Act = choreography in scene seconds (cat, robot, physics). Shot = a camera on a slice of an act. Previews on the CPU, exports to Blender."""
import numpy as np, os, json, subprocess, time, pickle, hashlib
from numba import njit
from concurrent.futures import ThreadPoolExecutor
from PIL import Image
import raster, catbake, vacrig as vr, phys, house_blinds as hb
from catskel import IDX
from catmotion import smooth,smoother,keyf
from scipy.spatial.transform import Rotation as Ro
ROOT=phys.ROOT; FPS=24
@njit(cache=True,fastmath=True,nogil=True)
def _rast(P,Z,F,C,W,H,img,zb):
    for f in range(F.shape[0]):
        a,b,c=F[f,0],F[f,1],F[f,2]; za,zq,zc=Z[a],Z[b],Z[c]
        if za<.02 or zq<.02 or zc<.02: continue
        x0,y0,x1,y1,x2,y2=P[a,0],P[a,1],P[b,0],P[b,1],P[c,0],P[c,1]; ar=(x1-x0)*(y2-y0)-(x2-x0)*(y1-y0)
        if abs(ar)<1e-9: continue
        nx=max(0,int(np.floor(min(x0,x1,x2)))); mx=min(W-1,int(np.ceil(max(x0,x1,x2)))); ny=max(0,int(np.floor(min(y0,y1,y2)))); my=min(H-1,int(np.ceil(max(y0,y1,y2))))
        if nx>mx or ny>my: continue
        ia=1.0/ar
        for y in range(ny,my+1):
            for x in range(nx,mx+1):
                px=x+.5; py=y+.5; w0=((x1-px)*(y2-py)-(x2-px)*(y1-py))*ia; w1=((x2-px)*(y0-py)-(x0-px)*(y2-py))*ia; w2=1-w0-w1
                if w0<-1e-6 or w1<-1e-6 or w2<-1e-6: continue
                iz=w0/za+w1/zq+w2/zc
                if iz<=zb[y,x]: continue
                zb[y,x]=iz
                for k in range(3): img[y,x,k]=w0*C[a,k]+w1*C[b,k]+w2*C[c,k]
@njit(cache=True,fastmath=True,nogil=True)
def _shade(V,F,C,L):
    N=np.zeros_like(V)
    for f in range(F.shape[0]):
        a,b,c=F[f]; u0,u1,u2=V[b,0]-V[a,0],V[b,1]-V[a,1],V[b,2]-V[a,2]; v0,v1,v2=V[c,0]-V[a,0],V[c,1]-V[a,1],V[c,2]-V[a,2]; n0,n1,n2=u1*v2-u2*v1,u2*v0-u0*v2,u0*v1-u1*v0
        for i in (a,b,c): N[i,0]+=n0; N[i,1]+=n1; N[i,2]+=n2
    O=np.empty_like(C)
    for v in range(V.shape[0]):
        l=np.sqrt(N[v,0]**2+N[v,1]**2+N[v,2]**2)+1e-12; d=(N[v,0]*L[0]+N[v,1]*L[1]+N[v,2]*L[2])/l; s=.34+.66*max(d,0.0)+.14*max(-d,0.0)
        for k in range(3): O[v,k]=s*C[v,k]
    return O
PC=dict(jeans=(.2,.28,.42),boot=(.4,.25,.15),sole=(.15,.13,.12),coat=(.24,.29,.36),scarf=(.7,.2,.18),skin=(.85,.62,.5),hair=(.25,.15,.1),kraft=(.72,.56,.38),crust=(.8,.55,.3),floor=(.62,.42,.27),wall=(.86,.82,.74),ceiling=(.9,.88,.84),wallS=(.24,.42,.43),trim=(.92,.9,.86),door=(.22,.40,.39),walnut=(.48,.31,.20),oak=(.76,.60,.42),teal=(.10,.46,.46),mustard=(.80,.58,.16),cream=(.86,.80,.70),mat=(.42,.34,.25),glazeW=(.92,.88,.80),glazeT=(.15,.55,.54),glazeB=(.16,.26,.46),glazeG=(.60,.62,.48),terracotta=(.74,.42,.28),porcelain=(.95,.94,.92),brass=(.80,.64,.36),black=(.12,.12,.13),steel=(.70,.71,.71),dark=(.14,.14,.15),sage=(.52,.60,.54),stone=(.86,.84,.80),wax=(.92,.88,.78),cork=(.7,.54,.38),wicker=(.70,.54,.36),carton=(.70,.56,.42),card=(.7,.66,.58),tissue=(.95,.95,.94),paper=(.86,.82,.74),orange=(.95,.52,.10),cactus=(.28,.46,.26),leaf=(.18,.42,.20),stem=(.30,.44,.22),bark=(.4,.3,.24),soil=(.18,.14,.11),straw=(.8,.68,.5),shade=(.95,.88,.74),shadein=(.95,.92,.86),bulb=(1,.9,.6),glass=(.8,.9,1),tile=(.88,.87,.83),shell=(.92,.92,.91),dockdark=(.1,.1,.11),dockled=(.6,.9,1),art0=(.92,.80,.66),art1=(.6,.62,.5),art2=(.9,.88,.8),artcat=(.2,.42,.42),artcat2=(.88,.66,.3),globe=(.24,.44,.48),rug=(.84,.78,.68),blind=(.86,.83,.76))
for i,c in enumerate(((.70,.32,.24),(.2,.38,.4),(.76,.6,.3),(.86,.8,.7),(.28,.32,.42),(.54,.58,.46),(.76,.48,.33),(.36,.25,.26),(.88,.85,.77),(.44,.53,.54))): PC[f'cov{i}']=c
LD=np.array([.35,-.45,.82]); LD/=np.linalg.norm(LD); _c={}
def imesh(n):
    """preview mesh of a house item or fragment: V,F,colours"""
    if n not in _c:
        D,m=(phys.pieces() if '#' in n else phys.house()); V,F,M=D[n+'|V'].astype(float),D[n+'|F'].astype(np.int64),D[n+'|M']; col=np.array([PC.get(q,(.6,.6,.6)) for q in m[n]['mats']]); C=np.zeros((len(V),3)); [C.__setitem__(F[:,k],col[M]) for k in range(3)]
        if n in ('floor','rug','wallS','wallW','wallN','wallE','porch'): V,F,C=tess(V,F,C,.35 if n=='floor' else .5)
        _c[n]=(V,F,C)
    return _c[n]
def tess(V,F,C,h):
    """cut big triangles up, so the simple near-plane test does not drop them"""
    for _ in range(7):
        e=np.linalg.norm(V[F]-V[np.roll(F,-1,1)],axis=2); big=e.max(1)>h
        if not big.any(): break
        k=e[big].argmax(1); T=F[big]; i=np.arange(len(T)); a,b,c=T[i,k],T[i,(k+1)%3],T[i,(k+2)%3]; m=len(V)+i; V=np.concatenate([V,(V[a]+V[b])/2]); C=np.concatenate([C,(C[a]+C[b])/2]); F=np.concatenate([F[~big],np.stack([a,m,c],1),np.stack([m,b,c],1)])
    return V,F,C
def place(n,p,q): V,F,C=imesh(n); return V@Ro.from_quat(q).as_matrix().T+p,F,C
def _qdq(a,b): return np.allclose(a[0],b[0],atol=1e-6) and np.allclose(a[1],b[1],atol=1e-6)
def expand(w):
    o=[]
    for n in ((w,) if isinstance(w,str) else w):
        if n=='south': m=phys.house()[1]; P=phys.pieces()[1]; tg=('cred','shelf','top'); o+=['wallS','credenza','bookcase','artBig','dock']+[k for k in m if m[k]['tag'] in tg]+[k for k in P if m[P[k]['item']]['tag'] in tg]
        else: o.append(n)
    return tuple(o)
class Act:
    def __init__(s,name,T,state=None): s.name=name; s.T=T; s.cat=None; s.bot=None; s.state=state or phys.fresh(); s.sim=None; s.off=0.0; s.blinds=None; s.anim={}; s.fx=[]; s.extra=[]; s.ev=[]
    def st(s,t): 
        o=dict(s.sim.at(t-s.off)) if s.sim else dict(s.state)
        for n,f in s.anim.items():
            v=f(t); 
            if v is Ellipsis: continue
            if v is None: o.pop(n,None)
            else: o[n]=v
        return o
    def end(s): return s.st(1e9)
class Shot:
    """sp: seconds of scene time per second of screen time (number or keys [(screen_t,scene_t)...] via tmap)"""
    def __init__(s,name,act,a,dur,cam,mood='day',tmap=None,speed=1.0,bars=0.0,blinds=None,wild=(),lights=None,shutter=.5,fx=None,spp=None,on=None,note='',expo=0.0,grade=None,mix=None,nocat=False,nobot=False,fog=None,fogcol=None,red=1.0): s.red=red; s.fog=fog; s.fogcol=fogcol; s.name=name; s._a=act; s.a=a; s.n=int(round(dur*FPS)); s.dur=s.n/FPS; s.cam=cam; s.mood=mood; s.tmap=tmap; s.speed=speed; s.bars=bars; s.blinds=blinds; s.wild=expand(wild); s.lights=lights or []; s.shutter=shutter; s.fx=fx or []; s.spp=spp; s.on=on or {}; s.note=note; s.expo=expo; s.grade=grade; s.mix=mix; s.nocat=nocat; s.nobot=nobot
    @property
    def act(s): return s._a() if callable(s._a) else s._a
    def scene(s,u): return float(keyf(s.tmap,np.array([u]),'pchip')[0]) if s.tmap else s.a+u*s.speed
    def times(s,pad=0): return [s.scene((i)/FPS) for i in range(-pad,s.n+pad)]
    def cams(s,pad=0):
        o=[]
        for i in range(-pad,s.n+pad): u=i/FPS; c=dict(lens=35,roll=0,f=4.0,focus=None); c.update(s.cam(u,s.scene(u),s)); o.append(c)
        return o
    # subject helpers for cameras (metres)
    def eyeball(s,t,sg=-1):
        import catparts as cp
        return s.bone(t,'head',cp.eyecenter(sg)[0]-cp.HEADS[IDX['head']])
    def bone(s,t,b,o=(0,0,0)): f=s.act.cat.sample([t])[0]; h=IDX[b]; return (f[2][h]+f[1][h]@np.array(o,float))*.01
    def head(s,t): return s.bone(t,'head',(4.0,0,.6))
    def rob(s,t,o=(0,0,0)):
        m=s.act.__dict__.setdefault('_bm',{}); k=round(float(t)*1e5)
        if k not in m: m[k]=s.act.bot.solve([t])[0][1][vr.IX['base']]
        return m[k][:3,3]+m[k][:3,:3]@np.array(o,float)
_B=None
def baker():
    global _B
    if _B is None:
        p=f'{ROOT}/data/baker.pkl'; src=[f'{ROOT}/{f}' for f in ('data/cat_skin.npz','data/cat_surface.npz','src/catrig.py','src/catbake.py','src/catparts.py','src/catskel.py')]
        if os.path.exists(p) and os.path.getmtime(p)>max(os.path.getmtime(f) for f in src): _B=pickle.load(open(p,'rb'))
        else: _B=catbake.CatBake(); pickle.dump(_B,open(p+f'.{os.getpid()}','wb')); os.replace(p+f'.{os.getpid()}',p)
        d=np.load(f'{ROOT}/data/cat_fur.npz'); _B.pF=d['F'].astype(np.int64); _B.pC=np.clip(d['skinC']*1.55,0,1)
    return _B
def shake(u,amp=.004,fr=1.3,seed=0): r=np.random.default_rng(seed); return sum(np.array([np.sin(2*np.pi*fr*k*u*r.uniform(.8,1.2)+r.uniform(0,6.28)) for _ in range(3)])*amp/k for k in (1,2.1,3.7))
def hit(u,t0,amp=.02,fr=11,dec=.16): d=u-t0; return np.zeros(3) if d<0 else amp*np.exp(-d/dec)*np.array([np.sin(2*np.pi*fr*d*.83),np.cos(2*np.pi*fr*d*1.1)*.6,np.sin(2*np.pi*fr*d+.4)])
def ease(u,a,b): return smooth(np.clip((u-a)/max(b-a,1e-6),0,1))
def lerp(a,b,x): return np.asarray(a,float)*(1-x)+np.asarray(b,float)*x
def blind_state(sh,u): b=sh.blinds; return [(b(u,w) if callable(b) else (b or dict(day=(1.,-12.),dark=(1.,74.),bright=(0.,0.)).get(sh.mood,(1.,-12.)))) for w in range(3)]
def frames(sh,W=640,H=360,every=1,only=None,threads=6):
    """list of preview images"""
    A=sh.act; T=sh.times(); C=sh.cams(); ids=list(range(0,sh.n,every)) if only is None else only; t0=[T[i] for i in ids]; cf=A.cat.solve(t0) if A.cat else [None]*len(ids); bf=A.bot.solve(np.array(t0)) if A.bot else [None]*len(ids); S=[A.st(t) for t in t0]; base=S[0]; wild=set(sh.wild)|{'ceiling','glass'}
    mv=[n for n in set().union(*[set(x) for x in S]) if any(n not in x or not _qdq(x[n],base[n]) if n in base else True for x in S)]; st=[n for n in base if n not in mv and n not in wild]
    Vs,Fs,Cs=[],[],[]; k=0
    for n in st: v,f,c=place(n,*base[n]); Vs.append(v);Fs.append(f+k);Cs.append(_shade(v,f,c,LD));k+=len(v)
    SV,SF,SC=np.concatenate(Vs),np.concatenate(Fs),np.concatenate(Cs); b=baker(); jobs=[]
    with ThreadPoolExecutor(threads) as ex: PZ=list(ex.map(lambda f: b.pose_rt(*f) if f is not None and not sh.nocat else None,cf))
    for q,i in enumerate(ids):
        M=[]
        for n in mv:
            if n in S[q] and n not in wild: M.append(place(n,*S[q][n]))
        for w,(dr,ti) in enumerate(blind_state(sh,i/FPS)): v,f=hb.window(w,dr,ti); M.append((v,f.astype(np.int64),np.broadcast_to(np.array(PC['blind']),(len(v),3))))
        if cf[q] is not None and not sh.nocat: x,bi,e,_=PZ[q]; M+=[(x,b.pF,b.pC),(bi,b.bF.astype(np.int64),np.full((len(bi),3),.93)),(e,b.eF.astype(np.int64),np.broadcast_to((.10,.20,.05),(len(e),3)))]
        if bf[q] is not None and not sh.nobot: M+=[(v,np.asarray(f,np.int64),c) for v,f,c in vr.meshes(bf[q][1],1.0)]
        for ex in A.extra: M+=ex(t0[q])
        jobs.append((M,dict(C[i],bars=sh.bars(i/FPS) if callable(sh.bars) else sh.bars)))
    def go(j):
        M,c=j; img=np.empty((H,W,3)); img[:]=(.80,.86,.90); zb=np.zeros((H,W)); e,R=raster.camera(c['eye'],c['at']); a=np.radians(c['roll']); R=np.stack([R[0]*np.cos(a)+R[1]*np.sin(a),R[1]*np.cos(a)-R[0]*np.sin(a),R[2]]); f=W/36*c['lens']
        for v,F,col,pre in [(SV,SF,SC,True)]+[(*m,False) for m in M]:
            v=np.ascontiguousarray(v,dtype=float); q=(v-e)@R.T; z=q[:,2]; zz=np.maximum(z,1e-6); P=np.stack([W/2+q[:,0]/zz*f,H/2-q[:,1]/zz*f],1); _rast(P,z.copy(),np.ascontiguousarray(F),np.ascontiguousarray(col if pre else _shade(v,np.ascontiguousarray(F),np.ascontiguousarray(col,dtype=float),LD)),W,H,img,zb)
        im=(np.clip(img,0,1)*255).astype(np.uint8); 
        if sh.mood=='dark': im=(im*np.array([.62,.72,.80])).astype(np.uint8)
        br=c['bars']
        if br>0: h=int(H*(1-(16/9)/2.39)/2*br); im[:h]=0; im[H-h:]=0
        return im
    with ThreadPoolExecutor(threads) as ex: return ids,list(ex.map(go,jobs))
def label(im,s):
    from PIL import ImageDraw
    p=Image.fromarray(im); d=ImageDraw.Draw(p); d.rectangle([0,0,9+6.2*len(s),13],fill=(0,0,0)); d.text((3,1),s,fill=(255,230,60)); return np.array(p)
def sheet(sh,out=None,n=12,cols=4,W=480,H=270,only=None):
    ids=only or [int(round(x)) for x in np.linspace(0,sh.n-1,min(n,sh.n))]; i,ims=frames(sh,W,H,only=ids); T=sh.times(); g=raster.grid([label(m,f'{sh.name} f{k} t{T[k]:.2f}') for k,m in zip(i,ims)],cols); Image.fromarray(g).save(out or f'{ROOT}/prev/{sh.name}.png'); return out
def video(sh,out=None,W=640,H=360,every=1):
    i,ims=frames(sh,W,H,every); out=out or f'{ROOT}/prev/{sh.name}.mp4'; p=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS/every),'-i','-','-c:v','libx264','-pix_fmt','yuv420p','-crf','18','-r','24',out],stdin=subprocess.PIPE)
    for m in ims: p.stdin.write(m.tobytes())
    p.stdin.close(); p.wait(); return out
def export(sh,start=1):
    """everything Blender needs for one shot, padded by one frame on both sides for motion blur"""
    A=sh.act; d=f'{ROOT}/data/shots/{sh.name}'; os.makedirs(d,exist_ok=True); T=sh.times(1); C=sh.cams(1); n=len(T); S=[A.st(t) for t in T]
    if A.cat: baker().bake(A.cat.solve(T),d+'/cat',start-1)
    if A.bot: vr.save(A.bot.solve(np.array(T)),d+'/bot.npz',start-1)
    names=sorted(set().union(*[set(x) for x in S])); P=np.zeros((len(names),n,3),np.float32); Q=np.zeros((len(names),n,4),np.float32); Q[...,3]=1; vis=np.zeros((len(names),n),bool)
    for k,nm in enumerate(names):
        for i in range(n):
            if nm in S[i]: P[k,i],Q[k,i]=S[i][nm]; vis[k,i]=True
    mv=[bool(np.ptp(P[k],0).max()>1e-6 or np.ptp(Q[k],0).max()>1e-6 or not vis[k].all()) for k in range(len(names))]
    ex=[e(np.array(T)) if False else None for e in []]
    np.savez(d+'/items.npz',names=np.array(names),P=P,Q=Q,vis=vis,mv=np.array(mv)); bl=[blind_state(sh,(i-1)/FPS) for i in range(n)]
    json.dump(dict(name=sh.name,n=sh.n,start=start,cam=[{k:(list(map(float,v)) if isinstance(v,(list,tuple,np.ndarray)) else (None if v is None else float(v))) for k,v in c.items()} for c in C],mood=sh.mood,blinds=bl,wild=list(sh.wild),lights=[{**l,**({'keys':[list(map(float,l['anim'](T[i],(i-1)/FPS))) if hasattr(l['anim'](T[i],(i-1)/FPS),'__len__') else float(l['anim'](T[i],(i-1)/FPS)) for i in range(n)]} if 'anim' in l else {}),**({'locs':[list(map(float,l['loc'](T[i]))) for i in range(n)]} if callable(l.get('loc')) else {}),**({'tgts':[list(map(float,l['at'](T[i]))) for i in range(n)]} if callable(l.get('at')) else {})} for l in sh.lights],shutter=sh.shutter,spp=sh.spp,on=sh.on,times=T,cat=bool(A.cat) and not sh.nocat,bot=bool(A.bot) and not sh.nobot,expo=sh.expo,red=sh.red,grade=sh.grade,fogcol=sh.fogcol,fog=[[list(map(float,q)) for q in sh.fog(T[i],(i-1)/FPS)] for i in range(n)] if sh.fog else None,bars=[float(sh.bars((i-1)/FPS)) if callable(sh.bars) else float(sh.bars) for i in range(n)],mix=[list(map(float,sh.mix((i-1)/FPS))) for i in range(n)] if sh.mix else None),open(d+'/shot.json','w'),default=lambda o:None); 
    for e in A.extra:
        if hasattr(e,'export'): e.export(d,T)
    return d
