# Multi-view solve (batched Gauss-Newton): symmetric 3D landmarks, a shared smile offset, one camera per photo.
import sys, json, time, numpy as np
sys.path.insert(0,'src'); from labels import P
t0=time.time(); D=6000.0; photos=list(P)
def lin(a,b,k,bump=(0,0,0)):
    t=np.linspace(0,1,k)[:,None]; return np.array(a,float)*(1-t)+np.array(b,float)*t+np.array(bump,float)*(4*t*(1-t))
I={}
I.update({'p_'+k:np.array([v],float) for k,v in dict(canthus_in=(17,0,0),canthus_out=(47,1,-9),iris=(33,1,4),alar=(21,-43,12),alar_top=(18,-34,14),alar_base=(16,-52,12),mouth=(28,-75,6),
 ear_top=(82,12,-85),ear_out=(97,-15,-98),ear_bot=(82,-50,-78),ear_att_bot=(76,-46,-72),stud=(84,-44,-78),tragus=(76,-22,-72),mole=(46,-22,0)).items()})
I.update({'m_'+k:np.array([(0,)+v],float) for k,v in dict(tip=(-42,34),subnasale=(-54,20),teeth=(-82,14),nasion=(6,14),glab=(22,20),fore=(48,18),fore2=(72,8)).items()})
I.update({'c_'+k:v for k,v in dict(lid_up=lin((17,0,0),(47,1,-9),7,(0,8,6)),lid_lo=lin((17,0,0),(47,1,-9),7,(0,-3,6)),crease=lin((16,2,2),(48,4,-8),7,(0,10,6)),
 bag=lin((20,-6,4),(46,-6,-4),5,(0,-4,4)),brow_top=lin((12,26,18),(56,18,-6),7,(0,8,4)),brow_bot=lin((12,18,18),(56,16,-6),7,(0,6,4))).items()})
I.update({'l_'+k:v for k,v in dict(lip_top=lin((28,-75,6),(0,-66,20),6),lip_up_in=lin((28,-75,6),(0,-73,20),6),lip_lo_in=lin((28,-75,6),(0,-73.5,20),6),lip_bot=lin((28,-75,6),(0,-85,18),6)).items()})
keys=list(I); n3=[]; idx={}; o=0
for k in keys: idx[k]=slice(o,o+len(I[k])); o+=len(I[k])
X0=np.concatenate([I[k] for k in keys]); N=len(X0)
cam0={'face-front-smiling':(-5,12,3,4.75),'face-front-shaved-head':(-8,-6,0,4.45),'face-three-quarter-calm':(-5,-36,0,2.8),'face-three-quarter-looking-aside':(0,-46,-8,2.8),'arms-raised-side':(-12,46,0,1.8),'profile-right-standing':(-8,84,2,1.12)}
yawp={'profile-right-standing':(84,1.0)}
C0=[]
def rot(r):
    cx,cy,cz=np.moveaxis(np.cos(r),-1,0); sx,sy,sz=np.moveaxis(np.sin(r),-1,0); z=np.zeros_like(cx); o=z+1
    m=lambda *a: np.stack(a,-1).reshape(cx.shape+(3,3))
    return m(cz,-sz,z,sz,cz,z,z,z,o)@m(o,z,z,z,cx,-sx,z,sx,cx)@m(cy,z,sy,z,o,z,-sy,z,cy)
def proj(c,Q):
    q=Q@np.swapaxes(rot(c[...,:3]),-1,-2); f=np.exp(c[...,3:4])/(1-q[...,2]/D)
    return np.stack([q[...,0]*f+c[...,4:5]*100,-q[...,1]*f+c[...,5:6]*100],-1)
flip=np.array([-1.,1,1])
for ph in photos:
    a=cam0[ph]; c=np.array([np.radians(a[0]),np.radians(a[1]),np.radians(a[2]),np.log(a[3]),0,0]); pt=P[ph]['points']
    d=[]
    for k,v in pt.items():
        kk=('m_' if k[0]=='M' else 'p_')+k[2:]
        if kk in I: d.append(np.array(v)-proj(c,I[kk]*(flip if k[0]=='R' else 1))[0])
    c[4:]=np.mean(d,0)/100; C0.append(c)
