"""The reunion as one continuous take. Action time in seconds; world in cm. See NOTES.md for the layout."""
import numpy as np, math, os, rig as K, hugpose as HP, settle as ST, hand as HD
from scipy.interpolate import PchipInterpolator, Akima1DInterpolator
from scipy.ndimage import gaussian_filter1d
HZ=120; T0,T1=-0.6,25.0; TG=np.arange(int(round((T1-T0)*HZ))+1)/HZ+T0
TC=9.35            # chests meet
def track(keys,sig=0.05,kind='pchip'):
    t=np.array([k[0] for k in keys],float); v=np.array([np.atleast_1d(np.asarray(k[1],float)) for k in keys]); f=(PchipInterpolator if kind=='pchip' or len(t)<5 else Akima1DInterpolator)(t,v,axis=0); a=f(np.clip(TG,t[0],t[-1]))
    return gaussian_filter1d(a,sig*HZ,axis=0,mode='nearest') if sig else a
def at(a,t):
    x=np.clip((t-T0)*HZ,0,len(a)-1.0001); i=int(x); return a[i]*(1-(x-i))+a[i+1]*(x-i)
def sm(x): x=np.clip(x,0,1); return x*x*(3-2*x)
def foot_pose(b,x,y,yaw,pitch):
    """ankle from the flat ground point (x,y); pitch>0 toes up about the heel, <0 heel up about the ball"""
    h=b.rest[K.JI['ftL']][2]; k=b.k; ball=np.array([0,-13.2*k,0]); heel=np.array([0,5.2*k,0]); A=np.array([0,0,h]); c=ball if pitch<0 else heel; p=np.array([x,y,0.0])+K.rz(yaw)@(c+K.rx(-pitch)@(A-c))
    return p,(-pitch if pitch<0 else 0.0)
class Gait:
    """steps: per foot list of (t_down,t_up,x,y,yaw,run) stances"""
    def __init__(s,b,steps,extra=None): s.b=b; s.st=steps; s.extra=extra or {}
    def foot(s,q,t):
        S=s.st[q]; ex=at(s.extra[q],t)[0] if q in s.extra else 0.0
        for i,(td,tu,x,y,yaw,run) in enumerate(S):
            if t<=tu:
                if t>=td or i==0:
                    u=(t-td)/(tu-td) if tu-td<3 else (0.5 if t<tu-0.35 else 0.5+0.5*(t-(tu-0.35))/0.35); p=0.0
                    if tu-td<3 and u<0.18: p=(4 if run else 15)*(1-sm(u/0.18))
                    if u>0.55: p=-(46 if run else 32)*sm((u-0.55)/0.45)**1.2
                    if tu>90: p=0.0
                    p=p+ex; P,toe=foot_pose(s.b,x,y,yaw,p); return dict(p=P,yaw=yaw,pitch=p,toe=toe,down=True)
                a=S[i-1]; u=(t-a[1])/(td-a[1]); e=sm(u)*0.55+u*0.45; r=max(run,a[5]) if np.hypot(x-a[2],y-a[3])>30 else 0; yw=a[4]+(yaw-a[4])*e; p0=-(46 if a[5] else 32)*(1 if np.hypot(x-a[2],y-a[3])>30 else 0.55); p1=(4 if run else 15) if S[i][1]-S[i][0]<3 else 2.0
                A,_=foot_pose(s.b,a[2],a[3],a[4],p0+ex); B,_=foot_pose(s.b,x,y,yaw,p1+ex); d=np.hypot(x-a[2],y-a[3]); lift=(3.2+0.022*d if not r else 16+0.09*d)*min(1,d/22+0.35); P=A+(B-A)*e; P[2]+=lift*math.sin(math.pi*min(1,u**0.85))*(1.0 if not r else 1.15); p=p0*(1-u)**1.5*(1+(0.7 if r else 0.12)*math.sin(math.pi*u))+p1*u**3+ex; return dict(p=P,yaw=yw,pitch=p,toe=max(0,-p)*0.3*(1-u),down=False)
        a=S[-1]; P,toe=foot_pose(s.b,a[2],a[3],a[4],ex); return dict(p=P,yaw=a[4],pitch=ex,toe=toe,down=True)
    def cyc(s,amp,sig=0.055):
        """+1 at left foot landing, -1 at right landing, 0 when standing; scaled by amp(t)"""
        k=[(T0-3,0)]; ev=sorted([(x[0],1) for x in s.st['L'][1:]]+[(x[0],-1) for x in s.st['R'][1:]]); 
        k=[(ev[0][0]-0.6,0)]+ev+[(ev[-1][0]+0.7,0)]; out=[k[0]]
        for a,b in zip(k[:-1],k[1:]):
            if b[0]-a[0]>1.0: out+= [(a[0]+0.5,0),(b[0]-0.45,0)]
            out.append(b)
        return track(out,sig)[:,0]*amp
    def rootz(s,rx_,ry_,yaw,nom):
        b=s.b; hipw=b.rest[K.JI['thL']][0]; dz=b.rest[0][2]-b.rest[K.JI['thL']][2]; Lm=0.992*(b.thl+b.shl); z=nom.copy()
        for i,t in enumerate(TG):
            for sd,q in ((1,'L'),(-1,'R')):
                f=s.foot(q,t)
                if not f['down']: continue
                h=np.array([rx_[i],ry_[i]])+(K.rz(yaw[i])@np.array([sd*hipw,0,0]))[:2]; d2=((f['p'][:2]-h)**2).sum(); z[i]=min(z[i],f['p'][2]+math.sqrt(max(Lm*Lm-d2,400))+dz)
        return gaussian_filter1d(z,0.05*HZ,mode='nearest')
