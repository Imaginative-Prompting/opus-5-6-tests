"""The house: walls, furniture and everything on it. Each item is a named list of (mesh, material), with its own origin."""
import numpy as np
from geo import *
rg=np.random.default_rng(11); d=np.radians
ITEMS={}      # name -> dict(parts=[(mesh,mat)], loc, rotz, dyn(None|mass), tag)
def item(name,parts,loc=(0,0,0),rot=0,dyn=None,shape='CONVEX_HULL',tag='set'): ITEMS[name]=dict(parts=parts,loc=tuple(map(float,loc)),rot=float(rot),dyn=dyn,shape=shape,tag=tag); return name
def box(x0,x1,y0,y1,z0,z1,r=.004): return move(rbox((x1-x0,y1-y0,z1-z0),r,2),((x0+x1)/2,(y0+y1)/2,(z0+z1)/2))
def quad(a,b,c,e): return np.array([a,b,c,e],float),np.array([(0,1,2),(0,2,3)])
X0,X1,Y0,Y1,H=-4.2,4.6,-2.6,3.0,2.65
WIN=[(-1.6,-.40),(-.30,.90),(1.0,2.2)]; WZ=(.35,2.35)
def shell():
    # floor is one slab; the plank pattern lives in its material
    item('floor',[(box(X0-.1,X1+.1,Y0-.1,Y1+.1,-.06,0,.001),'floor')]); item('ceiling',[(box(X0-.2,X1+.2,Y0-.2,Y1+.3,H,H+.05,.001),'ceiling')])
    W=[]; ax,bx=WIN[0][0]-.06,WIN[-1][1]+.06; W+=[box(X0-.2,ax,Y1,Y1+.22,-.05,H+.03,.001),box(bx,X1+.2,Y1,Y1+.22,-.05,H+.03,.001),box(ax,bx,Y1,Y1+.22,0,WZ[0]-.05,.001),box(ax,bx,Y1,Y1+.22,WZ[1]+.05,H,.001)]; item('wallN',[(w,'wall') for w in W])
    item('wallS',[(box(X0-.2,X1+.2,Y0-.15,Y0,-.05,H+.03,.001),'wallS')]); item('wallE',[(box(X1,X1+.15,Y0-.1,Y1+.1,-.05,H+.03,.001),'wall')])
    dy0,dy1,dz=-1.56,-.58,2.12; item('wallW',[(w,'wall') for w in (box(X0-.15,X0,Y0-.1,dy0,-.05,H+.03,.001),box(X0-.15,X0,dy1,Y1+.1,-.05,H+.03,.001),box(X0-.15,X0,dy0-.01,dy1+.01,dz,H+.03,.001))])
    fr=[]; 
    for i,(a,b) in enumerate(WIN):
        for q in ((a-.05,a+.02),(b-.02,b+.05)): fr.append(box(q[0],q[1],Y1-.015,Y1+.10,WZ[0]-.05,WZ[1]+.05,.004))
        fr+= [box(a,b,Y1-.015,Y1+.10,WZ[0]-.05,WZ[0]+.02,.004),box(a,b,Y1-.015,Y1+.10,WZ[1]-.02,WZ[1]+.05,.004),box(a,b,Y1+.05,Y1+.08,1.62,1.655,.003)]
    fr+=[box(ax-.05,bx+.05,Y1-.10,Y1+.02,WZ[0]-.085,WZ[0]-.045,.006)]; item('winframe',[(f,'trim') for f in fr]); item('glass',[(quad((ax,Y1+.07,WZ[0]),(bx,Y1+.07,WZ[0]),(bx,Y1+.07,WZ[1]),(ax,Y1+.07,WZ[1])),'glass')])
    sk=[box(X0,X1,Y1-.016,Y1,0,.095,.004),box(X0,X1,Y0,Y0+.016,0,.095,.004),box(X0,X0+.016,Y0,dy0-.09,0,.095,.004),box(X0,X0+.016,dy1+.09,Y1,0,.095,.004)]; tr=[box(X0-.01,X0+.022,dy0-.085,dy0,0,dz+.08,.004),box(X0-.01,X0+.022,dy1,dy1+.085,0,dz+.08,.004),box(X0-.01,X0+.022,dy0-.085,dy1+.085,dz,dz+.085,.004)]; item('trim',[(q,'trim') for q in sk+tr])
    # the door swings in from its south hinge
    p=[(box(-.022,.022,0,.98,.006,2.105,.004),'door')]+[(box(.020,.030,.13+.40*i,.45+.40*i,a,b,.005),'door') for i in (0,1) for a,b in ((.20,.95),(1.10,1.92))]+[(move(cyl(.024,.012,.002,28),(.022,.90,1.02),Ry(np.pi/2)),'brass'),(move(cyl(.020,.010,.002,28),(.022,.90,1.16),Ry(np.pi/2)),'brass')]
    item('door',p,(X0-.03,dy0,0)); item('lever',[(tube([(0,0,0),(.045,0,0),(.052,-.02,0),(.052,-.13,0)],.0085,12),'brass')],(X0-.03+.022,dy0+.90,1.02)); item('thumb',[(rbox((.014,.034,.009),.002),'brass'),(move(cyl(.012,.010,.002,20),(-.008,0,0),Ry(np.pi/2)),'brass')],(X0-.03+.040,dy0+.90,1.16)); import owner; item('owner',owner.build(),(-3.72,-1.07,0)); item('mat',[(box(-.36,.36,-.42,.42,0,.012,.005),'mat')],(X0+.50,-1.07,0))
    for i,y in enumerate((-.20,0,.20)): item(f'hook{i}',[(move(tube([(0,0,0),(.03,0,0),(.045,0,.012),(.048,0,.03)],.006,10),(0,0,0)),'brass')],(X0,.35+y,1.62))
    item('hookrail',[(box(0,.018,-.34,.34,-.045,.045,.006),'oak')],(X0,.35,1.60))
