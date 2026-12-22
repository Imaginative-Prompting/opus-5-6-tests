# Large head form: anatomical loft (front / back / width profiles measured from the photos) as the prior,
# then small smooth corrections fitted to measured surface points and silhouettes.  Output: a lat/long radius table.
import sys, json, time, numpy as np
sys.path.insert(0,'src'); from labels import P
from raster import rot
from scipy.interpolate import PchipInterpolator, RegularGridInterpolator
from scipy.spatial import cKDTree
t0=time.time(); G=json.load(open('work/face3d.json')); D=6000.; X=G['X']; C0=np.array([0,-8.,-62.])
#        y     front   back   half-w  z of max width
SEC=np.array([[108.6,-76,-92,3,-84],[105.6,-50,-117,18,-84],[98.6,-29,-134,31,-83],[89.8,-9.5,-146,44,-82],[75.8,10.5,-155,58,-81],[59,23.5,-160.5,67.2,-78],[42,28.8,-163,70.7,-76],[22,29.6,-162,72.8,-74],[8,21.5,-159,73.2,-73],
 [-10,12.5,-157,73,-71],[-30,12.5,-155,71.5,-67],[-54,17,-150,67.3,-61],[-68,17.5,-141,63.3,-57],[-80,14,-126,58.8,-51],[-91,9,-104,52,-43],[-101,11.5,-80,43,-34],[-109,11.8,-58,32,-25],[-114.5,7.5,-40,19.5,-17],[-117.8,-4,-24,5,-14]])[::-1]
pf=[PchipInterpolator(SEC[:,0],SEC[:,i]) for i in range(1,5)]
def inside(p):
    y=np.clip(p[...,1],SEC[0,0],SEC[-1,0]); zf,zb,w,zc=[q(y) for q in pf]; dz=p[...,2]-zc; d=np.where(dz>0,zf-zc,zc-zb); n=np.where(dz>0,np.interp(p[...,1],[-110,-60,-10,25,45,62,80,110],[2.0,2.0,2.0,2.0,2.22,2.15,2.0,1.95]),2.15)
    v=(np.abs(p[...,0])/np.maximum(w,.5))**n+(np.abs(dz)/np.maximum(d,.5))**n; return np.where((p[...,1]>SEC[-1,0])|(p[...,1]<SEC[0,0]),9.,v)
def prior_r(d):
    lo=np.full(len(d),20.); hi=np.full(len(d),190.)
    for _ in range(34):
        m=(lo+hi)/2; ins=inside(C0+d*m[:,None])<1; lo=np.where(ins,m,lo); hi=np.where(ins,hi,m)
    return (lo+hi)/2
def rays(r,d): return C0+d*r[:,None]
def proj(ph,Q):
    c=np.array(G['cam'][ph]); R=rot(c[:3]); q=Q@R.T; f=np.exp(c[3])/(1-q[:,2]/D); return np.stack([q[:,0]*f+c[4]*100,-q[:,1]*f+c[5]*100],1),R,np.exp(c[3])
def back(ph,uv,x):
    c=np.array(G['cam'][ph]); R=rot(c[:3]); s=np.exp(c[3]); a=(uv[0]-c[4]*100)/s; b=-(uv[1]-c[5]*100)/s
    M=np.array([[R[0,1],R[0,2]],[R[1,1],R[1,2]]]); yz=np.linalg.solve(M,[a-R[0,0]*x,b-R[1,0]*x]); return np.array([x,*yz])
def fib(n):
    i=np.arange(n)+.5; ph=np.arccos(1-2*i/n); th=np.pi*(1+5**.5)*i; return np.stack([np.cos(th)*np.sin(ph),np.cos(ph),np.sin(th)*np.sin(ph)],1)
# control directions: coarse everywhere, finer on the face
c1=fib(420); c1=c1[c1[:,0]>=0]; c2=fib(2600); c2=c2[(c2[:,0]>=0)&(c2[:,2]>.62)]
cen=np.concatenate([c1,c2]); sig=np.r_[np.full(len(c1),np.radians(14)),np.full(len(c2),np.radians(6.0))]; K=len(cen)
def basis(d):
    a=np.arccos(np.clip(d@cen.T,-1,1)); m=cen*np.array([-1,1,1]); b=np.arccos(np.clip(d@m.T,-1,1)); return np.exp(-(a/sig)**2/2)+np.exp(-(b/sig)**2/2)
dd=fib(9000); Bd=basis(dd); pr=prior_r(dd); nn=cKDTree(dd).query(dd,k=9)[1][:,1:]; Lap=Bd-Bd[nn].mean(1)
# smooth the prior itself a little
S0=pr.copy()
for _ in range(3): S0=.4*S0+.6*S0[nn].mean(1)
kd=cKDTree(dd)
def pri(d): dist,i=kd.query(d,k=6); w=1/(dist+1e-4)**2; return (S0[i]*w).sum(1)/w.sum(1)
prs=S0; pts=[];w=[]
def add(p,ww=1.):
    for q in np.atleast_2d(np.array(p,float)): pts.append(q); w.append(ww)
