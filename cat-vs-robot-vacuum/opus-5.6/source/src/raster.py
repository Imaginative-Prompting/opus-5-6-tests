"""Tiny CPU rasteriser (numba) for instant previews of meshes. No GPU queue needed."""
import numpy as np
from numba import njit, prange

@njit(cache=True, fastmath=True)
def _raster(P, Z, F, N, col, W, H, img, zb, L, flat):
    for f in range(F.shape[0]):
        a,b,c=F[f,0],F[f,1],F[f,2]
        za,zb_,zc=Z[a],Z[b],Z[c]
        if za<=0.01 or zb_<=0.01 or zc<=0.01: continue
        x0,y0=P[a,0],P[a,1]; x1,y1=P[b,0],P[b,1]; x2,y2=P[c,0],P[c,1]
        area=(x1-x0)*(y2-y0)-(x2-x0)*(y1-y0)
        if abs(area)<1e-9: continue
        mnx=max(0,int(np.floor(min(x0,x1,x2)))); mxx=min(W-1,int(np.ceil(max(x0,x1,x2))))
        mny=max(0,int(np.floor(min(y0,y1,y2)))); mxy=min(H-1,int(np.ceil(max(y0,y1,y2))))
        if mnx>mxx or mny>mxy: continue
        ia=1.0/area
        for y in range(mny,mxy+1):
            for x in range(mnx,mxx+1):
                px=x+0.5; py=y+0.5
                w0=((x1-px)*(y2-py)-(x2-px)*(y1-py))*ia
                w1=((x2-px)*(y0-py)-(x0-px)*(y2-py))*ia
                w2=1.0-w0-w1
                if w0<-1e-6 or w1<-1e-6 or w2<-1e-6: continue
                iz=w0/za+w1/zb_+w2/zc
                if iz<=zb[y,x]: continue
                zb[y,x]=iz
                nx=w0*N[a,0]+w1*N[b,0]+w2*N[c,0]; ny=w0*N[a,1]+w1*N[b,1]+w2*N[c,1]; nz=w0*N[a,2]+w1*N[b,2]+w2*N[c,2]
                l=np.sqrt(nx*nx+ny*ny+nz*nz)+1e-12
                d=(nx*L[0]+ny*L[1]+nz*L[2])/l
                s=0.28+0.72*max(0.0,d)+0.16*max(0.0,-d)
                for k in range(3):
                    img[y,x,k]=s*(w0*col[a,k]+w1*col[b,k]+w2*col[c,k])

def normals(V,F):
    fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])
    N=np.zeros_like(V)
    for k in range(3): 
        for j in range(3): N[:,j]+=np.bincount(F[:,k],fn[:,j],minlength=len(V))
    return N/(np.linalg.norm(N,axis=1)[:,None]+1e-12)

def camera(eye,target,up=(0,0,1)):
    eye=np.asarray(eye,float); f=np.asarray(target,float)-eye; f/=np.linalg.norm(f)
    r=np.cross(f,up); r/=np.linalg.norm(r)+1e-12; u=np.cross(r,f)
    return eye,np.stack([r,u,f])

def render(meshes, eye, target, fov=30, W=640, H=360, light=(-.4,-.5,.8), bg=(.86,.88,.9), up=(0,0,1), ortho=None):
    """meshes: list of (V,F,color or per-vertex colours). Returns uint8 image."""
    img=np.empty((H,W,3)); img[:]=bg; zb=np.zeros((H,W))
    e,R=camera(eye,target,up); L=np.asarray(light,float); L/=np.linalg.norm(L)
    fpx=0.5*W/np.tan(np.radians(fov)/2)
    for V,F,c in meshes:
        V=np.asarray(V,float); F=np.asarray(F,np.int64)
        c=np.asarray(c,float); col=np.broadcast_to(c,(len(V),3)).copy() if c.ndim==1 else c
        q=(V-e)@R.T
        if ortho:
            s=W/ortho; Z=np.full(len(V),1.0)+0*q[:,2]; z=q[:,2]; Zz=np.maximum(z,0.02)
            P=np.stack([W/2+q[:,0]*s,H/2-q[:,1]*s],1); Z=Zz
        else:
            Z=q[:,2]; zz=np.maximum(Z,1e-6); P=np.stack([W/2+q[:,0]/zz*fpx,H/2-q[:,1]/zz*fpx],1)
        _raster(P,Z,F,normals(V,F),col,W,H,img,zb,L,0)
    return (np.clip(img,0,1)**(1/1.0)*255).astype(np.uint8)

def grid(ims,cols):
    h,w=ims[0].shape[:2]; rows=(len(ims)+cols-1)//cols
    o=np.zeros((rows*h,cols*w,3),np.uint8)
    for i,m in enumerate(ims): o[(i//cols)*h:(i//cols)*h+h,(i%cols)*w:(i%cols)*w+w]=m
    return o
