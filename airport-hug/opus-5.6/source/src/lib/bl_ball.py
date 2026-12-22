import numpy as np
u=np.linspace(0,np.pi,20); v=np.linspace(0,2*np.pi,36,endpoint=False); B=np.array([[np.sin(a)*np.cos(b),-np.cos(a),np.sin(a)*np.sin(b)] for a in u for b in v]); F=np.array([[i*36+j,i*36+(j+1)%36,(i+1)*36+(j+1)%36,(i+1)*36+j] for i in range(19) for j in range(36)])[:,::-1]; ang=np.degrees(np.arccos(np.clip(-B[:,1],-1,1)))
def ball(c,R,r,w): return dict(V=B@np.asarray(R,float).T*float(r)+c,F=F,color=np.where(ang[:,None]<11,[[.02]*3],np.where(ang[:,None]<27,[[.16,.09,.05]],[[.85,.83,.80]])),spec=.8)
