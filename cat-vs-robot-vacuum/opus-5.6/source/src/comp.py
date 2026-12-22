"""From linear render to picture: light shafts and haze, dust motes, flour fog, bloom, film curve, grain, letterbox, titles."""
import numpy as np, json, os, sys, subprocess, glob, cv2
from numba import njit
import exr
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SUN=np.array([.25,-.85,-.43]); SUN=SUN/np.linalg.norm(SUN)
WIN=np.array([(-1.6,-.40),(-.30,.90),(1.0,2.2)]); WZ=(.35,2.35)
@njit(cache=True,fastmath=True,nogil=True)
def _march(Z,eye,Rx,Ru,Rf,tan,asp,BL,sunk,air,H,W,seed,steps,sun,WIN,door,doorC,out,fogc,fogr,fogd,fogn):
    """in-scattered sun per pixel. BL: per window (drop,tilt). returns brightness of lit air, and flour fog density"""
    s=.0425; wz0,wz1=.35,2.35; g=.55
    for j in range(H):
        for i in range(W):
            u=(2*(i+.5)/W-1)*tan; v=(1-2*(j+.5)/H)*tan/asp; dx=Rf[0]+u*Rx[0]+v*Ru[0]; dy=Rf[1]+u*Rx[1]+v*Ru[1]; dz=Rf[2]+u*Rx[2]+v*Ru[2]; L=np.sqrt(dx*dx+dy*dy+dz*dz); far=min(Z[j,i],9.5)*L; dx/=L; dy/=L; dz/=L
            h=52.9829189*((.06711056*(i+5.588238*seed)+.00583715*(j+5.588238*seed))%1.0); h=h%1.0; st=far/steps; mu=dx*sun[0]+dy*sun[1]+dz*sun[2]; ph=(1-g*g)/(1+g*g-2*g*mu)**1.5; acc=0.0; fd=0.0; dl=0.0
            for k in range(steps):
                t=(k+h)*st; x=eye[0]+dx*t; y=eye[1]+dy*t; z=eye[2]+dz*t
                if y<3.0 and z>0 and z<2.65:
                    q=(y-2.955)/sun[1]; xw=x-sun[0]*q; zw=z-sun[2]*q
                    if zw>wz0 and zw<wz1:
                        for w in range(3):
                            if xw>WIN[w,0] and xw<WIN[w,1]:
                                drop,ti=BL[w,0],BL[w,1]; zb=2.30-drop*1.955
                                if zw<zb: acc+=1.0
                                else:
                                    a=ti*np.pi/180; e=np.arctan2(sun[2],sun[1]); e=np.arctan(sun[2]/sun[1]); blk=.048*abs(np.sin(a+e))/np.cos(e)/s; f=max(0.0,1-blk); fr=((zw-2.30)/s)%1.0; bl=.10+.22*abs(q); lit=min(1.0,max(0.0,(f*.5-abs(fr-.5))/bl+.5)); acc+=lit*(1.0 if f>0 else 0.0)+(1-lit)*f*.0
                if door>0:   # soft daylight pouring in from the open door
                    if x>-4.2: ex=(x+4.2); wy=.55+ex*.16; wz=2.1+ex*.0; d1=abs(y+1.07)/wy; d2=z/wz; dl+=np.exp(-ex*.42)*max(0.0,1-d1**4)*max(0.0,1-d2**6)
                for m in range(fogc.shape[0]):
                    r2=(x-fogc[m,0])**2+(y-fogc[m,1])**2+((z-fogc[m,2])*1.25)**2; rr=fogr[m]*fogr[m]
                    if r2<rr*4:
                        n=np.sin(x*fogn*3.1+m+seed*.05)*np.sin(y*fogn*2.7+m*1.7)*np.sin(z*fogn*3.7+m*.6-seed*.07); fd+=fogd[m]*np.exp(-r2/rr*1.4)*(1+.75*n)*st
            out[j,i,0]=acc*st*ph*sunk*air; out[j,i,1]=fd; out[j,i,2]=dl*st*door
