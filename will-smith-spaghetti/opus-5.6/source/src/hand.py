# Right hand (mirror for the left).  Frame: x radial (thumb side), y distal, z palmar; wrist at the origin.  A posed skeleton skinned as an implicit surface.
import sys, time, numpy as np; sys.path.insert(0,'src'); from sdf import *; import choreo as ch
from scipy.interpolate import CubicSpline
n_=lambda v: np.asarray(v,float)/max(np.linalg.norm(v),1e-9)
def spl(p,n): p=np.array(p,float); t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; return CubicSpline(t/t[-1],p)(np.linspace(0,1,n))
MCP=dict(i=(25.,94,-5.),m=(3.,98,-9.),r=(-18.5,91.5,-6.5),p=(-37.,80,-.5)); SEG=dict(i=(46.,27.5,14.),m=(51.,31.,14.5),r=(47.,29.,14.),p=(37.,22.,12.5),t=(47.,37.,17.))
RAD=dict(i=(11.4,9.6,10.1,8.4,8.7,7.4),m=(11.6,9.9,10.4,8.6,8.9,7.6),r=(11.2,9.4,9.8,8.1,8.4,7.1),p=(10.2,8.2,8.6,7.0,7.3,6.2))   # knuckle, mid 1, PIP, mid 2, DIP, tip
CMC=np.array([23.,19.,9.])
def chain(M,T,seg,bend,k=.45):
    # planar finger: PIP flexion found so the pulp centre reaches T, DIP follows at k; `bend` points to the back of the bent finger
    a,b,c=seg; T=np.asarray(T,float); d=np.linalg.norm(T-M)
    def rel(q): 
        p=[np.zeros(2),np.array([a,0.])]; p.append(p[1]+b*np.array([np.cos(q),-np.sin(q)])); e=q*(1+k); p.append(p[2]+c*np.array([np.cos(e),-np.sin(e)])); return np.array(p)
    q=np.linspace(.02,2.1,400); L=np.array([np.linalg.norm(rel(x)[3]) for x in q]); x=q[np.argmin(np.abs(L-d))]; P=rel(x); e=P[3]/np.linalg.norm(P[3]); u=n_(T-M); w=np.asarray(bend,float); w=n_(w-(w@u)*u); f=np.array([-e[1],e[0]]); 
    return np.array([M+u*(p@e)+w*(p@f) for p in P])
def curl(M,ang,seg,spread=0.,twist=0.):
    # forward kinematics: three flexion angles (deg) towards the palm (+z)
    a=np.radians(np.cumsum(ang)); s=np.radians(spread); p=[np.asarray(M,float)]
    for L,t in zip(seg,a): d=np.array([np.sin(s)*np.cos(t)+twist*np.sin(t),np.cos(s)*np.cos(t),np.sin(t)]); p.append(p[-1]+L*n_(d))
    return np.array(p)
def pose(kind):
    P={}
    if kind=='grip':
        a=ch.AXIS_H; p0=ch.PINCH_H; r=n_(np.array([1.,0,0])-a[0]*a); n=np.cross(a,r)
        P['i']=chain(np.array(MCP['i']),p0+n*8.8+r*.5-a*1,SEG['i'],(.10,.55,-.75),.12); P['m']=chain(np.array(MCP['m']),p0-r*8.6-n*5.0+a*10,SEG['m'],(.05,.6,-.75),.42)
        P['r']=chain(np.array(MCP['r']),p0-r*21-n*13+a*8,SEG['r'],(-.02,.6,-.75),.45); P['p']=chain(np.array(MCP['p']),p0-r*36-n*20-a*2,SEG['p'],(-.08,.6,-.7),.45)
        P['t']=chain(CMC,p0+r*7.2-n*7.4-a*7,SEG['t'],(.85,-.25,-.2),.12)
    else:
        P['i']=curl(MCP['i'],(24,30,16),SEG['i'],5); P['m']=curl(MCP['m'],(27,32,17),SEG['m'],1); P['r']=curl(MCP['r'],(30,35,18),SEG['r'],-4); P['p']=curl(MCP['p'],(30,34,18),SEG['p'],-11); P['t']=chain(CMC,np.array([54.,92.,30.]),SEG['t'],(.8,.1,-.5),.25)
    return P
