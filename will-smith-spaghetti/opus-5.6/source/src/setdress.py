# The room: a small invented corner trattoria after closing.  World mm, y up, z from him towards the camera.
import sys, numpy as np, math; sys.path.insert(0,'src'); import bpy; from bl import *; import forkgeo as fg, choreo as ch
TY=ch.TABLE_Y; FLOOR=TY-748.
def box(name,c,s,m,bev=0.,rot=None,coll=None):
    c,s=np.array(c,float),np.array(s,float)/2; V=np.array([[x,y,z] for x in(-1,1) for y in(-1,1) for z in(-1,1)],float)*s
    if rot is not None: V=V@np.array(rot).T
    F=[(0,1,3,2),(4,6,7,5),(0,4,5,1),(2,3,7,6),(0,2,6,4),(1,5,7,3)]; o=mesh(name,V+c,F,m,smooth=False,coll=coll)
    if bev: b=o.modifiers.new('b','BEVEL'); b.width=bev*S; b.segments=3; b.limit_method='NONE'
    return o
def rev(name,prof,m,n=96,c=(0,0,0),smooth=True,coll=None,rot=None):
    # surface of revolution about y; prof [(r,y)...]
    p=np.array(prof,float); a=np.linspace(0,2*np.pi,n,endpoint=False); V=np.concatenate([np.stack([r*np.sin(a),np.full(n,y),r*np.cos(a)],1) for r,y in p]); 
    if rot is not None: V=V@np.array(rot).T
    Q=[[i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j] for i in range(len(p)-1) for j in range(n)]; return mesh(name,V+np.array(c),Q,m,smooth=smooth,coll=coll)
def smoothp(P,k=8):
    P=np.array(P,float); t=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; u=np.concatenate([np.linspace(a,b,k,endpoint=False) for a,b in zip(t[:-1],t[1:])]+[[t[-1]]]); return np.stack([fg._spl(u,t,P[:,i]) for i in range(P.shape[1])],1)
def tube_path(P,r,n=12):
    P=np.array(P,float); T=np.gradient(P,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); u=np.cross(T[0],[0.13,.9,.31]); u/=np.linalg.norm(u); U=[]
    for t in T: u=u-(u@t)*t; u/=np.linalg.norm(u); U.append(u)
    U=np.array(U); W=np.cross(T,U); a=np.linspace(0,2*np.pi,n,endpoint=False); r=np.broadcast_to(np.array(r,float),(len(P),)); V=(P[:,None]+(U[:,None]*np.cos(a)[None,:,None]+W[:,None]*np.sin(a)[None,:,None])*r[:,None,None]).reshape(-1,3); Q=[[i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j] for i in range(len(P)-1) for j in range(n)]; return V,np.array(Q)
def merge(parts):
    V=[];Q=[];o=0
    for v,q in parts: V.append(v);Q.append(np.asarray(q)+o);o+=len(v)
    return np.concatenate(V),np.concatenate(Q)
# ---------------------------------------------------------------- materials
def wood(name,a,b,rough=.42,scale=1.,axis=(1.,.06,1.)):
    def f(n):
        o=n('ShaderNodeTexCoord',None,'Object'); v=n.vscale(o,tuple(.12*scale*k for k in axis)); w=n.noise(v,5.,6.,.62,1.2); g=n.noise(n.vscale(v,(9,9,9)),6.,3.,.6); c=n.ramp(w,[(.28,a),(.5,tuple((np.array(a)+np.array(b))/2)),(.72,b)]); c=n.mix(n.mul(n.rng(g,.5,.7),.35),c,tuple(np.array(a)*.5)); n.out(pbsdf(n,color=c,rough=n.add(rough,n.mul(n.add(g,-.5),.25)),coat=.15,coatr=.25,normal=n.bump(n.add(w,n.mul(g,.5)),.03,.25)))
    return mat(name,f)
