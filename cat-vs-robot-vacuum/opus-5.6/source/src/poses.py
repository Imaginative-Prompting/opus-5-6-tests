"""Pose library and pose-to-pose acting on top of Take. A pose is written in the cat's own frame (cm, heading +x, hips at 0) and placed in the world."""
import numpy as np
import catrig as cr
from catskel import *
from catmotion import Take, LEGS, GZ, smooth, keyf
RB=dict(LF=(FBALL[0],FBALL[1]),RF=(FBALL[0],-FBALL[1]),LH=(HBALL[0],HBALL[1]),RH=(HBALL[0],-HBALL[1]))
def P(LF=None,RF=None,LH=None,RH=None,F=None,H=None,**c):
    """feet: (dx,dy_out,dz,{opts}) offsets from the square stand. F / H set both front or hind feet"""
    ft={}
    for l,v in dict(LF=LF or F,RF=RF or F,LH=LH or H,RH=RH or H).items(): v=v or (0,0,0); ft[l]=(tuple(v[:3])+(0,)*(3-len([q for q in v if not isinstance(q,dict)])),next((q for q in v if isinstance(q,dict)),{}))
    return dict(c=c,ft=ft)
def mod(p,**k):
    """copy of a pose with changes"""
    q=dict(c=dict(p['c']),ft=dict(p['ft']))
    for a,v in k.items():
        if a in LEGS or a in ('F','H'):
            for l in (LEGS if a not in ('F','H') else [x for x in LEGS if x[1]==a]):
                if a in ('F','H') or l==a: q['ft'][l]=(tuple(v[:3]),next((z for z in v if isinstance(z,dict)),{}))
        else: q['c'][a]=v
    return q
flat=dict(mt=-72,kout=14); lie=dict(tilt=-42,plant=1,eout=16)
PO={}
PO['stand']=P(z=19.6)
PO['loaf']=P(z=7.4,pitch=1,arch=30,npitch=6,hpitch=0,tup=-34,tscurl=200,tside=34,tcurl=10,F=(3.6,-1.2,0,dict(tilt=-42,plant=1,eout=14)),H=(8.4,1.6,0,flat),lidu=.75,lidl=.7)
PO['sleep']=mod(PO['loaf'],npitch=-50,hpitch=-14,hroll=10,lidu=0,lidl=0,nyaw=10,F=(6.0,-.4,0,lie),earL=18,earR=18,z=7.0)
PO['sphinx']=mod(PO['loaf'],npitch=16,F=(6.5,-.3,0,lie),z=7.4,arch=26,pitch=4)
PO['sit']=P(z=6.8,pitch=47,arch=46,npitch=24,hpitch=-2,tup=-40,tcurl=30,tside=30,tscurl=190,F=(-11.0,-.8,0),H=(8.6,1.2,0,flat),lidu=.9,lidl=.9)
PO['crouch']=P(z=9.5,arch=22,pitch=3,npitch=-6,tup=-14,F=(1,0,0),H=(4.5,.4,0,dict(kout=12)),lidu=1,lidl=1)
PO['sniff']=P(z=17.6,arch=8,pitch=-7,npitch=-18,hpitch=-14,tup=-22,tcurl=16,F=(1.5,0,0),H=(1.5,0,0),lidu=.9,lidl=.85,wh=22,earL=-8,earR=-8)
PO['pawup']=mod(PO['stand'],z=18.6,pitch=2,RF=(4.0,-.6,8.5,dict(fold=62,toe=20)),npitch=4,hpitch=-10)
PO['tap']=mod(PO['stand'],z=17.8,pitch=0,arch=6,RF=(13.0,-1.2,9.5,dict(fold=6,toe=-6,tilt=-18)),npitch=-2,hpitch=-20,F0=0)
PO['lick']=mod(PO['sit'],npitch=2,hpitch=-38,hroll=18,nyaw=-12,hyaw=-14,pitch=50,RF=(-1.5,-2.6,24.5,dict(fold=96,toe=24)),jaw=9,lidu=.25,lidl=.5)
PO['arch']=P(z=23.6,arch=92,tup=116,tcurl=-68,npitch=10,hpitch=4,jaw=26,eflatL=.9,eflatR=.9,puff=1,puffb=1,snarl=1,lidu=.95,lidl=.75,pupil=.9,claw=1,wh=-12,F=(-8.5,.3,0),H=(4,.2,0))
PO['rear']=P(z=16.5,pitch=66,arch=12,npitch=-34,hpitch=-6,tup=-46,tcurl=-10,tscurl=60,LF=(-9,.6,30,dict(fold=36,toe=10)),RF=(-3,.2,37,dict(fold=0,toe=-10)),H=(6.5,1.0,0,dict(mt=-58)),claw=1,eflatL=.6,eflatR=.6,jaw=10,pupil=.85)
PO['defend']=P(z=11.5,pitch=6,arch=52,npitch=2,hpitch=6,tup=-30,tcurl=26,puff=.75,puffb=1,snarl=1,jaw=24,eflatL=1,eflatR=1,F=(-4.5,.6,0),H=(6,1,0),claw=1,pupil=.95,wh=-14,lidu=.9,lidl=.7)
PO['launch']=P(z=9.0,pitch=16,arch=28,npitch=10,hpitch=8,tup=-10,F=(2.5,0,0),H=(8.0,.6,0,dict(mt=-46)),pupil=.8,lidu=1,lidl=1,wh=10)
PO['leap']=P(z=30,pitch=22,arch=-20,npitch=-14,hpitch=4,tup=6,tcurl=-12,LF=(13,0,17,dict(fold=14)),RF=(10,0,19,dict(fold=30)),LH=(-15,0,8,dict(mt=60,toe=30)),RH=(-13,0,7,dict(mt=58,toe=30)),lidu=1,lidl=1,pupil=.8,claw=.6)
PO['reach']=P(z=26,pitch=-26,arch=-6,npitch=20,hpitch=-14,tup=40,tcurl=-20,LF=(6,0,-2,dict(fold=0)),RF=(3.5,0,0,dict(fold=8)),LH=(-7,0,14,dict(mt=40,toe=20)),RH=(-5,0,12,dict(mt=30,toe=20)),lidu=1,lidl=1)
PO['land']=P(z=19.5,pitch=-24,arch=40,npitch=18,hpitch=-4,tup=50,tcurl=-26,F=(0,.3,0),LH=(3,0,7,dict(mt=20,toe=16)),RH=(5,0,6,dict(mt=16,toe=16)))
PO['cling']=P(z=11,pitch=4,arch=26,npitch=-16,hpitch=-26,tup=30,tcurl=-26,F=(4,2.2,0,dict(tilt=-24)),H=(5,1.8,0,dict(mt=-50)),claw=1,jaw=20,eflatL=1,eflatR=1,puff=.6,puffb=.9,snarl=.8,lidu=.7,lidl=.7)
PO['wiggle']=P(z=12.8,pitch=-14,arch=30,npitch=14,hpitch=4,tup=-6,tcurl=20,F=(2.5,.2,0,dict(eout=8)),H=(5.0,.6,0),pupil=1,lidu=1,lidl=1,earL=-6,earR=-6,wh=16)
def world(l,p,x=0,y=0,yaw=0,z0=0):
    (dx,dy,dz),o=p['ft'][l]; sd=1 if l[0]=='L' else -1; q=np.array([RB[l][0]+dx,RB[l][1]+sd*dy,0]); a=np.radians(yaw); return np.array([x,y,z0])+cr.Rz(a)@q+np.array([0,0,GZ+dz]),dict(o),dz
