"""The movement of the lids ended at a sharp line below the outer corner of each eye and beside the inner one, a step of a few tenths of a millimetre that showed as a scratch.
This stores, for both heads, which skin points lie round those lines and their neighbours; lib/earfix.apply() then spreads the step over a few millimetres in every frame. Also takes away the tuft of lashes in NORA's inner eye corners.
python3 src/eyes_soft.py (after make_static.py, new_hair.py, earfix.py, mouth.py; before or after scalp.py)"""
import sys,os; sys.path.insert(0,'src/lib')
import numpy as np
S=lambda x:(lambda u:u*u*(3-2*u))(np.clip(x,0,1))
for who in ('NORA','PAPA'):
    fn=f'work/static_{who}.npz'; d=dict(np.load(fn)); m=len(d['rest'])-len(d['ear_v'])-(len(d['nose_v']) if 'nose_v' in d else 0); X=d['rest'][:m].astype(float)*100; ax,y,z=np.abs(X[:,0]),X[:,1],X[:,2]; k=1.0 if who=='NORA' else 1.55/1.68
    out=S((ax-4.45*k)/.3)*S((5.95*k-ax)/.3)*S((2.1-z)/.4)*S((z+2.0)/.35)*S((np.hypot(ax-5.0*k,z+.10)-.14)/.18)*(y<.3); inn=S((1.80*k-ax)/.2)*S((z+.75)/.3)*S((.60-z)/.3)*(y<.3); w=np.maximum(out,inn)
    Q=d['Q']; Q=Q[(Q<m).all(1)]; E=np.vstack([Q[:,[0,1]],Q[:,[1,2]],Q[:,[2,3]],Q[:,[3,0]]]); E=np.unique(np.vstack([E,E[:,::-1]]),axis=0); E=E[w[E[:,0]]>0]; ids=np.unique(E); pos=np.full(m,-1); pos[ids]=np.arange(len(ids))
    d['rx_i']=ids.astype(np.int32); d['rx_e']=pos[E].astype(np.int32); d['rx_w']=w[ids].astype(np.float32)
    if who=='NORA': L=len(d['lash_r'])//2; a=np.arange(2*L)%L; f=np.where(a<120,np.clip((a/120-.17)/.12,0,1),1.0); d['lash_r']=np.asarray(np.maximum(d['lash_r'],1e-7)*np.where(f>0,.35+.65*f,1e-3)[:,None],np.float32) if 'lash_cut' not in d else d['lash_r']; d['lash_cut']=np.int8(1)
    np.savez(fn+'.tmp.npz',**d); os.replace(fn+'.tmp.npz',fn); print(who,'points',len(ids),'links',len(E),'full strength',int((w>.9).sum()))
