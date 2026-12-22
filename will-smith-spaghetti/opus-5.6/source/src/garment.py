# Cream crewneck: pattern built around the body, draped and simulated as heavy cloth (XPBD), following the arms through the whole action.
import sys, time, numpy as np, numba as nb; sys.path.insert(0,'src'); from numba import njit; from sdf import Field, mesh, vnormals, sample; import choreo as ch; from garment_geo import *
S0=ch.SHO; T0,T1=-.5,33.; FPS=24
def torso(off=0.,h=7.):
    f=Field((-300,-700,-300),(300,-100,140),h)
    f.ell((0,-405,-112),(166+off,205+off,112+off),k=1); f.ell((0,-590,-108),(158+off,190+off,116+off),k=60); f.tube([(-158,-262,-108),(0,-268,-106),(158,-262,-108)],[60+off,74+off,60+off],k=50)
    for s in(1,-1):
        f.ell((s*76,-352,-36),(86+off,66+off,42+off),k=36); f.ell((s*80,-330,-168),(84+off,96+off,44+off),k=40); f.tube([(s*30,-178,-118),(s*88,-206,-112),(s*170,-240,-106)],[38+off,33+off,37+off],k=30); f.ell((s*196,-250,-100),(56+off,56+off,58+off),k=30)
    f.tube([(0,-172,-98),(0,-262,-100)],[60+off,64+off],k=26); f.lo=f.lo+np.array([0,22.,0]); return f
def capsules(t,canon=0.):
    # upper arms and forearms, radii with muscle taper: rows ax,ay,az,ra,bx,by,bz,rb
    C=[]; J={}
    for s in(-1,1):
        S,E,W,_=ch.arm(t,s)
        if canon>0:
            S1=S0[s]; E1=S1+318*n_([s*.80,-.46,.40]); W1=E1+268*n_([s*.30,-.20,.93]); u1,v1=n_(E-S),n_(W-E); u=n_(u1*(1-canon)+n_(E1-S1)*canon); v=n_(v1*(1-canon)+n_(W1-E1)*canon); E=S+318*u; W=E+268*v
        J[s]=(S,E,W); m=E+(W-E)*.30; C+= [(*S,57.,*(S+(E-S)*.45),55.),(*(S+(E-S)*.45),55.,*E,44.),(*E,44.,*m,47.),(*m,47.,*W,31.)]
    return np.array(C),J
def pattern(h=9.5):
    # garment rest surface = offset body in the canonical arms-out pose, cut at neck, hem and wrists
    f=Field((-560,-690,-290),(560,-120,470),h); g=torso(17.,h); 
    ix=np.round((g.lo-f.lo)/h).astype(int); sl=tuple(slice(ix[k],ix[k]+g.n[k]) for k in range(3)); 
    X=[f.lo[k]+np.arange(f.n[k])*h for k in range(3)]; P=np.stack(np.meshgrid(*X,indexing='ij'),-1).reshape(-1,3); f.F[...]=np.clip(sample(g.F,g.lo,h,np.clip(P,g.lo+h,g.lo+(g.n-2)*h))[:,0].reshape(f.n)+np.linalg.norm(P-np.clip(P,g.lo+h,g.lo+(g.n-2)*h),axis=1).reshape(f.n),-1e3,1e3)
    C,J=capsules(1.,1.)
    for c in C: f.tube([c[:3],c[4:7]],[c[3]+13,c[7]+(13 if c[7]>35 else 11)],k=26)
    for s in(1,-1): S,E,W=J[s]; f.tube([W,W+(W-E)/268*60],[44,44],k=3)
    V,Q=mesh(f,relax=8); 
    # cuts
    a=np.arctan2(V[:,0],V[:,2]+100); yc=-168-26*np.cos(a)+19*np.sin(a)**2; rr=np.hypot(V[:,0]/71,(V[:,2]+100)/76); bad=(V[:,1]<-652)|((V[:,1]>yc-16)&(rr<1.14))
    reg=np.zeros(len(V),int); along=np.zeros(len(V)); 
    for s in(1,-1):
        S,E,W=J[s]; u=n_(E-S); d=(V-S)@u; side=V[:,0]*s>120; m=side&(d>8)&(np.linalg.norm(V-S-np.outer(np.clip(d,0,318),u),axis=1)<150); w=n_(W-E); dw=(V-W)@w; near=np.linalg.norm(V-W,axis=1)<130; bad|=near&(dw>-30); f2=(V-E)@w; reg[m|(near)|((f2>0)&side&(np.linalg.norm(V-E-np.outer(np.clip(f2,0,268),w),axis=1)<110))]=s
    ok=~bad; Q=Q[ok[Q].all(1)]; used=np.zeros(len(V),bool); used[Q.ravel()]=True; m=np.cumsum(used)-1; V,reg=V[used],reg[used]; Q=m[Q]
    from scipy.sparse import coo_matrix; from scipy.sparse.csgraph import connected_components
    e=np.concatenate([Q[:,[0,1]],Q[:,[1,2]],Q[:,[2,3]]]); _,lab=connected_components(coo_matrix((np.ones(len(e)),(e[:,0],e[:,1])),shape=(len(V),)*2),directed=False); big=np.argmax(np.bincount(lab)); used=lab==big; m=np.cumsum(used)-1; Q=m[Q[used[Q].all(1)]]; V,reg=V[used],reg[used]
    return V,Q,reg,J
