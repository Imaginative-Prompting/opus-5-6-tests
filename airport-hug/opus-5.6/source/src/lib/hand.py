"""Hands: a posed signed-distance sculpt. Local frame: +x to the fingers, +y out of the palm, thumb at -z (left hand); right hand mirrors z. cm."""
import numpy as np, torch, math, sdf as S, view as Vw
from rig import n_,axang
FN=['in','mi','ri','pi']
SHAPE=dict(
 PAPA=dict(scale=1.05,fat=1.0,knob=1.0,vein=1.0,wr=1.0,
   mcp=dict(ind=(8.9,-0.35,-2.95),mi=(9.25,-0.55,-0.85),ri=(8.75,-0.40,1.25),pi=(7.85,0.0,3.10))),
 NORA=dict(scale=0.93,fat=0.86,knob=0.35,vein=0.25,wr=0.45,
   mcp=dict(ind=(8.9,-0.30,-2.65),mi=(9.2,-0.45,-0.75),ri=(8.7,-0.30,1.10),pi=(7.8,0.05,2.75))))
LEN=dict(ind=(4.5,2.7,2.25),mi=(5.0,3.05,2.35),ri=(4.65,2.85,2.3),pi=(3.6,2.15,2.0))
RAD=dict(ind=(1.02,.87,.77,.60),mi=(1.04,.89,.79,.62),ri=(.97,.83,.74,.58),pi=(.86,.74,.66,.52))
SPR=dict(ind=-5.0,mi=0.0,ri=4.5,pi=10.0)
TH=dict(cmc=(1.9,0.9,-2.3),mcp=(5.3,1.7,-4.7),ip=(8.2,2.1,-6.1),tip=(10.3,2.3,-7.0),r=(1.45,1.18,1.02,.74))
F4=['ind','mi','ri','pi']
def pose_channels(**k):
    """flex per finger (mcp,pip,dip), spread scale, thumb (in, flex, tip)"""
    d=dict(ind=(8,14,8),mi=(8,16,9),ri=(10,18,10),pi=(12,20,10),spread=1.0,th=(0,8,8),thop=0.0); d.update(k); return d
POSES=dict(
 flat=pose_channels(ind=(3,8,5),mi=(4,11,6),ri=(6,13,7),pi=(8,15,8),spread=.95,th=(-3,5,6)),
 relax=pose_channels(ind=(18,26,14),mi=(24,32,16),ri=(28,36,18),pi=(32,38,20),spread=.7,th=(6,14,14)),
 press=pose_channels(ind=(-3,10,6),mi=(-3,10,6),ri=(-2,11,6),pi=(0,13,7),spread=1.9,th=(-10,2,6)),
 clutch=pose_channels(ind=(24,50,26),mi=(27,54,28),ri=(28,54,28),pi=(29,50,26),spread=1.1,th=(8,16,20)),
 grip=pose_channels(ind=(58,82,40),mi=(62,86,42),ri=(64,86,42),pi=(64,82,40),spread=.4,th=(24,30,30)),
 pinch=pose_channels(ind=(46,44,22),mi=(52,50,24),ri=(54,56,28),pi=(54,58,28),spread=.5,th=(20,14,18),thop=16),
 sign=pose_channels(ind=(52,21,8),mi=(55,22,8),ri=(54,22,8),pi=(50,21,8),spread=.6,th=(-16,0,8),thop=-8),
 cradle=pose_channels(ind=(10,20,12),mi=(12,22,13),ri=(14,22,13),pi=(14,22,12),spread=2.2,th=(-12,6,8)))
def mix(a,b,t):
    o={}
    for k in a: o[k]=tuple(np.array(a[k],float)*(1-t)+np.array(b[k],float)*t) if hasattr(a[k],'__len__') else a[k]*(1-t)+b[k]*t
    return o
def bones(who,p):
    """list of frames: each finger -> joint positions (4) and rotations (3) in the left-hand local frame"""
    H=SHAPE[who]; out={}
    for f in F4:
        m=np.array(H['mcp'][f]); a=p[f]; sp=SPR[f]*(p['spread']); R=axang((0,1,0),-sp)     # spread about the palm normal
        J=[m]; Rs=[]; ax=np.array([0,0,1.0])                                             # flexing towards +y (palm) is +rotation about z
        for k in range(3): R=R@axang(ax,a[k]); Rs.append(R); J.append(J[-1]+R@np.array([LEN[f][k],0,0]))
        out[f]=(np.array(J),Rs)
    c,m,i,t=[np.array(TH[k]) for k in ('cmc','mcp','ip','tip')]; inn,fl,tp=p['th']; d1=n_(m-c); hin=n_(np.cross(d1,(0.35,1.0,0.25))); R0=axang((1,0,0.2),-inn*0.9-p.get('thop',0))@axang(hin,-inn*0.55)
    J=[c]; R1=R0; J.append(c+R1@(m-c)); R2=R1@axang(n_(np.cross(i-m,(0.2,0.9,0.55))),-fl); J.append(J[1]+R2@(i-m)); R3=R2@axang(n_(np.cross(t-i,(0.2,0.9,0.55))),-tp); J.append(J[2]+R3@(t-i)); out['th']=(np.array(J),[R1,R2,R3])
    return out
