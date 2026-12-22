"""Breaks closed meshes into Voronoi shards with capped, slightly rough edges."""
import numpy as np, sys, os
sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','pylib'))
import trimesh
from trimesh.intersections import slice_mesh_plane
def weld(V,F):
    V=np.asarray(V,float); q=np.round(V,6); u,inv=np.unique(q,axis=0,return_inverse=True); F=inv.ravel()[np.asarray(F)]; F=F[(F[:,0]!=F[:,1])&(F[:,1]!=F[:,2])&(F[:,0]!=F[:,2])]; return trimesh.Trimesh(u,F,process=False)
def shatter(V,F,n,seed=0,centre=None,bias=1.0,scale=(1,1,1)):
    """n shards; seeds sit on the surface, denser near `centre` (the point that hits). returns list of (V,F)"""
    r=np.random.default_rng(seed); m=weld(V,F); sc=np.array(scale,float); P,_=trimesh.sample.sample_surface(m,max(400,n*30),seed=int(seed)); P=np.asarray(P)
    if centre is not None: d=np.linalg.norm(P-centre,axis=1); w=1/(.15*np.ptp(V,0).max()+d)**bias; w/=w.sum()
    else: w=None
    S=P[r.choice(len(P),n,replace=False,p=w)]*sc; out=[]; bad=0
    for i in range(n):
        q=m; o=np.argsort(np.linalg.norm(S-S[i],axis=1))[1:]
        for j in o:
            mid=(S[i]+S[j])/2; nr=(S[i]-S[j]); 
            if len(q.vertices)==0: break
            if (((q.vertices*sc-mid)@nr)>=-1e-9).all(): continue
            try: q=slice_mesh_plane(q,nr*sc/np.linalg.norm(nr*sc),mid/sc,cap=True,engine='earcut')
            except Exception as e:
                bad+=1; last=e
                try: q=slice_mesh_plane(q,nr*sc/np.linalg.norm(nr*sc),mid/sc,cap=False)
                except Exception: q=trimesh.Trimesh(); break
            q=trimesh.Trimesh(q.vertices,q.faces,process=False)
        if len(q.faces)<4: continue
        for c in (q.split(only_watertight=False) if len(q.faces)<20000 else [q]):
            if len(c.faces)>=4 and np.ptp(c.vertices,0).max()>.004: out.append((np.array(c.vertices),np.array(c.faces)))
    if bad: print('fracture: uncapped cuts',bad,repr(last)[:120])
    if not out: raise RuntimeError('fracture produced nothing')
    return out
def hull(V,k=40):
    """a light convex outline for the solver"""
    from scipy.spatial import ConvexHull
    V=np.asarray(V,float); V=V+np.random.default_rng(1).normal(0,2e-5,V.shape)
    if len(V)>k*3:
        g=np.random.default_rng(0).normal(size=(k,3)); g/=np.linalg.norm(g,axis=1)[:,None]; V=V[np.unique(np.argmax(V@g.T,0))]
    try: return V[ConvexHull(V).vertices]
    except Exception: return V
if __name__=='__main__':
    import house,raster,time; from PIL import Image; I=house.build(); t=time.time(); ims=[]
    for n in ('topVase','plate0','lampT','mugC'):
        P=[q for q,m in I[n]['parts'] if m.startswith(('glaze','porc','terra'))]; s=shatter(*P[0],14,3,centre=np.array([.05,0,0.])); print(n,len(s),round(time.time()-t,2)); c=P[0][0].mean(0); r=np.random.default_rng(2); M=[(v+(v.mean(0)-c)*.45,f,r.uniform(.4,1,3)) for v,f in s]; ims.append(raster.render(M,(.35,-.45,.42),(0,0,.12 if n!='plate0' else 0),fov=38,W=460,H=420))
    Image.fromarray(raster.grid(ims,4)).save('test/frac.png')
