"""Coats and trousers as triangle sheets in the rest A-pose. cm."""
import numpy as np, torch, sdf as S, rig as K
def T(a): return torch.as_tensor(np.asarray(a,np.float32),device=S.DEV)
def tri(Q): return np.vstack([Q[:,[0,1,2]],Q[:,[0,2,3]]]) if Q.shape[1]==4 else Q
def clip(V,F,g):
    """keep g<0; triangles crossing g=0 are split exactly. g: function of (n,3)"""
    d=g(V); s=d<0; c=s[F].sum(1); keep=F[c==3]; out=[keep]; newV=[V]; base=len(V); cache={}
    def cut(i,j):
        nonlocal base
        k=(min(i,j),max(i,j))
        if k not in cache:
            t=d[i]/(d[i]-d[j]); newV.append((V[i]+(V[j]-V[i])*t)[None]); cache[k]=base; base+=1
        return cache[k]
    add=[]
    for f in F[(c==1)|(c==2)]:
        q=s[f]; n=q.sum(); r=int(np.argmax(q)) if n==1 else int(np.argmin(q)); a,b,e=f[r],f[(r+1)%3],f[(r+2)%3]
        if n==1: add.append((a,cut(a,b),cut(a,e)))
        else: x,y=cut(b,a),cut(e,a); add.append((b,e,x)); add.append((e,y,x))
    if add: out.append(np.array(add))
    V2=np.vstack(newV); F2=np.vstack(out); u=np.unique(F2); m=np.full(len(V2),-1); m[u]=np.arange(len(u)); return V2[u],m[F2]
def remesh(V,F,L,it=8):
    import pymeshlab as ml
    ms=ml.MeshSet(); ms.add_mesh(ml.Mesh(V,F)); ms.meshing_merge_close_vertices(threshold=ml.PercentageValue(0.02))
    ms.meshing_isotropic_explicit_remeshing(iterations=it,adaptive=False,targetlen=ml.PureValue(L),featuredeg=60,checksurfdist=False,reprojectflag=True,smoothflag=True)
    m=ms.current_mesh(); return m.vertex_matrix().copy(),m.face_matrix().copy()
def ell(x,y,a,b):
    k0=torch.sqrt((x/a)**2+(y/b)**2+1e-9); k1=torch.sqrt((x/(a*a))**2+(y/(b*b))**2+1e-9); return k0*(k0-1)/k1
def interp(z,pts):
    zs=T([p[0] for p in pts]); vs=T([p[1] for p in pts]); i=torch.clamp(torch.searchsorted(zs,z.contiguous())-1,0,len(pts)-2); t=torch.clamp((z-zs[i])/(zs[i+1]-zs[i]),0,1); t=t*t*(3-2*t)*0.5+t*0.5; return vs[i]+(vs[i+1]-vs[i])*t
def coat_sdf(b,D):
    J=K.JI; Sh,El,Wr=[b.rest[J[n+'L']] for n in ('ua','fa','ha')]
    def f(p):
        x,y,z=p; ax=torch.sqrt(x*x+.01); a=interp(z,D['a']); bb=interp(z,D['b']); yc=interp(z,D['y'])
        d=S.smax(ell(ax,y-yc,a,bb),z-D['top'],7.0); q=(ax,y,z)
        d=S.smin(d,S.capsule(q,D['nk'],D['tip'],D['nkr'],D['tipr']),4.5)
        u=(Wr-El)/np.linalg.norm(Wr-El); end=Wr+u*(D['cuff']+4)
        s=S.smin(S.capsule(q,Sh+np.array([0.3,0,-0.6]),El,D['sl'][0],D['sl'][1]),S.capsule(q,El,end,D['sl'][1],D['sl'][2]),2.0)
        return S.smin(d,s,D['arm_k'])
    return f
