"""Fits his grip on the edge of the drawing: fingers on the front, thumb behind, nothing through the paper. Sheet axes (inward-positive r mirrored), u up, n to the viewer. -> work/grip.npz"""
import sys,time; sys.path.insert(0,'src/lib')
import numpy as np, torch, hand as HD, rig as K
from scipy.optimize import minimize
torch.set_num_threads(2); who='PAPA'; k=HD.SHAPE[who]['scale']; T=torch.float32
rr,uu=np.meshgrid(np.arange(7,21.01,.6),np.arange(-15,9,.6)); S=np.stack([rr.ravel(),uu.ravel(),np.zeros(rr.size)],1)      # left hand holds the r=+21 edge
fore=K.n_(np.array([-.06,.42,.90]))
def parts(x):
    fd=K.n_(x[0:3]); pn=x[3:6]; A=K.frame(fd,pn); w=x[6:9]*10; p=HD.pose_channels(ind=(x[9]*60,x[13]*30,x[14]*15),mi=(x[10]*60,x[13]*32,x[14]*15),ri=(x[11]*60,x[13]*32,x[14]*15),pi=(x[12]*60,x[13]*30,x[14]*15),spread=.55,th=(x[15]*20,x[16]*20,x[17]*20),thop=x[18]*20); return A,w,p
def cost(x,full=False):
    A,w,p=parts(x); B=HD.bones(who,p); L=(S-w)@A/k; f=HD.base_sdf(who,B)
    with torch.no_grad(): d=f(tuple(torch.tensor(L[:,i],dtype=T) for i in range(3))).numpy()*k
    pads=(HD.tips(who,p))@A.T+w; J=np.array([B[q][0] for q in HD.F4+['th']])*k@A.T+w
    fr=pads[:4,2]-0.10; th=pads[4,2]+0.10; c=60*np.mean(np.minimum(d,0)**2)*20+np.sum(fr**2)*1.2+3*th**2
    c+=0.6*np.sum(np.maximum(pads[:4,0]-18.6,0)**2)+.6*max(pads[4,0]-18.8,0)**2                       # pads well on the sheet
    c+=0.4*np.sum(np.maximum(1.0-J[:4,2,2],0)**2)                                                     # knuckles in front
    ang=np.degrees(np.arccos(np.clip(A[:,0]@fore,-1,1))); c+=(max(ang-28,0)/14)**2; c+=0.15*np.sum((x[9:13]-np.mean(x[9:13]))**2)*10+0.25*np.sum((x[15:19])**2)+.25*(x[13]-1)**2+.2*(x[14]-.8)**2+0.02*((w[1]+13)**2)
    c+=2*np.sum(np.maximum(np.abs(x[9:19])-1.75,0)**2)
    if full: print('cost',round(c,3),'deepest',d.min().round(3),'pads n',pads[:,2].round(2),'pads r',pads[:,0].round(1),'u',pads[:,1].round(1),'wrist',w.round(2),'angle to forearm',ang.round(1),'fd',A[:,0].round(3),'pn',A[:,1].round(3))
    return c
x0=np.r_[-.42,.48,.77,-.62,.12,-.77, 2.55,-1.2,-.62, .85,.85,.85,.85, 1.,.6, .2,.3,.3,.2]
t0=time.time(); best=None
for s in range(3):
    r=np.random.default_rng(s); x=x0+r.normal(size=len(x0))*0.06*(s>0); 
    for _ in range(3): q=minimize(cost,x,method='Powell',options=dict(maxfev=1500,xtol=1e-3,ftol=1e-4)); x=q.x
    print(s,round(q.fun,3),round(time.time()-t0,1),'s'); best=q if best is None or q.fun<best.fun else best
cost(best.x,True); A,w,p=parts(best.x); print({a:np.round(v,1).tolist() for a,v in p.items()}); np.savez('work/grip.npz',fd=A[:,0],pn=A[:,1],w=w)
