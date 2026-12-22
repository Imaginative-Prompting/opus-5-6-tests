# Sauce that clings between the strands: an iso-surface of strand density, one mesh per frame.  Usage: sauce.py SIM  (reads work/sim/SIM.out, writes work/sauce/fNNNN.npz)
import sys, os, time, numpy as np; sys.path.insert(0,'src'); from numba import njit; import pasta, choreo as ch
def amount(X0):
    # how much sauce each strand point carries: ladled on the middle of the nest, runs down between the strands
    from groom import noise3
    q=X0-ch.PLATE; r=np.hypot(q[...,0]+4,q[...,2]-3); hgt=q[...,1]; P=q.reshape(-1,3); n=noise3(P,17.,3,3).reshape(r.shape); n2=noise3(P,6.,5,2).reshape(r.shape); a=np.clip(1.10-r/58.,0,1)*np.clip(.45+hgt/38.,.2,1.2)+.55*n+.25*n2; return np.clip(a*1.15+.18,0.,1.15)
@njit(fastmath=True,cache=True)
def splat(F,lo,h,A,B,qa,qb,vis,sg):
    R=3.1*sg; i2=1/(2*sg*sg)
    for s in range(len(A)):
        if not vis[s]: continue
        a=A[s]; d=B[s]-A[s]; L=np.sqrt((d*d).sum())+1e-9; k=L/(sg*2.5066)*1.0; n=3
        for u in range(n):
            t=(u+.5)/n; px,py,pz=a[0]+d[0]*t,a[1]+d[1]*t,a[2]+d[2]*t; w=k/n*(qa[s]*(1-t)+qb[s]*t)
            i0,i1=max(int((px-R-lo[0])/h),0),min(int((px+R-lo[0])/h)+1,F.shape[0]-1); j0,j1=max(int((py-R-lo[1])/h),0),min(int((py+R-lo[1])/h)+1,F.shape[1]-1); k0,k1=max(int((pz-R-lo[2])/h),0),min(int((pz+R-lo[2])/h)+1,F.shape[2]-1)
            for i in range(i0,i1+1):
                x=(lo[0]+i*h-px)**2
                for j in range(j0,j1+1):
                    y=x+(lo[1]+j*h-py)**2
                    if y>R*R: continue
                    for l in range(k0,k1+1): z=y+(lo[2]+l*h-pz)**2; F[i,j,l]-=w*np.exp(-z*i2)
def frame(x,am,c,h=.72,sg=1.02,lvl=.80):
    from sdf import Field, mesh, vnormals
    vis=~((c[:,:-1]>0)&(c[:,1:]>0)); A=x[:,:-1][vis].astype(float); Bb=x[:,1:][vis].astype(float); w=.42+1.05*am; qa,qb=w[:,:-1][vis],w[:,1:][vis]; pts=np.concatenate([A,Bb]); lo=pts.min(0)-4; hi=pts.max(0)+4; f=Field(lo,hi,h); f.F[...]=lvl; splat(f.F,f.lo,h,A,Bb,qa,qb,np.ones(len(A),bool),sg); V,Q=mesh(f,relax=2,keep=0); return V.astype(np.float32),Q.astype(np.int32)
def one(a):
    name,i,h=a; n,g,T0,fps,el=pasta.load(name); x,v,c=g(i); am=np.load('work/sauce/amount.npy').copy(); T=T0+(i+1)/fps; el_=g(n-1)[2].any(1); c=c.copy()
    if i==n-1: c[el_]=1
    if T>4.6: k=np.clip((T-4.6)/1.6,0,1); k=k*k*(3-2*k); hung=np.clip((x[...,1]-(ch.TABLE_Y+34))/40,0,1)*el_[:,None]*k; top=.13 if T<11.03 else .05; am=am*(1-hung)+np.minimum(am,top+.30*np.clip(am-.75,0,1))*hung
    V,Q=frame(x,am,c,h); 
    # velocity from the nearest strand point, for motion blur
    from scipy.spatial import cKDTree
    m=c.ravel()==0; _,j=cKDTree(x.reshape(-1,3)[m]).query(V,workers=1); np.savez(f'work/sauce/tmp{i:04d}.npz',V=V.astype(np.float32),Q=Q,vel=v.reshape(-1,3)[m][j].astype(np.float32)); os.replace(f'work/sauce/tmp{i:04d}.npz',f'work/sauce/f{i:04d}.npz'); return len(V)
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    name=sys.argv[1]; os.makedirs('work/sauce',exist_ok=True); n,g,T0,fps,el=pasta.load(name); np.save('work/sauce/amount.npy',amount(np.load('work/sim/nest.npy').astype(float))); t=time.time(); fr=[i for i in range(n) if not os.path.exists(f'work/sauce/f{i:04d}.npz')] if len(sys.argv)<3 else [int(a) for a in sys.argv[2:]]
    with ProcessPoolExecutor(int(os.environ.get('NP','4'))) as ex: r=list(ex.map(one,[(name,i,.72) for i in fr],chunksize=4))
    print('sauce',len(r),'frames, verts',min(r),max(r),'%.1f s'%(time.time()-t))