def blinds(drop=0.0,tilt=0.0):
    """venetian blinds as one mesh per window. drop 0 stacked at the top, 1 down. returns list of (V,F)"""
    out=[]; n=45; full=(WZ[1]-.045-WZ[0]-.02)/n
    for a,b in WIN:
        V=[];F=[];k=0; L=b-a-.05; cx=(a+b)/2; w=.048; s=np.linspace(-1,1,5); t=d(tilt); 
        for i in range(n+1):
            z=WZ[1]-.05-max(.0042*i, 0)*(1-drop)-(i*full)*drop; hz=.012 if i==n else 0.0; prof=[(q*w/2,.0035*(1-q*q)) for q in s]
            for q,h in prof:
                y=q*np.cos(t)-h*np.sin(t); zz=q*np.sin(t)+h*np.cos(t); 
                for x in (cx-L/2,cx+L/2): V.append((x,Y1-.045+y,z+zz+hz*0)); V.append((x,Y1-.045+y,z+zz-.0012-hz))
            for j in range(4):
                o=k+4*j; F+=[(o,o+2,o+6),(o,o+6,o+4),(o+1,o+5,o+7),(o+1,o+7,o+3)]
            e=k+16; F+=[(k,k+1,k+3),(k,k+3,k+2),(e,e+2,e+3),(e,e+3,e+1)]; k+=20
        out.append((np.array(V),np.array(F)))
    return out
def superq(a,b,c,e1=.35,e2=.28,nu=72,nv=36,wr=0.0,seed=0,sag=0.0):
    """soft upholstered block (superquadric) with a few pulled wrinkles"""
    r=np.random.default_rng(seed); S=lambda v,m: np.sign(v)*np.abs(v)**m; eta=np.linspace(-np.pi/2,np.pi/2,nv); om=np.linspace(-np.pi,np.pi,nu,endpoint=False); ce,se=S(np.cos(eta),e1),S(np.sin(eta),e1); X=a*ce[:,None]*S(np.cos(om),e2)[None]; Y=b*ce[:,None]*S(np.sin(om),e2)[None]; Z=np.broadcast_to(c*se[:,None],X.shape).copy()
    u,v=X/a,Y/b; m=((1-u**2)*(1-v**2)).clip(0)**.5; Z=Z*(1+.16*m)-sag*m*(Z>0); w=sum(r.uniform(.4,1)*np.sin(r.uniform(2,7)*u+r.uniform(2,7)*v+r.uniform(0,6)) for _ in range(5)); Z+=wr*w*m
    V=np.stack([X,Y,Z],-1).reshape(-1,3); I=np.arange(nu*nv).reshape(nv,nu); J=np.roll(I,-1,1); F=np.concatenate([np.stack([I[:-1],J[:-1],J[1:]],-1).reshape(-1,3),np.stack([I[:-1],J[1:],I[1:]],-1).reshape(-1,3)]); return clean(V,F)
