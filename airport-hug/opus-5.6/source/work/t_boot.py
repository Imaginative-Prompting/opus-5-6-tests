import sys; sys.argv=['x']; src=open('work/t_shoe.py').read().split("for n,i,c,s,off in")[0]; exec(src)
lab=[];ims=[]
for n,i in (('S19',5),('S19',50),('S18',60)):
    for off in ((1.2,.6,.2),(1.0,-1.0,.3),(-.9,1.0,.3),(.2,1.4,.3)):
        ims.append(pic(n,i,(lambda d,off=off:( (d['N_shoesL'].mean(0)+d['N_shoesR'].mean(0))/2+np.array([0,0,.14])+np.array(off),(d['N_shoesL'].mean(0)+d['N_shoesR'].mean(0))/2+np.array([0,0,.14]),42.0)),0)); lab.append(f'{n} {i} {off}')
Vw.sheet(ims,4,lab).save('work/t_boot.png')
z=np.load('work/bake/S19/0051.npz'); 
for s in 'LR':
    S=z['N_shoes'+s]; print(s,'shoe centre',S.mean(0).round(3),'top',S[S[:,2]>S[:,2].max()-.02].mean(0).round(3),'min z',S[:,2].min().round(3))
sys.path.insert(0,'src/lib'); import perf as PF, cast
R,P=PF.pose('NORA',float(z['t']))[0]; print('t',z['t']); c=cast.BODY['NORA']; print([a for a in dir(c) if not a.startswith('_')][:40]); 