def plain(name,c,rough=.6,**k): return mat(name,lambda n:n.out(pbsdf(n,color=c,rough=rough,**k)))
def linen():
    def f(n):
        o=n('ShaderNodeTexCoord',None,'Object'); s=n('ShaderNodeSeparateXYZ',{0:o},None); w=lambda a,sc: n.m('SINE',n.mul(a,sc)); wob_=n.mul(n.add(n.noise(o,6.,3.),-.5),.25); x,y=n.add(s.outputs[0],wob_),n.add(s.outputs[1],wob_); a=w(x,2*math.pi*13.); b=w(y,2*math.pi*13.); weave=n.mul(a,b); th=n.noise(n.vscale(o,(1.5,60.,1.)),1.,2.); th2=n.noise(n.vscale(o,(60.,1.5,1.)),1.,2.); slub=n.add(th,th2); big=n.noise(o,.22,4.,.55); c=n.mix(n.rng(slub,.8,1.25),(.66,.62,.545),(.78,.745,.67)); c=n.mix(n.mul(n.rng(big,.45,.75),.25),c,(.60,.55,.47)); h=n.add(n.mul(weave,.004),n.mul(slub,.008)); nb=n.bump(n.add(h,n.mul(big,.5)),1.,.6); n.out(pbsdf(n,color=c,rough=.86,sheen=.25,sheenr=.5,normal=nb))
    return mat('linen',f)
def ceramic(used=False):
    def f(n):
        o=n('ShaderNodeTexCoord',None,'Object'); v=n.noise(o,.9,4.); sp=n.voro(o,3.1,feature='F1'); c=n.mix(n.rng(v,.3,.7),(.74,.71,.655),(.80,.775,.72)); c=n.mix(n.mul(n.rng(sp,.05,.03),.55),c,(.33,.24,.17)); h=n.mul(v,.02); m=0.
        if used:
            # sauce the nest has left behind: a thin film around it, a few drops further out
            p=B(ch.PLATE); q=n('ShaderNodeSeparateXYZ',{0:o},None); d=n.m('SQRT',n.add(n.m('POWER',n.add(q.outputs[0],-float(p[0])),2.),n.m('POWER',n.add(q.outputs[1],-float(p[1])),2.))); a=n.noise(o,.62,4.,.62); b=n.noise(o,5.,4.,.6); film=n.mul(n.rng(n.add(n.add(a,n.mul(n.rng(d,9.2,5.2),.30)),n.mul(n.add(b,-.5),.10)),.70,.755),n.rng(d,9.6,8.2)); w=n('ShaderNodeVectorMath',{0:o,1:n.vscale(n.noise(o,2.5,2.,.5,o=1),.35)},0,operation='ADD'); vd=n.voro(w,.95,feature='F1'); vc=n.voro(w,.95,o='Color',feature='F1'); vs=n('ShaderNodeSeparateColor',{0:vc},None); dr=n.mul(n.mul(n.rng(vd,n.add(.06,n.mul(vs.outputs[1],.14)),n.add(.035,n.mul(vs.outputs[1],.10))),n.rng(vs.outputs[0],.70,.71)),n.mul(n.rng(d,5.5,6.2),n.rng(d,11.2,9.6)))
            m=n.m('MAXIMUM',film,dr); c=n.mix(n.mul(m,n.add(.62,n.mul(b,.5))),c,n.mix(b,(.56,.085,.014),(.74,.24,.045))); h=n.add(h,n.mul(m,n.add(.035,n.mul(b,.03))))
        n.out(pbsdf(n,color=c,rough=.22,coat=.6,coatr=.06,sss=.12,sssr=(1,.8,.6),ssss=.15,normal=n.bump(h,1.,.3)))
    return mat('ceramic'+('_used' if used else ''),f)
def steel(): 
    def f(n): o=n('ShaderNodeTexCoord',None,'Object'); s=n.noise(n.vscale(o,(60,60,1.2)),1.,3.); sm=n.noise(o,1.1,4.); n.out(pbsdf(n,color=(.72,.70,.67),metal=1.,rough=n.add(.13,n.add(n.mul(s,.07),n.mul(n.rng(sm,.5,.75),.10))),normal=n.bump(s,.0015,.4)))
    return mat('steel',f)
