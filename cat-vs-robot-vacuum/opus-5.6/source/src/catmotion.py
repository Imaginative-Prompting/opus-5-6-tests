"""Cat motion: keyed body channels + footfall planning + follow-through. Works on a fine time grid, sampled later at film frames.
Units cm, seconds, degrees. Legs: LF RF LH RH."""
import numpy as np
from scipy.interpolate import PchipInterpolator, CubicSpline
from scipy.ndimage import gaussian_filter1d
from numba import njit
from catskel import *
import catrig as cr
LEGS=('LF','RF','LH','RH')
GZ=1.15                               # height of the ball of a planted paw above the surface
def smooth(u): u=np.clip(u,0,1); return u*u*(3-2*u)
def smoother(u): u=np.clip(u,0,1); return u*u*u*(u*(6*u-15)+10)
def keyf(keys,t,kind='pchip'):
    k=sorted(keys,key=lambda q:q[0]); x=np.array([q[0] for q in k],float); y=np.array([q[1] for q in k],float)
    if len(k)==1: return np.full(len(t),y[0])
    if kind=='lin': return np.interp(t,x,y)
    f=PchipInterpolator(x,y) if kind=='pchip' else CubicSpline(x,y,bc_type='clamped'); return f(np.clip(t,x[0],x[-1]))
@njit(cache=True)
def _spr(x,xd,h,n,k1,k2,k3):
    o=np.empty_like(x); y=x[0].copy(); v=np.zeros_like(y); k=max(k2,h*h/2+h*k1/2,h*k1)
    for i in range(x.shape[0]):
        for _ in range(n):
            y=y+h*v; v=v+h*(x[i]+k3*xd[i]-y-k1*v)/k
        o[i]=y
    return o
def spring(x,dt,f=4.0,z=0.6,r=0.0):
    """second-order follower: overshoots and settles. x (Nt,...)"""
    w=2*np.pi*f; k1=z/(np.pi*f); k2=1/(w*w); k3=r*z/w; y=np.array(x[0],float); v=np.zeros_like(y); o=np.empty_like(np.asarray(x,float)); xp=np.array(x[0],float); n=max(1,int(np.ceil(dt*w/0.6))); h=dt/n
    x=np.asarray(x,float); xd_=np.diff(x,axis=0,prepend=x[:1])/dt
    if n==1 or True: return _spr(x.reshape(len(x),-1),xd_.reshape(len(x),-1),h,n,k1,k2,k3).reshape(x.shape)
    for i in range(len(x)):
        xd=(x[i]-xp)/dt; xp=np.array(x[i],float)
        for _ in range(n): y=y+h*v; k=max(k2,h*h/2+h*k1/2,h*k1); v=v+h*(x[i]+k3*xd-y-k1*v)/k
        o[i]=y
    return o
def _mk(a): return np.cos(a),np.sin(a),np.zeros_like(a),np.ones_like(a)
def Rx_n(a): c,s,o,i=_mk(np.asarray(a,float)); return np.stack([np.stack([i,o,o],-1),np.stack([o,c,-s],-1),np.stack([o,s,c],-1)],-2)
def Ry_n(a): c,s,o,i=_mk(np.asarray(a,float)); return np.stack([np.stack([c,o,s],-1),np.stack([o,i,o],-1),np.stack([-s,o,c],-1)],-2)
def Rz_n(a): c,s,o,i=_mk(np.asarray(a,float)); return np.stack([np.stack([c,-s,o],-1),np.stack([s,c,o],-1),np.stack([o,o,i],-1)],-2)
def euler_n(y,p,r): return Rz_n(y)@Ry_n(-p)@Rx_n(r)
def orth(M): x=M[:,0]/np.linalg.norm(M[:,0]); z=np.cross(x,M[:,1]); z/=np.linalg.norm(z); return np.stack([x,np.cross(z,x),z],1)
TAILDROP=True
class Path:
    """ground track of the shoulders; the hips follow the same line, like a train"""
    def __init__(s,pts):
        p=np.array(pts,float); p=np.c_[p,np.zeros(len(p))] if p.shape[1]==2 else p; u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p[:,:2],axis=0),axis=1))]
        f=CubicSpline(u,p) if len(p)>2 else (lambda q:p[0]+(p[1]-p[0])*(np.asarray(q)[:,None]/u[-1])); q=np.linspace(0,u[-1],400); x=f(q); d0=x[1]-x[0]; d0/=np.linalg.norm(d0); d1=x[-1]-x[-2]; d1/=np.linalg.norm(d1); a=np.arange(60,0,-1)[:,None]*2.0; x=np.concatenate([x[0]-d0*a,x,x[-1]+d1*a[::-1]]); s.x=x; s.u=np.r_[0,np.cumsum(np.linalg.norm(np.diff(x[:,:2],axis=0),axis=1))]-120.0; s.L=s.u[-1]-120.0
    def __call__(s,q): return np.stack([np.interp(q,s.u,s.x[:,k]) for k in range(3)],-1)
    def yaw(s,q,h=2.0): d=s(np.asarray(q)+h)-s(np.asarray(q)-h); return np.unwrap(np.arctan2(d[...,1],d[...,0]))
