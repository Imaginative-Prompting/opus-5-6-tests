# Folds of a heavy knit: strengthens the drape the cloth solver found and adds the folds its mesh was too coarse for (armpits, elbows, above the cuffs, belly).
# They live in cloth coordinates, so they travel with the knit.  work/garment_h.npy -> work/garment_s.npy
import numpy as np, scipy.sparse as sp, time, sys; sys.path.insert(0,'src'); from garment_geo import n_; from groom import noise3
t0=time.time(); G=np.load('work/garment_h.npy',mmap_mode='r'); m=np.load('work/garment_meta.npz'); V=m['V0'].astype(float); Q=m['Q']; reg=m['reg']; kind=m['kind']; n=len(V); nf=len(G)
E=np.unique(np.sort(np.concatenate([Q[:,[i,(i+1)%4]] for i in range(4)]),1),axis=0); A=sp.coo_matrix((np.ones(2*len(E)),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),shape=(n,n)).tocsr(); P=(sp.diags(1/np.maximum(np.asarray(A.sum(1)).ravel(),1))@A).astype(np.float32); pin=kind>0
def prof(d,s): return np.exp(-(d/s)**2)-.42*np.exp(-(d/(2.1*s))**2)
wv=(noise3(V,46.,3,2)-.5)*2; wv2=(noise3(V+[300,0,0],23.,3,2)-.5)*2
def line(p,q,amp,s,fade0=.12,fade1=.75,bow=0.):
    # one fold on the body seen from the front: from p to q (x,y), strongest near p
    p,q=np.array(p,float),np.array(q,float); d=q-p; L=np.linalg.norm(d); d/=L; nn=np.array([-d[1],d[0]]); X=V[:,:2]-p; u=X@d/L; v=X@nn-bow*np.clip(u,0,1)*(1-np.clip(u,0,1))*4+4.5*wv; e=np.clip(u/fade0,0,1)*np.clip((1-u)/fade1,0,1); return amp*prof(v,s)*e*(3-2*e)*e
H=np.zeros(n); body=reg==0; front=body&(V[:,2]>-104)
for s in(1,-1):
    j=.0 if s>0 else 1.; F=[((168,-318),(48,-268),5.2,10.,.10,.85,8),((172,-350),(52,-345),5.0,10.5,.08,.85,-6),((172,-386),(66,-430),4.8,12.,.08,.85,-9),((165,-292),(96,-222),3.6,9.,.12,.8,4),((160,-430),(70,-500),4.4,12.,.12,.8,-8),((150,-470),(20,-505),3.6,12.,.2,.7,6)]
    for a,b,amp,sg,f0,f1,bw in F:
        k=1+.22*np.sin(7*amp+3*j+sg); H+=np.where(front,line((a[0]*s,a[1]+7*j),(b[0]*s+9*j,b[1]-9*j),amp*k,sg*(1+.1*j),f0,f1,bw*s),0)
    S,El,W=m[f'J{s}']; u,w=n_(El-S),n_(W-El); nn=n_(np.cross(u,w)); inn=n_(w-u); q=reg==s; X=V-El; fore=(X@n_(u+w))>0
    # elbow: folds fan out from the inside of the bend
    c=El+inn*52; Y=V-c; psi=np.arctan2(Y@n_(u+w),-(Y@inn)); rr=np.hypot(Y@n_(u+w),Y@inn); side=1-.55*np.clip(np.abs(Y@nn)/60,0,1)**2; fan=np.cos(psi*7.5+.9*wv+j)*np.exp(-(psi/1.25)**2)*np.clip(rr/18,0,1)*np.exp(-np.clip(rr-22,0,None)/62); H+=np.where(q,5.0*fan*side,0)
    # forearm: knit pushed up behind the cuff; upper arm: long slanting pulls
    al=X@w; an=np.arctan2(X@nn,X@np.cross(nn,w)); Lw=np.linalg.norm(W-El); z=Lw-al+7*wv; ring=sum(a_*prof(z-(c_+9*np.sin(an+p_)),s_)*(.45+.55*np.cos(an-p_*1.7)) for a_,c_,s_,p_ in((5.4,72,9.,.4),(5.2,101,10.,2.3),(4.0,134,11.,4.1),(3.2,170,12.,.9))); H+=np.where(q&fore,ring*np.clip((z-48)/16,0,1),0)
    al=(V-S)@u; an=np.arctan2((V-S)@nn,(V-S)@np.cross(nn,u)); hel=sum(a_*prof((al-c_-26*np.sin(an-p_)+6*wv),s_)*(.35+.65*np.clip(np.cos(an-p_-.5),0,1)) for a_,c_,s_,p_ in((4.6,78,11.,.6),(4.4,122,12.,2.6),(3.8,176,12.,4.6),(3.4,226,11.,1.2))); H+=np.where(q&~fore,hel*np.clip((al-30)/40,0,1),0)
H+=1.5*wv*body*np.clip((-V[:,1]-300)/120,0,1)+.7*wv2*(~body)
nearpin=pin.astype(np.float32)
for _ in range(5): nearpin=np.maximum(nearpin,P@nearpin*1.0)
top=np.clip((-V[:,1]-205)/50,0,1)*np.where(body,1.,0)+np.where(body,0.,1.); H*=np.clip(1-nearpin,0,1)*top
for _ in range(2): H=.5*H+.5*(P@H)
H[pin]=0; print('fold height mm',np.percentile(H,[1,10,50,90,99]).round(2),'%.1f s'%(time.time()-t0))
mul=lambda Y:(P@Y.reshape(n,-1)).reshape(n,-1,3); O=np.zeros((nf,n,3),np.float32); a,b,c,d=Q.T
Fi=sp.coo_matrix((np.ones(4*len(Q)),(Q.T.ravel(),np.tile(np.arange(len(Q)),4))),shape=(n,len(Q))).tocsr().astype(np.float32); BO=float(sys.argv[1]) if len(sys.argv)>1 else .55; AM=float(sys.argv[2]) if len(sys.argv)>2 else 1.
for i0 in range(0,nf,64):
    X=np.array(G[i0:i0+64]).transpose(1,0,2); L=X.copy()
    for _ in range(26): L+=.6*(mul(L)-L)
    D=X-L; k=np.linalg.norm(D,axis=2,keepdims=True); D*=np.minimum(1.,7./np.maximum(k,1e-6)); D[pin]=0; Fn=np.cross(X[c]-X[a],X[d]-X[b]); N=(Fi@Fn.reshape(len(Q),-1)).reshape(n,-1,3); N/=np.linalg.norm(N,axis=2,keepdims=True)+1e-9
    for _ in range(3): N=N+.5*(mul(N)-N)
    N/=np.linalg.norm(N,axis=2,keepdims=True)+1e-9; Y=X+BO*D+AM*N*H[:,None,None].astype(np.float32); W_=Y.copy()
    for _ in range(3): Y+=.5*(mul(Y)-Y); Y-=.52*(mul(Y)-Y)
    Y[pin]=W_[pin]; O[i0:i0+64]=Y.transpose(1,0,2)
np.save('work/garment_s.npy',O); print('saved',O.shape,'%.1f s'%(time.time()-t0),np.isfinite(O).all())
