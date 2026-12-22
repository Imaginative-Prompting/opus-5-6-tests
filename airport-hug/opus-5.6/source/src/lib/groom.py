"""Hair grown over the sculpt: every strand is stepped along the scalp by direction fields. cm, head space."""
import numpy as np, torch, math
import sdf as S, head as H, view as Vw
from scipy.interpolate import PchipInterpolator
from scipy.spatial import cKDTree
CEN=np.array([0,7.0,1.5])
def polar(P):
    d=P-CEN; r=np.linalg.norm(d,axis=1); return np.degrees(np.arctan2(d[:,0],-d[:,1])),np.degrees(np.arcsin(d[:,2]/r))
LINE_N=PchipInterpolator([0,15,30,45,60,75,84,92,100,112,122,150,181],[29.5,29.5,27.5,22,8,-10,-23,-2,9,6,-24,-42,-47])
LINE_P=PchipInterpolator([0,15,32,45,60,75,84,92,100,112,122,150,181],[50,51,47,33,15,-6,-22,-2,9,6,-22,-36,-40])
def scatter(V,Q,w,n,rng):
    """n random points on the mesh with per-vertex weight w; returns points, normals, nearest vertex ids"""
    T=Vw.tris(Q); a,b,c=V[T[:,0]],V[T[:,1]],V[T[:,2]]
    A=np.linalg.norm(np.cross(b-a,c-a),axis=1)*w[T].mean(1); A/=A.sum()
    k=rng.choice(len(T),n,p=A); u=rng.random(n); v=rng.random(n); f=u+v>1; u[f]=1-u[f]; v[f]=1-v[f]
    N=Vw.vnormals(V,T); P=a[k]+(b[k]-a[k])*u[:,None]+(c[k]-a[k])*v[:,None]
    nn=N[T[k]].mean(1); nn/=np.linalg.norm(nn,axis=1,keepdims=True)
    return P,nn,T[k][np.arange(n),np.argmin(np.stack([u+v,1-u,1-v],1),1)]
def norm(a): return a/(np.linalg.norm(a,axis=-1,keepdims=True)+1e-9)
def noise3(P,f,seed):
    """smooth vector noise from random sinusoids"""
    r=np.random.default_rng(seed); o=np.zeros_like(P)
    for k in range(5):
        w=r.normal(size=(3,3))*f*(0.6+0.35*k); ph=r.random(3)*6.28
        o+=np.sin(P@w.T+ph)/(1+0.5*k)
    return o/2.2
def nosdf(C):
    c=dict(C); c['ear']=0; return lambda p:H.head_sdf(p,c)
