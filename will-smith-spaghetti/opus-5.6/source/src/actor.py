# Will: head mesh, skin, eyes, mouth and hair in Blender, driven each frame by face controls and a head pose.
import sys, numpy as np, math, json
sys.path.insert(0,'src'); import bpy; from bl import *; import face as F_
def vnorm(V,Q):
    a,b,c,d=(V[Q[:,i]] for i in range(4)); n=np.cross(c-a,d-b); N=np.zeros_like(V)
    for k in range(3): N[:,k]=np.bincount(Q.ravel(),np.repeat(n[:,k],4),len(V))
    return N/np.maximum(np.linalg.norm(N,axis=1,keepdims=True),1e-9)
def skin_nodes(n,region=True):
    rest=n.attr('rest','Vector'); col=n.attr('Col','Color'); rough=n.attr('rough'); lip=n.attr('lip') if region else 0.; beard=n.attr('beard') if region else 0.; inner=n.attr('inner') if region else 0.
    # heights in cm: pores, skin lines, soft undulation; lips get vertical lines
    p1=n.voro(rest,13.,feature='SMOOTH_F1'); p2=n.voro(rest,30.,feature='F1'); warp=n('ShaderNodeVectorMath',{0:rest,1:n.vscale(n.noise(rest,3.,2.,.5,o=1),.16)},0,operation='ADD'); cell=n.voro(warp,21.,feature='DISTANCE_TO_EDGE'); fine=n.noise(rest,46.,3.,.6); mid=n.noise(rest,7.5,3.,.55); big=n.noise(rest,2.6,2.,.5)
    pore=n.rng(p1,.02,.36); pp=n.add(n.mul(pore,.0075),n.mul(n.rng(p2,.0,.42),.0042)); h=n.add(n.add(pp,n.mul(n.rng(cell,.0,.16),.0042)),n.add(n.mul(fine,.0050),n.add(n.mul(mid,.020),n.mul(big,.030))))
    if region:
        lipl=n.noise(n.vscale(rest,(17.,2.6,2.)),1.,4.,.6,.9); lh=n.add(n.add(n.mul(n.rng(lipl,.30,.60),.030),n.mul(fine,.004)),n.mul(big,.02)); h=n('ShaderNodeMix',{0:lip,2:h,3:lh},0)
    nb=n.bump(h,1.,1.); cav=n.mul(n.rng(pore,.70,.05),.30)
    if region: cav=n.mul(cav,n.add(1.,n.mul(lip,-1.)))
    c2=n.mix(cav,col,n.mix(1.,col,(.42,.34,.32),'MULTIPLY')); c2=n.mix(n.mul(n.rng(fine,.55,.75),.10),c2,n.mix(1.,c2,(1.5,1.42,1.34),'MULTIPLY')); c2=n('ShaderNodeHueSaturation',{'Hue':.497,'Saturation':.89,'Value':1.03,'Fac':1.,'Color':c2}); rr=n.add(rough,n.mul(n.add(mid,-.5),.22)); rr=n.add(rr,n.mul(n.add(fine,-.5),.24))
    ct=n.add(.24,n.mul(lip,.25)) if region else .16
    if region:
        rr=n.add(rr,n.mul(lip,-.03)); g=n('ShaderNodeValue',None); g.node.name='SM'; sm=n.mul(n.attr('smear'),g); sv=n.noise(rest,16.,4.,.65); c2=n.mix(sm,c2,n.ramp(sv,[(.34,(.26,.016,.005)),(.55,(.42,.045,.010)),(.74,(.58,.115,.020))])); rr=n('ShaderNodeMix',{0:sm,2:rr,3:.17},0); ct=n.add(ct,n.mul(sm,.75)); nb=n.bump(n.add(h,n.mul(sm,n.add(.035,n.mul(sv,.05)))),1.,.85)
    return pbsdf(n,method='RANDOM_WALK_SKIN',color=c2,rough=rr,ior=1.42,normal=nb,sss=1.,sssr=(1.,.38,.20),ssss=.12,sssa=.78,spec=.58,coat=ct,coatr=.25,coatn=nb,coati=1.42)
def hair_mat(name,mel=.96,grey=True,rough=.33,rr=.42):
    def f(n):
        g=n.attr('grey') if grey else 0.; r=n('ShaderNodeHairInfo',None,'Random')
        h=n('ShaderNodeBsdfHairPrincipled',None,None,model='CHIANG',parametrization='MELANIN')
        for k,v in {'Melanin':n('ShaderNodeMix',{0:g,2:mel,3:.10},0),'Melanin Redness':.25,'Roughness':rough,'Radial Roughness':rr,'Random Color':.0,'Random Roughness':.1,'Random':r}.items(): n.set(h,k,v)
        n.out(h.outputs[0])
    return mat(name,f)