BIG=99.0
# ------------------------------------------------------------------ NORA walks in, stops, runs
NS=dict(R=[(-0.75,-0.10,-5.0,833,-4,0),(0.29,0.94,-5.0,713,-4,0),(1.33,1.98,-5.0,593,-4,0),(2.39,3.10,-5.5,476,-4,0),(3.58,7.96,-8.0,400,-6,0),(8.32,8.57,-4.0,262,-2,1),(8.98,9.22,-4.0,64,-2,1),(9.74,BIG,-8.0,25,-6,0)],
        L=[(-0.23,0.42,5.0,773,4,0),(0.81,1.46,5.0,653,4,0),(1.85,2.52,5.0,533,4,0),(2.96,3.75,5.5,428,4,0),(4.15,7.50,8.5,396,8,0),(7.92,8.24,4.0,342,2,1),(8.66,8.90,4.0,160,2,1),(9.30,10.32,7.0,18,4,1),(10.60,BIG,8.5,17,8,0)])
NG=Gait(K.NORA,NS,dict(L=track([(9.3,0),(9.5,-20),(9.9,-30),(11.0,-27),(12.4,-9),(13.6,-5),(14.8,-20),(16.2,-16),(18,-3),(25,0)],0.08),R=track([(9.3,0),(9.7,-28),(11.0,-28),(12.4,-12),(13.6,-8),(14.8,-22),(16.2,-18),(18,-5),(25,0)],0.08)))
# ------------------------------------------------------------------ PAPA waits, two steps, braces
PS=dict(L=[(-9,8.72,-10.5,-66,187,0),(9.18,BIG,-9.5,-8,187,0)],R=[(-9,8.15,10.0,-70,172,0),(8.62,9.50,9.5,-36,172,0),(9.80,11.55,14.0,-49,166,0),(11.95,BIG,12.5,-32,168,0)])
PG=Gait(K.PAPA,PS)
R=np.random.default_rng(3)
def drift(amp,f,seed):
    r=np.random.default_rng(seed); return amp*sum(np.sin(TG*2*np.pi*f*q+r.random()*6.28)/w for q,w in ((1,1),(1.73,1.7),(2.9,3)))[:,None]
