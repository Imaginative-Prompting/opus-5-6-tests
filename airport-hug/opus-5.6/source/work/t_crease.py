import sys; sys.path.insert(0,'src/lib')
import numpy as np, quick as Q, head as H
for who,n,fr in (('NORA','S09',(64,104)),('PAPA','S10',(20,60)),('PAPA','S08',(56,))):
    s=Q.st(who); C=getattr(H,who); m=len(s['rest'])-len(s['ear_v'])-(len(s['nose_v']) if 'nose_v' in s else 0); X=s['rest'][:m]*100; F=s['Q']; F=F[(F<m).all(1)]; E=np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]]); E=np.vstack([E,E[:,::-1]]); cnt=np.bincount(E[:,0],minlength=m)[:,None].clip(1)
    print(who,'eye',{k:np.round(C[k],2).tolist() for k in C if k in('eye_c','eye_r','lid_in','lid_out','eye_pos')})
    for i in fr:
        d=np.load(f'work/bake/{n}/{i+1:04d}.npz'); k=who[0]+'_'; D=((d[k+'P'][:m]-d[k+'ph'])@d[k+'Rh']-s['rest'][:m])*100
        av=np.stack([np.bincount(E[:,0],D[E[:,1],a],minlength=m) for a in range(3)],1)/cnt; r=np.linalg.norm(D-av,axis=1); q=(X[:,2]>-4.2)&(X[:,1]<4); j=np.where(q&(r>.03))[0]; print(' ',n,i,'rough points',len(j),'max',r[q].max().round(3))
        for x0 in (0,1.0,2.0,3.0,3.5,4,4.5,5.0,5.5,6.0,6.5):
            g=j[(np.abs(X[j,0])>=x0)&(np.abs(X[j,0])<x0+(1 if x0<3 else .5))]
            if len(g): print('    |x| from',x0,len(g),'z',np.percentile(X[g,2],[0,50,100]).round(2),'y',np.percentile(X[g,1],[0,50,100]).round(2),'rough',r[g].max().round(3))