def used_steel():
    def f(n):
        r=n.attr('rest','Vector'); q=n('ShaderNodeSeparateXYZ',{0:r},None); g=n('ShaderNodeValue',None); g.node.name='FS'; s=n.noise(n.vscale(r,(60,60,1.2)),1.,3.); sm=n.noise(r,1.1,4.); v=n.noise(n.vscale(r,(1.,1.,.42)),3.1,4.,.6); w=n.noise(r,14.,3.); m=n.mul(n.mul(n.rng(q.outputs[2],5.6,3.0),n.rng(n.add(v,n.mul(n.add(w,-.5),.10)),.45,.62)),g); a=pbsdf(n,color=(.72,.70,.67),metal=1.,rough=n.add(.13,n.add(n.mul(s,.07),n.add(n.mul(n.rng(sm,.5,.75),.10),n.mul(n.mul(n.rng(q.outputs[2],6.5,3.),g),.16)))),normal=n.bump(s,.0015,.4)); b=pbsdf(n,color=n.mix(v,(.50,.075,.012),(.78,.27,.05)),rough=.24,sss=.7,sssr=(1.,.3,.1),ssss=.08,coat=.8,coatr=.08,normal=n.bump(n.add(m,n.mul(w,.4)),.03,.8)); n.out(n('ShaderNodeMixShader',{0:m,1:a,2:b}))
    return mat('used_steel',f)
def glass(name='glass',rough=0.,col=(1,1,1)):
    def f(n): g=n('ShaderNodeBsdfGlass',{'Color':col,'Roughness':rough,'IOR':1.48}); t=n('ShaderNodeBsdfTransparent',{'Color':tuple(.93*c for c in col)}); lp=n('ShaderNodeLightPath',None,None); n.out(n('ShaderNodeMixShader',{0:n.m('MAXIMUM',lp.outputs['Is Shadow Ray'],lp.outputs['Is Diffuse Ray']),1:g,2:t}))
    return mat(name,f)
def emis(name,c,s): return mat(name,lambda n:n.out(n('ShaderNodeEmission',{'Color':c,'Strength':s})))
def plaster():
    def f(n): o=n('ShaderNodeTexCoord',None,'Object'); v=n.noise(o,.035,6.,.6); w=n.noise(o,.5,5.); c=n.mix(n.rng(v,.35,.68),(.135,.065,.035),(.25,.135,.070)); n.out(pbsdf(n,color=c,rough=.9,normal=n.bump(n.add(w,n.mul(v,2.)),.25,.4)))
    return mat('plaster',f)
# ---------------------------------------------------------------- pieces
def tablecloth(m,x0=-400,x1=400,z0=92,z1=860,drop=235,name='cloth'):
    # top plus hanging sides with soft folds; one continuous sheet
    n=260; r=26.; hx,hz=(x1-x0)/2,(z1-z0)/2; cx,cz=(x0+x1)/2,(z0+z1)/2; u=np.linspace(-hx-drop,hx+drop,n); w=np.linspace(-hz-drop,hz+drop,n); U,W=np.meshgrid(u,w,indexing='ij'); ex=np.maximum(np.abs(U)-hx,0); ez=np.maximum(np.abs(W)-hz,0); d=np.hypot(ex,ez); sx,sz=np.sign(U),np.sign(W)
    out=np.where(d<r*1.57,r*np.sin(np.clip(d/r,0,1.57)),r); dn=np.where(d<r*1.57,r*(1-np.cos(np.clip(d/r,0,1.57))),r+d-r*1.57); ang=np.arctan2(ez,ex+1e-9); peri=np.where(ex>ez,W,U)*1.; corner=np.minimum(ex,ez)/(np.maximum(ex,ez)+1e-6)
    fold=np.sin(peri*.034+1.3*np.sin(peri*.011+sx))*9+np.sin(peri*.061+2.)*4; amp=np.clip((dn-12)/140,0,1)*(1-corner); o2=out+fold*amp+30*corner*np.clip(dn/120,0,1)
    X=cx+np.where(ex>0,sx*(hx+o2*np.cos(ang)),U); Z=cz+np.where(ez>0,sz*(hz+o2*np.sin(ang)),W); Y=TY-dn; rg=np.random.default_rng(1)
    for k in range(9): a=rg.uniform(0,np.pi); p=rg.uniform(-300,300); s=rg.uniform(14,40); q=(U*np.cos(a)+W*np.sin(a)-p)/s; e=np.exp(-((U*-np.sin(a)+W*np.cos(a)-rg.uniform(-200,200))/rg.uniform(90,220))**2); Y=Y+rg.uniform(.3,.9)*np.exp(-q*q)*e*(d<=0)
    for g in(-133,133): Y=Y+.55*np.exp(-(np.abs(U-g)/2.6)**1.3)*(d<=0); 
    Y=Y+.55*np.exp(-(np.abs(W-0)/2.6)**1.3)*(d<=0); V=np.stack([X,Y,Z],-1).reshape(-1,3); Q=[[i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j] for i in range(n-1) for j in range(n-1)]; return mesh(name,V,Q,m)
