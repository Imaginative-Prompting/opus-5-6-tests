# Drives work/sim/pasta: drops the nest on the plate, then runs the whole eating action.  Usage: pasta.py settle | run NAME [key=value ...] | view NAME T [T ...]
import sys, numpy as np, subprocess, time, os; sys.path.insert(0,'src'); import choreo as ch, forkgeo as fg
NP=78; L=274.; H=L/(NP-1); NS=150; RAD=1.12
D=dict(fps=24,sub=48,T0=-.5,T1=13.8,alphaB=2.4e-6,mu=.32,muF=.30,muP=.30,coh=.35,drag=1.6,wall=0.,Tgrab=11.04,Trel=11.04,Tslurp=12.42,vsl=95.,pull=5200.,Tp0=.85,Tp1=4.35,Rb=19.,Tlock=4.45,nel=26,ns=NS)
def write(fn,X,el,sd,p,fork=True):
    ns=len(X); nf=int(round((p['T1']-p['T0'])*p['fps'])); tn,tr=fg.tines(); rate=240; ts=p['T0']+np.arange(int((p['T1']-p['T0'])*rate)+4)/rate
    F=[]; Hd=[]
    for t in ts:
        P,R,_=ch.fork(t) if fork else (np.array([0,500.,322]),np.eye(3),0); F.append(np.r_[P,R.ravel()]); h=ch.headpose(t); Rh=ch.head_rot(t); Hd.append(np.r_[ch.PIV+h[3:]-Rh@ch.PIV,Rh.ravel()])
    hs=fg.plate_h(np.linspace(0,141.5,300)); a=[ns,X.shape[1],nf,p['sub'],rate,len(tn),tn.shape[1],p['fps'],p['T0'],RAD,H,p['alphaB'],p['mu'],p['muF'],p['muP'],p['coh'],p['drag'],tr,p['wall'],p['Tgrab'],p['Trel'],p['Tslurp'],p['vsl'],p['pull'],p['Tp0'],p['Tp1'],p['Rb'],p['Tlock'],*ch.PLATE]
    np.concatenate([np.array(a,np.float32),X.astype(np.float32).ravel(),np.asarray(el,np.float32),np.asarray(sd,np.float32),tn.astype(np.float32).ravel(),[len(hs)],hs,[141.5],[len(ts)],np.concatenate(F),np.concatenate(Hd)]).astype(np.float32).tofile(fn); return nf
def read(fn,ns,npp):
    N=ns*npp; rec=N*25; b=np.memmap(fn,np.uint8,'r'); n=len(b)//rec; return n,lambda i:(np.frombuffer(b[i*rec:i*rec+N*12].tobytes(),np.float32).reshape(ns,npp,3),np.frombuffer(b[i*rec+N*12:i*rec+N*24].tobytes(),np.float32).reshape(ns,npp,3),np.frombuffer(b[i*rec+N*24:(i+1)*rec].tobytes(),np.uint8).reshape(ns,npp))
def settle(seed=5):
    r=np.random.default_rng(seed); X=[]
    for k in range(NS):
        R0=r.uniform(17,43); th=r.uniform(0,6.28); sgn=r.choice([-1,1],p=[.35,.65]); c=r.normal(0,8,2); p=[]; a=th; kap=1/R0; q=c+R0*np.array([np.cos(a),np.sin(a)]); hd=a+sgn*np.pi/2; wn=np.cumsum(r.normal(0,.075,NP))*.35
        for j in range(NP):
            p.append(q.copy()); rr=np.linalg.norm(q); hd+=sgn*H*kap*(1+.5*np.sin(j*.13+th))+wn[j]*.03; 
            if rr>46: t=np.arctan2(-q[1],-q[0]); dl=(t-hd+np.pi)%(2*np.pi)-np.pi; hd+=.16*dl
            q=q+H*np.array([np.cos(hd),np.sin(hd)])
        p=np.array(p); y=ch.TABLE_Y+12+k*2.5+1.2*np.sin(np.arange(NP)*.21+th); X.append(np.stack([p[:,0]+ch.PLATE[0],y,p[:,1]+ch.PLATE[2]],1))
    p=dict(D,T0=-3.,T1=-1.5,wall=58.,Tp0=99,Tp1=100,Tgrab=200,Trel=200,Tslurp=300,Tlock=400,drag=3.,sub=48); write('work/sim/settle.in',np.array(X),np.zeros(NS),np.zeros(NS),p,False); subprocess.run(['work/sim/pasta2','work/sim/settle.in','work/sim/settle.out'],check=True); n,g=read('work/sim/settle.out',NS,NP); x=g(n-1)[0]; np.save('work/sim/nest.npy',x); q=x-ch.PLATE; print('nest: top %.0f mm, 95%% radius %.0f mm'%(q[...,1].max(),np.percentile(np.hypot(q[...,0],q[...,2]),95)))
