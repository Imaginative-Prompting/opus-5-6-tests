"""which shots have house pieces that cross the camera plane and still cover part of the picture (the CPU preview drops those triangles)"""
import sys,json,re,numpy as np; sys.path.insert(0,'src'); from concurrent.futures import ProcessPoolExecutor
O=re.search(r"ORDER='([^']+)'",open('src/edit.py').read()).group(1).split()
def go(n):
    import comp; from scipy.spatial.transform import Rotation as Ro
    J=json.load(open(f'data/shots/{n}/shot.json')); I=np.load(f'data/shots/{n}/items.npz'); H=np.load('data/house.npz',allow_pickle=True); B=np.load('data/pieces.npz',allow_pickle=True); names=[str(x) for x in I['names']]; rg=np.random.default_rng(1); out={}; G={}
    for f in range(1,J['n']+1,6):
        c=J['cam'][f]; e,r,u,fw=comp.camera(c)
        for k,nm in enumerate(names):
            if not I['vis'][k,f] or nm in J['wild']: continue
            if nm not in G:
                Z=H if nm+'|V' in H.files else B if nm+'|V' in B.files else None; G[nm]=None if Z is None else (Z[nm+'|V'],Z[nm+'|F'])
            if G[nm] is None: continue
            V,F=G[nm]; W=Ro.from_quat(I['Q'][k,f]).apply(V)+I['P'][k,f]; z=(W-e)@fw
            if z.min()>.12: continue
            t=z[F]; q=(t.min(1)<.06)&(t.max(1)>.06)
            if not q.any(): continue
            T=W[F[q]]; b=rg.dirichlet((1,1,1),160); P=(b[None,:,:,None]*T[:,None]).sum(2).reshape(-1,3)-e; zz=P@fw; g=zz>.03; x=(P@r)[g]/zz[g]*c['lens']/18*.5+.5; y=.5-(P@u)[g]/zz[g]*c['lens']/18*.5*16/9; i=(x>0)&(x<1)&(y>0)&(y<1)
            if i.sum(): cov=len(set(zip((x[i]*24).astype(int),(y[i]*14).astype(int))))/(24*14); out.setdefault(nm,[]).append((f,round(cov,2)))
    return n,{k:v for k,v in out.items() if max(q[1] for q in v)>.02}
if __name__=='__main__':
    with ProcessPoolExecutor(12) as ex:
        for n,o in ex.map(go,O):
            for k,v in o.items(): print(n,k,v[:4],'...',v[-1])
    print('checked',len(O))
