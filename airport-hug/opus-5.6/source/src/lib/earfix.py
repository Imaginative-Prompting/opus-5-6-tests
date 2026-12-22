"""Whole ears. The first sculpt left the lower half of the ear open between rim and back, on a grid too coarse for it. Here each ear is sculpted again in one piece at a third of that grid size,
blended into the head and just large enough to hide the old one. The new skin follows the movement of the old skin around it, so nothing has to be baked again.
python3 src/lib/earfix.py [-n] -> ear_* arrays in work/static_WHO.npz (-n: only the picture work/t_ear.png). apply() is used by everything that shows a head."""
import numpy as np
def apply(z,P,R,p):
    """P (n,3) baked head skin, R/p the head's pose -> skin with whole ears"""
    if 'ear_v' not in z: return P
    R=np.asarray(R,np.float32); p=np.asarray(p,np.float32); P=np.array(P,np.float32); n=len(P)
    if 'rx_i' in z: P[z['rx_i']]=soften(z,P,R,p)
    b=z['ear_nn']; m=((P[b]-p)@R-z['rest'][:n][b]).mean(1)          # how the skin there has moved within the head
    O=[(z['ear_v']+m)@R.T+p]
    if 'nose_v' in z: b=z['nose_nn']; m=(((P[b]-p)@R-z['rest'][:n][b])*z['nose_w'][...,None]).sum(1); O.append((z['nose_v']+m)@R.T+p)
    P[z['ear_vi']]+=z['ear_d']@R.T
    if 'lift_i' in z: P[z['lift_i']]+=z['lift_d']@R.T
    return np.vstack([P]+O)
def soften(z,P,R,p,it=40):
    """the lids' movement is spread round the corners of the eyes (src/eyes_soft.py)"""
    i,e,w=z['rx_i'],z['rx_e'],z['rx_w'][:,None]; X=z['rest'][i].astype(np.float64); D=(P[i]-p).astype(np.float64)@R-X; c=np.bincount(e[:,0],minlength=len(i)).clip(1)[:,None]; g=np.where(w>0,.6*w,0)
    for _ in range(it): D+=g*(np.stack([np.bincount(e[:,0],D[e[:,1],k],minlength=len(i)) for k in (0,1,2)],1)/c-D)
    return ((X+D)@R.T+p).astype(np.float32)
def ear2(p,C):
    import sdf as S, torch, math
    e=C['ear_pos']; s=C['ear']; ang=math.radians(12); fl=math.radians(24)
    x,y,z=(torch.abs(p[0])-e[0])/s,(p[1]-e[1])/s,(p[2]-e[2])/s
    y1=y*math.cos(ang)-z*math.sin(ang); z1=y*math.sin(ang)+z*math.cos(ang); u=y1*math.cos(fl)+x*math.sin(fl); w=-y1*math.sin(fl)+x*math.cos(fl); q=(u,w,z1); E=S.ellipsoid; sm=S.smin
    helix=[(-0.35,0.15,0.35,0.17),(-0.45,0.25,1.1,0.19),(-0.15,0.35,2.2,0.20),(0.75,0.40,2.95,0.215),(1.72,0.42,2.55,0.215),(2.12,0.40,1.4,0.20),(1.98,0.32,0.1,0.185),(1.45,0.20,-1.15,0.175),(0.80,0.08,-2.05,0.20)]
    back=sm(E(q,(0.80,-0.10,0.55),(1.42,0.30,2.4),S.rot(-14,0,0)),S.tube(q,[(1.62,0.06,1.20,0.20),(1.50,0.02,0.25,0.25),(1.20,-0.05,-0.65,0.27),(0.80,-0.10,-1.40,0.27),(0.42,-0.12,-1.95,0.26)],7),0.35)
    floor=S.tube(q,[(1.72,0.22,1.60,0.14),(1.66,0.16,0.70,0.19),(1.42,0.10,-0.25,0.21),(1.05,0.04,-1.05,0.22),(0.68,0.00,-1.70,0.23)],7)
    d=sm(sm(back,floor,0.25),S.tube(q,helix,7),0.20)
    anti=[(0.35,0.10,1.95,0.10),(0.85,0.20,1.75,0.15),(1.22,0.27,1.05,0.18),(1.20,0.26,0.1,0.185),(0.78,0.19,-0.72,0.18),(0.30,0.14,-1.02,0.17)]
    d=sm(d,S.tube(q,anti,6),0.20)
    d=S.smax(d,-E(q,(0.30,0.46,-0.25),(0.62,0.52,0.72)),0.20); d=S.smax(d,-E(q,(0.50,0.44,1.00),(0.42,0.32,0.50)),0.2)
    d=sm(d,E(q,(0.44,0.03,-1.98),(0.60,0.27,0.70)),0.28)
    d=sm(d,E(q,(-0.44,0.12,-0.50),(0.26,0.26,0.46)),0.34)
    return d*s
