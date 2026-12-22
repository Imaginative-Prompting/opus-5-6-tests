# Clay assembly preview of the whole actor at story time T from a few directions
import sys, numpy as np, cv2; sys.path.insert(0,'src'); import raster, choreo as ch, forkgeo as fg
from face import Face
def parts(t,face=True):
    P=[]; m=np.load('work/garment_meta.npz'); G=np.load('work/garment.npy',mmap_mode='r'); i=int(np.clip(round((t-float(m['T0']))*24),0,len(G)-1)); P.append((np.array(G[i],float),m['Q'],(.62,.58,.50)))
    if face: F=Face(); X=ch.neck_xf(t); P.append((X(F.pose(ch.controls(t),ch.gaze(t))).astype(float),F.Q,(.36,.21,.14)))
    H=np.load('work/hand.npz'); W,R=ch.hand(t); P.append((H['grip_V'].astype(float)@R.T+W,H['grip_Q'],(.36,.21,.14)))
    S,E,W2,RL=ch.arm(t,1); q=H['rest_V'].astype(float)*[-1,1,1]; P.append((q@RL.T+W2,H['rest_Q'][:,::-1],(.36,.21,.14)))
    import garment_geo as ga; cv,cq=ga.collar_mesh(); P.append((cv,cq,(.62,.58,.50))); uv,uq=ga.cuff_mesh()
    for s in(1,-1): S,E,W2,_=ch.arm(t,s); u,v,ww=ga.cuff_frame(E,W2,s); P.append((uv@np.stack([u,v,ww],1).T+W2,uq,(.62,.58,.50)))
    p,Rf,_=ch.fork(t); fv,fq=fg.mesh(); P.append((fv@Rf.T+p,fq,(.6,.6,.6)))
    r=fg.RS[::6]; a=np.linspace(0,2*np.pi,73)[:-1]; PV=np.concatenate([np.stack([x*np.sin(a),np.full(72,y),x*np.cos(a)],1) for x,y in zip(r,fg.HS[::6])])+ch.PLATE; PQ=np.array([[i*72+j,(i+1)*72+j,(i+1)*72+(j+1)%72,i*72+(j+1)%72] for i in range(len(r)-1) for j in range(72)]); P.append((PV,PQ,(.7,.7,.68))); return P
def shot(P,pt,yw,c0,s,w,h):
    A=raster.rot(np.radians([pt,yw,0])); q=A@np.array(c0,float); cam=np.array([np.radians(pt),np.radians(yw),0,np.log(s),(w/2-q[0]*s)/100,(h/2+q[1]*s)/100]); return raster.clay(P,cam,(0,0,w,h),scale=1,ss=2)
if __name__=='__main__':
    out=[]
    for a in sys.argv[1:]:
        P=parts(float(a)); ims=[shot(P,0,0,(0,-230,0),.98,620,720),shot(P,8,-55,(0,-230,90),.98,560,720),shot(P,8,60,(-60,-230,90),.98,560,720)]; out.append(np.hstack(ims))
    cv2.imwrite('tests/prev.png',np.vstack(out))