@njit(cache=True,fastmath=True,nogil=True)
def _blur(C,Z,V,TM,k,S,out,sz):
    """motion blur from motion vectors, as the time average a shutter sees. half the samples run along the pixel's own motion (what it sweeps over: itself, or what lies behind it once it has moved on),
    half along the strongest motion nearby (what sweeps over it). the two are laid over each other, so an edge ramps evenly from inside to outside. the tile lookup is jittered so tile edges never show"""
    H,W=Z.shape; h,w0=TM.shape[0],TM.shape[1]; n=S//2
    for y in range(H):
        for x in range(W):
            j=(52.9829189*((.06711056*x+.00583715*y)%1.0))%1.0; j2=(52.9829189*((.06711056*(x+47.1)+.00583715*(y+13.7))%1.0))%1.0
            ty=min(h-1,max(0,int((y+(j-.5)*k*.9)//k))); tx=min(w0-1,max(0,int((x+(j2-.5)*k*.9)//k))); vx,vy=TM[ty,tx,0],TM[ty,tx,1]; vn=np.sqrt(vx*vx+vy*vy); ax,ay=V[y,x,0],V[y,x,1]; an=np.sqrt(ax*ax+ay*ay)
            c0,c1,c2=C[y,x,0],C[y,x,1],C[y,x,2]
            if vn<.5 and an<.5: out[y,x,0]=c0; out[y,x,1]=c1; out[y,x,2]=c2; continue
            zx=Z[y,x]; r=g=b=0.0
            if an<.5: r,g,b=c0,c1,c2
            else:
                for i in range(n):
                    t=-1.0+2.0*(i+j)/n; X=int(np.floor(x+ax*t+.5)); Y=int(np.floor(y+ay*t+.5))
                    if X<0 or Y<0 or X>=W or Y>=H: r+=c0; g+=c1; b+=c2; continue
                    zy=Z[Y,X]; ex=sz*min(zx,zy); front=min(1.0,max(0.0,((zx-zy)/ex-.4)/.6)); a=1.0
                    if front>0:                                   # something nearer: it only counts if its own motion brings it here
                        bx,by=V[Y,X,0],V[Y,X,1]; ly=max(np.sqrt(bx*bx+by*by),.5); d=abs(t)*an; a=1-front*(1-min(1.0,max(0.0,(1.05*ly-d)/(.1*ly)))*abs(ax*bx+ay*by)/(an*ly))
                    r+=a*C[Y,X,0]+(1-a)*c0; g+=a*C[Y,X,1]+(1-a)*c1; b+=a*C[Y,X,2]+(1-a)*c2
                r/=n; g/=n; b/=n
            if vn>=.5:
                w=fr=fg=fb=0.0
                for i in range(n):
                    t=-1.0+2.0*(i+j2)/n; X=int(np.floor(x+vx*t+.5)); Y=int(np.floor(y+vy*t+.5))
                    if X<0 or Y<0 or X>=W or Y>=H: continue
                    bx,by=V[Y,X,0],V[Y,X,1]; ly=np.sqrt(bx*bx+by*by)
                    if ly<.5: continue
                    zy=Z[Y,X]; ex=sz*min(zx,zy); front=min(1.0,max(0.0,((zx-zy)/ex-.15)/.45)); same=min(1.0,max(0.0,1-(zy-zx)/ex)); df=np.sqrt((bx-ax)**2+(by-ay)**2)/max(ly,an); df=min(1.0,max(0.0,(df-.25)/.35)); d=abs(t)*vn
                    a=max(front,same*df)*min(1.0,max(0.0,(1.05*ly-d)/(.1*ly)))*abs(vx*bx+vy*by)/(vn*ly)*(1.0 if df>0 or front>=1 else front*0+df)
                    w+=a; fr+=a*C[Y,X,0]; fg+=a*C[Y,X,1]; fb+=a*C[Y,X,2]
                al=w/n
                if w>1e-6: r=r*(1-al)+fr/n; g=g*(1-al)+fg/n; b=b*(1-al)+fb/n
            out[y,x,0]=r; out[y,x,1]=g; out[y,x,2]=b
@njit(cache=True,fastmath=True,nogil=True)
def _edge(V,Z,V2,Z2,R):
    """pixels on the rim of a moving thing carry half its motion; let them move with it"""
    H,W=Z.shape
    for y in range(H):
        for x in range(W):
            m=V[y,x,0]**2+V[y,x,1]**2; by,bx=y,x; z=Z[y,x]
            for j in range(max(0,y-R),min(H,y+R+1)):
                for i in range(max(0,x-R),min(W,x+R+1)):
                    q=V[j,i,0]**2+V[j,i,1]**2
                    if q>m*1.21+1 and Z[j,i]<z*1.03: m=q; by,bx=j,i
            if by!=y or bx!=x:                                   # but only from a pixel at full speed, not from another rim pixel
                M=m
                for j in range(max(0,y-R-2),min(H,y+R+3)):
                    for i in range(max(0,x-R-2),min(W,x+R+3)):
                        q=V[j,i,0]**2+V[j,i,1]**2
                        if q>M and Z[j,i]<z*1.03: M=q
                if m<.45*M: by,bx=y,x; m=V[y,x,0]**2+V[y,x,1]**2
            V2[y,x,0]=V[by,bx,0]; V2[y,x,1]=V[by,bx,1]
            if m>1:                                              # the depth pass can still see past the rim: take it from the neighbours that move alike
                for j in range(max(0,y-R),min(H,y+R+1)):
                    for i in range(max(0,x-R),min(W,x+R+1)):
                        if V[j,i,0]**2+V[j,i,1]**2>m*.6 and Z[j,i]<z: z=Z[j,i]
            Z2[y,x]=z
def mblur(x,Z,d,shutter):
    """d: the render's vector pass (pixels to the frames before and after)"""
    if 'Vector.X' not in d or shutter<=0: return x
    H,W=Z.shape; V=np.stack([-(d['Vector.X']+d['Vector.Z'])*.5,(d['Vector.Y']+d['Vector.W'])*.5],-1)*shutter*.5; V=np.nan_to_num(V); k=max(12,int(40*H/1080)); l=np.linalg.norm(V,axis=2); V=V*np.minimum(1,k/np.maximum(l,1e-6))[...,None]; l=np.minimum(l,k); h,w=-(-H//k),-(-W//k); T=np.zeros((h,w,2),np.float32); L=np.zeros((h,w),np.float32)
    for j in range(h):
        for i in range(w): b=l[j*k:j*k+k,i*k:i*k+k]; q=int(b.argmax()); yy,xx=divmod(q,b.shape[1]); L[j,i]=b[yy,xx]; T[j,i]=V[j*k+yy,i*k+xx]
    N=T.copy(); 
    for j in range(h):
        for i in range(w): a=L[max(0,j-1):j+2,max(0,i-1):i+2]; yy,xx=np.unravel_index(a.argmax(),a.shape); N[j,i]=T[max(0,j-1)+yy,max(0,i-1)+xx]
    if L.max()<.6: return x
    V=np.ascontiguousarray(V,np.float32); Z=np.ascontiguousarray(Z,np.float32); V2=np.empty_like(V); Z2=np.empty_like(Z); _edge(V,Z,V2,Z2,2); V,Z=V2,Z2
    o=np.empty_like(x); _blur(np.ascontiguousarray(x,np.float32),np.ascontiguousarray(Z,np.float32),np.ascontiguousarray(V,np.float32),N,k,72,o,.06); return o
def camera(c):
    e=np.array(c['eye'],float); f=np.array(c['at'],float)-e; f/=np.linalg.norm(f); r=np.cross(f,[0,0,1.]); r/=np.linalg.norm(r); u=np.cross(r,f); a=np.radians(c['roll']); return e,r*np.cos(a)+u*np.sin(a),u*np.cos(a)-r*np.sin(a),f
# ---- AgX-like film curve (log encoding, sigmoid, small gamut inset) with my own contrast look
_in=np.array([[.842479,.0784336,.0792237],[.0423283,.878469,.0791661],[.0423757,.0784336,.879142]],np.float32); _out=np.array([[1.19688,-.0980209,-.0990297],[-.0528969,1.15190,-.0989612],[-.0529716,-.0980434,1.15107]],np.float32)
def agx(x,contrast=1.08,sat=1.12,pivot=.5):
    x=x@_in.T; x=np.clip((np.log2(np.maximum(x,1e-10))+12.47393)/16.5,0,1); a=x*x; b=a*a; y=15.5*b*a-40.14*b*x+31.96*b-6.868*a*x+.4298*a+.1191*x-.00232; y=np.clip(y,0,1); y=pivot+(y-pivot)*contrast if contrast!=1 else y; l=(y@np.array([.2126,.7152,.0722],np.float32))[...,None]; y=l+(y-l)*sat; y=y@_out.T; return np.clip(y,0,1)
def bloom(x,amt=.055,H=1080):
    k=H/1080; o=np.zeros_like(x); w=0; s=cv2.resize(x,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); s=np.minimum(s,14)
    for r,q in ((3,.36),(9,.28),(27,.20),(80,.16)): o+=q*cv2.resize(cv2.GaussianBlur(s,(0,0),r*k),(x.shape[1],x.shape[0]),interpolation=cv2.INTER_LINEAR); w+=q
    return x*(1-amt)+o/w*amt
GR=dict(day=dict(exp=.14,wb=(1.04,1.0,.92),lift=(.002,.001,.0),air=.042,sun=(1.0,.70,.40),contrast=1.20,sat=1.13,warm=0.0),dark=dict(exp=1.05,wb=(.97,1.0,1.04),lift=(-.006,.004,.012),air=.20,sun=(.42,.78,1.0),contrast=1.12,sat=1.10,warm=.92),bright=dict(exp=-.04,wb=(1.025,1.0,.945),lift=(.002,.002,.001),air=.022,sun=(1,.90,.74),contrast=1.25,sat=1.18,warm=.20))
TWEAK=dict(s420=dict(contrast=1.30,exp=.92),s150=dict(exp=1.25),s160=dict(exp=1.38),s170=dict(exp=1.42),s180=dict(exp=1.20),s220=dict(exp=1.32),s230=dict(exp=1.20),s240=dict(exp=1.24),s265=dict(exp=1.20),s270=dict(exp=1.24),s290=dict(exp=1.42),s300=dict(exp=1.28),s305=dict(exp=1.42),s310=dict(exp=1.22),s330=dict(exp=1.28),s350=dict(fogk=.45,contrast=1.24),s360=dict(fogk=.5,contrast=1.24),s370=dict(fogk=.72,contrast=1.20),s400=dict(contrast=1.30,exp=.95,fogk=.75),s430=dict(fogk=.42,contrast=1.29))          # shot by shot corrections after seeing the finished pictures
def mixg(a,b,k): return {q:(tuple(x*(1-k)+y*k for x,y in zip(a[q],b[q])) if isinstance(a[q],tuple) else a[q]*(1-k)+b[q]*k) for q in a}
def ginger(y,am):
    """blue light turns an orange coat mustard; this brings yellow and orange things back towards ginger and leaves the rest alone"""
    r,g,b=y[...,0],y[...,1],y[...,2]; mx=np.maximum(np.maximum(r,g),1e-4); warm=np.clip((np.minimum(r,g)-b)/mx/.26,0,1); q=g/np.maximum(r,1e-4); m=warm*np.clip((1.34-q)/.16,0,1)*am; q2=q-np.maximum(q-.64,0)*.62*m
    o=y.copy(); up=1+.12*m*np.clip((q-.64)/.25,0,1); o[...,0]=np.clip(r*up,0,1); o[...,1]=np.minimum(g*up*q2/np.maximum(q,1e-4),1); return o
def frame(J,f,x,Z,size=(1920,1080)):
    """J: shot json, f: frame 1..n, x: linear rgb, Z: depth"""
    H,W=x.shape[:2]; c=J['cam'][f]; e,r,u,fw=camera(c); m=J['mood']; g=GR.get(m); BL=np.array(J['blinds'][f],float); bright=0.0
    if m=='mix':
        k=float(np.mean(J['mix'][f])); g=mixg(GR['day'],GR['dark'],k)
    if m=='open': k=float(np.mean(J['mix'][f])); g=mixg(GR['dark'],GR['bright'],k); bright=k
    if m=='bright': bright=1.0
    g={**g,**(J.get('grade') or {}),**TWEAK.get(J['name'],{})}; h2,w2=H//3,W//3; z=cv2.resize(Z,(w2,h2),interpolation=cv2.INTER_NEAREST); o=np.zeros((h2,w2,3)); fog=J.get('fog'); F=np.array(fog[f],float).reshape(-1,5) if fog else np.zeros((0,5)); F[:,4]*=g.get('fogk',1.0); _march(z.astype(float),e,r,u,fw,18/c['lens'],W/H,BL,1.0,1.0,h2,w2,(f*7)%64,30 if len(F) else 22,SUN,WIN,bright*(.8 if m!='day' else 0),1.0,o,F[:,:3].copy(),F[:,3].copy(),F[:,4].copy(),2.2)
    s=cv2.resize(cv2.bilateralFilter(o[...,0].astype(np.float32),5,.5,3) if False else cv2.GaussianBlur(o[...,0].astype(np.float32),(0,0),1.6),(W,H),interpolation=cv2.INTER_LINEAR); x=x+s[...,None]*np.array(g['sun'],np.float32)*g['air']
    if bright>0: d=cv2.resize(cv2.GaussianBlur(o[...,2].astype(np.float32),(0,0),2),(W,H)); x=x+d[...,None]*np.array([1,.96,.88],np.float32)*.05
    if len(F): fd=cv2.resize(cv2.GaussianBlur(o[...,1].astype(np.float32),(0,0),1.5),(W,H)); a=1-np.exp(-fd); amb=np.array(J.get('fogcol') or (.30,.36,.38),np.float32); gl=cv2.GaussianBlur(cv2.resize(x,None,fx=.25,fy=.25,interpolation=cv2.INTER_AREA),(0,0),H*.02); gl=cv2.resize(gl,(W,H)); x=x*(1-a[...,None])+a[...,None]*(amb*.5+gl*J.get('fogglow',.9))
    x=motes(x,Z,J,f,e,r,u,fw,c,BL,g)
    x=bloom(x,.075 if m=='dark' else .055,H); x=x*np.array(g['wb'],np.float32)*2**(g['exp']+J.get('expo',0)); y=agx(np.maximum(x,0).astype(np.float32),g['contrast'],g['sat']); y=y+np.array(g['lift'],np.float32)*(1-y)**3
    if g['warm']>0: y=ginger(np.clip(y,0,1).astype(np.float32),g['warm'])
    yy,xx=np.mgrid[0:H,0:W].astype(np.float32); d=np.hypot((xx-W/2)/(W/2),(yy-H/2)/(H/2)*.8); y=y*(1-.20*np.clip(d-.35,0,1)[...,None]**1.6)
    y=np.clip(y,0,1); y=np.where(y<=0,0,y)            # curve output is display-referred already
    if (W,H)!=size: y=cv2.resize(y,size,interpolation=cv2.INTER_LANCZOS4)
    y=y.astype(np.float32); y=np.clip(y+.42*(y-cv2.GaussianBlur(y,(0,0),1.15*size[1]/1080)),0,1)          # a lens this good is a little sharper than the denoiser leaves it
    rg=np.random.default_rng(f*7919+hash(J['name'])%1000 if False else f*7919+sum(map(ord,J['name']))); n=rg.normal(0,1,(size[1],size[0])).astype(np.float32); n=cv2.GaussianBlur(n,(0,0),.7)*1.7; l=y.mean(2); y=y+(n*.0105*(1-.55*l))[...,None]
    b=J['bars'][f] if isinstance(J['bars'],list) else J['bars']
    if b>0: k=int(round(size[1]*(1-(16/9)/2.39)/2*b)); y[:k]=0; y[size[1]-k:]=0
    return np.clip(y,0,1)
def motes(x,Z,J,f,e,r,u,fw,c,BL,g,n=900):
    """dust drifting in the sunbeams"""
    if J['mood'] in('bright',): return x
    H,W=x.shape[:2]; rg=np.random.default_rng(5); P=np.stack([rg.uniform(-3.5,3,n),rg.uniform(-2.4,2.9,n),rg.uniform(.05,2.3,n)],1); v=rg.normal(0,.018,(n,3)); ph=rg.uniform(0,6.28,(n,3)); t=J['times'][f]; P=P+v*t+.03*np.sin(t*.7*rg.uniform(.5,1.5,(n,3))+ph); d=P-e; zc=d@fw; ok=zc>.15; sx=(d@r)/np.maximum(zc,.01)*c['lens']/18*W/2+W/2; sy=H/2-(d@u)/np.maximum(zc,.01)*c['lens']/18*W/2; ok&=(sx>2)&(sx<W-3)&(sy>2)&(sy<H-3); q=(P[:,1]-2.955)/SUN[1]; xw=P[:,0]-SUN[0]*q; zw=P[:,2]-SUN[2]*q; lit=np.zeros(n)
    for w in range(3): a=(xw>WIN[w,0])&(xw<WIN[w,1])&(zw>WZ[0])&(zw<WZ[1]); bl=.048*abs(np.sin(np.radians(BL[w,1])+np.arctan(SUN[2]/SUN[1])))/np.cos(np.arctan(SUN[2]/SUN[1]))/.0425; lit+=a*max(0.0,1-bl*BL[w,0])
    ok&=lit>.03; foc=np.dot(np.array(c['focus'] if c['focus'] else c['at'])-e,fw); o=np.zeros((H,W),np.float32)
    for i in np.where(ok)[0]:
        X,Y=int(sx[i]),int(sy[i])
        if Z[Y,X]<zc[i]: continue
        coc=abs(1/zc[i]-1/foc)*c['lens']**2/c['f']/1000*W/36*.5+1.25*H/1080; coc=min(coc,14*H/1080); k=int(np.ceil(coc))+1; yy,xx=np.ogrid[-k:k+1,-k:k+1]; dd=np.exp(-(np.hypot(xx,yy)/coc)**2*1.6); y0,x0=Y-k,X-k
        if y0<0 or x0<0 or Y+k+1>H or X+k+1>W: continue
        o[y0:Y+k+1,x0:X+k+1]+=(dd*lit[i]*(.35 if J['mood']=='open' else .60)/max(coc*coc,1)*(H/1080)**0).astype(np.float32)
    return x+o[...,None]*np.array(g['sun'],np.float32)
def one(path,J,f,size=(1920,1080)): d=exr.read(path); Z=d['Depth.Z']; return frame(J,f,mblur(np.stack([d['Combined.R'],d['Combined.G'],d['Combined.B']],2),Z,d,J.get('shutter',.5)),Z,size)
if __name__=='__main__':
    # comp.py q shot frame ... -> test/c_<shot>_<f>.png
    q=sys.argv[1]
    for a in sys.argv[2:]:
        n,f=a.split(':'); J=json.load(open(f'{ROOT}/data/shots/{n}/shot.json')); y=one(f'{ROOT}/render/{q}/{n}/f{int(f):04d}.exr',J,int(f)); cv2.imwrite(f'{ROOT}/test/c_{n}_{f}.png',(y[...,::-1]*255+.5).astype(np.uint8)); print(a)