def nose(who,h=0.05):
    """PAPA's nose had no side walls: seen in profile the bridge was a free arch. A body behind the bridge, blended into nose, cheek and wing"""
    import sdf as S, head as H, view as Vw
    from scipy.spatial import cKDTree
    C=getattr(H,who); z=np.load(f'work/{who}_mesh.npz'); V=z['V'].astype(float); Q=z['Q']; C0=dict(C); C0['ear']=0
    body=lambda p:S.smin(S.tube(p,[(0,-2.10,-0.55,0.42),(0,-2.85,-1.45,0.84),(0,-3.30,-2.75,1.03)],7),S.tube(p,[(0,-1.45,-1.15,0.55),(0,-1.75,-1.95,1.18),(0,-2.25,-3.10,1.52)],7),0.6); f=lambda p:S.smin(H.head_sdf(p,C0),body(p),0.62)
    import torch
    with torch.no_grad():
        r=S.mesh(lambda p:f(p)+0.012,np.array([-3.0,-5.6,-5.0]),np.array([3.0,0.6,1.2]),h); X,F=np.asarray(r[0],float),np.asarray(r[1]); val=lambda g,X:g([S.T(X[:,i]) for i in range(3)]).cpu().numpy(); a=val(lambda p:H.head_sdf(p,C0),X); b=val(body,X); chk=V[(np.abs(V[:,0])<2.4)&(V[:,1]<-1.2)&(V[:,2]<0)&(V[:,2]>-4.5)]; print(who,'face mesh against its formula, cm',np.abs(val(lambda p:H.head_sdf(p,C0),chk)).mean().round(4))
    k=(a>-0.030)&(b<1.0)&(X[:,1]<0.2); F=F[k[F].all(1)]
    # only the connected piece round the nose
    import scipy.sparse as sp; from scipy.sparse.csgraph import connected_components as cc
    n=len(X); E=np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]]); lab=cc(sp.coo_matrix((np.ones(len(E)),(E[:,0],E[:,1])),(n,n)),directed=False)[1]; big=np.unique(lab[F[:,0]],return_counts=True); keep=set(big[0][big[1]>400]); F=F[np.isin(lab[F[:,0]],list(keep))]
    use=np.unique(F); mp=-np.ones(n,int); mp[use]=np.arange(len(use)); X=X[use]; F=mp[F]; d,j=cKDTree(V).query(X,k=24); s=d[:,:1]+0.35; w=np.exp(-(d/s)**2); w/=w.sum(1,keepdims=True); print(who,'nose points',len(X),'raised over the old skin up to cm',a[use].max().round(2)); return X,F,j,w
