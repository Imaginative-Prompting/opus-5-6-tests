# The small pink body in the inner corner of each eye, shaped to fill the socket corner.  -> work/caruncle.npz (V,Q both eyes, head space)
import numpy as np
def ball(c,r,tilt=0.,seed=1.):
    n,m=22,28; u=np.linspace(0,np.pi,n); w=np.linspace(0,2*np.pi,m,endpoint=False); U,W=np.meshgrid(u,w,indexing='ij'); d=np.stack([np.sin(U)*np.cos(W),np.sin(U)*np.sin(W),np.cos(U)],2).reshape(-1,3); k=1+.035*np.sin(d[:,0]*7+seed)*np.sin(d[:,1]*6)+.025*np.sin(d[:,1]*11+2*seed); P=d*k[:,None]*r; a=np.radians(tilt); P=np.stack([P[:,0]*np.cos(a)-P[:,1]*np.sin(a),P[:,0]*np.sin(a)+P[:,1]*np.cos(a),P[:,2]],1)+c
    return P,np.array([[i*m+j,(i+1)*m+j,(i+1)*m+(j+1)%m,i*m+(j+1)%m] for i in range(n-1) for j in range(m)])
def build():
    # flush with the skin at the very corner, then dipping back towards the eyeball
    A,q=ball([19.35,-5.35,.62],[2.75,1.95,.95],-8.); A[:,2]+=.36*(A[:,1]+5.35)-.10*(A[:,0]-19.35); B_,_=ball([21.7,-5.25,-2.9],[2.4,1.6,2.5],-10.,2.); P=np.concatenate([A,B_]); Q=np.concatenate([q,q+len(A)]); return np.concatenate([P,P*[-1,1,1]]),np.concatenate([Q,Q[:,::-1]+len(P)])
if __name__=='__main__': V,Q=build(); np.savez('work/caruncle.npz',V=V,Q=Q); print(V.min(0),V.max(0))