def build_raw():
    """channel arrays on the 120 Hz grid for both, before contact solving"""
    N={};P={}
    # ---- NORA root
    ny=track([(-0.6,853),(-.42,833),(.10,773),(.61,713),(1.13,653),(1.65,593),(2.18,533),(2.74,476),(3.35,431),(3.95,404),(4.6,398),(7.15,398),(7.5,392),(7.78,370),(8.07,336),(8.44,256),(8.77,154),(9.10,58),(9.35,21),(9.58,3.5),(9.95,5.5),(10.5,10.4),(12,9.8),(25,9.8)],0.03,'pchip')[:,0]
    nx=track([(-0.6,0),(3.5,0),(4.2,1.5),(5.4,-1.5),(6.6,1.0),(7.3,-3.0),(8.1,1.0),(9.1,0),(9.35,0.5),(9.7,-1.0),(25,-1.0)],0.10)[:,0]+NG.cyc(track([(0,1.6),(7.4,1.6),(8,1.0),(9.2,0.8),(9.5,0)])[:,0],0.09)*np.r_[1.0]
    amp=track([(-1,1),(3.3,.8),(4.0,0.3),(7.4,0.4),(8.0,1.5),(9.0,1.5),(9.35,0.5),(9.7,0)])[:,0]; cy=NG.cyc(1.0)
    N['ryaw']=-5.0*cy*amp+track([(-1,0),(9.3,0),(9.6,3),(10.4,0),(12.0,-3),(14.0,3),(16.5,-2),(20,1),(25,0)],0.15)[:,0]
    N['rroll']=track([(-1,0),(25,0)])[:,0]-2.6*np.roll(cy,int(0.2*HZ))*amp
    N['rpitch']=track([(-1,2),(3.5,2),(4.3,0),(7.2,0),(7.7,7),(8.4,10),(9.1,8),(9.35,7),(9.6,8),(10.5,4),(12,3),(25,3)],0.06)[:,0]
    nom=np.full(len(TG),K.NORA.rest[0][2]-1.0)+track([(-1,0),(7.3,0),(7.6,-1.5),(8.07,-5.5),(8.24,-2.5),(8.44,-6),(8.6,-2.5),(8.77,-6),(8.95,-2.5),(9.12,-5.5),(9.35,-1),(9.6,2.5),(11.0,3.5),(12.6,0.5),(13.6,-0.5),(14.8,2.0),(16.4,1.5),(18,-0.3),(25,-0.5)],0.035)[:,0]
    nz=NG.rootz(nx,ny,N['ryaw'],nom); N['root']=np.c_[nx,ny,nz]
    N['sp']=np.c_[track([(-1,5),(3.4,6),(4.4,1),(6.2,-1),(7.3,4),(8.0,12),(9.0,10),(9.35,6),(9.6,4),(10.5,3),(25,4)],0.07)[:,0], 9.0*cy*amp*1.0+track([(-1,0),(9.3,0),(9.6,-3),(25,-3)],0.1)[:,0], track([(-1,0),(9.3,0),(9.6,3),(25,3)],0.1)[:,0]]
    N['nk']=track([(-1,(10,0,0)),(1.9,(12,0,0)),(2.7,(4,4,0)),(3.4,(3,-6,0)),(4.3,(3,0,0)),(6.0,(5,0,2)),(7.3,(2,0,3)),(8.2,(-6,0,0)),(9.15,(-3,0,6)),(9.4,(3,-2,13)),(9.7,(6,-4,15)),(25,(7,-4,15))],0.08)
    N['hd']=track([(-1,(9,3,0)),(1.9,(12,4,0)),(2.6,(-2,14,0)),(3.3,(-2,-13,0)),(3.9,(-1,-2,0)),(4.4,(-3,0,0)),(5.6,(1,0,3)),(6.6,(5,0,4)),(7.3,(0,0,2)),(8.2,(-6,0,0)),(9.15,(-6,3,3)),(9.45,(-3,9,5)),(9.9,(3,13,5)),(11,(4,12,6)),(13,(6,14,6)),(15,(9,15,7)),(18,(5,12,6)),(25,(4,12,6))],0.09)
    sob=lambda t0,a:a*np.exp(-((TG-t0)/0.07)**2)
    shr=sum(sob(t,a) for t,a in ((10.95,3.5),(11.3,2.6),(11.62,1.8),(13.9,3.2),(14.22,2.4),(14.5,1.5),(17.1,1.6)))
    br=np.sin(TG*2*np.pi*0.27+1.0); N['br']=br
    N['clL']=np.c_[track([(-1,1),(6,2),(8,3),(9.3,8),(9.7,8),(25,6)])[:,0]+shr+0.8*br, track([(-1,0),(8,2),(9.2,10),(9.7,12),(25,12)])[:,0]]; N['clR']=np.c_[track([(-1,-1),(6.5,-1),(7,1),(8,3),(9.3,6),(9.7,5),(25,4)])[:,0]+shr+0.8*br, track([(-1,-6),(6.5,-6),(8,2),(9.2,10),(9.7,12),(25,12)])[:,0]]
    # ---- PAPA root
    py=track([(-1,-68),(7.6,-68),(8.15,-65),(8.5,-54),(8.85,-40),(9.18,-24),(9.35,-19),(9.60,-25.5),(9.95,-21),(10.5,-15),(25,-14.5)],0.035)[:,0]
    px=track([(-1,0.5),(1.6,-2.2),(3.8,1.6),(6,0.0),(7.9,1.5),(8.35,-2.5),(8.9,2.5),(9.2,0),(9.6,1.0),(25,1.0)],0.12)[:,0]
    sway=track([(-1,0),(10.0,0),(11.4,-3.6),(13.1,3.8),(15.0,-3.0),(16.9,2.6),(19,-1.8),(21.5,1.4),(25,0)],0.22)[:,0]; sy=track([(-1,0),(10.4,0),(12.4,1.2),(14.4,-1.4),(17,0.8),(20,-.5),(25,0)],0.25)[:,0]
    amp2=track([(-1,0),(8.0,0),(8.4,1),(9.2,.8),(9.5,0)])[:,0]; c2=PG.cyc(1.0)
    P['ryaw']=180-4*c2*amp2+track([(-1,0),(1.5,2),(3.5,-2),(6,0),(9.3,0),(9.6,3),(10.4,0),(12.0,-3),(14.0,3),(16.5,-2),(20,1),(25,0)],0.15)[:,0]
    P['rroll']=-1.8*np.roll(c2,int(.2*HZ))*amp2+0.4*sway; N['rroll']=N['rroll']-0.4*sway
    P['rpitch']=track([(-1,2),(8,2),(8.6,5),(9.2,3),(9.4,-2),(9.62,-5),(10.0,0),(10.6,3),(25,3)],0.06)[:,0]
    nom=np.full(len(TG),K.PAPA.rest[0][2]-1.6)+track([(-1,0),(9.3,-1),(9.62,-4.5),(10.0,-2.5),(10.8,-1.2),(25,-1.5)],0.06)[:,0]
    pz=PG.rootz(px+sway,py+sy,P['ryaw'],nom); P['root']=np.c_[px+sway,py+sy,pz]; N['root'][:,0]+=sway; N['root'][:,1]+=sy
    P['sp']=np.c_[track([(-1,9),(3.9,9),(4.8,4),(7.6,3),(8.6,7),(9.2,5),(9.4,5),(9.65,8),(10.0,13),(10.8,14),(25,14)],0.08)[:,0]+0.5*br, 6*c2*amp2+track([(-1,0),(1.6,-3),(3.7,3),(5,0),(9.3,0),(9.7,4),(25,4)],.12)[:,0], track([(-1,1),(1.7,-1),(3.7,1),(9.3,0),(9.7,3),(25,3)],.12)[:,0]]
    P['nk']=track([(-1,(12,0,0)),(2.6,(14,3,0)),(3.6,(6,-2,0)),(4.6,(3,0,0)),(8.6,(4,0,0)),(9.2,(6,2,5)),(9.45,(10,4,12)),(9.8,(17,7,16)),(25,(18,8,16))],0.09)
    P['hd']=track([(-1,(12,0,2)),(1.4,(16,2,2)),(2.4,(18,-3,1)),(3.3,(4,2,0)),(4.6,(-3,0,0)),(6.2,(-2,0,-3)),(7.6,(-3,0,-2)),(8.7,(-2,0,0)),(9.2,(2,3,4)),(9.5,(6,9,8)),(9.9,(12,13,10)),(11,(13,14,10)),(13,(16,15,11)),(15,(13,13,9)),(18,(15,15,11)),(25,(13,14,10))],0.09)
    P['clL']=np.c_[track([(-1,1),(8.4,2),(9.2,9),(9.7,6),(25,5)])[:,0]+0.9*br+0.4*shr, track([(-1,4),(8.4,4),(9.2,8),(9.7,11),(25,11)])[:,0]]; P['clR']=np.c_[track([(-1,1),(8.4,2),(9.2,9),(9.7,8),(25,8)])[:,0]+0.9*br+0.4*shr, track([(-1,4),(8.4,4),(9.2,8),(9.7,12),(25,12)])[:,0]]
    P['sway']=np.c_[sway,sy]; return P,N
