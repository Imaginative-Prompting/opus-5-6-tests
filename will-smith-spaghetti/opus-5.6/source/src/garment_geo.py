# Pure-numpy garment geometry shared by the cloth solver and Blender
import numpy as np
n_=lambda v: np.asarray(v,float)/max(np.linalg.norm(v),1e-9)
def collar_curve(n,lift=0.,out=0.):
    a=np.linspace(0,2*np.pi,n,endpoint=False); return np.stack([(71+out)*np.sin(a),-168-26*np.cos(a)+19*np.sin(a)**2+lift,-100+(76+out)*np.cos(a)],1)
def cuff_frame(E,W,s):
    w=n_(W-E); u=n_(np.cross([0,1.,0],w)); v=np.cross(w,u); return u,v,w
def rib_tube(C,U,N,prof,nr,amp,seg):
    # ribbed band: closed curve C (n,3), in-plane outward N, along-band axis U; prof: list of (axis offset, outward offset)
    n=len(C); p=np.array(prof,float); t=np.linspace(0,1,len(p)); s=np.linspace(0,1,seg); ax=np.interp(s,t,p[:,0]); ou=np.interp(s,t,p[:,1]); r=np.cos(np.arange(n)/n*2*np.pi*nr); r=np.sign(r)*np.abs(r)**.7; V=np.concatenate([C+U*a+N*(o+amp*r*np.sin(np.pi*min(max(k,.0),1))**.35)[:,None] for a,o,k in zip(ax,ou,s)]); Q=np.array([[i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j] for i in range(seg-1) for j in range(n)]); return V,Q
def collar_mesh():
    n=960; C=collar_curve(n,0,0); T=np.roll(C,-1,0)-np.roll(C,1,0); T/=np.linalg.norm(T,axis=1,keepdims=True); O=C-np.array([0,0,-100.]); O[:,1]=0; O/=np.linalg.norm(O,axis=1,keepdims=True); U=np.cross(O,T); U*=np.sign(U[:,1:2]); U=.94*U-.34*O*1.; U/=np.linalg.norm(U,axis=1,keepdims=True); N=np.cross(T,U); N*=np.sign((N*O).sum(1,keepdims=True))
    prof=[(-24,7.6),(-19,8.9),(-12,9.6),(-4,8.6),(5,7.2),(9.5,5.6),(11.2,3.2),(10.4,.8),(7,-.4),(-4,-.2),(-24,1.0)]; return rib_tube(C,U,N,prof,72,.62,40)
def cuff_mesh(L=62.,R=35.5,rw=30.5):
    # local frame: +z towards the hand, wrist at the origin
    n=560; a=np.linspace(0,2*np.pi,n,endpoint=False); O=np.stack([np.cos(a),np.sin(a),0*a],1); C=O*1.; U=np.tile([0,0,1.],(n,1)); prof=[(-40,37.5),(-36,38.2),(-20,37.4),(0,35.2),(14,33.6),(21,32.4),(23,30.6),(21,28.9),(12,29.0),(-8,30.5)]; prof=[(x,y-1.) for x,y in prof]; return rib_tube(C,U,O,prof,44,.60,44)


def seat(V,under=0.):
    # settle the knit under the collar band: no peaks beside the neck
    V=np.array(V,float); a=np.arctan2(V[:,0],V[:,2]+100); s_,c_=np.sin(a),np.cos(a); Cy=-168-26*c_+19*s_**2; rho=np.hypot(V[:,0],V[:,2]+100)-np.hypot(71*s_,76*c_); t=np.clip((rho-30)/85,0,1); k=(1-t*t*(3-2*t))*(V[:,1]>-260); top=Cy-7-.24*np.maximum(rho,0)-under; q=(V[:,1]-top)/3.; ex=3.*np.where(q>12,q,np.log1p(np.exp(np.minimum(q,12)))); V[:,1]-=k*ex; return V
def chest():
    d=np.load('work/chest.npz'); V,Q=seat(d['V'],13.),d['Q']; k=(np.hypot(V[:,0],V[:,2]+100)<92)&(V[:,1]>-300); return V,Q[k[Q].all(1)]
def loop_uv(V0,Q,reg,J):
    # knit columns: around the body / around each sleeve, rows along it; unwrapped per face so nothing smears at the seam
    a=np.arctan2(V0[:,0],V0[:,2]+104); U=np.zeros((len(V0),2)); U[:,0]=a; U[:,1]=V0[:,1]; R=np.full(len(V0),165.)
    for s in(1,-1):
        S,E,W=J[s]; u,w=n_(E-S),n_(W-E); n=n_(np.cross(u,w)); bis=n_(u+w); fore=(V0-E)@bis>0; m=reg==s
        for f,(o,ax,base) in((False,(S,u,0.)),(True,(E,w,318.))): q=m&(fore==f); P=V0[q]-o; U[q,0]=np.arctan2(P@n,P@np.cross(n,ax)); U[q,1]=base+P@ax; R[q]=62.
    fr=np.where((reg[Q]==reg[Q[:,:1]]).all(1),reg[Q[:,0]],0); A=U[Q].copy()
    mixed=(reg[Q]!=reg[Q[:,:1]]).any(1); A[mixed,:,0]=a[Q[mixed]]; A[mixed,:,1]=V0[Q[mixed]][:,:,1]; RR=np.where(fr==0,165.,62.)[:,None]; d=A[:,:,0]-A[:,:1,0]; A[:,:,0]=(A[:,:1,0]+(d+np.pi)%(2*np.pi)-np.pi)*RR; return A.reshape(-1,2)
def garment_object(V,m,mt):
    from bl import mesh
    Q=m['Q']; o=mesh('sweater',V,Q,mt); uv=np.load('work/knit_uv.npy'); l=o.data.uv_layers.new(name='UVMap'); l.data.foreach_set('uv',uv.astype(np.float32).ravel()); return o
