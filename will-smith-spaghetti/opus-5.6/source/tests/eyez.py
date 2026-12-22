# one eye, close: clay with lashes at several blink values.  eyez.py out.png [b ...]
import sys, os; sys.path.insert(0,'./src'); os.chdir('.')
import numpy as np, cv2, face, animatic as an
F=face.Face(); out=sys.argv[1]; bl=[float(x) for x in sys.argv[2:]] or [0.,.5,1.]; G=dict(np.load('work/groom.npz')); M=dict(np.load('work/mouth.npz')); Q=F.Q
car=dict(np.load('work/caruncle.npz')) if os.path.exists('work/caruncle.npz') else None
def nrm(V):
    a,b,c,d=(V[Q[:,i]] for i in range(4)); n=np.cross(c-a,d-b); N=np.zeros_like(V)
    for k in range(3): N[:,k]=np.bincount(Q.ravel(),np.repeat(n[:,k],4),len(V))
    return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
def hairs(V,N,h):
    tri,bc,loc=G[h+'_tri'],G[h+'_bc'],G[h+'_loc']; a,b,c=V[tri[:,0]],V[tri[:,1]],V[tri[:,2]]; r=a*bc[:,:1]+b*bc[:,1:2]+c*bc[:,2:]; n=N[tri[:,0]]*bc[:,:1]+N[tri[:,1]]*bc[:,1:2]+N[tri[:,2]]*bc[:,2:]; n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9; e=b-a; e=e-(e*n).sum(1,keepdims=True)*n; e/=np.linalg.norm(e,axis=1,keepdims=True)+1e-9; g=np.cross(n,e); return r[:,None]+loc[...,:1]*e[:,None]+loc[...,1:2]*g[:,None]+loc[...,2:]*n[:,None]
col=G['C'].astype(float).copy()
for sd in(1,-1):
    l=F.lid[sd]; e=face.EYE*[sd,1,1]; r=np.linalg.norm(F.V[l['m']]-e,axis=1); k=np.clip((np.maximum(l['su'],l['sl'])-.84)/.12,0,1)*np.clip((face.ER+2.6-r)/1.2,0,1); col[l['m']]*=1-k[:,None]*np.array([.52,.62,.62])
W,H=820,520; I=[]
for yaw,pit in((-6,2),(20,2)):
    row=[]
    for b in bl:
        V=F.pose(dict(blink=b,relax=.2),((0.,-.12),(0.,-.12))).astype(float); N=nrm(V); ce=face.EYE+[-1,-1,9]; R=face.roty(np.radians(yaw))@face.rotx(np.radians(-pit)); c=ce+R@np.array([0,0,900.]); ln=36/ (W/ (W/ 52.) )*900 ; P=[(V,Q,np.clip(col,0,1))]
        for sd in(1,-1):
            R2=face.roty(0.)@face.rotx(.12); v=M['eyei']; r=np.hypot(v[:,0],v[:,1]); cc=np.where((r<6.0)[:,None],np.where((r<2.1)[:,None],[.01,.01,.01],[.05,.022,.01]),[.75,.70,.64]); P.append((v@R2.T+face.EYE*[sd,1,1],M['eyeiQ'],cc))
        if car is not None: P.append((F.car(V) if hasattr(F,'car') else car['V'],car['Q'],(.55,.22,.19)))
        im=an.view(P,c,ce,ln,W,H); d=(ce-c)/np.linalg.norm(ce-c); rr=np.cross(d,[0,1.,0]); rr/=np.linalg.norm(rr); u=np.cross(rr,d); A=np.stack([rr,u,-d]); f=ln/36*W
        for h in('lashu','lashl'):
            for q in hairs(V,N,h):
                p=(q-c)@A.T; z=-p[:,2]; xy=np.stack([p[:,0]*f/z+W/2,-p[:,1]*f/z+H/2],1); cv2.polylines(im,[np.round(xy*8).astype(np.int32)],False,(8,6,6),2,cv2.LINE_AA,3)
        cv2.putText(im,f'blink {b}',(10,24),0,.7,(255,255,255),1,cv2.LINE_AA); row.append(im)
    I.append(np.hstack(row))
cv2.imwrite(out,np.vstack(I))
