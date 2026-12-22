# Scene assembly and per-frame evaluation for every shot (Blender).  env: SHOT, FRAMES "a-b/step" (shot-local), SPP, RES (scale), OUT
import sys, os, math, time, json, numpy as np; sys.path.insert(0,'src'); import bpy; from bl import *; import choreo as ch, forkgeo as fg, setdress as sd, pastamesh as pm, actor as ac, garment_geo as gg
FPS=24.; E=os.environ
def lrp(a,b,u): return np.array(a,float)*(1-u)+np.array(b,float)*u
class Pasta:
    def __init__(s,sim='film'):
        d=np.load(f'work/sim/{sim}.npz'); s.ns,s.npp,s.T0,s.fps=int(d['ns']),int(d['npp']),float(d['T0']),float(d['fps']); N=s.ns*s.npp; s.rec=N*25; s.b=np.memmap(f'work/sim/{sim}.out',np.uint8,'r'); s.n=len(s.b)//s.rec; s.N=N; am=s.am=np.load('work/sauce/amount.npy'); X0=np.load('work/sim/nest.npy')
        s.Tend=s.T0+s.n/s.fps-.045; s.xend=s.raw(s.Tend)[0].astype(float); c=np.frombuffer(s.b[(s.n-1)*s.rec+N*24:s.n*s.rec].tobytes(),np.uint8).reshape(s.ns,s.npp)>0; c=c|c.any(1)[:,None]; h=ch.headpose(s.Tend); s.cend=c; q=(s.xend[c]-ch.PIV-h[3:])@ch.head_rot(s.Tend)+ch.PIV; s.qend=np.clip(q,[-14,-80,-34],[14,-70,0])
        s.t=pm.Tubes(s.ns,s.npp); s.m_p=mat('pasta',s.pmat); s.m_s=mat('sauce',s.smat); z=np.zeros((s.ns*s.t.n*pm.SIDES,3)); s.o=mesh('strands',z,s.t.Q,s.m_p,attrs=dict(am=s.t.attr(am),rnd=s.t.strand,u=s.t.u,ang=s.t.ang)); s.so=None
        top=np.clip((X0[...,1]-ch.TABLE_Y-14)/20,0,1); r=np.hypot(X0[...,0],X0[...,2]-ch.PLATE[2]); s.bits=[]
        for nm,n,size,seed,flat,wh,ro,mm in(('tom',420,(.8,2.3),1,.55,None,.95,mat('tomato',s.tmat)),('basil',90,(1.0,2.6),2,.16,None,.28,mat('basil',s.bmat)),('cheese',620,(.35,1.05),3,.34,np.clip(1-r/50,0,1)**1.2*top+1e-9,1.05,mat('cheese',lambda n:n.out(pbsdf(n,color=(.90,.80,.58),rough=.62,sss=.6,sssr=(1,.8,.5),ssss=.12))))):
            b=pm.Bits(X0,am,n,size,seed,flat,wh,ro); b.bind(s.t,X0.astype(float)); o=mesh(nm,np.zeros((len(b.id),3)),b.F,mm,smooth=nm!='cheese',attrs=dict(rnd=b.id)); s.bits.append((b,o))
    def pmat(s,n):
        a,rn,u,an=n.attr('am'),n.attr('rnd'),n.attr('u'),n.attr('ang'); q=n('ShaderNodeCombineXYZ',{0:n.mul(u,46.),1:n.mul(rn,37.),2:n.mul(n.m('ABSOLUTE',n.add(an,-.5)),3.)}); v=n.noise(q,1.,4.,.6); v2=n.noise(q,4.5,3.,.6); cov=n.rng(n.add(n.add(a,n.mul(n.add(v,-.5),1.25)),n.mul(n.add(v2,-.5),.5)),.13,.62); v3=n.noise(q,17.,4.,.7); pulp=n.rng(v3,.38,.68); dry=n.mix(rn,(.80,.575,.265),(.87,.68,.36)); wet=n.mix(n.add(n.mul(v2,.65),n.mul(pulp,.35)),(.45,.042,.008),(.72,.175,.028)); c=n.mix(n.mul(cov,.93),dry,wet)
        nb=n.bump(n.add(n.add(n.mul(v2,.8),n.mul(cov,.7)),n.mul(n.mul(v3,cov),1.1)),.024,.7); n.out(pbsdf(n,color=c,rough=n.add(.35,n.mul(pulp,.10)),sss=.8,sssr=(1.,.50,.22),ssss=.055,spec=.5,coat=n.add(.45,n.mul(cov,.45)),coatr=n.add(.065,n.mul(pulp,.05)),coatn=n.bump(n.add(n.mul(v2,.8),n.mul(cov,.7)),.018,.35),normal=nb))
    def smat(s,n):
        o=n('ShaderNodeTexCoord',None,'Object'); v=n.noise(o,9.,4.,.6); w=n.noise(o,38.,3.,.6); c=n.ramp(n.add(n.mul(v,.8),n.mul(w,.2)),[(.30,(.31,.022,.006)),(.50,(.48,.058,.010)),(.70,(.64,.145,.025))]); x=n.noise(o,80.,3.,.6); nb=n.bump(n.add(n.add(v,n.mul(w,.55)),n.mul(x,.22)),.042,.62); n.out(pbsdf(n,color=c,rough=.40,sss=.9,sssr=(1.,.32,.10),ssss=.085,spec=.5,coat=.95,coatr=.07,coatn=n.bump(n.add(v,n.mul(w,.35)),.030,.36),normal=nb))
    def tmat(s,n): r=n.attr('rnd'); n.out(pbsdf(n,color=n.mix(r,(.30,.018,.006),(.48,.062,.012)),rough=.30,sss=.9,sssr=(1.,.25,.1),ssss=.16,coat=.8,coatr=.11,normal=n.bump(n.noise(n('ShaderNodeTexCoord',None,'Object'),26.,4.,.65),.03,.8)))
    def bmat(s,n): r=n.attr('rnd'); n.out(pbsdf(n,color=n.mix(r,(.030,.075,.012),(.075,.150,.026)),rough=.3,sss=.4,sssr=(.5,1,.2),ssss=.05,coat=.7,coatr=.1))
    def at(s,T):
        if T>s.Tend:   # swallowed strands ride along inside the closed mouth
            x=s.xend.copy(); x[s.cend]=ch.neck_xf(T)(s.qend,True) if T<19.45 else np.array([0,-420.,-110.])+s.qend*.5; return x,s.n-1
        return s.raw(T)
    def raw(s,T):
        u=np.clip((T-s.T0)*s.fps-1,0,s.n-1.0001); i=int(u); w=u-i; g=lambda i:np.frombuffer(s.b[i*s.rec:i*s.rec+s.N*12].tobytes(),np.float32).reshape(s.ns,s.npp,3); x0=g(i); x1=g(min(i+1,s.n-1)); return x0*(1-w)+x1*w,int(round(u))
    def set(s,T,mb=True):
        x,i=s.at(T); X=s.t.verts(x.astype(float)); vel=None
        if mb: d=1/48.; vel=np.repeat((s.t.centres(s.at(T+d)[0].astype(float))-s.t.centres(s.at(T-d)[0].astype(float)))/(2*d),pm.SIDES,axis=1).reshape(-1,3);   # centre line only: rings must not appear to spin
        lim=lambda w:w*np.minimum(1.,480./np.maximum(np.linalg.norm(w,axis=-1,keepdims=True),1e-6))
        if mb: vel=lim(vel)
        setv(s.o,X,vel)
        for b,o in s.bits: V=b.verts(x.astype(float),s.t); vb=None if vel is None else np.repeat(lim((s.at(T+d)[0]-s.at(T-d)[0])/(2*d))[b.si,b.pi],len(V)//len(b.si),0); setv(o,V,vb)
        f=f'work/sauce/f{i:04d}.npz'
        if s.so is not None: me=s.so.data; bpy.data.objects.remove(s.so); bpy.data.meshes.remove(me); s.so=None
        if os.path.exists(f): q=np.load(f); s.so=mesh('sauceweb',q['V'],q['Q'],s.m_s); setv(s.so,q['V'],q['vel'] if mb else None)
def knit(n,scale=(1.,1.)):
    # stockinette from uv in mm: columns of slanted stitches
    uv=n('ShaderNodeUVMap',None,None,uv_map='UVMap').outputs[0]; s=n('ShaderNodeSeparateXYZ',{0:uv},None); jit=n.mul(n.add(n.noise(uv,.05,3.),-.5),.9); U=n.m('DIVIDE',n.add(s.outputs[0],jit),3.9); V=n.m('DIVIDE',n.add(s.outputs[1],n.mul(jit,.6)),2.9); fu=n.m('FRACT',U); side=n.m('ABSOLUTE',n.add(fu,-.5)); vv=n.add(V,n.mul(side,-1.55)); fv=n.m('FRACT',vv); b1=n.m('SINE',n.mul(fv,math.pi)); b2=n.m('SINE',n.mul(n.m('FRACT',n.mul(fu,2.)),math.pi)); h=n.mul(n.m('POWER',n.m('MAXIMUM',b1,0.001),.55),n.m('POWER',n.m('MAXIMUM',b2,.001),.5)); fuzz=n.noise(n.vscale(uv,(1.,1.,1.)),1.6,4.,.65); return h,fuzz,uv
def knitmat(col=(.72,.645,.52),rib=False,dot=None):
    def f(n):
        if rib: o=n('ShaderNodeTexCoord',None,'Object'); fz=n.noise(o,34.,4.,.65); h=n.noise(o,9.,2.); c=n.mix(n.rng(fz,.3,.7),tuple(np.array(col)*.80),col); nb=n.bump(n.add(n.mul(fz,.018),n.mul(h,.008)),1.,.6)
        else: h,fz,uv=knit(n); kn=n('ShaderNodeValue',None); kn.node.name='KN'; kn.node.outputs[0].default_value=1.; h=n.add(n.mul(h,kn),n.mul(n.add(1.,n.mul(kn,-1.)),.46)); big=n.noise(uv,.035,3.,.5); c=n.mix(n.rng(h,.0,.55),tuple(np.array(col)*.50),col); c=n.mix(n.mul(n.rng(fz,.55,.8),.25),c,tuple(np.minimum(np.array(col)*1.08,1))); c=n.mix(n.mul(n.rng(big,.42,.7),.16),c,tuple(np.array(col)*.80)); nb=n.bump(n.add(n.mul(h,.075),n.mul(fz,.022)),1.,.72)
        if dot is not None and not rib:
            sp=n('ShaderNodeSeparateXYZ',{0:uv},None); g=n('ShaderNodeValue',None); g.node.name='DOT'; z1=n.noise(uv,.17,4.,.6); wob_=n.add(n.mul(n.add(z1,-.5),10.),n.mul(n.add(fz,-.5),2.6))
            def spot(x,y,r,soft): return n.rng(n.add(n.m('SQRT',n.add(n.m('POWER',n.add(sp.outputs[0],-(dot[0]+x)),2.),n.m('POWER',n.mul(n.add(sp.outputs[1],-(dot[1]+y)),.88),2.))),n.mul(wob_,min(r/6.5,1.))),r+soft,r-soft)
            mx=lambda *a:a[0] if len(a)==1 else n.m('MAXIMUM',a[0],mx(*a[1:])); core=mx(spot(.9,.5,5.7,.9),spot(3.2,-5.0,3.5,.8),spot(-3.6,2.6,3.2,.8),spot(10.6,-7.4,1.45,.4),spot(-8.2,-7.8,1.05,.35),spot(9.2,5.4,.85,.3),spot(4.6,-14.,.8,.3)); halo=n.mul(spot(1.,-1.,9.4,2.8),.50); core=n.mul(core,g); halo=n.mul(halo,g); c=n.mix(halo,c,n.mix(1.,c,(.98,.56,.27),'MULTIPLY')); c=n.mix(core,c,n.mix(n.rng(h,.0,.6),(.17,.012,.004),n.mix(z1,(.36,.032,.007),(.54,.085,.015))))
        n.out(pbsdf(n,color=c,rough=.88 if dot is None or rib else n.add(.88,n.mul(core,-.55)),coat=0. if dot is None or rib else n.mul(core,.55),coatr=.16,sheen=.55 if dot is None or rib else n.add(.55,n.mul(core,-.5)),sheenr=.45,sheent=(1,.96,.9),normal=nb,sss=.25,sssr=(1.,.85,.65),ssss=.12))
    return mat('knit'+('r' if rib else ''),f)
def handskin():
    def f(n):
        rest,c,pal,tp=n.attr('rest','Vector'),n.attr('Col','Color'),n.attr('pal'),n.attr('tip'); p1=n.voro(rest,11.,feature='DISTANCE_TO_EDGE'); fine=n.noise(rest,42.,3.,.6); mid=n.noise(rest,6.,3.); h=n.add(n.add(n.mul(n.rng(p1,0.,.12),.0075),n.mul(fine,.006)),n.mul(mid,.022)); w1=n.noise(rest,7.,3.,.6); ln=n.mul(n.attr('kw'),n.rng(n.m('SINE',n.add(n.mul(n.attr('al'),3.55),n.mul(w1,9.))),.15,.95)); h=n.add(h,n.mul(ln,-.016)); nb=n.bump(h,1.,.8); c=n.mix(n.mul(n.rng(mid,.35,.7),.22),c,n.mix(1.,c,(.62,.55,.52),'MULTIPLY')); c=n.mix(n.mul(ln,.55),c,n.mix(1.,c,(.50,.44,.42),'MULTIPLY')); n.out(pbsdf(n,method='RANDOM_WALK_SKIN',color=c,rough=n.add(.45,n.mul(n.add(fine,-.5),.25)),ior=1.42,sss=1.,sssr=(1.,.38,.2),ssss=.12,sssa=.75,coat=.12,coatr=.28,coatn=nb,normal=nb))
    return mat('handskin',f)
class Will:
    def __init__(s):
        s.a=ac.Actor(); H=np.load('work/hand.npz'); s.H={k:H[k] for k in H.files}; sk=handskin(); nm=mat('nail',lambda n:n.out(pbsdf(n,color=(.50,.30,.225),rough=.28,sss=.8,sssr=(1,.5,.35),ssss=.10,coat=.45,coatr=.12))); s.hands={}
        base=ac_srgb(142,88,64); palm=ac_srgb(196,140,112); kn=ac_srgb(98,58,44)
        for sd,kind in((-1,'grip'),(1,'rest')):
            V,N=s.H[kind+'_V'].astype(float),s.H[kind+'_N']; pal,k,tp=s.H[kind+'_pal'],s.H[kind+'_kn'],s.H[kind+'_tip']; C=base*(1-pal[:,None])+palm*pal[:,None]; C=C*(1-.42*k[:,None])+kn*.42*k[:,None]; C=C*(1-.35*tp[:,None])+palm*1.02*.35*tp[:,None]; Q,q=s.H[kind+'_Q'],s.H[kind+'_nQ']; o=mesh('hand'+kind,V,Q if sd<0 else Q[:,::-1],sk,attrs=dict(Col=np.c_[C,np.ones(len(C))],pal=pal,tip=tp,rest=B(V),al=s.H[kind+'_al'],kw=s.H[kind+'_kw'])); u=mesh('nails'+kind,s.H[kind+'_nV'],q if sd<0 else q[:,::-1],nm); s.hands[sd]=(kind,o,u)
        s.kn=1.; s.posed=False; m=np.load('work/garment_meta.npz'); s.gT0=float(m['T0']); s.gm={k:m[k].copy() for k in('V0','reg','J1','J-1')}; s.sk_={}; s.G=np.load('work/garment_s.npy',mmap_mode='r'); jd=s.dots(m); uv0=np.load('work/knit_uv.npy').reshape(-1,2)[np.where(m['Q'].ravel()==jd)[0][0]]; km=s.km=knitmat(dot=(float(uv0[0]),float(uv0[1]))); rm=knitmat(rib=True); s.gar=gg.garment_object(s.G[0],m,km); md=s.gar.modifiers.new('s','SUBSURF'); md.levels=0; md.render_levels=1
        cv,cq=gg.collar_mesh(); s.collar=mesh('collar',cv,cq,rm); uv,uq=gg.cuff_mesh(); s.cv=uv; s.cuffs={d:mesh('cuff',uv,uq,rm) for d in(1,-1)}; bv,bq=gg.chest(); mesh('chest',bv,bq,mat('chest',lambda n:n.out(pbsdf(n,color=(.50,.44,.35),rough=.9,sheen=.3))))
    def dots(s,m):
        V=gg.seat(np.array(s.G[int((20.5-s.gT0)*24)],float)); p=np.array([30,-230,0.]); q=np.where(V[:,2]>-40)[0]; return int(q[np.argmin(np.hypot(V[q,0]-p[0],V[q,1]-p[1]))])
    def early(s,V,T):
        # before the cloth simulation starts the sleeves go along with the arms, so that sleeve and cuff never come apart
        if T>=s.gT0: return V
        V=V.copy(); sm=lambda x:(lambda q:q*q*(3-2*q))(np.clip(x,0,1))
        for sd in(1,-1):
            if sd not in s.sk_:
                I=np.where(s.gm['reg']==sd)[0]; X=s.gm['V0'][I].astype(float); S0,E0,W0=s.gm[f'J{sd}'].astype(float); a=E0-S0; f=W0-E0; tu=(X-S0)@a/(a@a); tf=(X-E0)@f/np.linalg.norm(f); wf=sm((tf+35)/70.); wu=(1-wf)*sm((tu-.05)/.5); s.sk_[sd]=(I,wu[:,None],wf[:,None])
            I,wu,wf=s.sk_[sd]; A=ch.arm(s.gT0,sd); C=ch.arm(T,sd); fr=lambda p,q:np.stack(gg.cuff_frame(p,q,sd),1); v=V[I]
            up=(v-A[0])@(fr(C[0],C[1])@fr(A[0],A[1]).T).T+C[0]; fo=(v-A[1])@(fr(C[1],C[2])@fr(A[1],A[2]).T).T+C[1]; V[I]=v+wu*(up-v)+wf*(fo-v)
        return V
    def body(s,T):
        g=np.clip((T-s.gT0)*24,0,len(s.G)-1.001); i=int(g); w=g-i; o={'gar':s.early(gg.seat(np.array(s.G[i],float)*(1-w)+np.array(s.G[i+1],float)*w),T)}
        for sd,(kind,_,_) in s.hands.items():
            S,El,W,R=ch.arm(T,sd); fa=ch.norm(W-El); mir=np.array([1. if sd<0 else -1.,1,1]); fl=fa@R; ax=np.cross([0,1.,0],fl); an=math.atan2(np.linalg.norm(ax),fl[1]); ax=ch.norm(ax) if np.linalg.norm(ax)>1e-6 else np.array([1.,0,0])
            for k in('_V','_nV'):
                V=s.H[kind+k].astype(float)*mir; w=np.clip((12-V[:,1])/52,0,1); w=w*w*(3-2*w)*an; c,sn=np.cos(w)[:,None],np.sin(w)[:,None]; V=V*c+np.cross(ax,V)*sn+ax*(V@ax)[:,None]*(1-c); o[(sd,k)]=V@R.T+W
            u,v,ww=gg.cuff_frame(El,W,sd); o[(sd,'cuff')]=s.cv@np.stack([u,v,ww],1).T+W
        return o
    def head(s,T,mb=True):
        c=ch.controls(T); gz=ch.gaze(T); X=ch.neck_xf(T); o=s.a.evaluate(c,gz,X); v={}
        if mb:
            d=1/48.; h1,h0=[ch.neck_xf(T+e)(s.a.F.pose(ch.controls(T+e),ch.gaze(T+e))) for e in(d,-d)]; v['head']=(h1-h0)/(2*d)
            for h in s.a.HAIR: tr=s.a.G[h+'_tri']; v[h]=np.repeat(v['head'][tr[:,0]][:,None],o[h].shape[1],1)
        s.a.apply(o,v); s.a.head.data.materials[0].node_tree.nodes['SM'].outputs[0].default_value=float(np.interp(T,[10.9,11.2,12.4,13.3,13.8,15.5,33],[0,.45,.6,.9,1.,.72,.6]))
    def set(s,T,mb=True,lean=False):
        # lean: the head is out of frame (plate macro), so it only has to be there once
        if not(lean and s.posed): s.head(T,mb)
        s.posed=lean; b=s.body(T); b1=s.body(T+1/48.) if mb else None; b0=s.body(T-1/48.) if mb else None; ve=lambda k: None if not mb else (b1[k]-b0[k])*24.
        setv(s.gar,b['gar'],ve('gar'))
        for sd,(kind,h,n) in s.hands.items(): setv(h,b[(sd,'_V')],ve((sd,'_V'))); setv(n,b[(sd,'_nV')],ve((sd,'_nV'))); setv(s.cuffs[sd],b[(sd,'cuff')],ve((sd,'cuff')))
        s.km.node_tree.nodes['KN'].outputs[0].default_value=s.kn; s.km.node_tree.nodes['DOT'].outputs[0].default_value=0. if T<ch.DOT_T else 1.
def ac_srgb(r,g,b): c=np.array([r,g,b])/255.; return np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
class Fork:
    def __init__(s):
        V,Q=fg.mesh(); s.V=V; s.m=sd.used_steel(); s.o=mesh('fork',V,Q,s.m,attrs=dict(rest=V*.1))
    def set(s,T,mb=True):
        f=lambda t:(lambda p,R,_:s.V@R.T+p)(*ch.fork(t)); setv(s.o,f(T),(f(T+1/96.)-f(T-1/96.))*48. if mb else None); s.m.node_tree.nodes['FS'].outputs[0].default_value=float(np.interp(T,[1.0,2.2,33],[0,1,1]))
class Drops:
    # what the last strand throws off: a few drops, one of them bound for the sweater
    def __init__(s,m):
        import choreo as c; r=np.random.default_rng(4); s.v,f=pm.ico(); s.n=9; k=len(s.v); s.o=mesh('spatter',np.zeros((s.n*k,3)),(f[None]+(np.arange(s.n)*k)[:,None,None]).reshape(-1,3),m); lp=c.neck_xf(13.38)(np.array([[0,-72,28.]]),True)[0]; s.p0=lp+r.normal(0,[5,4,2],(s.n,3)); s.t0=13.34+r.uniform(0,.09,s.n); s.vel=np.stack([r.normal(0,190,s.n),r.uniform(20,420,s.n),r.uniform(60,420,s.n)],1); s.r=r.uniform(.55,1.25,s.n); d=c.DOT_T-s.t0[0]; q=np.array([30,-230,44.]); s.vel[0]=(q-s.p0[0]+np.array([0,.5*9810*d*d,0]))/d; s.r[0]=1.9
    def pos(s,T):
        t=T-s.t0; e=.5-.5*np.sign(-t); p=s.p0+s.vel*t[:,None]-np.array([0,.5*9810,0])*(t*t)[:,None]; ok=(t>0)&(t<np.where(np.arange(s.n)==0,13.58-s.t0[0],.32)); v=s.vel-np.array([0,9810.,0])*t[:,None]; return np.where(ok[:,None],p,[0,-900,0]),np.where(ok[:,None],v,0),ok
    def set(s,T,mb=True):
        p,v,ok=s.pos(T); setv(s.o,(p[:,None]+s.v[None]*(s.r*ok+.001)[:,None,None]).reshape(-1,3),np.repeat(v,len(s.v),0) if mb else None)
def steam():
    # soft rising wisps on camera-facing sheets above the plate
    def f(n):
        T=n('ShaderNodeValue',None); T.node.name='T'; tc=n('ShaderNodeTexCoord',None,'UV'); s=n('ShaderNodeSeparateXYZ',{0:tc},None); ob=n('ShaderNodeObjectInfo',None,'Random'); x,y=s.outputs[0],s.outputs[1]; w=n.noise(n('ShaderNodeCombineXYZ',{0:n.mul(x,2.2),1:n.add(n.mul(y,1.6),n.mul(T,-.55)),2:n.add(n.mul(ob,40.),n.mul(T,.10))}),1.,2.,.5); xx=n.add(x,n.mul(n.add(w,-.5),n.mul(y,.85))); p=n('ShaderNodeCombineXYZ',{0:n.mul(xx,5.2),1:n.add(n.mul(y,1.7),n.mul(T,-.85)),2:n.add(n.mul(ob,90.),n.mul(T,.12))}); a=n.noise(p,1.,4.,.55,.9); a=n.m('POWER',n.rng(a,.46,.86),1.5); ex=n.mul(n.rng(n.m('ABSOLUTE',n.add(xx,-.5)),.40,.08),n.mul(n.rng(y,.0,.16),n.rng(y,1.,.35))); a=n.mul(n.mul(a,ex),.34); n.out(n('ShaderNodeMixShader',{0:a,1:n('ShaderNodeBsdfTransparent'),2:n('ShaderNodeEmission',{'Color':(1.,.86,.70),'Strength':.62})}))
    m=mat('steam',f); O=[]
    for k in range(4):
        V=np.array([[-85,0,0],[85,0,0],[85,300,0],[-85,300,0]],float)*[1.+.2*k,1.,1]; o=mesh(f'steam{k}',V,[[0,1,2,3]],m,smooth=False,uv=np.array([[0,0],[1,0],[1,1],[0,1.]])); o.visible_shadow=False; O.append((o,np.array([(-30,22,-8,34)[k],24.,(-20,14,40,-46)[k]])))
    return m,O
def insert_dot(E_):
    pass
def parse(fr,n):
    L=[]
    for p in fr.split(','):
        if '-' in p: a,b=p.split('-'); st=1
        else: L.append(int(p)); continue
        if '/' in b: b,st=b.split('/')
        L+=list(range(int(a),min(int(b)+1,n),int(st)))
    return [i for i in L if i<n]
def main():
    # env JOBS "shot:frames shot:frames" (all interior, or all exterior, or all dot)
    import shots as sh
    jobs=[(j.split(':')[0],j.split(':')[1]) for j in E.get('JOBS',f"{E.get('SHOT','')}:{E.get('FRAMES','0')}").split()]; res=float(E.get('RES','1')); spp=int(E.get('SPP','128')); mb=E.get('MB','1')=='1'; base=E.get('OUT','work/frames'); todo=[]
    for name,fr in jobs:
        s=sh.BY[name]; os.makedirs(f'{base}/{name}',exist_ok=True); todo+=[(name,i) for i in parse(fr,s['n']) if E.get('FORCE','0')=='1' or not os.path.exists(f'{base}/{name}/{i:04d}.png')]
    if not todo: print('nothing to do'); return
    for grp in([q for q in todo if q[0]!='dot'],[q for q in todo if q[0]=='dot']):
        if grp: scene(grp,res,spp,mb,base)
def scene(todo,res,spp,mb,base):
    import shots as sh
    t0=time.time(); clean(); sc=setup(int(1920*res),int(1080*res),spp,float(E.get('NOISE','.02')),exposure=float(E.get('EXP','0'))); world((.10,.15,.27),.055); ext=any(sh.BY[n].get('ext') for n,_ in todo); dot=todo[0][0]=='dot'
    if dot: import insert; insert.build()
    else:
        sd.room(); Lt=sd.lights(); fb=area('foodback',B([150,-215,95]),B([0,-452,325]),6,0.,(1,.86,.70)); W=Will(); P=Pasta(E.get('SIM','film')); F=Fork(); Dr=Drops(P.m_s); st,sto=steam()
        if ext: import window; window.build()
    co=camera(clip=(1.,3000.)); co.data.dof.use_dof=True; co.data.dof.aperture_blades=0; sc.render.use_motion_blur=mb; sc.render.motion_blur_shutter=.5; sc.render.fps=24; print('built %.1f s'%(time.time()-t0),flush=True)
    for name,i in todo:
        s=sh.BY[name]; T=sh.time_at(s,i); t1=time.time(); out=f'{base}/{name}'
        if dot: insert.frame(co,i,s)
        else:
            c,g,ln,fo=sh.cam_at(s,T); look(co,B(c),B(g)); setlens(co,ln,s['f']); co.data.dof.focus_distance=fo*S; px=np.linalg.norm(np.array(c)-ch.neck_xf(T)(np.array([[0,-250,30.]]),True)[0])*36./(ln*1920.); fb.data.energy=4.2e3 if name=='twirl' else 0.; fb.hide_render=name!='twirl'; [setattr(h_,'hide_render',name=='twirl') for h_ in W.a.hair.values()]; W.kn=float(np.clip((.62-px)/.26,.12,1.)); W.set(T,mb,lean=name=='twirl'); P.set(T,mb); F.set(T,mb); Dr.set(T,mb); st.node_tree.nodes['T'].outputs[0].default_value=T+50
            for o,p in sto: q=ch.PLATE+p; d=np.array(c)-q; o.matrix_world=Matrix.Translation(Vector(B(q)))@Matrix.Rotation(math.atan2(d[0],d[2]),4,'Z')
            if ext: window.frame(T,i,s)
        sc.cycles.seed=i*7+3; t2=time.time(); tmp=f'{out}/.{i:04d}.tmp.png'; sc.render.filepath=os.path.abspath(tmp); bpy.ops.render.render(write_still=True); os.replace(tmp,f'{out}/{i:04d}.png'); print('frame %s %04d T %.2f eval %.1f render %.1f'%(name,i,T,t2-t1,time.time()-t2),flush=True)
if __name__=='__main__': main()