add(X['c_brow_top'],1.); add(np.array(X['c_brow_bot'])+[0,0,-.5],1.); add(np.array(X['p_ear_att_bot'])+[-3,0,0],.7); add(X['m_glab'],1.5)
add(np.array(X['c_crease'])[1:]+[0,2,0.],.8); add(np.array(X['p_canthus_in'])+[-1,0,-1.5],.7); add(np.array(X['p_canthus_out'])+[2,0,0],.8); add(np.array(X['p_mouth'])+[3,0,-.5],1.); add(np.array(X['p_alar_base'])+[2,-3,.5],1.)
prof=np.array([back('profile-right-standing',p,0) for p in P['profile-right-standing']['curves']['sil'][:9]]); f=lambda y: np.where(y>59,59+(y-59)*.86,y); prof[:,1]=f(prof[:,1]); add(prof[1:5],.7); prof=prof[5:]; add(prof,.8)
bk=np.array([back('profile-right-standing',p,0) for p in P['profile-right-standing']['curves']['top'][2:]]); bk[:,1]=f(bk[:,1]); add(bk[:3],.6)
add([(0,-54,17.5),(0,-68,17.5),(0,-80,14),(0,-91,9.),(0,-101,11.8),(0,-109,11.8),(0,-114.5,7.5),(12,-91,8),(12,-101,9.8),(14,-68,15.5)],.8)
pts=np.array(pts); w=np.array(w); sil=[]
def adds(ph,names,ww,shrink=0.):
    allp=np.concatenate([np.array(P[ph]['curves'][k],float) for k in P[ph]['curves'] if k.startswith('sil') or k=='top']); c=(allp.min(0)+allp.max(0))/2
    for nme in names:
        q=np.array(P[ph]['curves'][nme],float); t=np.gradient(q,axis=0); n=np.stack([t[:,1],-t[:,0]],1); n/=np.linalg.norm(n,axis=1,keepdims=True); n*=np.sign((n*(q-c)).sum(1))[:,None]
        for a,b in zip(q,n): sil.append((ph,a,b,ww,shrink))
adds('face-front-shaved-head',['top','sil','sil2'],1.,.5); adds('face-three-quarter-looking-aside',['top'],1.,.5); adds('face-three-quarter-looking-aside',['sil'],1.,1.)
adds('face-three-quarter-calm',['sil'],1.2); adds('arms-raised-side',['sil','sil2'],1.); adds('face-front-smiling',['sil2','sil'],.5); adds('face-front-shaved-head',['sil3','sil4'],.5,1.5)
wv=np.zeros(K); dp=pts-C0; rp=np.linalg.norm(dp,axis=1); dn=dp/rp[:,None]; Bp=basis(dn); prp=pri(dn)
def normals(S):
    e=S[nn]-S[:,None]; o=S-C0; M=np.einsum('nki,nkj->nij',e,e); _,v=np.linalg.eigh(M); n=v[:,:,0]; return n*np.sign((n*o).sum(1))[:,None]
sm=np.where(np.arange(K)<len(c1),1.6,7.)
for it in range(9):
    r=prp*np.exp(Bp@wv); A=[(w*r)[:,None]*Bp]; b=[w*(rp-r)]; rad=prs*np.exp(Bd@wv); S=rays(rad,dd); Nn=normals(S); err=[]
    for ph in P:
        q,R,s=proj(ph,S); vis=np.abs(Nn@R[2]); n2=(Nn@R.T)[:,:2]*[1,-1]; n2/=np.linalg.norm(n2,axis=1,keepdims=True)+1e-9; cand=np.where(vis<.11)[0]
        for (p2,a,nl,ww,sh) in sil:
            if p2!=ph: continue
            e=(a-q[cand])/s; low=(a[1]>q[cand][:,1].mean()); dist=np.hypot(e[:,0],e[:,1])+30*(1-(n2[cand]@nl))+np.where((S[cand][:,1]<-25)&(S[cand][:,2]<-88),200,0); i=cand[np.argsort(dist)[:4]]
            if dist.min()>25: continue
            for j in i:
                J=((R@dd[j])[:2]*[1,-1]@nl)*rad[j]; g=((a-q[j])/s)@nl-sh; A.append((ww*.5*J*Bd[j])[None]); b.append([ww*.5*g]); err.append(g)
    A+= [30.*Lap, np.diag(3.*sm)]; b+= [-30.*(Lap@wv), -3.*sm*wv]
    A=np.concatenate(A); b=np.concatenate([np.atleast_1d(x) for x in b]); dw=np.linalg.solve(A.T@A+1e-6*np.eye(K),A.T@b); wv+=dw*.8
print('points rms %.2f mm, silhouettes rms %.2f mm, last step %.4f'%(np.sqrt(np.mean((rp-prp*np.exp(Bp@wv))**2)),np.sqrt(np.mean(np.square(err))),np.abs(dw).max()))
r=prp*np.exp(Bp@wv); bad=np.argsort(-np.abs(rp-r))[:6]; print('worst',[(np.round(pts[i],0).tolist(),round(float(rp[i]-r[i]),1)) for i in bad]); corr=Bd@wv; print('correction range mm',np.round([(np.exp(corr.min())-1)*90,(np.exp(corr.max())-1)*90],1))
nt,npn=721,1441; th=np.linspace(0,np.pi,nt); ph=np.linspace(-np.pi,np.pi,npn); T=np.zeros((nt,npn))
from concurrent.futures import ThreadPoolExecutor
def row(i): d=np.stack([np.sin(th[i])*np.sin(ph),np.full(npn,np.cos(th[i])),np.sin(th[i])*np.cos(ph)],1); T[i]=pri(d)*np.exp(basis(d)@wv)
with ThreadPoolExecutor(16) as ex: list(ex.map(row,range(nt)))
from scipy.ndimage import gaussian_filter
T=gaussian_filter(T,(5,5),mode=('nearest','wrap')); T=(T+T[:,::-1])/2; T[0]=T[0].mean(); T[-1]=T[-1].mean(); np.savez('work/base.npz',T=T,C0=C0); print('time %.1f'%(time.time()-t0))