def iris_mat():
    def f(n):
        o=n('ShaderNodeTexCoord',None,'Object'); s=n('ShaderNodeSeparateXYZ',{0:o},None); x,y,z=s.outputs; r=n.m('SQRT',n.add(n.mul(x,x),n.mul(y,y))); a=n.m('ARCTAN2',y,x); pol=n('ShaderNodeCombineXYZ',{0:n.mul(a,1.),1:n.mul(r,.9),2:0.})
        fib=n.noise(n.vscale(n('ShaderNodeCombineXYZ',{0:n.m('COSINE',a),1:n.m('SINE',a),2:n.mul(r,.35)}),1.),14.,5.,.7,.5); R=.605
        base=n.ramp(n.m('DIVIDE',r,R),[(0,(.006,.003,.002)),(.42,(.040,.017,.007)),(.62,(.030,.013,.006)),(.90,(.013,.006,.004)),(1.,(.006,.004,.0035))]); ir=n.mix(n.rng(fib,.35,.72),base,n.mix(1.,base,(2.6,2.2,1.8),'MULTIPLY')); pup=n.rng(r,.195,.222); ir=n.mix(pup,(.0015,.0012,.001),ir)
        v=n.noise(o,3.4,6.,.62,1.6); ve=n.rng(n.m('ABSOLUTE',n.add(v,-.5)),.0,.020,1.,0.); side=n.rng(r,.72,1.12); scl=n.mix(n.mul(ve,n.mul(side,.36)),n.mix(side,(.47,.43,.385),(.36,.24,.19)),(.45,.12,.08)); lim=n.rng(r,.575,.665); c=n.mix(lim,ir,scl); bk=n.rng(z,-.1,.3); c=n.mix(bk,(.4,.15,.1),c)
        n.out(pbsdf(n,color=c,rough=.5,spec=.2,sss=n.mul(lim,.6),sssr=(1.,.5,.35),ssss=.05))
    return mat('iris',f)
def cornea_mat():
    def f(n):
        nb=n.bump(n.noise(n('ShaderNodeTexCoord',None,'Object'),2.5,2.,.5),.004,.35); g=n('ShaderNodeBsdfGlass',{'Roughness':.012,'IOR':1.336,'Normal':nb}); t=n('ShaderNodeBsdfTransparent'); lp=n('ShaderNodeLightPath',None,None); k=n.m('MAXIMUM',lp.outputs['Is Shadow Ray'],lp.outputs['Is Diffuse Ray']); n.out(n('ShaderNodeMixShader',{0:k,1:g,2:t}))
    return mat('cornea',f)
def wet_mat():
    def f(n):
        g=n('ShaderNodeBsdfGlass',{'Roughness':.03,'IOR':1.33}); t=n('ShaderNodeBsdfTransparent'); lp=n('ShaderNodeLightPath',None,None); n.out(n('ShaderNodeMixShader',{0:lp.outputs['Is Shadow Ray'],1:g,2:t}))
    return mat('tear',f)
def gaps(up,N):
    # 1 on the face of each tooth, 0 where it meets the next
    import mouthparts as mp; q=np.concatenate([1-np.clip(np.abs(mp.tooth(w,h,k)[0][:,0])/(w/2),0,1)**4 for _ in(1,-1) for w,h,_o,k in(mp.UP if up else mp.LO)]); assert len(q)==N; return q.astype(np.float32)
def teeth_mat():
    def f(n):
        ao=n('ShaderNodeAmbientOcclusion',{'Distance':.6},None,samples=4).outputs['AO']; t=n.attr('t'); o=n('ShaderNodeTexCoord',None,'Object'); v=n.noise(n.vscale(o,(9.,9.,1.5)),1.,3.); c=n.ramp(t,[(0,(.58,.585,.57)),(.12,(.67,.645,.59)),(.6,(.69,.635,.55)),(1.,(.58,.46,.36))]); c=n.mix(n.mul(v,.25),c,(.60,.55,.48)); n.out(pbsdf(n,color=c,rough=.22,spec=.55,sss=.55,sssr=(1.,.75,.55),ssss=.11,coat=.5,coatr=.07,normal=n.bump(v,.006,.35),emit=(1.,.75,.52),emits=n.mul(n.mul(n.attr('fr'),n.attr('gp')),n.mul(n.mul(n.rng(ao,.04,.40),n.rng(ao,.45,.80,1.,.25)),.165))))      # a little warm light through the lips: barely parted, front teeth must not go black
    return mat('teeth',f)