def make(who,h=0.055):
    import sdf as S, head as H, view as Vw, torch, scipy.sparse as sp
    from scipy.spatial import cKDTree
    C=getattr(H,who); z=np.load(f'work/{who}_mesh.npz'); V=z['V'].astype(float); Q=z['Q']; e=np.array(C['ear_pos']); s=C['ear']; C0=dict(C); C0['ear']=0
    val=lambda f,X:np.concatenate([f([S.T(x[:,i]) for i in range(3)]).cpu().numpy() for x in np.array_split(np.asarray(X),max(1,len(X)//200000))])
    skin=lambda p:H.head_sdf(p,C0); f=lambda p:S.smin(skin(p),S.smin(ear2(p,C),H.ear_sdf(p,C),0.05),0.35)          # the old ear stays inside, so the skin around the lobe is the same
    with torch.no_grad():
        # the old skin stays whole; the small crumple behind the lobe is smoothed (the lobe itself disappears inside the new one)
        ang=np.radians(12); fl=np.radians(24); u_,w_,z_=0.30,-0.55,-1.95; y1,xx=u_*np.cos(fl)-w_*np.sin(fl),u_*np.sin(fl)+w_*np.cos(fl); jc=e+s*np.array([xx,y1*np.cos(ang)+z_*np.sin(ang),-y1*np.sin(ang)+z_*np.cos(ang)])
        ds=np.linalg.norm(V*[np.sign(1),1,1]-jc,axis=1); ds=np.minimum(ds,np.linalg.norm(V*[-1,1,1]-jc,axis=1)); w=np.clip((1.25*s-ds)/(0.5*s),0,1); vi=np.where(w>0)[0]
        E=np.vstack([Q[:,[0,1]],Q[:,[1,2]],Q[:,[2,3]],Q[:,[3,0]]]); E=np.unique(np.sort(E,1),axis=0); E=E[(w[E]>0).any(1)]; n=len(V); A=sp.coo_matrix((np.ones(2*len(E)),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),(n,n)).tocsr(); dg=np.maximum(np.asarray(A.sum(1)).ravel(),1); Y=V.copy()
        for it in range(22): Y=Y+0.6*w[:,None]*((A@Y)/dg[:,None]-Y)
        lo=e-np.array([1.9,2.4,3.6])*s; hi=e+np.array([2.4,3.3,3.8])*s; r=S.mesh(lambda p:f(p)-0.022,lo,hi,h); X,F=np.asarray(r[0],float),np.asarray(r[1])
        a=np.minimum(val(lambda p:ear2(p,C),X),val(lambda p:H.ear_sdf(p,C),X)); T_=Vw.tris(Q); N=Vw.vnormals(Y,T_); t=cKDTree(Y)
        def plane(X):
            dd,j=t.query(X,k=4); wt=1/(dd+0.02); wt/=wt.sum(1,keepdims=True); off=(((X[:,None]-Y[j])*N[j]).sum(2)*wt).sum(1); nr=(N[j]*wt[...,None]).sum(1); return off,nr/(np.linalg.norm(nr,axis=1,keepdims=True)+1e-9)
        # towards its edge the new piece sinks under the old skin in a smooth line
        off,nr=plane(X); r_=np.clip((a-0.10)/0.16,0,1); aim=0.006-0.040*np.clip((a-0.24)/0.16,0,1); X=X-nr*((off-aim)*r_*(np.abs(off)<0.12))[:,None]; off,_=plane(X)
        k=(a<0.40)&((a<0.20)|(off<0.05)); F=F[k[F].all(1)]; use=np.unique(F); mp=-np.ones(len(X),int); mp[use]=np.arange(len(use)); X=X[use]; F=mp[F]
    FV=np.vstack([X,X*[-1,1,1]]); FQ=np.vstack([F,F[:,::-1]+len(X)]); nn=cKDTree(V).query(FV,k=4)[1]; print(who,'new ear points',len(FV),'smoothed',len(vi),'largest shift',np.abs(Y-V).max().round(3)); return V,Q,FV,FQ,nn,Y,vi
if __name__=='__main__':
    import sys,os; sys.path.insert(0,'src/lib')
    import view as Vw
    from scipy.spatial import cKDTree
    o=[]; test='-n' in sys.argv; S_=(.80,.62,.52)
    for who in ([x for x in sys.argv[1:] if x in ('NORA','PAPA')] or ['NORA','PAPA']):
        V,Q2,FV,FQ,nn,Y,vi=make(who); n=len(V)
        if not test:
            fn=f'work/static_{who}.npz'; z=dict(np.load(fn)); z['ear_vi']=vi.astype(np.int32); z['ear_d']=((Y-V)[vi]*.01).astype(np.float32)
            for k in ('rest','col','wet'): z[k]=z[k][:n]
            assert len(z['rest'])==n; j=nn[:,0]; z['rest']=np.vstack([z['rest'],FV*.01]).astype(np.float32); z['col']=np.concatenate([z['col'],z['col'][j]]); z['wet']=np.concatenate([z['wet'],z['wet'][j]]); z['Q']=np.vstack([Q2,FQ+n]).astype(z['Q'].dtype); z['ear_v']=(FV*.01).astype(np.float32); z['ear_nn']=nn.astype(np.int32); np.savez(fn+'.tmp.npz',**z); os.replace(fn+'.tmp.npz',fn); print('  saved',fn)
        if who=='PAPA':
            X,F,j,w=nose(who)
            if not test:
                m=len(z['rest']); z['rest']=np.vstack([z['rest'],X*.01]).astype(np.float32); z['col']=np.concatenate([z['col'],z['col'][j[:,0]]]); z['wet']=np.concatenate([z['wet'],z['wet'][j[:,0]]]); z['Q']=np.vstack([z['Q'],F+m]).astype(z['Q'].dtype); z['nose_v']=(X*.01).astype(np.float32); z['nose_nn']=j.astype(np.int32); z['nose_w']=w.astype(np.float32); np.savez(fn+'.tmp.npz',**z); os.replace(fn+'.tmp.npz',fn); print('  saved the nose')
            else: np.savez('work/nose_test.npz',X=X,F=F)
        c=np.array([7.6,8.6,-1.2])
        for e in ((22,-4,0),(20,16,2),(9,30,2),(9,26,-14)): o.append(Vw.render([dict(V=Y,F=Q2,color=S_),dict(V=FV,F=FQ,color=S_ if '-c' not in sys.argv else (.4,.6,.9))],np.array(e,float),c,fov=20,W=520,H=520))
    Vw.sheet(o,4).save(f'work/t_ear_{who}.png')