def nora_hair(C,V,Q,n=46000,seed=3,tie=(0.0,16.1,3.4),k=26,pony=9000):
    rng=np.random.default_rng(seed); al,ep=polar(V); m=ep-LINE_N(np.abs(al))
    w=np.clip((m+1.5)/7.0,0,1)**1.3*(np.abs(V[:,2])<14)
    P,N,vi=scatter(V,Q,w,n,rng); f=nosdf(C); tie=np.array(tie)
    h=rng.random(n); arc=np.zeros(n)
    pts=[P.copy()]; p=P.copy(); d0=np.linalg.norm(P-tie,axis=1)
    L=d0*1.22; st=(L/(k-1))[:,None]; side=np.sign(P[:,0]+rng.normal(0,.3,n)-0.9)   # soft side part
    prev=None
    for i in range(1,k):
        t=i/(k-1)
        dv,g,_=S.grad(f,p.astype(np.float32),0.05)
        to=tie-p; dist=np.linalg.norm(to,axis=1,keepdims=True)
        tan=norm(to-(to*g).sum(1,keepdims=True)*g)
        fr=np.clip((3.5-p[:,1])/6,0,1)[:,None]          # front: lift and sweep sideways before going back
        sweep=np.stack([side*0.75,np.full(n,0.55),np.full(n,-0.10)],1)
        tan=norm(tan*(1-0.55*fr)+0.55*fr*norm(sweep-(sweep*g).sum(1,keepdims=True)*g))
        dirn=norm(tan+g*(0.42*math.exp(-t*16)))
        if prev is not None: dirn=norm(0.45*prev+0.55*dirn)
        prev=dirn
        q=p; p=p+dirn*np.minimum(st,dist*0.5+0.02); arc+=np.linalg.norm(p-q,axis=1)
        dv,g,_=S.grad(f,p.astype(np.float32),0.05)
        vol=1.0+0.9*np.clip((p[:,2]-4)/6,0,1)              # crown volume
        ht=0.015+(0.040*arc+0.16*h*np.clip(arc/2.5,0,1))*vol
        near=np.clip(1-dist[:,0]/4.5,0,1); ht=ht+near*near*(0.15+0.9*h)
        p=p+g*((ht-dv)*0.85)[:,None]*np.where(dv[:,None]<ht[:,None],1.0,0.55)
        pts.append(p.copy())
    G=np.stack(pts,1)
    # clumps
    cid=rng.choice(n,1500,replace=False); tr=cKDTree(P[cid]); _,ci=tr.query(P)
    tt=np.linspace(0,1,k)[None,:,None]; amt=(0.10+0.55*rng.random((n,1,1)))*tt**0.7*(1-0.3*tt)
    G=G+(G[cid][ci]+(P-P[cid][ci])[:,None]*(1-tt)*0.7-G)*amt
    G+=0.10*tt*(1-0.6*tt)*noise3((G+ci[:,None,None]*0.37).reshape(-1,3),0.55,seed+1).reshape(G.shape)
    fly=rng.random(n)<0.03; G[fly]+=(tt*(1-tt)*2.2)*noise3(G[fly].reshape(-1,3)*0.5,0.5,seed+2).reshape(G[fly].shape)*0.55+(tt*(1-tt))*N[fly][:,None]*1.2
    R=np.full((n,k),0.0062)*(0.75+0.5*rng.random((n,1)))
    return dict(cap=G.astype(np.float32),cap_r=R.astype(np.float32),tie=tie,vi=vi)
def ponytail(tie,chain,n=9000,k=22,seed=5,width=1.55):
    """strands around a guide chain (m,3) that starts at the tie. Returns (n,k,3)."""
    rng=np.random.default_rng(seed); s=np.linspace(0,1,len(chain)); tt=np.linspace(0,1,k)
    from scipy.interpolate import CubicSpline
    cs=CubicSpline(s,chain); 
    u=np.sqrt(rng.random(n)); a=rng.random(n)*6.2832; Lm=0.72+0.28*rng.random(n)**0.6
    cl=rng.integers(0,70,n); cu=np.sqrt(rng.random(70)); ca=rng.random(70)*6.2832; cp=rng.random(70)*6.28
    ox=u*np.cos(a); oy=u*np.sin(a); cx=cu*np.cos(ca); cy=cu*np.sin(ca)
    G=np.zeros((n,k,3)); up=np.array([1.0,0,0])
    for i,t in enumerate(tt):
        q=t*Lm; c=cs(q); d=norm(cs(q,1)); b=norm(np.cross(d,up)); e=np.cross(b,d)
        wd=width*(0.42+0.75*np.sin(np.clip(q*1.05+0.10,0,1)*math.pi)**0.8)*(1-0.55*q**3)
        m=0.62*np.clip(q*2.2,0,1); X=(ox*(1-m)+cx[cl]*m+0.10*ox); Y=(oy*(1-m)+cy[cl]*m+0.10*oy)
        wv=0.17*q*np.sin(q*9.5+cp[cl]); wv2=0.17*q*np.cos(q*8.0+cp[cl]*1.7)
        G[:,i]=c+(e.T*((X+wv)*wd)).T+(b.T*((Y+wv2)*wd*0.85)).T
    R=np.full((n,k),0.0060)*(1-0.55*tt[None]**3); return G.astype(np.float32),R.astype(np.float32)