REST=pose_channels(ind=(6,8,5),mi=(6,8,5),ri=(7,9,5),pi=(8,10,6),spread=1.5,th=(0,0,0))
def base_sdf(who,B):
    """smooth hand for posed bones B"""
    H=SHAPE[who]; ft=H['fat']; k_=H['knob']
    def f(p):
        x,y,z=p; q=p; m=H['mcp']
        # wrist and palm
        d=S.capsule((x,y*1.42,z),(-16,0,0),(-0.5,0.1,0),4.0*ft**0.5,2.85*ft**0.5)/1.42
        for f_,zz,r0,r1 in (('ind',-1.35,1.55,1.22),('mi',-0.45,1.6,1.25),('ri',0.55,1.55,1.18),('pi',1.35,1.45,1.05)): d=S.smin(d,S.capsule(p,(0.9,0.15,zz),m[f_],r0*ft**.6,r1*ft),1.1)
        tj=B['th'][0]; c=0.55*tj[0]+0.45*tj[1]
        d=S.smin(d,S.ellipsoid(p,(4.3,1.15,2.25),(3.3,1.15*ft,1.35)),1.0); d=S.smin(d,S.capsule(p,(2.4,1.0,-1.6),tuple(tj[1]*0.92+np.array([.3,0,.2])),1.75*ft,1.2*ft),1.1)
        d=S.smax(d,-S.ellipsoid(p,(5.6,3.0,0.0),(3.0,1.55,1.55)),0.9)
        web=None
        for n in F4+['th']:
            J=B[n][0]; r=(RAD[n] if n!='th' else TH['r']); g=None
            for k in range(3):
                kn=1+0.05*k_*(k>0); c_=S.capsule(p,J[k],J[k+1],r[k]*ft*kn,r[k+1]*ft*(1+0.05*k_)); g=c_ if g is None else S.smin(g,c_,0.28)
            # finger pulp and knuckle
            u=n_(J[3]-J[2]); g=S.smin(g,S.sphere(p,J[3]-u*0.55+B[n][1][2]@np.array([0,0.16,0]),r[3]*ft*1.02),0.4)
            if n!='th':
                g=S.smin(g,S.sphere(p,J[0]+B[n][1][0]@np.array([-0.15,-0.34-0.12*k_,0]),0.80*ft),0.5); g=S.smin(g,S.sphere(p,J[1]+B[n][1][1]@np.array([-0.05,-0.14-0.10*k_,0]),r[1]*ft*0.93),0.4)
            web=g if web is None else S.smin(web,g,0.16)
        return S.smin(d,web,0.62)
    return f
