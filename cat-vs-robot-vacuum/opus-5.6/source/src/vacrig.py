"""Robot rig and motion. Metres, seconds, degrees. Produces a 4x4 matrix per rigid part per frame."""
import numpy as np
from scipy.ndimage import gaussian_filter1d
from geo import Rx,Ry,Rz,nrm
from vacmodel import FEM,TIB,UPA,FOA
from catmotion import keyf,spring,smooth,smoother
d2r=np.radians
LEG=('FL','FR','BL','BR'); LA=dict(FL=108,FR=-108,BL=152,BR=-152); ARM=('L','R'); AA=dict(L=58,R=-58); RS=.150
FOOT=.052
FIXED=['top','led','button','btnring','base','core','seam','bumper','lens','eyes','turret','roller','jawU','jawL','wheelL','wheelR','caster','side']
def names():
    n=[(p,p) for p in FIXED]
    for l in LEG: n+=[(f'{p}_{l}',p) for p in ('hip','femA','femB','knee','tibA','tibB','foot')]
    for a in ARM: n+=[(f'{p}_{a}',q) for p,q in (('sho','hip'),('upaA','upaA'),('upaB','upaB'),('elb','knee'),('foaA','foaA'),('foaB','foaB'),('palm','palm'))]+[(f'fing{k}{j}_{a}','fing'+j) for k in range(3) for j in 'AB']
    return n
NM=names(); IX={n:i for i,(n,_) in enumerate(NM)}
def M4(R,t,s=1.0): m=np.eye(4); m[:3,:3]=R*s; m[:3,3]=t; return m
def aim(d,pole):
    z=nrm(d); x=-(pole-z*(pole@z)); x=nrm(x) if np.linalg.norm(x)>1e-6 else nrm(np.cross(z,[0,1,.1])); return np.stack([x,np.cross(z,x),z],1)       # +z along the bone, pistons (-x) on the pole side
def ik(a,c,l1,l2,pole):
    d=c-a; L=np.linalg.norm(d); Lm=(l1+l2)*.998
    if L>Lm: c=a+d*(Lm/L); L=Lm
    lo=abs(l1-l2)*1.02+1e-4
    if L<lo: c=a+nrm(d+np.array([0,0,1e-6]))*lo; L=lo
    u=(c-a)/L; x=(l1*l1-l2*l2+L*L)/(2*L); h=np.sqrt(max(l1*l1-x*x,0)); p=pole-u*(pole@u); p=nrm(p); return a+u*x+p*h,c
