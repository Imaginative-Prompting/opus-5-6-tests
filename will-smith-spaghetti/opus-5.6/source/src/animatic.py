# Clay animatic of the whole film through the real shot cameras (CPU only), to judge timing and motion.  animatic.py STEP [shot ...]
import os; os.environ.setdefault('NUMBA_NUM_THREADS','2')
import sys, numpy as np, cv2, time; sys.path.insert(0,'src'); import raster, choreo as ch, forkgeo as fg, shots as sh, pastamesh as pm, face as F_, garment_geo as ga
from sdf import vnormals
W_,H_=640,360; G={}
def init():
    if G: return
    g=np.load('work/groom.npz'); m=np.load('work/garment_meta.npz'); G['F']=F_.Face(); C=g['C'].astype(float).copy(); G['fc']=np.clip(C,0,1)
    G['m']=dict(Q=m['Q'],T0=float(m['T0'])); G['gar']=np.load('work/garment_s.npy',mmap_mode='r'); H=np.load('work/hand.npz'); G['H']={k:H[k] for k in H.files}; G['M']=dict(np.load('work/mouth.npz'))
    b=np.memmap('work/sim/film.out',np.uint8,'r'); G['b']=b; am=np.load('work/sauce/amount.npy'); t=pm.Tubes(150,78); G['t']=t; a=np.clip(t.attr(am),0,1)[:,None]; G['pc']=np.array([.80,.56,.24])*(1-a)+np.array([.62,.11,.025])*a
    r=fg.RS[::6]; a=np.linspace(0,2*np.pi,73)[:-1]; G['plate']=(np.concatenate([np.stack([x*np.sin(a),np.full(72,y),x*np.cos(a)],1) for x,y in zip(r,fg.HS[::6])])+ch.PLATE,np.array([[i*72+j,(i+1)*72+j,(i+1)*72+(j+1)%72,i*72+(j+1)%72] for i in range(len(r)-1) for j in range(72)]))
    G['fork']=fg.mesh(); G['col']=ga.collar_mesh(); G['cuf']=ga.cuff_mesh()
def strands(T):
    N=11700; rec=N*25; b=G['b']; n=len(b)//rec; i=int(np.clip(round((T+.5)*24)-1,0,n-1)); x=np.frombuffer(b[i*rec:i*rec+N*12].tobytes(),np.float32).reshape(150,78,3).astype(float)
    if T>13.76: c=np.frombuffer(b[(n-1)*rec+N*24:n*rec].tobytes(),np.uint8).reshape(150,78)>0; x=x.copy(); x[c|c.any(1)[:,None]]=ch.neck_xf(T)(np.array([[0,-76,-20.]]),True)[0]
    return x
def parts(T):
    P=[]; g=G['gar']; i=int(np.clip(round((T-G['m']['T0'])*24),0,len(g)-1)); kn=(.62,.57,.48); sk=(.30,.165,.105); P.append((ga.seat(np.array(g[i],float)),G['m']['Q'],kn)); c=ch.controls(T); X=ch.neck_xf(T); gz=ch.gaze(T); F=G['F']; P.append((X(F.pose(c,gz)).astype(float),F.Q,G['fc'])); M=G['M']
    jr=np.radians(c.get('jaw',0.)); R=F_.rotx(jr); mv=np.array([c.get('jawside',0.),0,(.22*abs(c.get('jaw',0.))*.6)*.5]); lo=lambda V:(V-F_.HINGE)@R.T+F_.HINGE+mv
    for V,Q,col in((M['teethU'],M['teethQU'],(.75,.74,.68)),(M['gumU'],M['gumQU'],(.5,.16,.15)),(lo(M['teethL']),M['teethQL'],(.75,.74,.68)),(lo(M['gumL']),M['gumQL'],(.5,.16,.15)),(lo(M['tongue']),M['tongueQ'],(.55,.2,.18))): P.append((X(V,True),Q,col))
    for i,sd in enumerate((1,-1)):
        y,p=gz[i]; R=F_.roty(y)@F_.rotx(-p); V=M['eyei']; r=np.hypot(V[:,0],V[:,1]); col=np.where((r<6.0)[:,None],np.where((r<2.1)[:,None],[.01,.01,.01],[.05,.022,.01]),[.75,.70,.64]); P.append((X(V@R.T+F_.EYE*[sd,1,1],True),M['eyeiQ'],col))
    H=G['H']
    for sd,k in((-1,'grip'),(1,'rest')):
        S,E,W,R=ch.arm(T,sd); V=H[k+'_V'].astype(float)*[1. if sd<0 else -1.,1,1]; fl=ch.norm(W-E)@R; ax=np.cross([0,1.,0],fl); an=np.arctan2(np.linalg.norm(ax),fl[1]); ax=ch.norm(ax); w=np.clip((12-V[:,1])/52,0,1); w=w*w*(3-2*w)*an; cc,sn=np.cos(w)[:,None],np.sin(w)[:,None]; V=V*cc+np.cross(ax,V)*sn+ax*(V@ax)[:,None]*(1-cc); P.append((V@R.T+W,H[k+'_Q'] if sd<0 else H[k+'_Q'][:,::-1],sk)); u,v,ww=ga.cuff_frame(E,W,sd); P.append((G['cuf'][0]@np.stack([u,v,ww],1).T+W,G['cuf'][1],kn))
    P.append((*G['col'],kn)); p,Rf,_=ch.fork(T); P.append((G['fork'][0]@Rf.T+p,G['fork'][1],(.62,.62,.62))); P.append((*G['plate'],(.72,.70,.66))); P.append((G['t'].verts(strands(T)),G['t'].Q,G['pc'])); y=ch.TABLE_Y; P.append((np.array([[-900,y,-20],[900,y,-20],[900,y,900],[-900,y,900.]]),np.array([[0,3,2,1]]),(.42,.33,.24))); return P
