# Rig precompute: control points on the measured curves + biharmonic weights solved on a coarser copy of the head,
# transferred to the full mesh.  Also eyelid coordinates, jaw/neck weights and region masks.
import sys, json, time, numpy as np
sys.path.insert(0,'src'); from sdf import *; import head as H
from scipy.sparse import coo_matrix, diags, eye as speye; from scipy.sparse.linalg import splu; from scipy.spatial import cKDTree
t0=time.time(); G=json.load(open('work/face3d.json')); X={k:np.array(v) for k,v in G['X'].items()}; S={k:np.array(v) for k,v in G['smile'].items()}
def handles():
    N=[];P=[];D=[]   # name, rest position, measured smile offset
    def add(n,p,d=(0,0,0)): N.append(n);P.append(np.array(p,float));D.append(np.array(d,float))
    for c,t in(('lip_top','ut'),('lip_up_in','ui'),('lip_lo_in','li'),('lip_bot','lb')):
        r0,r1=X['l_'+c].copy(),(X['l_'+c]+S['l_'+c]).copy()
        def rs(q):  # corner -> midline (x=0), sampled by normalised arc length
            q=q.copy(); v=q[-1]-q[-2]; q[-1]=q[-1]-v*(q[-1,0]/v[0]) if abs(v[0])>.2 else q[-1]*[0,1,1]; q=H.spl(q,200); a=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; a/=a[-1]; u=np.linspace(0,1,6); return np.stack([np.interp(u,a,q[:,k]) for k in range(3)],1)
        p=rs(r0); d=rs(r1)-p; d[:,2]=np.clip(d[:,2],-4.2,1.); 
        d[1:,1]=np.array(dict(ut=[-60.6,-58.0,-56.0,-54.9,-55.6],ui=[-62.7,-62.3,-62.2,-62.6,-63.0],li=[-66.2,-69.8,-72.6,-74.3,-75.0],lb=[-68.8,-75.0,-80.0,-83.2,-84.4])[t])-p[1:,1]
        for i in range(1,5):
            for s in(1,-1): add(f'{t}{i}{"LR"[s<0]}',p[i]*[s,1,1],d[i]*[s,1,1])
        q=p[5].copy(); q[0]=0; e=d[5].copy(); e[0]=0; add(t+'0',q,e)
    for s in(1,-1):
        k='LR'[s<0]; m=np.array([s,1,1]); a=lambda n,p,d=(0,0,0): add(n+k,np.array(p,float)*m,np.array(d,float)*m)
        sc=S['p_mouth'][0].copy(); sc[1]=-63.4-X['p_mouth'][0][1]; a('corner',X['p_mouth'][0],sc)
        a('alar',X['p_alar'][0],S['p_alar'][0]*[1,.5,.35]); a('alartop',X['p_alar_top'][0],S['p_alar_top'][0]*[1,.5,.3]); a('alarbase',X['p_alar_base'][0]+[1.5,-1,0],S['p_alar_base'][0]*[.5,1,.5])
        bt,bb=X['c_brow_top'],X['c_brow_bot']; st,sb=S['c_brow_top'],S['c_brow_bot']
        for j,i in enumerate((0,2,4,6)): a(f'brow{j}',(bt[i]+bb[i])/2,(st[i]+sb[i])/2)
        a('fore1',(16,46,26)); a('fore2',(42,44,8))
        a('crease1',X['c_crease'][2]+[0,3,2],S['c_crease'][2]*.6); a('crease2',X['c_crease'][5]+[1,3,1],S['c_crease'][5]*.6)
        a('bag0',X['c_bag'][0],S['c_bag'][0]); a('bag2',X['c_bag'][2]+[0,-1,0],S['c_bag'][2]+[0,1.0,.6]); a('bag4',X['c_bag'][4]+[2,-1,0],S['c_bag'][4]+[.6,.6,.4])
        a('temple',(62,2,-22),(.6,.6,0))
        a('cheek1',(37,-29,10),(1.6,4.2,2.6)); a('cheek2',(52,-32,0),(2.6,3.4,2.4)); a('zyg',(64,-20,-18),(1.0,1.2,.6))
        a('naso1',(30.5,-46,10),(3.4,4.2,1.2)); a('naso2',(36,-59,5),(5.6,4.4,1.0)); a('bucc',(52,-58,-8),(3.0,1.8,1.2)); a('jowl',(45,-78,-8),(2.6,2.2,-.4))
        a('chins',(17,-100,8),(1.0,1.0,-.8)); a('jawm',(43,-90,-26),(.8,.6,0)); a('gon',(61,-62,-62),(.4,0,0)); a('under',(24,-108,-34)); a('mouthfl',(14,-84,-14)); a('mouthrf',(14,-56,-12))
    add('tip',(0,-36,35),(0,.6,-.4)); add('nasion',(0,2,21)); add('subn',(0,-48.4,22),(0,2.0,-1.2)); add('glab',(0,23,29.5)); add('fore0',(0,48,28)); add('sulc',(0,-90,11),(0,1.6,-1.4)); add('pog',(0,-103,13),(0,1.2,-1.0)); add('ment',(0,-116,2),(0,.8,-.6)); add('under0',(0,-112,-32)); add('phil',(0,-55.6,24),(0,3.4,-1.6)); add('rhin',(0,-16,26)); add('mouthfl0',(0,-88,-8)); add('mouthrf0',(0,-55,-8)); add('throat',(0,-140,-34))
    return N,np.array(P),np.array(D)
