import sys; sys.path.insert(0,'src'); sys.path.insert(0,'src/lib')
import numpy as np, quick as Q, fix_shoe as X, view as Vw
from PIL import Image
import shots as SH
ims=[];lab=[]
def pic(n,i,cam,after):
    f=f'work/bake/{n}/{i+1:04d}.npz'; z=np.load(f); d={k:z[k] for k in z.files}
    if after:
        for w,c in (('PAPA','P'),):
            q,F,A,u=X.static(w); P=d[c+'_pants'].astype(float)
            for s in 'LR': d[c+'_shoes'+s]=X.slim(d[c+'_shoes'+s].astype(float),w).astype(np.float32)
            for s in 'LR': P,_=X.push(P,d[c+'_shoes'+s].astype(float),q,A,u)
            d[c+'_pants']=P.astype(np.float32)
    o=Q.np.load
    class Z(dict):
        files=property(lambda s:list(s))
    Q.np.load=lambda p,*a,**k: Z(d) if str(p).endswith(f'{n}/{i+1:04d}.npz') else o(p,*a,**k)
    oc=Q.cam; Q.cam=lambda n_,i_,d_: cam(d)
    try: return Image.fromarray(Q.picture(n,i,640,640))
    finally: Q.np.load=o; Q.cam=oc
print(open('src/lib/quick.py').read()[:100])
import inspect; print(inspect.getsource(Q.cam)); print(inspect.getsource(Q.picture))
def mk(c,s,off):
    def f(d):
        t=d[c+'_shoes'+s].mean(0)+np.array([0,0,.12]); return t+np.array(off),t,50.0
    return f
for n,i,c,s,off in (('S13',20,'P','L',(0.9,-1.0,.15)),('S13',20,'P','R',(-.9,-1.0,.15)),('S19',50,'P','L',(1.2,.6,.2)),('S19',50,'P','R',(-.6,-1.2,.25))):
    for a in (0,1): ims.append(pic(n,i,mk(c,s,off),a)); lab.append(f'{n} {i} {c}{s} {"after" if a else "before"}')
Vw.sheet(ims,4,lab).save('work/t_shoe.png')
