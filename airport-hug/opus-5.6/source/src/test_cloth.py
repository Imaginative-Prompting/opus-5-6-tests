"""Drape both coats on standing bodies: A-pose -> arms down"""
import sys,time; sys.path.insert(0,'src/lib')
import numpy as np, rig as K, cloth as CL, view as Vw, cast
t=time.time(); who=sys.argv[1]; b=cast.BODY[who]; z=np.load(f'work/{who}_coat.npz'); V,F=z['V'],z['F']; part=z['part']; row=z['row']; ident=[np.eye(3)]*len(K.J); PS=K.Pose(b)
bend=np.where(part==1,3.0,1.0); C=CL.Cloth([dict(V=V,F=F,X0=z['X0'],body=0,bend=bend,links=z['links'])]); C.mask[:,1]=0
near=np.where((part==1)&(row<=z['stand']))[0]; neck=np.unique(np.r_[z['neck'],near]); R0,P0=b.fk(ident,b.rest[0]); ch=K.JI['chest']
def pose(u):
    c=dict(root=b.rest[0]); 
    for sd,q in ((1,'L'),(-1,'R')):
        S_=b.rest[K.JI['ua'+q]]; a0=44+(9-44)*u; fw=8+6*u; a=a0*K.D; f_=fw*K.D; d=np.array([sd*np.sin(a)*np.cos(f_),-np.sin(f_),-np.cos(a)*np.cos(f_)]); c['h'+q]=dict(p=S_+d*(b.ua+b.fa)*(1-0.012*u),pole=(sd*0.2,1,0))
    return PS.solve(c)
def caps(R,P): return b.capsules(R,P)+(np.zeros(len(b.caps),int),)
def pin(R,P): return (V[neck]-P0[ch])@R[ch].T+P[ch]
N=26; s=lambda x:x*x*(3-2*x); prev=pose(0); C.frame(caps(*prev),caps(*prev),1/24,(neck,pin(*prev),pin(*prev),np.full(len(neck),0.35))); print('first',round(time.time()-t,1)); tt=time.time()
for f in range(1,N+1):
    cur=pose(s(min(1,f/18))); C.frame(caps(*prev),caps(*cur),1/24,(neck,pin(*prev),pin(*cur),np.full(len(neck),0.35))); prev=cur
print(who,C.n,'verts',round((time.time()-tt)/N,3),'s/frame'); X=C.x; np.save(f'work/{who}_drape.npy',X)
ee=CL.edges(F); e=np.linalg.norm(X[ee[:,0]]-X[ee[:,1]],axis=1)/np.linalg.norm(V[ee[:,0]]-V[ee[:,1]],axis=1); print('seams',C.nseam,'of',len(C.E),'stretch p1/50/99',np.percentile(e,[1,50,99]).round(3),'nan',np.isnan(X).any())
O=cast.draw(who,*prev)+[dict(V=X,F=F,color=cast.COL[who])]; z_=b.H*.52
ims=[Vw.render(O,e_,(0,0,z_),fv,520,680,ss=1) for e_,fv in (((0,-460,z_+10),22),((-300,-330,z_+40),22),((60,450,z_+20),22))]+[Vw.render(O,(-60,-150,b.H*0.95),(0,0,b.H*.82),24,520,680,ss=1)]
Vw.sheet(ims).save(f'work/drape_{who}.png'); print('total',round(time.time()-t,1))
