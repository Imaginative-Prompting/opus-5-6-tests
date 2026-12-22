"""Regrows the hair on the eyelids in place (longer, uneven, matching the fur around the eye) without disturbing any other hair. Run once after catfur.py."""
import os
import numpy as np
from catskel import *
import catparts as cp
CM=.01; K=6
def run(path='data/cat_fur.npz'):
    d=dict(np.load(path)); s=np.load('data/cat_surface.npz'); V,F,part,aux=s['V'],s['F'],s['part'],s['aux']; fi=d['fi']; L=np.where(part[F[fi,0]]==2)[0]; rg=np.random.default_rng(21); n=len(L)
    X=d['X'][L]/CM; P=X[:,0]; row=aux[F[fi[L]]][:,:,0].mean(1); upper=aux[F[fi[L],0],1]<.5; sg=np.where(P[:,1]>0,1,-1)
    c=np.where((sg>0)[:,None],cp.hs(cp.eyecenter(1)[0][None]) if hasattr(cp,'hs') else hs(cp.eyecenter(1)[0][None]),hs(cp.eyecenter(-1)[0][None])); N=P-c; N/=np.linalg.norm(N,axis=1,keepdims=True)
    fr={1:cp.eyeframe(1),-1:cp.eyeframe(-1)}; out=np.array([fr[int(q)][2] for q in sg]); up=np.array([fr[int(q)][3] for q in sg]); side=((P-c)*out).sum(1)/ (np.linalg.norm(P-c,axis=1)+1e-9)
    T=np.where(upper[:,None],up,-up)*1.0+out*(.30+.45*side)[:,None]-np.array([.20,0,0]); T-=N*(T*N).sum(1)[:,None]; T/=np.linalg.norm(T,axis=1,keepdims=True); a=rg.normal(0,.26,n); T=T*np.cos(a)[:,None]+np.cross(N,T)*np.sin(a)[:,None]
    f=np.clip((row-3)/8,0,1); Lh=(.17+.27*f**.8)*rg.uniform(.70,1.18,n); h=np.clip((.24+.22*f)*rg.uniform(.7,1.35,n),.1,.7); t=np.linspace(0,1,K)[None,:,None]; l=Lh[:,None,None]; hh=h[:,None,None]
    Y=P[:,None]+N[:,None]*(l*hh*(1.55*t-.95*t**2))+T[:,None]*(l*(.35*t+.62*t**1.8)*np.sqrt(1-hh*hh))
    from scipy.spatial import cKDTree
    ci=rg.choice(n,max(1,n//22),replace=False); dd,j=cKDTree(P[ci]).query(P); g=ci[j]; k=np.where((dd<.35)&(upper==upper[g]),rg.uniform(.10,.55,n),0)[:,None,None]; Y=Y+(Y[g]-Y)*(k*t**1.6)
    G=np.array([.545,.225,.058]); C=np.array([.76,.50,.265]); mixv=np.clip(.36+.30*f+.10*rg.normal(0,1,n),.05,.95)[:,None]; col=(C*(1-mixv)+G*mixv)*np.exp(rg.normal(0,.24,n))[:,None]*np.where(upper,.92,1.0)[:,None]; pale=rg.random(n)<.10; col[pale]=col[pale]*.5+np.array([.85,.70,.50])*.5
    d['X'][L]=(Y*CM).astype(np.float32); d['Xp'][L]=((P[:,None]+(Y-P[:,None])*1.15)*CM).astype(np.float32); d['C'][L]=np.clip(col,0,1).astype(np.float32); d['tick'][L]=(rg.uniform(.1,.8,n)**1.5).astype(np.float32)
    li=(part==2)&(aux[:,0]<3); d['skinC'][li]=[.020,.011,.008]; ls=(part==2)&(aux[:,0]>=3); d['skinC'][ls]=np.array([.60,.33,.17])*.75
    np.savez(path[:-4]+'_new.npz',**d); os.replace(path[:-4]+'_new.npz',path); print('lid hairs',n,'length',round(float(Lh.mean()),2))
if __name__=='__main__': run()
