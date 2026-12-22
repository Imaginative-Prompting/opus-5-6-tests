# Teeth, gums, tongue, eyeballs, lashes: all analytic surfaces (mm, head space).
import numpy as np
from face import EYE, ER, HINGE
def grid(nu,nv,close_u=False):
    i,j=np.meshgrid(np.arange(nu if close_u else nu-1),np.arange(nv-1),indexing='ij'); a=(i*nv+j).ravel(); b=(((i+1)%nu)*nv+j).ravel(); return np.stack([a,b,b+1,a+1],1)
def arch(s,w,d,z0,y):  # dental arch: s = arc position in mm from the midline -> point, tangent
    t=np.linspace(-1.45,1.45,900); x=w*np.sin(t)*(.94+.06*np.cos(2*t)); z=z0-d*(1-np.cos(t))**1.05; L=np.r_[0,np.cumsum(np.hypot(np.diff(x),np.diff(z)))]; L-=np.interp(0,t,L); s0=s; s=np.clip(s,L[0]+.1,L[-1]-.1); X=np.interp(s,L,x); Z=np.interp(s,L,z); dx=np.interp(s+.05,L,x)-np.interp(s-.05,L,x); dz=np.interp(s+.05,L,z)-np.interp(s-.05,L,z); n=np.hypot(dx,dz); e=s0-s; return np.array([X+e*dx/n,y,Z+e*dz/n]),np.array([dx/n,0,dz/n])
UP=[(8.7,10.4,0,'i'),(6.9,9.0,.6,'l'),(7.7,9.9,-.1,'c'),(7.0,8.3,.4,'p'),(6.8,7.8,.5,'p'),(9.6,7.2,.6,'m'),(9.2,6.8,.8,'m')]
LO=[(5.4,8.6,0,'i'),(5.9,8.7,.1,'i'),(6.8,9.7,-.3,'c'),(7.0,8.4,.4,'p'),(7.0,8.0,.6,'p'),(10.6,7.4,.9,'m'),(10.2,7.0,1.0,'m')]
def tooth(w,h,kind,n=28,m=20):
    # closed crown: superellipse cross-sections from gum to edge.  local axes: a along arch, v up (0 = edge, h = gum), b outward
    v=np.linspace(0,1,m); u=np.linspace(0,2*np.pi,n,endpoint=False); V=[]
    dep=dict(i=(1.5,6.4),l=(1.4,5.8),c=(2.2,7.4),p=(5.6,7.6),m=(8.4,9.4))[kind]
    for q in v:
        ww=w*(.93+.07*np.sin(np.pi*min(q*1.5+.12,1)))*(1-.20*max(q-.45,0)**1.25*1.8)*(1 if q>.0 else .9); edge=1-.55*np.exp(-(q/.055)**1.3); wt=ww*(1-.16*np.exp(-(q/.08)**1.4)); dd=dep[0]+(dep[1]-dep[0])*q**.75; dd*=edge**.6
        ex=2.9 if kind in'il' else 2.5; c,s=np.cos(u),np.sin(u); a=wt/2*np.sign(c)*np.abs(c)**(2/ex); b=dd/2*np.sign(s)*np.abs(s)**(2/2.3)
        front=.95*np.sin(np.pi*(.12+.80*q))-.9*(1-q)*.12; tip=0
        if kind=='c': tip=-1.15*(1-np.clip(np.abs(a)/(w*.5),0,1))*np.exp(-(q/.22)**1.5)+.85*np.exp(-(q/.22)**1.5)
        if kind in'il': tip=.35*np.exp(-((np.abs(a)/(w*.5))-1)**2/.05)*np.exp(-(q/.12)**1.5)
        V.append(np.stack([a,np.full(n,q*h)+tip,b-dd/2+front],1))
    P=np.concatenate(V); Q=[]
    for j in range(m-1):
        for i in range(n): Q.append([j*n+i,j*n+(i+1)%n,(j+1)*n+(i+1)%n,(j+1)*n+i])
    c0=len(P); P=np.concatenate([P,[V[0].mean(0)+[0,-.12,0]]]); T=[[c0,(i+1)%n,i,i] for i in range(n)]; return P,np.array(Q+T)
def orient(V,Q):
    # closed parts: make the winding face outwards (positive volume)
    T=np.concatenate([Q[:,[0,1,2]],Q[:,[0,2,3]]]); c=V.mean(0); a,b,d=(V[T[:,i]]-c for i in range(3)); return Q if np.einsum('ij,ij->',a,np.cross(b,d))>0 else Q[:,::-1]
Y_UP,Y_LO=-72.0,-70.4
def teeth(upper=True):
    rng=np.random.default_rng(3 if upper else 5); L=UP if upper else LO; w,d,z0,y=(24.5,33.0,14.2,Y_UP) if upper else (22.3,31.0,11.0,Y_LO); Vs=[];Qs=[];o=0; sgn=1 if upper else -1; col=[]
    for side in(1,-1):
        s=.13
        for k,(tw,th,off,kind) in enumerate(L):
            c,t=arch(side*(s+tw/2),w,d,z0,y); s+=tw+.05; P,Q=tooth(tw,th,kind); nrm=np.array([-t[2],0,t[0]]); nrm*=np.sign(nrm@np.array([c[0]*.4,0,1.]));
            r=np.radians(rng.normal(0,1.3)); a,v,b=P[:,0]*side,P[:,1],P[:,2]; a,v=a*np.cos(r)-v*np.sin(r),a*np.sin(r)+v*np.cos(r); lean=(.10 if upper else .06)*(1 if kind in'ilc' else .2); b=b-v*lean*(1 if upper else 1.0)+rng.normal(0,.12)
            W=c+a[:,None]*t*1.0+np.outer(b,nrm)+np.outer((v+off*.9)*sgn,[0,1,0]); 
            Q=orient(W,Q); Vs.append(W);Qs.append(Q+o);o+=len(W); col.append(np.clip(P[:,1]/th,0,1))
    return np.concatenate(Vs),np.concatenate(Qs),np.concatenate(col)
