# the sleeve must stay in its cuff while the arms move before the cloth simulation starts
import sys, re, types, numpy as np; sys.path.insert(0,'src'); import choreo as ch, garment_geo as gg
src=open('src/film.py').read(); f=src[src.index('    def early('):src.index('    def body(s,T)')]; ns=dict(np=np,ch=ch,gg=gg); exec('class A:\n'+f,ns); m=np.load('work/garment_meta.npz'); s=ns['A'](); s.gT0=float(m['T0']); s.gm={k:m[k] for k in('V0','reg','J1','J-1')}; s.sk_={}
G=np.load('work/garment_s.npy',mmap_mode='r'); V=gg.seat(np.array(G[0],float)); Q=m['Q']; E=np.unique(np.sort(np.concatenate([Q[:,[i,(i+1)%4]] for i in range(4)]),1),axis=0); L=np.linalg.norm(V[E[:,0]]-V[E[:,1]],axis=1)
for sd in(-1,1):
    I=np.where(m['reg']==sd)[0]; J=m[f'J{sd}']; fa=J[2]-J[1]; t=(m['V0'][I]-J[1])@fa/np.linalg.norm(fa); K=I[t>t.max()-25]
    def loc(T): A=ch.arm(T,sd); return (s.early(V,T)[K]-A[2])@np.stack(gg.cuff_frame(A[1],A[2],sd),1)
    b=loc(-.5)
    for T in(-4.,-1.7,-1.3,-.9,-.51): print('side',sd,'T',T,'sleeve end against cuff: largest shift mm new %.3f'%np.linalg.norm(loc(T)-b,axis=1).max(),'old %.1f'%np.linalg.norm((V[K]-ch.arm(T,sd)[2])@np.stack(gg.cuff_frame(*ch.arm(T,sd)[1:3],sd),1)-b,axis=1).max(),'edge stretch 0.1/99.9%%: %.2f %.2f'%tuple(np.percentile(np.linalg.norm(s.early(V,T)[E[:,0]]-s.early(V,T)[E[:,1]],axis=1)/L,[.1,99.9])))