def ext(e,A,B): s=smooth(e/.22); r=np.clip((e-.22)/.78,0,1); return s,A[0]*s+A[1]*r*s,r
def solve(c,feet,hands):
    """c: channels. feet[leg]=(pos,e). hands[arm]=dict(p,e,dir,curl,roll)"""
    O=np.zeros((len(NM),4,4)); O[:]=np.eye(4)*0; O[:,3,3]=1; B=Rz(d2r(c['yaw']))@Ry(-d2r(c['pitch']))@Rx(d2r(c['roll'])); p=np.array([c['x'],c['y'],c['z']]); put=lambda n,R,t,s=1.0: O.__setitem__(IX[n],M4(R,t,max(s,1e-5))); w=lambda q: p+B@np.asarray(q,float)
    lf=c['lift']*.030; hood=np.array([0,0,lf]); tl=Ry(d2r(-5*c['lift']))
    for n in ('top','led','button','btnring'): put(n,B@tl,w(hood+np.array([0,0,-.0016*c['press']]) if n in('button',) else hood))
    put('turret',B@tl@Rz(d2r(c['tur'])),p+B@(hood+tl@np.array([-.045,0,0])))
    for n in ('base','core','seam','bumper','lens','eyes'): put(n,B,p)
    j=c['jaw']; sj=smooth(j/.45); wide=smooth((j-.25)/.75); ja=d2r(-26+44*wide)
    put('roller',B@Ry(d2r(c['rol'])),w((-.004,0,-.0280-.010*wide))); z=-.004-.040*sj; o=.030+.016*wide
    put('jawU',B@Ry(-ja),w((-.004+o,0,z)),max(1e-4,sj)); put('jawL',B@Ry(ja),w((-.004-o,0,z)),max(1e-4,sj))
    rt=.020*c['lift']; put('wheelL',B@Ry(d2r(c['whL'])),w((0,.1235,-.0125+rt))); put('wheelR',B@Ry(d2r(c['whR'])),w((0,-.1235,-.0125+rt))); put('caster',B,w((.098,0,-.0315+rt*.6))); put('side',B@Rx(np.pi)@Rz(d2r(c['sid'])),w((.092,-.104,-.0370)))
    up=np.array([0,0,1.]); info={}
    for l in LEG:
        f,e=feet[l]; a=d2r(LA[l]); s0=np.array([RS*np.cos(a),RS*np.sin(a),.004]); H=w(s0); od=B@np.array([np.cos(a),np.sin(a),0]); s,l1,r1=ext(e,FEM,None); _,l2,r2=ext(e,TIB,None); H=H-od*.045*(1-s)
        if s<=.02:
            for q in ('hip','femA','femB','knee','tibA','tibB','foot'): put(f'{q}_{l}',B,H,1e-5)
            continue
        side=np.array([0,1.,0])*np.sign(LA[l]); oh=od-up*(od@up); pole=up*1.0+nrm(oh+1e-9)*.55; K,E=ik(H,np.asarray(f,float),l1,l2+FOOT*s,pole); u1,u2=nrm(K-H),nrm(E-K); R1,R2=aim(u1,pole),aim(u2,pole); lat=nrm(np.cross(u1,u2)+1e-9); J=np.stack([nrm(np.cross(lat,u1)),lat,u1],1)
        put(f'hip_{l}',J,H,s); put(f'femA_{l}',R1,H,s); put(f'femB_{l}',R1,K-u1*(FEM[1])*s,s); put(f'knee_{l}',J,K,s); put(f'tibA_{l}',R2,K,s); A2=K+u2*l2; put(f'tibB_{l}',R2,A2-u2*TIB[1]*s,s); put(f'foot_{l}',R2,A2,s); info[l]=(H,K,E)
    for a in ARM:
        h=hands[a]; e=h['e']; an=d2r(AA[a]); H=w((RS*np.cos(an),RS*np.sin(an),.002)); od=B@np.array([np.cos(an),np.sin(an),0]); s,l1,r1=ext(e,UPA,None); _,l2,r2=ext(e,FOA,None); H=H-od*.045*(1-s); L_=['sho','upaA','upaB','elb','foaA','foaB','palm']+[f'fing{k}{j}' for k in range(3) for j in 'AB']
        if s<=.02:
            for q in L_: put(f'{q}_{a}',B,H,1e-5)
            continue
        sg=1 if a=='L' else -1; pole=nrm(B@np.array([.25,.95*sg,0])*1.0+up*h.get('elbow',.25)); K,E=ik(H,np.asarray(h['p'],float),l1,l2,pole); u1,u2=nrm(K-H),nrm(E-K); R1,R2=aim(u1,pole),aim(u2,pole); lat=nrm(np.cross(u1,u2)+1e-9); J=np.stack([nrm(np.cross(lat,u1)),lat,u1],1)
        put(f'sho_{a}',J,H,s); put(f'upaA_{a}',R1,H,s); put(f'upaB_{a}',R1,K-u1*UPA[1]*s,s); put(f'elb_{a}',J,K,s*.95); put(f'foaA_{a}',R2,K,s); put(f'foaB_{a}',R2,E-u2*FOA[1]*s,s)
        dr=h.get('dir'); dd=nrm(dr) if dr is not None and np.linalg.norm(dr)>1e-6 else u2; dd=nrm(dd*h.get('dw',1.0)+u2*(1-h.get('dw',1.0))); P=aim(dd,up if abs(dd@up)<.95 else B[:,0])@Rz(d2r(h.get('roll',0))); put(f'palm_{a}',P,E,s)
        for k in range(3):
            t=2*np.pi*k/3; ax=np.array([np.cos(t),np.sin(t),0]); cu=h.get('curl',30); Rf=P@Rz(t)@Ry(d2r(48-.72*cu)); b=E+P@(ax*.0145+np.array([0,0,.018]))*s; put(f'fing{k}A_{a}',Rf,b,s); Rg=Rf@Ry(-d2r(12+.85*cu)); put(f'fing{k}B_{a}',Rg,b+Rf@np.array([0,0,.050])*s,s)
        info[a]=(H,K,E)
    return O,info
