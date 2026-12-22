# eyes of a film frame, zoomed, clay with real (depth-tested) lashes.  eyeshot.py out.png shot:frame ...
import sys, os; sys.path.insert(0,'./src'); os.chdir('.')
import numpy as np, cv2, face, animatic as an, choreo as ch, shots as sh
F=face.Face(); G=dict(np.load('work/groom.npz')); M=dict(np.load('work/mouth.npz')); K=np.load('work/caruncle.npz'); Q=F.Q
import types; src=open('src/actor.py').read(); a=src.index("    def lidk("); b=src.index("    def hairpts("); c=src.index("    def evaluate("); ns=dict(np=np,F_=face,math=__import__('math')); exec("class A_:\n"+src[a:c],ns); A=ns['A_']()
A.G=G; col=G['C'].astype(float).copy(); A.lidk(F,col)
def nrm(V):
    a,b,c,d=(V[Q[:,i]] for i in range(4)); n=np.cross(c-a,d-b); N=np.zeros_like(V)
    for k in range(3): N[:,k]=np.bincount(Q.ravel(),np.repeat(n[:,k],4),len(V))
    return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
def tubes(P,rad):
    n,k=P.shape[:2]; T=np.gradient(P,axis=1); T/=np.linalg.norm(T,axis=2,keepdims=True)+1e-9; u=np.cross(T,[.3,.2,.9]); u/=np.linalg.norm(u,axis=2,keepdims=True)+1e-9; w=np.cross(T,u); th=np.arange(4)*np.pi/2; r=rad*np.interp(np.linspace(0,1,k),[0,.5,1],[1,.75,.12]); V=P[:,:,None]+(u[:,:,None]*np.cos(th)[:,None]+w[:,:,None]*np.sin(th)[:,None])*r[None,:,None,None]; b=(np.arange(n)*k*4)[:,None,None]; i=np.arange(k-1)[None,:,None]; j=np.arange(4)[None,None]; Qd=np.stack([b+i*4+j,b+(i+1)*4+j,b+(i+1)*4+(j+1)%4,b+i*4+(j+1)%4],-1).reshape(-1,4); V=V.reshape(-1,3); return np.concatenate([V,V]),np.concatenate([Qd,Qd[:,::-1]+len(V)])
def frame(n,i,W=1100,H=420,zoom=5.2):
    s=sh.BY[n]; T=sh.time_at(s,i); c,g,ln,fo=sh.cam_at(s,T); X=ch.neck_xf(T); g=X(np.array([[0,-3,8.]]),True)[0]; ct=ch.controls(T); gz=ch.gaze(T); V=X(F.pose(ct,gz)).astype(float); N=nrm(V); P=[(V,Q,np.clip(col,0,1)),(X(K['V'],True),K['Q'],(.30,.11,.075))]
    for k,sd in enumerate((1,-1)):
        y,p=gz[k]; R=face.roty(y)@face.rotx(-p); v=M['eyei']; r=np.hypot(v[:,0],v[:,1]); cc=np.where((r<6.0)[:,None],np.where((r<2.1)[:,None],[.01,.01,.01],[.05,.022,.01]),[.75,.70,.64]); P.append((X(v@R.T+face.EYE*[sd,1,1],True),M['eyeiQ'],cc))
    q=X(np.array([[0,0,0],[1,0,0],[0,1,0],[0,0,1.]]),True); fr=(q[1:]-q[0]).T
    for h in('lashu','lashl'):
        L=A.hairpts(V,N,h)
        if hasattr(A,'droop'): L=A.droop(L,h,ct,fr)
        P.append((*tubes(L,G[h+'_rad'][0]*1.),(.012,.010,.010)))
    im=an.view(P,c,g,ln*zoom,W*2,H*2); im=cv2.resize(im,(W,H),interpolation=cv2.INTER_AREA); cv2.putText(im,f"{n} {i} blink {ct.get('blink',0) if 'blink' in ct else 0:.2f}",(8,20),0,.6,(255,255,255),1,cv2.LINE_AA); return im
if __name__=='__main__': cv2.imwrite(sys.argv[1],np.vstack([frame(a.split(':')[0],int(a.split(':')[1])) for a in sys.argv[2:]]))
