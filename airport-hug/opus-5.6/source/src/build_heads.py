"""Bake sculpt + groom for the two leads into work/<who>_*.npz"""
import sys,time; sys.path.insert(0,'src/lib')
import numpy as np, head as H, facerig as FR, groom as G, os
who=sys.argv[1]; C=getattr(H,who); t=time.time(); fn=f'work/{who}_mesh.npz'
if '-b' in sys.argv or not os.path.exists(fn):
    V,Q=H.build(C); np.savez(fn,V=V.astype(np.float32),Q=Q.astype(np.int32),col=H.paint(V,C))
z=np.load(fn); V,Q=z['V'].astype(float),z['Q']; rig=FR.neutral_normals(FR.FaceRig(C,V),Q); P=rig.pose({})
print('mesh',len(V),round(time.time()-t,2))
if who=='NORA':
    h=G.nora_hair(C,V,Q); br=G.brows(C,P,Q,n=620,Lm=0.62); chain=np.array([(0,16.4,3.4),(0,18.6,3.9),(0,20.2,1.6),(0,20.4,-2.4),(0,19.6,-7.0),(0,18.9,-11.5),(0,18.6,-15.5)],float)
    pg,pr=G.ponytail(h['tie'],chain)
    ws=[]
    for sd in (1,-1):
        ws+=[((sd*5.75,2.0,4.9),[(sd*0.55,-0.25,-1.9),(sd*0.62,-0.15,-4.3),(sd*0.25,0.15,-6.4)],9 if sd>0 else 6,0.10),
             ((sd*6.4,4.6,1.6),[(sd*0.35,-0.1,-1.8),(sd*0.25,0.2,-3.8)],8,0.08),((sd*3.0,13.4,-4.4),[(sd*0.5,0.9,-1.6),(sd*0.7,1.0,-3.6)],14,0.16)]
    wg,wr=G.wisps(C,ws)
    np.savez('work/NORA_hair.npz',cap=h['cap'],cap_r=h['cap_r'],pony=pg,pony_r=pr,wisp=wg,wisp_r=wr,tie=h['tie'],brow_vi=br['vi'],brow_off=br['off'],brow_r=br['r'])
else:
    h=G.papa_hair(C,V,Q); br=G.brows(C,P,Q,n=640,Lm=1.0,wild=0.24,rad=0.0085); mo=G.moustache(C,P,Q)
    np.savez('work/PAPA_hair.npz',cap=h['cap'],cap_r=h['cap_r'],brow_vi=br['vi'],brow_off=br['off'],brow_r=br['r'],mou_vi=mo['vi'],mou_off=mo['off'],mou_r=mo['r'])
print('hair',round(time.time()-t,2))