def lap(n,Q):
    e=np.concatenate([Q[:,[0,1]],Q[:,[1,2]],Q[:,[2,3]],Q[:,[3,0]]]); A=coo_matrix((np.ones(len(e)*2),(np.r_[e[:,0],e[:,1]],np.r_[e[:,1],e[:,0]])),shape=(n,n)).tocsr(); A.data[:]=1; d=np.asarray(A.sum(1)).ravel(); return speye(n)-diags(1/np.maximum(d,1))@A
if __name__=='__main__':
    hf=float(sys.argv[1]) if len(sys.argv)>1 else .7
    from concurrent.futures import ThreadPoolExecutor
    f=H.build(hf).mirror(); V,Q=mesh(f,relax=6); print('full',len(V),'%.1f'%(time.time()-t0)); fp=H.build(1.3,gapk=2.2).mirror(); Vp,Qp=mesh(fp,relax=4); print('proxy',len(Vp),'%.1f'%(time.time()-t0))
    N,P,D=handles(); Np=vnormals(Vp,Qp); kd=cKDTree(Vp)
    # pick handle vertices; lips must land on their own side of the slit
    idx=[]; ls=H.spl((X['l_lip_up_in']+X['l_lip_lo_in'])/2,41); ly=lambda x: np.interp(np.abs(x),ls[::-1,0],ls[::-1,1])+.15
    for n,p in zip(N,P):
        d,i=kd.query(p,k=90); c=Vp[i]; w=d.copy(); nn=Np[i]
        if n[:2]in('ut','ui'): w+=np.where(c[:,1]<ly(c[:,0])+.1,40,0)+np.where(nn[:,2]<-.1,20,0)+np.where(nn[:,1]>.6,20,0)*(n[:2]=='ui')
        elif n[:2]in('li','lb'): w+=np.where(c[:,1]>ly(c[:,0])-.1,40,0)+np.where(nn[:,2]<-.1,20,0)+np.where(nn[:,1]<-.6,20,0)*(n[:2]=='li')
        elif not n.startswith('mouth'): w+=np.where(nn[:,2]<-.35,20,0)*(p[2]>-20)
        idx.append(i[np.argmin(w)])
    idx=np.array(idx); assert len(set(idx))==len(idx),[(N[i],N[j]) for i in range(len(idx)) for j in range(i) if idx[i]==idx[j]]
    print('handle snap distance max %.1f mm'%np.linalg.norm(Vp[idx]-P,axis=1).max(),[ (N[i],round(float(np.linalg.norm(Vp[idx[i]]-P[i])),1)) for i in np.argsort(-np.linalg.norm(Vp[idx]-P,axis=1))[:6]])
    fixed=(Vp[:,1]>66)|((Vp[:,2]<-74)&(Vp[:,1]>-58))|(Vp[:,2]<-98)|(Vp[:,1]<-172)|((np.abs(Vp[:,0])>69)&(Vp[:,2]<-68)&(Vp[:,1]>-55))
    L=lap(len(Vp),Qp).tocsc(); B=(L.T@L).tocsc(); known=fixed.copy(); known[idx]=True; fr=np.where(~known)[0]; lu=splu(B[fr][:,fr],permc_spec='MMD_AT_PLUS_A',options=dict(SymmetricMode=True)); print('factor %.1f'%(time.time()-t0))
    Bk=B[fr][:,idx].toarray(); Wp=np.zeros((len(Vp),len(idx))); chunks=np.array_split(np.arange(len(idx)),12)
    with ThreadPoolExecutor(12) as ex: res=list(ex.map(lambda c: lu.solve(-Bk[:,c]),chunks))
    Wp[fr]=np.concatenate(res,1); Wp[idx,np.arange(len(idx))]=1; print('weights',np.abs(Wp).max().round(2),'%.1f'%(time.time()-t0))
    # transfer to the full mesh: inverse-distance over neighbours that face the same way
    Nf=vnormals(V,Q); d,i=kd.query(V,k=16); same=np.einsum('nkj,nj->nk',Np[i],Nf); w=1/(d**2+.05)*np.clip(same+.15,0.001,1)**3
    lipz=lambda P_: (np.abs(P_[...,0])<27.5)&(np.abs(P_[...,1]-ly(P_[...,0]))<11)&(P_[...,2]>-6); a=lipz(V)[:,None]&lipz(Vp[i]); opp=np.sign(V[:,1]-ly(V[:,0]))[:,None]!=np.sign(Vp[i][...,1]-ly(Vp[i][...,0])); w*=np.where(a&opp,1e-5,1.); w/=w.sum(1,keepdims=True)
    W=np.zeros((len(V),len(idx)),np.float32)
    for c in np.array_split(np.arange(len(V)),40): W[c]=np.einsum('nk,nkh->nh',w[c],Wp[i[c]])
    A=adj(len(V),Q)
    for _ in range(4): W=(.35*W+.65*(A@W)).astype(np.float32)
    np.savez('work/rig.npz',V=V.astype(np.float32),Q=Q.astype(np.int32),W=W,names=np.array(N),rest=Vp[idx],smile=D,Nrm=Nf.astype(np.float32)); print('done %.1f s'%(time.time()-t0))
