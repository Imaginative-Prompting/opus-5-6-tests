"""Everything on the cat that isn't furry skin: ears, eyelids, eyes, nose, teeth, tongue, claws, pads, whiskers. cm, rest pose."""
import numpy as np
from catskel import *
import catmodel as cm
from catmodel import measure
EYE,ER=cm.EYE,cm.ER
def nrm(v): v=np.asarray(v,float); return v/np.linalg.norm(v)
def gridF(nu,nv,flip=False,closeu=False):
    F=[]; 
    for i in range(nu if closeu else nu-1):
        for j in range(nv-1):
            a=i*nv+j; b=((i+1)%nu)*nv+j; q=(a,b,b+1,a+1); q=q[::-1] if flip else q; F+= [(q[0],q[1],q[2]),(q[0],q[2],q[3])]
    return np.array(F)
# ---- ears: a curved leaf with an inner and an outer skin ----
EAR_BASE=np.array([-0.85,2.02,1.95]); EAR_TIP=np.array([-1.05,3.42,5.85]); EAR_OPEN=nrm([0.74,0.64,0.10])
def ear(s,nu=33,nv=30):
    b=EAR_BASE*[1,s,1]; t=EAR_TIP*[1,s,1]; a=t-b; H=np.linalg.norm(a); a/=H; o=EAR_OPEN*[1,s,1]; o=nrm(o-a*(o@a)); w=np.cross(a,o)*s   # w points to the outside edge
    U=np.linspace(-1,1,nu); Vv=np.linspace(0,1,nv)**0.9; O=np.zeros((nu,nv,3)); I=np.zeros((nu,nv,3))
    for i,u in enumerate(U):
        for j,v in enumerate(Vv):
            hw=2.34*(1-v**1.45)**0.80+0.05; d=1.28*(1-v)**0.70+0.05
            psi=u*np.radians(88+30*(1-v)**2)
            lean=0.22*np.sin(np.pi*v)*(1 if u>0 else 0.35)*abs(u)**1.5
            p=b+a*(H*v*(1-0.02*u*u)-0.9*(1-v)*abs(u)**2)+w*(hw*np.sin(psi)+lean)-o*(d*np.cos(psi))-o*0.55*v*v
            O[i,j]=p
    # normals from the grid
    du=np.gradient(O,axis=0); dv=np.gradient(O,axis=1); N=np.cross(du,dv); N/=np.linalg.norm(N,axis=2)[...,None]+1e-9
    c=O.mean((0,1)); out=np.sign(np.sum(N[nu//2,3]*(-o))); N*=out if out else 1
    th=(0.13*(1-np.abs(U)**4)[:,None]*(1-Vv**6)[None]+0.035)
    I=O-N*0; Ou=O+N*th[...,None]*0.5; In=O-N*th[...,None]*0.5
    V=np.concatenate([Ou.reshape(-1,3),In.reshape(-1,3)]); f1=gridF(nu,nv); n1=np.cross(V[f1[:,1]]-V[f1[:,0]],V[f1[:,2]]-V[f1[:,0]]); 
    if np.sum(n1*N.reshape(-1,3)[f1[:,0]])<0: f1=f1[:,::-1]
    f2=f1[:,::-1]+nu*nv; rim=[]
    idx=lambda i,j:i*nv+j
    edge=[idx(0,j) for j in range(nv)]+[idx(i,nv-1) for i in range(1,nu)]+[idx(nu-1,j) for j in range(nv-2,-1,-1)]
    for a0,b0 in zip(edge[:-1],edge[1:]): rim+=[(a0,b0,b0+nu*nv),(a0,b0+nu*nv,a0+nu*nv)]
    F=np.concatenate([f1,f2,np.array(rim)]); uv=np.stack(np.meshgrid(U,Vv,indexing='ij'),-1).reshape(-1,2)
    return V+HC,F,np.concatenate([np.zeros(nu*nv),np.ones(nu*nv)]),np.concatenate([uv,uv]),(b+HC,a,o,w)
# ---- eyes ----
def eyeframe(s):
    f=nrm([1,0.235*s,0.055]); up=np.array([0,0,1.0]); r=nrm(np.cross(up,f))*(1 if s>0 else -1)   # r: outwards from the nose
    r=nrm(r-f*(r@f)); u=nrm(np.cross(f,r)*(1 if s>0 else -1)); 
    if u[2]<0: u=-u
    t=np.radians(13.0); r2=r*np.cos(t)+u*np.sin(t); u2=u*np.cos(t)-r*np.sin(t); return EYE*[1,s,1]+HC,f,r2,u2
AZ=np.radians(56); LS=1.75
def lid_edge(sv,openu,openl):
    """elevation (radians) of the upper and lower lid edges, sv in [-1 inner corner, 1 outer corner]"""
    sc=np.clip(sv,-1,1); c=np.radians(-7)*(1-sc**2); sh=(1-np.abs(sc)**2.3)**0.62; ask=1+0.17*sc
    return c+np.radians(49)*openu*sh*ask, c-np.radians(40)*openl*sh*(2-ask)
def lid(s,openu=0.8,openl=0.8,ns=57,nv=16):
    """both lids as patches on a sphere just outside the eyeball. returns V (upper then lower)"""
    c,f,r,u=eyeframe(s); sv=np.linspace(-1,1,ns); sv=np.sign(sv)*np.abs(sv)**0.9*LS; eu,el=lid_edge(sv,openu,openl); O=[]
    j=np.arange(nv); q=np.clip((j-1)/(nv-2),0,1)**1.25; az=(sv*AZ)[:,None]
    for k,(e,back) in enumerate(((eu,np.radians(112)),(el,np.radians(-112)))):
        E=e[:,None]+(back-e[:,None])*q[None]; fz=np.clip((np.abs(sv)-.93)/.12,0,1); fz=fz*fz*(3-2*fz); E[:,1]+=np.radians(0.6)*(1 if k==0 else -1)*(1-fz); R=ER+0.105+0.03*np.sin(np.pi*np.minimum(1,q*3)); R=np.repeat(R[None],ns,0); R[:,0]=ER+0.012+.085*fz; R[:,1]=ER+0.075+.022*fz      # past the corners the two lids are one piece of skin
        ce=np.cos(az); d=r*np.sin(az)[...,None]+f*(ce*np.cos(E))[...,None]+u*(ce*np.sin(E))[...,None]; O.append((c+d*R[...,None]).reshape(-1,3))
    return np.concatenate(O)
IRIS=np.radians(54)
def eyes(nu=56):
    """eyeballs with a recessed iris dish, plus clear corneas. returns V,F,UV(per vertex),mat(0 ball,1 cornea),side"""
    V=[];F=[];U=[];M=[];S=[];n=0
    for s in (1,-1):
        c,f,r,u=eyeframe(s); B=np.stack([r,u,f],1); rl=ER*np.sin(IRIS); hl=ER*np.cos(IRIS)
        rings=[(0.001,hl-.20),(.25*rl,hl-.19),(.5*rl,hl-.16),(.75*rl,hl-.10),(.93*rl,hl-.03),(rl,hl)]+[(ER*np.sin(a),ER*np.cos(a)) for a in np.linspace(IRIS,np.pi*.97,16)[1:]]
        ap=ER+.055; Rc=(rl*rl+(ap-hl)**2)/(2*(ap-hl)); cor=[(rl*1.01*q,ap-Rc+np.sqrt(max(Rc*Rc-(rl*1.01*q)**2,0))) for q in np.sin(np.linspace(0.001,np.pi/2,14))]
        for mat,rg in ((0,rings),(1,cor)):
            v=[]; uv=[]
            for rr,h in rg:
                for k in range(nu): t=2*np.pi*k/nu; v.append(c+B@np.array([rr*np.cos(t),rr*np.sin(t),h])); q=rr/rl if h>=hl-.21 else 1+np.arccos(np.clip(h/ER,-1,1))-IRIS; uv.append((.5+.25*q*np.cos(t),.5+.25*q*np.sin(t)))
            G=[]
            for i in range(len(rg)-1):
                for k in range(nu): a=i*nu+k; b=i*nu+(k+1)%nu; G+=[(a,a+nu,b+nu),(a,b+nu,b)]
            G=np.array(G); 
            if s<0: G=G[:,::-1]
            V.append(np.array(v)); F.append(G+n); U.append(np.array(uv)); M.append(np.full(len(G),mat)); S.append(np.full(len(v),s)); n+=len(v)
    return hs(np.concatenate(V)),np.concatenate(F),np.concatenate(U),np.concatenate(M),np.concatenate(S)
def lidF(s,ns=57,nv=16):
    a=gridF(ns,nv,flip=(s<0)); b=gridF(ns,nv,flip=(s>0))+ns*nv; return np.concatenate([a,b])
# ---- nose, fine resolution ----
def nose():
    save=list(cm.P); cm.P.clear(); H=cm.H; e=cm.ell
    cm.cone('n',H((4.20,-.33,-.70)),H((4.20,.33,-.70)),.215,.215,.2); cm.cone('n',H((4.32,0,-.74)),H((4.30,0,-1.24)),.30,.12,.22); cm.both(lambda sd,s:e('n',H((4.26,.33*s,-.86)),(.29,.235,.215),.16)); e('n',H((4.0,0,-.62)),(.45,.46,.24),.25)
    cm.both(lambda sd,s:e('n',H((4.545,.245*s,-.925)),(.20,.098,.075),.07,cm.rot('x',-24*s),1)); cm.both(lambda sd,s:cm.cone('n',H((4.50,.31*s,-.945)),H((4.26,.60*s,-.90)),.050,.036,.06,1))
    cm.cone('n',H((4.66,0,-.86)),H((4.46,0,-1.42)),.022,.04,.08,1)
    PR=np.array(cm.P,float); cm.P[:]=save; lo=HC+np.array([3.3,-1.1,-1.75]); h=0.028; n=(56,80,60)
    X=lo[0]+np.arange(n[0])*h; Y=lo[1]+np.arange(n[1])*h; Z=lo[2]+np.arange(n[2])*h; vol=cm.sample(PR,lo,h,*n,HC+np.array([99,0,0.]),TMJ,LIP_SLOPE,JAW_OPEN)
    v,f,_,_=measure.marching_cubes(vol,0.0,spacing=(h,)*3); v=cm.smoothv(v+lo,f.astype(np.int64),3); return hs(v),f.astype(np.int64)
def tube(pts,rad,m=10,cap=True):
    pts=np.asarray(pts,float); n=len(pts); T=np.gradient(pts,axis=0); T/=np.linalg.norm(T,axis=1)[:,None]; ref=np.array([0,1,0.]) if abs(T[0][1])<0.9 else np.array([1.,0,0]); V=[]
    for i in range(n):
        a=nrm(np.cross(T[i],ref)); b=np.cross(T[i],a)
        for k in range(m): t=2*np.pi*k/m; V.append(pts[i]+(a*np.cos(t)+b*np.sin(t))*rad[i])
    F=[]
    for i in range(n-1):
        for k in range(m): a=i*m+k; b=i*m+(k+1)%m; F+=[(a,b,b+m),(a,b+m,a+m)]
    V.append(pts[0]); V.append(pts[-1]); 
    for k in range(m): F+=[(len(V)-2,(k+1)%m,k),(len(V)-1,(n-1)*m+k,(n-1)*m+(k+1)%m)]
    F=np.array(F); return np.array(V),F
def sphere(c,r,R=np.eye(3),nu=20,nv=12):
    V=[];
    for i in range(nu):
        for j in range(nv): th=2*np.pi*i/nu; ph=np.pi*j/(nv-1); V.append(np.array(c)+R@(np.array([np.cos(th)*np.sin(ph),np.sin(th)*np.sin(ph),np.cos(ph)])*r))
    return np.array(V),gridF(nu,nv,flip=True,closeu=True)
def curved(base,dirv,bend,L,r0,n=9,pw=1.0):
    t=np.linspace(0,1,n); d=nrm(dirv); b=nrm(np.asarray(bend,float)-d*(np.asarray(bend)@d)); p=np.array(base)+L*(d*t[:,None]+b*(0.30*t**2)[:,None]); return p,r0*(1-t**1.6)**pw+0.004
def build():
    out={}   # name -> (V,F,bone or None,material,extra)
    for sd,s in (('L',1),('R',-1)):
        V,F,ins,uv,fr=ear(s); out['ear'+sd]=(V,F,'ear'+sd,'ear',dict(inner=ins,uv=uv))
        out['lid'+sd]=(lid(s,0.8,0.8),lidF(s),'head','lid',{})
        for k,(x,y,z,L,r) in enumerate(((3.55,0.66,-1.72,1.02,0.145),)): 
            p,rr=curved(HC+[x,y*s,z],(0.10,0.05*s,-1),(-1,0,0),L,r); v,f=tube(p,rr); out[f'canU{sd}']=(v,f,'head','tooth',{})
        jp=lambda q:HC+cm.Rj(q,JAW_OPEN); jd=cm.rot('y',np.degrees(JAW_OPEN))
        p,rr=curved(jp((3.62,0.52*s,-2.25)),jd@np.array([0.16,0.10*s,1]),jd@np.array([-1,0,0.]),0.80,0.125); v,f=tube(p,rr); out[f'canL{sd}']=(v,f,'jaw','tooth',{})
        for k in range(3):
            v,f=tube(*curved(HC+[2.75-0.62*k,(1.05+0.17*k)*s,-1.75-0.10*k],(0.05,0,-1),(-1,0,0),0.36+0.10*k,0.17,6)); out[f'preU{sd}{k}']=(v,f,'head','tooth',{})
            v,f=tube(*curved(jp((2.70-0.60*k,(0.86+0.17*k)*s,-2.35)),jd@np.array([0,0,1.]),jd@np.array([-1,0,0.]),0.34+0.08*k,0.15,6)); out[f'preL{sd}{k}']=(v,f,'jaw','tooth',{})
            v,f=tube(*curved(HC+[3.88-0.03*k,(0.10+0.155*k)*s,-1.78],(0.1,0,-1),(-1,0,0),0.17,0.075,5)); out[f'incU{sd}{k}']=(v,f,'head','tooth',{})
            v,f=tube(*curved(jp((3.86-0.03*k,(0.08+0.12*k)*s,-2.28)),jd@np.array([0.1,0,1.]),jd@np.array([-1,0,0.]),0.15,0.06,5)); out[f'incL{sd}{k}']=(v,f,'jaw','tooth',{})
        # pads
        for nm,x0,bx in (('f',25.0,'ftoe'),('h',-0.7,'htoe')):
            y0=3.4 if nm=='f' else 3.2; w=1.0 if nm=='f' else 0.9
            for k,(o,xo) in enumerate(((-1.18,0.95),(-0.41,1.60),(0.41,1.60),(1.18,0.95))):
                v,f=sphere((x0+xo*(1 if nm=='f' else 0.92),(y0+o*w)*s,0.37),(0.47,0.36,0.30)); out[f'pad{nm}{sd}{k}']=(v,f,bx+sd,'pad',{})
            for k,(o,xo,r) in enumerate(((0,0.05,0.62),(-0.52,-0.32,0.46),(0.52,-0.32,0.46))): v,f=sphere((x0+xo-0.15,(y0+o*w)*s,0.40),(r,r*0.9,0.36)); out[f'padm{nm}{sd}{k}']=(v,f,bx+sd,'pad',{})
            for k,(o,xo) in enumerate(((-1.18,1.62),(-0.41,2.30),(0.41,2.30),(1.18,1.62))):
                b=np.array((x0+xo*(1 if nm=='f' else 0.9)-0.15,(y0+o*w)*s,1.10)); v,f=tube(*curved(b,(1,0.10*np.sign(o)*s,-0.18),(0.0,0,-1),0.95,0.115,9)); out[f'claw{nm}{sd}{k}']=(v,f,bx+sd,'claw',dict(base=b))
    v,f=nose(); out['nose']=(v,f,'head','nose',{})
    # tongue
    n=16; m=14; T=[]
    for i in range(n):
        q=i/(n-1); w=0.80*np.sqrt(max(0,1-max(0,(q-0.55)/0.45)**2.2))+0.02; x=0.2+3.45*q; z=-2.30+0.10*np.sin(q*np.pi)-0.05
        for k in range(m): t=2*np.pi*k/m; T.append(HC+cm.Rj((x,w*np.cos(t),z+0.17*np.sin(t)*(w/0.8)**0.4-0.10*(1-abs(np.cos(t)))*(np.sin(t)>0)),JAW_OPEN))
    F=[]
    for i in range(n-1):
        for k in range(m): a=i*m+k; b=i*m+(k+1)%m; F+=[(a,b+m,b),(a,a+m,b+m)]
    out['tongue']=(np.array(T),np.array(F),'jaw','tongue',{})
    for k,(v,f,b,m,e) in list(out.items()):
        if b in ('head','jaw','earL','earR') : out[k]=(v if k=='nose' else hs(v),f,b,m,e)
    return out
def whiskers(seed=5):
    rg=np.random.default_rng(seed); W=[]
    for sd,s in (('L',1),('R',-1)):
        for r in range(4):
            for k in range([3,4,4,3][r]):
                b=np.array([3.72-0.40*k-0.06*r,(0.98+0.23*k)*s,-1.02-0.27*r-0.02*k]); L=(3.9+1.05*k+rg.uniform(-.4,.5))*(1.0 if r<3 else .8)
                d=nrm([0.42-0.26*k,(1.0)*s,0.20-0.17*r+rg.uniform(-.05,.05)]); t=np.linspace(0,1,12); bend=np.array([-0.35,0,-0.22-0.03*r]); W.append((sd,HC+b+L*(d*t[:,None]+bend*(t**2.0)[:,None]*0.8),0.020*(1-t)**0.8+0.0022,'pad'))
        for k in range(3):
            b=np.array([2.55-0.10*k,(1.45+0.22*k)*s,1.78+0.05*k]); L=2.0+0.30*k+rg.uniform(-.2,.2); d=nrm([0.55,0.42*s+0.12*k*s,1.0]); t=np.linspace(0,1,12); W.append((sd,HC+b+L*(d*t[:,None]+np.array([-0.55,0.25*s,-0.15])*(t**2)[:,None]*0.7),0.0070*(1-t)**0.8+0.0014,'brow'))
        for k in range(2): b=np.array([1.1,2.95*s,-1.0-0.5*k]); t=np.linspace(0,1,12); W.append((sd,HC+b+2.6*(nrm([0.05,1*s,-0.1])*t[:,None]+np.array([-0.5,0,-0.3])*(t**2)[:,None]*0.6),0.013*(1-t)**0.8+0.002,'cheek'))
    return [(a,hs(b),c*HS,d) for a,b,c,d in W]
def eyecenter(s): return hs(eyeframe(s)[0]),ER*HS
if __name__=='__main__':
    import raster; from PIL import Image
    d=np.load('data/cat_skin.npz'); p=build(); W=whiskers(); print(len(p),'parts',sum(len(v[0]) for v in p.values()),'verts',len(W),'whiskers')
    col=dict(ear=(.85,.55,.4),lid=(.62,.42,.30),tooth=(.97,.95,.88),pad=(.95,.6,.55),claw=(.9,.88,.8),nose=(.9,.5,.45),tongue=(.9,.42,.42))
    M=[(d['V'],d['F'],(.85,.62,.42))]+[(v[0],v[1],col[v[3]]) for v in p.values()]
    for s in (1,-1):
        c,f,r,u=eyeframe(s); v,F=sphere(c,(ER,)*3,np.stack([r,u,f],1),40,30); q=(v-c)/ER; ang=np.arccos(np.clip(q@f,-1,1)); cc=np.where((ang<0.80)[:,None],(.62,.72,.25),(.92,.9,.85)); sl=(np.abs(q@r)<0.17*np.sqrt(np.clip(1-((q@u)/0.6)**2,0,1)))&(ang<0.7); cc[sl]=(.03,.03,.03); M.append((v,F,cc))
    for w in W: M.append((*tube(w[1],w[2]*1.8,5),(1,1,1)))
    c0=hs(HC+[0.6,0,0.9]); h=[]
    for e,l in (((60,0,2),(.6,-.4,.8)),((42,-42,6),(.5,-.6,.8)),((0,-60,2),(.2,-.7,.7)),((48,-25,-22),(.5,-.4,-.2)),((45,0,42),(.5,-.4,.8)),((-30,-40,25),(-.3,-.6,.8))): h.append(raster.render(M,c0+np.array(e),c0,fov=15,W=630,H=560,light=l))
    Image.fromarray(raster.grid(h,3)).save('test/cat_p.png')
    ims=[raster.render(M,(3,-150,26),(3,0,15),fov=33,W=950,H=520,light=(.2,-.6,.8)),raster.render(M,(110,-60,30),(24,0,14),fov=20,W=950,H=520,light=(.6,-.4,.8))]
    Image.fromarray(raster.grid(ims,2)).save('test/cat_b.png')