def resettle():
    X=np.load('work/sim/nest0.npy'); p=dict(D,T0=-3.,T1=-2.,wall=60.,Tp0=99,Tp1=100,Tgrab=200,Trel=200,Tslurp=300,Tlock=400,drag=4.,sub=40); write('work/sim/settle.in',X,np.zeros(NS),np.zeros(NS),p,False); subprocess.run(['work/sim/pasta2','work/sim/settle.in','work/sim/settle.out'],check=True); n,g=read('work/sim/settle.out',NS,NP); x,v,_=g(n-1); np.save('work/sim/nest.npy',x); q=x-ch.PLATE; print('nest: top %.0f mm, 95%% radius %.0f mm, speeds'%(q[...,1].max(),np.percentile(np.hypot(q[...,0],q[...,2]),95)),np.percentile(np.linalg.norm(v,axis=-1).max(1),[5,50,95]).round(0))
def run(name,**kw):
    p=dict(D); p.update(kw); X=np.load('work/sim/nest.npy')[:int(p['ns'])]; tip=np.array(ch.P_(1.4)); d=np.hypot(X[...,0]-tip[0],X[...,2]-tip[2]); score=np.sort(d,1)[:,:16].mean(1)-.25*(X[...,1].max(1)-ch.TABLE_Y); el=np.zeros(len(X)); el[np.argsort(score)[:int(p['nel'])]]=1; r=np.random.default_rng(3); sd=r.uniform(0,.38,len(X)); nf=write(f'work/sim/{name}.in',X,el,sd,p); subprocess.run(['work/sim/pasta2',f'work/sim/{name}.in',f'work/sim/{name}.out'],check=True); np.savez(f'work/sim/{name}.npz',el=el,T0=p['T0'],fps=p['fps'],ns=len(X),npp=X.shape[1],p=np.array([str(p)]))
def load(name): d=np.load(f'work/sim/{name}.npz'); n,g=read(f'work/sim/{name}.out',int(d['ns']),int(d['npp'])); return n,g,float(d['T0']),float(d['fps']),d['el']
def view(name,ts,out=None,w=560,h=620):
    import cv2
    n,g,T0,fps,el=load(name); tn,tr=fg.tines(); ims=[]
    for t in ts:
        i=int(np.clip(round((t-T0)*fps)-1,0,n-1)); x,v,c=g(i); tt=T0+(i+1)/fps; P,R,_=ch.fork(tt); ce=np.array([0,P[1]-14,P[2]]) if tt>.3 and tt<11.1 else (np.array([0,-140,60.]) if tt<14 else P); s=(3.4 if tt<9.8 or tt>11.2 else 2.8) if tt>5 else 3.6; yaw=np.radians(28 if tt<9.6 else 62); ptc=np.radians(24 if tt<5.2 else 4); A=ch.rx(ptc)@ch.ry(-yaw); im=np.full((h,w,3),38,np.uint8); segs=[]
        def push(a,b,rad,col): 
            q=(np.stack([a,b])-ce)@A.T; segs.append((q[:,2].mean(),q,rad,col))
        r=np.random.default_rng(0); cols=[(int(70+40*u),int(150+50*u2),int(215+30*u)) for u,u2 in r.random((len(x),2))]
        for k in range(len(x)):
            col=cols[k] if el[k] else tuple(int(z*.62) for z in cols[k])
            for j in range(x.shape[1]-1):
                if not(c[k,j] and c[k,j+1]): push(x[k,j],x[k,j+1],1.12,col)
        tw=tn@R.T+P; 
        for q in tw:
            for j in range(len(q)-1): push(q[j],q[j+1],1.3,(230,225,215))
        zz=np.linspace(47,198,20); hq=np.stack([0*zz,fg.cy(zz),zz],1)@R.T+P
        for j in range(19): push(hq[j],hq[j+1],3.,(210,205,200))
        segs.sort(key=lambda q:q[0]); zs=[q[0] for q in segs]; z0,z1=np.percentile(zs,2),zs[-1]
        for z,q,rad,col in segs:
            f=np.clip(.45+.6*(z-z0)/(z1-z0+1e-6),.3,1.1); a=(w/2+q[:,0]*s,h/2-q[:,1]*s); pa,pb=(int(a[0][0]),int(a[1][0])),(int(a[0][1]),int(a[1][1])); 
            if not(-50<pa[0]<w+50 and -50<pa[1]<h+50): continue
            cv2.line(im,pa,pb,(18,22,30),int(2*rad*s)+2,cv2.LINE_AA); cv2.line(im,pa,pb,tuple(int(min(u*f,255)) for u in col),max(int(2*rad*s)-1,1),cv2.LINE_AA)
        cv2.putText(im,f'T {tt:.2f}',(8,20),0,.55,(255,255,255),1); ims.append(im)
    nc=min(len(ims),5); rows=[np.hstack(ims[i:i+nc]+[np.zeros_like(ims[0])]*(nc-len(ims[i:i+nc]))) for i in range(0,len(ims),nc)]; import cv2; cv2.imwrite(out or f'tests/sim_{name}.png',np.vstack(rows))
if __name__=='__main__':
    if sys.argv[1]=='settle': settle()
    elif sys.argv[1]=='resettle': resettle()
    elif sys.argv[1]=='run': run(sys.argv[2],**{a.split('=')[0]:float(a.split('=')[1]) for a in sys.argv[3:]})
    else: view(sys.argv[2],[float(t) for t in sys.argv[3:]])