C0=np.array(C0)
smile_keys=[k for k in keys if any(m in k for m in('mouth','lip_','teeth','alar','subnasale','tip','lid','crease','bag','brow','canthus','mole'))]
smidx=np.concatenate([np.arange(idx[k].start,idx[k].stop) for k in smile_keys]); 
p0=np.concatenate([X0.ravel(),np.zeros(len(smidx)*3),C0.ravel()])
def dense(c,m=5):
    p=np.concatenate([2*c[:,:1]-c[:,1:2],c,2*c[:,-1:]-c[:,-2:-1]],1); t=(np.arange(m)/m)[None,None,:,None]
    a,b,d,e=[q[:,:,None] for q in (p[:,:-3],p[:,1:-2],p[:,2:-1],p[:,3:])]
    o=0.5*((2*b)+(-a+d)*t+(2*a-5*b+4*d-e)*t*t+(-a+3*b-3*d+e)*t**3); return np.concatenate([o.reshape(c.shape[0],-1,c.shape[2]),c[:,-1:]],1)
def near(p,q):
    a=q[:,None,:-1]; d=q[:,None,1:]-a; pp=p[None,:,None]; t=np.clip(((pp-a)*d).sum(-1)/((d*d).sum(-1)+1e-9),0,1)
    e=pp-(a+d*t[...,None]); i=(e*e).sum(-1).argmin(-1); return np.take_along_axis(e,i[...,None,None],2)[:,:,0]
skip={'profile-right-standing':{'R_mouth','R_canthus_out'}}
names=[]
def res(pb,rep=False):
    B=len(pb); X=pb[:,:N*3].reshape(B,N,3); S=np.zeros((B,N,3)); ns=len(smidx)*3; S[:,smidx]=pb[:,N*3:N*3+ns].reshape(B,-1,3); C=pb[:,N*3+ns:].reshape(B,-1,6)
    out=[]; R={}
    for i,ph in enumerate(photos):
        c=C[:,i]; s=cam0[ph][3]; V=X+S if P[ph]['expr']=='smile' else X
        for k,v in P[ph]['points'].items():
            kk=('m_' if k[0]=='M' else 'p_')+k[2:]
            if kk not in idx or k in skip.get(ph,()): continue
            w={'ear_out':.35,'ear_top':.5,'ear_bot':.6}.get(k[2:],1.); w=.25 if (k=='M_tip' and ph[:7]!='profile') else w
            q=proj(c,V[:,idx[kk]]*(flip if k[0]=='R' else 1.))[:,0]; r=(q-np.array(v))/s; out.append(w*r)
            if rep: R[k]=np.hypot(*r[0])
        for k,v in P[ph]['curves'].items():
            v=np.array(v,float)
            if k.startswith('lip'):
                h=V[:,idx['l_'+k]].copy(); h[:,-1,0]=0; c3=np.concatenate([h*flip,h[:,:-1][:,::-1]],1)
            elif 'c_'+k[2:] in idx: c3=V[:,idx['c_'+k[2:]]]*(flip if k[0]=='R' else 1.)
            else: continue
            q=proj(c,c3)/s; e=near(v/s,dense(q)); w=np.sqrt(6/len(v)); out.append((w*e).reshape(B,-1))
            out.append(.5*(q[:,0]-v[0]/s)); out.append(.5*(q[:,-1]-v[-1]/s))
            if rep: R[k]=float(np.sqrt((e[0]**2).sum(-1).mean()))
        if ph in yawp: out.append((c[:,1:2]-np.radians(yawp[ph][0]))/np.radians(yawp[ph][1])*3)
        if rep: print(f'{ph:34s} pitch {np.degrees(c[0,0]):6.1f} yaw {np.degrees(c[0,1]):6.1f} roll {np.degrees(c[0,2]):6.1f} scale {np.exp(c[0,3]):.3f} rms {np.sqrt(np.mean(np.square(list(R.values())))):.2f}mm worst',sorted([(round(float(v),1),k) for k,v in R.items()],reverse=True)[:5]); R={}
    out.append(30*(C[:,0,3:4]-np.log(4.75)))
    out.append((.04*(X-X0)).reshape(B,-1))
    ws=np.where(np.isin(np.arange(N),np.concatenate([np.arange(idx[k].start,idx[k].stop) for k in smile_keys if any(m in k for m in('mouth','lip_','teeth','alar','subn'))])),.08,.3)
    out.append((ws[None,:,None]*S*np.array([1,1,1.5])).reshape(B,-1))
    m0=[idx[k].start for k in keys if k[0]=='m']; out.append(3*X[:,m0,0]); 
    for k in keys:
        if k[0] in 'cl':
            for Z,w in((X,.35),(S,.35)):
                v=Z[:,idx[k]]; d=v[:,1:]-v[:,:-1]; dd=d[:,1:]-d[:,:-1]; out.append((w*dd*np.array([1,1,2.2])).reshape(B,-1))
            v=X[:,idx[k]]; d=v[:,1:]-v[:,:-1]; n=np.sqrt((d**2).sum(-1)); out.append(.4*(n-n.mean(1,keepdims=True)))
            if k[0]=='l': out.append(2*(v[:,1:]-v[:,:-1])[:,-1:,1]*0); out.append((2*(v[:,0]-X[:,idx['p_mouth'].start])).reshape(B,-1)); out.append((2*(S[:,idx[k].start]-S[:,idx['p_mouth'].start])).reshape(B,-1))
    for cn in('lid_up','lid_lo'):
        for Z in(X,S): out.append(2*(Z[:,idx['c_'+cn].start]-Z[:,idx['p_canthus_in'].start])); out.append(2*(Z[:,idx['c_'+cn].stop-1]-Z[:,idx['p_canthus_out'].start]))
    return np.concatenate([o.reshape(B,-1) for o in out],1)