def wisps(C,roots,seed=8):
    """loose strands: roots = list of (x,y,z, list of offsets, count)"""
    rng=np.random.default_rng(seed); out=[];rad=[]; k=22; f=nosdf(C)
    from scipy.interpolate import CubicSpline
    for (r,off,cnt,spread) in roots:
        pts=np.vstack([[0,0,0],np.array(off,float)])+np.array(r); cs=CubicSpline(np.linspace(0,1,len(pts)),pts); tt=np.linspace(0,1,k)
        base=cs(tt); 
        for j in range(cnt):
            L=0.7+0.3*rng.random(); g=cs(tt*L); o=rng.normal(0,1,3)*spread
            g=g+o*(0.25+0.75*tt[:,None]**1.2)+0.12*tt[:,None]*np.sin(tt[:,None]*7+rng.random(3)*2)
            out.append(g); rad.append(0.0058*(1-0.6*tt**3))
    G=np.array(out); 
    q=G.reshape(-1,3); dv,g,_=S.grad(f,q.astype(np.float32),0.05); q=q+g*np.maximum(0.06-dv,0)[:,None]
    return q.reshape(G.shape).astype(np.float32),np.array(rad,np.float32)
LINE_P2=PchipInterpolator([0,15,30,42,55,66,75,84,92,100,112,122,150,181],[42.5,43.5,43,36,20,3,-9,-22,-2,9,6,-22,-37,-41])
def papa_hair(C,V,Q,n=36000,seed=4,k=12):
    """a full head of white hair, receding at the temples, combed back from the forehead: three to seven centimetres long, lying in layers up to 1.7 cm deep on top and about one at the sides"""
    rng=np.random.default_rng(seed); al,ep=polar(V); aa=np.abs(al); m=ep-LINE_P2(aa)
    w=np.clip((m+1.2)/5.0,0,1)
    P,N,vi=scatter(V,Q,w,n,rng); f=nosdf(C); p=P.copy()
    mp=np.interp(np.arange(n),np.arange(n),(polar(P)[1]-LINE_P2(np.abs(polar(P)[0]))))          # degrees inside the hairline
    tp=np.clip((P[:,2]-4.5)/4,0,1); lo=np.clip((0.5-P[:,2])/5,0,1); edge=np.clip((mp+1)/11,0,1); front=np.clip((3.0-P[:,1])/6,0,1)*tp
    L=(3.0+3.0*tp-1.7*lo)*(0.72+0.42*rng.random(n))*(0.45+0.55*edge); st=(L/(k-1))[:,None]
    top=(0.95+0.75*tp-0.55*lo)*(0.35+0.65*edge)          # depth of the hair here
    lay=rng.random(n)**0.75; h=0.05+top*lay; part=np.sign(P[:,0]+1.6+rng.normal(0,.5,n))
    pts=[p.copy()]; prev=None
    for i in range(1,k):
        t=i/(k-1); _,g,_=S.grad(f,p.astype(np.float32),0.05)
        tq=np.clip((p[:,2]-4.5)/4,0,1); lq=np.clip((0.5-p[:,2])/5,0,1); beh=np.clip((p[:,1]-8)/5,0,1)
        back=np.stack([0.42*part*tq*(1-0.5*t),0.98-0.35*lq-0.55*beh*(1-tq),-0.12-0.62*(1-tq)-0.55*beh],1)
        back+=0.30*noise3(P*0.8,0.5,seed+7); tan=norm(back-(back*g).sum(1,keepdims=True)*g)
        lift=(0.55+0.75*front)*math.exp(-t*3.0); d=norm(tan+g*lift[:,None])
        if prev is not None: d=norm(0.55*prev+0.45*d)
        prev=d; p=p+d*st; dv,g,_=S.grad(f,p.astype(np.float32),0.05)
        want=h*(1-(1-min(1,t*2.6))**2)*(1-0.22*t*t); p=p+g*((want-dv)*np.where(dv<want,0.85,0.45))[:,None]
        pts.append(p.copy())
    G=np.stack(pts,1); cid=rng.choice(n,1500,replace=False); _,ci=cKDTree(P[cid]).query(P); tt=np.linspace(0,1,k)[None,:,None]
    keep=(P-P[cid][ci])[:,None]*(1-tt)*0.8; dh=((h-h[cid][ci])[:,None,None]*N[:,None])*np.minimum(1,tt*2.6); G=G+(G[cid][ci]+keep+dh*0.8-G)*(0.22+0.45*rng.random((n,1,1)))*tt
    G+=0.16*tt*noise3((G+ci[:,None,None]*0.31).reshape(-1,3),0.7,seed+3).reshape(G.shape)+rng.normal(0,0.05,(n,1,3))*tt
    # locks: neighbouring strands gather towards their tips, and each lock lies a little higher, lower or further to the side than the next, so the outline is uneven and the parting lines show
    nl=520; lid=rng.choice(n,nl,replace=False); _,li=cKDTree(P[lid]*[1,.75,1]).query(P*[1,.75,1]+rng.normal(0,.10,(n,3))); LC=G[lid][li]; pull=((0.50+0.38*rng.random((n,1,1)))*np.clip(tt*1.5-0.12,0,1)**0.8); G=G+(LC+(P-P[lid][li])[:,None]*(1-tt)*0.55-G)*pull
    up=rng.normal(0,0.30,nl)[li]*(0.35+0.65*edge); sw=rng.normal(0,0.34,(nl,3))[li]; sw-=(sw*N).sum(1,keepdims=True)*N; G+=(N*up[:,None]+sw*edge[:,None])[:,None]*np.minimum(1,tt*1.7)
    fly=rng.random(n)<0.02; G[fly]+=(tt**1.5)*(N[fly][:,None]*0.45+0.35*noise3(G[fly].reshape(-1,3)*0.6,0.6,seed+5).reshape(G[fly].shape))
    q=G.reshape(-1,3); dv,g,_=S.grad(f,q.astype(np.float32),0.05); G=(q+g*np.maximum(0.03-dv,0)[:,None]).reshape(G.shape)
    R=0.0066*(1-0.65*tt[...,0]**2)*np.ones((n,1)); return dict(cap=G.astype(np.float32),cap_r=R.astype(np.float32),vi=vi)