CH=dict(x=0,y=0,z=.0475,yaw=0,pitch=0,roll=0,lift=0,jaw=0,press=0,rol=0,sid=0,tur=0,whL=0,whR=0,eye=0,led=1,red=0,lens=1,seam=0)
class Bot:
    def __init__(s,T,hz=120): s.hz=hz; s.dt=1/hz; s.T=T; s.t=np.arange(0,T+1e-9,s.dt); s.n=len(s.t); s.c={k:np.full(s.n,float(v)) for k,v in CH.items()}; s.F={l:[] for l in LEG}; s.H={a:[] for a in ARM}; s.e={**{l:np.zeros(s.n) for l in LEG},**{a:np.zeros(s.n) for a in ARM}}; s.snap={}
    def key(s,name,keys,add=False,sm=.012,kind='pchip'):
        v=keyf(keys if isinstance(keys,(list,tuple)) else [(0,keys)],s.t,kind); v=gaussian_filter1d(v,sm*s.hz,mode='nearest') if sm else v; s.c[name]=(s.c.get(name,0)+v) if add else v; return s
    def keys(s,sm=.012,**k):
        for n,v in k.items(): s.key(n,v,sm=sm)
        return s
    def ext(s,which,keys):
        for w in which: s.e[w]=np.clip(keyf(keys,s.t),0,1.0)
        return s
    def spin(s,name,rate): s.c[name]=s.c[name]+np.cumsum(keyf(rate if isinstance(rate,(list,tuple)) else [(0,rate)],s.t,'lin'))*s.dt; return s
    def drive(s,path,S,a=0,b=1e9):
        """roll along a track on the wheels"""
        w=(s.t>=a)&(s.t<=b); p=path(S); y=np.degrees(path.yaw(S,h=.02)); s.c['x'][w]=p[w,0]; s.c['y'][w]=p[w,1]; s.c['yaw'][w]=y[w]; return s
    def wheels(s):
        y=d2r(s.c['yaw']); vx,vy=np.gradient(s.c['x'],s.dt),np.gradient(s.c['y'],s.dt); v=vx*np.cos(y)+vy*np.sin(y); w=np.gradient(np.unwrap(y),s.dt); s.c['whL']=np.degrees(np.cumsum((v-w*.1235)/.0325)*s.dt); s.c['whR']=np.degrees(np.cumsum((v+w*.1235)/.0325)*s.dt); return s
    def foot(s,leg,t,p,flow=False,space='world'): s.F[leg].append((float(t),np.asarray(p,float),flow,space)); return s
    def hand(s,arm,t,p,flow=True,space='body',curl=30,dir=None,roll=0,elbow=.25): s.H[arm].append((float(t),np.asarray(p,float),flow,space,curl,None if dir is None else np.asarray(dir,float),roll,elbow)); return s
    def neutral(s,leg,t,spread=1.0,fwd=0): i=int(np.clip(round(t*s.hz),0,s.n-1)); y=d2r(s.c['yaw'][i]); o=dict(FL=(.25,.26),FR=(.25,-.26),BL=(-.27,.24),BR=(-.27,-.24))[leg]; q=np.array([s.c['x'][i],s.c['y'][i],0])+Rz(y)@np.array([(o[0]+fwd)*spread,o[1]*spread,0]); return q
    def step(s,leg,t0,t1,q,h=.09):
        """lift, swing, stamp"""
        a=s.F[leg][-1][1]; s.foot(leg,t0,a); s.foot(leg,t0+.45*(t1-t0),a*.42+q*.58+np.array([0,0,h]),True); s.foot(leg,t0+.80*(t1-t0),a*.03+q*.97+np.array([0,0,h*.55]),True); s.foot(leg,t1,q); return s
    def gait(s,a,b,freq,h=.09,spread=1.0,phase=0.0,duty=.52,ph=dict(FL=0,BR=.04,FR=.5,BL=.54),lead=1.0):
        f=np.broadcast_to(np.asarray(freq,float),(s.n,)); ia,ib=int(a*s.hz),min(s.n-1,int(b*s.hz)); Ph=np.zeros(s.n); Ph[ia:ib+1]=np.cumsum(f[ia:ib+1])*s.dt+phase; Ph[ib+1:]=Ph[ib]; inv=lambda q: np.interp(q,Ph[ia:ib+1]+np.arange(ib-ia+1)*1e-9,s.t[ia:ib+1]); s.Ph=Ph
        for l in LEG:
            if not s.F[l]: s.foot(l,a,s.neutral(l,a,spread))
            for m in range(int(np.floor(Ph[ia]))-1,int(np.ceil(Ph[ib]))+1):
                q0,q1=m+ph[l]+duty,m+ph[l]+1.0        # swing window
                if q0<Ph[ia]-1e-6 or q0>Ph[ib]-.08: continue
                t0=inv(q0); t1=inv(q1) if q1<Ph[ib] else b+.06; per=1/max(f[min(s.n-1,int(t0*s.hz))],.4); tm=min(t1+.5*duty*per*lead,s.T); s.step(l,t0,t1,s.neutral(l,tm if q1<Ph[ib] else s.T,spread),h)
        return s
    def _ev(s,K,t,W,extra):
        T=[k[0] for k in K]; j=int(np.clip(np.searchsorted(T,t,side='right')-1,0,len(T)-1))
        if j>=len(T)-1 or t<=T[0]: j=len(T)-1 if t>=T[-1] else 0; return W(K[j]),extra(K[j])
        h=max(T[j+1]-T[j],1e-9); u=(t-T[j])/h; A,B=W(K[j]),W(K[j+1]); ea,eb=extra(K[j]),extra(K[j+1]); a,b,c,d=2*u**3-3*u**2+1,u**3-2*u**2+u,-2*u**3+3*u**2,u**3-u**2; ma=mb=0*A
        if K[j][2] and j>0: ma=(B-W(K[j-1]))/(T[j+1]-T[j-1])*h
        if K[j+1][2] and j+2<len(T): mb=(W(K[j+2])-A)/(T[j+2]-T[j])*h
        return a*A+b*ma+c*B+d*mb, ea*(1-smooth(u))+eb*smooth(u)
    def solve(s,times=None):
        times=np.arange(0,s.T+1e-9,1/24) if times is None else times; o=[]; s.info=[]
        for k in s.F: s.F[k].sort(key=lambda q:q[0])
        for k in s.H: s.H[k].sort(key=lambda q:q[0])
        for t in times:
            t=float(np.clip(t,0,s.T)); x=t*s.hz; i=int(min(np.floor(x),s.n-2)); u=x-i; g=lambda a: a[i]*(1-u)+a[i+1]*u; c={k:g(v) for k,v in s.c.items()}; B=Rz(d2r(c['yaw']))@Ry(-d2r(c['pitch']))@Rx(d2r(c['roll'])); p=np.array([c['x'],c['y'],c['z']]); W=lambda k: k[1] if k[3]=='world' else p+B@k[1]
            feet={l:((s._ev(s.F[l],t,W,lambda k:np.zeros(1))[0] if s.F[l] else p),g(s.e[l])) for l in LEG}; hands={}
            for a in ARM:
                if not s.H[a]: hands[a]=dict(p=p,e=0); continue
                q,ex=s._ev(s.H[a],t,W,lambda k:np.r_[k[4],k[6],k[7],(k[5] if k[5] is not None else [0,0,0])]); hands[a]=dict(p=q,e=g(s.e[a]),curl=ex[0],roll=ex[1],elbow=ex[2],dir=ex[3:6] if np.linalg.norm(ex[3:6])>.2 else None)
            O,inf=solve(c,feet,hands); o.append((c,O)); s.info.append(inf)
        return o