def boundary(Q):
    e=np.concatenate([Q[:,[0,1]],Q[:,[1,2]],Q[:,[2,3]],Q[:,[3,0]]]); k=np.sort(e,1); u,i,c=np.unique(k,axis=0,return_index=True,return_counts=True); return u[c==1]
@njit(fastmath=True,cache=True)
def _sim(X,V,Xp,w,E,L0,al,Pin,Pt0,Pt1,Cp0,Cp1,G,lo,h,sub,dt,off,breath0,breath1,fr,damp,grav):
    n=len(X); ne=len(E); nc=len(Cp0); gx,gy,gz=G.shape[0],G.shape[1],G.shape[2]
    for s in range(sub):
        u=(s+1)/sub
        for i in range(n):
            for k in range(3): V[i,k]*=damp
            V[i,1]-=grav*dt
            for k in range(3): Xp[i,k]=X[i,k]; X[i,k]+=V[i,k]*dt
        for q in range(len(Pin)):
            i=Pin[q]
            for k in range(3): X[i,k]=Pt0[q,k]*(1-u)+Pt1[q,k]*u
        for it in range(2):
            for q in range(ne):
                e=q if (s+it)&1 else ne-1-q; i,j=E[e,0],E[e,1]; dx,dy,dz=X[j,0]-X[i,0],X[j,1]-X[i,1],X[j,2]-X[i,2]; l=np.sqrt(dx*dx+dy*dy+dz*dz)+1e-9; W=w[i]+w[j]
                if W==0: continue
                g=(l-L0[e])/l/(W+al[e]/(dt*dt))
                if l<L0[e]: g*=.55     # knit gives in compression before it buckles
                X[i,0]+=dx*g*w[i];X[i,1]+=dy*g*w[i];X[i,2]+=dz*g*w[i];X[j,0]-=dx*g*w[j];X[j,1]-=dy*g*w[j];X[j,2]-=dz*g*w[j]
        br=(breath0*(1-u)+breath1*u)*2.2
        for i in range(n):
            if w[i]==0: continue
            x,y,z=X[i]; d=1e9; nx=ny=nz=0.; vx=vy=vz=0.
            a,b,c=(x-lo[0])/h,(y-lo[1])/h,(z-lo[2])/h
            if a>=0 and b>=0 and c>=0 and a<gx-1 and b<gy-1 and c<gz-1:
                ia,ib,ic=int(a),int(b),int(c); fa,fb,fc=a-ia,b-ib,c-ic; g000,g001,g010,g011=G[ia,ib,ic],G[ia,ib,ic+1],G[ia,ib+1,ic],G[ia,ib+1,ic+1]; g100,g101,g110,g111=G[ia+1,ib,ic],G[ia+1,ib,ic+1],G[ia+1,ib+1,ic],G[ia+1,ib+1,ic+1]
                x0=(g000*(1-fc)+g001*fc)*(1-fb)+(g010*(1-fc)+g011*fc)*fb; x1=(g100*(1-fc)+g101*fc)*(1-fb)+(g110*(1-fc)+g111*fc)*fb; d=x0*(1-fa)+x1*fa-br
                nx=x1-x0; ny=((g010*(1-fc)+g011*fc)-(g000*(1-fc)+g001*fc))*(1-fa)+((g110*(1-fc)+g111*fc)-(g100*(1-fc)+g101*fc))*fa; nz=((g001-g000)*(1-fb)+(g011-g010)*fb)*(1-fa)+((g101-g100)*(1-fb)+(g111-g110)*fb)*fa; l=np.sqrt(nx*nx+ny*ny+nz*nz)+1e-9; nx/=l;ny/=l;nz/=l
            if d<off:
                p=off-d; X[i,0]+=nx*p;X[i,1]+=ny*p;X[i,2]+=nz*p; tx,ty,tz=X[i,0]-Xp[i,0],X[i,1]-Xp[i,1],X[i,2]-Xp[i,2]; t=tx*nx+ty*ny+tz*nz; tx-=t*nx;ty-=t*ny;tz-=t*nz; X[i,0]-=tx*fr;X[i,1]-=ty*fr;X[i,2]-=tz*fr
            for q in range(nc):
                x,y,z=X[i]; A=Cp0[q]; B=Cp1[q]; ax,ay,az,ra=A[0]*(1-u)+B[0]*u,A[1]*(1-u)+B[1]*u,A[2]*(1-u)+B[2]*u,A[3]; bx,by,bz,rb=A[4]*(1-u)+B[4]*u,A[5]*(1-u)+B[5]*u,A[6]*(1-u)+B[6]*u,A[7]
                ex,ey,ez=bx-ax,by-ay,bz-az; t=((x-ax)*ex+(y-ay)*ey+(z-az)*ez)/(ex*ex+ey*ey+ez*ez+1e-9); t=min(max(t,0.),1.); qx,qy,qz=x-ax-t*ex,y-ay-t*ey,z-az-t*ez; l=np.sqrt(qx*qx+qy*qy+qz*qz)+1e-9; r=ra*(1-t)+rb*t+off
                if l<r:
                    p=(r-l)/l; X[i,0]+=qx*p;X[i,1]+=qy*p;X[i,2]+=qz*p
                    # friction against the moving arm
                    mx=((B[0]-A[0])*(1-t)+(B[4]-A[4])*t)/sub; my=((B[1]-A[1])*(1-t)+(B[5]-A[5])*t)/sub; mz=((B[2]-A[2])*(1-t)+(B[6]-A[6])*t)/sub; tx,ty,tz=X[i,0]-Xp[i,0]-mx,X[i,1]-Xp[i,1]-my,X[i,2]-Xp[i,2]-mz; nx,ny,nz=qx/l,qy/l,qz/l; k=tx*nx+ty*ny+tz*nz; tx-=k*nx;ty-=k*ny;tz-=k*nz; X[i,0]-=tx*fr;X[i,1]-=ty*fr;X[i,2]-=tz*fr
        for i in range(n):
            for k in range(3):
                v=(X[i,k]-Xp[i,k])/dt; V[i,k]=min(max(v,-3000.),3000.)