def arms(raw):
    """hand channels: swinging arms, props, then the wrap. World targets for the embrace move with the sway."""
    P,N=raw; Bp,Bn=K.PAPA,K.NORA; H=HP.hand_R; f,n=HP.hug(); A={}
    amp=track([(-1,1),(3.3,.8),(4.0,0.15),(7.4,0.2),(8.0,1.0),(9.0,1.0),(9.3,0.6)])[:,0]; cy=NG.cyc(1.0); run=track([(-1,0),(7.5,0),(8.0,1),(25,1)],0.1)[:,0]
    sw=lambda sd:(14*(1-run)+34*run)*(-sd)*cy*amp+4+6*run
    A['N','L','fk']=np.c_[sw(1),track([(-1,9),(8,14),(25,14)])[:,0],track([(-1,16),(5.0,20),(6.2,62),(7.0,46),(7.6,50),(8.1,82),(25,82)],0.12)[:,0],0*cy+8]; A['N','R','fk']=np.c_[sw(-1),track([(-1,9),(8,14),(25,14)])[:,0],track([(-1,12),(7.0,14),(8.1,82),(25,82)],0.1)[:,0],0*cy+8]
    # NORA: under his arms, round his back, spread, then clutch
    A['N','R','p']=track([(8.6,(-40,60,114)),(9.10,(-39,22,113)),(9.32,(-38,-10,115)),(9.48,(-32,-31,116)),(9.64,(-21,-41,116)),(9.80,(-14.5,-40.5,116)),(10.02,(-13.5,-33,116)),(10.6,(-14,-29,116)),(11.0,(-13.5,-29,118.5)),(14.5,(-13.5,-29,118.5)),(14.9,(-12.5,-29,121)),(25,(-12.5,-29,120.5))],0.03)
    A['N','L','p']=track([(8.6,(40,60,114)),(9.10,(39,22,113)),(9.34,(39,-9,113)),(9.52,(33,-31,113)),(9.70,(22.5,-41,112)),(9.86,(16.5,-40.5,112)),(10.08,(16,-33,112)),(10.6,(16,-29,112)),(25,(16,-29,113))],0.03)
    A['N','R','w']=track([(8.55,0),(9.15,1),(25,1)],0.05)[:,0]; A['N','L','w']=track([(8.6,0),(9.2,1),(25,1)],0.05)[:,0]
    A['N','R','pole']=track([(8.6,(-1,.2,-.5)),(9.4,(-.85,.2,-.8)),(25,(-.75,.1,-1))]); A['N','L','pole']=track([(8.6,(1,.2,-.5)),(9.4,(.85,.2,-.8)),(25,(.75,.1,-1))])
    A['N','R','R']=[(8.6,H(Bn,'R',(.15,-1,.1),(1,.1,0))),(9.35,H(Bn,'R',(.25,-1,.2),(.95,.3,0))),(9.56,H(Bn,'R',(.75,-.62,.3),(.62,.75,0))),(9.78,H(Bn,'R',(.88,-.16,.42),(.12,1,.08))),(10.02,H(Bn,'R',(.80,-.02,.52),(0,1,.08))),(25,H(Bn,'R',(.80,0,.58),(0,1,.08)))]
    A['N','L','R']=[(8.6,H(Bn,'L',(-.15,-1,.1),(-1,.1,0))),(9.38,H(Bn,'L',(-.25,-1,.15),(-.95,.3,0))),(9.60,H(Bn,'L',(-.75,-.62,.25),(-.62,.75,0))),(9.84,H(Bn,'L',(-.90,-.16,.35),(-.12,1,0))),(10.08,H(Bn,'L',(-.86,-.02,.45),(0,1,0))),(25,H(Bn,'L',(-.86,0,.50),(0,1,0)))]
    # PAPA: opens, closes over her shoulders; right hand climbs to the back of her head
    A['P','L','fk']=np.c_[4-8*PG.cyc(1.0)*0.4,0*cy+12,0*cy+30,0*cy+6]; A['P','R','fk']=np.c_[4+8*PG.cyc(1.0)*0.4,0*cy+12,0*cy+26,0*cy+6]
    A['P','R','p']=track([(8.2,(26,-48,104)),(8.75,(40,-22,120)),(9.15,(45,4,134)),(9.34,(40,17,134)),(9.50,(31,24,131)),(9.66,(21.5,27.5,128)),(9.84,(16,27.5,126)),(10.2,(15,27,127)),(10.7,(17,25,136)),(11.2,(17.5,21.5,143.5)),(13.4,(17.5,21.5,143.5)),(13.9,(17.0,21.5,146)),(25,(17.0,21.5,145.5))],0.035)
    A['P','L','p']=track([(8.2,(-26,-48,104)),(8.75,(-42,-22,118)),(9.15,(-46,4,131)),(9.36,(-40,16,131)),(9.54,(-31,24,129)),(9.70,(-22,28,126)),(9.90,(-16.5,27.5,124)),(10.4,(-15.5,26.5,123)),(25,(-15.5,26,122.5))],0.035)
    A['P','R','w']=track([(8.05,0),(8.7,1),(25,1)],0.06)[:,0]; A['P','L','w']=A['P','R','w']
    A['P','R','pole']=track([(8.2,(1,0,-.5)),(9.3,(1,.1,-.35)),(9.8,(.85,.1,-.8)),(25,(.8,.1,-.95))]); A['P','L','pole']=track([(8.2,(-1,0,-.5)),(9.3,(-1,.1,-.2)),(9.8,(-1,.05,-.25)),(25,(-1,0,-.35))])
    A['P','R','R']=[(8.2,H(Bp,'R',(.35,.7,.2),(-1,.2,.1))),(9.15,H(Bp,'R',(.10,1,.15),(-1,.1,0))),(9.50,H(Bp,'R',(-.60,.75,.1),(-.7,-.65,0))),(9.80,H(Bp,'R',(-.95,.08,.25),(-.05,-1,0))),(10.5,H(Bp,'R',(-.80,.06,.60),(-.1,-1,.05))),(11.2,H(Bp,'R',(-.40,.12,.90),(-.15,-1,.10))),(25,H(Bp,'R',(-.40,.12,.90),(-.15,-1,.10)))]
    A['P','L','R']=[(8.2,H(Bp,'L',(-.35,.7,.2),(1,.2,.1))),(9.15,H(Bp,'L',(-.10,1,.10),(1,.1,0))),(9.54,H(Bp,'L',(.60,.75,.05),(.7,-.65,0))),(9.84,H(Bp,'L',(.97,.10,.10),(.05,-1,0))),(25,H(Bp,'L',(.97,.10,.10),(.05,-1,0)))]
    return A
