"""Position-based cloth for several garments at once (numba). Units cm, seconds.
Constraints are solved patch by patch (serial inside a patch, patches in parallel), seams between patches serially.
Contacts: posed capsule bodies (smooth union torsos), cloth against cloth by hashed points, friction, soft pins, grips."""
import numpy as np, numba as nb, math, os
nb.set_num_threads(min(nb.get_num_threads(),int(os.environ.get('CLOTH_THREADS','12'))))
def edges(F):
    E=np.sort(np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]),1); return np.unique(E,axis=0)
def wings(F):
    H=np.vstack([np.c_[np.sort(F[:,[a,b]],1),F[:,c]] for a,b,c in ((0,1,2),(1,2,0),(2,0,1))]); o=np.lexsort((H[:,1],H[:,0])); H=H[o]; s=(H[1:,0]==H[:-1,0])&(H[1:,1]==H[:-1,1]); i=np.where(s)[0]
    return np.c_[H[i,2],H[i+1,2]]
def far_pairs(V,F,r0,r1,per,seed=1):
    """pairs a few edges apart on the same face of the cloth: they give wool its large soft folds"""
    from scipy.spatial import cKDTree
    a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]]; n=np.cross(b-a,c-a); N=np.zeros_like(V)
    for i in range(3):
        for k in range(3): N[:,k]+=np.bincount(F[:,i],n[:,k],len(V))
    N/=np.linalg.norm(N,axis=1,keepdims=True)+1e-9; P=cKDTree(V).query_pairs(r1,output_type='ndarray'); d=V[P[:,0]]-V[P[:,1]]; l=np.linalg.norm(d,axis=1)
    ok=(l>r0)&((N[P[:,0]]*N[P[:,1]]).sum(1)>0.75)&(np.abs((d*N[P[:,0]]).sum(1))<0.35*l); P=P[ok]; r=np.random.default_rng(seed); q=r.permutation(len(P)); return P[q[:int(per*len(V))]]
def patches(V,size=700):
    lab=np.zeros(len(V),np.int64); st=[np.arange(len(V))]; k=0
    while st:
        i=st.pop()
        if len(i)<=size: lab[i]=k; k+=1; continue
        P=V[i]; ax=np.argmax(np.ptp(P,axis=0)); o=np.argsort(P[:,ax],kind='stable'); h=len(i)//2; st+= [i[o[:h]],i[o[h:]]]
    return lab,k
@nb.njit(fastmath=True,inline='always')
def one(x,w,i,j,L,ks,kc):
    wi=w[i]; wj=w[j]; s=wi+wj
    if s==0: return
    dx=x[i,0]-x[j,0]; dy=x[i,1]-x[j,1]; dz=x[i,2]-x[j,2]; d=math.sqrt(dx*dx+dy*dy+dz*dz)+1e-9; C=d-L; q=(ks if C>0 else kc)*C/(d*s)
    a=wi*q; b=wj*q; x[i,0]-=a*dx; x[i,1]-=a*dy; x[i,2]-=a*dz; x[j,0]+=b*dx; x[j,1]+=b*dy; x[j,2]+=b*dz
@nb.njit(fastmath=True,inline='always')
def capd(px,py,pz,A,B,ra,rb):
    bx=B[0]-A[0]; by=B[1]-A[1]; bz=B[2]-A[2]; h=((px-A[0])*bx+(py-A[1])*by+(pz-A[2])*bz)/(bx*bx+by*by+bz*bz+1e-9); h=min(1.0,max(0.0,h))
    dx=px-A[0]-bx*h; dy=py-A[1]-by*h; dz=pz-A[2]-bz*h; l=math.sqrt(dx*dx+dy*dy+dz*dz)+1e-9; return l-(ra+(rb-ra)*h),dx/l,dy/l,dz/l,h