def view(P,c,g,lens,w=W_,h=H_):
    d=(g-c)/np.linalg.norm(g-c); r=np.cross(d,[0,1.,0]); r/=np.linalg.norm(r); u=np.cross(r,d); A=np.stack([r,u,-d]); f=lens/36*w; Ps=[];Ns=[];Cs=[];Ts=[];o=0
    for V,Q,col in P:
        q=(V-c)@A.T; dz=np.maximum(-q[:,2],1.); p=np.stack([q[:,0]*f/dz+w/2,-q[:,1]*f/dz+h/2,1000./dz],1); T=raster.tri(Q) if Q.shape[1]==4 else Q.astype(np.int32); N=vnormals(V,Q.astype(np.int32)) if Q.shape[1]==4 else vnormals(V,np.concatenate([T,T[:,2:]],1).astype(np.int32)); T=T[(dz[T]>60).all(1)]
        a=p[T]; inb=(a[:,:,0].max(1)>0)&(a[:,:,0].min(1)<w)&(a[:,:,1].max(1)>0)&(a[:,:,1].min(1)<h); T=T[inb]; Ps.append(p);Ns.append(N@A.T);Cs.append(np.broadcast_to(np.array(col,float),(len(V),3)));Ts.append(T+o);o+=len(V)
    Z,NB,CB=raster._ras(np.concatenate(Ps),np.concatenate(Ns),np.concatenate(Cs).copy(),np.concatenate(Ts).astype(np.int32),w,h); m=Z>-1e8; n=NB/(np.linalg.norm(NB,axis=2,keepdims=True)+1e-9); col=np.zeros((h,w,3))
    for dd,cc,a in(((-.35,.75,.55),(1.0,.85,.66),1.25),((.85,.25,.2),(.5,.7,1.),.5),((0,-.6,.6),(1,.8,.6),.22)):
        dd=np.array(dd)/np.linalg.norm(dd); l=np.clip((n@dd+.15)/1.15,0,1); hv=dd+np.array([0,0,1]); hv/=np.linalg.norm(hv); s=np.clip(n@hv,0,1)**40; col+=a*(l[...,None]*CB+.12*s[...,None])*np.array(cc)
    col+=.10*CB; col=np.clip(col,0,1)**(1/2.2)*255; col[~m]=(26,22,24); return col[...,::-1].astype(np.uint8)
def one(a):
    name,i,sc=a; init(); s=sh.BY[name]; T=sh.time_at(s,i); out=f'work/anim/{name}/{i:04d}.png'
    if name=='dot': im=np.full((H_,W_,3),60,np.uint8); cv2.putText(im,'dot insert',(240,180),0,.8,(255,255,255),1)
    else: c,g,ln,fo=sh.cam_at(s,T); im=view(parts(T),c,g,ln,int(W_*sc),int(H_*sc))
    cv2.putText(im,f'{name} {i} T{T:.2f}',(6,14),0,.42,(255,255,255),1,cv2.LINE_AA); os.makedirs(os.path.dirname(out),exist_ok=True); cv2.imwrite(out,im); return 1
if __name__=='__main__':
    from concurrent.futures import ProcessPoolExecutor
    st=int(sys.argv[1]); names=sys.argv[2:] or [s['name'] for s in sh.SHOTS]; t=time.time(); J=[(n,i,1.) for n in names for i in range(0,sh.BY[n]['n'],st)]
    with ProcessPoolExecutor(int(os.environ.get('NP','6'))) as ex: r=list(ex.map(one,J,chunksize=6))
    print(len(r),'frames %.0f s'%(time.time()-t))
