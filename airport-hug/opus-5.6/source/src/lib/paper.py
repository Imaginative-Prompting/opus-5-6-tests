"""The drawing as an object: held, swept round, pressed on her back, falling, lying on the floor. World cm; grid NU x NV, u to the picture's right, v up."""
import numpy as np, math, rig as K, perf as PF, cast, sim_common as SC
from scipy.ndimage import gaussian_filter, maximum_filter
NU,NV=43,31; UW,VH=21.0,14.85
u=np.linspace(-UW,UW,NU); v=np.linspace(-VH,VH,NV); U,Vv=np.meshgrid(u,v); 
T_REL=14.45; FLOOR=np.array([112.0,58.0,0.0]); FYAW=198.0          # where it comes to rest (picture up), and which way its top points
def uvgrid(): return np.stack([(U.ravel()/UW+1)/2,(Vv.ravel()/VH+1)/2],1)
def quads(): i=np.arange(NU*NV).reshape(NV,NU); return np.stack([i[:-1,:-1],i[:-1,1:],i[1:,1:],i[1:,:-1]],-1).reshape(-1,4)
def relief(t,amt=1.0,seed=0):
    """standing shape of an old folded sheet: creases at the halves, a lazy curl, loose corners"""
    w=-0.42*np.exp(-np.abs(U)/2.2)-0.34*np.exp(-np.abs(Vv)/2.0)+0.55*(np.abs(U)/UW)**1.3+0.10*np.sin(U/5.2+seed)+0.10*np.sin(Vv/3.7+U/9+seed*2); c=np.clip((np.abs(U)/UW+np.abs(Vv)/VH-1.35)/0.65,0,1); return amt*(w+0.9*c**2+0.06*np.sin(t*5.1+U/6)+0.05*np.sin(t*7.7+Vv/4))
_c={}
def held(t):
    (R,P),_=PF.pose('PAPA',t); ch=K.JI['chest']; c,ax=PF.sign_frame(t,R[ch],P[ch]); w=relief(t); g=0.55*np.exp(-((np.abs(U)-19)/5)**2-((Vv+5.5)/5)**2); return c+U[...,None]*ax[:,0]+Vv[...,None]*ax[:,1]+(w-g)[...,None]*ax[:,2]
def hand(t): (R,P),_=PF.pose('PAPA',t); h=K.JI['haL']; return R[h],P[h]
def swept(t):
    """pinched in his left hand while the arms open: the free part lags and flutters"""
    if 'rel' not in _c: R,p=hand(8.25); _c['rel']=(held(8.25)-p)@R
    R,p=hand(t); X=_c['rel']@R.T+p; k=((UW-U)/(2*UW))**1.6; b=PF.sm((t-8.3)/0.5); a,_=hand(t-0.10); lag=(p-hand(t-0.10)[1]); X=X-lag*(1.1*k*b)[...,None]; X[...,1]+=b*k*(6*np.sin(t*17+U/9)+3*np.sin(t*23+Vv/6)); X[...,2]-=b*k*7; return X