@nb.njit(parallel=True,fastmath=True,cache=True)
def run(x,v,xp,out,w,E,L,ks,kc,pst,bst,rest,gar,rad,thick,ob,soft,mask,A0,B0,A1,B1,ra,rb,g,own,mu,muc,sm,pi,pa,pb,pk,sub,iters,dt,grav,damp,vmax,selfc,tab,cell,cnt,order,nbr,num,cand,ncand):
    n=len(x); nC=len(ra); nP=len(pst)-1; maxn=nbr.shape[1]; h=dt/sub; dm=math.exp(-h/damp); H=1.7; rc2=1.25*1.25
    A=A0.copy(); B=B0.copy(); Ap=A0.copy(); Bp=B0.copy()
    for q in range(sub):
        t0=q/sub; t1=(q+1)/sub
        for c in range(nC):
            for a in range(3):
                Ap[c,a]=A0[c,a]+(A1[c,a]-A0[c,a])*t0; Bp[c,a]=B0[c,a]+(B1[c,a]-B0[c,a])*t0; A[c,a]=A0[c,a]+(A1[c,a]-A0[c,a])*t1; B[c,a]=B0[c,a]+(B1[c,a]-B0[c,a])*t1
        if q%4==0:
            for i in nb.prange(n):
                k=0
                for c in range(nC):
                    if mask[i,own[c]]==0: continue
                    d,nx,ny,nz,hh=capd(x[i,0],x[i,1],x[i,2],A[c],B[c],ra[c],rb[c])
                    if d<11.0 and k<cand.shape[1]: cand[i,k]=c; k+=1
                ncand[i]=k
                cell[i]=((int(math.floor(x[i,0]/H))*73856093)^(int(math.floor(x[i,1]/H))*19349663)^(int(math.floor(x[i,2]/H))*83492791))&(tab-1)
            if selfc:
                cnt[:]=0
                for i in range(n): cnt[cell[i]+1]+=1
                for i in range(tab): cnt[i+1]+=cnt[i]
                for i in range(n-1,-1,-1): cnt[cell[i]+1]-=1; order[cnt[cell[i]+1]]=i
                # cnt[c+1] now holds the start of cell c; the end is the start of the next occupied one
                for i in nb.prange(n):
                    a=int(math.floor(x[i,0]/H)); b=int(math.floor(x[i,1]/H)); c=int(math.floor(x[i,2]/H)); k=0
                    for da in range(-1,2):
                        for db in range(-1,2):
                            for dc in range(-1,2):
                                key=(((a+da)*73856093)^((b+db)*19349663)^((c+dc)*83492791))&(tab-1); s=cnt[key+1]
                                while s<n and cell[order[s]]==key:
                                    j=order[s]; s+=1
                                    if j==i or k>=maxn: continue
                                    if (x[i,0]-x[j,0])**2+(x[i,1]-x[j,1])**2+(x[i,2]-x[j,2])**2<rc2:
                                        if gar[i]==gar[j] and (rest[i,0]-rest[j,0])**2+(rest[i,1]-rest[j,1])**2+(rest[i,2]-rest[j,2])**2<rc2*1.21: continue
                                        dup=False
                                        for t in range(k):
                                            if nbr[i,t]==j: dup=True; break
                                        if not dup: nbr[i,k]=j; k+=1
                    num[i]=k
        for i in nb.prange(n):
            for a in range(3): xp[i,a]=x[i,a]
            if w[i]>0:
                v[i,2]-=grav*h; s=math.sqrt(v[i,0]**2+v[i,1]**2+v[i,2]**2); f=dm*(vmax/s if s>vmax else 1.0)
                for a in range(3): v[i,a]*=f; x[i,a]+=v[i,a]*h
        for it in range(iters):
            for p in nb.prange(nP):
                for e in range(pst[p],pst[p+1]): one(x,w,E[e,0],E[e,1],L[e],ks[e],kc[e])
            for e in range(bst,len(E)): one(x,w,E[e,0],E[e,1],L[e],ks[e],kc[e])
            for e in range(len(pi)):
                i=pi[e]
                for a in range(3): x[i,a]+=(pa[e,a]+(pb[e,a]-pa[e,a])*t1-x[i,a])*pk[e]
            if selfc:
                for i in nb.prange(n):
                    ax=ay=az=0.0; k=0
                    for t in range(num[i]):
                        j=nbr[i,t]; dx=x[i,0]-x[j,0]; dy=x[i,1]-x[j,1]; dz=x[i,2]-x[j,2]; d2=dx*dx+dy*dy+dz*dz; m=rad[i]+rad[j]
                        if d2<m*m:
                            s=w[i]+w[j]
                            if s==0: continue
                            d=math.sqrt(d2)+1e-9; f=(m-d)*w[i]/s; nx=dx/d; ny=dy/d; nz=dz/d; ax+=nx*f; ay+=ny*f; az+=nz*f; k+=1
                            rx=(x[i,0]-xp[i,0])-(x[j,0]-xp[j,0]); ry=(x[i,1]-xp[i,1])-(x[j,1]-xp[j,1]); rz=(x[i,2]-xp[i,2])-(x[j,2]-xp[j,2]); dn=rx*nx+ry*ny+rz*nz; f=muc*w[i]/s; ax-=(rx-dn*nx)*f; ay-=(ry-dn*ny)*f; az-=(rz-dn*nz)*f
                    f=0.9/max(1.0,k*0.55) if k>0 else 0.0; out[i,0]=ax*f; out[i,1]=ay*f; out[i,2]=az*f
            for i in nb.prange(n):
                if w[i]==0: continue
                px=x[i,0]; py=x[i,1]; pz=x[i,2]
                if selfc: px+=out[i,0]; py+=out[i,1]; pz+=out[i,2]
                th=thick[i]
                for body in range(mask.shape[1]):
                    if mask[i,body]==0: continue
                    sd=1e9; gx=gy=gz=vx=vy=vz=0.0
                    for ci in range(ncand[i]):
                        c=cand[i,ci]
                        if own[c]!=body: continue
                        d,nx,ny,nz,hh=capd(px,py,pz,A[c],B[c],ra[c],rb[c])
                        if d>9.0: continue
                        ux=(A[c,0]-Ap[c,0])*(1-hh)+(B[c,0]-Bp[c,0])*hh; uy=(A[c,1]-Ap[c,1])*(1-hh)+(B[c,1]-Bp[c,1])*hh; uz=(A[c,2]-Ap[c,2])*(1-hh)+(B[c,2]-Bp[c,2])*hh
                        if g[c]==0 or g[c]>=7:
                            if sd>1e8: sd=d; gx=nx; gy=ny; gz=nz; vx=ux; vy=uy; vz=uz
                            else:
                                k_=max(sm-abs(sd-d),0.0)/sm; m=0.5*k_ if d>sd else 1-0.5*k_; sd=min(sd,d)-k_*k_*sm*0.25
                                gx=gx*(1-m)+nx*m; gy=gy*(1-m)+ny*m; gz=gz*(1-m)+nz*m; vx=vx*(1-m)+ux*m; vy=vy*(1-m)+uy*m; vz=vz*(1-m)+uz*m
                        elif d<th:
                            f=th-d; px+=nx*f; py+=ny*f; pz+=nz*f; fx=px-xp[i,0]-ux; fy=py-xp[i,1]-uy; fz=pz-xp[i,2]-uz; dn=fx*nx+fy*ny+fz*nz; fx-=dn*nx; fy-=dn*ny; fz-=dn*nz
                            l=math.sqrt(fx*fx+fy*fy+fz*fz)+1e-9; s=min(1.0,mu*f*3.0/l); px-=fx*s; py-=fy*s; pz-=fz*s
                    ths=th if body==ob[i] else soft
                    if sd<ths:
                        l=math.sqrt(gx*gx+gy*gy+gz*gz)+1e-9; gx/=l; gy/=l; gz/=l; f=ths-sd; px+=gx*f; py+=gy*f; pz+=gz*f; fx=px-xp[i,0]-vx; fy=py-xp[i,1]-vy; fz=pz-xp[i,2]-vz; dn=fx*gx+fy*gy+fz*gz; fx-=dn*gx; fy-=dn*gy; fz-=dn*gz
                        l=math.sqrt(fx*fx+fy*fy+fz*fz)+1e-9; s=min(1.0,mu*f*3.0/l); px-=fx*s; py-=fy*s; pz-=fz*s
                x[i,0]=px; x[i,1]=py; x[i,2]=pz
        for i in nb.prange(n):
            for a in range(3): v[i,a]=(x[i,a]-xp[i,a])/h