def flesh_mat(name,col,rough=.2,sc=5.,bd=.03,dark=(.35,.06,.05)):
    def f(n):
        r=n('ShaderNodeTexCoord',None,'Object'); v=n.voro(r,sc*3.4,feature='SMOOTH_F1'); w=n.noise(r,sc*.6,4.); c=n.mix(n.rng(w,.35,.7),col,dark); n.out(pbsdf(n,color=c,rough=rough,sss=.8,sssr=(1.,.3,.2),ssss=.25,coat=.6,coatr=.12,normal=n.bump(n.add(v,w),bd,.55)))
    return mat(name,f)
def stud(name,mt_m,mt_g):
    # brilliant-cut stone in a four-prong setting, about 6.5 mm across, facing +y(local)
    R=3.1; n8=8; ang=np.arange(16)*2*np.pi/16; V=[(0,1.25,0)]; T=[]
    tab=[(R*.55*np.cos(a),1.25,R*.55*np.sin(a)) for a in ang[::2]]; st=[(R*.80*np.cos(a),.72,R*.80*np.sin(a)) for a in ang[1::2]]; gi=[(R*np.cos(a),.12,R*np.sin(a)) for a in ang]; gl=[(R*np.cos(a),-.12,R*np.sin(a)) for a in ang]; V=V+tab+st+gi+gl+[(0,-1.9,0)]; t0,s0,g0,l0,c=1,9,17,33,49
    for i in range(8): j=(i+1)%8; T+=[(0,t0+i,t0+j),(t0+i,s0+i,t0+j),(t0+i,g0+2*i,s0+i),(s0+i,g0+2*i,g0+2*i+1),(s0+i,g0+2*i+1,g0+(2*i+2)%16),(t0+j,s0+i,g0+(2*i+2)%16)]
    for i in range(16): j=(i+1)%16; T+=[(g0+i,l0+i,g0+j),(g0+j,l0+i,l0+j),(l0+i,c,l0+j)]
    o=mesh(name,np.array(V,float),np.array(T)[:,::-1],mt_g,smooth=False)
    a=np.linspace(0,2*np.pi,48,endpoint=False); b=np.linspace(0,2*np.pi,10,endpoint=False); W=[];q=[]
    for i,x in enumerate(a):
        for y in b: rr=R*1.02+.30*np.cos(y); W.append((rr*np.cos(x),-.35+.42*np.sin(y),rr*np.sin(x)))
    q=[[i*10+j,((i+1)%48)*10+j,((i+1)%48)*10+(j+1)%10,i*10+(j+1)%10] for i in range(48) for j in range(10)]; k=len(W)
    for i in range(4):
        x=np.pi/4+i*np.pi/2; cx,cz=R*.97*np.cos(x),R*.97*np.sin(x)
        for lv,(yy,rr,inn) in enumerate(((-.9,.34,1.),(.55,.34,1.),(.85,.30,.95),(.98,.12,.9))):
            for y in b: W.append((cx*inn+rr*np.cos(y),yy,cz*inn+rr*np.sin(y)))
        for lv in range(3): q+=[[k+lv*10+j,k+(lv+1)*10+j,k+(lv+1)*10+(j+1)%10,k+lv*10+(j+1)%10] for j in range(10)]
        k+=40
    s=mesh(name+'_set',np.array(W),np.array(q),mt_m); return o,s
