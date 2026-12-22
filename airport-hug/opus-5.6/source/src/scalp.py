"""two masks on the head skin of both people, kept in their static data (safe to run again):
scalp  1 where hair grows densely: the skin seen between the strands takes the colour of the hair's shade
sss    0 on the added ears and nose walls and just round them: there two skins lie a tenth of a millimetre apart, light cannot spread below the surface as elsewhere and the skin came out pale; plain skin colour matches"""
import sys,os; sys.path.insert(0,'src/lib')
import numpy as np, head as H
from scipy.spatial import cKDTree
S=lambda x:(lambda u:u*u*(3-2*u))(np.clip(x,0,1))
for who in ('PAPA','NORA'):
    fn=f'work/static_{who}.npz'; d=dict(np.load(fn)); ne=len(d['ear_v']); nn=len(d['nose_v']) if 'nose_v' in d else 0; N=len(d['rest']); m=N-ne-nn
    if 'col_plain' in d: d['col']=d.pop('col_plain')                      # undo the first version
    r=d['cap'][:,0]; T=cKDTree(r); d0=np.median(T.query(r[::7],k=7)[0][:,6]); near=np.where(T.query(d['rest'][:m],k=1,distance_upper_bound=.011)[0]<.011)[0]; W=lambda X:T.query_ball_point(X,.0075,return_length=True,workers=8); full=np.median(W(r[::11])); sc=np.zeros(N)          # how full of roots the disc of 0.75 cm round each point is: half at the hairline, so the shade only begins behind the first strands
    sc[near]=S((W(d['rest'][near])/full-.52)/.46)
    dn=cKDTree(d['rest'][m:]).query(d['rest'][:m])[0]*100; ss=np.zeros(N); ss[:m]=S((dn-.12)/.65)
    C=getattr(H,who); X=d['rest'][:m]*100; ax=np.abs(X[:,0]); mz,mw=C['mouth_z'],C['mouth_w']
    k=S((0.75-np.hypot(ax-mw,X[:,2]-mz))/.35)*(X[:,1]<3.0); c=d['col'][:m,:3]; d['col'][:m,:3]=np.maximum(c,k[:,None]*np.array([.40,.185,.140]))          # the corners of the mouth stay a soft shadow instead of a red hole
    d['scalp']=sc.astype(np.float32); d['sss']=ss.astype(np.float32); np.savez(fn+'.tmp.npz',**d); os.replace(fn+'.tmp.npz',fn)
    print(who,'root spacing cm',round(d0*100,3),'scalp points',int((sc>.5).sum()),'plain skin points',int((ss<.5).sum()),'of',N)
