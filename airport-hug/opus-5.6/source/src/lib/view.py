"""CPU rasteriser for fast looks at meshes. No Blender needed."""
import numpy as np, numba as nb
from PIL import Image, ImageDraw
@nb.njit(parallel=True,fastmath=True,cache=True)
def _raster(S,Fc,W,H,zb,tri,ba,bands):
    n=Fc.shape[0]
    for b in nb.prange(bands):
        y0=b*H//bands; y1=(b+1)*H//bands
        for t in range(n):
            i0,i1,i2=Fc[t,0],Fc[t,1],Fc[t,2]
            z0,z1,z2=S[i0,2],S[i1,2],S[i2,2]
            if z0<=0.001 or z1<=0.001 or z2<=0.001: continue
            ax,ay=S[i0,0],S[i0,1]; bx,by=S[i1,0],S[i1,1]; cx,cy=S[i2,0],S[i2,1]
            my=min(ay,by,cy); My=max(ay,by,cy)
            if My<y0 or my>=y1: continue
            mx=min(ax,bx,cx); Mx=max(ax,bx,cx)
            if Mx<0 or mx>=W: continue
            den=(by-cy)*(ax-cx)+(cx-bx)*(ay-cy)
            if abs(den)<1e-12: continue
            ys=max(y0,int(np.floor(my))); ye=min(y1-1,int(np.ceil(My)))
            xs=max(0,int(np.floor(mx))); xe=min(W-1,int(np.ceil(Mx)))
            for y in range(ys,ye+1):
                py=y+0.5
                for x in range(xs,xe+1):
                    px=x+0.5
                    u=((by-cy)*(px-cx)+(cx-bx)*(py-cy))/den
                    v=((cy-ay)*(px-cx)+(ax-cx)*(py-cy))/den
                    w=1-u-v
                    if u<-1e-6 or v<-1e-6 or w<-1e-6: continue
                    iz=u/z0+v/z1+w/z2; z=1/iz
                    if z<zb[y,x]:
                        zb[y,x]=z; tri[y,x]=t
                        ba[y,x,0]=u/z0*z; ba[y,x,1]=v/z1*z; ba[y,x,2]=w/z2*z
def tris(Q):
    Q=np.asarray(Q)
    if Q.shape[1]==3: return Q.astype(np.int64)
    return np.vstack([Q[:,[0,1,2]],Q[:,[0,2,3]]]).astype(np.int64)
def vnormals(V,Tr):
    a,b,c=V[Tr[:,0]],V[Tr[:,1]],V[Tr[:,2]]
    n=np.cross(b-a,c-a); N=np.zeros_like(V)
    for i in range(3):
        for k in range(3): N[:,k]+=np.bincount(Tr[:,i],n[:,k],len(V))
    return N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-12)
def look(eye,tgt,up=(0,0,1)):
    eye=np.asarray(eye,float); f=np.asarray(tgt,float)-eye; f/=np.linalg.norm(f)
    r=np.cross(f,up); r/=np.linalg.norm(r); u=np.cross(r,f)
    return eye,np.stack([r,u,f])
def render(objs,eye,tgt,fov=30,W=600,H=600,bg=(0.19,0.2,0.22),ss=2,lights=None,ao=True,up=(0,0,1)):
    """objs: list of dict(V,F,color=(r,g,b) or per-vertex (n,3), spec). fov is vertical degrees."""
    W2,H2=W*ss,H*ss
    e,R=look(eye,tgt,up)
    fl=0.5*H2/np.tan(np.radians(fov)/2)
    zb=np.full((H2,W2),1e9); tri=np.full((H2,W2),-1,np.int64); ba=np.zeros((H2,W2,3))
    Vs=[];Ts=[];Cs=[];Ns=[];Sp=[];off=0
    for o in objs:
        V=np.asarray(o['V'],float); Tr=tris(o['F'])
        N=vnormals(V,Tr)
        c=np.asarray(o.get('color',(0.75,0.72,0.68)),float)
        if c.ndim==1: c=np.repeat(c[None],len(V),0)
        Vs.append(V);Ns.append(N);Cs.append(c);Sp.append(np.full(len(V),o.get('spec',0.15)));Ts.append(Tr+off);off+=len(V)
    V=np.vstack(Vs);N=np.vstack(Ns);C=np.vstack(Cs);Tr=np.vstack(Ts);Sp=np.concatenate(Sp)
    P=(V-e)@R.T
    S=np.stack([W2/2+P[:,0]/np.maximum(P[:,2],1e-6)*fl,H2/2-P[:,1]/np.maximum(P[:,2],1e-6)*fl,P[:,2]],1)
    _raster(S,Tr,W2,H2,zb,tri,ba,72)
    m=tri>=0
    img=np.empty((H2,W2,3)); img[:]=bg
    t=Tr[tri[m]]; b=ba[m]
    n=(N[t]*b[...,None]).sum(1); n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9
    col=(C[t]*b[...,None]).sum(1); sp=(Sp[t]*b).sum(1)
    pos=(V[t]*b[...,None]).sum(1); vd=e-pos; vd/=np.linalg.norm(vd,axis=1,keepdims=True)
    back=(n*vd).sum(1)<0
    n[back]*=-1
    if lights is None:
        r,u,f=R
        lights=[(-0.55*r+0.65*u-0.6*f,(1.0,0.95,0.88),0.85),(0.8*r+0.15*u-0.5*f,(0.6,0.72,0.95),0.35),(0.3*r+0.5*u+0.8*f,(1,0.95,0.9),0.5)]
    L=np.zeros((len(n),3))+np.array([0.16,0.17,0.2])*(0.7+0.3*n[:,2:3])
    spc=np.zeros((len(n),3))
    for d,cc,i in lights:
        d=np.asarray(d,float); d/=np.linalg.norm(d)
        nd=np.clip(((n*d).sum(1)+0.12)/1.12,0,1)
        L+=nd[:,None]*np.array(cc)*i
        h=vd+d; h/=np.linalg.norm(h,axis=1,keepdims=True)
        spc+=(np.clip((n*h).sum(1),0,1)**40*(nd>0))[:,None]*np.array(cc)*i
    out=col*L+spc*sp[:,None]
    if ao:
        z=np.where(m,zb,np.nan); acc=np.zeros((H2,W2))
        import cv2
        zf=np.where(m,zb,zb[m].max()*1.05 if m.any() else 1).astype(np.float32)
        occ=np.zeros_like(zf)
        for sg in (3*ss,9*ss,22*ss):
            bl=cv2.GaussianBlur(zf,(0,0),sg)
            sc=sg/fl*np.median(zf[m])*1.2 if m.any() else 1
            occ+=np.clip((zf-bl)/sc,0,1)*0.45
        out*=np.clip(1-occ[m],0.25,1)[:,None]
    img[m]=out
    img=np.clip(img,0,None); img=img/(1+0.15*img); img=np.clip(img,0,1)**(1/2.2)
    img=(img*255).astype(np.uint8)
    im=Image.fromarray(img)
    return im.resize((W,H),Image.LANCZOS) if ss>1 else im
def sheet(ims,cols=None,labels=None):
    cols=cols or len(ims); w,h=ims[0].size; rows=(len(ims)+cols-1)//cols
    S=Image.new('RGB',(w*cols,h*rows))
    for i,im in enumerate(ims):
        S.paste(im,((i%cols)*w,(i//cols)*h))
        if labels: ImageDraw.Draw(S).text(((i%cols)*w+8,(i//cols)*h+6),str(labels[i]),fill=(255,230,120))
    return S