def piping(a,b,z,r=.004,e2=.28,n=120): t=np.linspace(-np.pi,np.pi,n+1); S=lambda v,m: np.sign(v)*np.abs(v)**m; return tube(np.stack([a*S(np.cos(t),e2),b*S(np.sin(t),e2),np.full(n+1,z)],1),r,8,False)
def pillow(s_,h,seed,n=40):
    """scatter cushion: fat in the middle, thin seam, pulled corners, creases running out of the corners"""
    r=np.random.default_rng(seed); u=np.linspace(-1,1,n); X,Y=np.meshgrid(u,u,indexing='ij'); X=np.sin(X*np.pi/2)*.35+X*.65; Y=np.sin(Y*np.pi/2)*.35+Y*.65; q=((1-X**2)*(1-Y**2)).clip(0); th=h/2*q**.42; e=1-.075*(1-Y**2)*np.abs(X)**3; g=1-.075*(1-X**2)*np.abs(Y)**3; cr=np.zeros_like(X)
    for sx in (-1,1):
        for sy in (-1,1): dx,dy=X-sx,Y-sy; a=np.arctan2(dy*-sy,dx*-sx); rr=np.hypot(dx,dy); cr+=.0045*np.sin(a*r.uniform(11,15)+r.uniform(0,6))*np.exp(-((rr-.45)/.32)**2)
    sag=.012*np.sin(X*2.2+r.uniform(0,6))*q**.5; V=np.concatenate([np.stack([X*s_/2*g,Y*s_/2*e,th+cr*q**.3+sag],-1).reshape(-1,3),np.stack([X*s_/2*g,Y*s_/2*e,-th*.95-cr*q**.3+sag],-1).reshape(-1,3)]); I=np.arange(n*n).reshape(n,n); a,b,c,d_=I[:-1,:-1].ravel(),I[1:,:-1].ravel(),I[1:,1:].ravel(),I[:-1,1:].ravel(); F=np.concatenate([np.stack([a,b,c],1),np.stack([a,c,d_],1)]); F=np.concatenate([F,F[:,::-1]+n*n]); v,f=clean(V,F); ed=[(X[i,j]*s_/2*g[i,j],Y[i,j]*s_/2*e[i,j],sag[i,j]) for i,j in [(k,0) for k in range(n)]+[(n-1,k) for k in range(1,n)]+[(k,n-1) for k in range(n-2,-1,-1)]+[(0,k) for k in range(n-2,-1,-1)]]; return join((v,f),tube(np.array(ed),.0035,7,False))
def sofa():
    P=[(box(-1.08,1.08,-.40,.42,.13,.27,.03),'teal')]
    for s in (-1,1): P+=[(move(superq(.125,.47,.235,.45,.30,64,40,.002,s+5),(s*1.075,.01,.375)),'teal')]
    P.append((move(superq(1.06,.125,.33,.40,.30,80,40,.002,9),(0,.40,.52),Rx(d(-7))),'teal'))
    for i,s in enumerate((-1,1)): P+=[(move(superq(.475,.385,.092,.42,.24,96,36,.006,20+i,.010),(s*.478,-.045,.355)),'teal'),(move(piping(.476,.386,0),(s*.478,-.045,.355)),'teal'),(move(superq(.468,.235,.105,.55,.30,96,36,.008,30+i),(s*.475,.235,.645),Rx(d(76))),'teal'),(move(piping(.469,.236,0,.004,.30),(s*.475,.235,.645),Rx(d(76))),'teal')]
    for x in (-1.0,1.0):
        for y in (-.34,.36): P.append((move(lathe([(0,0),(.014,0),(.023,.14),(0,.14)],16),(x,y,0)),'walnut'))
    item('sofa',P,(-.9,1.80,0)); item('pillow1',[(pillow(.45,.19,1),'mustard')],(-1.63,1.72,.655),0,.5); ITEMS['pillow1']['R']=(Rz(d(12))@Rx(d(68))).tolist(); item('pillow2',[(pillow(.41,.17,2),'cream')],(-.27,1.75,.635),0,.5); ITEMS['pillow2']['R']=(Rz(d(-14))@Rx(d(66))@Rz(d(6))).tolist()
def coffee():
    P=[(move(extrude([(.56*np.sign(np.cos(a))*abs(np.cos(a))**.62,.31*np.sign(np.sin(a))*abs(np.sin(a))**.62) for a in np.linspace(0,2*np.pi,72,endpoint=False)],.028,.006),(0,0,.36)),'walnut')]
    for x in (-1,1):
        for y in (-1,1): P.append((tube([(x*.40,y*.20,.362),(x*.47,y*.245,0)],[.017,.011],16),'walnut'))
    item('coffee',P,(-.9,.38,0))
def credenza():
    x0,x1,dp,h=-1.3,1.3,.42,.72; P=[(box(x0,x1,0,dp,.17,.195,.003),'walnut'),(box(x0,x1,0,dp,h-.028,h,.004),'walnut'),(box(x0,x0+.025,0,dp,.17,h,.003),'walnut'),(box(x1-.025,x1,0,dp,.17,h,.003),'walnut'),(box(x0,x1,0,.012,.17,h,.001),'walnut')]
    for i in range(4):
        a=x0+.03+i*(x1-x0-.06)/4; b=a+(x1-x0-.06)/4-.006
        if i in (0,3): P+=[(box(a+j*(b-a)/22+.001,a+(j+1)*(b-a)/22-.0025,dp-.020,dp-.002,.20,h-.034,.004),'walnut') for j in range(22)]
        else: P+=[(box(a,b,dp-.022,dp-.004,.20+k*.166,.20+(k+1)*.166-.006,.003),'walnut') for k in range(3)]+[(move(cyl(.011,.02,.003,20),((a+b)/2,dp-.004,.283+k*.166),Rx(-np.pi/2)),'brass') for k in range(3)]
    for x in (x0+.14,x1-.14):
        for y in (.07,dp-.07): P.append((tube([(x,y,.17),(x+(.05 if x>0 else -.05),y+(.02 if y>.2 else -.0),0)],[.016,.010],14),'walnut'))
    item('credenza',P,(-.7,Y0+.02,0))
