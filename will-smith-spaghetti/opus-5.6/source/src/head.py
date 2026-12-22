# The head sculpt: built from measured coordinates (mm).  x = his left, y = up, z = forward.
import sys, json, time, numpy as np
sys.path.insert(0,'src'); from sdf import *
from scipy.interpolate import CubicSpline
G=json.load(open('work/face3d.json')); X={k:np.array(v) for k,v in G['X'].items()}
EYE=np.array([33.8,-3.2,-6.9]); ER=12.6
def spl(p,n=40):
    p=np.atleast_2d(np.array(p,float)); t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; return CubicSpline(t/t[-1],p)(np.linspace(0,1,n))
def table():
    b=np.load('work/base.npz'); return b['T'],b['C0']
def lids():
    up=spl(X['c_lid_up'],41); lo=spl(X['c_lid_lo'],41); return up,lo
def build(h=.8,lo=(0,-215,-185),hi=(104,126,48),gapk=1.):
    f=Field(lo,hi,h); T,C0=table(); radial(f.F,f.lo,f.h,C0,T.astype(np.float64))
    # ---- orbit: hollow between brow and lid, nose side of the eye
    f.stroke(spl([(17,3,9),(22,8,9),(30,10.5,8),(38,10.5,5),(46,8,0)],20),[-.5]*3+[-.8]*14+[-.2]*3,6)
    f.stroke([(16.5,-6,9),(18,-14,10)],-1.1,6)
    f.stroke(spl([(18,19,18),(28,20,15.5),(38,20.5,10.5),(47,19,3.5)],16),.5,7)          # brow ridge
    f.stroke([(0,24,30),(10,22,26)],.7,8)
    f.stroke([(38,-24,10),(50,-22,2),(60,-19,-10)],[.5,.9,.4],15)                            # cheek bone
    f.stroke([(24,-20,10),(31,-26,9)],-.5,7)
    # ---- nose
    dors=np.array([(0,9,23.4),(0,3.5,21.2),(0,-4,22.0),(0,-13.5,25.2),(0,-23,29.4),(0,-30.5,33.4)]); r=np.array([8.0,8.0,8.6,9.8,10.8,11.2]); c=dors.copy(); c[:,2]-=r
    f.tube(spl(c,24),np.interp(np.linspace(0,1,24),np.linspace(0,1,6),r),k=13,scale=(1.34,1,1))
    f.ell((0,-35.3,24.4),(13.2,10.0,11.6),k=7)                                               # tip
    f.ell((6.6,-36.4,24.6),(8.0,7.8,9.2),k=5)                                                # tip lobes
    al=np.array([[.90,.0,.436],[0,1,0],[-.436,0,.90]])
    f.ell((15.4,-37.6,15.2),(8.2,8.6,12.0),k=6.5,rot=al)                                     # wing
    f.tube([(0,-43.5,28),(0,-47,23.5),(0,-49.5,18)],[4.6,4.4,4.6],k=5)                       # columella
    f.stroke(spl([(20,-27,17),(24.6,-30.5,12.5),(26.2,-37.5,9),(24,-45,7)],24),np.interp(np.linspace(0,1,24),[0,.25,.8,1],[-.2,-1.1,-1.2,-.4]),2.3)  # wing groove
    f.stroke(spl([(10.5,-30,30),(12.4,-35.5,28.5),(11,-41.5,27)],12),-.45,3.6)               # tip / wing break
    # nostrils
    nr=np.array([[.86,0,.51],[0,1,0],[-.51,0,.86]])
    f.ell((10.8,-44.9,18.0),(4.4,5.8,7.3),k=2.2,op='sub',rot=nr); f.tube([(9.6,-42,18.5),(8,-34,17),(6.5,-27,14)],[3.6,3.0,2.4],k=2,op='sub')
    # ---- mouth area: dental arch swell, philtrum, lips
    f.stroke(spl([(27,-41,10),(32.5,-49,9),(37,-59,5)],16),np.interp(np.linspace(0,1,16),[0,.4,1],[-.5,-.8,0]),4.5)     # soft smile-line
    f.stroke([(37,-34,11),(43,-46,7)],1.0,11)
    topb,ui,li,bot=[spl(X['l_'+k],21) for k in('lip_top','lip_up_in','lip_lo_in','lip_bot')]
    for q in(topb,ui,li,bot): q[-1,0]=0
    s=np.linspace(0,1,21); lam=(1-(1-s)**2.4)                                                  # 0 at corner -> 1 centre
    um=(topb+ui)/2; uh=np.abs(topb[:,1]-ui[:,1])/2; lm=(li+bot)/2; lh=np.abs(li[:,1]-bot[:,1])/2
    zu=6.6+(25.0-6.6)*np.clip(lam,0,1)**1.02; zl=6.4+(24.2-6.4)*np.clip(lam,0,1)**1.04
    ru=np.maximum(uh*1.05,1.1)+.15; rl=np.maximum(lh*1.02,1.0)+.2
    cu=um.copy(); cu[:,2]=zu-ru; cl=lm.copy(); cl[:,2]=zl-rl
    cu[:,1]+=.2; f.tube(cu,ru,k=2.0); f.tube(cl,rl,k=2.0)
    f.ell((0,-66.6,17.6),(5.4,4.4,6.4),k=3.5)                                                 # tubercle
    f.ell((5.2,-75.9,16.2),(9.5,4.6,6.3),k=6)                                               # lower lip pillows
    f.stroke(f.snap([(3.6,-50.5,22),(5.0,-54,23.5),(7.4,-58,22.5)]),[.4,.8,.7],2.0)                   # philtrum columns
    f.stroke(f.snap([(0,-51.5,23),(0,-54,23),(0,-57.5,24.5)]),[-.6,-.9,-.9],2.6)
    f.stroke(f.snap(topb+[0,.5,0]),np.r_[.1,np.full(20,.55)],1.05)                                   # vermilion ridge
    f.stroke(f.snap(topb+[0,-1.0,0]),np.r_[0,np.full(20,-.22)],.9)
    f.stroke(f.snap(bot+[0,-.6,0]),np.r_[0,np.full(20,-.25)],1.6)
    f.stroke([(0,-88.5,18),(9,-87.5,16.5),(17,-84.5,13)],[-1.5,-1.3,-.4],4.2)                 # under the lower lip
    f.stroke([(0,-104,17),(7,-104,16)],1.3,9)                                                 # chin pad
    f.stroke([(29.5,-69.5,7),(31,-73,5.5)],-.5,3.2); f.stroke([(33.5,-67,5),(35,-75,3)],.5,5.5)     # corner node
    # mouth slit and cavity
    line=(ui+li)/2; line[:,1]+=.15
    gap=np.interp(s,[0,.05,.25,1],[.05,.42,.62,.75])*gapk+(gapk>1)*np.interp(s,[0,.05,1],[.3,.7,.6]); up_,dn=line[:,:2].copy(),line[:,:2].copy(); up_[:,1]+=gap; dn[:,1]-=gap
    up_=np.r_[up_,[[-3,up_[-1,1]]]]; dn=np.r_[dn,[[-3,dn[-1,1]]]]; f.prism(np.r_[up_,dn[::-1]],-4,40,k=.8)
    f.ell((0,-70,-10),(23.5,17,21.5),k=2.5,op='sub'); f.ell((0,-74,-26),(19,19,20),k=4,op='sub')
    # ---- eye: ball socket, lids with thickness, crease and fold, bag, tear trough
    up,lo_=lids(); a=np.r_[up,lo_[::-1]][:,:2].copy()
    f.ell(EYE,(ER+2.1,ER+2.1,ER+1.9),k=4.6)
    cr=spl(X['c_crease'],21); cr2=cr.copy(); cr2[:,2]=np.sqrt(np.maximum((ER+2.4)**2-(cr[:,0]-EYE[0])**2-(cr[:,1]-EYE[1])**2,4))+EYE[2]; cr2[:,2]=np.maximum(cr2[:,2],cr[:,2]-.5)
    f.stroke(f.snap(cr2+[0,2.6,0]),np.interp(np.linspace(0,1,21),[0,.15,.5,.85,1],[.2,.8,1.15,1.1,.1]),2.5)
    f.stroke(f.snap(cr2+[0,.1,0]),np.interp(np.linspace(0,1,21),[0,.12,.5,.9,1],[-.2,-1.0,-1.35,-.9,0]),.95)
    bg=spl(X['c_bag'],15); bg[:,2]=np.sqrt(np.maximum((ER+2)**2-(bg[:,0]-EYE[0])**2-(bg[:,1]-EYE[1])**2,1))+EYE[2]; f.stroke(f.snap(bg+[0,-1.2,0]),-.5,2.0); f.stroke(f.snap(bg+[0,2.8,0]),.4,2.6)
    f.ell(EYE,(ER+.12,ER+.12,ER+.12),k=.3,op='sub')
    f.prism(a,-14,40,k=.9)
    f.ell((20.6,-5.2,.8),(2.6,1.7,2.6),k=1.,op='sub')
    # ---- jaw, neck
    f.stroke([(60,-66,-60),(56,-84,-40),(44,-100,-20),(26,-112,-4)],[1.4,1.6,1.2,.5],10)
    f.tube([(0,-40,-104),(0,-80,-101),(0,-112,-95),(0,-150,-95),(0,-190,-102),(0,-216,-108)],[50,54,55,57,61,66],k=18,scale=(1.0,1,1.05))
    f.stroke([(58,-52,-96),(50,-90,-74),(34,-140,-38),(16,-182,-26)],2.6,8.5); f.stroke([(0,-138,-30),(0,-148,-29)],2.4,8); f.stroke([(24,-150,-34),(22,-172,-34)],-1.8,9)
    ear(f)
    return f
