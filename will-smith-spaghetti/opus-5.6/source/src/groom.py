# Skin colour map and groom, generated on the rest head.  Hair is stored in root-triangle frames so it rides on the skin.
import sys, json, time, numpy as np
sys.path.insert(0,'src'); from face import Face, EYE, ER; from labels import P; import raster, head as H
from scipy.spatial import cKDTree; from scipy.interpolate import CubicSpline
rng=np.random.default_rng(11); X={k:np.array(v) for k,v in json.load(open('work/face3d.json'))['X'].items()}
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def srgb(r,g,b): c=np.array([r,g,b])/255.; return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
def noise3(p,scale,seed=0,oct=4):
    # value noise, smooth
    r=np.random.default_rng(seed); out=0; amp=1; tot=0
    T=r.random((32,32,32)).astype(np.float32)
    for o in range(oct):
        q=p/scale*2**o+17.3*o; i=np.floor(q).astype(int); f=q-i; f=f*f*(3-2*f); v=0
        for a in(0,1):
            for b in(0,1):
                for c in(0,1): v=v+T[(i[:,0]+a)&31,(i[:,1]+b)&31,(i[:,2]+c)&31]*(f[:,0] if a else 1-f[:,0])*(f[:,1] if b else 1-f[:,1])*(f[:,2] if c else 1-f[:,2])
        out=out+amp*v; tot+=amp; amp*=.5
    return out/tot-.5
def pdist(p,poly):
    # signed distance to polygon (negative inside), vectorised
    v=np.array(poly,float); w=np.roll(v,-1,0); d=np.full(len(p),1e18); ins=np.zeros(len(p),bool)
    for a,b in zip(v,w):
        e=b-a; t=np.clip(((p-a)@e)/(e@e+1e-12),0,1); q=p-a-t[:,None]*e; d=np.minimum(d,(q*q).sum(1)); c=((a[1]>p[:,1])!=(b[1]>p[:,1])); ins^=c&(p[:,0]<(b[0]-a[0])*(p[:,1]-a[1])/(b[1]-a[1]+1e-12)+a[0])
    return np.where(ins,-1,1)*np.sqrt(d)
def spl2(p,n=60): p=np.array(p,float); t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p,axis=0),axis=1))]; return CubicSpline(t/t[-1],p)(np.linspace(0,1,n))
# goatee outline in frontal millimetres (his left half), read off the front and three-quarter photos
OUT=spl2([(0,-50.5),(9,-50),(18,-52.5),(26.5,-57),(33,-63.5),(36.8,-72),(38,-82),(36.8,-92),(32.5,-101.5),(25.5,-110),(14,-116.5),(0,-119.5)]); INN=spl2([(27.5,-66),(30.5,-70.5),(31.2,-78),(29.5,-87),(24.5,-94),(15,-97.6),(0,-98.6)])
def lipregion(V):
    top=H.spl(X['l_lip_top'],40); bot=H.spl(X['l_lip_bot'],40); top[-1,0]=bot[-1,0]=0; poly=np.r_[top[:,:2],bot[::-1,:2],[[-2,bot[-1,1]]],[[-2,top[-1,1]]]]; q=np.stack([np.abs(V[:,0]),V[:,1]],1); return np.where(V[:,2]>-4,pdist(q,np.r_[top[:,:2],[[-2,top[-1,1]]],[[-2,bot[-1,1]]],bot[::-1,:2]]),50.)