def gums(upper=True):
    w,d,z0,y=(24.5,33.0,14.2,Y_UP) if upper else (22.3,31.0,11.0,Y_LO); L=UP if upper else LO; sgn=1 if upper else -1; S=np.linspace(-51,51,321); e=[0]; 
    for t in L: e.append(e[-1]+t[0]+.05)
    e=np.array(e); mids=(e[:-1]+e[1:])/2; V=[]; prof=[(-3.6,1.5),(-2.8,-.6),(-.6,-.9),(.9,.1),(1.5,2.2),(1.5,5.5),(.6,10),(-3,13)] if upper else [(-3.6,1.5),(-2.8,-.6),(-.6,-.9),(.7,.1),(.9,1.6),(.0,3.6),(-3.0,6.0),(-8,8)]
    from scipy.interpolate import CubicSpline
    pr=CubicSpline(np.linspace(0,1,len(prof)),np.array(prof))(np.linspace(0,1,26))
    for s in S:
        c,t=arch(s,w,d,z0,y); n=np.array([-t[2],0,t[0]]); n*=np.sign(n@np.array([c[0]*.4,0,1.])); a=abs(s); k=min(np.searchsorted(e,a)-1,len(L)-1); k=max(k,0); f=np.clip((a-e[k])/(L[k][0]+.05),0,1); sc=np.sin(np.pi*f)**.8; hh=np.interp(a,mids,[l[1]+l[2]*.9 for l in L]); base=hh-3.0+1.75*sc; bulge=.35*sc
        V.append(c+np.outer(pr[:,0]-.7+bulge*np.exp(-((pr[:,1]-3)/3)**2)-(pr[:,1]+base)*(.09 if upper else .05),n)+np.outer((pr[:,1]+base)*sgn,[0,1,0]))
    V=np.concatenate(V); Q=grid(len(S),26); q=Q[26*100+3]; a,b,c_=V[q[0]],V[q[1]],V[q[2]]; nn=np.cross(b-a,c_-a); ok=(nn@np.array([a[0],0,a[2]+25]))>0; return V,(Q if ok else Q[:,::-1])
def tongue(n=60,m=40):
    u=np.linspace(0,1,n); th=np.linspace(0,2*np.pi,m,endpoint=False); V=[]
    for q in u:
        z=8.0-46*q; y=-78.0+6.8*np.sin(np.pi*min(q*.95+.05,1))**.9-1.5*(1-q)**3; w=17.0*np.sqrt(max(1-(1-min(q/.42,1))**2.3,.0))*(1+.12*q)+.05; h=6.2*np.sqrt(max(1-(1-min(q/.3,1))**2.2,0))+.05
        x=w*np.cos(th); yy=h*np.sin(th); yy=np.where(yy>0,yy*.9-1.9*np.exp(-(x/3.6)**2)*(h/6.2)*(q>.02),yy*.8); V.append(np.stack([x,y+yy,np.full(m,z)],1))
    V=np.concatenate(V); Q=[[i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m] for i in range(n-1) for j in range(m)]; return V,orient(V,np.array(Q))
def eyeball(n=96,m=128,cornea=True):
    # profile of revolution about +z: sclera sphere with a corneal bulge (or a flat, recessed iris disc for the inner shell)
    r=ER; ri=6.05; a=np.r_[np.linspace(0,.62,n//2),np.linspace(.64,np.pi,n//2)]; lim=np.arcsin(ri/r); V=[]; th=np.linspace(0,2*np.pi,m,endpoint=False); T=[]
    for q in a:
        R,Z=r*np.sin(q),r*np.cos(q)
        if cornea: t=np.clip(1-(q/lim)**2,0,1); Z+=1.75*t**1.15
        else:
            t=1-np.clip((q-lim*.97)/(lim*.10),0,1); zi=r*np.cos(lim)-.35+.55*np.clip(R/ri,0,1)**2-.5; Z=Z*(1-t)+zi*t if q<lim*1.07 else Z-.02
        V.append(np.stack([R*np.cos(th),R*np.sin(th),np.full(m,Z)],1)); T.append(np.full(m,q))
    V=np.concatenate(V); Q=[[i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m] for i in range(len(a)-1) for j in range(m)]; return V,orient(V,np.array(Q))

if __name__=='__main__':
    d={}
    for k,u in(('U',True),('L',False)): d['teeth'+k],d['teethQ'+k],d['teetht'+k]=teeth(u); d['gum'+k],d['gumQ'+k]=gums(u)
    d['tongue'],d['tongueQ']=tongue(); d['eyei'],d['eyeiQ']=eyeball(cornea=False); d['eyec'],d['eyecQ']=eyeball(cornea=True)
    print({k:(v.shape,np.isfinite(v).all()) for k,v in d.items()}); np.savez('work/mouth.npz',**d)
