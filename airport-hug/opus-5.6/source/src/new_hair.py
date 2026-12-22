"""PAPA's hair alone: grows it again and puts it into his static data (the hair on the head is fixed to the skull, so no bake changes)"""
import sys,time; sys.path.insert(0,'src/lib'); t=time.time()
import numpy as np, head as H, groom as G, shutil, os
z=np.load('work/PAPA_mesh.npz'); V,Q=z['V'].astype(float),z['Q']; h=G.papa_hair(H.PAPA,V,Q); print('grown',round(time.time()-t,1),'s')
if not os.path.exists('work/static_PAPA_oldhair.npz'): shutil.copy('work/static_PAPA.npz','work/static_PAPA_oldhair.npz')
for fn,k in (('work/PAPA_hair.npz',1.0),('work/static_PAPA.npz',.01)):
    d=dict(np.load(fn)); d['cap']=(h['cap']*k).astype(np.float32); d['cap_r']=(h['cap_r']*k).astype(np.float32); np.savez(fn+'.tmp.npz',**d); os.replace(fn+'.tmp.npz',fn)
c=h['cap']; L=np.linalg.norm(np.diff(c,axis=1),axis=2).sum(1); print('length cm',np.percentile(L,[1,10,50,90,99]).round(2),'box',c.reshape(-1,3).min(0).round(1),c.reshape(-1,3).max(0).round(1),'skull top',V[:,2].max().round(1),'back',V[:,1].max().round(1),'side',V[:,0].max().round(1))