class Hand:
    def __init__(s,who,h=0.115,root='work'):
        import os
        s.who=who; s.B0=bones(who,REST); fn=f'{root}/{who}_hand.npz'
        if not os.path.exists(fn):
            f=base_sdf(who,s.B0); V,Q=S.mesh_ax(f,[np.arange(-13.5,20.5,h),np.arange(-3.6,4.6,h),np.arange(-9.2,6.0,h)],relax=2); keep=V[:,0]>-12.8; ok=keep[Q].all(1); Q=Q[ok]; u=np.unique(Q); m=np.full(len(V),-1); m[u]=np.arange(len(u)); np.savez(fn,V=V[u],Q=m[Q])
        z=np.load(fn); s.V,s.Q=z['V'],z['Q']; s.weights(); s.details()
    def weights(s):
        """bind each vertex to one finger chain, blending along it and into the palm"""
        V=s.V; n=len(V); D=[]; T_=[]
        for f in F4+['th']:
            J=s.B0[f][0]; best=np.full(n,1e9); tt=np.zeros(n)
            for k in range(3):
                a,b=J[k],J[k+1]; ab=b-a; h=np.clip(((V-a)@ab)/(ab@ab),0 if k else -1.5,1); d=np.linalg.norm(V-a-h[:,None]*ab,axis=1); m=d<best; best[m]=d[m]; tt[m]=(k+h[m])
            D.append(best); T_.append(tt)
        D=np.array(D); s.fi=np.argmin(D,0); t=np.array(T_)[s.fi,np.arange(n)]; s.t=t; W=np.zeros((n,4)); L=np.array([np.r_[LEN[f]] if f!='th' else np.array([4.0,3.2,2.3]) for f in F4+['th']])[s.fi]
        sm=lambda c,w:np.clip((t-c)/w+0.5,0,1)
        a=sm(0.0,0.34); b=sm(1.0,0.30); c=sm(2.0,0.34); a,b,c=[q*q*(3-2*q) for q in (a,b,c)]
        palm=(V[:,0]<np.array([s.B0[f][0][0][0] for f in F4+['th']])[s.fi]-1.6)&(s.fi<4); a[palm]=0
        th=s.fi==4; a[th]=np.clip((t[th]+0.05)/0.5,0,1)
        import scipy.sparse as sp
        Q=s.Q; E=np.vstack([Q[:,[0,1]],Q[:,[1,2]],Q[:,[2,3]],Q[:,[3,0]]]); A=sp.coo_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(n,n)).tocsr(); A.data[:]=1; s.A=sp.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A
        jump=np.zeros(n); d_=s.fi[E[:,0]]!=s.fi[E[:,1]]; jump[E[d_].ravel()]=1.0; jump*=(t<1.0)
        for _ in range(9): jump=np.maximum(jump,(s.A@jump>0.01).astype(float))
        for _ in range(6): jump=s.A@jump
        s.seam=np.clip(jump,0,1)[:,None]
        W[:,0]=1-a; W[:,1]=a*(1-b); W[:,2]=a*b*(1-c); W[:,3]=a*b*c; s.W=W
    def details(s):
        """creases, tendons, veins, nails as displacement along the normal, plus colour masks"""
        V=s.V; H=SHAPE[s.who]; N=Vw.vnormals(V,Vw.tris(s.Q)); d=np.zeros(len(V)); s.nail=np.zeros(len(V)); s.red=np.zeros(len(V)); r=np.random.default_rng(5)
        for k,f in enumerate(F4+['th']):
            J,R=s.B0[f]; rr=(RAD[f] if f!='th' else TH['r']); I=s.fi==k
            for j,(c,amp) in enumerate(((0,0.5),(1,1.0),(2,0.75))):
                L=(V-J[c])@R[c]; dor=np.clip(-L[:,1]/0.6,0,1)*(np.abs(L[:,2])<1.0); pal=np.clip(L[:,1]/0.5,0,1)
                if c>0:
                    for q in (-0.42,-0.20,0.0,0.21,0.44): d-=I*dor*amp*0.030*H['wr']*np.exp(-((L[:,0]-q-0.05*np.sin(L[:,2]*5+q*9))/0.055)**2)*np.exp(-(q/0.5)**2)
                    d-=I*pal*0.055*np.exp(-((L[:,0])/0.075)**2)
                    s.red+=I*dor*np.exp(-(L[:,0]/0.55)**2)*0.8
                else:
                    if f!='th': d-=I*pal*0.05*np.exp(-((L[:,0]-1.9)/0.09)**2); s.red+=dor*np.exp(-(L[:,0]/0.8)**2-(L[:,2]/0.9)**2)*0.9
            # nail
            L=(V-J[3])@R[2]; w=0.52*(rr[3]/0.6); u=(L[:,0]+0.52)/0.66; v=L[:,2]/w; inside=np.maximum(np.abs(u)**2.6,0)+np.abs(v)**3.2; dorsal=(L[:,1]<-0.05)&I
            m=np.clip((1.0-inside)/0.16,0,1)*dorsal; s.nail=np.maximum(s.nail,m); d+=m*0.035; d-=dorsal*0.045*np.exp(-((inside-1.25)/0.28)**2)*(u<0.75); s.red+=I*np.exp(-((L[:,0]+0.2)/0.6)**2)*0.5
        # tendons and veins on the back
        bk=np.clip(-N[:,1],0,1)**1.5
        for f,z0 in zip(F4,(-0.9,-0.25,0.45,1.1)):
            m=np.array(H['mcp'][f]); a=np.array([0.6,z0]); b=np.array([m[0]-0.7,m[2]]); P=V[:,[0,2]]; ab=b-a; h=np.clip((P-a)@ab/(ab@ab),0,1); e=np.linalg.norm(P-a-h[:,None]*ab,axis=1); d+=bk*0.085*(0.35+0.65*H['knob'])*np.exp(-(e/0.17)**2)*np.sin(np.clip(h,0.03,1)*np.pi*0.92)**0.5
        for pts in ([(1.5,1.6),(3.2,1.0),(4.6,1.75),(6.4,2.2)],[(3.2,1.0),(4.6,0.1),(6.8,0.25)],[(0.5,-1.3),(2.6,-0.9),(4.4,-1.7),(6.6,-1.9)],[(2.6,-0.9),(4.8,-0.4),(6.9,-0.35)]):
            C=S.catmull([(a,b) for a,b in pts],8); P=V[:,[0,2]]; e=np.full(len(V),9.0)
            for i in range(len(C)-1): a,b=C[i],C[i+1]; ab=b-a; h=np.clip((P-a)@ab/(ab@ab+1e-9),0,1); e=np.minimum(e,np.linalg.norm(P-a-h[:,None]*ab,axis=1))
            d+=bk*0.055*H['vein']*np.exp(-(e/0.11)**2)
        # palm lines
        pm=np.clip(N[:,1],0,1)
        for pts in ([(7.6,3.4),(7.2,1.2),(8.0,-1.2),(8.6,-2.2)],[(6.6,-3.0),(5.9,-0.6),(4.8,1.8)],[(6.7,-3.0),(4.8,-1.6),(2.6,-1.0),(1.0,-0.9)]):
            C=S.catmull([(a,b) for a,b in pts],8); P=V[:,[0,2]]; e=np.full(len(V),9.0)
            for i in range(len(C)-1): a,b=C[i],C[i+1]; ab=b-a; h=np.clip((P-a)@ab/(ab@ab+1e-9),0,1); e=np.minimum(e,np.linalg.norm(P-a-h[:,None]*ab,axis=1))
            d-=pm*0.05*np.exp(-(e/0.07)**2)
        for q in (-0.25,0.05,0.32): d-=0.03*pm*np.exp(-((V[:,0]-q)/0.06)**2)
        s.disp=d; s.red=np.clip(s.red,0,1)
    def pose(s,p,proj=2):
        """p: finger channels -> vertices in the left-hand local frame (unscaled)"""
        B=bones(s.who,p); V=s.V; out=np.zeros_like(V); W=s.W
        for k,f in enumerate(F4+['th']):
            I=np.where(s.fi==k)[0]; J0,R0=s.B0[f]; J,R=B[f]; X=V[I]; Y=W[I,0:1]*X
            for j in range(3): Y=Y+W[I,j+1:j+2]*((X-J0[j])@(R[j]@R0[j].T).T+J[j])
            out[I]=Y
        dl=out-V
        if not hasattr(s,'As'): s.mk=np.where(s.seam[:,0]>1e-3)[0]; s.As=s.A[s.mk]
        sm_=s.seam[s.mk]
        for _ in range(26): dl[s.mk]=dl[s.mk]*(1-sm_)+(s.As@dl)*sm_
        out=V+dl; f=base_sdf(s.who,B); out=S.project(f,out,proj,maxstep=0.22); N=Vw.vnormals(out,Vw.tris(s.Q)); return out+N*s.disp[:,None],B
    def world(s,V,side,R_hand,P_wrist,body,R_fore=None):
        """local -> world for a body side; R_hand from the rig. With the forearm's rotation the part behind the wrist follows the forearm"""
        from rig import frame
        sd=1 if side=='L' else -1; k=SHAPE[s.who]['scale']; L=V*k
        if side=='R': L=L*np.array([1,1,-1.0])
        d0=body.ad*np.array([sd,1,1.0]); p0=np.array([-sd*1.0,0.0,-0.35]); p0=n_(p0-d0*(p0@d0)); F0=frame(d0,p0)
        if R_fore is None: return L@(R_hand@F0).T+P_wrist
        x=V[:,0]; w=np.clip((x+3.4)/4.6,0,1); w=w*w*(3-2*w); rel=(R_fore@F0).T@(R_hand@F0); c=np.clip((np.trace(rel)-1)/2,-1,1); a=math.acos(c); ax=np.array([rel[2,1]-rel[1,2],rel[0,2]-rel[2,0],rel[1,0]-rel[0,1]]); ax=ax/(np.linalg.norm(ax)+1e-9); th=(w*a)[:,None]; cr=np.cross(np.broadcast_to(ax,L.shape),L); Y=L*np.cos(th)+cr*np.sin(th)+ax*(L@ax)[:,None]*(1-np.cos(th)); return Y@(R_fore@F0).T+P_wrist
def tips(who,p):
    """finger-tip pad positions in local, scaled coordinates (left hand)"""
    B=bones(who,p); k=SHAPE[who]['scale']; return np.array([(B[f][0][3]*0.72+B[f][0][2]*0.28+B[f][1][2]@np.array([0,(RAD[f] if f!='th' else TH['r'])[3]*0.8,0]))*k for f in F4+['th']])
