import numpy as np
def ball(cx,C,n=48):
    r=C['eye_r']
    u=np.linspace(0,np.pi,n); v=np.linspace(0,2*np.pi,2*n,endpoint=False)
    P=np.array([[np.sin(a)*np.cos(b),-np.cos(a),np.sin(a)*np.sin(b)] for a in u for b in v])*r
    F=[[i*2*n+j,i*2*n+(j+1)%(2*n),(i+1)*2*n+(j+1)%(2*n),(i+1)*2*n+j] for i in range(n-1) for j in range(2*n)]
    ang=np.degrees(np.arccos(np.clip(-P[:,1]/r,-1,1)))
    col=np.where(ang[:,None]<11,[[0.02,0.02,0.02]],np.where(ang[:,None]<27,[[0.16,0.09,0.05]],[[0.82,0.80,0.78]]))
    return dict(V=P+[cx,C['eye_y'],0],F=np.array(F)[:,::-1],color=col,spec=0.8)
