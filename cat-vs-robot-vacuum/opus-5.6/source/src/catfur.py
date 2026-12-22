"""Grooms the cat: roots, combing, clumps, tabby pattern, and a second bristling shape per hair. Rest pose. Exports metres."""
import numpy as np, time, sys
from numba import njit, prange
from scipy.spatial import cKDTree
from catskel import *
import catparts as cp
K=6; CM=0.01
@njit(cache=True)
def _h(i,j,k,s): 
    n=(i*374761393+j*668265263+k*1274126177+s*974711)&0xffffffff; n=((n^(n>>13))*1274126177)&0xffffffff; return ((n^(n>>16))&0xffff)/32767.5-1.0
@njit(parallel=True,cache=True)
def noise(P,f,seed):
    o=np.empty(len(P))
    for v in prange(len(P)):
        x,y,z=P[v,0]*f,P[v,1]*f,P[v,2]*f; i,j,k=int(np.floor(x)),int(np.floor(y)),int(np.floor(z)); u,w,t=x-i,y-j,z-k; u=u*u*(3-2*u); w=w*w*(3-2*w); t=t*t*(3-2*t); r=0.0
        for a in (0,1):
            for b in (0,1):
                for c in (0,1): r+=(u if a else 1-u)*(w if b else 1-w)*(t if c else 1-t)*_h(i+a,j+b,k+c,seed)
        o[v]=r
    return o
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def nz(v): return v/(np.linalg.norm(v,axis=-1,keepdims=True)+1e-12)
def polyd(q,pts,sc=(1,1,1)):
    sc=np.array(sc,float); q=q*sc; pts=[np.array(p,float)*sc for p in pts]; d=np.full(len(q),1e9); 
    for a,b in zip(np.array(pts[:-1],float),np.array(pts[1:],float)): u=np.clip(((q-a)@(b-a))/((b-a)@(b-a)),0,1); d=np.minimum(d,np.linalg.norm(q-a-u[:,None]*(b-a),axis=1))
    return d
def surface():
    """skin + ears + lids as one mesh that carries hair"""
    d=np.load('data/cat_skin.npz'); V=[d['V']]; F=[d['F']]; W=[d['W']]; part=[np.zeros(len(d['V']),int)]; aux=[np.zeros((len(d['V']),3))]; n=len(V[0]); P=cp.build()
    for i,k in enumerate(('earL','earR','lidL','lidR')):
        v,f,b,m,e=P[k]; w=np.zeros((len(v),NB)); w[:,IDX[b]]=1; V.append(v); F.append(f+n); W.append(w); part.append(np.full(len(v),1 if i<2 else 2)); a=np.zeros((len(v),3)); 
        if i<2: a[:,0]=e['inner']; a[:,1:]=e['uv']
        else: a[:,0]=np.tile(np.arange(16),2*57); a[:,1]=np.repeat([0,1],57*16); a[:,2]=np.tile(np.repeat(np.linspace(-1,1,57),16),2)
        aux.append(a); n+=len(v)
    return np.concatenate(V),np.concatenate(F),np.concatenate(W),np.concatenate(part),np.concatenate(aux),d['ishead']
def vnormals(V,F):
    fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]); N=np.zeros_like(V)
    for k in range(3):
        for j in range(3): N[:,j]+=np.bincount(F[:,k],fn[:,j],minlength=len(V))
    return nz(N)