def save(frames,path,start=1): np.savez(path,M=np.array([f[1] for f in frames],np.float32),start=start,**{'c_'+k:np.array([f[0][k] for f in frames],np.float32) for k in ('eye','led','red','lens','seam')})
COL=dict(shell=(.93,.93,.92),dark=(.12,.12,.13),glass=(.80,.82,.84),led=(.6,.9,1),black=(.05,.05,.06),lens=(.1,.1,.12),icon=(.3,.3,.3),core=(.13,.13,.15),metal=(.42,.43,.46),seam=(1,.15,.08),bumper=(.10,.10,.12),frontlens=(.9,.12,.06),belly=(.20,.21,.23),eye=(1,.10,.05),rubber=(.10,.10,.11),bristle=(.75,.16,.12),fang=(.78,.80,.84),joint=(.17,.17,.19),chrome=(.72,.74,.78),glow=(1,.2,.08))
_P=None
def meshes(O,scale=100.0):
    """parts for the CPU previewer (in cm by default)"""
    global _P
    if _P is None: d=np.load('data/vac_parts.npz'); _P={n:(d[n+'|V'].astype(float),d[n+'|F'],np.array([COL[m] for m in d[n+'|N']])[d[n+'|M']]) for n in {p for _,p in NM}}
    M=[]
    for k,(n,p) in enumerate(NM):
        if abs(np.linalg.det(O[k][:3,:3]))<1e-9: continue
        V,F,C=_P[p]; v=(V@O[k][:3,:3].T+O[k][:3,3])*scale; c=np.zeros((len(V),3)); c[F[:,0]]=C; c[F[:,1]]=C; c[F[:,2]]=C; M.append((v,F,c))
    return M