SHZ=[.10,.47,.84,1.21,1.58,1.95]
def bookcase():
    w,dp=1.0,.33; P=[(box(-w/2,w/2,0,dp,z-.024,z,.003),'oak') for z in SHZ]
    for x in (-w/2-.010,w/2+.010):
        for y in (.02,dp-.02): P.append((box(x-.010,x+.010,y-.010,y+.010,0,1.99,.002),'black'))
        P+=[(box(x-.008,x+.008,.02,dp-.02,z-.020,z-.006,.002),'black') for z in SHZ]
    P+=[(tube([(-w/2,.012,.47),(w/2,.012,1.58)],.004,8),'black'),(tube([(w/2,.012,.47),(-w/2,.012,1.58)],.004,8),'black')]; item('bookcase',P,(1.4,Y0+.02,0),0,None)
COVERS=['cov%d'%i for i in range(10)]
def book(h,t,w,k): return [(move(rbox((w,t,h),.0015,2),(0,0,h/2)),COVERS[k%10]),(move(rbox((w-.004,t-.006,h-.006),.0005,1),(.004,0,h/2)),'paper')]
def vase(prof,mat,n=64,th=.004):
    p=np.asarray(prof,float); inn=[(max(r-th,.001),z) for r,z in p[1:]][::-1]; return [(lathe(np.concatenate([fillet(np.r_[[[0,p[0][1]]],p],.012,4),np.array(inn),[[0,p[0][1]+th]]]),n),mat)]
def leaf(L,w,bend=.5,fold=.25,n=12,tipw=1.0,wave=0,seed=0):
    r=np.random.default_rng(seed); t=np.linspace(0,1,n); W=w*np.sin(np.pi*t**.72)**.85*(1-.12*t)*tipw; a=bend*t**1.3; x=np.cumsum(np.cos(a))*L/n; z=np.cumsum(np.sin(-a))*L/n+np.linspace(0,.0,n); V=[]
    for i in range(n):
        for q in (-1,-.5,0,.5,1): V.append((x[i],q*W[i]/2,z[i]+abs(q)*W[i]/2*fold+wave*np.sin(8*t[i]+q*2+seed)*abs(q)))
    F=[]
    for i in range(n-1):
        for j in range(4): a_=i*5+j; F+=[(a_,a_+5,a_+6),(a_,a_+6,a_+1)]
    return np.array(V),np.array(F)
def pot(r,h,mat): return vase([(r*.72,0),(r*.86,h*.55),(r,h*.94),(r*1.06,h*.94),(r*1.06,h)],mat,48,.006)+[(move(cyl(r*.93,.004,.001,40),(0,0,h*.86)),'soil')]
def bigplant(seed=3,h=1.5):
    r=np.random.default_rng(seed); P=pot(.19,.32,'terracotta'); 
    for s in range(3):
        a0=2.1*s+.4; base=np.array([.05*np.cos(a0),.05*np.sin(a0),.27]); hh=h*(1-.18*s); q=np.linspace(0,1,9)[:,None]; tip=base+np.array([.20*np.cos(a0),.20*np.sin(a0),hh-.27]); pts=base+(tip-base)*q+np.array([.05,.02,0])*np.sin(q*3+s); P.append((tube(pts,np.linspace(.012,.005,9),10),'bark'))
        for k in range(15): u=.22+.78*k/14; c=np.array([np.interp(u,q[:,0],pts[:,j]) for j in range(3)]); yaw=k*2.4+a0; L=r.uniform(.19,.30)*(1-.15*abs(u-.6)); lf=move(leaf(L,L*.62,r.uniform(.3,.9),.22,12,1,.004,k),(0,0,0),Ry(-d(r.uniform(18,58)))); P+=[(move(move(lf,(.045,0,.012)),c,Rz(yaw)),'leaf'),(move(tube([(0,0,0),(.047,0,.013)],.0028,6),c,Rz(yaw)),'stem')]
    return P
def sprig(n=9,h=.42,seed=0):
    """dried grass stems"""
    r=np.random.default_rng(seed); P=[]
    for i in range(n):
        a=r.uniform(0,6.28); l=h*r.uniform(.75,1.1); q=np.linspace(0,1,10)[:,None]; tip=np.array([np.cos(a)*.16*r.uniform(.4,1),np.sin(a)*.16*r.uniform(.4,1),l]); pts=tip*np.array([1,1,0])*q**2+np.array([0,0,l])*q; P.append((tube(pts,.0016,6),'straw')); pl=[]
        for k in range(46): u=.58+.42*k/46; c=np.array([np.interp(u,q[:,0],pts[:,j]) for j in range(3)]); b=r.uniform(0,6.28); s=.030*(1-.7*abs(u-.72)/.42); e=c+np.array([np.cos(b)*s,np.sin(b)*s,s*1.5]); pl.append(tube([c,(c+e)/2+[0,0,.003],e],[.0014,.0019,.0003],4,False))
        P.append((join(*pl),'straw'))
    return P