def build(kind,h=.8):
    P=pose(kind); f=Field((-66,-62,-46),(84,190 if kind!='grip' else 160,112),h); F={}
    # wrist and palm
    f.tube([(0,-62,1),(0,-30,1),(0,-4,0)],[25,25.5,26],k=2,scale=(1.12,1,.80))
    for k,x0 in(('i',13),('m',3),('r',-8),('p',-17)): m=np.array(MCP[k]); f.tube([(x0,6,-3),(x0*.45+m[0]*.55,50,-7+.3*m[2]),m-[0,3,0]],[14,12.2,11.2],k=9)
    f.ell((-1,50,3),(34,42,12.5),k=10); f.ell((-26,42,10),(13.5,33,12.5),k=10)                                          # palm pad, hypothenar
    t=P['t']; f.tube([t[0]+[-6,-6,0],(t[0]+t[1])/2+[-2,0,2],t[1]],[15.5,15.6,11.6],k=10); f.ell((t[0]+t[1])/2+[-7,2,5],(15,23,13),k=9)      # thenar
    f.ell((10,88,8),(20,8,7),k=8); f.ell((-17,83,8),(20,8,7),k=8)                                                         # pads under the knuckles
    # web between thumb and index
    w=(np.array(MCP['i'])+t[1])/2; f.ell((w+[24,56,4])/2*np.array([1,1,1]),(11,17,6.5),k=9)
    tr=(12.0,10.6,11.2,9.6,9.9,8.2)
    for k in('p','r','m','i','t'):
        p=P[k]; r=RAD[k] if k!='t' else tr; g=Field.__new__(Field); g.h=f.h; g.lo=f.lo; g.n=f.n; g.F=np.full(f.n,1e3,np.float32)
        u=n_(p[3]-p[2]); tip=p[3]; pts=[p[0],(p[0]+p[1])/2,p[1],(p[1]+p[2])/2,p[2],p[2]+(tip-p[2])*.62,tip]; g.tube(pts,[r[0],r[1],r[2],r[3],r[4],(r[4]+r[5])/2+.35,r[5]],k=1.0)
        # palmar pads, flat back at the nail
        bk=n_(np.cross(np.cross(p[3]-p[2],p[1]-p[2]) if np.linalg.norm(np.cross(p[3]-p[2],p[1]-p[2]))>1 else [1,0,0],p[3]-p[2])); 
        if k!='t' and bk[2]>0 and kind!='grip': bk=-bk
        if k=='t': bk=n_(np.array([.45,.25,-.8]) if kind=='grip' else np.array([.35,.3,-.88])); bk=n_(bk-(bk@u)*u)
        else:
            c=p[1]-(p[0]+p[2])/2; bk=n_(c-(c@u)*u) if np.linalg.norm(c)>4 else n_(np.array([0,0,-1.])+0*u)
        for a,b,s in((p[0],p[1],.95),(p[1],p[2],.9)): m=(a+b)/2; e=n_(b-a); q=n_(bk-(bk@e)*e); g.ell(m-q*r[1]*.36,(r[1]*.93,)*3,k=6)
        g.ell(p[2]+(tip-p[2])*.62-bk*1.6,(r[5]+.9,)*3,k=4); F[k]=(p,bk,u,r); f.F[...]=0+f.F
        # neighbouring fingers stay separate surfaces: small blend only near the knuckles
        kk=5.0; A,B=f.F,g.F; d0=np.maximum(kk-np.abs(A-B),0)/kk; gx=[f.lo[i]+np.arange(f.n[i])*f.h for i in range(3)]; near=np.exp(-(((gx[0][:,None,None]-p[0][0])**2+(gx[1][None,:,None]-p[0][1])**2+(gx[2][None,None,:]-p[0][2])**2)/(23. if k!='t' else 30.)**2)).astype(np.float32); f.F[...]=np.minimum(A,B)-d0*d0*kk/4*np.clip(near*1.6,.04,1)
    # knuckles, tendons, veins on the back; creases
    for k in 'imrp':
        m=np.array(MCP[k]); f.stroke([m+[0,-2,-RAD[k][0]]],1.3,6.5); x0=dict(i=10,m=3,r=-5,p=-12)[k]; pts=spl([m+[0,-10,-11.5],((m[0]+x0)/2,46,-16.5),(x0*.8,16,-17)],14); 
        for q in pts:
            zz=np.arange(-40,0,.5); v=sample(f.F,f.lo,f.h,np.stack([np.full(len(zz),q[0]),np.full(len(zz),q[1]),zz],1))[:,0]; i=np.argmax(v<0); q[2]=zz[i]
        f.stroke(pts,np.interp(np.linspace(0,1,14),[0,.15,.8,1],[.3,1.15,.7,.1]),2.6)
    rg=np.random.default_rng(2)
    for path in([(14,84,0),(9,66,0),(11,48,0),(4,30,0),(8,8,0)],[(-9,80,0),(-10,62,0),(-3,46,0),(4,30,0)],[(-28,70,0),(-24,52,0),(-14,38,0),(-12,14,0)]):
        pts=spl(path,22)
        for q in pts: zz=np.arange(-40,0,.5); v=sample(f.F,f.lo,f.h,np.stack([np.full(len(zz),q[0]),np.full(len(zz),q[1]),zz],1))[:,0]; i=np.argmax(v<0); q[2]=zz[i]
        f.stroke(pts,.75,1.7)
    for k,(p,bk,u,r) in F.items():
        for j,(am,off) in enumerate(((.42,(-3.4,-1.2,1.1,3.3)),(.30,(-1.5,.9)))):
            c=p[1+j]; e=n_(p[2+j]-p[j]); q=n_(bk-(bk@e)*e) if k=='t' else n_(c-(p[j]+p[2+j])/2) if np.linalg.norm(c-(p[j]+p[2+j])/2)>1.5 else bk; s=np.cross(e,q); R=r[2+2*j]
            for o in off: th=np.linspace(-.85,.85,9); f.stroke([c+e*(o+.8*np.cos(2*x+o))+(q*np.cos(x)+s*np.sin(x))*(R+.2) for x in th],[-am*np.cos(x*1.5)*rg.uniform(.7,1.2) for x in th],.85)
            for o in(-.8,1.3): th=np.linspace(-.8,.8,7); f.stroke([c+e*o+(-q*np.cos(x)+s*np.sin(x))*(R+.4) for x in th],-.55,1.0)
    return f,F