if __name__=='__main__':
    import raster, prev; from PIL import Image; from catmotion import Take
    def stand(z=.50,pitch=72,**k):
        b=Bot(.5); b.keys(z=z,pitch=pitch,lift=1,jaw=k.pop('jaw',1),eye=1,red=1); b.ext(LEG,[(0,1)]); b.ext(ARM,[(0,1)]); [b.foot(l,0,b.neutral(l,0,1.05)) for l in LEG]
        for a,s in (('L',1),('R',-1)): b.hand(a,0,(.12,.30*s,-.30),curl=25)
        return b
    bots=[Bot(.5),stand(),stand(.44,40),stand(.52,66)]; T=0.0; ims=[]; cat=Take(.5); cat.keys(npitch=-4,z=17); cat.trunk(); cat.stand(0,.5); cat.c['yaw'][:]=180; cat.c['x'][:]=95; cat.trunk(); [cat.legs[l].clear() for l in cat.legs]; cat.stand(0,.5); cf=cat.solve([0])[0]
    b0=prev.baker(); x,bi,e,_=b0.pose_rt(*cf); CM=[(x*100,b0.pF,b0.pC),(bi*100,b0.bF,(.95,.9,.85)),(e*100,b0.eF,(.15,.28,.08))]
    views=[(bots[0],(70,-60,60),(0,0,3),34,[]),(bots[0],(60,-20,-55),(0,0,3),34,[]),(bots[1],(150,-70,30),(5,0,42),34,[]),(bots[1],(40,-190,45),(30,0,36),36,CM),(bots[2],(160,60,25),(10,0,38),34,[]),(bots[3],(130,0,10),(0,0,48),34,[])]
    for b,e,t,f,ex in views: ims.append(raster.render(meshes(b.solve([0])[0][1])+ex+([prev.ground()] if e[2]>0 else []),e,t,fov=f,W=640,H=430,light=np.array(e)/200+[0,0,.7]))
    Image.fromarray(raster.grid(ims,3)).save('test/vac.png')