COAT=dict(
 PAPA=dict(a=[(40,26.5),(50,25.8),(95,22.2),(108,20.8),(125,21.6),(136,19.5),(143,14.5),(149,10.5)],b=[(40,18.6),(50,18.0),(95,15.6),(108,14.8),(125,14.6),(136,13.2),(143,11.5),(149,9.5)],y=[(40,0.5),(95,0.8),(108,0.4),(125,1.4),(149,3.2)],top=148.5,
   nk=(5.0,4.4,148.6),nkr=3.6,tip=(17.2,3.2,144.2),tipr=5.6,sl=(8.8,7.3,5.7),cuff=2.2,arm_k=5.0,hem=54.0,nh=(7.7,7.5,3.4,0.42),nz=147.6,ov=4.2,L=0.95,collar=dict(stand=3.0,fall=6.2,flare=0.50,point=3.2)),
 NORA=dict(a=[(50,25.6),(62,24.4),(88,20.8),(99,18.2),(117,18.4),(127,16.6),(133,12.5),(139,9.3)],b=[(50,20.5),(62,19.2),(88,16.0),(99,13.8),(117,15.6),(127,13.2),(133,10.6),(139,8.4)],y=[(50,0.6),(88,1.0),(99,0.6),(117,-0.7),(127,1.0),(139,3.0)],top=138.6,
   nk=(4.6,4.2,138.6),nkr=3.2,tip=(14.9,3.2,134.2),tipr=4.9,sl=(7.4,6.2,5.1),cuff=1.6,arm_k=4.5,hem=66.0,nh=(6.9,6.8,3.3,0.42),nz=137.4,ov=3.8,L=0.85,collar=dict(stand=2.4,fall=7.4,flare=0.58,point=2.6)))
def weld(V,F,tol=1e-3):
    from scipy.spatial import cKDTree
    pr=cKDTree(V).query_pairs(tol,output_type='ndarray'); m=np.arange(len(V)); m[pr[:,1]]=np.minimum(m[pr[:,1]],pr[:,0]); u,inv=np.unique(m,return_inverse=True); return V[u],inv[F]
def boundary(F):
    E=np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,0]]]); s=np.sort(E,1); _,i,c=np.unique(s,axis=0,return_index=True,return_counts=True); return E[i[c==1]]
def loops(B):
    nx={a:b for a,b in B}; out=[]
    while nx:
        s=next(iter(nx)); l=[s]; c=nx.pop(s)
        while c!=s and c in nx: l.append(c); c=nx.pop(c)
        out.append(l)
    return out
