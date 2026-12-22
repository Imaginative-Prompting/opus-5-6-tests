# A plain steel dinner fork.  Local frame: x sideways, y concave normal, z from the tine tips towards the handle end; mm.
import numpy as np
LEN=198.
def cy(z): # centre line height
    z=np.asarray(z,float); return np.interp(z,ZS,YS)
ZK=np.array([0,6,14,24,36,48,58,68,80,95,115,140,165,185,198.]); YK=np.array([0,-1.7,-3.7,-5.6,-6.6,-6.0,-4.0,-1.2,1.6,3.6,4.6,3.9,1.6,-1.6,-4.0])
ZS=np.linspace(0,198,400)
def _spl(x,X,Y):
    # natural cubic spline without scipy
    n=len(X); h=np.diff(X); A=np.zeros((n,n)); b=np.zeros(n); A[0,0]=A[-1,-1]=1
    for i in range(1,n-1): A[i,i-1]=h[i-1]; A[i,i]=2*(h[i-1]+h[i]); A[i,i+1]=h[i]; b[i]=3*((Y[i+1]-Y[i])/h[i]-(Y[i]-Y[i-1])/h[i-1])
    c=np.linalg.solve(A,b); i=np.clip(np.searchsorted(X,x,'right')-1,0,n-2); d=x-X[i]; B=(Y[i+1]-Y[i])/h[i]-h[i]*(2*c[i]+c[i+1])/3; return Y[i]+B*d+c[i]*d*d+(c[i+1]-c[i])/(3*h[i])*d**3
YS=_spl(ZS,ZK,YK)
TX=(-9.75,-3.25,3.25,9.75); TL=47.
def tines(n=7):
    # capsule polylines for the simulation: (4,n,3), radius
    z=np.linspace(0,TL,n); return np.stack([np.stack([x*(1-.05*np.clip(1-z/20,0,1)),cy(z),z],1) for x in TX]),1.25
def width(z): return _spl(np.asarray(z,float),np.array([44,48,54,62,70,78,88,100,125,155,180,192,198.]),np.array([24.2,24.6,24.4,22.4,17.6,11.6,7.6,6.4,7.4,10.4,14.2,14.0,9.0]))
def thick(z): return np.interp(z,[0,47,62,80,100,140,180,198],[1.7,2.2,2.6,3.7,4.0,3.2,2.6,2.0])
def _loft(secs):
    n=len(secs[0]); V=np.concatenate(secs); Q=[[i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j] for i in range(len(secs)-1) for j in range(n)]; return V,np.array(Q)
def mesh():
    import os
    if os.path.exists('work/fork.npz'): d=np.load('work/fork.npz'); return d['V'].astype(float),d['Q']      # single-surface version from forkmesh.py
    Vs=[];Qs=[];o=0; m=20; th=np.linspace(0,2*np.pi,m,endpoint=False); sp=lambda c,e: np.sign(c)*np.abs(c)**e
    def add(V,Q):
        nonlocal o; T=np.concatenate([Q[:,[0,1,2]],Q[:,[0,2,3]]]); c=V.mean(0); a,b,d=(V[T[:,i]]-c for i in range(3)); Q=Q if np.einsum('ij,ij->',a,np.cross(b,d))>0 else Q[:,::-1]; Vs.append(V);Qs.append(Q+o);o+=len(V)
    for x in TX:
        S=[]
        for z in np.r_[0,.25,.7,1.4,2.6,4.5,np.linspace(7,TL+4,30)]:
            k=min(1,(z/2.6)**.5) if z<2.6 else 1.; w=np.interp(z,[0,3,12,30,51],[1.5,2.1,2.8,3.3,3.9])*max(k,.06); t=np.interp(z,[0,3,20,51],[1.0,1.5,1.9,2.2])*max(k,.06); S.append(np.stack([x*(1-.05*np.clip(1-z/20,0,1))+w/2*sp(np.cos(th),.72),cy(z)+t/2*sp(np.sin(th),.72),np.full(m,z)],1))
        add(*_loft(S))
    S=[]
    for z in np.r_[43.2,43.5,44,45,46.5,np.linspace(48,193,110),194.5,196,197,197.6,198]:
        k=np.interp(z,[43.2,43.5,44,45,46.5],[.05,.45,.7,.9,1.]) if z<46.5 else np.interp(z,[193,196,197.6,198],[1,.9,.6,.1]); w=width(max(z,44.)); t=thick(z)*max(k,.1)*(1 if z<46.5 else 1); w=w*(k if z>193 else 1.); S.append(np.stack([w/2*sp(np.cos(th),.62),cy(z)+t/2*sp(np.sin(th),.8)-.10*(w/12)**2*np.cos(th)**2*-1,np.full(m,z)],1))
    add(*_loft(S)); return np.concatenate(Vs),np.concatenate(Qs)
# ---- plate (surface of revolution about y), heights above the table
PR=np.array([0,40,72,88,104,120,132,139,141.5]); PH=np.array([5.4,5.4,5.8,8.6,14.2,20.8,24.8,26.0,25.2])
RS=np.linspace(0,141.5,600); HS=_spl(RS,PR,PH)
def plate_h(r): return np.interp(r,RS,HS)
