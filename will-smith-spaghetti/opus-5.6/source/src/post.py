# Cleans the strand simulation for film: strands that only creep are held still, everything that is really pulled keeps its motion.  work/sim/main.out -> work/sim/film.out
import sys, numpy as np; sys.path.insert(0,'src'); from scipy.ndimage import gaussian_filter1d as g1
ns,npp=150,78; N=ns*npp; rec=N*25; src=sys.argv[1] if len(sys.argv)>1 else 'main'; b=np.memmap(f'work/sim/{src}.out',np.uint8,'r'); n=len(b)//rec
X=np.stack([np.frombuffer(b[i*rec:i*rec+N*12].tobytes(),np.float32) for i in range(n)]).reshape(n,ns,npp,3).astype(float); C=np.stack([np.frombuffer(b[i*rec+N*24:(i+1)*rec].tobytes(),np.uint8) for i in range(n)]).reshape(n,ns,npp); T=-.5+(np.arange(n)+1)/24
S=g1(X,1.6,axis=0,mode='nearest'); V=np.gradient(S,axis=0); sp=np.linalg.norm(V,axis=3); sp=g1(g1(sp,2.5,axis=2,mode='nearest'),2.,axis=0,mode='nearest')
i1=np.searchsorted(T,1.05); X[:i1]=X[i1]      # the nest is already relaxed when the film starts
u=np.clip((sp-.75)/(2.1-.75),0,1); g=u*u*(3-2*u); g[T>10.9]=1.; g[T<=1.05]=0.; soft=g1(X,.8,axis=0,mode='nearest'); k=np.clip((T-10.6)/.3,0,1)[:,None,None,None]; soft=soft*(1-k)+X*k
el=np.array([(np.abs(X[-1,s]-X[np.searchsorted(T,7.6),s]).max()>3) for s in range(ns)]); fo=np.clip((T-4.6)/2.,0,1); fo=.38*fo*fo*(3-2*fo); fo=np.maximum(fo,np.clip((T-10.2)/.5,0,1)); g[:,el]=np.maximum(g[:,el],fo[:,None,None])
Y=np.empty_like(X); Y[0]=X[0]; 
for t in range(1,n): Y[t]=Y[t-1]+g[t][...,None]*(soft[t]-Y[t-1])
rest=T>7.6      # what is left on the plate stays where it lies
i0=np.searchsorted(T,7.6); 
for s in np.where(~el)[0]: Y[i0:,s]=Y[i0,s]
# the simulation of the plate ends while one strand is still sliding off the nest upright: let it fall over and lie down
def laydown(Y,s,ty):
    x=Y[i0,s].copy(); k=int(np.where(x[:,1]-ty<27)[0][0]) if x[0,1]-ty>45 else 0      # the points 0..k stand up
    if not k: return
    oth=Y[i0][np.arange(ns)!=s].reshape(-1,3); L=np.linalg.norm(np.diff(x[:k+1],axis=0),axis=1); top=lambda q:oth[np.linalg.norm(oth[:,[0,2]]-q[[0,2]],axis=1)<3.2][:,1].max(initial=ty+4)+2.3
    d0=x[k-1]-x[k]; d0/=np.linalg.norm(d0); a=np.arctan2(.8,.6); P=[x[k].copy()]      # lies down towards the camera in a loose curve
    for j in range(k-1,-1,-1):
        a-=.075; q=P[-1]+L[j]*np.array([np.cos(a),0,np.sin(a)]); h=min(top(q),P[-1][1]+1.6); h=max(h,P[-1][1]-1.8); q[1]=h; e=q-P[-1]; P.append(P[-1]+e/np.linalg.norm(e)*L[j])
    P=np.array(P); D1=np.diff(P,axis=0)/L[::-1,None]; D0=np.diff(x[k::-1],axis=0)/L[::-1,None]
    for t in range(i0,n):
        w=np.clip((T[t]-T[i0])/.30,0,1); w=w*w*(3-2*w) if w<1 else 1.; m=np.linspace(1,.0,k)**.7; w_=np.clip(w*(1+.5*m),0,1)[:,None]; D=D0*(1-w_)+D1*w_; D/=np.maximum(np.linalg.norm(D,axis=1,keepdims=True),1e-6); Y[t,s,:k]=(x[k]+np.cumsum(D*L[::-1,None],0))[::-1]