class Actor:
    HAIR=('scalp','brow','beard','stub','lashu','lashl')
    def __init__(s,studs=True):
        s.F=F=F_.Face(); G=s.G=dict(np.load('work/groom.npz')); s.V0=F.V; rest=B(F.V); C_=G['C'].astype(float).copy(); s.lidk(F,C_); col=np.c_[C_,np.ones(len(F.V))]
        s.head=mesh('head',F.V,F.Q,mat('skin',lambda n:n.out(skin_nodes(n))),attrs=dict(Col=col,rough=G['rough'],lip=G['lip'],beard=G['beard'],inner=G['inner'].astype(np.float32),rest=rest,smear=np.load('work/smear.npy')))
        hm=hair_mat('hair',1.); bm=hair_mat('beardm',1.,True,.30,.40); lm=mat('lash',lambda n:n.out(pbsdf(n,color=(.006,.005,.005),rough=.45,spec=.25))); s.hair={}
        for h in s.HAIR:
            loc=G[h+'_loc']; n,k=loc.shape[:2]; t=np.linspace(0,1,k); tap=np.interp(t,[0,.7,1],[1,.9,.35]) if h not in('lashu','lashl') else np.interp(t,[0,.5,1],[1,.75,.12]); rad=G[h+'_rad'][:,None]*tap; s.hair[h]=curves('hair_'+h,s.hairpts(F.V,F.N,h),rad,dict(scalp=hm,brow=bm,beard=bm,stub=bm).get(h,lm),attrs=dict(grey=('CURVE',G[h+'_grey'])))
        im,cm=iris_mat(),cornea_mat(); M=np.load('work/mouth.npz'); vi,qi,vc,qc=[M[k] for k in('eyei','eyeiQ','eyec','eyecQ')]; s.eyes=[]
        for sd in(1,-1): e=bpy.data.objects.new('eye',None); link(e); a=mesh('eye_in',vi[:,[0,1,2]]*[1,1,1],qi,im,conv=False); a.data.transform(Matrix.Scale(S,4)); c=mesh('eye_out',vc,qc,cm,conv=False); c.data.transform(Matrix.Scale(S,4)); a.parent=c.parent=e; s.eyes.append((sd,e))
        K=np.load('work/caruncle.npz'); s.carV=K['V'].astype(float); s.car=mesh('caruncle',s.carV,K['Q'],flesh_mat('caruncle',(.29,.112,.074),.36,6.,.012,(.24,.080,.052))); s.rig={}; tm=teeth_mat(); gm=flesh_mat('gum',(.46,.13,.12)); tg=flesh_mat('tongue',(.52,.17,.16),.28,7.,.045,(.40,.10,.09))
        for k,up in(('U',True),('L',False)): V,Q,t=M['teeth'+k],M['teethQ'+k],M['teetht'+k]; o=mesh('teeth'+k,V,Q,tm,attrs=dict(t=t,fr=np.clip((V[:,2]-V[:,2].max()+17.)/11.,0,1).astype(np.float32),gp=gaps(up,len(V)))); V2,Q2=M['gum'+k],M['gumQ'+k]; g=mesh('gum'+k,V2,Q2,gm); s.rig['teeth'+k]=(o,V); s.rig['gum'+k]=(g,V2)
        V,Q=M['tongue'],M['tongueQ']; s.tV=V; s.tongue=mesh('tongue',V,Q,tg); s.studs=[]
        if studs:
            mm=mat('gold',lambda n:n.out(pbsdf(n,color=(.86,.85,.83),metal=1.,rough=.14))); mg=mat('stone',lambda n:n.out(pbsdf(n,color=(.93,.95,1.),metal=1.,rough=.03,emit=(1,1,1),emits=n.mul(n.rng(n('ShaderNodeTexWhiteNoise',{0:n('ShaderNodeNewGeometry',None,'Normal')},0),.62,1.),.55))))
            for sd in(1,-1):
                a,b=stud('stud',mm,mg); s.studs.append((sd,a,b))
            V=F.V.astype(float); q=(np.abs(V[:,0])>70)&(V[:,1]<-38)&(V[:,1]>-52); s.lobe={}
            for sd in(1,-1):
                m=np.where(q&(V[:,0]*sd>0)&(F.N[:,2]>.0)&(V[:,2]>-100))[0]; p=V[m]; ce=np.array([p[:,0].mean(),-44.5,p[:,2].mean()]); d=np.abs(p[:,1]+44.5)*1.5-(p@np.array([sd*.75,0,.66]))*.55; j=m[np.argmin(d)]; s.lobe[sd]=j
    def lidk(s,F,C):
        for sd in(1,-1):
            l=F.lid[sd]; e=F_.EYE*[sd,1,1]; r=np.linalg.norm(F.V[l['m']]-e,axis=1); k=np.clip((np.maximum(l['su'],l['sl'])-.84)/.12,0,1)*np.clip((F_.ER+2.6-r)/1.2,0,1); ku=np.clip((l['su']-.90)/.08,0,1)*np.clip((F_.ER+3.2-r)/1.0,0,1); C[l['m']]*=(1-k[:,None]*np.array([.46,.56,.56]))*(1-ku[:,None]*np.array([.50,.52,.50]))
    def hairpts(s,V,N,h):
        G=s.G; tri,bc,loc=G[h+'_tri'],G[h+'_bc'],G[h+'_loc']; a,b,c=V[tri[:,0]],V[tri[:,1]],V[tri[:,2]]; r=a*bc[:,:1]+b*bc[:,1:2]+c*bc[:,2:]; n=N[tri[:,0]]*bc[:,:1]+N[tri[:,1]]*bc[:,1:2]+N[tri[:,2]]*bc[:,2:]; n/=np.linalg.norm(n,axis=1,keepdims=True)+1e-9; e=b-a; e=e-(e*n).sum(1,keepdims=True)*n; e/=np.linalg.norm(e,axis=1,keepdims=True)+1e-9; g=np.cross(n,e); return r[:,None]+loc[...,:1]*e[:,None]+loc[...,1:2]*g[:,None]+loc[...,2:]*n[:,None]
    def droop(s,L,h,c,fr):
        # upper lashes swing down over the cheek as the lid closes
        if h=='lashl':
            n=len(L)//2; out=L.copy()
            for k,q in((0,'L'),(1,'R')): b=float(np.clip((c.get('blink'+q,c.get('blink',0.))-.55)/.4,0,1)); P=L[k*n:(k+1)*n]; out[k*n:(k+1)*n]=P[:,:1]+(P-P[:,:1])*(1-.97*b)
            return out
        if h!='lashu': return L
        ax=fr[:,0]/np.linalg.norm(fr[:,0]); n=len(L)//2; out=L.copy()
        for k,q in((0,'L'),(1,'R')):
            t=np.radians(56.)*c.get('blink'+q,c.get('blink',0.))**1.5; P=L[k*n:(k+1)*n]; d=P-P[:,:1]; cs,sn=np.cos(t),np.sin(t); out[k*n:(k+1)*n]=P[:,:1]+d*cs+np.cross(ax,d)*sn+(d@ax)[...,None]*ax*(1-cs)
        return out
    def evaluate(s,c,gaze,xf=None):
        # xf(V)->world mm (y up); returns dict of posed arrays
        V=s.F.pose(c,gaze); xf=xf or (lambda P,rigid=False:P); W=xf(V).astype(np.float32); N=vnorm(W,s.F.Q); q=xf(np.array([[0,0,0],[1,0,0],[0,1,0],[0,0,1.]]),True); out=dict(head=W,N=N,frame=(q[1:]-q[0]).T); jr=np.radians(c.get('jaw',0.)); R=F_.rotx(jr); mv=np.array([c.get('jawside',0.),0,(c.get('jawfwd',0.)+.22*abs(c.get('jaw',0.))*.6)*.5])
        for k,(o,V0) in s.rig.items(): P=V0 if k.endswith('U') else (V0-F_.HINGE)@R.T+F_.HINGE+mv; out[k]=xf(P,True)
        T=s.tV; k=np.clip((T[:,2]+40)/45,0,1)[:,None]; tl=c.get('tongue',(0,0,0)); T=T+k*np.array(tl); T=(T-F_.HINGE)@F_.rotx(jr*.92).T+F_.HINGE+mv; out['tongue']=xf(T,True)
        out['car']=xf(s.carV,True)
        for h in s.HAIR: out[h]=s.droop(s.hairpts(W,N,h),h,c,out['frame'])
        for i,(sd,e) in enumerate(s.eyes):
            y,p=gaze[i]; R=F_.roty(y)@F_.rotx(-p); C=F_.EYE*[sd,1,1]; q=xf(np.stack([C,C+R[:,0]*10,C+R[:,1]*10,C+R[:,2]*10]),True); out[f'eye{i}']=q
        return out
    def apply(s,o,v=None):
        v=v or {}; setv(s.head,o['head'],v.get('head')); setv(s.tongue,o['tongue'],v.get('tongue')); setv(s.car,o['car'])
        for k,(ob,_) in s.rig.items(): setv(ob,o[k],v.get(k))
        for h in s.HAIR: setc(s.hair[h].data,o[h],None,v.get(h))
        for i,(sd,e) in enumerate(s.eyes):
            q=B(o[f'eye{i}']).astype(float); x,y,z=[(q[j]-q[0])/np.linalg.norm(q[j]-q[0]) for j in(1,2,3)]; e.matrix_world=Matrix(((x[0],y[0],z[0],q[0][0]),(x[1],y[1],z[1],q[0][1]),(x[2],y[2],z[2],q[0][2]),(0,0,0,1)))
        for sd,a,b in s.studs:
            j=s.lobe[sd]; W,N=o['head'],o['N']; H0=o['frame']; n=H0@np.array([sd*.74,-.05,.67])+.25*N[j]; n=n/np.linalg.norm(n); p=W[j]+n*1.1; n2=B(n)/S; q=Vector(n2).to_track_quat('Z','Y'); M=Matrix.Translation(Vector(B(p)))@q.to_matrix().to_4x4(); 
            for ob in(a,b): ob.matrix_world=M@Matrix.Rotation(math.pi/2*0,4,'Y')
    def pose(s,c,gaze=((0,0),(0,0)),xf=None): o=s.evaluate(c,gaze,xf); s.apply(o); return o