GAITS=dict(
 walk =dict(ph=dict(LH=0,LF=.25,RH=.5,RF=.75),duty=dict(F=.63,H=.65),off=dict(F=2.6,H=-1.4),lift=dict(F=3.4,H=2.4),fold=dict(F=88,H=34),track=dict(F=2.3,H=2.2)),
 stalk=dict(ph=dict(LH=0,LF=.23,RH=.5,RF=.73),duty=dict(F=.70,H=.72),off=dict(F=3.4,H=-.6),lift=dict(F=4.0,H=2.4),fold=dict(F=80,H=26),track=dict(F=2.5,H=2.5)),
 trot =dict(ph=dict(LH=0,RF=.03,RH=.5,LF=.53),duty=dict(F=.42,H=.43),off=dict(F=2.2,H=-.8),lift=dict(F=5.2,H=3.8),fold=dict(F=100,H=48),track=dict(F=2.2,H=2.1)),
 gallop=dict(ph=dict(LH=0,RH=.055,LF=.60,RF=.745),duty=dict(F=.235,H=.30),off=dict(F=1.0,H=2.4),lift=dict(F=6.5,H=6.0),fold=dict(F=112,H=62),track=dict(F=2.4,H=2.8)))
class Take:
    def __init__(s,T,hz=120):
        s.hz=hz; s.dt=1/hz; s.t=np.arange(0,T+1e-9,1/hz); s.n=len(s.t); s.T=T; s.c={k:np.full(s.n,float(v)) for k,v in cr.DEF.items()}; s.c['floor']=np.zeros(s.n); s.c['shine']=np.zeros(s.n); s.legs={l:[] for l in LEGS}; s.tailf=(5.2,2.1); s.headlock=0.0; s.extra={}
    # ---- body channels
    def key(s,name,keys,add=False,kind='pchip',sm=.02):
        v=keyf(keys,s.t,kind); v=gaussian_filter1d(v,sm*s.hz,mode='nearest') if sm else v; s.c[name]=(s.c.get(name,0)+v) if add else v; return s
    def keys(s,add=False,sm=.02,**k):
        for n,v in k.items(): s.key(n,v if isinstance(v,(list,tuple)) else [(0,v)],add,sm=sm)
        return s
    def win(s,a,b,fi=.12,fo=.12): return smooth((s.t-a)/max(fi,1e-6))*(1-smooth((s.t-b)/max(fo,1e-6)))
    def wob(s,name,amp,f,seed=0,a=0,b=1e9):
        rg=np.random.default_rng(seed+hash(name)%1000 if False else seed+sum(map(ord,name))); q=sum(rg.uniform(.5,1)*np.sin(2*np.pi*f*m*s.t+rg.uniform(0,6.28)) for m in (.61,1,1.73))/1.6; s.c[name]=s.c.get(name,np.zeros(s.n))+amp*q*s.win(a,b); return s
    # ---- body skeleton only (hips, shoulders) for planning
    def body(s,i): c={k:v[i] for k,v in s.c.items()}; return c
    def trunk(s):
        """pelvis and chest transforms at every sample (all samples at once)"""
        r=np.radians; c=s.c; R=euler_n(r(c['yaw']),r(c['pitch']+c['arch']*.5),r(c['roll'])); h=np.stack([c['x'],c['y'],c['z']],1); t=h+R@(cr.RH['pelvis']-np.array([0,0,HIP[2]])); s.P,s.RP=h,R; pv='pelvis'
        for j in range(1,5): n=f'spine{j}'; t=t+R@(cr.RH[n]-cr.RH[pv]); R=R@Rz_n(r(c['bend']*cr.SBW[j-1]))@Ry_n(r(c['arch']*cr.SPW[j-1]))@Rx_n(r(c['twist']*.25)); pv=n
        s.C,s.RC=t,R; m=np.array([SHO[0],0,SHO[2]])-cr.RH['spine4']; s.SH=t+R@m; return s
    def follow(s,path,S,a=0,b=1e9,neutral=27.2):
        """put the shoulders on path(S(t)); the hips trail behind on the same track. call after arch/pitch/z are set"""
        s.path=path; S=np.asarray(S,float); s.S=S; w=(s.t>=a)&(s.t<=b); s.c['yaw'][w]=0; s.c['bend'][w]=0; s.c['x'][w]=0; s.c['y'][w]=0; s.trunk(); ch=np.hypot(s.SH[:,0]-s.P[:,0],s.SH[:,1]-s.P[:,1]); 
        f=path(S); bk=path(S-ch); d=f-bk; yaw=np.unwrap(np.arctan2(d[:,1],d[:,0])); bend=np.degrees(path.yaw(S+2)-path.yaw(S-ch-4)); bend=(bend+180)%360-180; f=path(S)
        s.c['yaw'][w]=np.degrees(yaw)[w]; s.c['bend'][w]=gaussian_filter1d(bend*.85,.04*s.hz)[w]; s.c['yaw'][w]-=.5*s.c['bend'][w]*0; s.trunk(); e=f-s.SH; s.c['x'][w]+=e[w,0]; s.c['y'][w]+=e[w,1]; s.trunk(); return s
    # ---- legs: knots in time; each knot lives in a space (world, chest, pelvis)
    def knot(s,leg,t,p,space='world',flow=True,fold=0,tilt=0,toe=0,plant=0,yaw=None,mt=None,scap=0,slift=0,eout=0,kout=0): s.legs[leg].append(dict(t=float(t),p=np.asarray(p,float),space=space,flow=flow,fold=fold,tilt=tilt,toe=toe,plant=plant,yaw=yaw,mt=0 if mt is None else mt,mtw=0 if mt is None else 1,scap=scap,slift=slift,eout=eout,kout=kout)); return s
    def plant(s,leg,a,b,p,yaw=None,**k): s.knot(leg,a,p,flow=False,plant=1,yaw=yaw,**k); s.knot(leg,b,p,flow=False,plant=1,yaw=yaw,**k); return s
    def neutral(s,leg,t,dx=0,dy=0,g=None):
        """where this paw would stand if the body stopped here"""
        i=int(np.clip(round(t*s.hz),0,s.n-1)); sd=1 if leg[0]=='L' else -1; yaw=np.radians(s.c['yaw'][i]+(s.c['bend'][i]*.8 if leg[1]=='F' else 0)); R=cr.Rz(yaw); b=s.SH[i] if leg[1]=='F' else s.P[i]; o=np.array([(FBALL[0]-SHO[0]) if leg[1]=='F' else (HBALL[0]-HIP[0]),sd*((FBALL[1] if leg[1]=='F' else HBALL[1])),0]); p=b+R@(o+np.array([dx,sd*dy,0])); p[2]=GZ+(s.c['floor'][i] if g is None else g); return p,np.degrees(yaw)
    def stand(s,a,b,legs=LEGS,**k):
        for l in legs: p,y=s.neutral(l,a,**k); s.plant(l,a,b,p,y)
        return s
    def swing(s,leg,a,b,A,B,lift,fold,ya,yb):
        """the arc of one step: peel off the toes, fold the wrist or hock, reach, open the paw, touch"""
        F=leg[1]=='F'; d=B['p']-A['p']; up=np.array([0,0,1.]); T=b-a; climb=max(0,d[2]); q=lambda u,f,h,**k: s.knot(leg,a+u*T,A['p']+d*np.array([f,f,smooth(u)])+up*(h*lift+.6*climb*(1-abs(2*u-1))),yaw=ya+(yb-ya)*smooth(u),**k)
        if F: q(.22,.10,.62,fold=fold*.92,toe=26,slift=-.3); q(.50,.46,1.0,fold=fold*.80,toe=22,slift=-.5); q(.76,.86,.72,fold=fold*.12,toe=-4,slift=-.6); q(.92,1.0,.20,fold=-10,toe=-14,slift=-.4)
        else: q(.24,.12,.72,fold=fold*.75,toe=34); q(.52,.50,1.0,fold=fold*.62,toe=24); q(.80,.90,.50,fold=fold*.05,toe=-2); q(.93,1.0,.14,fold=-4,toe=-8)
    def gait(s,a,b,name,freq,lift=1.0,phase=0.0,settle=.10,last=None,over=None,track=1.0):
        """plan contacts from a to b. freq: Hz array or number. Needs trunk() (follow does it)."""
        g=GAITS[name]; s.trunk(); f=np.broadcast_to(np.asarray(freq,float),(s.n,)); ia,ib=int(round(a*s.hz)),int(round(b*s.hz)); Ph=np.zeros(s.n); Ph[ia:ib+1]=np.cumsum(f[ia:ib+1])*s.dt; Ph[ib+1:]=Ph[ib]; Ph=Ph-Ph[ia]+phase; s.Ph=Ph; inv=lambda q: np.interp(q,Ph[ia:ib+1]+np.arange(ib-ia+1)*1e-9,s.t[ia:ib+1])
        for l in LEGS:
            k=l[1]; ph,du=g['ph'][l],g['duty'][k]; C=[]
            for m in range(int(np.floor(Ph[ia]))-2,int(np.ceil(Ph[ib]))+2):
                p0,p1=m+ph,m+ph+du
                if p1<=Ph[ia]+.02 or p0>=Ph[ib]-.001: continue
                t0=a if p0<=Ph[ia] else inv(p0); t1=b if p1>=Ph[ib] else inv(p1); st=p0<=Ph[ia]; en=p1>=Ph[ib]; C.append([t0,t1,st,en])
            if C and not C[-1][3]: C.append([b+settle,s.T+settle+.01,False,True])
            elif C: C[-1][1]=max(C[-1][1],s.T)
            K=[]
            for j,(t0,t1,st,en) in enumerate(C):
                old=s.legs[l][-1] if s.legs[l] else None
                if st and old is not None and old['plant']==1: p,y=old['p'],old['yaw']; old['t']=min(old['t'],t0)
                else:
                    if st: p,y=s.neutral(l,t0)
                    else:
                        per=1/max(f[int(np.clip(round(t0*s.hz),0,s.n-1))],.3); tm=t0+.5*du*per if en else .5*(t0+t1); tm=min(tm,s.T); v=np.clip(np.hypot(*(s.SH[min(s.n-1,int(tm*s.hz)+3)]-s.SH[max(0,int(tm*s.hz)-3)])[:2])/(6*s.dt)/40,0,1); p,y=s.neutral(l,tm,dx=g['off'][k]*v,dy=(g['track'][k]*track-(FBALL[1] if k=='F' else HBALL[1]))*v)
                K.append((t0,t1,p,y))
            for j,(t0,t1,p,y) in enumerate(K):
                if last is not None and j==len(K)-1: t1=last
                if j: s.swing(l,K[j-1][1],t0,dict(p=K[j-1][2]),dict(p=p),g['lift'][k]*lift,g['fold'][k],K[j-1][3],y)
                s.plant(l,t0,t1,p,y,slift=0.35 if k=='F' else 0)
        return s
    def legat(s,leg,t,K,B):
        """evaluate one leg at time t from its sorted knots K. B: body transforms at t"""
        T=K['T']; j=int(np.clip(np.searchsorted(T,t,side='right')-1,0,len(T)-1)); 
        def W(k):
            q=K['k'][k]
            if q['space']=='world': return q['p']
            if q['space']=='chest': return B[2]+B[3]@(q['p']-cr.RH['spine4'])
            return B[0]+B[1]@(q['p']-np.array([0,0,HIP[2]]))
        nm=('fold','tilt','toe','plant','mt','mtw','scap','slift','eout','kout'); yb=B[4]; Y=lambda k: K['k'][k]['yaw'] if K['k'][k]['yaw'] is not None else yb; val=lambda k: np.array([K['k'][k][m] for m in nm]+[Y(k)])
        if j>=len(T)-1 or t<=T[0]: j=len(T)-1 if t>=T[-1] else 0; p=W(j); v=val(j)
        else:
            h=T[j+1]-T[j]; u=(t-T[j])/h if h>1e-9 else 1.0; A,B=W(j),W(j+1); va,vb=val(j),val(j+1); h00=2*u**3-3*u**2+1; h10=u**3-2*u**2+u; h01=-2*u**3+3*u**2; h11=u**3-u**2; ma=mb=0*A; na=nb=0*va
            if K['k'][j]['flow'] and j>0: d=T[j+1]-T[j-1]; ma=(B-W(j-1))/d*h; na=(vb-val(j-1))/d*h
            if K['k'][j+1]['flow'] and j+2<len(T): d=T[j+2]-T[j]; mb=(W(j+2)-A)/d*h; nb=(val(j+2)-va)/d*h
            p=h00*A+h10*ma+h01*B+h11*mb; v=h00*va+h10*na+h01*vb+h11*nb
        o=dict(zip(nm,v[:-1])); o['p']=p; o['yaw']=v[-1]; o['plant']=float(np.clip(o['plant'],0,1)); o['mtw']=float(np.clip(o['mtw'],0,1)); return o
    # ---- everything together
    def prepare(s):
        """springs, head stabilisation and the tail: once per take"""
        if getattr(s,'_ready',False): return
        dt=s.dt
        for k,(f,z) in dict(earL=(7,.55),earR=(7,.55),eflatL=(6,.7),eflatR=(6,.7),jaw=(9,.8),wh=(6,.5),hroll=(4.5,.8)).items():
            if np.ptp(s.c[k])>1e-6: s.c[k]=spring(s.c[k],dt,f,z)
        for k in ('hyaw','hpitch'): s.c[k]=gaussian_filter1d(s.c[k],.012*s.hz,mode='nearest')
        s.trunk()
        if s.headlock>0:                                   # the head floats level while the body works under it
            r=np.radians; L_=np.linalg.norm(HEAD0-cr.RH['neck1']); base=s.C+s.RC@(cr.RH['neck1']-cr.RH['spine4']); z=(base+(s.RC@Ry_n(-r(s.c['npitch']*.8)))@(HEAD0-cr.RH['neck1']))[:,2]; zd=gaussian_filter1d(z,.22*s.hz,mode='nearest'); s.c['npitch']=s.c['npitch']+np.degrees(np.clip((zd-z)/L_,-.7,.7))*s.headlock
        s.Ks={}
        for l in LEGS: k=sorted(s.legs[l],key=lambda q:q['t']); assert k,f'{l} has no contacts'; T=np.array([q['t'] for q in k]); s.Ks[l]=dict(k=k,T=np.maximum.accumulate(T+np.arange(len(T))*1e-7))
        # tail: every joint chases its target a little later than the one before, and lies on the floor
        r=np.radians; c=s.c; up,cu,si,sc,tp=(r(c[k]) for k in ('tup','tcurl','tside','tscurl','ttip')); R=s.RP; base=s.P+s.RP@(cr.RH['pelvis']-np.array([0,0,HIP[2]]))+s.RP@(cr.RH['tail0']-cr.RH['pelvis']); D=np.zeros((s.n,NT,3)); RA=np.zeros((s.n,NT,3,3))
        for i in range(NT):
            u=i/(NT-1); dp=up*(.60 if i==0 else .25 if i==1 else .15 if i==2 else 0)+cu/NT*(0.6+0.8*u)+tp*max(0,u-0.55)/1.6; dy=si*(.5 if i==0 else .3 if i==1 else .2 if i==2 else 0)+sc/NT*(0.5+u); R=R@Rz_n(dy)@Ry_n(dp); RA[:,i]=R; D[:,i]=R@cr.REST[f'tail{i}']
        LT=np.array([np.linalg.norm(cr.REST[f'tail{k}']) for k in range(NT)])
        for k in range(NT): u=k/(NT-1); D[:,k]=spring(D[:,k],dt,s.tailf[0]*(1-u)+s.tailf[1]*u,.62)
        s.TR=np.zeros((s.n,NT,3,3)); s.TP=np.zeros((s.n,NT,3)); t=base.copy(); fl=c['floor']; fz=np.clip((fl-base[:,2])/6,0,1); fl=fl-(90*fz*fz*(3-2*fz) if TAILDROP else 0)          # once the cat is below a ledge, the ledge no longer holds its tail up
        for k in range(NT):
            d=D[:,k]/(np.linalg.norm(D[:,k],axis=1)[:,None]+1e-12)*LT[k]; lim=fl+1.55-.05*k-t[:,2]; low=(d[:,2]<lim)&(fl>-900); hz=d*[1,1,0]; ln=np.linalg.norm(hz,axis=1); hz=np.where((ln>.05*LT[k])[:,None],hz/(ln[:,None]+1e-9),-s.RP[:,:,0]*[1,1,0]); hz/=np.linalg.norm(hz,axis=1)[:,None]+1e-9; dz=np.clip(lim,-.95*LT[k],.95*LT[k]); dl=hz*np.sqrt(LT[k]**2-dz**2)[:,None]+np.stack([0*dz,0*dz,dz],1); d=np.where(low[:,None],dl,d); s.TR[:,k]=align_n(RA[:,k]@cr.REST[f'tail{k}'],d)@RA[:,k]; s.TP[:,k]=t; t=t+d
        s._ready=True
    def solve(s,times=None): return s.sample(np.arange(0,s.T+1e-9,1/24) if times is None else times)
    def sample(s,times):
        """list of (controls, R, T) at any times"""
        s.prepare(); o=[]
        if not hasattr(s,'_memo'): s._memo={}
        for t in times:
            t=float(np.clip(t,0,s.T)); key=round(t*1e5)
            if key in s._memo: o.append(s._memo[key]); continue
            x=t*s.hz; i=int(min(np.floor(x+1e-6),s.n-2)); u=max(0.0,x-i); L_=lambda A: A[i]*(1-u)+A[i+1]*u; c={k:float(L_(v)) for k,v in s.c.items()}; O=(lambda A: A[i]) if u<1e-5 else (lambda A: orth(L_(A))); B=(L_(s.P),O(s.RP),L_(s.C),O(s.RC),c['yaw']); ft={l:s.legat(l,t,s.Ks[l],B) for l in LEGS}; R,T,_=cr.solve(dict(c,floor=None),ft); R=R.copy(); T=T.copy()
            for k in range(NT): b=IDX[f'tail{k}']; R[b]=O(s.TR[:,k]); T[b]=L_(s.TP[:,k])
            s._memo[key]=(c,R,T); o.append(s._memo[key])
        return o