def fields(P,N,W,part,aux):
    """length, density, combing direction, lift at any surface point"""
    n=len(P); w=lambda *a: sum(W[:,IDX[x]] for x in a); lr=lambda a: w(a+'L',a+'R'); sy=np.sign(P[:,1]); up=np.array([0,0,1.])
    q=HEAD0+(P-HEAD0)/HS-HC; head=w('head','jaw'); tail=sum(W[:,IDX[f'tail{i}']] for i in range(NT)); neck=w('neck1','neck2')
    Lg=np.zeros(n); D=np.zeros((n,3)); den=np.zeros(n); lift=np.zeros(n)
    trunk=w('pelvis','spine1','spine2','spine3','spine4'); belly=ss(.2,.85,-N[:,2]); front=ss(.35,.9,N[:,0])
    def add(m,l,d,rho,li): 
        nonlocal Lg,D,den,lift
        d=np.broadcast_to(np.asarray(d,float),(n,3)); Lg+=m*l; D+=m[:,None]*nz(d+0.0); den+=m*rho; lift+=m*li
    dt=np.stack([-np.ones(n)*(1-0.75*front),0.10*N[:,1],-0.30*np.abs(N[:,1])*(1-belly)-1.0*front],1); add(trunk,2.00+0.75*belly+0.95*front,dt,150,.29)
    dn=np.stack([-np.ones(n)*(1-0.8*front),0.15*N[:,1],-0.35*np.abs(N[:,1])-0.9*front-0.3*belly],1); add(neck,2.45+0.55*belly+0.75*front,dn,185,.35)
    add(tail,2.05*np.ones(n),(-1,0,-0.12),200,.36)
    add(lr('scap'),1.95*np.ones(n),(-.62,0,-.78),155,.27); add(lr('hum'),1.75*np.ones(n),(-.55,0,-.83),160,.27); add(lr('rad'),np.interp(P[:,2],[3,11],[.66,1.45]),(-.16,0,-1),220,.25)
    add(lr('fpaw'),.55*np.ones(n),(.15,0,-1),260,.24); add(lr('ftoe'),.42*np.ones(n),(1,0,-.35),300,.26)
    add(lr('fem'),2.10*np.ones(n),(-.50,0,-.86),150,.30); add(lr('tib'),np.interp(P[:,2],[7,12],[1.05,1.9]),(-.80,0,-.60),125,.26); add(lr('mt'),.62*np.ones(n),(.18,0,-1),200,.24); add(lr('htoe'),.45*np.ones(n),(1,0,-.30),280,.26)
    # head: combed away from the nose; short on the face, longer on the cheeks and nape
    nose=np.array([4.55,0,-0.75]); dh=q-nose; dh[:,1]*=1.15; dh=nz(dh)+np.stack([np.zeros(n),0*sy,-0.35*ss(0.5,-1.5,q[:,2])],1)
    r=np.linalg.norm((q-nose)*[1,1,1],axis=1); lh=0.22+0.165*np.clip(r-0.6,0,3.4); lh=np.where(q[:,0]<1.4,lh+0.26*np.clip(1.4-q[:,0],0,4),lh); cheek=np.exp(-(((q-np.array([-0.4,0,-1.7]))*[.55,0,.62])**2).sum(1))*ss(1.7,3.0,np.abs(q[:,1])); lh=lh+1.55*cheek
    chin=ss(-2.0,-2.9,q[:,2]); lh=np.where((q[:,0]<2.4)&(q[:,2]<-1.8),np.minimum(lh+0.45,1.5),lh)
    ed=np.minimum(*[np.linalg.norm(q-cp.EYE*[1,s,1],axis=1) for s in (1,-1)]); near=ss(2.0,1.15,ed); lh=lh*(1-near)+0.24*near
    add(head,lh,dh,np.interp(lh,[.2,.5,1.2],[700,460,235]),np.interp(lh,[.2,.6,1.5],[.22,.26,.36]))
    # ears: short, combed to the tip; a few long pale furnishings at the inner front edge
    e=part==1
    if e.any():
        sL=np.where(P[:,1]>0,1,-1); ax=np.stack([REST_EAR[0]*np.ones(n),REST_EAR[1]*sL,REST_EAR[2]*np.ones(n)],1); inner=aux[:,0]>.5; v=aux[:,2]; u=aux[:,1]; Lg[e]=.36; D[e]=ax[e]; den[e]=360; lift[e]=.20
        base=e&~inner; Lg[base]=np.interp(v[base],[0,.35,1],[1.15,.55,.28])
        i=e&inner; Lg[i]=.40; den[i]=70; lift[i]=.35; tuft=i&(v<.72)&(u<-.15); Lg[tuft]=np.interp(v[tuft],[0,.35,.72],[3.0,2.7,1.3]); den[tuft]=260; lift[tuft]=.58; o_=nz(cp.EAR_OPEN*np.stack([np.ones(n),sL,np.ones(n)],1)); w_=nz(np.cross(ax,o_))*sL[:,None]; D[tuft]=(ax*.85+w_*.75+o_*.25)[tuft]; low=i&(v<.30)&~tuft; Lg[low]=1.3; den[low]=150; lift[low]=.5
        rim=e&(np.abs(u)>.93); den[rim]=420; Lg[rim]=.28
    l=part==2
    if l.any():
        c=np.where(P[:,1:2]>0,cp.eyecenter(1)[0],cp.eyecenter(-1)[0]); u=np.where(aux[:,1:2]<.5,1.,-1.)*np.array([0,0,1.0]); Lg[l]=.17; D[l]=(u+nz(P-c)*0-np.array([.25,0,0]))[l]; den[l]=430; lift[l]=.25; den[l&(aux[:,0]<3.0)]=0; den[l&(aux[:,0]>11)]=0
    # bald places
    den[(part==0)&(q[:,0]>3.75)&(np.abs(q[:,1])<np.interp(q[:,2],[-1.36,-1.2,-.80,-.52,-.47],[0,.14,.50,.44,0]))]=0
    den[(part==0)&(ed<cp.ER+0.085)]=0
    a=np.arctan2(q[:,2]-TMJ[2],q[:,0]-TMJ[0]); rr=np.hypot(q[:,2]-TMJ[2],q[:,0]-TMJ[0]); up_=LIP_SLOPE; lo_=LIP_SLOPE-JAW_OPEN; inside=(part==0)&(head>.5)&(rr>2.6)&(a<up_+.012)&(a>lo_-.012); den[inside]=0
    den[(part==0)&(P[:,2]<.75)&(N[:,2]<-.35)]=0
    D=D+1e-6; t=D-N*(D*N).sum(1)[:,None]; bad=np.linalg.norm(t,axis=1)<.12; t[bad]=np.cross(N[bad],[0,1.,0]); return Lg,np.maximum(den,0),nz(t),lift