def mug(mat): b=vase([(.032,0),(.038,.01),(.040,.092)],mat,40,.0035); t=np.linspace(-1.35,1.35,14); return b+[(tube([(.040+.026*np.cos(a),0,.048+.028*np.sin(a)) for a in t],.0055,10),mat)]
def frame(w,h,art,mat='oak'): return [(box(-w/2,w/2,-.009,.009,0,.016,.003),mat),(box(-w/2,w/2,-.009,.009,h-.016,h,.003),mat),(box(-w/2,-w/2+.016,-.009,.009,0,h,.003),mat),(box(w/2-.016,w/2,-.009,.009,0,h,.003),mat),(quad((w/2-.014,.004,.014),(-w/2+.014,.004,.014),(-w/2+.014,.004,h-.014),(w/2-.014,.004,h-.014)),art),(box(-w/2+.01,w/2-.01,-.006,0,.01,h-.01,.001),'card')]
def tablelamp(): return vase([(.062,0),(.085,.045),(.080,.10),(.035,.165),(.022,.20)],'glazeG',48)+[(cylz(.010,.20,.27),'brass'),(lathe([(.105,.265),(.150,.255),(.151,.255),(.106,.455),(.105,.455)][1:]+[(.150,.256)],64),'shade'),(sphere(.030,20,12,(0,0,.33)),'bulb')]
def cylz(r,a,b): return move(cyl(r,b-a,.001,20),(0,0,a))
def floorlamp(): return [(cyl(.145,.022,.006,48),'black'),(cylz(.0095,.02,1.42),'brass'),(lathe([(.205,1.34),(.206,1.34),(.150,1.62),(.149,1.62)],64),'shade'),(sphere(.034,20,12,(0,0,1.46)),'bulb')]
def pendant(): return [(cylz(.0028,.18,1.0),'black'),(lathe(fillet([(.165,0),(.168,0),(.150,.075),(.060,.160),(.022,.185),(0,.187)],.02,5),64),'sage'),(flip(lathe(fillet([(.164,0.001),(.146,.074),(.058,.155),(0,.165)],.02,5),64)),'shadein'),(sphere(.036,20,12,(0,0,.055)),'bulb')]
def stool(): return [(move(cyl(.165,.030,.008,48),(0,0,.62)),'oak')]+[(tube([(np.cos(a)*.10,np.sin(a)*.10,.63),(np.cos(a)*.19,np.sin(a)*.19,0)],[.013,.010],12),'black') for a in d(np.array([45,135,225,315]))]+[(tube([(np.cos(a)*.155,np.sin(a)*.155,.23) for a in np.linspace(0,2*np.pi,49)],.007,8,False),'black')]
def kitchen():
    P=[]; x0=4.0
    P+=[(box(x0+.05,X1,Y0,1.6,0,.09,.002),'dark'),(box(x0+.02,X1,Y0,1.6,.09,.86,.002),'sage'),(box(x0-.02,X1,Y0,1.62,.86,.90,.004),'stone')]
    for i in range(7): y=Y0+i*.60; P+=[(box(x0,x0+.022,y+.004,y+.596,.10,.85,.004),'sage'),(box(x0-.004,x0+.004,y+.05,y+.55,.15,.80,.003),'sage'),(tube([(x0-.004,y+.24,.79),(x0-.024,y+.245,.79),(x0-.024,y+.355,.79),(x0-.004,y+.36,.79)],.0045,10),'brass')]
    for i in range(5): y=Y0+.6+i*.60; P+=[(box(4.28,X1,y,y+.60,1.45,2.20,.002),'sage'),(box(4.258,4.28,y+.004,y+.596,1.453,2.197,.004),'sage'),(box(4.252,4.26,y+.055,y+.545,1.50,2.15,.003),'sage'),(tube([(4.254,y+.07,1.50),(4.234,y+.07,1.505),(4.234,y+.07,1.62),(4.254,y+.07,1.625)],.0045,10),'brass')]
    P.append((box(4.585,X1,Y0,1.6,.90,1.45,.001),'tile')); item('kitchen',P); item('fridge',[(box(0,.62,0,.70,.02,1.95,.02),'steel'),(box(-.022,0,.004,.696,.03,1.20,.012),'steel'),(box(-.022,0,.004,.696,1.215,1.94,.012),'steel'),(tube([(-.022,.06,.55),(-.060,.06,.56),(-.060,.06,1.14),(-.022,.06,1.15)],.008,10),'steel'),(tube([(-.022,.06,1.26),(-.060,.06,1.27),(-.060,.06,1.60),(-.022,.06,1.61)],.008,10),'steel')],(3.98,1.72,0))
    I=[(box(-.33,.33,-1.02,1.02,.08,.88,.003),'sage'),(box(-.29,.29,-.98,.98,0,.08,.002),'dark'),(box(-.42,.40,-1.08,1.08,.88,.92,.005),'stone')]+[(box(-.338,-.326,-.98+i*.66,-.98+i*.66+.64,.12,.85,.004),'sage') for i in range(3)]; item('island',I,(2.95,-.15,0))
    for i,y in enumerate((-.75,.05,.70)): item(f'stool{i}',stool(),(2.36,y,0),.3*i,3.0,tag='prop')
    for i,y in enumerate((-.70,.40)): item(f'pendant{i}',pendant(),(2.95,y,1.65),tag='prop')