import choreo as _c
for s in np.where(~el)[0]: laydown(Y,s,_c.TABLE_Y)
# --- lips: every strand leaves the mouth between the lips, lies over the lower lip and hangs in front of the chin
import choreo as ch, face; from scipy.ndimage import maximum_filter, gaussian_filter, map_coordinates
F=face.Face(); H=274./(npp-1); ut=lambda n:int(np.argmin(np.linalg.norm(F.V-F.R[F.ix[n]],axis=1))); names=[f'{i}R' for i in(1,2,3,4)]+['0']+[f'{i}L' for i in(4,3,2,1)]; UI=[ut('ui'+n) for n in names]; LI=[ut('li'+n) for n in names]; reg=np.where((np.abs(F.V[:,0])<40)&(F.V[:,1]<-22)&(F.V[:,1]>-140)&(F.V[:,2]>-22))[0]; slots={}
def zmap(V):
    q=V[reg]; ix=np.clip(((q[:,0]+40)/1.).astype(int),0,79); iy=np.clip(((q[:,1]+150)/1.).astype(int),0,129); Z=np.full((80,130),-60.); np.maximum.at(Z,(ix,iy),q[:,2]); Z=np.where(Z<-50,maximum_filter(Z,3),Z); Z=np.where(Z<-50,maximum_filter(Z,5),Z); return gaussian_filter(Z,.7)