# ---- face hair: stored as root vertex + offsets so it rides the deforming skin
def brows(C,V,Q,n=560,Lm=0.62,wild=0.10,rad=0.0065,seed=11,k=7):
    rng=np.random.default_rng(seed); a,b,e=C['browr_a'],C['browr_m'],C['browr_b']; bz=C.get('eb_dz',0.0)
    ctr=S.catmull([(1.05,0,a[2]+0.12+bz,0.30),(2.4,0,b[2]+0.12+bz,0.27),(3.8,0,b[2]+0.30+bz,0.19),(5.3,0,e[2]+0.52+bz,0.06)],10)
    fr=np.where(V[:,1]<3.0)[0]; tr=cKDTree(V[fr][:,[0,2]]); N=Vw.vnormals(V,Vw.tris(Q)); vi=[];off=[]
    for sd in (1,-1):
        u=rng.random(n)**0.85*(len(ctr)-1.001); i=u.astype(int); fz=(u-i)[:,None]; c=ctr[i]*(1-fz)+ctr[i+1]*fz
        v=rng.uniform(-1,1,n); x=c[:,0]; z=c[:,2]+v*c[:,3]*0.92; _,j=tr.query(np.stack([sd*x,z],1)); vv=fr[j]
        q=u/(len(ctr)-1); ang=np.radians(78-88*np.clip(q*1.7,0,1)**0.7-v*24*np.clip(q*3,0,1))+rng.normal(0,wild,n)
        d=np.stack([sd*np.cos(ang),np.zeros(n),np.sin(ang)],1); nn=N[vv]; d=norm(d-(d*nn).sum(1,keepdims=True)*nn)
        L=Lm*(0.65+0.5*rng.random(n))*(1-0.45*q); t=np.linspace(0,1,k)[None,:,None]; dn=np.array([0,0,-1.0])
        o=(d[:,None]*t+nn[:,None]*(0.30*t*(1-0.55*t))+dn*0.10*t*t)*L[:,None,None]; vi.append(vv); off.append(o)
    R=rad*(1-0.7*np.linspace(0,1,k)**1.5)[None]*np.ones((2*n,1)); return dict(vi=np.concatenate(vi),off=np.concatenate(off).astype(np.float32),r=R.astype(np.float32))
