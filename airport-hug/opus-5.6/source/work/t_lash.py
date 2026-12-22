"""her eyes in the close-up with the lashes; those named by index range in red: t_lash.py OUT SHOT frame FRACTION"""
import sys; sys.path.insert(0,'src/lib')
import numpy as np, quick as Q, view as Vw, earfix
o,n,i,fr=sys.argv[1],sys.argv[2],int(sys.argv[3]),float(sys.argv[4]); z=np.load(f'work/bake/{n}/{i+1:04d}.npz'); d={k:z[k] for k in z.files}; s=Q.st('NORA'); R,p=d['N_Rh'],d['N_ph']; L=d['N_lash']; print('lashes',L.shape,'radius',s['lash_r'].shape)
O=[dict(V=earfix.apply(s,d['N_P'],R,p)*100,F=s['Q'],color=np.clip(s['col'][:,:3],0,1)**.6,spec=.1)]
for e in (0,1): O.append(Q.BB.ball(d['N_eyeT'][e]*100,d['N_eyeR'][e],s['eye'][3],'NORA'))
h=len(L)//2; nu=int(round(h*120/172)) if h*120%172==0 else int(sys.argv[5]); print('per eye',h,'upper',nu); k=np.arange(len(L))%h; bad=(k<nu)&(k<fr*nu)
for m,c in ((bad,(1,0,0)),(~bad,(.05,.03,.03))): V,F=Q.ribbon(L[m],.00012); O.append(dict(V=V,F=F,color=c,spec=.1))
P,t,l=Q.cam(n,i,d); T=(p+R@(np.array([0.,-3,.0])*.01))*100; Vw.render(O,np.asarray(P,float)*100,T,6.5,1500,620,ss=1,bg=(.2,.35,.9)).save(o)