def ear_x(y,z):
    t=np.clip((-84-z)/32,0,1.08); return 70.5+19.0*t**.9+2.4*np.sin(np.clip((y+18)/32,-1,1)*1.35)*t-np.maximum(z+85,0)*.85
def ear(f):
    # the auricle is a folded sheet: outline from the profile photo, stand-off from the front photo, folds as offsets of the sheet
    from scipy.ndimage import gaussian_filter
    e=lambda y,z,o=0.: np.array([float(ear_x(y,z))+o,y,z])
    out=spl([(-13,-74),(-3,-76),(5,-81),(10,-88),(11.8,-96),(8.4,-104.6),(-1.5,-112),(-13,-115.0),(-24,-112.8),(-34,-106.8),(-42,-99.8),(-47.6,-93.4),(-49.2,-88),(-46.4,-82.4),(-40,-77),(-28,-74)],90)
    a,b=f.box((54,-58,-124),(102,20,-68)); gx=f.lo[0]+np.arange(a[0],b[0])*f.h; gy=f.lo[1]+np.arange(a[1],b[1])*f.h; gz=f.lo[2]+np.arange(a[2],b[2])*f.h
    Y,Z=np.meshgrid(gy,gz,indexing='ij'); xs=ear_x(Y,Z)
    def dl(p,n=40):
        q=spl(p,n); return np.sqrt(((Y[...,None]-q[:,0])**2+(Z[...,None]-q[:,1])**2).min(-1))
    def bump(p,w): return np.exp(-(dl(p)/w)**2)
    def pit(c,r,n=1.25): return np.exp(-(((Y-c[0])/r[0])**2+((Z-c[1])/r[1])**2)**n)
    off=-14.0*pit((-21.5,-94.8),(9.0,7.6))-8.0*pit((-9.8,-93.6),(4.2,6.6))                       # bowl, upper bowl
    off+=3.3*bump([(-4,-101),(-11,-105.0),(-19,-105.8),(-27,-102.6),(-34,-96.5)],4.2)            # antihelix, broad
    off+=2.0*bump([(-8,-104.5),(-4.4,-98),(-3.6,-90)],2.6)+1.5*bump([(-7,-104.8),(1,-103.4),(6,-99.5)],2.8)   # its two arms
    off-=3.3*bump([(5.6,-89.5),(6.4,-97),(1.4,-105.6),(-8,-110.4),(-18,-111.6),(-27,-107.6),(-34,-102)],2.0)    # scapha
    off-=3.6*pit((0.6,-94.8),(3.2,4.6))
    off+=3.0*bump([(-13.6,-84),(-14.8,-90),(-15.6,-95)],2.2)                                     # crus of the helix
    off+=3.4*bump([(-19,-84.6),(-25.5,-85)],3.4)+3.0*bump([(-33,-92),(-34.6,-97)],3.0)          # tragus, antitragus
    off=gaussian_filter(off,.7/f.h)
    from sdf import sdpoly
    P2=np.array([[sdpoly(y,z,out) for z in gz] for y in gy]); th=1.6+1.9*np.exp(-((Y+43)/8)**2)   # lobe is thicker
    g=np.gradient(xs+off,f.h); cs=1/np.sqrt(1+g[0]**2+g[1]**2)
    A=np.abs(gx[:,None,None]-(xs+off)[None])*cs[None]-th[None]; B=np.broadcast_to(P2[None]+1.2,A.shape); k=2.4; hh=np.maximum(k-np.abs(A-B),0)/k; S=np.maximum(A,B)+hh*hh*k/4
    rim=spl([e(-14.6,-88,-1.5),e(-9.5,-83.6,1.),e(-1,-81.6,2.2),e(6.6,-86.2,1.8),e(10.0,-95,1.4),e(6.8,-103.4,1.4),e(-2,-110.4,1.3),e(-13,-113.2,1.2),e(-24,-111.0,1.0),e(-33.5,-105.2,.4),e(-41,-98.4,-.4)],60)
    F=f.F[a[0]:b[0],a[1]:b[1],a[2]:b[2]]; head=F.copy(); F[...]=S.astype(np.float32)
    f.tube(rim,np.interp(np.linspace(0,1,60),[0,.1,.3,.6,.85,1],[1.7,3.0,3.6,3.3,2.6,1.7]),k=2.2)
    f.tube(spl([e(-34,-98,.6),e(-41.5,-96,.4),e(-45,-90.5,0),e(-42,-84.5,-1)],14),np.interp(np.linspace(0,1,14),[0,.5,1],[3.4,4.2,3.6]),k=5,scale=(.85,1,1))
    f.tube([(82,-24,-91.5),(72,-23.5,-88.5),(62,-23,-86)],[3.0,2.9,2.4],k=2.4,op='sub')
    S=gaussian_filter(F,.55/f.h); k=5.0; hh=np.maximum(k-np.abs(head-S),0)/k; F[...]=np.minimum(head,S)-hh*hh*k/4
if __name__=='__main__':
    h=float(sys.argv[1]) if len(sys.argv)>1 else .8; t=time.time(); f=build(h); t1=time.time(); g=f.mirror(); V,Q=mesh(g,relax=5); print('field %.1fs mesh %.1fs'%(t1-t,time.time()-t1),len(V),len(Q),V.min(0).round(1),V.max(0).round(1)); np.savez('work/head_raw.npz',V=V.astype(np.float32),Q=Q)
