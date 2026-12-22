"""Smooth refinement as a fixed table: new points = S @ old points. Built once per topology (needs scipy), applied per frame with numpy only."""
import numpy as np
def _edges(F):
    k=F.shape[1]; a=F.ravel(); b=np.roll(F,-1,1).ravel(); f=np.repeat(np.arange(len(F)),k); e=np.sort(np.c_[a,b],1); u,inv,ct=np.unique(e,axis=0,return_inverse=True,return_counts=True); return u,inv.reshape(-1),ct,f
def _vertex_rules(u,ct,n):
    """per vertex: interior, on a simple open border (two border edges), or held in place"""
    bad=np.zeros(n,bool); bad[u[ct>2].ravel()]=True; b=u[ct==1]; nb=np.bincount(b.ravel(),minlength=n); rim=(nb==2)&~bad; inner=(nb==0)&~bad; return inner,rim,b
def loop(F,n):
    """triangles -> 4 triangles each"""
    import scipy.sparse as sp
    F=np.asarray(F,int); u,inv,ct,f=_edges(F); m=len(u); opp=np.roll(F,-2,1).ravel(); R=[];C=[];W=[]
    def add(r,c,w): R.append(np.asarray(r).ravel()); C.append(np.asarray(c).ravel()); W.append(np.broadcast_to(w,np.shape(r)).ravel().astype(float))
    inn=ct==2; e=np.arange(m); w=np.where(inn,.375,.5); add(n+e,u[:,0],w); add(n+e,u[:,1],w); k=inn[inv]; add(n+inv[k],opp[k],.125)
    inner,rim,b=_vertex_rules(u,ct,n); val=np.bincount(u.ravel(),minlength=n); val1=np.maximum(val,1); be=(.625-(.375+.25*np.cos(2*np.pi/val1))**2)/val1; ii=np.arange(n); add(ii,ii,np.where(inner,1-val*be,np.where(rim,.75,1.0)))
    for x,y in ((0,1),(1,0)):
        k=inner[u[:,x]]; add(u[k,x],u[k,y],be[u[k,x]]); k=rim[b[:,x]]; add(b[k,x],b[k,y],.125)
    S=sp.coo_matrix((np.concatenate(W),(np.concatenate(R),np.concatenate(C))),shape=(n+m,n)).tocsr(); E=n+inv.reshape(-1,3); a,b_,c=F.T; ab,bc,ca=E.T; return S,np.vstack([np.c_[a,ab,ca],np.c_[ab,b_,bc],np.c_[ca,bc,c],np.c_[ab,bc,ca]])
def cc(Q,n):
    """quads -> 4 quads each"""
    import scipy.sparse as sp
    Q=np.asarray(Q,int); u,inv,ct,f=_edges(Q); m=len(u); q=len(Q); I=sp.identity(n,format='csr'); FP=sp.csr_matrix((np.full(4*q,.25),(np.repeat(np.arange(q),4),Q.ravel())),shape=(q,n)); EM=sp.csr_matrix((np.full(2*m,.5),(np.repeat(np.arange(m),2),u.ravel())),shape=(m,n)); inn=(ct==2).astype(float)
    EF=sp.csr_matrix((np.ones(len(inv)),(inv,f)),shape=(m,q)); EP=sp.diags(1-inn/2)@EM+sp.diags(inn/4)@EF@FP; inner,rim,b=_vertex_rules(u,ct,n); val=np.maximum(np.bincount(u.ravel(),minlength=n),1).astype(float); nf=np.maximum(np.bincount(Q.ravel(),minlength=n),1).astype(float)
    VF=sp.diags(1/nf)@sp.csr_matrix((np.ones(4*q),(Q.ravel(),np.repeat(np.arange(q),4))),shape=(n,q))@FP; VE=sp.diags(1/val)@sp.csr_matrix((np.ones(2*m),(u.ravel(),np.repeat(np.arange(m),2))),shape=(n,m))@EM; A=sp.diags(1/val)@VF+sp.diags(2/val)@VE+sp.diags((val-3)/val)@I
    B=sp.diags(np.full(n,.75))@I+sp.csr_matrix((np.full(2*len(b),.125),(np.r_[b[:,0],b[:,1]],np.r_[b[:,1],b[:,0]])),shape=(n,n)); VP=sp.diags(inner.astype(float))@A+sp.diags(rim.astype(float))@B+sp.diags((~inner&~rim).astype(float))@I
    S=sp.vstack([VP,EP,FP]).tocsr(); e=n+inv.reshape(-1,4); fp=n+m+np.arange(q); return S,np.vstack([np.c_[Q[:,i],e[:,i],fp,e[:,i-1]] for i in range(4)])
def table(F,n,levels=1):
    """-> dict(ptr,idx,w,F) ready for np.savez"""
    S=None
    for _ in range(levels): s,F=(loop if F.shape[1]==3 else cc)(F,n); S=s if S is None else (s@S).tocsr(); n=s.shape[0]
    S.sum_duplicates(); u=np.unique(F); m=np.full(S.shape[0],-1); m[u]=np.arange(len(u)); S=S[u]; F=m[F]          # only points that a face uses
    return dict(ptr=S.indptr.astype(np.int64),idx=S.indices.astype(np.int32),w=S.data.astype(np.float32),F=F.astype(np.int32))
def apply(t,V):
    V=np.asarray(V,np.float32); return np.add.reduceat(V[t['idx']]*t['w'][:,None],t['ptr'][:-1],axis=0) if V.ndim==2 else np.add.reduceat(V[t['idx']]*t['w'],t['ptr'][:-1])
if __name__=='__main__':
    # a sphere stays round, sums are one, open borders stay closed curves, all faces keep their direction
    import time
    k=24; u=np.linspace(0,np.pi,k+1)[1:-1]; v=np.linspace(0,2*np.pi,2*k,endpoint=False); P=np.array([[np.sin(a)*np.cos(b),np.sin(a)*np.sin(b),np.cos(a)] for a in u for b in v]); r=2*k; Q=np.array([[i*r+j,(i+1)*r+j,(i+1)*r+(j+1)%r,i*r+(j+1)%r] for i in range(k-2) for j in range(r)])
    for F in (Q,np.vstack([Q[:,[0,1,2]],Q[:,[0,2,3]]])):
        t=table(F,len(P),2); X=apply(t,P); w=np.add.reduceat(t['w'],t['ptr'][:-1]); rad=np.linalg.norm(X,axis=1); G=t['F']; nrm=np.cross(X[G[:,1]]-X[G[:,0]],X[G[:,2]]-X[G[:,0]]); out=(nrm*X[G].mean(1)).sum(1)
        print(F.shape,'->',G.shape,'weights',w.min().round(5),w.max().round(5),'radius',rad.min().round(4),rad.max().round(4),'facing',(out>0).mean()); assert abs(w-1).max()<1e-5 and rad.min()>.97 and (out>0).all() and G.max()==len(X)-1
    print('pass')