def align_n(a,b):
    a=a/(np.linalg.norm(a,axis=1)[:,None]+1e-12); b=b/(np.linalg.norm(b,axis=1)[:,None]+1e-12); v=np.cross(a,b); c=np.clip((a*b).sum(1),-.9999,1); K=np.zeros((len(a),3,3)); K[:,0,1],K[:,0,2],K[:,1,0],K[:,1,2],K[:,2,0],K[:,2,1]=-v[:,2],v[:,1],v[:,2],-v[:,0],-v[:,1],v[:,0]; return np.eye(3)+K+K@K/(1+c)[:,None,None]
# ---- whole-body rhythms, tied to the gait phase
def walk_body(k,Ph,w,z=19.3,amt=1.0):
    c=lambda m,p: np.cos(2*np.pi*(m*Ph-p)); k.c['z']+=w*(z-19.8+.30*amt*c(2,.62)); k.c['pitch']+=w*(.9*amt*c(2,.30)); k.c['roll']+=w*2.4*amt*c(1,.33); k.c['twist']+=-w*4.0*amt*c(1,.36); k.c['yawg']=w*3.6*amt*c(1,.02); k.c['bendg']=-w*7.5*amt*c(1,.05); k.c['y_']=w*.45*amt*c(1,.33); return k
def gallop_body(k,Ph,w,amt=1.0,z=17.6):
    c=lambda m,p: np.cos(2*np.pi*(m*Ph-p)); A=16+40*c(1,.985)+7*c(2,.05); k.c['arch']+=w*A*amt; k.c['z']+=w*(z-19.8+2.3*amt*c(1,.86)); k.c['pitch']+=w*(-1+7.5*amt*c(1,.40)); k.c['npitch']+=w*(-8+12*amt*c(1,.93)); k.c['hpitch']+=w*(-3+2.5*c(1,.45)); k.c['tup']+=w*(22+26*amt*c(1,.33)); k.c['tcurl']+=w*(-18+22*amt*c(1,.10)); return k
def apply_small(k):
    """adds the small yaw/bend/side sway after follow() has set the track"""
    for a,b in (('yaw','yawg'),('bend','bendg')):
        if b in k.c: k.c[a]=k.c[a]+k.c.pop(b)
    if 'y_' in k.c: s=k.c.pop('y_'); y=np.radians(k.c['yaw']); k.c['x']-=s*np.sin(y); k.c['y']+=s*np.cos(y)
    k.trunk(); return k