def coat(who):
    b={'PAPA':K.PAPA,'NORA':K.NORA}[who]; D=COAT[who]; f=coat_sdf(b,D); h=0.75
    ax=[np.arange(-7,92,h),np.arange(-34,36,h),np.arange(D['hem']-3,162,h)]; V,Q=S.mesh_ax(f,ax,relax=2); F=tri(Q)
    J=K.JI; El,Wr=b.rest[J['faL']],b.rest[J['haL']]; u=(Wr-El)/np.linalg.norm(Wr-El); nx,ny,ncy,tilt=D['nh']
    V,F=clip(V,F,lambda P:D['hem']-P[:,2])
    V,F=clip(V,F,lambda P:np.where((np.linalg.norm((P-El)-((P-El)@u)[:,None]*u,axis=1)<13)&((P-El)@u>4),(P-Wr)@u-D['cuff'],-1.0))
    V,F=clip(V,F,lambda P:np.where(P[:,2]>D['nz']-9,-(np.sqrt((P[:,0]/nx)**2+((P[:,1]-ncy)/ny)**2)-1)*nx,-1.0))
    # left half: front reaches past the centre by 'ov', back stops at the centre seam
    fr=lambda P:1/(1+np.exp(-(1.5-P[:,1])/0.4))
    V,F=clip(V,F,lambda P:np.where(P[:,1]<1.5,-D['ov']-P[:,0],-P[:,0]))
    V,F=remesh(V,F,D['L'])
    bk=(np.abs(V[:,0])<0.35)&(V[:,1]>1.5); bv=np.unique(boundary(F)); isb=np.zeros(len(V),bool); isb[bv]=True; V[bk&isb,0]=0.0
    M=V*np.array([-1,1,1.0]); n=len(V); F2=F[:,::-1]+n; lap=1 if who=='PAPA' else -1     # which side lies on top
    P=np.vstack([V,M]); FF=np.vstack([F,F2]); side=np.r_[np.ones(n),-np.ones(n)]
    import view as Vw
    N=Vw.vnormals(P,FF); w=np.clip((D['ov']+2.2-np.abs(P[:,0]))/2.2,0,1)*(P[:,1]<1.5); w=w*w*(3-2*w); P=P+N*(0.42*lap*side*w)[:,None]
    P,FF=weld(P,FF); nb=len(P)
    # collar grows from the neckline
    cc=D['collar']; B=boundary(FF); near=lambda i:np.sqrt((P[i,0]/nx)**2+((P[i,1]-ncy)/ny)**2)<1.12 and P[i,2]>D['nz']-9
    seg=[(a,c) for a,c in B if near(a) and near(c)]; nxm={a:c for a,c in seg}; start=[a for a in nxm if a not in set(nxm.values())]
    s=start[0]; line=[s]
    while line[-1] in nxm: line.append(nxm[line[-1]])
    hs=np.sign(P[line[3],0]); a0=next(i for i,q in enumerate(line) if P[q,0]*np.sign(P[line[len(line)//4],0])>0.3); b0=next(i for i,q in enumerate(line[::-1]) if P[q,0]*np.sign(P[line[3*len(line)//4],0])>0.3); line=line[a0:len(line)-b0]     # collar meets at centre front
    line=np.array(line); X=P[line]; m=len(line); arc=np.r_[0,np.cumsum(np.linalg.norm(np.diff(X,axis=0),axis=1))]; sp=arc/arc[-1]
    o=np.stack([X[:,0]/nx,(X[:,1]-ncy)/ny,0*X[:,0]],1); o/=np.linalg.norm(o,axis=1,keepdims=True); up=np.array([0,0,1.0]); st,fa,fl=cc['stand'],cc['fall'],cc['flare']
    tot=st+0.9+fa; rows=int(round(tot/D['L'])); CV=[];ends=np.minimum(arc,arc[-1]-arc); pt=np.exp(-(ends/4.0)**2)
    front=np.clip(-(X[:,1]-ncy)/ny,0,1)                                         # stand is lower at the front
    for r in range(1,rows+1):
        v=r/rows*tot; s_=st*(1-0.35*front)
        a=np.minimum(v,s_); t=np.clip((v-s_)/0.9,0,1); dn=np.maximum(v-s_-0.9,0)
        oo=0.10*a+0.95*t*t*(3-2*t)+dn*fl; zz=a+0.42*np.sin(t*np.pi)-dn*(1-fl*fl)**0.5
        pull=pt*cc['point']*(dn/max(fa,1e-6)); tg=np.gradient(X,axis=0); tg/=np.linalg.norm(tg,axis=1,keepdims=True); sg=np.where(arc<arc[-1]/2,1,-1)
        CV.append(X+o*oo[:,None]+up*zz[:,None]+tg*(sg*pull*0.55)[:,None]-up*(pull*0.35)[:,None])
    C0=[]
    for r in range(1,rows+1):
        v=r/rows*tot; s_=st*(1-0.35*front); a=np.minimum(v,s_); dn=np.maximum(v-s_,0); C0.append(X+o*(0.10*a+dn*0.80)[:,None]+up*(a+dn*0.55)[:,None])
    C0=np.vstack(C0); CV=np.vstack(CV); idx=np.vstack([line]+[nb+np.arange(m)+r*m for r in range(rows)]); CF=[]
    for r in range(rows):
        for i in range(m-1):
            a,b_,c_,d_=idx[r,i],idx[r,i+1],idx[r+1,i+1],idx[r+1,i]
            CF+= [(a,c_,b_),(a,d_,c_)] if (r+i)%2 else [(a,d_,b_),(d_,c_,b_)]
    P2=np.vstack([P,CV]); F3=np.vstack([FF,np.array(CF)]); part=np.r_[np.zeros(nb),np.ones(len(CV))]
    row=np.r_[np.zeros(nb),np.repeat(np.arange(1,rows+1),m)]
    # buttons: outer layer to the layer beneath, down the centre front
    from scipy.spatial import cKDTree
    fz=(P[:,1]<0)&(np.abs(P[:,0])<D['ov']+0.3); sd2=np.sign((P-0)[:,0]); own_=np.r_[np.ones(n),-np.ones(n)]; top_id=lap
    lay=np.zeros(nb); Pm=np.vstack([V,M]); tr=cKDTree(np.vstack([V,M])+0); # recover each welded point's half
    lay=np.array([1 if q<n else -1 for q in cKDTree(np.vstack([V,M])+N*(0.42*lap*side*w)[:,None]).query(P)[1]]); lk=[];btn=[]
    zs=np.linspace(X[:,2].min()-2.2,D['hem']+(24 if who=='PAPA' else 14),5 if who=='PAPA' else 5)
    for zb in zs:
        up_=np.where(fz&(lay==lap))[0]; dn_=np.where(fz&(lay==-lap))[0]; c=np.array([0.0,0,zb]); pick=lambda I:I[np.argsort(np.hypot(P[I,0],P[I,2]-zb))[:4]]
        a_,b_=pick(up_),pick(dn_); btn.append(a_[0]); lk+=[(i,b_[np.argmin(np.linalg.norm(P[b_]-P[i],axis=1))]) for i in a_]
    return dict(V=P2,X0=np.vstack([P,C0]),links=np.array(lk),buttons=np.array(btn),F=F3.astype(np.int64),part=part.astype(int),row=row.astype(int),rows=rows,neck=line,stand=int(round(st/tot*rows)),who=who)
PANTS=dict(PAPA=dict(ease=1.3,knee=8.2,hem=7.5,hz=5.0,top=103,L=1.05),NORA=dict(ease=0.8,knee=6.5,hem=5.5,hz=9.5,top=97,L=0.95))
def pants(who):
    b={'PAPA':K.PAPA,'NORA':K.NORA}[who]; D=PANTS[who]; J=K.JI; T_,Kn,A=[b.rest[J[n+'L']] for n in ('th','sh','ft')]; e=D['ease']; t=b.caps[[i for i,c in enumerate(b.caps) if c[0]==J['thL']][0]][2]
    hp=[c for c in b.caps if c[0]==J['hips']][0]; sp=[c for c in b.caps if c[0]==J['sp1']][0]
    def f(p):
        x,y,z=p; ax=torch.sqrt(x*x+.01); q=(ax,y,z)
        d=S.capsule(p,hp[1],hp[4],hp[2]+e,hp[5]+e); d=S.smin(d,S.capsule(p,sp[1],sp[4],sp[2]+e,sp[5]+e),6.0)
        l=S.smin(S.capsule(q,T_,Kn,t+e+0.4,D['knee']),S.capsule(q,Kn,A+np.array([0,0,-4]),D['knee'],D['hem']),3.0); d=S.smin(d,l,3.0)
        return S.smax(d,1.0-ax-torch.clamp((z-(T_[2]-9))*2.0,min=0),1.2)
    h=0.8; V,Q=S.mesh_ax(f,[np.arange(-27,28,h),np.arange(-22,24,h),np.arange(D['hz']-3,D['top']+3,h)],relax=2); F=tri(Q)
    V,F=clip(V,F,lambda P:D['hz']-P[:,2]); V,F=clip(V,F,lambda P:P[:,2]-D['top']); V,F=remesh(V,F,D['L']); waist=np.where(V[:,2]>D['top']-7)[0]; return dict(V=V,F=F.astype(np.int64),waist=waist)
if __name__=='__main__':
    import sys,time,view as Vw,cast
    who=sys.argv[1]; t=time.time(); g=coat(who); np.savez(f'work/{who}_coat.npz',**{k:v for k,v in g.items() if k!='who'}); V,F=g['V'],g['F']; p=pants(who); np.savez(f'work/{who}_pants.npz',**p)
    print(who,'coat',len(V),'pants',len(p['V']),'loops',[len(l) for l in loops(boundary(F))],[len(l) for l in loops(boundary(p['F']))],round(time.time()-t,1),'s')
