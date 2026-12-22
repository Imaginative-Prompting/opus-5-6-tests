# Skin tone regions of the hands (palm side, knuckles), smooth over the joints.  work/hand.npz -> work/hand.npz
import sys, numpy as np; sys.path.insert(0,'src'); import hand as hd; import scipy.sparse as sp
n_=lambda v: v/max(np.linalg.norm(v),1e-9); sm=lambda x,a,b: (lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def lap(Q,n):
    i=np.r_[Q[:,0],Q[:,1],Q[:,2],Q[:,3]]; j=np.r_[Q[:,1],Q[:,2],Q[:,3],Q[:,0]]; A=sp.coo_matrix((np.ones(len(i)),(i,j)),(n,n)).tocsr(); A=((A+A.T)>0).astype(np.float64); return sp.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A
def tone(kind,H):
    V,N,Q=H[kind+'_V'].astype(float),H[kind+'_N'].astype(float),H[kind+'_Q']; N=N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9); P=hd.pose(kind); S=np.zeros(len(V)); W=np.zeros(len(V)); near=np.full(len(V),1e9)
    for k,p in P.items():
        r=hd.RAD[k] if k!='t' else (12.0,10.6,11.2,9.6,9.9,8.2)
        if k=='t': b=np.array([.45,.25,-.8]) if kind=='grip' else np.array([.35,.3,-.88])
        else: c=p[1]-(p[0]+p[2])/2; b=c if np.linalg.norm(c)>4 else np.array([0,0,-1.])
        for s in range(3):
            a,q=p[s],p[s+1]; e=q-a; t=np.clip(((V-a)@e)/(e@e),0,1); d=np.linalg.norm(V-a-t[:,None]*e,axis=1)-r[2*s]*.95; u=n_(e); w=n_(b-(b@u)*u); f=sm(-(N@w),.05,.80); g=np.exp(-np.maximum(d,0)**2/(2*2.2**2))*np.exp(-((((V-a)@u)-np.clip((V-a)@u,0,np.linalg.norm(e)))/6.)**2); S+=g*f; W+=g; near=np.minimum(near,d)
    body=sm(N[:,2],.05,.75); kf=np.clip(W*1.2,0,1); pal=(S+1e-3*body)/(W+1e-3); L=lap(Q,len(V))
    # over the palm block itself the hand's own front counts
    pal=pal*kf+body*(1-kf)
    for _ in range(45): pal=.35*pal+.65*(L@pal)
    kn=H[kind+'_kn'].astype(float)*(1-pal)
    for _ in range(8): kn=.4*kn+.6*(L@kn)
    # creases over the two finger joints: distance across the joint (mm) and how strongly they show
    al=np.zeros(len(V)); kw=np.zeros(len(V))
    for k,p in P.items():
        r=hd.RAD[k] if k!='t' else (12.0,10.6,11.2,9.6,9.9,8.2)
        if k=='t': b=np.array([.45,.25,-.8]) if kind=='grip' else np.array([.35,.3,-.88])
        else: c=p[1]-(p[0]+p[2])/2; b=c if np.linalg.norm(c)>4 else np.array([0,0,-1.])
        for j,R,sz in((1,r[2],8.2),(2,r[4],5.4)):
            t=n_(n_(p[j]-p[j-1])+n_(p[j+1]-p[j])); w=n_(b-(b@t)*t); d=V-(p[j]+w*R*.96); x=np.abs(d@np.cross(t,w)); m=np.exp(-((d@t)/sz)**2)*np.exp(-(x/(R*.95))**4)*sm(N@w,.05,.55)*np.exp(-np.maximum(np.abs(d@w)-R*.8,0)**2/9.); u=m>kw; al[u]=(d@t)[u]; kw[u]=m[u]
    return pal.astype(np.float32),kn.astype(np.float32),al.astype(np.float32),kw.astype(np.float32)
if __name__=='__main__':
    import raster, cv2; H=dict(np.load('work/old/hand_1833.npz')); ims=[]
    for kind in('grip','rest'):
        o=H[kind+'_pal'].copy(); H[kind+'_pal'],H[kind+'_kn'],H[kind+'_al'],H[kind+'_kw']=tone(kind,H); Q=H[kind+'_Q']; a=H[kind+'_pal']; print(kind,'pal jump max %.3f (was %.2f), mean %.3f (was %.3f)'%(np.abs(a[Q]-np.roll(a[Q],1,1)).max(),np.abs(o[Q]-np.roll(o[Q],1,1)).max(),a.mean(),o.mean()))
        V,N=H[kind+'_V'].astype(float),H[kind+'_N'].astype(float); T=np.concatenate([Q[:,[0,1,2]],Q[:,[0,2,3]]]); b0=np.array([142,88,64])/255.; pm=np.array([196,140,112])/255.; k0=np.array([98,58,44])/255.
        for pal,kn in((H[kind+'_kw']*np.clip(np.sin(H[kind+'_al']*2*np.pi/1.7),0,1),H[kind+'_kn']),(a,H[kind+'_kn'])):
            C=b0*(1-pal[:,None])+pm*pal[:,None]; C=C*(1-.45*kn[:,None])+k0*.45*kn[:,None]
            for ang in(-150,-90,20):
                t=np.radians(ang); R=np.array([[np.cos(t),0,np.sin(t)],[0,1,0],[-np.sin(t),0,np.cos(t)]]); X=(V-[0,50,20])@R.T; n=N@R.T; P2=np.stack([X[:,0]*2.6+230,-X[:,1]*2.6+270,X[:,2]],1).astype(np.float32); T2=T.astype(np.int32); res=raster._ras(P2,n.astype(np.float32),C.astype(np.float32),T2,460,540)
                Z,NB,CB=res if len(res)==3 else (res[0],res[1],res[2]); im=CB*(.35+.75*np.clip(NB@n_(np.array([.3,.5,.8])),0,1))[...,None]; ims.append(np.clip(im,0,1)[...,::-1])
    cv2.imwrite('/tmp/dry_tone.png',(np.vstack([np.hstack(ims[:6]),np.hstack(ims[6:])])*255).astype(np.uint8)); np.savez('work/hand.npz',**H)
