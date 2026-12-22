"""Contact solver: nudges pose channels until the two bodies touch at the right distances."""
import numpy as np, numba as nb, rig as K
from scipy.optimize import least_squares
@nb.njit(fastmath=True,cache=True)
def _segd(a0,a1,ra0,ra1,b0,b1,rb0,rb1,k):
    best=1e9
    for i in range(k):
        t=i/(k-1); px=a0[0]+(a1[0]-a0[0])*t; py=a0[1]+(a1[1]-a0[1])*t; pz=a0[2]+(a1[2]-a0[2])*t; r=ra0+(ra1-ra0)*t
        bx=b1[0]-b0[0]; by=b1[1]-b0[1]; bz=b1[2]-b0[2]; bb=bx*bx+by*by+bz*bz+1e-9
        h=((px-b0[0])*bx+(py-b0[1])*by+(pz-b0[2])*bz)/bb; h=min(1.0,max(0.0,h))
        dx=px-b0[0]-bx*h; dy=py-b0[1]-by*h; dz=pz-b0[2]-bz*h
        d=np.sqrt(dx*dx+dy*dy+dz*dz)-r-(rb0+(rb1-rb0)*h)
        if d<best: best=d
    return best
@nb.njit(fastmath=True,cache=True)
def pairs(A,ra,B,rb,C,rc,D,rd,k=14):
    M=np.empty((A.shape[0],C.shape[0]))
    for i in range(A.shape[0]):
        for j in range(C.shape[0]): M[i,j]=_segd(A[i],B[i],ra[i],rb[i],C[j],D[j],rc[j],rd[j],k)
    return M
@nb.njit(fastmath=True,cache=True)
def armsign(A,ra,B,rb,C,rc,D,rd,ga,gc,M,k=14):
    """arms of the first body lie over the arms of the second: being underneath counts as passing through"""
    for i in range(A.shape[0]):
        if ga[i]!=1 and ga[i]!=2: continue
        for j in range(C.shape[0]):
            if gc[j]!=1 and gc[j]!=2: continue
            best=1e9; bz=0.0; br=0.0
            for q in range(k):
                t=q/(k-1); px=A[i,0]+(B[i,0]-A[i,0])*t; py=A[i,1]+(B[i,1]-A[i,1])*t; pz=A[i,2]+(B[i,2]-A[i,2])*t; r=ra[i]+(rb[i]-ra[i])*t
                ex=D[j,0]-C[j,0]; ey=D[j,1]-C[j,1]; ez=D[j,2]-C[j,2]; h=((px-C[j,0])*ex+(py-C[j,1])*ey+(pz-C[j,2])*ez)/(ex*ex+ey*ey+ez*ez+1e-9); h=min(1.0,max(0.0,h))
                dx=px-C[j,0]-ex*h; dy=py-C[j,1]-ey*h; dz=pz-C[j,2]-ez*h; d=np.sqrt(dx*dx+dy*dy+dz*dz)
                if d<best: best=d; bz=dz; br=r+rc[j]+(rd[j]-rc[j])*h
            if bz<0 and best<14.0: M[i,j]=-best*min(1.0,-bz/(0.35*best+1e-9))-br if -bz>0.2*best else M[i,j]
    return M
# wanted clearance between bare bodies, by (PAPA group, NORA group): coat layers live in the gap
#      torso 0, Larm 1, Rarm 2, hand 3, Lleg 4, Rleg 5, head 6, neck 7
T=np.full((8,8),2.0)
T[0,0]=1.5; T[1,0]=T[2,0]=1.9; T[0,1]=T[0,2]=1.9; T[1:3,1:3]=2.0; T[3,:]=1.0; T[:,3]=1.0; T[3,6]=0.5; T[6,6]=0.35; T[0,6]=0.35; T[6,0]=0.35; T[7,6]=0.2; T[6,7]=0.2; T[7,7]=1; T[4:6,4:6]=2.2
T[1:3,6]=1.1; T[6,1:3]=1.1; T[7,1:3]=1.6; T[1:3,7]=1.6
def flat(c,keys): return np.concatenate([np.atleast_1d(np.asarray(_get(c,k),float)) for k in keys])
def _get(c,k):
    for q in k.split('.'): c=c[q]
    return c
def put(c,keys,x):
    import copy
    c=copy.deepcopy(c); i=0
    for k in keys:
        q=k.split('.'); d=c
        for z in q[:-1]: d=d[z]
        v=np.atleast_1d(np.asarray(d[q[-1]],float)); d[q[-1]]=tuple(x[i:i+len(v)]) if len(v)>1 else float(x[i]); i+=len(v)
    return c