def masks(V,N):
    ax=np.abs(V[:,0]); q=np.stack([ax,V[:,1]],1); M={}; lipd=lipregion(V); front=ss(-34,-18,V[:,2])*(N[:,2]>-.55)
    M['lip']=(1-ss(-.5,.5,lipd))*ss(-6,2,V[:,2]); line=H.spl((X['l_lip_up_in']+X['l_lip_lo_in'])/2,41); M['lower']=(V[:,1]<np.interp(ax,line[::-1,0],line[::-1,1])+.15).astype(float)
    ring=np.r_[OUT,INN[::-1]]; go=pdist(q,np.r_[OUT,[[-3,-124]],[[-3,-98.6]],INN[::-1]]); mo=pdist(q,np.r_[OUT[:32],INN[:3],H.spl(X['l_lip_top'],40)[:,:2]+[0,1.2],[[-3,-58]],[[-3,-50.5]]]); soul=pdist(q,[(-3,-82.8),(9.5,-82.4),(12,-83.4),(8.8,-89.5),(5.5,-94),(-3,-95)])
    b=np.minimum(np.minimum(go,mo),soul); b=np.maximum(b,1.0-lipd); M['beardd']=np.where((front>0)&(V[:,2]>-34)&(N[:,2]>-.75),b,30.); M['soul']=(1-ss(-1.5,1.5,soul)); M['chin']=(1-ss(-100,-94,V[:,1]))
    return M
def hairline3d(V,Q):
    # measured hairline contours -> points on the sculpt (image-space nearest visible vertex)
    pts=[]
    for ph in('face-front-smiling','face-three-quarter-calm','arms-raised-side'):
        c=raster.camera(ph); p,R=raster.project(c,V); s=np.exp(c[3]); vis=np.where((vN@R[2]>.12)&(V[:,1]>-30)&(np.abs(V[:,0])<78))[0]; kd=cKDTree(p[vis,:2]/s)
        for uv in np.array(P[ph]['curves']['hairline'],float): d,i=kd.query(uv/s,k=12); j=vis[i[np.argmax(p[vis[i],2])]]; pts.append(V[j]) if d[0]<2 else None
    return np.array(pts)