def rot_at(keys,t):
    if t<=keys[0][0]: return keys[0][1]
    for a,b in zip(keys[:-1],keys[1:]):
        if t<=b[0]: return K.slerpR(a[1],b[1],sm((t-a[0])/(b[0]-a[0])))
    return keys[-1][1]
RAW=None
def raw():
    global RAW
    if RAW is None: r=build_raw(); RAW=(r[0],r[1],arms(r))
    return RAW
SIGN=dict(c0=np.array([0,-29.0,0.5]))      # paper centre in PAPA's chest frame while waiting
def sign_frame(t,Rc,Pc):
    """paper centre + axes (right,up,normal towards the viewer) in the world while both hands hold it"""
    low=at(SIGNLOW,t)[0]; tilt=12+18*low; c=Pc+Rc@(SIGN['c0']+np.array([0,-1.0*low,-6.0*low])); ax=Rc@K.rx(90-tilt); return c,ax
SIGNLOW=track([(-1,.90),(1.0,.96),(2.6,1.0),(3.5,.95),(3.95,.88),(4.75,.03),(5.3,0),(6.2,0.02),(7.2,.22),(7.9,.5),(8.3,.62),(25,.62)],0.09)
def channels(who,t):
    P,N,A=raw(); src=P if who=='PAPA' else N; w='P' if who=='PAPA' else 'N'; G=PG if who=='PAPA' else NG
    c={k:(at(src[k],t) if src[k].ndim>1 else float(at(src[k][:,None],t)[0])) for k in ('root','ryaw','rpitch','rroll','sp','nk','hd','clL','clR')}; sw=at(P['sway'],t)
    for q in 'LR':
        p=at(A[w,q,'p'],t)+np.r_[sw,0]; ik=dict(p=p,pole=at(A[w,q,'pole'],t),R=rot_at(A[w,q,'R'],t)); c['h'+q]=dict(fk=tuple(at(A[w,q,'fk'],t)),ik=ik,w=float(at(A[w,q,'w'][:,None],t)[0])); f=G.foot(q,t); c['f'+q]=dict(p=f['p'],yaw=f['yaw'],pitch=f['pitch'],toe=f['toe'])
    return c