REST_EAR=nz(TAILS[IDX['earL']]-HEADS[IDX['earL']])
WHITE=np.array([.90,.86,.80]); CREAM=np.array([.76,.50,.265]); GING=np.array([.545,.225,.058]); RUST=np.array([.285,.078,.014])
def pattern(P,N,W,part,aux):
    n=len(P); w=lambda *a: sum(W[:,IDX[x]] for x in a); lr=lambda a: w(a+'L',a+'R'); q=HEAD0+(P-HEAD0)/HS-HC; head=w('head','jaw'); neck=w('neck1','neck2'); tail=sum(W[:,IDX[f'tail{i}']] for i in range(NT)); ay=np.abs(P[:,1]); aq=q.copy(); aq[:,1]=np.abs(aq[:,1])
    n1=noise(P,.22,1); n2=noise(P,.55,2); n3=noise(P,1.5,3); n4=noise(P*[1,1,.35],.45,4); stripe=lambda ph,duty,soft=.16: ss(duty-soft,duty+soft,.5+.5*np.sin(2*np.pi*ph))
    S=np.zeros(n)
    trunk=w('pelvis','spine1','spine2','spine3','spine4')+neck+lr('scap')
    ph=(P[:,0]+0.20*(P[:,2]-20)+1.9*n1+0.5*n2)/2.75; mack=stripe(ph,.60)*ss(-.75,.05,n4+.45)*ss(12.0,16.5,P[:,2]); dors=np.maximum(ss(1.0,.45,ay+.2*n2),.75*ss(.55,.2,np.abs(ay-1.75+.25*n1)))*ss(.35,.75,N[:,2]); S+=trunk*np.maximum(mack,dors*(P[:,0]<27))
    S+=lr('fem')*stripe((0.80*P[:,2]-0.62*P[:,0]+1.5*n1+.4*n2)/2.7,.56)*ss(-.8,.1,n4+.5)*ss(-.35,.45,np.sign(P[:,1])*N[:,1]+.4)
    out=ss(-.55,.35,np.sign(P[:,1])*N[:,1]+.35)
    S+=(lr('hum')+lr('rad'))*stripe((P[:,2]+.35*P[:,0]+1.0*n1)/2.25,.55)*out; S+=lr('tib')*stripe((P[:,2]*.9+.5*P[:,0]+1.0*n1)/2.2,.55)*out
    ta=-P[:,0]-3.6; S+=tail*np.maximum(stripe((ta+.5*n1)/3.15,.52),ss(26.5,28.5,ta))*np.where(ta<2,.6,1)
    lines=[(((2.75,.30,2.05),(1.6,.42,3.05),(0,.55,3.75),(-2,.62,3.7),(-4,.7,2.6)),.17),(((2.70,1.15,2.0),(1.7,1.02,2.95),(0.2,1.18,3.62),(-1.8,1.30,3.45),(-3.8,1.4,2.4)),.17),(((2.55,2.35,1.75),(1.5,2.05,2.6),(.3,1.95,3.1)),.17),
      (((2.05,3.0,.75),(1.0,3.35,.35),(-.5,3.65,-.2),(-2.2,3.7,-1.0),(-3.6,3.6,-1.6)),.21),(((2.55,2.55,-.95),(1.4,3.1,-1.15),(0,3.6,-1.7),(-1.5,3.8,-2.6)),.20),(((1.5,2.9,-1.9),(.3,3.3,-2.4),(-1,3.5,-3.2)),.17)]
    hs_=np.zeros(n)
    for li_,(pts,wd) in enumerate(lines): hs_=np.maximum(hs_,ss(1.35,.65,polyd(aq,pts,(1,1,.22) if li_<3 else (1,.22,1))/(wd*(1+.30*n3)))*(ss(.15,.5,N[:,2]) if li_<3 else 1))
    S+=head*(part==0)*np.clip(hs_*1.15,0,1); S=np.clip(S,0,1)
    base=GING*(1+.10*n1[:,None]+.07*n2[:,None]); light=np.clip(.55*ss(17,12.5,P[:,2])*trunk+.35*ss(.1,-.7,N[:,2])*trunk+.45*tail*(1-S)*.6,0,1); base=base*(1-light[:,None])+CREAM*light[:,None]
    ed=np.minimum(*[np.linalg.norm(q-cp.EYE*[1,s,1],axis=1) for s in (1,-1)]); halo=head*ss(1.95,1.35,ed)*.75; base=base*(1-halo[:,None])+CREAM*halo[:,None]
    C=base*(1-S[:,None])+RUST*S[:,None]
    # white: muzzle, blaze, chin, throat, bib, belly, socks
    nn=.30*n2+.22*n3; hw=np.interp(q[:,2],[-1.6,-.4,.6,1.6,2.8,3.4],[1.9,1.02,.50,.34,.20,-.2]); Wm=np.zeros(n)
    face=(q[:,0]>-.5)*ss(.14,-.14,np.abs(q[:,1])-hw+nn*.55)*ss(-.8,.4,q[:,0]-.8+.5*(q[:,2]<0)); muz=ss(.16,-.16,np.linalg.norm((aq-np.array([3.6,.55,-1.75]))*[.85,.92,1.0],axis=1)-1.42+nn*.5); low=ss(.2,-.2,q[:,2]+1.95+.20*(q[:,0]<1.0)*(1.0-q[:,0])+nn*.7); Wm=np.maximum(Wm,head*np.maximum(np.maximum(face,muz),low))
    bib=ss(.25,-.25,ay-np.interp(P[:,2],[11,16,21,26],[2.6,3.3,3.0,2.2])-1.2*(P[:,0]-27.5)/6+nn*1.2)*ss(-.1,.5,N[:,0]*.9-N[:,2]*.75+.05)*ss(20.5,23.5,P[:,0]); Wm=np.maximum(Wm,(trunk+lr('hum')*.8)*bib)
    bel=ss(.3,-.3,P[:,2]-14.6-.05*(P[:,0]-10)+nn*1.1)*ss(.2,.75,-N[:,2]); Wm=np.maximum(Wm,trunk*bel)
    fr=lr('rad')+lr('fpaw')+lr('ftoe'); Wm=np.maximum(Wm,fr*ss(.3,-.3,P[:,2]-6.3+nn*1.3)); hr=lr('tib')+lr('mt')+lr('htoe'); Wm=np.maximum(Wm,hr*ss(.3,-.3,P[:,2]-5.0+nn*1.3)); inn=ss(.15,.6,-np.sign(P[:,1])*N[:,1]); Wm=np.maximum(Wm,(lr('fem')+lr('tib'))*inn*.7)
    C=C*(1-Wm[:,None])+WHITE*Wm[:,None]
    a_=np.arctan2(q[:,2]-TMJ[2],q[:,0]-TMJ[0]); rr_=np.hypot(q[:,2]-TMJ[2],q[:,0]-TMJ[0]); ln=head*(part==0)*(rr_>2.7)*np.exp(-((a_-LIP_SLOPE-.03)*rr_/.13)**2)*.50; ph_=head*(q[:,0]>3.7)*ss(-1.95,-1.75,q[:,2])*ss(-1.10,-1.25,q[:,2])*np.exp(-(q[:,1]/.075)**2)*.8
    td=np.zeros(n)
    for s_ in (1,-1): c_,f_,r_,u_=cp.eyeframe(s_); td=np.maximum(td,polyd(q,[c_-HC+(f_*.72-r_*.80-u_*.10)*cp.ER,c_-HC+(f_*.62-r_*1.12-u_*.42)*cp.ER]))if False else np.maximum(td,ss(.24,.06,polyd(q,[c_-HC+(f_*.70-r_*.86-u_*.10)*cp.ER,c_-HC+(f_*.66-r_*1.10-u_*.46)*cp.ER])))
    dk=np.clip(np.maximum(np.maximum(ln,ph_),td*.75)*(part==0),0,1)[:,None]; C=C*(1-dk)+np.array([.16,.060,.035])*dk
    e=part==1
    if e.any():
        inner=aux[:,0]>.5; v=aux[:,2]; C[e]=(GING*.92)[None]; o=e&~inner; C[o]=GING*(1-.45*ss(.55,.95,v[o])[:,None])+RUST*.45*ss(.55,.95,v[o])[:,None]; C[e&inner]=np.array([.92,.84,.72]); 
    l=part==2
    if l.any(): C[l]=CREAM*.9
    return np.clip(C,0,1),Wm