if __name__=='__main__':
    t0=time.time(); F=Face(); V=F.V.astype(float); vN=F.N.astype(float); Q=F.Q; M=masks(V,vN); ax=np.abs(V[:,0]); y,z=V[:,1],V[:,2]
    # ---- hairline as height over azimuth
    hp=hairline3d(V,Q); az=np.degrees(np.arctan2(np.abs(hp[:,0]),hp[:,2]+70)); print('hairline (azimuth, height)',sorted([(round(a),round(b)) for a,b in zip(az,hp[:,1])])[::4])
    A=np.degrees(np.arctan2(ax,z+70)); np.save('work/hairline_pts.npy',np.c_[az,hp[:,1]])
    HL=np.array([(0,78),(12,79.5),(24,80),(34,78),(44,75),(52,69.5),(56.0,62),(57.0,50),(58,38),(60,26),(63.5,16),(69,5),(74,-6),(78,-13),(82,-13),(85,6),(92,16),(104,15),(116,4),(124,-14),(132,-34),(145,-45),(160,-50),(180,-51)],float)
    hl=np.interp(A,HL[:,0],HL[:,1])+1.1*noise3(V,5.,3,2); up=y-hl; ear=(np.abs(V[:,0])>73.5)&(z<-76)&(z>-120)&(y<16)&(y>-54)
    scalp=np.where(ear,0,ss(-.8,1.6,up)); front_len=4.4+4.2*ss(0,20,up); yb=y+3.5*noise3(V,14.,8,2); side_len=np.interp(yb,[-17,2,13,24,35,46,60,80,105],[.30,.42,.60,1.05,2.1,3.9,6.2,8.2,9.6]); nape=np.interp(yb,[-51,-34,-16,2,22,50,80,105],[.35,.7,1.5,2.8,4.4,6.4,8.2,9.6]); kb=ss(100,128,A); fl=ss(66,56.5,A)
    length=(side_len*(1-kb)+nape*kb)*(1-fl)+fl*np.minimum(front_len,np.interp(y,[20,40,58,70],[1.2,3.4,6.0,9.]))
    # ---- skin colour (linear)
    base=srgb(149,97,73); C=np.tile(base,(len(V),1)); mix=lambda m,c: C.__iadd__((np.array(c)-C)*np.clip(m,0,1)[:,None])
    g=lambda c,r: np.exp(-(((ax-c[0])/r[0])**2+((y-c[1])/r[1])**2+((z-c[2])/r[2])**2))
    mix(.55*g((0,58,22),(46,30,40)),srgb(158,103,73)); mix(.6*g((0,-36,30),(17,13,18)),srgb(150,86,62)); mix(.55*g((40,-30,8),(20,16,22)),srgb(150,86,62)); mix(.75*g((33.8,3,4),(17,9.5,14)),srgb(112,68,52)); mix(.60*g((33,-13.5,2),(15,5,12)),srgb(108,66,52)); mix(.5*g((18,-8,8),(6,9,10)),srgb(112,68,51))
    mix(.5*((ax>70)&(z<-76)&(y<18)&(y>-56)).astype(float),srgb(146,80,60)); mix(.45*ss(-104,-128,y),srgb(122,76,57)); mix(.42*ss(48,64,A)*ss(40,-60,y),srgb(130,80,60)); mix(.35*g((27,-45,8),(7,12,14)),srgb(118,70,54))
    bd=1-ss(-2.0,2.6,M['beardd']); mix(.72*bd,srgb(70,46,38)); mix(.88*scalp*ss(.5,3.,length),srgb(52,36,30)); mix(.60*scalp*(1-ss(.5,3.,length)),srgb(98,66,53))
    n1,n2,n3=noise3(V,22.,1),noise3(V,5.5,2),noise3(V,1.7,5,2); C*=np.clip(1+.30*n1+.24*n2+.20*n3,.5,1.6)[:,None]; C[:,0]*=1+.10*n2; 
    lip=M['lip']; low=M['lower']; lipd=lipregion(V); u=np.clip(-lipd/6.,0,1); fx=np.exp(-(ax/21.)**4); lm=(1-ss(-1.6,1.0,lipd))*ss(-6,2,z)
    lowc=srgb(122,74,63)+(srgb(186,110,107)-srgb(122,74,63))*(ss(.10,.95,u)*fx)[:,None]; upc=srgb(98,58,50)+(srgb(142,80,77)-srgb(98,58,50))*(ss(.45,1.,u)*fx)[:,None]; tg=np.where(low[:,None]>.5,lowc,upc)*np.clip(1+.55*noise3(V*[1.,.28,.28],1.5,31,3)+.3*noise3(V,4.,32,2),.55,1.5)[:,None]; C+=(tg-C)*(lm*.94)[:,None]; mix(.42*np.exp(-((lipd-.6)/1.3)**2)*(z>0)*ss(-60,-66,y+0*y),srgb(92,56,46))
    # freckles and small moles
    kd=cKDTree(V); spots=[(51.6,-22.7,3.9,1.0,.75)]
    for _ in range(95): a=rng.random(); sx=rng.choice([-1,1]); px=sx*rng.uniform(17,62); py=rng.uniform(-40,-8) if a<.75 else rng.uniform(-60,60); j=np.argmin((V[:,0]-px)**2+(y-py)**2-np.where(z>-30,1e4,0)); spots.append((*V[j],rng.uniform(.35,.8),rng.uniform(.12,.45)))
    for sx,sy,sz,r,a in spots: i=np.array(kd.query_ball_point((sx,sy,sz),max(r*2.6,1.2)),dtype=int); d=np.linalg.norm(V[i]-[sx,sy,sz],axis=1); m=a*np.exp(-(d/r)**2); C[i]+=(srgb(62,36,30)-C[i])*m[:,None]
    
    box=(ax<27)&(y<-50)&(y>-96)&(z>-60); gi=np.full((120,100),-1e9); ix_=((V[:,0]+30)/.5).astype(int); iy_=((y+98)/.5).astype(int); zz=np.full((120,100),-1e9); b_=np.where(box&(z>-4))[0]; np.maximum.at(zz,(ix_[b_].clip(0,119),iy_[b_].clip(0,99)),z[b_]); zz=__import__('scipy.ndimage',fromlist=['x']).maximum_filter(zz,3)
    front_=zz[ix_.clip(0,119),iy_.clip(0,99)]; inner=box&(z<front_-np.where(lipd<-.4,3.2,10.))&(lip<.5); mix(inner.astype(float)*.95,srgb(128,56,54)); nost=((ax<18)&(ax>3)&(y>-46)&(y<-22)&(vN[:,1]<.2)&(z<28)&(z>4)&((V[:,0]*0+1)>0)); 
    lidm=np.zeros(len(V)); mix(.45*g((26.5,-15.5,2),(16,3.5,14)),srgb(98,60,48));
    for sd in(1,-1):
        l=F.lid[sd]; edge=np.maximum(np.where(l['su']>.93,1,0),np.where(l['sl']>.93,1,0)); lidm[l['m']]=np.maximum(lidm[l['m']],edge)
    mix(.5*lidm*(np.minimum(np.linalg.norm(V-EYE,axis=1),np.linalg.norm(V-EYE*[-1,1,1],axis=1))<ER+1.3),srgb(150,84,76))
    rough=np.full(len(V),.455); rough-=.12*g((0,-34,30),(20,15,20))+.10*g((0,55,25),(40,30,40))+.03*g((42,-26,6),(20,14,22)); rough+=.05*bd; rough=np.where(lip>.5,.36,rough); rough=np.where(inner,.18,rough)
    # ---- roots
    T=np.concatenate([Q[:,[0,1,2]],Q[:,[0,2,3]]]); a,b,c=V[T[:,0]],V[T[:,1]],V[T[:,2]]; ar=np.linalg.norm(np.cross(b-a,c-a),axis=1)/2; cen=(a+b+c)/3
    def frames(Vv,Nn,tri,bc):
        a,b,c=Vv[tri[:,0]],Vv[tri[:,1]],Vv[tri[:,2]]; r=a*bc[:,:1]+b*bc[:,1:2]+c*bc[:,2:]; n=Nn[tri[:,0]]*bc[:,:1]+Nn[tri[:,1]]*bc[:,1:2]+Nn[tri[:,2]]*bc[:,2:]; n/=np.linalg.norm(n,axis=1,keepdims=True); e=b-a; e-=(e*n).sum(1,keepdims=True)*n; e/=np.linalg.norm(e,axis=1,keepdims=True); return r,e,np.cross(n,e),n
    def roots(w,count):
        pr=ar*w; pr/=pr.sum(); t=rng.choice(len(T),count,p=pr); u=rng.random((count,2)); f=u.sum(1)>1; u[f]=1-u[f]; bc=np.c_[1-u.sum(1),u]; return T[t],bc
    G={}
    def store(name,tri,bc,pts,rad,**kw):
        r,e,g_,n=frames(V,vN,tri,bc); d=pts-r[:,None]; G[name+'_tri']=tri.astype(np.int32); G[name+'_bc']=bc.astype(np.float32); G[name+'_loc']=np.stack([(d*e[:,None]).sum(-1),(d*g_[:,None]).sum(-1),(d*n[:,None]).sum(-1)],-1).astype(np.float32); G[name+'_rad']=rad.astype(np.float32)
        for k,v in kw.items(): G[name+'_'+k]=v
    unit=lambda v: v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-9)
    tv=lambda q: q[T].mean(1)
    # scalp: tight coils
    ls=tv(length); sc=tv(scalp); tri,bc=roots(sc*(.16+.84*ss(.5,3.2,ls)),88000); r,e,g_,n=frames(V,vN,tri,bc); L=(length[tri]*bc).sum(1)*rng.uniform(.72,1.12,len(tri)); K=9; t=np.linspace(0,1,K); ph=rng.uniform(0,2*np.pi,len(tri)); turns=rng.uniform(.8,1.7,len(tri))*np.clip(L/6,.15,1.5); R=np.clip(L*.15,.03,1.05)*rng.uniform(.6,1.3,len(tri)); lean=unit(n+.42*rng.normal(size=n.shape)+.16*np.array([0,-1,0]))
    pts=r[:,None]-.4*n[:,None]+lean[:,None]*(L[:,None]*t)[...,None]*.92+(e[:,None]*np.cos(ph[:,None]+2*np.pi*turns[:,None]*t)[...,None]+g_[:,None]*np.sin(ph[:,None]+2*np.pi*turns[:,None]*t)[...,None])*(R[:,None]*np.minimum(t*3,1))[...,None]; store('scalp',tri,bc,pts,np.full(len(tri),.047)*np.clip(L/2.5,.75,1),grey=(rng.random(len(tri))<.035).astype(np.float32))
    # brows
    bt,bb=[H.spl(X['c_brow_'+k],50) for k in('top','bot')]; poly=np.r_[bt[:,:2],bb[::-1,:2]]; dB=np.where(cen[:,2]>-26,pdist(np.stack([np.abs(cen[:,0]),cen[:,1]],1),poly),30); bx=np.clip((np.abs(cen[:,0])-16)/39,0,1); w=(1-ss(-.6,3.0,dB))*np.interp(bx,[0,.06,.18,.7,.9,1],[.12,.5,1.,.95,.6,.3]); tri,bc=roots(w,2000); r,e,g_,n=frames(V,vN,tri,bc); sd=np.sign(r[:,0]); u=np.clip((np.abs(r[:,0])-16)/39,0,1); mid=(np.interp(np.abs(r[:,0]),bt[:,0],bt[:,1])+np.interp(np.abs(r[:,0]),bb[:,0],bb[:,1]))/2; rel=np.clip((r[:,1]-mid)/4.5,-1,1)
    ang=np.interp(u,[0,.12,.35,.65,1],[74,52,24,4,-34])-rel*np.interp(u,[0,.3,1],[4,20,14])+rng.normal(0,15,len(r)); d=np.stack([np.cos(np.radians(ang))*sd,np.sin(np.radians(ang)),np.zeros(len(r))],1); d-= (d*n).sum(1,keepdims=True)*n; d=unit(unit(d)+.26*n); L=rng.uniform(4.2,7.4,len(r))*np.interp(u,[0,.15,.8,1],[.62,.95,1,.8]); K=6; t=np.linspace(0,1,K); down=-sd[:,None]*0+np.stack([.2*sd,-.55*np.ones(len(r)),np.zeros(len(r))],1)*rel[:,None].clip(.0,1); pts=r[:,None]-.3*n[:,None]+d[:,None]*(L[:,None]*t)[...,None]+(down-.20*n)[:,None]*(L[:,None]*t**2*.35)[...,None]; store('brow',tri,bc,pts,rng.uniform(.040,.058,len(r)),grey=(rng.random(len(r))<.05).astype(np.float32))
    # goatee + faint stubble field
    dG=tv(M['beardd']); dens=(1-ss(-2.4,1.6,dG)); w=dens*(1-tv(M['lip'])); tri,bc=roots(w,13500); r,e,g_,n=frames(V,vN,tri,bc); a=np.abs(r[:,0]); sd=np.sign(r[:,0]+1e-6); mou=ss(-72,-62,r[:,1]); d=np.stack([sd*(.15+.75*mou*ss(1,9,a)+.10*(1-mou)),-np.ones(len(r)),.0*a],1)+.50*rng.normal(size=(len(r),3)); d-=(d*n).sum(1,keepdims=True)*n; d=unit(unit(d)+np.interp(r[:,1],[-125,-100,-60],[.62,.75,.42])[:,None]*n); chin=1-ss(-104,-92,r[:,1]); L=rng.uniform(.65,1.15,len(r))*(3.0+2.6*chin+.5*mou)*np.clip(((r[:,1]*0+1)),0,1); K=6; t=np.linspace(0,1,K); cu=rng.normal(size=(len(r),3)); cu-=(cu*d).sum(1,keepdims=True)*d; cu=unit(cu)*rng.uniform(.18,.62,(len(r),1)); ph=rng.uniform(0,6.28,len(r)); pts=r[:,None]-.3*n[:,None]+d[:,None]*(L[:,None]*t)[...,None]+cu[:,None]*(L[:,None]*np.sin(np.pi*t*.9))[...,None]*.55; grey=np.where(rng.random(len(r))<.09+.26*chin+.05*M['soul'][tri[:,0]],1.,0.); store('beard',tri,bc,pts,rng.uniform(.058,.086,len(r)),grey=grey.astype(np.float32))
    cheekb=np.exp(-((M['beardd']-9)/14)**2)*(M['beardd']>0)*(y<-48)*(z>-62)*(y>-132)*(1-M['lip']); w=tv(cheekb)*(dG>1.); tri,bc=roots(w,5200); r,e,g_,n=frames(V,vN,tri,bc); d=unit(np.array([0,-1,.0])+.4*rng.normal(size=(len(r),3))); d=unit(unit(d-(d*n).sum(1,keepdims=True)*n)+.8*n); L=rng.uniform(.25,.75,len(r)); t=np.linspace(0,1,3); pts=r[:,None]-.1*n[:,None]+d[:,None]*(L[:,None]*t)[...,None]; store('stub',tri,bc,pts,np.full(len(r),.036),grey=(rng.random(len(r))<.12).astype(np.float32))
    # lashes: rooted on the lid margins
    for nm,cv,cnt,Lr,up_ in(('lashu','c_lid_up',128,(3.4,4.9),1),('lashl','c_lid_lo',56,(1.5,2.3),-1)):
        tris=[];bcs=[];pp=[]
        for sx in(1,-1):
            l=F.lid[sx]; cvp=H.spl(X[cv],200); s=np.clip(.055+.925*((np.arange(cnt)+.5+rng.uniform(-.45,.45,cnt))/cnt),.05,.98); idx=(s*199).astype(int); q=cvp[idx].copy(); q[:,2]=np.sqrt(np.maximum((ER+1.9)**2-(q[:,0]-EYE[0])**2-(q[:,1]-EYE[1])**2,9))+EYE[2]; q[:,0]*=sx; cand=l['m'][(l['su'] if up_>0 else l['sl'])>.86]; ok=np.linalg.norm(V[cand]-EYE*[sx,1,1],axis=1)>ER+1.0; cand=cand[ok]; _,i=cKDTree(V[cand]).query(q); vi=cand[i]
            inc=np.full(len(V),-1); 
            trv=np.concatenate([Q[:,[0,1,2]],Q[:,[1,2,3]],Q[:,[2,3,0]],Q[:,[3,0,1]]]); inc[trv[:,0]]=np.arange(len(trv)); tr=trv[inc[vi]]; b0=np.tile([1.,0,0],(cnt,1)); r=V[vi]; out=unit(r-EYE*[sx,1,1]); side=np.stack([sx*(np.abs(r[:,0])-31)/20,np.zeros(cnt),np.zeros(cnt)],1); L=rng.uniform(*Lr,cnt)*np.interp(s,[0,.3,.75,1],[.55,.85,1.05,.8]); t=np.linspace(0,1,8); d0=unit(out*1.0+side*.75+np.array([0,-.62*up_,.35])+.10*rng.normal(size=(cnt,3))); pp.append(r[:,None]+d0[:,None]*(L[:,None]*t)[...,None]*.86+np.array([0,1.*up_,.0])*(L[:,None]*t**2*(.50 if up_>0 else .30))[...,None]); tris.append(tr); bcs.append(b0)
        store(nm,np.concatenate(tris),np.concatenate(bcs),np.concatenate(pp),np.full(2*cnt,.092 if up_>0 else .052),grey=np.zeros(2*cnt,np.float32))
    np.savez('work/groom.npz',C=C.astype(np.float32),rough=rough.astype(np.float32),lip=lip.astype(np.float32),scalp=scalp.astype(np.float32),beard=bd.astype(np.float32),inner=inner,**G); print('hair',{k[:-4]:len(v) for k,v in G.items() if k.endswith('_tri')},'%.1f s'%(time.time()-t0))