if __name__=='__main__':
    t0=time.time(); V0,Q,reg,J=pattern(); n=len(V0); B=boundary(Q); print('garment',n,len(Q),'boundary',len(B),'%.1f s'%(time.time()-t0),flush=True)
    # slack: extra length along the sleeves, a touch of ease on the body
    R=V0.copy(); 
    def edges(P): return P
    ed=np.concatenate([Q[:,[0,1]],Q[:,[1,2]],Q[:,[2,3]],Q[:,[3,0]]]); ed=np.unique(np.sort(ed,1),axis=0); dg=np.unique(np.sort(np.concatenate([Q[:,[0,2]],Q[:,[1,3]]]),1),axis=0)
    # bending pairs: vertices two steps apart through a shared vertex, roughly straight
    nbr=[[] for _ in range(n)]
    for a,b in ed: nbr[a].append(b); nbr[b].append(a)
    bd=set()
    for c in range(n):
        q=nbr[c]
        for i in range(len(q)):
            for j in range(i):
                a,b=q[i],q[j]; u,v=V0[a]-V0[c],V0[b]-V0[c]
                if u@v<-.75*np.linalg.norm(u)*np.linalg.norm(v): bd.add((min(a,b),max(a,b)))
    bd=np.array(sorted(bd)); E=np.concatenate([ed,dg,bd]); d=V0[E[:,1]]-V0[E[:,0]]; L=np.linalg.norm(d,axis=1); k=np.ones(len(E))
    for s in(1,-1):
        S,E_,W=J[s]; m=(reg[E[:,0]]==s)&(reg[E[:,1]]==s); mid=(V0[E[:,0]]+V0[E[:,1]])/2; ax=np.where((((mid-E_)@n_(W-E_))>0)[:,None],n_(W-E_),n_(E_-S)); c=np.abs((d*ax).sum(1))/L; k=np.where(m,k*(1+.10*c**2),k)
    k=np.where((reg[E[:,0]]==0)&(reg[E[:,1]]==0),1+.035*(np.abs(d[:,1])/L)**2,k); L0=L*k; al=np.r_[np.full(len(ed),2e-9),np.full(len(dg),4e-8),np.full(len(bd),3.0e-7)]*1.; r=np.random.default_rng(0).permutation(len(E)); E,L0,al=E[r].astype(np.int64),L0[r],al[r]
    # pinned loops: neckline to the collar, cuffs to the wrists, hem still
    bv=np.unique(B); tgt={}; w=np.ones(n)
    kind=np.zeros(n,int)
    for i in bv:
        p=V0[i]
        if p[1]<-630: kind[i]=3
        elif reg[i]!=0: kind[i]=1 if reg[i]>0 else 2
        else: kind[i]=4
    pin=np.where(kind>0)[0]; w[pin]=0; cc=collar_curve(720,-13,8); nk=pin[kind[pin]==4]; ang=np.arctan2(V0[nk,0],V0[nk,2]+100); 
    loc={}
    for s,kk in((1,1),(-1,2)): q=pin[kind[pin]==kk]; S,E_,W=J[s]; u,v,ww=cuff_frame(E_,W,s); z=V0[q]-W; a=np.arctan2(z@v,z@u); loc[s]=(q,a)
    def pins(JJ,fade=1.):
        P=V0.copy(); P[nk]=np.stack([np.interp(ang%(2*np.pi),np.linspace(0,2*np.pi,720,endpoint=False),cc[:,i],period=2*np.pi) for i in range(3)],1)*fade+V0[nk]*(1-fade)
        for s in(1,-1): q,a=loc[s]; S,E_,W=JJ[s]; u,v,ww=cuff_frame(E_,W,s); P[q]=W-ww*34+36*(np.outer(np.cos(a),u)+np.outer(np.sin(a),v))
        return P[pin]
    ff=torso(-2.,5.); cv,cq=mesh(ff,relax=4); kk=(cv[:,1]>-300)&(cv[:,1]<-168); mm=np.cumsum(kk)-1; cq=mm[cq[kk[cq].all(1)]]; np.savez('work/chest.npz',V=cv[kk].astype(np.float32),Q=cq)
    G=torso(0.).F.astype(np.float64); f=torso(0.); lo,h=f.lo,f.h; X=V0.copy(); V=np.zeros_like(X); Xp=X.copy(); sub=14; dt=1/FPS/sub; damp=np.exp(-2.6*dt)
    # pre-roll: canonical pose -> first pose
    pre=44; Cp,Jp=capsules(T0,1.); Pp=pins(Jp,0.)
    for i in range(pre):
        c=1-ch.ease((i+1)/30.); C1,J1=capsules(T0,c); P1=pins(J1,min((i+1)/14.,1.)); _sim(X,V,Xp,w,E,L0,al,pin,Pp,P1,Cp,C1,G,lo,h,sub,dt,5.,0.,0.,.35,damp*.996,9810.); Cp,Pp=C1,P1
    print('draped %.1f s'%(time.time()-t0),np.isfinite(X).all(),flush=True); nf=int((T1-T0)*FPS)+1 if len(sys.argv)<2 else int(sys.argv[1]); O=np.lib.format.open_memmap('work/garment.npy','w+',np.float32,(nf,n,3)); cu=np.zeros((nf,2,3,3),np.float32)
    for i in range(nf):
        t=T0+i/FPS
        if i: C1,J1=capsules(t); P1=pins(J1); _sim(X,V,Xp,w,E,L0,al,pin,Pp,P1,Cp,C1,G,lo,h,sub,dt,5.,ch.breath(t-1/FPS),ch.breath(t),.35,damp,9810.); Cp,Pp=C1,P1
        O[i]=X
        if i%120==0: print('T %.2f'%t,'%.1f s'%(time.time()-t0),'max %.0f'%np.abs(X).max(),flush=True)
    np.savez('work/garment_meta.npz',V0=V0.astype(np.float32),Q=Q.astype(np.int32),reg=reg,kind=kind,T0=T0,fps=FPS,nf=nf,**{f'J{s}':np.array(J[s]) for s in(1,-1)}); print('done %.1f s'%(time.time()-t0))

