import sys,json,re; sys.path.insert(0,'src'); import numpy as np
from concurrent.futures import ProcessPoolExecutor
O=re.search(r"ORDER='([^']+)'",open('src/edit.py').read()).group(1).split()
def go(n):
    import catmotion as cm,edit
    s=[x for x in edit.shots() if x.name==n][0]; k=s.act.cat
    if k is None or s.nocat or not hasattr(k,'prepare'): return n,0,''
    T=np.array(s.times()); o=[]
    for v in (False,True):
        cm.TAILDROP=v; k._ready=False; k.prepare(); i=np.clip(np.round(T*k.hz).astype(int),0,k.n-1); o.append(k.TP[i][:,::3].copy())
    d=np.linalg.norm(o[0]-o[1],axis=2).max(1); return n,round(float(d.max()),1),f'frames {np.where(d>.5)[0][:1]}-{np.where(d>.5)[0][-1:]}'
if __name__=='__main__':
    with ProcessPoolExecutor(10) as ex:
        for r in ex.map(go,O):
            if r[1]>.3: print(*r)