def groom(scale=1.0,seed=3,verbose=True):
    t0=time.time(); rg=np.random.default_rng(seed); V,F,W,part,aux,ih=surface(); N=vnormals(V,F); Lg,den,T,lift=fields(V,N,W,part,aux)
    A=.5*np.linalg.norm(np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]]),axis=1); fd=den[F].mean(1)*(den[F].min(1)>0); m=A*fd*1.45*scale; cnt=rg.poisson(m); fi=np.repeat(np.arange(len(F)),cnt); n=len(fi)
    r1=np.sqrt(rg.random(n)); r2=rg.random(n); B=np.stack([1-r1,r1*(1-r2),r1*r2],1); I=lambda X:(X[F[fi]]*(B[...,None] if X.ndim>1 else B)).sum(1); P=I(V); Nn=nz(I(N)); Wi=np.zeros((n,NB)); 
    for k in range(3): Wi+=W[F[fi,k]]*B[:,k:k+1]
    pt=part[F[fi,0]]; ax=I(aux); ax[:,0]=aux[F[fi,0],0] if True else 0
    Lh,_,Th,Li=fields(P,Nn,Wi,pt,np.where((pt==2)[:,None],np.maximum(ax,3.01),ax)); C,Wm=pattern(P,Nn,Wi,pt,ax)
    ang=rg.normal(0,.20,n); Th=nz(Th*np.cos(ang)[:,None]+np.cross(Nn,Th)*np.sin(ang)[:,None]); Lh=Lh*rg.uniform(.72,1.10,n); g=rg.random(n)<.05; Lh[g]*=1.22; Li=Li*rg.uniform(.70,1.35,n)
    s=np.linspace(0,1,K)[None,:,None]; L3=Lh[:,None,None]; h=Li[:,None,None]
    X=P[:,None]+Nn[:,None]*(L3*h*(1.55*s-0.95*s**2))+Th[:,None]*(L3*(.35*s+.62*s**1.8)*np.sqrt(np.maximum(.1,1-h*h)))
    dz=np.zeros((n,K,3)); dz[:,:,2]=-(L3*.10*s**2)[:,:,0]*np.clip(Lh-1.0,0,1)[:,None]; X=X+dz
    # clumps
    for every,rad_,lo_,hi_ in ((26,.60,.18,.80),(150,1.3,.05,.34)):
        nc=max(1,n//every); ci=rg.choice(n,nc,replace=False); d,j=cKDTree(P[ci]).query(P); c=ci[j]; ok=(d<rad_)&(pt==pt[c])&((Nn*Nn[c]).sum(1)>.5); k=np.where(ok,rg.uniform(lo_,hi_,n)*np.clip(Lh/.75,.26,1)*rg.uniform(.45,1,nc)[j],0)[:,None,None]; X=X+(X[c]-X)*(k*s**1.6)
    # bristling shape: hairs stand up and look longer
    pf=1.0+0.55*np.clip(Lh/1.2,0,1); hp=np.clip(.80+rg.normal(0,.07,n),.55,.97)[:,None,None]; Lp=(Lh*pf)[:,None,None]; Xp=P[:,None]+Nn[:,None]*(Lp*hp*(1.12*s-.12*s**2))+Th[:,None]*(Lp*(.10*s+.50*s**1.7)*np.sqrt(1-hp*hp))
    rad=np.interp(Lh,[.15,.5,1.5],[.0034,.0044,.0056]); R=rad[:,None]*(1-.82*np.linspace(0,1,K)**1.6)[None]; clC=noise(P,2.3,9); C=np.clip(C*(np.exp(rg.normal(0,.20,n))*(1+.10*clC))[:,None],0,1); pale=(rg.random(n)<.06)&(pt==0); C[pale]=C[pale]*.45+CREAM*.55
    # one tiny private UV triangle per face, only used to pin each root to its face
    nf=len(F); gn=int(np.ceil(np.sqrt(nf/2))); cell=np.arange(nf)//2; up_=np.arange(nf)%2; gx,gy=cell%gn,cell//gn; e=.12; tri=np.array([[[e,e],[1-2*e,e],[e,1-2*e]],[[1-e,1-e],[2*e,1-e],[1-e,2*e]]]); UV=(np.stack([gx,gy],1)[:,None]+tri[up_])/gn; ruv=(UV[fi]*B[...,None]).sum(1)
    skinC,_=pattern(V,N,W,part,aux); skinC=skinC*.62+np.array([.55,.30,.22])*.38
    li=(part==2)&(aux[:,0]<3); skinC[li]=[.055,.028,.02]; eI=(part==1)&(aux[:,0]>.5); skinC[eI]=[.74,.36,.29]
    # mouth lining
    q=HEAD0+(V-HEAD0)/HS-HC; a=np.arctan2(q[:,2]-TMJ[2],q[:,0]-TMJ[0]); rr=np.hypot(q[:,2]-TMJ[2],q[:,0]-TMJ[0]); ins=(part==0)&(rr>2.4)&(a<LIP_SLOPE+.02)&(a>LIP_SLOPE-JAW_OPEN-.02)&(q[:,0]>0.5); dp=np.zeros(len(V)); dp[ins]=cKDTree(V[(part==0)&~ins&(V[:,0]>30)]).query(V[ins])[0]; k_=ss(.10,.55,dp)[:,None]; skinC[ins]=(np.array([.075,.028,.024])*(1-k_)+np.array([.50,.12,.11])*k_)[ins]
    np.savez('data/cat_fur.npz',V=(V*CM).astype(np.float32),F=F.astype(np.int32),UV=UV.astype(np.float32),skinC=skinC.astype(np.float32),X=(X*CM).astype(np.float32),Xp=(Xp*CM).astype(np.float32),R=(R*CM).astype(np.float32),C=C.astype(np.float32),ptail=np.clip(sum(Wi[:,IDX[f'tail{i}']] for i in range(NT)),0,1).astype(np.float32),pbody=((1-np.clip(sum(Wi[:,IDX[f'tail{i}']] for i in range(NT)),0,1))*(1-.74*Wi[:,IDX['head']]-.8*Wi[:,IDX['jaw']])*np.clip((P[:,2]-5)/8,.12,1)*(pt==0)).astype(np.float32),tick=((1-Wm)*rg.uniform(.15,1,n)**1.5*(pt!=2)).astype(np.float32),ruv=ruv.astype(np.float32),fi=fi.astype(np.int32))
    np.savez('data/cat_surface.npz',V=V,F=F,W=W,part=part,aux=aux,ih=ih)
    if verbose: print('hairs',n,'verts',len(V),'faces',nf,round(time.time()-t0,1),'s')
if __name__=='__main__': groom(float(sys.argv[1]) if len(sys.argv)>1 else 1.0)
