"""t_head.py OUT SHOT frame who fov dx,dy,dz [W] : only one head of a baked frame, seen from the shot's camera through a narrow lens aimed at head + offset (cm, head space)"""
import sys; sys.path.insert(0,'src/lib')
import numpy as np, quick as Q, view as Vw, earfix, shots as SH
o,n,i,w,fov,dv=sys.argv[1],sys.argv[2],int(sys.argv[3]),sys.argv[4],float(sys.argv[5]),np.array([float(x) for x in sys.argv[6].split(',')]); W=int(sys.argv[7]) if len(sys.argv)>7 else 900
z=np.load(f'work/bake/{n}/{i+1:04d}.npz'); d={k:z[k] for k in z.files}; k=w[0]+'_'; s=Q.st(w); R,p=d[k+'Rh'],d[k+'ph']; O=[dict(V=earfix.apply(s,d[k+'P'],R,p)*100,F=s['Q'],color=np.clip(s['col'][:,:3],0,1)**.6,spec=.1)]
hair='-h' in sys.argv
if hair:
    for C,wd in [(s['cap'][::2]@R.T+p,.0002)]+([(d['P_mou'][::2],.0002)] if w=='PAPA' else []): V,F=Q.ribbon(C,wd); rr=np.random.default_rng(1).random(len(C)); g=np.interp(rr,[0,.2,.42,.62,1],[.07,.16,.46,.81,.91])**.6; cc=np.repeat(g,len(V)//len(C))[:,None]*np.array([[.99,1,1.02]]); O.append(dict(V=V,F=F,color=np.clip(cc,0,1) if w=='PAPA' else (.12,.07,.05),spec=.1))
for e in (0,1): O.append(Q.BB.ball(d[k+'eyeT'][e]*100,d[k+'eyeR'][e],s['eye'][3],w))
P,t,l=Q.cam(n,i,d); T=(p+R@(dv*.01))*100; Vw.render(O,np.asarray(P,float)*100,T,fov,W,int(W*.78),ss=1,bg=(.2,.35,.9)).save(o)