KP=['root','sp','nk','hd','clL','clR','hL.p','hL.pole','hR.p','hR.pole']; KN=KP
W=dict(root=1.2,sp=1.0,nk=1.0,hd=1.0,clL=1.0,clR=1.0)
SC={'root':(1.6,1.6,1.0),'sp':(5,5,5),'nk':(7,7,7),'hd':(7,7,7),'clL':(5,5),'clR':(5,5),'hL.p':(2.5,3.0,2.5),'hR.p':(2.5,3.0,2.5),'hL.pole':(.35,.35,.35),'hR.pole':(.35,.35,.35)}
def settle(f,n,reg=0.10,press=None,it=25,freeze=()):
    """press: list of (who, side) whose hand should rest on the partner: clearance pulled to target from both sides"""
    kp=[k for k in KP if ('P.'+k) not in freeze]; kn=[k for k in KN if ('N.'+k) not in freeze]
    x0=np.r_[flat(f,kp),flat(n,kn)]; m=len(flat(f,kp)); sc=np.r_[np.concatenate([np.array(SC[k],float) for k in kp]),np.concatenate([np.array(SC[k],float) for k in kn])]
    PP,PN=K.Pose(K.PAPA),K.Pose(K.NORA); full=press is None or len(press)>0; press=[('P','L'),('P','R'),('N','L'),('N','R')] if press is None else press
    gp=np.array([c[6] for c in K.PAPA.caps]); gn=np.array([c[6] for c in K.NORA.caps]); Tm=T[gp][:,gn].copy()
    bust=[j for j,c in enumerate(K.NORA.caps) if c[2]==K.NORA.bust and c[6]==0]; Tm[:,bust]-=2.6
    hidx={('P','L'):[i for i,c in enumerate(K.PAPA.caps) if c[6]==3 and c[0]==K.JI['haL']],('P','R'):[i for i,c in enumerate(K.PAPA.caps) if c[6]==3 and c[0]==K.JI['haR']],
          ('N','L'):[i for i,c in enumerate(K.NORA.caps) if c[6]==3 and c[0]==K.JI['haL']],('N','R'):[i for i,c in enumerate(K.NORA.caps) if c[6]==3 and c[0]==K.JI['haR']]}
    torsoN=np.isin(gn,(0,6,7)); torsoP=np.isin(gp,(0,)); chP=np.where(gp==0)[0]; chN=np.where(gn==0)[0]
    def ev(x):
        ff=put(f,kp,x0[:m]+x[:m]*sc[:m]); nn=put(n,kn,x0[m:]+x[m:]*sc[m:]); R1,P1=PP.solve(ff); R2,P2=PN.solve(nn); a=K.PAPA.capsules(R1,P1); b=K.NORA.capsules(R2,P2)
        return ff,nn,pairs(a[0],a[1],a[2],a[3],b[0],b[1],b[2],b[3])
    def res(x):
        _,_,M=ev(x); r=np.maximum(Tm-M,0).ravel()*1.0; e=[]
        for w,s_ in press:
            d=M[hidx[(w,s_)]][:,torsoN].min() if w=='P' else M[:,hidx[(w,s_)]][torsoP].min(); e.append(0.8*(d-1.0))
        if full: e.append(0.6*max(M[np.ix_(chP,chN)].min()-1.5,0)); hd=M[np.ix_(gp==0,gn==6)].min(); e.append(0.7*max(hd-0.4,0)); hd=M[np.ix_(gp==6,gn==0)].min(); e.append(0.7*max(hd-0.4,0))
        return np.r_[r,e,reg*x]
    memo={}
    def capP(x):
        k=('P',x[:m].tobytes())
        if k not in memo: R1,P1=PP.solve(put(f,kp,x0[:m]+x[:m]*sc[:m])); memo[k]=K.PAPA.capsules(R1,P1)
        return memo[k]
    def capN(x):
        k=('N',x[m:].tobytes())
        if k not in memo: R2,P2=PN.solve(put(n,kn,x0[m:]+x[m:]*sc[m:])); memo[k]=K.NORA.capsules(R2,P2)
        return memo[k]
    def core(x):
        a=capP(x); b=capN(x); return armsign(a[0],a[1],a[2],a[3],b[0],b[1],b[2],b[3],gp,gn,pairs(a[0],a[1],a[2],a[3],b[0],b[1],b[2],b[3]))
    def res2(x):
        M=core(x); e=[]
        for w,s_ in press:
            d=M[hidx[(w,s_)]][:,torsoN].min() if w=='P' else M[:,hidx[(w,s_)]][torsoP].min(); e.append(0.8*(d-1.0))
        if full: e.append(0.6*max(M[np.ix_(chP,chN)].min()-1.5,0)); hd=M[np.ix_(gp==0,gn==6)].min(); e.append(0.7*max(hd-0.4,0)); hd=M[np.ix_(gp==6,gn==0)].min(); e.append(0.7*max(hd-0.4,0))
        return np.r_[np.maximum(Tm-M,0).ravel(),e,reg*x]
    x=np.zeros(len(x0)); r=res2(x); lam=1e-3; c=r@r
    for _ in range(it):
        memo.clear(); r=res2(x); J_=np.empty((len(r),len(x)))
        for i in range(len(x)): d=np.zeros(len(x)); d[i]=4e-3; J_[:,i]=(res2(x+d)-r)/4e-3
        G=J_.T@J_; g=J_.T@r; ok=False
        for _k in range(5):
            st=-np.linalg.solve(G+lam*np.diag(np.diag(G)+1e-6),g); xn=x+np.clip(st,-0.8,0.8); rn=res2(xn); cn=rn@rn
            if cn<c: ok=True; break
            lam*=6
        if not ok: break
        done=(c-cn)<1e-3*c; x=xn; c=cn; lam=max(lam*0.3,1e-6)
        if done: break
    ff=put(f,kp,x0[:m]+x[:m]*sc[:m]); nn=put(n,kn,x0[m:]+x[m:]*sc[m:]); return ff,nn,core(x),Tm
def summary(M,Tm):
    gp=[c[6] for c in K.PAPA.caps]; gn=[c[6] for c in K.NORA.caps]; nm=['torso','Larm','Rarm','hand','Lleg','Rleg','head','neck']; o={}
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            k=(gp[i],gn[j]); o[k]=min(o.get(k,99),M[i,j])
    return {f'{nm[a]}|{nm[b]}':round(float(v),1) for (a,b),v in sorted(o.items()) if v<3}