class Cloth:
    def __init__(s,garments,thick=0.55,rad=0.40,mu=0.45,mu_c=0.30,sub=24,sm=7.0,g=981.0,damp=0.35,bend=0.35,far=0.10,maxn=28,iters=2):
        off=0; X=[];X0=[];E=[];L=[];S=[];Cc=[];G=[]; s.rng=[]
        def put(e,l,a,b): E.append(e+off);L.append(l);S.append(a);Cc.append(b)
        for gi,d in enumerate(garments):
            V=np.asarray(d['V'],float); F=np.asarray(d['F']); ln=lambda e:np.linalg.norm(V[e[:,0]]-V[e[:,1]],axis=1)*d.get('ease',1.0); bf=np.broadcast_to(np.asarray(d.get('bend',1.0),float),(len(V),)); m=lambda e:np.clip(0.5*(bf[e[:,0]]+bf[e[:,1]]),0,None)
            e=edges(F); put(e,ln(e),np.full(len(e),d.get('stretch',0.95)),np.full(len(e),0.55)); o=wings(F); k=np.clip(bend*m(o),0,0.9); put(o,ln(o),k,k)
            for r0,r1,per,q in ((2.6,3.6,3.0,1.0),(5.0,6.5,2.0,0.45)):
                p=far_pairs(V,F,r0,r1,per); put(p,ln(p),0.0*m(p),np.clip(far*q*m(p),0,0.8))
            if 'links' in d: p=np.asarray(d['links'],int); put(p,np.full(len(p),d.get('link_len',0.85)),np.full(len(p),0.95),np.full(len(p),0.6))
            X0.append(np.asarray(d.get('X0',V),float)); X.append(V); G.append(np.full(len(V),gi)); s.rng.append((off,off+len(V))); off+=len(V)
        s.rest=np.vstack(X); s.near=np.vstack(X0); s.x=s.near.copy(); n=s.n=len(s.x); s.v=np.zeros((n,3)); s.xp=s.x.copy(); s.out=np.zeros((n,3)); s.w=np.ones(n); s.gar=np.concatenate(G).astype(np.int32)
        E=np.vstack(E); L,S,Cc=[np.concatenate(a).astype(float) for a in (L,S,Cc)]; lab,k=patches(s.rest+s.gar[:,None]*500.0); pa=lab[E[:,0]]; inn=pa==lab[E[:,1]]; key=np.where(inn,pa,k); r=np.random.default_rng(0); o=np.lexsort((r.random(len(E)),key))
        s.E=E[o].astype(np.int32); s.L=L[o]; s.S=S[o]; s.C=Cc[o]; c=np.bincount(key,minlength=k+1); s.pst=np.r_[0,np.cumsum(c)][:k+1].astype(np.int64); s.bst=int(s.pst[-1]); s.nseam=len(E)-s.bst
        s.thick=np.concatenate([np.broadcast_to(np.asarray(d.get('thick',thick),float),(len(np.asarray(d['V'])),)) for d in garments]).copy(); s.rad=np.full(n,rad); s.mu,s.mu_c,s.sub,s.sm,s.g,s.damp,s.iters=mu,mu_c,sub,sm,g,damp,iters; s.nbr=np.zeros((n,maxn),np.int32); s.num=np.zeros(n,np.int32); s.cell=np.zeros(n,np.int64); s.tab=1<<17; s.cnt=np.zeros(s.tab+2,np.int64); s.ord=np.zeros(n,np.int64); s.cand=np.zeros((n,72),np.int32); s.nc=np.zeros(n,np.int32); s.mask=np.ones((n,2),np.int8); s.soft=-0.9; s.ob=np.concatenate([np.full(len(np.asarray(d['V'])),d.get('body',0)) for d in garments]).astype(np.int64)
    def frame(s,a,b,dt,pin=None,selfc=True):
        """a,b: colliders at start/end (A,ra,B,rb,g,own). pin: (idx,tgt0,tgt1,k)"""
        if pin is None: pin=(np.zeros(0,int),np.zeros((0,3)),np.zeros((0,3)),np.zeros(0))
        run(s.x,s.v,s.xp,s.out,s.w,s.E,s.L,s.S,s.C,s.pst,s.bst,s.near,s.gar,s.rad,s.thick,s.ob,s.soft,s.mask,a[0].astype(float),a[2].astype(float),b[0].astype(float),b[2].astype(float),a[1].astype(float),a[3].astype(float),a[4].astype(np.int64),a[5].astype(np.int64),s.mu,s.mu_c,s.sm,np.asarray(pin[0],np.int64),np.asarray(pin[1],float),np.asarray(pin[2],float),np.asarray(pin[3],float),s.sub,s.iters,dt,s.g,s.damp,1600.0,selfc,s.tab,s.cell,s.cnt,s.ord,s.nbr,s.num,s.cand,s.nc)
        return s.x