def lipfix(t,x,c,first):
    tt=T[t]; V=F.pose(ch.controls(tt),ch.gaze(tt)).astype(float); h=ch.headpose(tt); R=ch.head_rot(tt); q=(x-ch.PIV-h[3:])@R+ch.PIV; Z=zmap(V); L=(V[UI]+V[LI])/2; o=np.argsort(L[:,0]); L=L[o]; hold=ch.controls(tt).get('hold',0.); beta=1. if tt>11.03 else 0.
    zs=lambda P:map_coordinates(Z,[P[:,0]+39.5,P[:,1]+149.5],order=1,mode='nearest'); ex=[]
    for s in np.where(el)[0]:
        cc=c[s]>0
        for k in range(npp-1):
            if cc[k]!=cc[k+1]: ex.append((s,1 if cc[k] else -1,k if cc[k] else k+1))
    if tt>11.03 and not slots:
        ex.sort(key=lambda e:q[e[0],e[2],0]); n=len(ex)
        for j,(s,d,k) in enumerate(ex): slots[(s,d)]=(-12.5+25.*(j+.5)/n,(j%3)-1.)
    # while the mouth is still open the bundle already rests on the lower lip: keep it in front of lip and chin
    lo_=V[LI]; lo_=lo_[np.argsort(lo_[:,0])]; q=q.copy()
    for s in np.where(el)[0]:
        p=q[s]; fr=c[s]==0
        for it in range(3):
            yl=np.interp(p[:,0],lo_[:,0],lo_[:,1]); hit=fr&(np.abs(p[:,0])<38)&(p[:,1]<yl-.3)&(p[:,1]>-140)&(p[:,2]>-32); dz=np.where(hit,np.maximum(zs(p)+1.4-p[:,2],0),0.)
            if dz.max()<=0: break
            sm=g1(maximum_filter(dz,5),2.2,mode='nearest'); p[:,2]+=np.where(fr,np.maximum(dz,np.minimum(sm,dz.max())),0.)
        q[s]=p
    P=q.copy()
    for s in np.where(el)[0]:
        cc=c[s]>0
        if cc.any(): P[s][cc]=np.clip(P[s][cc]*[.7,0,0]+[0,np.interp(0,L[:,0],L[:,1]),-14],[-12,-90,-20],[12,-55,-10])
    for s,d,k in ex:
        sx,ly=slots.get((s,d),(np.clip(q[s,k,0],-11,11),0.)); l0=np.array([sx,np.interp(sx,L[:,0],L[:,1])+ly*.30*hold,np.interp(sx,L[:,0],L[:,2])])
        for j in range(0,6):
            m=k-d*j
            if 0<=m<npp and c[s,m]>0: P[s,m]=l0+[0,-ly*.2*j,-H*j*.9]
        idx=np.arange(k+d,npp if d>0 else -1,d); 
        for z_,m in enumerate(idx):
            if c[s,m]>0: idx=idx[:z_]; break
        if not len(idx): continue
        r=q[s,idx]; u=np.linalg.norm(r[0]-q[s,k])+H*np.arange(len(idx)); u=np.minimum(u,H*(np.arange(len(idx))+1.)); w=np.clip(u/58.,0,1); w=w*w*(3-2*w); cl=1.25+(1.-ly)*1.0
        yy=np.arange(l0[1]-13,l0[1]+.1,1.); crest=zs(np.stack([np.full(len(yy),sx),yy,0*yy],1)).max()+cl; a_=np.clip(u/7.,0,1); P0=np.stack([np.full(len(u),sx),l0[1]-np.where(u<7,3.2*a_**2,3.2+(u-7)),l0[2]+(crest-l0[2])*np.sin(a_*np.pi/2)],1); p=P0*(1-w)[:,None]+r*w[:,None]
        near=(p[:,1]>-138)&(p[:,1]<-26)&(np.abs(p[:,0])<38)
        for it in range(5):
            f=np.concatenate([[l0],p,[p[-1]]]); 
            if it<4: g_=.25*f[:-2]+.5*p+.25*f[2:]; p=np.where((u<62)[:,None],g_,p)
            zf=zs(p)+cl*np.clip(u/4.,.25,1); lim=near&(p[:,2]>-30); p[:,2]=np.where(lim,np.maximum(p[:,2],zf),p[:,2])
        P[s,idx]=p
    P=q*(1-beta)+P*beta; return ch.neck_xf(tt)(P.reshape(-1,3),True).reshape(x.shape)
def calm(Y,C,T,t0=11.80,t1=11.95,sg=1.35,R=4):
    # loose ends whip too nervously while he slurps: smooth in time how every piece of a free end points, then lay the end out again from the lips outwards (nothing moves at the lips)
    Z=Y.copy(); wk=np.exp(-.5*(np.arange(-R,R+1)/sg)**2); D=np.diff(Y,axis=2); L=np.linalg.norm(D,axis=3); U=D/np.maximum(L,1e-9)[...,None]; mv=[]
    for t in np.where(T>t0)[0]:
        kt=np.clip((T[t]-t0)/(t1-t0),0,1)
        for s in np.where(el)[0]:
            c=C[t,s]>0
            if not c.any(): continue
            for d in(1,-1):
                e=npp-1 if d>0 else 0
                if c[e]: continue
                m=e
                while not c[m]: m-=d
                idx=np.arange(m+d,e+d,d)      # free points, from the lips to the tip
                if len(idx)<3: continue
                sgm=idx[:-1] if d>0 else idx[:-1]-1; S=np.zeros((len(sgm),3)); W=np.zeros(len(sgm))
                for k in range(-R,R+1):
                    q=min(max(t+k,0),n-1); ok=(C[q,s,sgm]==0)&(C[q,s,sgm+1]==0); S+=wk[k+R]*U[q,s,sgm]*ok[:,None]; W+=wk[k+R]*ok
                S/=np.maximum(np.linalg.norm(S,axis=1,keepdims=True),1e-6); hv=S*d; th=np.arccos(np.clip(-hv[:,1],-1,1)); sd=hv*[1,0,1]; sd/=np.maximum(np.linalg.norm(sd,axis=1,keepdims=True),1e-6); tn=(th*.58)[:,None]; S=d*(np.array([0,-1.,0])*np.cos(tn)+sd*np.sin(tn))      # wet pasta is heavy: ends hang rather than fly
                u=np.cumsum(L[t,s,sgm]); b=np.clip((u-5)/22.,0,1); b=(b*b*(3-2*b)*kt)[:,None]; g_=U[t,s,sgm]*(1-b)+S*b; g_/=np.maximum(np.linalg.norm(g_,axis=1,keepdims=True),1e-6); P=Y[t,s,idx[0]]+np.concatenate([np.zeros((1,3)),np.cumsum(d*g_*(L[t,s,sgm][:,None]*(1-b)+np.minimum(L[t,s,sgm],1.06*274./(npp-1))[:,None]*b),0)]); dl=P-Y[t,s,idx]; dl/=np.sqrt(1+(np.linalg.norm(dl,axis=1,keepdims=True)/160.)**2); mv.append(np.linalg.norm(dl[-1])); Z[t,s,idx]=Y[t,s,idx]+dl      # a folded strand may flip over: never pull it far from where it is
    print('calmed ends',len(mv),'tip moved 50/90/max mm',np.percentile(mv,[50,90,100]).round(1)); return Z