_s={}
def onback(t):
    """draped over the back of her coat under his left palm"""
    if 'sim' not in _s: _s['sim']=SC.Sim('hug')
    X=_s['sim'].cloth(t)['NORA'][0]; (R,P),_=PF.pose('NORA',t); ch=K.JI['chest']; f=R[ch]; o=P[ch]; L=(X-o)@f          # chest frame: +y is her back
    cx,cz=2.0,-12.0; h=0.7; nx,nz=74,58; x0,z0=cx-nx*h/2,cz-nz*h/2; m=(L[:,1]>2.0)&(np.abs(L[:,0]-cx)<nx*h/2-.4)&(np.abs(L[:,2]-cz)<nz*h/2-.4); G=np.full((nz,nx),-99.0); ix=((L[m,0]-x0)/h).astype(int); iz=((L[m,2]-z0)/h).astype(int); np.maximum.at(G,(iz,ix),L[m,1]); G=maximum_filter(G,5); lo=np.percentile(G[G>-50],20); G=np.where(G<-50,lo,G); G=np.maximum(gaussian_filter(G,3.6)+0.15,gaussian_filter(G,1.5)-0.1)+0.55
    rol=math.radians(-7+2.0*math.sin(t*1.3)); a=-U; b=Vv; px=cx+a*math.cos(rol)-b*math.sin(rol); pz=cz+a*math.sin(rol)+b*math.cos(rol); gx=np.clip((px-x0)/h,0,nx-1.001); gz=np.clip((pz-z0)/h,0,nz-1.001); i,j=gx.astype(int),gz.astype(int); fx,fz=gx-i,gz-j; Y=(G[j,i]*(1-fx)+G[j,i+1]*fx)*(1-fz)+(G[j+1,i]*(1-fx)+G[j+1,i+1]*fx)*fz
    # his palm and fingers press it in; between them it buckles
    (R1,P1),_=PF.pose('PAPA',t); import handplay as HP
    A,ra,B,rb,_g=HP.finger_caps('PAPA','L',HP.fingers('PAPA','L',t,(R1,P1),K.NORA.capsules(R,P)),(R1,P1)); A=(A-o)@f; B=(B-o)@f; wr=(P1[K.JI['haL']]-o)@f; A=np.vstack([A,wr]); B=np.vstack([B,A[3]]); ra=np.r_[ra,2.4]; rb=np.r_[rb,1.4]; prs=np.zeros_like(Y)
    for a_,r0,b_,r1 in zip(A,ra,B,rb):
        d=b_-a_; q=np.stack([px-a_[0],pz-a_[2]],-1); D=np.array([d[0],d[2]]); s=np.clip((q@D)/(D@D+1e-6),0,1); dist=np.linalg.norm(q-s[...,None]*D,axis=-1); r=r0+(r1-r0)*s; yb=a_[1]+d[1]*s-np.sqrt(np.maximum(r*r-np.minimum(dist,r)**2,0)); m=dist<r; Y=np.where(m,np.minimum(Y,yb-0.05),Y); prs=np.maximum(prs,np.exp(-(np.maximum(dist-r,0)/2.2)**2))
    grow=PF.sm((t-9.9)/1.6); cr=np.abs(np.sin(px*0.62+pz*0.38+1.0+0.5*np.sin(pz*.5)))*0.9+0.5*np.abs(np.sin(px*0.35-pz*0.8+2)); far=np.exp(-(np.maximum(np.hypot(px-wr[0]-7,pz-wr[2]),0)/13)**2); Y=Y+(1-prs)*(0.10+grow*far*cr*1.0)+0.35*np.clip((np.abs(U)/UW+np.abs(Vv)/VH-1.3),0,1)**2*4
    return np.stack([px,Y,pz],-1)@f.T+o
def lying():
    a=math.radians(FYAW); up=np.array([math.cos(a),math.sin(a),0]); rt=np.array([math.sin(a),-math.cos(a),0]); w=np.maximum(relief(0,0.9,1.0),0)+0.12; w=w+1.4*np.clip((U/UW*0.8+Vv/VH*0.7-0.95),0,1)**1.4*3; return FLOOR+U[...,None]*rt+Vv[...,None]*up+np.array([0,0,1.0])*w[...,None]
def falling(t):
    """slips from under his hand, side-slips twice, and lands"""
    a=onback(T_REL); c0=a.reshape(-1,3).mean(0); X0=a-c0; b=lying(); c1=b.reshape(-1,3).mean(0); s=t-T_REL; D=1.75; x=min(max(s/D,0),1)
    if x>=1: return b
    zt=c0[2]+(c1[2]-c0[2])*(0.30*x+0.70*x**1.6); sw=math.sin(x*math.pi*3.0)*(1-x)**0.6; ho=c0[:2]+(c1[:2]-c0[:2])*(x**0.85); dr=(c1[:2]-c0[:2]); dr=dr/np.linalg.norm(dr); c=np.r_[ho+dr*16*sw,zt+3.2*abs(math.cos(x*math.pi*3.0))*(1-x)]
    e=PF.sm(min(1,x*1.5)); f0=np.stack([K.n_(X0[NV//2,-1]-X0[NV//2,0]),K.n_(X0[-1,NU//2]-X0[0,NU//2])],1); g=np.stack([K.n_(b[NV//2,-1]-b[NV//2,0]),K.n_(b[-1,NU//2]-b[0,NU//2])],1); mk=lambda q:np.c_[q[:,0],K.n_(q[:,1]-q[:,0]*(q[:,0]@q[:,1])),np.cross(q[:,0],K.n_(q[:,1]-q[:,0]*(q[:,0]@q[:,1])))]; F0,F1=mk(f0),mk(g); F=K.slerpR(F0,F1,e); tilt=K.axang(np.r_[-dr[1],dr[0],0],-34*math.cos(x*math.pi*3.0)*(1-x)**0.8*min(1,x*5)); L=(X0@F0)*(1-e)+((b-c1)@F1)*e; L[...,2]+=1.6*math.sin(x*9)*(1-x)*((U/UW)**2-.33); return L@(tilt@F).T+c
def sheet(t,shot=''):
    if shot=='S21' or (shot=='S20'): return lying().reshape(-1,3)
    if t<=8.25: X=held(t)
    elif t<9.55: X=swept(t)
    elif t<=T_REL: X=onback(max(t,9.8))
    else: X=falling(t)
    return X.reshape(-1,3)