def hold_sign(c,t):
    """PAPA's hands on the paper edges until he lets go with the right"""
    wL=1-sm((t-8.25)/0.3); 
    if wL<=0 and t>8.6: return c
    R_,P_=K.Pose(K.PAPA).solve({**c,'hL':None,'hR':None}); ch=K.JI['chest']; cen,ax=sign_frame(t,R_[ch],P_[ch]); H=HP.hand_R
    for sd,q in ((1,'L'),(-1,'R')):
        fd=ax@np.array([-sd*.444,.156,.882]); pn=ax@np.array([-sd*.884,.086,-.46]); wr=cen+ax@np.array([sd*25.5,-6.0,-7.0]); h=dict(p=wr,pole=R_[ch]@np.array([sd*0.50,0.35,-1.0]),R=H(K.PAPA,q,fd,pn)); w=wL
        old=c['h'+q]; c['h'+q]=dict(fk=old['fk'],ik=h if w>=1 else dict(p=h['p']*w+old['ik']['p']*(1-w),pole=np.asarray(h['pole'])*w+np.asarray(old['ik']['pole'])*(1-w),R=K.slerpR(old['ik']['R'],h['R'],w)),w=max(w,old['w']))
    return c
CASE=dict(x=-30.0,drop=6.95)
def hold_case(c,t):
    """NORA's right hand trails the suitcase handle until she lets go"""
    w=1-sm((t-CASE['drop'])/0.22)
    if w<=0: return c
    r=c['root']; back=22 if t<3.5 else 22-10*sm((t-3.5)/0.8); p=np.array([r[0]-24.5,r[1]+back,77.0]); ik=dict(p=p,pole=(-0.5,1,-0.1),R=HP.hand_R(K.NORA,'R',(0.10,0.30,-1.0),(0.3,1.0,0.25))); old=c['hR']; c['hR']=dict(fk=old['fk'],ik=ik,w=w); return c