def plate(m,c=ch.PLATE): 
    P=[(r,h) for r,h in zip(fg.RS[::5],fg.HS[::5])]; R=141.5; rim=[(R+.9,fg.HS[-1]-.6),(R+1.2,fg.HS[-1]-1.7),(R+.4,fg.HS[-1]-2.9),(R-2.,fg.HS[-1]-3.6)]; un=[(r,h-3.8) for r,h in zip(fg.RS[::-12],fg.HS[::-12]) if 62<r<138]; foot=[(60,2.2),(58.5,.4),(56,.2),(54.5,1.4),(50,2.0),(0.01,2.0)]; return rev('plate',P+rim+un+foot,m,192,c)
def tumbler(c,g,water,h=112,r=33.,lvl=.62):
    o=rev('tumbler',[(0.01,0),(r*.80,0),(r*.86,1.5),(r*.90,8),(r,h),(r-.8,h+1.),(r-1.9,h),(r*.90-1.6,12),(r*.80,8.),(0.01,7.4)],g,96,c); rr=lambda y: r*.90-1.6+(r-1.9-r*.90+1.6)*(y-12)/(h-12)+.12; yl=12+(h-12)*lvl; w=rev('water',[(0.01,7.5),(r*.80,8.1),(rr(12),12),(rr(yl),yl),(rr(yl)-.9,yl-.8),(0.01,yl-.9)],water,96,c); return o,w
def carafe(c,g,water):
    P=[(0.01,0),(44,0),(50,3),(54,20),(52,60),(40,105),(25,140),(20,165),(21,190),(27,214),(28,216),(26,216),(19.4,190),(18.4,165),(23.4,140),(38.4,105),(50,60),(52,20),(48,6),(0.01,5)]; p=smoothp(P[:10],6); q=smoothp(P[11:],6); rev('carafe',np.concatenate([p,[(28,216.6)],q]),g,96,c); w=smoothp([(0.01,5.2),(47.6,6.2),(51.8,20),(49.8,60),(42,96)],6); rev('cwater',np.concatenate([w,[(41,95.2),(0.01,95)]]),water,96,c)
def lamp(c,shade,inside,cord,bulbm):
    y=c[1]; o=rev('shade',smoothp([(160,0),(156,26),(138,58),(104,86),(62,106),(30,118),(22,140),(20,158)],8)+np.array([0,0]),shade,128,c); i=rev('shade_in',smoothp([(158.6,.4),(154,26),(136,56),(102,83.5),(60,103),(8,112)],8),inside,128,c); rev('rim',[(160.8,-1.5),(161.8,0),(160.8,1.5),(158,1.5),(157.4,0),(158,-1.5),(160.8,-1.5)],shade,128,c); box('cord',(c[0],y+158+700,c[2]),(7,1400,7),cord); a=np.linspace(0,np.pi,24); rev('bulb',[(max(33*np.sin(t),.01),34-33*np.cos(t)-0) for t in a],bulbm,48,(c[0],y+20,c[2]))
def chair(name,m,seatm,M):
    # bentwood cafe chair; M: 4x4 numpy placing local (mm, y up, origin on the floor under the seat centre)
    parts=[]; legs=[((165,0,185),(150,455,165)),((-165,0,185),(-150,455,165))]
    for a,b in legs: parts.append(tube_path(np.linspace(a,b,6),np.linspace(11,15,6)))
    for s in(1,-1): parts.append(tube_path(smoothp([(s*180,0,-205),(s*165,230,-185),(s*160,455,-172),(s*166,640,-205),(s*140,810,-238),(s*62,888,-252),(0,900,-254)],6),13))
    parts.append(tube_path(smoothp([(110,470,-165),(108,640,-200),(70,770,-226),(0,805,-233),(-70,770,-226),(-108,640,-200),(-110,470,-165)],6),9)); a=np.linspace(0,2*np.pi,40); parts.append(tube_path(np.stack([168*np.sin(a),0*a+240,168*np.cos(a)+0],1),8)); V,Q=merge(parts); V=V@M[:3,:3].T+M[:3,3]; mesh(name,V,Q,m)
    a=np.linspace(0,2*np.pi,64,endpoint=False); P=[(0.01,458),(150,460),(186,466),(196,472),(198,462),(192,448),(0.01,446)]; W=np.concatenate([np.stack([r*np.sin(a),np.full(64,y),r*np.cos(a)],1) for r,y in P]); mesh(name+'s',W@M[:3,:3].T+M[:3,3],[[i*64+j,i*64+(j+1)%64,(i+1)*64+(j+1)%64,(i+1)*64+j] for i in range(len(P)-1) for j in range(64)],seatm)
