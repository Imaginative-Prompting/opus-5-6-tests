"""Things sewn onto the coats: buttons, pocket flaps, welts, back half-belt, cuffs tabs. Bound to the cloth by triangle + barycentric."""
import numpy as np, view as Vw
from scipy.spatial import cKDTree
def bind(V,F,P,N0,front,keep=None):
    """project points P (n,3) along y onto the outermost layer of the coat in its rest shape; returns tri ids, barycentrics"""
    T=V[F]; c=T.mean(1); sg=-1 if front else 1; tid=np.zeros(len(P),int); bc=np.zeros((len(P),3)); a2,b2,c2=T[:,0][:,[0,2]],T[:,1][:,[0,2]],T[:,2][:,[0,2]]; ok=np.ones(len(F),bool) if keep is None else keep
    tr=cKDTree(c[:,[0,2]])
    for i,p in enumerate(P):
        best=None
        for t in tr.query_ball_point(p[[0,2]],1.3):
            if not ok[t]: continue
            a,b,d=a2[t],b2[t],c2[t]; q=p[[0,2]]; den=(b[1]-d[1])*(a[0]-d[0])+(d[0]-b[0])*(a[1]-d[1])
            if abs(den)<1e-9: continue
            u=((b[1]-d[1])*(q[0]-d[0])+(d[0]-b[0])*(q[1]-d[1]))/den; v=((d[1]-a[1])*(q[0]-d[0])+(a[0]-d[0])*(q[1]-d[1]))/den; w=1-u-v
            if min(u,v,w)<-0.02: continue
            y=u*T[t,0,1]+v*T[t,1,1]+w*T[t,2,1]
            if best is None or y*sg>best[0]: best=(y*sg,t,(u,v,w))
        if best is None: j=tr.query(p[[0,2]])[1]; best=(0,j,(1/3,)*3)
        tid[i]=best[1]; bc[i]=best[2]
    return tid,bc
def panel(x0,x1,z0,z1,r=0.8,n=0.45,skew=0.0,point=0.0):
    """rounded rectangle as a grid mapped so that the border is smooth: returns points (x,z), quads, and edge weight (0 at rim)"""
    nx=max(6,int((x1-x0)/n)); nz=max(5,int((z1-z0)/n)); u=np.linspace(-1,1,nx+1); v=np.linspace(-1,1,nz+1); U,W=np.meshgrid(u,v); a,b=(x1-x0)/2,(z1-z0)/2; X=U*a; Z=W*b
    # pull corners onto the rounded outline
    ax=np.maximum(np.abs(X)-(a-r),0); az=np.maximum(np.abs(Z)-(b-r),0); m=np.maximum(ax,az); l=np.hypot(ax,az)+1e-9; k=np.where(m>0,m/l,1); X=np.sign(X)*(np.minimum(np.abs(X),a-r)+ax*k); Z=np.sign(Z)*(np.minimum(np.abs(Z),b-r)+az*k)
    if point: Z=Z-point*(1-np.abs(U))*np.clip((1-W)/2,0,1)
    X=X+(x0+x1)/2+skew*W; Z=Z+(z0+z1)/2; i=np.arange((nx+1)*(nz+1)).reshape(nz+1,nx+1); Q=np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4); e=np.minimum(1-np.abs(U),1-np.abs(W)); return np.c_[X.ravel(),np.zeros(X.size),Z.ravel()],Q,e.ravel(),(nx+1,nz+1)