def dress():
    """loose things. dyn = mass in kg: these can fall"""
    y=Y0+.24; T=.72; D=lambda n,p,x,yy=y,z=T,rot=0,m=.5,**k: item(n,p,(x,yy,z),rot,m,tag='cred',**k)
    D('vaseTall',vase([(.050,0),(.078,.06),(.085,.13),(.055,.215),(.030,.265),(.036,.30)],'glazeW')+[(move(m,(0,0,.18)),q) for m,q in sprig(9,.44,1)],-1.78,m=.9); D('frameA',frame(.17,.22,'artcat'),-1.52,y-.06,rot=.25,m=.25); D('candle1',[(cyl(.034,.09,.003,32),'wax'),(cylz(.0012,.09,.104),'black')],-1.33,y+.06,m=.2); D('candle2',[(cyl(.028,.135,.003,32),'wax'),(cylz(.0012,.135,.149),'black')],-1.25,y-.02,m=.2)
    D('lampT',tablelamp(),-.98,m=1.0); bk=[]; z=0
    for i,(w,t) in enumerate(((.24,.030),(.225,.022),(.20,.034))): b=[(move(m,(0,0,0),Ry(np.pi/2)@Rz(0)),q) for m,q in book(w,t,.165,i*3+1)]; b=[(move(m,(-w/2,0,z+t/2),Rx(np.pi/2)),q) for m,q in b]; D(f'flat{i}',[(move(m,(0,0,-z-0)),q) for m,q in b],-.62,y,T+z,.12*(i-1),.5); z+=t
    D('bowl',vase([(.030,0),(.045,.004),(.098,.055),(.108,.072)],'glazeT',56),-.62,y,T+z+.001,m=.4); D('cactus',pot(.052,.075,'terracotta')+[(move(cactus(),(0,0,.062)),'cactus')],-.33,m=.45); D('globe',globe(),-.08,m=.8); D('frameB',frame(.22,.16,'art1','black'),.20,y-.07,rot=-.2,m=.25); D('jarB',vase([(.045,0),(.058,.03),(.058,.11),(.038,.15),(.042,.165)],'glazeB'),.40,m=.6)
    # bookcase rows
    bx,by=1.4,Y0+.02+.165; r=np.random.default_rng(5); n=0
    for s,z in enumerate(SHZ[:-1]):
        runs=[(-.48,-.05),(.16,.47)] if s%2==0 else [(-.47,-.22),(.02,.48)]
        for a,b in runs:
            x=a
            while x<b-.02:
                t=r.uniform(.016,.042); h=r.uniform(.19,.285); w=r.uniform(.14,.19)
                if x+t>b: break
                item(f'book{n}',[(move(m,(0,0,0),Rz(-np.pi/2)),q) for m,q in book(h,t,w,int(r.integers(10)))],(bx+x+t/2,by+.155-w/2-.02,z),0,.35,tag='shelf'); x+=t+.0012; n+=1
    S=lambda n,p,x,s,m=.5: item(n,p,(bx+x,by,SHZ[s]),0,m,tag='shelf')
    S('shVase',vase([(.035,0),(.055,.05),(.030,.13),(.036,.16)],'glazeT'),.06,0); S('shBox',[(rboxz(.17,.20,.13),'wicker')],-.08,1); S('shPot',pot(.06,.09,'glazeW')+pothos(4),.06,2,.6); S('shClock',clock(),-.10,3,.5); S('shHead',vase([(.05,0),(.05,.02),(.018,.035),(.016,.09),(.055,.14),(.060,.19),(.045,.235),(.0,.25)],'glazeW'),.05,4,.8)
    # on top of the bookcase: the ammunition
    tp=SHZ[5]; item('topVase',vase([(.045,0),(.072,.05),(.080,.12),(.048,.20),(.028,.235),(.040,.262)],'glazeB'),(bx-.02,by+.02,tp),0,.9,tag='top'); item('topPot',pot(.062,.095,'terracotta')+[(move(cactus(.8),(0,0,.08)),'cactus')],(bx+.17,by+.02,tp),0,.6,tag='top'); item('topBowl',vase([(.035,0),(.05,.004),(.09,.05),(.10,.07)],'glazeT',56),(bx+.36,by+.02,tp),0,.5,tag='top'); item('topBook',[(move(m,(-.11,0,.017),Rx(np.pi/2)@Ry(np.pi/2)),q) for m,q in book(.22,.034,.16,3)],(bx-.36,by,tp),0,.6,tag='top')
    # coffee table, side things, art
    ct=(-.9,.38,.388); item('mag0',[(rboxz(.21,.28,.006),'cov2')],(ct[0]-.26,ct[1]+.02,ct[2]),.3,.2,tag='coffee'); item('mag1',[(rboxz(.20,.27,.006),'cov7')],(ct[0]-.25,ct[1]+.03,ct[2]+.0065),-.1,.2,tag='coffee'); item('mugC',mug('glazeB'),(ct[0]+.10,ct[1]-.10,ct[2]),2.4,.35,tag='coffee'); item('plantC',pot(.055,.08,'glazeW')+pothos(9,.10),(ct[0]+.32,ct[1]+.06,ct[2]),0,.5,tag='coffee')
    item('plantBig',bigplant(),(-3.55,2.35,0)); item('floorlamp',floorlamp(),(.62,2.35,0),0,4.0,tag='prop'); item('artBig',[(m,q) for m,q in frame(1.15,.78,'art0','oak')],(-.7,Y0+.012,1.12),0,2.5,tag='wall'); item('artS1',frame(.36,.48,'artcat2','black'),(X0+.012,1.45,1.25),-np.pi/2,tag='wall'); item('artS2',frame(.36,.48,'art2','black'),(X0+.012,1.92,1.25),-np.pi/2,tag='wall')
    # kitchen things
    iz=.92; I=lambda n,p,x,yy,rot=0,m=.5: item(n,p,(x,yy,iz),rot,m,tag='island'); I('fruit',vase([(.055,0),(.075,.006),(.135,.060),(.150,.085)],'walnut',56),2.95,.35,m=.7)
    for i,(x,yy,z) in enumerate(((-.05,.02,.052),(.055,-.02,.052),(.0,-.065,.052),(.02,.065,.055),(.005,0,.115))): item(f'orange{i}',[(orange(),'orange'),(move(cyl(.004,.003,.001,8),(0,0,.0345)),'stem')],(2.95+x,.35+yy,iz+z),i*1.1,.18,shape='SPHERE',tag='island')
    I('flour',vase([(.070,0),(.074,.01),(.074,.19),(.060,.205)],'glazeW',56)+[(cylz(.062,.205,.225),'cork')],2.98,-.35,m=1.2); I('mugK1',mug('glazeT'),2.78,-.62,1.0,.35); I('mugK2',mug('glazeW'),2.90,-.72,2.0,.35)
    for i in range(7): item(f'plate{i}',[(plate(),'porcelain')],(3.08,-.78,iz+i*.0085),0,.4,tag='island')
    item('roll',[(cyl(.07,.012,.003,40),'walnut'),(cylz(.012,.01,.31),'walnut'),(lathe([(.02,.015),(.058,.015),(.060,.017),(.060,.253),(.058,.255),(.02,.255)],56),'tissue')],(3.05,.02,iz),0,.4,tag='island')
    for n_,p,x,yy in (('kettle',vase([(.075,0),(.095,.02),(.090,.12),(.050,.185),(.0,.20)],'steel',56)+[(tube([(-.06,0,.17),(-.11,0,.19),(-.12,0,.12),(-.09,0,.06)],.010,10),'black'),(tube([(.07,0,.09),(.13,0,.14),(.15,0,.17)],[.018,.012,.009],12),'steel')],4.32,-.6),('crock',vase([(.055,0),(.062,.01),(.062,.15)],'glazeW')+[(tube([(.01*i,.01,.03),(.03*(i-1.5),.02*(i%2),.30)],[.006,.007],8),'oak') for i in range(4)],4.36,.2),('toaster',[(rboxz(.17,.29,.18,.03),'steel'),(box(-.05,-.02,-.10,.10,.176,.183,.001),'black'),(box(.02,.05,-.10,.10,.176,.183,.001),'black')],4.32,-1.3)): item(n_,p,(x,yy,.90),0,1.0,tag='counter')
    item('rug',[(rugmesh(),'rug')],(-.9,.55,0)); item('dock',dock(),(2.36,Y0+.02,0)); item('box',carton(),(3.35,-2.15,0),.35,.8,tag='prop')