def xf(pos,yaw=0.,flip=False): 
    R=ch.ry(math.radians(yaw)); 
    if flip: R=R@ch.rz(math.pi)
    M=np.eye(4); M[:3,:3]=R; M[:3,3]=pos; return M
def room(detail=True):
    rg=np.random.default_rng(7); dk=wood('dark wood',(.030,.013,.007),(.085,.038,.018)); ch_=wood('chair',(.022,.009,.005),(.07,.028,.013),.35); pl=plaster(); fl=wood('floor',(.035,.018,.010),(.10,.055,.030),.38,.5,(1.,.05,1.)); ln=linen(); cer=ceramic(); g=glass(); wt=mat('water',lambda n:(lambda lp:n.out(n('ShaderNodeMixShader',{0:lp.outputs['Is Shadow Ray'],1:n('ShaderNodeBsdfGlass',{'Roughness':0.,'IOR':1.33}),2:n('ShaderNodeBsdfTransparent')})))(n('ShaderNodeLightPath',None,None)))
    tablecloth(ln); plate(ceramic(True)); box('table',(0,TY-24,476),(780,40,750),dk); rev('leg',[(38,0),(38,700),(60,715)],dk,32,(0,FLOOR,476)); rev('foot',[(0.01,30),(200,24),(210,0)],dk,48,(0,FLOOR,476))
    chair('hischair',ch_,dk,xf((0,FLOOR,-130)))
    lamp((0,322,372),plain('enamel',(.020,.050,.038),.18,coat=1.,coatr=.05),plain('enamel in',(.80,.76,.68),.35),plain('cord',(.02,.02,.02),.6),emis('bulb',(1.,.70,.40),38.))
    tumbler((-215,TY,470),g,wt); carafe((-292,TY,585),g,wt)
    # floor, back wall with a tall window to his left, side walls, ceiling
    box('floor',(0,FLOOR-20,400),(7600,40,8400),fl); zb=-2500.; x0,x1,y0,y1=330.,2050.,-520.,820.
    box('wallL',(-1835,150,zb-60),(4330,2760,120),pl); box('wallR',(2925,150,zb-60),(1750,2760,120),pl); box('wallB',((x0+x1)/2,(FLOOR+y0)/2,zb-60),(x1-x0,y0-FLOOR,120),pl); box('wallT',((x0+x1)/2,(y1+1530)/2,zb-60),(x1-x0,1530-y1,120),pl); box('sideL',(-3300,150,600),(120,2760,6400),pl); box('sideR',(3300,150,600),(120,2760,6400),pl); box('ceil',(0,1560,600),(7600,60,8400),plain('ceil',(.05,.032,.022),.9))
    box('wains',(-1500,FLOOR+460,zb+14),(3660,920,30),dk); box('rail',(-1500,FLOOR+930,zb+22),(3660,36,56),dk)
    fr=dk
    for x in(x0,(x0*2+x1)/3,(x0+2*x1)/3,x1): box('mull',(x,(y0+y1)/2,zb-30),(46,y1-y0+40,90),fr,2)
    for y in(y0,y0+(y1-y0)*.68,y1): box('trans',((x0+x1)/2,y,zb-30),(x1-x0+40,46,90),fr,2)
    # wet street behind the glass: soft coloured lights
    night=mat('night',lambda n:(lambda o,z:n.out(n('ShaderNodeEmission',{'Color':n.ramp(n.rng(z,-60,120,smooth=False),[(0,(.010,.018,.034)),(.45,(.020,.040,.085)),(1.,(.006,.012,.030))]),'Strength':1.0})))(0,n('ShaderNodeSeparateXYZ',{0:n('ShaderNodeTexCoord',None,'Object')},None).outputs[2])); mesh('night',np.array([[-3000,-1600,-9000],[7500,-1600,-9000],[7500,3200,-9000],[-3000,3200,-9000]],float),[[0,1,2,3]],night)
    cols=[((1.,.52,.18),9),((1.,.30,.10),6),((.20,.62,1.),6),((.10,.85,.75),4),((1.,.12,.16),5),((.95,.80,.58),8),((.75,.25,.95),2.6)]
    for k in range(64):
        c,s=cols[rg.choice(len(cols),p=[.28,.14,.16,.10,.12,.16,.04])]; r=rg.uniform(26,62)*(1.6 if k<8 else 1); a=np.linspace(0,2*np.pi,24,endpoint=False); x=rg.uniform(-400,6200); y=rg.uniform(-900,1500) if k%3 else rg.uniform(-900,-300); z=rg.uniform(-8600,-6200); V=np.concatenate([[[x,y,z]],np.stack([x+r*np.cos(a),y+r*np.sin(a)*(1 if y>-250 else 2.6),0*a+z],1)]); mesh(f'lt{k}',V,[[0,i+1,(i+1)%24+1] for i in range(24)],emis(f'lt{k}',c,s*rg.uniform(.5,1.3)),smooth=False)
    # tables with chairs up
    ln2=plain('cloth far',(.42,.36,.29),.9)
    for (x,z,yw,nc) in((980,-1500,12,2),(-1050,-1650,-8,2),(2050,-1050,20,2),(-2150,-900,5,2),(120,-2050,0,1)):
        box('t',(x,TY-16,z),(720,32,720),dk,3,ch.ry(math.radians(yw))); rev('tl',[(34,0),(34,720)],dk,24,(x,FLOOR,z))
        for q in range(nc): d=np.array([165*(1 if q else -1),0,40*(1 if q else -1)])@ch.ry(math.radians(yw)).T; chair(f'c{x}{q}',ch_,dk,xf((x+d[0],TY+472,z+d[2]),yw+(90 if q else -90),True))
    # shelf with jars, plates and a small work light
    sh=(-1500,60.,zb+120); 
    for j,y in enumerate((sh[1],sh[1]+330)): box('shelf',(sh[0],y,zb+120),(1500,26,230),dk,2)
    jar=[plain('j1',(.30,.09,.03),.25,coat=.8),plain('j2',(.55,.42,.22),.3,coat=.8),plain('j3',(.10,.16,.07),.25,coat=.8),plain('j4',(.62,.58,.5),.3)]
    for j,y in enumerate((sh[1]+13,sh[1]+343)):
        x=sh[0]-690
        while x<sh[0]+690:
            r=rg.uniform(32,62); h=rg.uniform(90,230); rev('jar',[(0.01,0),(r,0),(r,h*.72),(r*.62,h*.86),(r*.62,h),(0.01,h)],jar[rg.integers(4)],32,(x,y,zb+110+rg.uniform(-30,30))); x+=2*r+rg.uniform(8,60)
    # kitchen pass: a warm opening on the right of frame-left wall
    box('pass',(-2650,120,zb+4),(560,520,20),emis('passglow',(1.,.55,.24),2.1)); 
    for q in((-2650,390,zb+16,620,40),(-2650,-150,zb+16,620,40)): box('pf',(q[0],q[1],q[2]),(q[3],q[4],60),dk)
    for x in(-2950,-2350): box('pf',(x,120,zb+16),(40,580,60),dk)
    return dict(linen=ln,ceramic=cer,glass=g,water=wt,wood=dk)
def lights():
    L={}; L['key']=area('key',B([-150,330,520]),B([0,-60,20]),13,2.5e4,(1,.835,.645)); L['pend']=area('pend',B([0,318,372]),B([0,-478,372]),23,1.5e4,(1,.80,.60),spread=math.radians(150)); L['bounce']=area('bounce',B([0,-440,330]),B([0,-60,10]),42,2.0e3,(1,.80,.58)); L['win']=area('win',B([1150,250,-1500]),B([60,-150,-60]),110,1.25e5,(.36,.56,1.)); L['kick']=area('kick',B([-900,240,-900]),B([-40,-120,-60]),50,3.0e4,(1.,.56,.27)); L['front']=area('front',B([500,120,2200]),B([0,-100,0]),120,2.6e4,(.66,.77,1.)); L['back']=area('back',B([-1500,560,-2100]),B([-1500,0,-2500]),60,6e3,(1.,.62,.32)); return L