p=p0.copy(); n=len(p); lam=1e-2; h=1e-5; r=res(p[None])[0]; print('params',n,'residuals',len(r),'cost',(r@r).round(1))
from concurrent.futures import ThreadPoolExecutor
def jac(p,r):
    chunks=np.array_split(np.arange(n),24)
    def f(ix): q=np.repeat(p[None],len(ix),0); q[np.arange(len(ix)),ix]+=h; return ((res(q)-r)/h).T
    with ThreadPoolExecutor(12) as ex: return np.concatenate(list(ex.map(f,chunks)),1)
for it in range(60):
    J=jac(p,r); A=J.T@J; g=J.T@r
    for _ in range(8):
        dp=-np.linalg.solve(A+lam*np.diag(np.diag(A)+1e-6),g); r2=res((p+dp)[None])[0]
        if r2@r2<r@r: break
        lam*=5
    dec=(r@r)-(r2@r2)
    if dec<=0: break
    p=p+dp; r=r2; lam=max(lam/4,1e-7)
    if dec<1e-4*(r@r): break
print('iterations',it,'cost',(r@r).round(1),'time %.1fs'%(time.time()-t0)); res(p[None],True)
X=p[:N*3].reshape(N,3); S=np.zeros((N,3)); ns=len(smidx)*3; S[smidx]=p[N*3:N*3+ns].reshape(-1,3); C=p[N*3+ns:].reshape(-1,6)
json.dump(dict(X={k:X[idx[k]].tolist() for k in keys},smile={k:S[idx[k]].tolist() for k in keys},cam={ph:C[i].tolist() for i,ph in enumerate(photos)}),open('work/face3d.json','w'))
if '-v' in sys.argv:
    for k in keys: print(k,np.round(X[idx[k]],1).tolist(),'| smile',np.round(S[idx[k]],1).tolist() if k in smile_keys else '')