def static(p,x=0,y=0,yaw=0,z0=0):
    """(controls, feet) for one frame"""
    c=dict(p['c']); c.pop('F0',None); c.update(x=x,y=y,yaw=yaw,z=c.get('z',19.8)+z0,floor=z0); ft={}
    for l in LEGS: q,o,dz=world(l,p,x,y,yaw,z0); o.setdefault('plant',1 if dz<.5 else 0); ft[l]=dict(p=q,yaw=yaw,**o)
    return c,ft
class Actor(Take):
    """dope sheet: call put(t,pose,...) in order, then done()"""
    def __init__(s,T,hz=120): super().__init__(T,hz); s.kk={}; s.fk={l:[] for l in LEGS}
    def ch(s,t,**k):
        for n,v in k.items(): s.kk.setdefault(n,[]).append((float(t),float(v)))
        return s
    def put(s,t,p,x=0,y=0,yaw=0,z0=0,feet=True,only=None,**over):
        """key a whole pose at time t"""
        c={**{k:0.0 for k in ('pitch','arch','bend','twist','roll','nyaw','npitch','hyaw','hpitch','hroll','jaw','eflatL','eflatR','snarl','puff','puffb','claw','tcurl','tside','tscurl','ttip')},**p['c'],**over}; c.pop('F0',None); c.setdefault('z',19.8); c['z']+=z0; c.update(x=x,y=y,yaw=yaw,floor=z0); s.ch(t,**{k:v for k,v in c.items() if only is None or k in only})
        if feet:
            for l in LEGS:
                q,o,dz=world(l,p,x,y,yaw,z0); s.fk[l].append(dict(t=float(t),p=q,yaw=yaw,air=dz>.5 or o.pop('air',False),o=o))
        return s
    def gaze(s,target,a=0,b=1e9,fi=.25,fo=.25,lag=.09,neck=.5,ymax=92,pmin=-58,pmax=62,pneck=.4,tilt=None):
        """head and eyes follow target(t) in world cm; the eyes get there first. call after done()"""
        from scipy.ndimage import gaussian_filter1d
        w=s.win(a,b,fi,fo); O=cr.RH['neck1']-cr.RH['spine4']; Y=np.zeros(s.n); X=np.zeros(s.n)
        for i in range(s.n):
            b_=s.C[i]+s.RC[i]@O; q=np.asarray(target(s.t[i]),float)-b_-np.array([0,0,4.]); Y[i]=np.degrees(np.arctan2(q[1],q[0]))-s.c['yaw'][i]; X[i]=np.degrees(np.arctan2(q[2],np.hypot(q[0],q[1])))
        Y=np.degrees(np.unwrap(np.radians(Y))); Y=Y-360*np.round(Y[int(np.clip((max(a,0)+min(b,s.T))/2*s.hz,0,s.n-1))]/360); X=np.clip(X,pmin,pmax); Yh=gaussian_filter1d(np.clip(Y,-ymax,ymax),lag*s.hz,mode='nearest'); Xh=gaussian_filter1d(X,lag*s.hz,mode='nearest'); d=int(.05*s.hz); lagd=lambda v: np.r_[np.full(d,v[0]),v[:-d]]
        Yh,Xh=lagd(Yh),lagd(Xh); c=s.c; c['hyaw']=c['hyaw']*(1-w)+w*Yh; c['nyaw']=c['nyaw']*(1-w)+w*Yh*neck; c['hpitch']=c['hpitch']*(1-w)+w*Xh; c['npitch']=c['npitch']+w*Xh*pneck; c['gx']=c['gx']*(1-w)+w*np.clip(Y-Yh,-26,26); c['gy']=c['gy']*(1-w)+w*np.clip(X-Xh,-16,16); return s
    def step(s,l,t0,t1,p,yaw=None,lift=3.2,**o): 
        """move one paw between poses: leave at t0, land at t1 on p (cm, world)"""
        p=np.asarray(p,float); s.fk[l].append(dict(t=t1,p=p,yaw=yaw,air=False,o=o,t0=t0,lift=lift)); return s
    def done(s,lift=3.0,stag=None,sm=.02,kinds={}):
        for n,k in s.kk.items(): s.key(n,sorted(k),sm=sm,kind=kinds.get(n,'pchip'))
        s.trunk(); stag=stag or dict(LH=0,LF=.12,RH=.42,RF=.55)
        for l in LEGS:
            K=sorted(s.fk[l],key=lambda q:q['t']); F=l[1]=='F'
            for i,k in enumerate(K):
                a=K[i-1] if i else None; k['o']={q:v for q,v in k['o'].items() if q not in ('plant','air')}
                if a is not None and not a['air'] and not k['air'] and np.linalg.norm(a['p']-k['p'])>.35:
                    T=k['t']-a['t']; t0=k.get('t0',a['t']+T*stag[l]*.8 if T>.45 else a['t']+T*.05); t1=k['t'] if 't0' in k else min(k['t'],t0+max(.14,min(.30,T*.45)))
                    s.knot(l,t0,a['p'],flow=False,plant=1,yaw=a['yaw'],**a['o']); s.swing(l,t0,t1,dict(p=a['p']),dict(p=k['p']),k.get('lift',lift),70 if F else 26,a['yaw'] or 0,k['yaw'] or 0); s.knot(l,t1,k['p'],flow=False,plant=1,yaw=k['yaw'],**k['o'])
                    if t1<k['t']-1e-4: s.knot(l,k['t'],k['p'],flow=False,plant=1,yaw=k['yaw'],**k['o'])
                else: s.knot(l,k['t'],k['p'],flow=k['air'],plant=0 if k['air'] else 1,yaw=k['yaw'],**k['o'])
        return s
if __name__=='__main__':
    import sys, prev, raster; from PIL import Image
    names=sys.argv[1].split(',') if len(sys.argv)>1 else [n for n in PO if n!='stand']; b=prev.baker(); ims=[]
    for n in names:
        fr=static(PO[n]); x,bi,e,_=b.pose(*fr); M=[(x*100,b.pF,b.pC),(bi*100,b.bF,(.95,.9,.85)),(e*100,b.eF,(.15,.28,.08)),prev.ground(0,-60,80)]; zc=13 if fr[0]['z']<22 else 24
        ims+=[prev.label(raster.render(M,(8,-130,zc+6),(8,0,zc),fov=30,W=400,H=250,light=(.1,-.6,.8)),n),raster.render(M,(95,-75,zc+16),(10,0,zc),fov=30,W=400,H=250,light=(.5,-.5,.8))]
    Image.fromarray(raster.grid(ims,6)).save('test/poses.png')