def tipspeed(Y,C):
    o=[]
    for t in np.where((T>11.9)&(T<13.5))[0]:
        for s in np.where(el)[0]:
            for e in(0,npp-1):
                if C[t,s].any() and not C[t,s,e] and not C[t+1,s,e] and not C[t-1,s,e]: o.append(np.linalg.norm(Y[t+1,s,e]-2*Y[t,s,e]+Y[t-1,s,e]))
    return np.percentile(o,[50,90,99]).round(1)
print('tip jerk (mm per frame^2) before',tipspeed(Y,C)); Y=calm(Y,C,T); print('after',tipspeed(Y,C))
f0=True
for t in range(n):
    if 10.52<T[t]: Y[t]=np.where(el[:,None,None],lipfix(t,Y[t],C[t],f0),Y[t]); f0=False
W=np.gradient(Y,axis=0)*24; d=np.linalg.norm(np.diff(Y,axis=0),axis=3).reshape(n-1,-1)
import os
with open('work/sim/film.tmp','wb') as f:
    for t in range(n): f.write(Y[t].astype(np.float32).tobytes()); f.write(W[t].astype(np.float32).tobytes()); f.write(C[t].astype(np.uint8).tobytes())
os.replace('work/sim/film.tmp','work/sim/film.out')      # atomic: a render may still be reading the old one
z=np.load(f'work/sim/{src}.npz'); np.savez('work/sim/film.npz',**{q:z[q] for q in z.files})
L=np.linalg.norm(np.diff(Y,axis=2),axis=3)/3.558
for a in(.5,1.5,3.,4.6,5.2,6.,6.8,7.3,8,10,11.5,13): i=np.searchsorted(T,a); print('T %.1f moving>.3mm/frame %.0f%%  pct50/90 %s  stretch 50/99/max %s  offset from sim 50/90 %s'%(a,100*(d[i]>.3).mean(),np.percentile(d[i],[50,90]).round(2),np.percentile(L[i],[50,99,100]).round(2),np.percentile(np.linalg.norm(Y[i]-X[i],axis=2),[50,90]).round(1)))
print('eaten strands',el.sum(),'offset of eaten strands at 7.5/9/10.9/12:',[np.percentile(np.linalg.norm(Y[np.searchsorted(T,a)][el]-X[np.searchsorted(T,a)][el],axis=2),[50,99]).round(2).tolist() for a in(7.5,9,10.9,12)])
