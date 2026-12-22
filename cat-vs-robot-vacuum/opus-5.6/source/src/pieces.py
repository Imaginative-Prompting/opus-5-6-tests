"""Pre-breaks every breakable thing in the house. data/pieces.npz: meshes named item#k, in the item's own coordinates about their own centre."""
import numpy as np, json, sys
import house, fracture as fr
from geo import join
SOFT=('soil','cactus','leaf','stem','straw')           # what falls out of a pot in one lump
CFG=dict(vaseTall=26,lampT=18,bowl=15,cactus=12,jarB=16,topVase=26,topPot=15,topBowl=15,shVase=14,shPot=12,shHead=16,mugC=9,plantC=11,mugK1=9,mugK2=9,flour=20,plantBig=16,**{f'plate{i}':9 for i in range(7)})
def one(job):
    s,n,cnt=job; I=house.build(); O={}; meta={}
    def put(n,k,parts,mass):
        v,f=join(*[q for q,_ in parts]); c=(v.min(0)+v.max(0))/2; ms=sorted({m for _,m in parts}); mi=np.concatenate([np.full(len(q[1]),ms.index(m)) for q,m in parts]); G=[]; r=np.random.default_rng(k)
        for (q,_),m in parts: e=np.ptp(q,0); o=np.argsort(-e,kind='stable'); G.append((q-q.mean(0))[:,o]+r.uniform(-9,9,3))
        nm=f'{n}#{k}'; O[nm+'|V']=(v-c).astype(np.float32); O[nm+'|F']=f.astype(np.int32); O[nm+'|M']=mi.astype(np.int16); O[nm+'|G']=np.concatenate(G).astype(np.float32); O[nm+'|H']=fr.hull(v-c,34).astype(np.float32); meta[nm]=dict(c=c.tolist(),mats=ms,mass=float(mass),item=n)
    def vol(v,f): a,b,c=v[f[:,0]],v[f[:,1]],v[f[:,2]]; return abs(np.einsum('ij,ij->i',a,np.cross(b,c)).sum()/6)
    if n!='coffee':
        it=I[n]; P=it['parts']; hard=[(q,m) for q,m in P if m not in SOFT]; soft=[(q,m) for q,m in P if m in SOFT]; k=0; M=it['dyn'] or 6.0; br=[(q,m) for q,m in hard if m.startswith(('glaze','porc','terra'))]; rest=[(q,m) for q,m in hard if not m.startswith(('glaze','porc','terra'))]; V0=np.concatenate([q[0] for q,_ in br]); h=np.ptp(V0,0); hit=np.array([V0[:,0].max(),0,V0[:,2].min()+.25*h[2]])
        tot=sum(max(vol(*q),1e-9) for q,_ in br)
        for j,(q,m) in enumerate(br):
            nn=max(2,int(round(cnt*max(vol(*q),1e-9)/tot))) if j else cnt
            for v,f in fr.shatter(*q,nn if j else cnt,s*17+j,centre=hit,bias=.9): put(n,k,[((v,f),m)],M*.8*vol(v,f)/tot+.004); k+=1
        if n=='lampT':
            put(n,k,[(q,m) for q,m in rest if m=='shade'],.10); k+=1; put(n,k,[(q,m) for q,m in rest if m!='shade'],.12); k+=1
        elif rest: put(n,k,rest,.08); k+=1
        if soft: put(n,k,soft,M*.35+.05); k+=1
    if n!='coffee': return O,meta
    # the coffee table splits along the grain, then across
    C=I['coffee']['parts']; k=0
    for (q,m),nn,sc,seed in ((C[0],9,(.45,1,1),5),):
        for v,f in fr.shatter(*q,nn,seed,scale=sc): put('coffee',k,[((v,f),m)],8*vol(v,f)/.02*.5+.15); k+=1
    for q in C[1:]: put('coffee',k,[q],.45); k+=1
    return O,meta
def main():
    from multiprocessing import Pool
    with Pool(8) as p: R=p.map(one,[(s,n,c) for s,(n,c) in enumerate([*CFG.items(),('coffee',0)])],chunksize=1)
    O={}; meta={}; [(O.update(a),meta.update(b)) for a,b in R]
    np.savez('data/pieces.npz',meta=json.dumps(meta),**O); print(len(meta),'pieces',sum(len(v) for k,v in O.items() if k.endswith('|F')),'tris')
if __name__=='__main__': main()