def rboxz(x,y,z,r=.003): return move(rbox((x,y,z),r,2),(0,0,z/2))
def plate(): return lathe(fillet([(0,0),(.055,0),(.060,.004),(.118,.018),(.122,.020),(.120,.0225),(.062,.008),(0,.006)],.004,3),64)
def orange(): v,f=sphere(.036,32,20); r=np.linalg.norm(v,axis=1); return v*np.array([1,1,.95]),f
def cactus(s=1.0):
    t=np.linspace(0,1,16); V=[];F=[];n=48
    for i,q in enumerate(t):
        r=.040*s*np.sin(np.pi*(.12+.88*q))**.55 if q<1 else .001
        for k in range(n): a=2*np.pi*k/n; rr=r*(1+.13*np.cos(12*a)); V.append((rr*np.cos(a),rr*np.sin(a),q*.10*s))
    for i in range(15):
        for k in range(n): a=i*n+k; b=i*n+(k+1)%n; F+=[(a,b,b+n),(a,b+n,a+n)]
    return np.array(V),np.array(F)
def globe(): t=np.linspace(-1.9,1.25,24); return [(cyl(.055,.012,.004,40),'walnut'),(cylz(.006,.010,.045),'brass'),(tube([(.098*np.cos(a),0,.14+.098*np.sin(a)) for a in t],.0035,8),'brass'),(sphere(.086,48,28,(0,0,.14)),'globe')]
def clock(): return [(move(cyl(.075,.035,.006,56),(0,-.0175,.080),Rx(-np.pi/2)),'black'),(move(cyl(.066,.002,.0005,56),(0,.017,.080),Rx(-np.pi/2)),'paper'),(box(-.002,.002,.019,.0205,.080,.128,.0005),'black'),(move(box(-.0025,.0025,.019,.0205,0,.036,.0005),(0,0,.080),Ry(d(65))),'black'),(box(-.05,-.03,-.02,.02,0,.012,.003),'black'),(box(.03,.05,-.02,.02,0,.012,.003),'black')]
def pothos(seed,spread=.13):
    r=np.random.default_rng(seed); P=[]
    for i in range(20): a=r.uniform(0,6.28); l=r.uniform(.4,1)*spread; q=np.linspace(0,1,6)[:,None]; e=np.array([np.cos(a)*l,np.sin(a)*l,r.uniform(.03,.13)]); s=np.array([0,0,.07]); pts=s+(e)*q+np.array([0,0,.05])*np.sin(q*np.pi); P+=[(tube(pts,.0014,5,False),'stem'),(move(leaf(.062,.052,.6,.2,8,1,.001,i),pts[-1],Rz(a)@Ry(d(r.uniform(5,45)))),'leaf')]
    return P