class Trim:
    def __init__(s,who,V,F,part,buttons):
        s.who=who; s.F=F; body=part[F].max(1)==0; s.P=[]; V=np.asarray(V,float)
        def add(name,box,front,off,th,**k):
            P,Q,e,sh=panel(*box,**k); t,b=bind(V,F,P,None,front,body); s.P.append(dict(name=name,t=t,b=b,Q=Q if front else Q[:,::-1],e=e,off=off,th=th,sh=sh,rest=P+np.array([0,-20 if front else 20,0])))
        if who=='PAPA':
            for sd in (1,-1): add('flap',(sd*13.5-7.2,sd*13.5+7.2,84.5,90.2),True,0.42,0.50,r=1.3,skew=-sd*0.5)
            add('welt',(6.2,15.2,120.5,123.0),True,0.36,0.36,r=0.35,skew=0.0)
            add('belt',(-13.5,13.5,101.0,105.6),False,0.45,0.50,r=2.2)
        else:
            for sd in (1,-1): add('patch',(sd*11.0-6.2,sd*11.0+6.2,72.5,86.5),True,0.30,0.32,r=1.8); add('flap',(sd*11.0-6.7,sd*11.0+6.7,83.0,88.4),True,0.75,0.42,r=1.5)
            add('belt',(-11.0,11.0,99.5,103.2),False,0.45,0.45,r=1.8)
        # a finely rounded button with a rim and four holes
        a=np.linspace(0,2*np.pi,28,endpoint=False); prof=[(0.0,.17),(.35,.17),(.62,.18),(.78,.27),(.93,.24),(1.0,.12),(.96,.02),(.80,0.0)]; r=1.32 if who=='PAPA' else 1.55; BV=[(0,0,prof[0][1])]; BF=[]
        for q,h in prof[1:]: BV+= [(q*r*np.cos(x),q*r*np.sin(x),h*1.15) for x in a]
        n=28; BF=[(0,1+j,1+(j+1)%n,1+(j+1)%n) for j in range(n)]
        for i in range(len(prof)-2): BF+= [(1+i*n+j,1+(i+1)*n+j,1+(i+1)*n+(j+1)%n,1+i*n+(j+1)%n) for j in range(n)]
        BV=np.array(BV,float); s.hole=np.zeros(len(BV)); s.bv,s.bf=BV,np.array(BF); H=[]; 
        for x,y in ((.27,.27),(-.27,.27),(.27,-.27),(-.27,-.27)): H.append((x*r*0.85,y*r*0.85))
        s.holes=H; s.btn=[(int(i),0.35) for i in buttons]
        if who=='PAPA': bx=[(-8.5,103.3),(8.5,103.3)]
        else: bx=[(-7.4,101.35),(7.4,101.35)]
        t,b=bind(V,F,np.array([(x,0,z) for x,z in bx]),None,False,body); s.bb=[(t[i],b[i],0.95) for i in range(2)]
        s.nb=len(s.btn)+2
    def eval(s,X,N=None):
        """coat vertices -> list of (name,V,F): flaps as closed thin slabs; buttons with thread as one mesh"""
        F=s.F; N=Vw.vnormals(X,F) if N is None else N; out=[]
        for p in s.P:
            f=F[p['t']]; b=p['b'][:,:,None]; c=(X[f]*b).sum(1); n=(N[f]*b).sum(1); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9; nx,nz=p['sh']; G=c.reshape(nz,nx,3); M=n.reshape(nz,nx,3)
            for _ in range(3):         # relax along both directions so the slab is smoother than the wool under it
                for A in (G,M): A[1:-1]=0.5*A[1:-1]+0.25*(A[:-2]+A[2:]); A[:,1:-1]=0.5*A[:,1:-1]+0.25*(A[:,:-2]+A[:,2:])
            c=G.reshape(-1,3); n=M.reshape(-1,3); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9; e=np.clip(p['e']/0.16,0,1)[:,None]; top=c+n*(p['off']+p['th']*(0.35+0.65*np.sqrt(e))); bot=c+n*(p['off']*0.15); k=len(c); i=np.arange(k).reshape(nz,nx); rim=np.r_[i[0,:-1],i[:-1,-1],i[-1,:0:-1],i[:0:-1,0]]; q=np.roll(rim,-1); out.append((p['name'],np.vstack([top,bot]),np.vstack([p['Q'],np.stack([rim,rim+k,q+k,q],1)])))
        BV=[];BF=[];o=0; fr=[]
        for i,off in s.btn: fr.append((X[i]+N[i]*off,N[i]))
        for t,b,off in s.bb: f=F[t]; n=(N[f]*b[:,None]).sum(0); fr.append(((X[f]*b[:,None]).sum(0)+n*off,n))
        for c,n in fr:
            n=n/np.linalg.norm(n); u=np.cross((0,0,1.0),n); u/=np.linalg.norm(u)+1e-9; v=np.cross(n,u); BV.append(c+s.bv@np.stack([u,v,n])); BF.append(s.bf+o); o+=len(s.bv)
        out.append(('button',np.vstack(BV),np.vstack(BF))); return out
