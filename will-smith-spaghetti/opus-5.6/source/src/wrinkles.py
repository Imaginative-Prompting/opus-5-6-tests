# Expression wrinkles as per-vertex height maps on the rest head: groups are driven by the face controls in face.py
import sys, json, numpy as np; sys.path.insert(0,'src'); from scipy.spatial import cKDTree; from scipy.interpolate import CubicSpline
d=np.load('work/rig.npz'); V=d['V'].astype(float); N=d['Nrm'].astype(float); X={k:np.array(v) for k,v in json.load(open('work/face3d.json'))['X'].items()}; rng=np.random.default_rng(4)
front=np.where((V[:,2]>-60)&(N[:,2]>-.35)&(np.abs(V[:,0])<76))[0]; kd2=cKDTree(V[front][:,:2])
def snap(p):
    # frontal (x,y) -> outermost surface point
    out=[]
    for q in p:
        i=front[kd2.query(q[:2],k=24)[1]]; i=i[np.linalg.norm(V[i][:,:2]-q[:2],axis=1)<1.6]; out.append(V[i[np.argmax(V[i,2])]] if len(i) else [*q[:2],0.])
    return np.array(out)
def smooth(p,n=140): p=np.array(p,float); t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; return CubicSpline(t/t[-1],p)(np.linspace(0,1,n))
def crease(p,w,taper=.18,lipr=.32,side=0.,wob=0.,seed=0):
    c=smooth(p); r=np.random.default_rng(seed)
    if wob: k=r.normal(size=9); c[:,1]+=wob*np.interp(np.linspace(0,8,len(c)),range(9),k)
    s=snap(c); s=np.stack([np.convolve(np.pad(s[:,k],4,'edge'),np.ones(9)/9,'valid') for k in range(3)],1); kd=cKDTree(s); D,i=kd.query(V,distance_upper_bound=w*5.); m=np.isfinite(D); H=np.zeros(len(V)); t=i[m]/(len(s)-1); a=np.clip(np.minimum(t,1-t)/taper,0,1); a=a*a*(3-2*a); q=D[m]/w; dv=V[m]-s[i[m]]; sgn=np.sign(dv[:,0]*np.sign(s[i[m],0])+1e-9)
    H[m]=a*(-np.exp(-q**2)+lipr*(1+side*sgn)*np.exp(-((q-1.9)/.9)**2)); return H*(N[:,2]>-.5)
G={}
def add(g,h): G[g]=G.get(g,0)+h
for s in(1,-1):
    M=lambda p:[(s*a,b) for a,b in p]; q=1 if s>0 else 2
    add('naso',crease(M([(21.5,-33.5),(26.5,-41),(32.5,-49.5),(37,-59),(39.5,-68),(39.5,-75)]),2.3,.34,.13,.9,seed=q)*.82)
    for k,(b,am) in enumerate((((69,10),.7),((72,2.5),1.),((71,-6),.9),((67,-14.5),.65))):
        a0=np.array([54.5,-3.+1.2*(1.5-k)]); b=np.array(b,float); mid=(a0+b)/2+[0,-1.2]; add('crow',am*crease(M([a0,mid,b]),.95,.35,.25,wob=.25,seed=20+k+9*q))
    lo=X['c_lid_lo'][:,:2]; 
    for k,(o,am) in enumerate(((3.6,.55),(6.6,1.),(9.6,.8))):
        p=[(x*1.0+(.6*k if j>2 else -.3*k),y-o*(.72+.28*np.sin(np.pi*j/(len(lo)-1)))+.7*k*(j/(len(lo)-1))) for j,(x,y) in enumerate(lo)]; add('under',am*crease(M(p),.95,.30,.22,wob=.18,seed=40+k+9*q))
    p=[(x+.5,y-11.5*(.55+.45*np.sin(np.pi*min(j/(len(lo)-1)*.9+.05,1)))) for j,(x,y) in enumerate(lo)]; add('bag',crease(M(p),1.9,.30,.45,seed=60+q))
    add('glab',crease(M([(7.2,13),(8.6,20),(8.2,27),(6.6,34)]),1.25,.3,.35,seed=70+q))
    cr=X['c_crease'][:,:2]; add('hood',crease(M([(x,y+2.6) for x,y in cr]),.9,.3,.2,wob=.15,seed=80+q))
for k,(y,h,am) in enumerate(((36.5,4.5,.7),(44.,4.,1.),(52.,3.,.9),(60.,2.,.55))):
    x=np.linspace(-47+3*k,47-3*k,13); p=[(a,y+h*np.cos(a/47*1.35)-h*.4+.55*rng.normal()) for a in x]; am2=am; add('fore',am2*crease(p,1.15,.22,.30,wob=.35,seed=90+k))
def neckline(y0,dy,am,w):
    m=(V[:,1]<-104); a=np.arctan2(V[:,0],V[:,2]+70); yy=y0+dy*np.cos(a*1.0)+.8*np.sin(a*3.1+y0); q=(V[:,1]-yy)/w; return m*am*(-np.exp(-q**2)+.3*np.exp(-((np.abs(q)-1.8)/.8)**2))*np.clip(np.cos(a*.62),0,1)
add('neck',neckline(-128,-9,.45,2.0)+neckline(-146,-5,.55,2.2))
# break lines up so they do not read as drawn
from groom import noise3
br=np.clip(.72+1.5*noise3(V,9.,21,2),.15,1.25); 
for g in('fore','crow','under','neck'): G[g]=G[g]*br
np.savez('work/wrinkles.npz',names=np.array(list(G)),W=np.stack([G[g] for g in G],1).astype(np.float32)); print({g:(round(float(G[g].min()),2),round(float(G[g].max()),2)) for g in G})