def rugmesh():
    n,m=120,84; X,Y=np.meshgrid(np.linspace(-1.55,1.55,n),np.linspace(-1.05,1.05,m),indexing='ij'); Z=np.full(X.shape,.010); I=np.arange(n*m).reshape(n,m); a,b,c,e=I[:-1,:-1].ravel(),I[1:,:-1].ravel(),I[1:,1:].ravel(),I[:-1,1:].ravel(); return np.stack([X,Y,Z],-1).reshape(-1,3),np.concatenate([np.stack([a,b,c],1),np.stack([a,c,e],1)])
def dock(): return [(box(-.155,.155,0,.085,0,.235,.018),'shell'),(box(-.150,.150,.06,.175,0,.014,.005),'shell'),(box(-.125,.125,.080,.087,.02,.115,.004),'dockdark'),(box(-.045,-.015,.10,.155,.012,.018,.002),'brass'),(box(.015,.045,.10,.155,.012,.018,.002),'brass'),(box(-.030,.030,.084,.0865,.170,.174,.0008),'dockled')]
def carton():
    w,l,h,t=.42,.42,.16,.004; P=[(box(-w/2,w/2,-l/2,l/2,0,t,.0005),'carton')]+[(box(-w/2,w/2,s*l/2-t/2,s*l/2+t/2,0,h,.0005),'carton') for s in (-1,1)]+[(box(s*w/2-t/2,s*w/2+t/2,-l/2,l/2,0,h,.0005),'carton') for s in (-1,1)]
    for s in (-1,1): P.append((move(box(-w/2,w/2,0,.16,-t/2,t/2,.0005),(0,s*l/2,h),(Rx(d(-38)) if s>0 else Rz(np.pi)@Rx(d(-52)))),'carton'))
    return P
def build():
    ITEMS.clear(); shell(); sofa(); coffee(); credenza(); bookcase(); kitchen(); dress(); return ITEMS
def merged(it,seed=0):
    r=np.random.default_rng(seed); ms=sorted({m for _,m in it['parts']}); v,f=join(*[q for q,_ in it['parts']]); G=[]
    for (q,_),m in it['parts']: e=np.ptp(q,0); o=np.argsort(-e,kind='stable'); G.append((q-q.mean(0))[:,o]+r.uniform(-9,9,3))
    return v,f,np.concatenate([np.full(len(q[1]),ms.index(m)) for q,m in it['parts']]),ms,np.concatenate(G)
if __name__=='__main__':
    import json; I=build(); o={}; meta={}
    for k_,(n,it) in enumerate(I.items()): v,f,mi,ms,g=merged(it,k_); o[n+'|G']=g.astype(np.float32); o[n+'|V']=v.astype(np.float32); o[n+'|F']=f.astype(np.int32); o[n+'|M']=mi.astype(np.int16); meta[n]=dict(loc=it['loc'],rot=it['rot'],R=it.get('R'),dyn=it['dyn'],shape=it['shape'],tag=it['tag'],mats=ms)
    np.savez('data/house_new.npz',meta=json.dumps(meta),**o); import os; os.replace('data/house_new.npz','data/house.npz'); print(len(I),'items',sum(len(o[k]) for k in o if k.endswith('F')),'tris',sorted({m for q in meta.values() for m in q['mats']}))
