# Lay the knit out like real panels (front, back, two sleeves): least-squares isometric coordinates per panel, stored per face corner
import sys, numpy as np; sys.path.insert(0,'src'); from scipy.sparse import coo_matrix, diags; from scipy.sparse.linalg import splu; from sdf import vnormals; from garment_geo import n_
m=np.load('work/garment_meta.npz'); V=m['V0'].astype(float); Q=m['Q']; reg=m['reg']; J={s:m[f'J{s}'] for s in(1,-1)}; N=vnormals(V,Q.astype(np.int64)); C=V[Q].mean(1); FN=N[Q].mean(1)
fr=np.where((reg[Q]==reg[Q[:,:1]]).all(1),reg[Q[:,0]],0); mixed=(reg[Q]!=reg[Q[:,:1]]).any(1)
seam=-104-22*np.clip((C[:,1]+330)/150,0,1); panel=np.where(fr!=0,np.where(fr>0,2,3),np.where(C[:,2]>seam,0,1)); OUT=np.zeros((len(Q),4,2))
def solve(F,du,dv,anchor):
    idx=np.unique(F); mp=-np.ones(len(V),int); mp[idx]=np.arange(len(idx)); f=mp[F]; I=[];Jx=[];S=[];b=[];r=0
    a=np.concatenate([F[:,0],F[:,1],F[:,2],F[:,3]]); c=np.concatenate([F[:,1],F[:,2],F[:,3],F[:,0]]); d=V[c]-V[a]; eu=(du[a]+du[c])/2; ev=(dv[a]+dv[c])/2; tu=(d*eu).sum(1); tv=(d*ev).sum(1); n=len(a); A=coo_matrix((np.r_[-np.ones(n),np.ones(n)],(np.r_[np.arange(n),np.arange(n)],np.r_[mp[a],mp[c]])),shape=(n,len(idx))).tocsc(); M=(A.T@A+1e-9*diags(np.ones(len(idx)))).tocsc(); lu=splu(M); return idx,lu.solve(A.T@tu),lu.solve(A.T@tv)
for p in range(4):
    f=panel==p; F=Q[f]
    if p<2: ex=np.tile([1.,0,0] if p==0 else [-1.,0,0],(len(V),1))
    else:
        s=1 if p==2 else -1; S,E,W=J[s]; u,w=n_(E-S),n_(W-E); k=np.clip(((V-E)@n_(u+w))/60+.5,0,1)[:,None]; ax=u*(1-k)+w*k; ex=np.cross(ax,N)
    eu=ex-(ex*N).sum(1,keepdims=True)*N; eu/=np.linalg.norm(eu,axis=1,keepdims=True)+1e-9; ev=np.cross(N,eu)
    if p>=2:
        # cut the sleeve along its underside: duplicate the vertices there by working on an unwrapped copy
        ang=np.arctan2(((V-E)*np.cross(n_(np.cross(u,w)),u)).sum(1),((V-E)*n_(np.cross(u,w))).sum(1)); a=ang[F]; big=(a.max(1)-a.min(1))>np.pi; F2=F.copy(); V0=V; ext=np.unique(F[big][a[big]<0]); mp={x:len(V)+i for i,x in enumerate(ext)}; F2[big]=np.where(a[big]<0,np.vectorize(lambda x: mp.get(x,x))(F[big]),F[big]); V=np.concatenate([V,V[ext]]); eu=np.concatenate([eu,eu[ext]]); ev=np.concatenate([ev,ev[ext]]); idx,U,W_=solve(F2,eu,ev,None); T=np.zeros((len(V),2)); T[idx]=np.stack([U,W_],1); OUT[f]=T[F2]; V=V0
    else: idx,U,W_=solve(F,eu,ev,None); T=np.zeros((len(V),2)); T[idx]=np.stack([U,W_],1); OUT[f]=T[F]
e=np.linalg.norm(OUT[:,1]-OUT[:,0],axis=1)/np.linalg.norm(V[Q[:,1]]-V[Q[:,0]],axis=1); print('stretch pct',np.percentile(e,[2,25,50,75,98]).round(2),'panels',np.bincount(panel)); np.save('work/knit_uv.npy',OUT.reshape(-1,2).astype(np.float32))
