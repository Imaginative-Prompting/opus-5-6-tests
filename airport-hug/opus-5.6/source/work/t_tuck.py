import sys; sys.argv=['x']; src=open('work/t_shoe.py').read().split("for n,i,c,s,off in")[0]; exec(src)
import tuck as TK
lab=[];ims=[]
def pic2(n,i,cam):
    f=f'work/bake/{n}/{i+1:04d}.npz'; z=np.load(f); d={k:z[k] for k in z.files}
    if 'N_tuck' not in d:
        P=d['N_pants'].astype(float)*100
        for sd in 'LR':
            m=(TK.PV[:,0]>0) if sd=='L' else (TK.PV[:,0]<0); P[m]=TK.tuck(P[m],d['N_shoes'+sd].astype(float)*100,sd)[0]
        d['N_pants']=(P*.01).astype(np.float32)
    o=Q.np.load
    class Z(dict): files=property(lambda s:list(s))
    Q.np.load=lambda p,*a,**k: Z(d) if str(p).endswith(f'{n}/{i+1:04d}.npz') else o(p,*a,**k); oc=Q.cam; Q.cam=lambda n_,i_,d_: cam(d)
    try: return Image.fromarray(Q.picture(n,i,640,640))
    finally: Q.np.load=o; Q.cam=oc
for n,i in (('S19',50),('S13',20),('S06',60)):
    for off in ((1.2,.6,.2),(1.0,-1.0,.3),(-.9,1.0,.3),(.2,1.4,.3)):
        ims.append(pic2(n,i,(lambda d,off=off:( (d['N_shoesL'].mean(0)+d['N_shoesR'].mean(0))/2+np.array([0,0,.14])+np.array(off),(d['N_shoesL'].mean(0)+d['N_shoesR'].mean(0))/2+np.array([0,0,.14]),42.0)))); lab.append(f'{n} {i} {off}')
Vw.sheet(ims,4,lab).save('work/t_tuck.png')