def nails(F):
    # thin curved plates set into the back of each fingertip
    Vs=[];Qs=[];o=0
    for k,(p,bk,u,r) in F.items():
        s=np.cross(u,bk); R=r[5]*(1.0 if k!='t' else 1.02); L=dict(t=15.5,i=12.6,m=13,r=12.4,p=10.4)[k]; W=dict(t=.98,i=.90,m=.92,r=.90,p=.86)[k]; c=p[3]-u*L*.74; nu,nv=22,18; V=[]
        for a in np.linspace(0,1,nu):
            for b in np.linspace(-1,1,nv):
                end=(1-.28*max(0,(a-.72)/.28)**2*b*b*0); wd=W*(1-.10*(1-a)**2)*(np.sqrt(max(1-max(0,(a-.86)/.17)**2*.75,0)) )*(np.sqrt(max(1-max(0,(.16-a)/.19)**2,0))); th=b*wd*1.02; hgt=R+1.05-1.9*max(a-.5,0)**2*2.0-.45*(1-a)**2-.35*abs(b)**3; V.append(c+u*(L*(a+.05*b*b*(-1 if a>.5 else 1)*abs(a-.5)*2))+(bk*np.cos(th)*hgt+s*np.sin(th)*hgt*1.02))
        V=np.array(V); Q=np.array([[i*nv+j,(i+1)*nv+j,(i+1)*nv+j+1,i*nv+j+1] for i in range(nu-1) for j in range(nv-1)]); q=Q[len(Q)//2]; nn=np.cross(V[q[1]]-V[q[0]],V[q[2]]-V[q[0]]); Q=Q if nn@bk>0 else Q[:,::-1]; Vs.append(V);Qs.append(Q+o);o+=len(V)
    return np.concatenate(Vs),np.concatenate(Qs)
def region(V,N,F):
    # skin tone helpers: palm side, knuckles, nail folds
    pal=np.clip(N[:,2]*1.2+.15,0,1); kn=np.zeros(len(V)); tipm=np.zeros(len(V))
    for k,(p,bk,u,r) in F.items():
        for j,R in((1,r[2]),(2,r[4])): e=n_(p[min(j+1,3)]-p[j-1]); q=n_(p[j]-(p[j-1]+p[j+1])/2) if np.linalg.norm(p[j]-(p[j-1]+p[j+1])/2)>1.5 else bk; c=p[j]+q*R; kn=np.maximum(kn,np.exp(-(np.linalg.norm(V-c,axis=1)/(8.5 if j==1 else 6))**2))
        c=p[3]+u*2; d=np.linalg.norm(V-c,axis=1); inn=(V-p[3])@(-bk); tipm=np.maximum(tipm,np.exp(-(d/10)**2)*np.clip(inn/6+.3,0,1)); L=np.linalg.norm(p[3]-p[0]); 
        for a,b in((p[0],p[1]),(p[1],p[2]),(p[2],p[3])):
            e=b-a; t=np.clip(((V-a)@e)/(e@e),0,1); q=V-a-t[:,None]*e; dd=np.linalg.norm(q,axis=1); m=dd<14; uu=n_(e); w=n_(bk-(bk@uu)*uu); pal[m]=np.where((t[m]>.02)&(t[m]<.98),np.clip(-(N[m]@w)*1.3+.1,0,1),pal[m])
    for k in 'imrp': kn=np.maximum(kn,.8*np.exp(-(np.linalg.norm(V-(np.array(MCP[k])+[0,-2,-11]),axis=1)/9)**2))
    return pal,kn,tipm
if __name__=='__main__':
    t=time.time(); h=float(sys.argv[1]) if len(sys.argv)>1 else .9; import raster, cv2; out={}; ims=[]
    for kind in('grip','rest'):
        f,F=build(kind,h); V,Q=mesh(f,relax=4); keep=V[:,1]>-58; N=vnormals(V,Q); nv,nq=nails(F); pal,kn,tp=region(V,N,F); out.update({kind+'_V':V.astype(np.float32),kind+'_Q':Q,kind+'_N':N.astype(np.float32),kind+'_nV':nv.astype(np.float32),kind+'_nQ':nq,kind+'_pal':pal.astype(np.float32),kind+'_kn':kn.astype(np.float32),kind+'_tip':tp.astype(np.float32)}); print(kind,len(V),'%.1f s'%(time.time()-t))
        import forkgeo as fg; fv,fq=fg.mesh(); a=ch.AXIS_H; parts=[(V,Q,(.36,.21,.14)),(nv,nq,(.55,.38,.30))]
        if kind=='grip':
            # fork: axis handle->tip = AXIS_H through the pinch point, concave side up (towards the back of the hand)
            zf=-a; yf=n_(np.array([0,.67,-.74])-np.array([0,.67,-.74])@zf*zf); xf=np.cross(yf,zf); R=np.stack([xf,yf,zf],1); fw=(fv-[0,fg.cy(ch.GRIP),ch.GRIP])@R.T+ch.PINCH_H; parts.append((fw,fq,(.62,.62,.62)))
        c0=np.array([8.,62,26]); 
        for pt,yw,rl in((0,180,0),(0,0,0),(-10,95,0),(35,215,0)):
            A=raster.rot(np.radians([pt,yw,rl])); s=2.35; q=A@c0; cam=np.array([np.radians(pt),np.radians(yw),np.radians(rl),np.log(s),(250-q[0]*s)/100,(280+q[1]*s)/100]); ims.append(raster.clay(parts,cam,(0,0,500,560),scale=1,ss=2))
    np.savez('work/hand.npz',**out); cv2.imwrite('tests/hand.png',np.vstack([np.hstack(ims[:4]),np.hstack(ims[4:])])); print('%.1f s'%(time.time()-t))