def moustache(C,V,Q,n=5200,seed=12,k=10):
    rng=np.random.default_rng(seed); mz,mw=C['mouth_z'],C['mouth_w']; N=Vw.vnormals(V,Vw.tris(Q)); a=C['ala']
    x=np.abs(V[:,0]); z=V[:,2]; top=a[2]-0.62-0.22*x-0.10*x**2*0.6; bot=mz+0.42-0.14*x
    w=((z<top)&(z>bot-0.10)&(x<mw+0.95)&(V[:,1]<0.2)&(N[:,1]<0.2)).astype(float)*np.clip((mw+0.95-x)/0.5,0,1)
    P,nn,vi=scatter(V,Q,w,n,rng); sd=np.sign(P[:,0]+rng.normal(0,0.10,n)); ax=np.abs(P[:,0])
    out=np.clip(0.18+0.34*ax,0,1.05); d=np.stack([sd*out,np.full(n,-0.22),np.full(n,-0.92)],1)+rng.normal(0,0.11,(n,3))
    d=norm(d-0.75*np.minimum((d*nn).sum(1,keepdims=True),0)*nn); hgt=np.clip((P[:,2]-(mz+0.3))/1.6,0,1)
    L=(1.05+0.70*hgt+0.20*ax)*(0.72+0.36*rng.random(n)); t=np.linspace(0,1,k)[None,:,None]
    curl=np.stack([sd*0.35,np.full(n,0.30),np.full(n,-0.12)],1)[:,None]
    o=(d[:,None]*t+nn[:,None]*(0.62*t*(1-0.62*t))+curl*t*t*0.35)*L[:,None,None]
    o+=0.05*t*noise3((P[:,None]+o).reshape(-1,3),2.0,seed).reshape(o.shape)
    R=0.0085*(1-0.6*np.linspace(0,1,k)**1.6)[None]*np.ones((n,1)); return dict(vi=vi,off=o.astype(np.float32),r=R.astype(np.float32))
def lashes(C,rig,E,n_up=120,n_lo=52,Lu=0.60,Ll=0.30,rad=0.0115,seed=13,k=8):
    """computed per frame from the lid margins"""
    rng=np.random.default_rng(seed); e=dict(CHD); e.update(E); out=[]; rads=[]; tt=np.linspace(0,1,k)
    for sd,sfx in ((1,'L'),(-1,'R')):
        for up,n,Lb in ((1,n_up,Lu),(0,n_lo,Ll)):
            th=np.linspace(C['lid_in']+16 if up else C['lid_in']+30,C['lid_out']-2,n)+rng.normal(0,0.7,n)
            pu0,pl0,_=[q.cpu().numpy() for q in H.lid_curves(S.T(th.astype(np.float32)),C)]
            u=np.full(n,e['u'+sfx]); l=np.full(n,e['l'+sfx]); pu,pl=rig.lid_targets(pu0,pl0,u,l,e['pitch'],0.16+0.14*np.clip(l,0,1))
            ph=(pu if up else pl); a=np.radians(th); b=np.radians(ph); R=C['eye_r']+C['lid_t']*0.80
            rt=np.stack([R*np.cos(b)*np.sin(a),-R*np.cos(b)*np.cos(a),R*np.sin(b)],1); rad_d=norm(rt)
            tilt=np.radians(ph); s_=(th-th.min())/(np.ptp(th)+1e-6)
            upv=np.stack([-np.sin(b)*np.sin(a),np.sin(b)*np.cos(a),np.cos(b)],1)
            fan=np.stack([np.sin(np.radians((s_-0.42)*95)),np.zeros(n),np.zeros(n)],1)
            L=Lb*(0.65+0.45*np.sin(np.clip(s_*1.15,0,1)*np.pi*0.62+0.25))*(0.85+0.25*rng.random(n)); shut=1-np.clip(u,0,1)
            t=tt[None,:,None]; sg=1 if up else -1
            c1=(-0.05 if up else -0.25)-0.35*shut*(1 if up else 0.2); c2=(0.62 if up else -0.30)-0.25*shut*(1 if up else 0)
            o=rad_d[:,None]*t*1.10+fan[:,None]*t*0.60+upv[:,None]*(c1[:,None,None]*t+c2[:,None,None]*t*t)
            g=rt[:,None]+o*L[:,None,None]; g[...,0]+=C['eye_x']; g[...,1]+=C['eye_y']; g[...,0]*=sd
            out.append(g); rads.append(rad*(0.8 if not up else 1)*(1-0.75*tt**1.4)[None]*np.ones((n,1)))
    return np.concatenate(out).astype(np.float32),np.concatenate(rads).astype(np.float32)
import facerig as FR
CHD=FR.CH
def ride(h,P): return P[h['vi']][:,None]+h['off']