SET=None
def pose(who,t,settled=True):
    """solved transforms for one lead at action time t"""
    global SET
    c=channels(who,t); c=hold_sign(c,t) if who=='PAPA' else hold_case(c,t)
    if settled and t>TC-0.45:
        if SET is None and os.path.exists('work/settled.npz'): SET=dict(np.load('work/settled.npz'))
        if SET is not None:
            T=SET['t']; x=np.clip(np.interp(t,T,np.arange(len(T))),0,len(T)-1.0001); i=int(x); fr=x-i; D=SET[who][i]*(1-fr)+SET[who][i+1]*fr; w=sm((t-(TC-0.45))/0.25); c=apply(c,D*w)
    return K.Pose(K.PAPA if who=='PAPA' else K.NORA).solve(c),c
KEYS=['root','sp','nk','hd','clL','clR','hL.ik.p','hL.ik.pole','hR.ik.p','hR.ik.pole']
def apply(c,D):
    i=0
    for k in KEYS:
        q=k.split('.'); d=c
        for z in q[:-1]: d=d[z]
        v=np.asarray(d[q[-1]],float); d[q[-1]]=v+D[i:i+len(v)]; i+=len(v)
    return c
def solve_contact(t):
    """offsets that bring both bodies into contact distance at time t"""
    f=channels('PAPA',t); n=channels('NORA',t); f=hold_sign(f,t); g=lambda c:{**{k:c[k] for k in c if k[0]!='h' or k=='hd'},**{q:dict(p=np.asarray(c[q]['ik']['p'],float),pole=np.asarray(c[q]['ik']['pole'],float),R=c[q]['ik']['R']) for q in ('hL','hR')}}
    a,b=g(f),g(n); late=t>TC+0.62; pr=[('P','L'),('P','R'),('N','L'),('N','R')] if late else [('Z','Z')]; pr=pr if late else []
    ff,nn,M,Tm=ST.settle(a,b,reg=0.16 if late else 0.30,press=pr or [('P','L')][:0] or None if late else [],it=9)
    k2=[k.replace('.ik','') for k in KEYS]; return ST.flat(ff,k2)-ST.flat(a,k2),ST.flat(nn,k2)-ST.flat(b,k2),float(np.maximum(Tm-M,0).max())
