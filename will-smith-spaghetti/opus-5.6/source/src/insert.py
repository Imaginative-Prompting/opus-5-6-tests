# Macro of the sweater: real yarn loops with fuzz, and one drop of sauce soaking in.
import numpy as np, math; import bpy; from bl import *; import setdress as sd, choreo as ch
W,HH=4.6,3.35; O={}
def loops(nx=46,ny=52,seg=30):
    # stockinette: each row is a continuous yarn, looping through the row below
    r=np.random.default_rng(5); C=[]; t=np.linspace(0,nx*2*np.pi,nx*seg)
    for j in range(ny):
        ph=r.normal(0,.05); x=W*(t/(2*np.pi)-nx/2)+W*.245*np.sin(2*t); y=HH*(j-ny/2)+HH*.86*np.cos(t)*-1; z=1.05*np.cos(2*t)*1.0-.35*np.cos(t); wx=.22*np.sin(x*.05+j*.4)+.13*np.sin(x*.21+j*1.7); wy=.20*np.sin(x*.043+j*.23)+.12*np.sin(x*.17+j*.9); C.append(np.stack([x+wx+ph,y+wy,z+.10*np.sin(t*.37+j)],1))
    return np.array(C)*[1.,1.,-1.]
def build():
    C=loops(); O['C']=C; n,k=C.shape[:2]; parts=[]; T=np.gradient(C,axis=1); T/=np.linalg.norm(T,axis=2,keepdims=True); up=np.array([0,0,1.]); U=np.cross(T,up); U/=np.linalg.norm(U,axis=2,keepdims=True)+1e-9; N=np.cross(U,T); s=np.arange(k)*.33
    # three plied strands per yarn
    for p in range(3): a=s*.62+p*2.094; c=C+.46*(U*np.cos(a)[None,:,None]+N*np.sin(a)[None,:,None]); parts.append(c)
    P=np.concatenate(parts); m=8; th=np.arange(m)*2*np.pi/m; T=np.gradient(P,axis=1); T/=np.linalg.norm(T,axis=2,keepdims=True)+1e-9; U=np.cross(T,up); U/=np.linalg.norm(U,axis=2,keepdims=True)+1e-9; N=np.cross(U,T); V=(P[:,:,None]+.56*(U[:,:,None]*np.cos(th)[None,None,:,None]+N[:,:,None]*np.sin(th)[None,None,:,None])); nn,kk=P.shape[:2]; b=(np.arange(nn)*kk*m)[:,None,None]; i=np.arange(kk-1)[None,:,None]; j=np.arange(m)[None,None]; Q=np.stack([b+i*m+j,b+i*m+(j+1)%m,b+(i+1)*m+(j+1)%m,b+(i+1)*m+j],-1).reshape(-1,4)
    V=V.reshape(-1,3); bend=lambda V: np.stack([V[:,0],V[:,1],V[:,2]-V[:,0]**2*.0016-V[:,1]**2*.0009],1); V=bend(V)
    def yarn(n):
        o=n('ShaderNodeTexCoord',None,'Object'); s=n('ShaderNodeSeparateXYZ',{0:o},None); x,z=s.outputs[0],s.outputs[2]; v=n.noise(o,3.2,4.,.6); f=n.noise(o,26.,4.,.7); w=n.noise(o,1.1,3.); g=n('ShaderNodeValue',None); g.node.name='G'; r=n.m('SQRT',n.add(n.m('POWER',n.mul(n.add(x,-.10),1.),2.),n.m('POWER',n.mul(n.add(z,.05),.92),2.))); d=n.add(r,n.mul(n.add(v,-.5),.62)); d=n.add(d,n.mul(n.add(f,-.5),.10)); core=n.rng(d,n.mul(g,.50),n.mul(g,.36),0.,1.); halo=n.rng(d,n.mul(g,.86),n.mul(g,.45),0.,1.); c=n.mix(n.rng(f,.3,.75),(.60,.525,.41),(.80,.735,.61)); c=n.mix(n.mul(halo,.60),c,(.82,.42,.17)); c=n.mix(core,c,n.mix(f,(.40,.040,.009),(.58,.095,.018))); n.out(pbsdf(n,color=c,rough=n.add(.86,n.mul(core,-.52)),sss=.5,sssr=(1.,.7,.45),ssss=.10,sheen=n.add(.5,n.mul(core,-.5)),coat=n.mul(core,.75),coatr=.12,normal=n.bump(f,.03,.6)))
    ym=mat('yarn',yarn); O['ym']=ym; mesh('yarns',V,Q,ym)
    # loose fibres
    r=np.random.default_rng(8); M=26000; a=r.integers(nn,size=M); q=r.integers(3,kk-3,size=M); an=r.uniform(-.3,3.4,M); base=P[a,q]+.5*(U[a,q]*np.cos(an)[:,None]+N[a,q]*np.sin(an)[:,None]); d=(U[a,q]*np.cos(an)[:,None]+N[a,q]*np.sin(an)[:,None])+.9*T[a,q]*r.normal(size=(M,1))+.35*r.normal(size=(M,3)); d/=np.linalg.norm(d,axis=1,keepdims=True); L=r.uniform(.8,4.2,M)*r.uniform(.5,1.2,M); tt=np.linspace(0,1,7); cu=r.normal(size=(M,3)); X=base[:,None]+d[:,None]*(L[:,None]*tt)[...,None]+cu[:,None]*(L[:,None]*tt**2*.35)[...,None]; X=bend(X.reshape(-1,3)).reshape(M,7,3); curves('fuzz',X,np.full((M,7),.021)*np.linspace(1,.4,7),ym)
    # the sauce itself: a wet splat that drapes over the stitches, thick in the middle, with pulp in it
    def bead(n):
        o=n('ShaderNodeTexCoord',None,'Object'); v=n.noise(o,7.,5.,.62); w=n.noise(o,34.,4.,.7); x=n.noise(o,90.,3.,.6); nb=n.bump(n.add(n.add(v,n.mul(w,.5)),n.mul(x,.16)),.030,.62); n.out(pbsdf(n,color=n.ramp(n.add(n.mul(v,.7),n.mul(w,.3)),[(.33,(.32,.020,.005)),(.50,(.48,.052,.010)),(.68,(.64,.130,.022))]),rough=.30,sss=.9,sssr=(1,.30,.10),ssss=.055,coat=.70,coatr=.12,coatn=nb,normal=nb))
    bm=mat('bead',bead); h=.11; gx=np.arange(-13,15,h); gy=np.arange(-14,12,h); NX,NY=len(gx),len(gy); Z=np.full((NX,NY),-4.); ix=np.round((V[:,0]-gx[0])/h).astype(int); iy=np.round((V[:,1]-gy[0])/h).astype(int); ok=(ix>=0)&(ix<NX)&(iy>=0)&(iy<NY); np.maximum.at(Z,(ix[ok],iy[ok]),V[ok,2])
    for _ in range(3): Z=np.maximum.reduce([Z,np.roll(Z,1,0),np.roll(Z,-1,0),np.roll(Z,1,1),np.roll(Z,-1,1)])
    def gs(A,sg):
        k=np.arange(-int(3*sg/h),int(3*sg/h)+1)*h; k=np.exp(-.5*(k/sg)**2); k/=k.sum(); A=np.apply_along_axis(lambda a:np.convolve(np.pad(a,len(k)//2,'edge'),k,'valid'),0,A); return np.apply_along_axis(lambda a:np.convolve(np.pad(a,len(k)//2,'edge'),k,'valid'),1,A)
    Zs,Zb=gs(Z,.32),gs(Z,1.5); X_,Y_=np.meshgrid(gx,gy,indexing='ij'); r=np.random.default_rng(11)
    def lobe(cx,cy,R,sd,sq=1.):
        th=np.arctan2(Y_-cy,(X_-cx)*sq); q=np.hypot((X_-cx)*sq,Y_-cy); w=sum(a*np.sin(k*th+sd*k*1.7) for a,k in((.13,2),(.11,3),(.075,5),(.05,8),(.03,13))); return 1-q/(R*(1+w))
    t=np.maximum.reduce([lobe(.9,.5,5.0,1.,.88),lobe(2.4,-4.2,2.5,2.),lobe(-2.9,2.3,2.3,3.),lobe(9.6,-6.6,.95,4.),lobe(-7.4,-7.0,.70,5.),lobe(8.2,4.6,.55,6.)]); t=gs(t,.22); body=np.clip(t,0,1); thick=1.55*np.clip(body/.62,0,1)**.62
    for _ in range(46): a=r.uniform(0,6.28); q=4.4*np.sqrt(r.random()); cx,cy=.9+q*np.cos(a),.2+q*np.sin(a); s_=r.uniform(.32,.95); thick+=r.uniform(.12,.52)*np.exp(-((X_-cx)**2+((Y_-cy)*r.uniform(.8,1.3))**2)/(2*s_*s_))*np.clip(body/.25,0,1)
    k=np.clip(thick/1.5,0,1); zz=(Zs*(1-k)+Zb*k)-.42+thick; zz=np.where(t>0,zz,Zs-1.1); m_=t>-.03; id_=np.arange(NX*NY).reshape(NX,NY); q=m_[:-1,:-1]&m_[1:,:-1]&m_[1:,1:]&m_[:-1,1:]; F=np.stack([id_[:-1,:-1][q],id_[1:,:-1][q],id_[1:,1:][q],id_[:-1,1:][q]],1); u_=np.unique(F); mp=np.zeros(NX*NY,int); mp[u_]=np.arange(len(u_)); PP=np.stack([X_,Y_,zz],2).reshape(-1,3); mesh('splat',PP[u_],mp[F],bm)
    # specks of chopped herb lying in it
    bz=mat('fleck',lambda n:n.out(pbsdf(n,color=n.mix(n.noise(n('ShaderNodeTexCoord',None,'Object'),30.,3.),(.020,.050,.008),(.065,.125,.022)),rough=.34,sss=.3,sssr=(.5,1,.2),ssss=.03,coat=.6,coatr=.12)))
    for cx,cy,a,b,rot_,sd in((2.3,1.9,.95,.42,.7,1.),(-1.5,-.9,.62,.36,2.2,2.),(1.2,-3.6,.50,.30,1.3,3.)):
        dx,dy=X_-cx,Y_-cy; c_,s_=np.cos(rot_),np.sin(rot_); e=np.hypot((dx*c_+dy*s_)/a,(-dx*s_+dy*c_)/b); th=np.arctan2(dy,dx); mk=e<1+.16*np.sin(3*th+sd)+.10*np.sin(7*th+2*sd); q=mk[:-1,:-1]&mk[1:,:-1]&mk[1:,1:]&mk[:-1,1:]; F=np.stack([id_[:-1,:-1][q],id_[1:,:-1][q],id_[1:,1:][q],id_[:-1,1:][q]],1)
        if len(F): u_=np.unique(F); mp[u_]=np.arange(len(u_)); W_=PP[u_].copy(); W_[:,2]+=.09+.05*np.sin(W_[:,0]*5); mesh('fleck',W_,mp[F],bz)
    area('key',B([-150,240,170]),B([0,0,0]),7,1.25e4,(1,.82,.62)); area('rim',B([210,120,60]),B([0,0,0]),12,3.6e3,(.45,.64,1.)); area('fillm',B([40,-160,260]),B([0,0,0]),26,3.0e3,(1,.88,.74))
def frame(co,i,s):
    u=i/max(s['n']-1,1); g=1.02+.16*(1-math.exp(-i/14.)); O['ym'].node_tree.nodes['G'].outputs[0].default_value=g
    c=np.array([-16+7*u,-19+4*u,152-15*u]); look(co,B(c),B([.8,-.4-.4*u,0])); setlens(co,100,5.6); co.data.dof.focus_distance=float(np.linalg.norm(c-[0,0,1.8]))*S
