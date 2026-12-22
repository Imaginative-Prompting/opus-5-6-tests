"""The arrivals hall, built in Blender. Metres. Doors at +y, window wall at -x, contact point at the origin.
dawn: 0 = deep blue before sunrise, 1 = sun just up. doors: 0 shut .. 1 open."""
import bpy, numpy as np, math, bl, os
from bl import NT,mat,principled,mesh,link,area
from mathutils import Vector
FONT='/System/Library/Fonts/Supplemental/DIN Alternate Bold.ttf'
X0,X1,Y0,Y1,HT=-9.0,13.0,-24.0,10.5,7.0
def boxes(name,B,m,bev=0.0):
    """many boxes (cx,cy,cz,sx,sy,sz) as one mesh"""
    B=np.atleast_2d(np.asarray(B,float)); c=np.array([[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]])*0.5; f=np.array([[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]])
    V=(B[:,None,:3]+c[None]*B[:,None,3:]).reshape(-1,3); F=(f[None]+np.arange(len(B))[:,None,None]*8).reshape(-1,4); o=mesh(name,V,F,m,smooth=False)
    if bev: md=o.modifiers.new('b','BEVEL'); md.width=bev; md.segments=2; md.limit_method='ANGLE'
    return o
def tubes(name,P,r,m,n=14,cyc=False):
    """list of polylines swept with a round section"""
    Vs=[];Fs=[];o=0
    for L in P:
        L=np.asarray(L,float); T=np.gradient(L,axis=0); T/=np.linalg.norm(T,axis=1,keepdims=True); u=np.cross(T[0],(0.13,0.21,0.97)); 
        if np.linalg.norm(u)<1e-3: u=np.cross(T[0],(1,0,0))
        u/=np.linalg.norm(u); R=[]
        for i in range(len(L)):
            u=u-T[i]*(u@T[i]); u/=np.linalg.norm(u); v=np.cross(T[i],u); a=np.linspace(0,2*np.pi,n,endpoint=False); R.append(L[i]+r*(np.cos(a)[:,None]*u+np.sin(a)[:,None]*v))
        V=np.array(R).reshape(-1,3); k=len(L); F=[(i*n+j,i*n+(j+1)%n,(i+1)*n+(j+1)%n,(i+1)*n+j) for i in range(k-1) for j in range(n)]; Vs+=[V]; Fs+=[np.array(F)+o]; o+=len(V)
    return mesh(name,np.vstack(Vs),np.vstack(Fs),m)
def bend(pts,r=0.1,k=8):
    """polyline with rounded corners"""
    P=[np.array(p,float) for p in pts]; out=[P[0]]
    for a,b,c in zip(P[:-2],P[1:-1],P[2:]):
        u=(a-b)/np.linalg.norm(a-b); v=(c-b)/np.linalg.norm(c-b); q=min(r,0.45*np.linalg.norm(a-b),0.45*np.linalg.norm(c-b)); s,e=b+u*q,b+v*q
        for t in np.linspace(0,1,k): out.append((1-t)**2*s+2*t*(1-t)*b+t*t*e)
    out.append(P[-1]); return np.array(out)
def text(s,loc,size,m,rot=(math.pi/2,0,0),align='CENTER',ext=0.0,font=FONT,sx=1.0,space=1.0):
    c=bpy.data.curves.new('txt','FONT'); c.body=s; c.size=size; c.align_x=align; c.align_y='CENTER'; c.extrude=ext; c.space_character=space; c.resolution_u=6
    try: c.font=bpy.data.fonts.load(font,check_existing=True)
    except Exception as e: print('RENDER font',e)
    o=link(bpy.data.objects.new('txt',c)); o.location=loc; o.rotation_euler=rot; o.scale=(sx,1,1); c.materials.append(m); return o
def emis(name,col,s):
    m=mat(name); t=NT(m); t.surf(t.add('ShaderNodeEmission',{'Color':tuple(col)+(1,),'Strength':s})); return m
# ---------- materials
def terrazzo():
    m=mat('terrazzo'); t=NT(m); co=t.add('ShaderNodeTexCoord').outputs['Object']
    v=t.add('ShaderNodeTexVoronoi',dict(Vector=co,Scale=70.0,Randomness=1.0)); v2=t.add('ShaderNodeTexVoronoi',dict(Vector=co,Scale=165.0,Randomness=1.0))
    s1=t.add('ShaderNodeSeparateXYZ',dict(Vector=v.outputs['Color'])).outputs; s2=t.add('ShaderNodeSeparateXYZ',dict(Vector=v2.outputs['Color'])).outputs
    base=t.mix(t.noise(co,1.3,4,0.6),(0.44,0.425,0.40),(0.52,0.505,0.48))
    c=t.mix(t.math('MULTIPLY',t.ramp(v.outputs['Distance'],[(0.42,1.0),(0.50,0.0)]),t.ramp(s1[0],[(0.42,0.0),(0.44,1.0)])),base,t.ramp(s1[1],[(0.0,(0.62,0.60,0.56)),(0.35,(0.30,0.28,0.26)),(0.6,(0.55,0.42,0.31)),(0.85,(0.17,0.17,0.18))],'CONSTANT'))
    c=t.mix(t.math('MULTIPLY',t.ramp(v2.outputs['Distance'],[(0.40,0.8),(0.52,0.0)]),t.ramp(s2[0],[(0.55,0.0),(0.57,1.0)])),c,t.ramp(s2[1],[(0.0,(0.66,0.64,0.60)),(0.5,(0.24,0.23,0.22))],'CONSTANT'))
    x,y,z=t.add('ShaderNodeSeparateXYZ',dict(Vector=co)).outputs
    def joint(q): f=t.math('FRACT',t.math('ADD',t.math('MULTIPLY',q,1/1.2),100.5)); return t.math('LESS_THAN',t.math('ABSOLUTE',t.math('SUBTRACT',f,0.5)),0.0022)
    j=t.math('MAXIMUM',joint(x),joint(y)); c=t.mix(j,c,(0.36,0.29,0.17))
    dirt=t.noise(co,0.9,5,0.65); r=t.math('ADD',t.math('MULTIPLY',dirt,0.16),0.085); r=t.math('ADD',r,t.math('MULTIPLY',t.ramp(t.noise(co,7.0,5,0.7,0.6),[(0.45,0.0),(0.75,1.0)]),0.09)); r=t.math('ADD',r,t.math('MULTIPLY',j,0.15))
    b=t.bump(t.noise(co,0.55,2,0.5),0.10,0.02)
    t.surf(t.add('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':r,'Specular IOR Level':0.55,'Normal':b})); return m
def metal(name,col=(0.62,0.62,0.63),rough=0.28,brush=True):
    m=mat(name); t=NT(m); co=t.add('ShaderNodeTexCoord').outputs['Object']; r=t.math('ADD',t.math('MULTIPLY',t.noise(co,14.0,4,0.6),0.14),rough-0.07); t.surf(t.add('ShaderNodeBsdfPrincipled',{'Base Color':tuple(col)+(1,),'Metallic':1.0,'Roughness':r})); return m
def paint_(name,col,rough=0.45,var=0.06):
    m=mat(name); t=NT(m); co=t.add('ShaderNodeTexCoord').outputs['Object']; n=t.noise(co,0.8,4,0.6); c=t.mix(n,tuple(v*(1-var) for v in col),tuple(min(1,v*(1+var)) for v in col)); t.surf(t.add('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':t.math('ADD',t.math('MULTIPLY',t.noise(co,3.0,4,0.6),0.12),rough-0.06)})); return m
def glass(name,tint=(0.96,0.985,0.98),rough=0.0,refl=1.0):
    """thin architectural glass: straight-through light plus a mirror reflection, no refraction noise"""
    m=mat(name); t=NT(m); tr=t.add('ShaderNodeBsdfTransparent',{'Color':tuple(tint)+(1,)}); gl=t.add('ShaderNodeBsdfGlossy',{'Roughness':max(rough,0.01),'Color':(1,1,1,1)}); fr=t.add('ShaderNodeFresnel',dict(IOR=1.45)); lp=t.add('ShaderNodeLightPath')
    k=t.math('MULTIPLY',t.math('MULTIPLY',fr,refl),t.math('SUBTRACT',1.0,t.math('MAXIMUM',lp.outputs['Is Shadow Ray'],lp.outputs['Is Diffuse Ray']))); mx=t.add('ShaderNodeMixShader'); t.set(mx,0,k); t.l.new(tr.outputs[0],mx.inputs[1]); t.l.new(gl.outputs[0],mx.inputs[2]); t.surf(mx); return m
def frosted(col=(0.90,0.94,0.96)):
    """frosted film: lets light and shapes through softly"""
    m=mat('frost'); t=NT(m); a=t.add('ShaderNodeBsdfTranslucent',{'Color':tuple(col)+(1,)}); b=t.add('ShaderNodeBsdfRefraction',{'Color':tuple(col)+(1,),'Roughness':0.42,'IOR':1.08}); c=t.add('ShaderNodeBsdfDiffuse',{'Color':(0.75,0.80,0.83,1)}); g=t.add('ShaderNodeBsdfGlossy',{'Roughness':0.25})
    m1=t.add('ShaderNodeMixShader'); m1.inputs[0].default_value=0.62; t.l.new(a.outputs[0],m1.inputs[1]); t.l.new(b.outputs[0],m1.inputs[2]); m2=t.add('ShaderNodeMixShader'); m2.inputs[0].default_value=0.14; t.l.new(m1.outputs[0],m2.inputs[1]); t.l.new(c.outputs[0],m2.inputs[2]); m3=t.add('ShaderNodeMixShader'); m3.inputs[0].default_value=0.05; t.l.new(m2.outputs[0],m3.inputs[1]); t.l.new(g.outputs[0],m3.inputs[2]); t.surf(m3); return m
# ---------- sky and outside
def lerp(a,b,t): return tuple(x+(y-x)*t for x,y in zip(a,b))
SUN_AZ=math.radians(180-9)          # seen from the origin: towards -x, a little to the door side
def sky(dawn,strength=1.0):
    w=bpy.data.worlds.new('sky'); w.use_nodes=True; nt=w.node_tree; nt.nodes.clear(); t=NT.__new__(NT); t.m=w; t.t=nt; t.n=nt.nodes; t.l=nt.links; t.out=t.n.new('ShaderNodeOutputWorld')
    d=t.add('ShaderNodeTexCoord').outputs['Generated']; x,y,z=t.add('ShaderNodeSeparateXYZ',dict(Vector=d)).outputs
    s=Vector((math.cos(SUN_AZ),math.sin(SUN_AZ),0.0)); k=t.math('ADD',t.math('MULTIPLY',x,s.x),t.math('MULTIPLY',y,s.y)); near=t.math('POWER',t.math('MAXIMUM',k,0.0),3.0)
    zen=lerp((0.010,0.018,0.050),(0.10,0.17,0.33),dawn); mid=lerp((0.022,0.042,0.105),(0.30,0.36,0.47),dawn); lo=lerp((0.055,0.075,0.14),(0.92,0.56,0.33),dawn); hot=lerp((0.16,0.10,0.11),(1.55,0.80,0.30),dawn)
    base=t.ramp(z,[(0.0,lo),(0.10,lerp(lo,mid,0.55)),(0.26,mid),(0.75,zen)],'EASE'); glow=t.math('MULTIPLY',near,t.ramp(z,[(0.0,1.0),(0.06,0.72),(0.20,0.18),(0.40,0.0)])); c=t.mix(glow,base,hot)
    # thin cloud bands, lit from beneath near the sun
    cv=t.add('ShaderNodeCombineXYZ',dict(X=t.math('MULTIPLY',x,2.2),Y=t.math('MULTIPLY',y,2.2),Z=t.math('MULTIPLY',z,17.0))); n=t.noise(cv,1.7,7,0.62,0.35); cl=t.math('MULTIPLY',t.ramp(n,[(0.49,0.0),(0.66,1.0)]),t.ramp(z,[(0.015,0.0),(0.07,1.0),(0.34,0.55),(0.55,0.0)]))
    cc=t.mix(near,lerp((0.035,0.045,0.085),(0.50,0.42,0.46),dawn),lerp((0.20,0.12,0.13),(1.9,0.86,0.42),dawn)); c=t.mix(t.math('MULTIPLY',cl,0.72),c,cc)
    b=t.add('ShaderNodeBackground',dict(Color=c,Strength=strength)); t.l.new(b.outputs[0],t.out.inputs['Surface']); bpy.context.scene.world=w
    # the world lights the hall only through the windows: help the sampler a little
    w.cycles.sampling_method='AUTOMATIC'; return w
def sun(elev,power,col,az=SUN_AZ,size=0.9):
    l=bpy.data.lights.new('sun','SUN'); o=link(bpy.data.objects.new('sun',l)); l.energy=power; l.color=col; l.angle=math.radians(size); d=Vector((math.cos(az)*math.cos(elev),math.sin(az)*math.cos(elev),math.sin(elev))); o.rotation_euler=d.to_track_quat('Z','Y').to_euler(); return o
def aircraft(loc,yaw,m,mw,s=1.0):
    """parked airliner, side on"""
    L=34.0; R=1.95; U=[(0,0.05),(0.012,0.35),(0.04,0.68),(0.09,0.92),(0.15,1.0),(0.66,1.0),(0.80,0.80),(0.92,0.42),(1.0,0.12)]; n=28; V=[];F=[]
    for i,(u,r) in enumerate(U):
        z=0.0 if u<0.6 else 1.35*((u-0.6)/0.4)**1.7; z-=0.25*(1-min(1,u/0.09))**2 if u<0.09 else 0
        for j in range(n): a=2*math.pi*j/n; V.append((u*L,math.cos(a)*R*r,z+math.sin(a)*R*r))
    for i in range(len(U)-1):
        for j in range(n): F.append((i*n+j,(i+1)*n+j,(i+1)*n+(j+1)%n,i*n+(j+1)%n))
    objs=[mesh('fus',np.array(V),np.array(F),m)]; objs[0].modifiers.new('s','SUBSURF').render_levels=1
    def slab(P,t0,ax):
        P=np.array(P,float); d=np.zeros(3); d[ax]=t0; k=len(P); V=np.vstack([P-d,P+d]); return V,[tuple(range(k))[::-1],tuple(range(k,2*k))]+[(i,(i+1)%k,(i+1)%k+k,i+k) for i in range(k)]
    for P,t0,ax,mm in (([(27.5,0,1.7),(31.0,0,1.9),(35.2,0,7.9),(32.9,0,7.9)],0.13,1,m),([(13.0,1.5,-0.9),(18.5,1.5,-0.9),(23.0,16.5,0.6),(21.0,16.5,0.6)],0.16,2,m),([(13.0,-1.5,-0.9),(18.5,-1.5,-0.9),(23.0,-16.5,0.6),(21.0,-16.5,0.6)],0.16,2,m),([(30.5,0.6,1.2),(33.4,0.6,1.3),(35.6,6.2,1.7),(34.0,6.2,1.7)],0.08,2,m),([(30.5,-0.6,1.2),(33.4,-0.6,1.3),(35.6,-6.2,1.7),(34.0,-6.2,1.7)],0.08,2,m)):
        V2,F2=slab(P,t0,ax); me=bpy.data.meshes.new('w'); me.from_pydata([tuple(v) for v in V2],[],F2); me.materials.append(mm); objs.append(link(bpy.data.objects.new('wing',me)))
    for sy in (5.4,-5.4):
        a=np.linspace(0,2*np.pi,24,endpoint=False); V=[];F=[]
        for i,(x,r) in enumerate(((12.2,0.80),(12.5,0.98),(14.2,1.0),(16.2,0.62))):
            for b in a: V.append((x,sy+math.cos(b)*r,-1.95+math.sin(b)*r))
        for i in range(3):
            for j in range(24): F.append((i*24+j,(i+1)*24+j,(i+1)*24+(j+1)%24,i*24+(j+1)%24))
        objs.append(mesh('eng',np.array(V),np.array(F),m))
    wx=[u for u in np.arange(5.0,26.5,0.86)]; objs.append(boxes('windows',[(u,sy*(R-0.03),0.42,0.24,0.12,0.36) for u in wx for sy in (1,-1)],mw)); objs.append(boxes('gear',[(4.6,0,-2.6,0.35,0.3,1.6),(17.6,1.9,-2.6,0.5,0.5,1.6),(17.6,-1.9,-2.6,0.5,0.5,1.6)],m))
    e=bpy.data.objects.new('plane',None); link(e); e.location=loc; e.rotation_euler=(0,0,yaw); e.scale=(s,)*3
    for o in objs: o.parent=e
    return e
def outside(dawn):
    ap=mat('apron'); t=NT(ap); co=t.add('ShaderNodeTexCoord').outputs['Object']; n=t.noise(co,0.09,5,0.6,0.5); c=t.mix(n,(0.055,0.058,0.066),(0.10,0.10,0.105)); r=t.ramp(n,[(0.42,0.10),(0.60,0.55)]); t.surf(t.add('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':r}))
    mesh('apron',np.array([(-600,-500,-.18),(-9.4,-500,-.18),(-9.4,500,-.18),(-600,500,-.18)]),np.array([[0,1,2,3]]),ap)
    body=principled('plane',(0.62,0.64,0.68),0.32); lit=emis('cabin',(1.0,0.83,0.58),lerp((2.6,),(1.3,),dawn)[0]); aircraft((-62.0,-20.5,3.65),math.radians(82),body,lit); aircraft((-150.0,58.0,3.65),math.radians(70),body,lit)
    dk=principled('far',(0.020,0.024,0.034),0.9); r=np.random.default_rng(4); B=[]
    for i in range(26): y=-300+i*24+r.uniform(-6,6); h=r.uniform(4,11); B.append((-330+r.uniform(-25,25),y,h/2,18,r.uniform(12,34),h))
    B+=[(-300,96,17,7,7,34),(-300,96,36,13,13,5)]; boxes('terminal',B,dk)
    y=np.linspace(-600,600,160); h=9+7*np.sin(y/85.0+1)+4*np.sin(y/31.0)+r.normal(0,.5,160); V=np.vstack([np.c_[np.full(160,-560.0),y,np.full(160,-1.0)],np.c_[np.full(160,-560.0),y,h+8]]); mesh('hills',V,np.array([(i,i+1,i+161,i+160) for i in range(159)]),principled('hill',lerp((0.012,0.016,0.028),(0.16,0.13,0.15),dawn),1.0))
    # apron lamps and small lights
    lm=emis('lamp',(1.0,0.80,0.50),60*(1-0.75*dawn)); lb=emis('taxi',(0.10,0.25,1.0),30*(1-0.6*dawn)); red=emis('red',(1.0,0.06,0.03),50*(1-0.5*dawn)); P=[];Q=[]
    for y,x in ((-70,-95),(-28,-110),(22,-100),(64,-108),(110,-120)): P.append((x,y,15,1.6,1.6,0.25)); Q.append((x,y,7.5,0.22,0.22,15))
    boxes('lampheads',P,lm); boxes('masts',Q,dk); boxes('taxi',[(-52-3*(i%2),-90+i*9.5,0.0,0.16,0.16,0.22) for i in range(22)],lb); boxes('redl',[(-300,96,39,0.9,0.9,0.9),(-66.5,14.2,11.8,0.35,0.35,0.35)],red)
# ---------- inside
def seats(x,y,yaw,n,mf,ms):
    """beam seating: n shells facing local -y"""
    B=[];S=[];T=[];w=0.60
    for i in range(n):
        cx=(i-(n-1)/2)*w; g=np.linspace(0,1,14); prof=[(-0.24+0.44*u,0.435-0.035*math.sin(u*math.pi)+0.0*u) for u in g]+[(0.20+0.06*math.sin(u*1.4)+0.10*u,0.435+0.02+0.44*u) for u in g[1:]]
        S.append((cx,prof)); T+= [bend([(cx-0.29,-0.17,0.40),(cx-0.29,-0.17,0.635),(cx-0.29,0.17,0.635),(cx-0.29,0.17,0.40)],0.05)]
    T.append(bend([(n/2*w-0.01,-0.17,0.40),(n/2*w-0.01,-0.17,0.635),(n/2*w-0.01,0.17,0.635),(n/2*w-0.01,0.17,0.40)],0.05))
    for q in (-(n-1)/2*w*0.72,(n-1)/2*w*0.72): T+= [bend([(q,-0.30,0.02),(q,-0.02,0.10),(q,0.0,0.36)],0.10),bend([(q,0.30,0.02),(q,0.02,0.10),(q,0.0,0.36)],0.10)]
    V=[];F=[];o=0; W=0.525; k=9
    for cx,prof in S:
        for a,z in prof:
            for j in range(k): u=j/(k-1)*2-1; V.append((cx+u*W/2,a-0.012*abs(u)**3,z+0.030*abs(u)**3))
        m=len(prof)
        for i in range(m-1):
            for j in range(k-1): F.append((o+i*k+j,o+i*k+j+1,o+(i+1)*k+j+1,o+(i+1)*k+j))
        o+=m*k
    c,s=math.cos(yaw),math.sin(yaw); R=np.array([[c,-s,0],[s,c,0],[0,0,1]]); off=np.array([x,y,0]); sh=mesh('seat',np.array(V)@R.T+off,np.array(F),ms); md=sh.modifiers.new('t','SOLIDIFY'); md.thickness=0.028; md=sh.modifiers.new('s','SUBSURF'); md.levels=md.render_levels=1
    tubes('sframe',[np.asarray(t)@R.T+off for t in T]+[np.array([[-(n/2)*w+0.03,0,0.375],[0,0,0.375],[(n/2)*w-0.03,0,0.375]])@R.T+off],0.0155,mf)
def leafy(x,y,m_leaf,m_pot,m_stem,h=2.3,seed=0):
    r=np.random.default_rng(seed); a=np.linspace(0,2*np.pi,40,endpoint=False); V=[];F=[]
    for rr,z in ((0.27,0.0),(0.31,0.05),(0.33,0.62),(0.30,0.62),(0.29,0.55),(0.0,0.55)):
        for b in a: V.append((x+rr*math.cos(b),y+rr*math.sin(b),z))
    for i in range(5):
        for j in range(40): F.append((i*40+j,i*40+(j+1)%40,(i+1)*40+(j+1)%40,(i+1)*40+j))
    mesh('pot',np.array(V),np.array(F),m_pot); ST=[];LV=[];LF=[];o=0
    for s in range(7):
        az=r.uniform(0,6.28); lean=r.uniform(0.10,0.42); H=h*r.uniform(0.62,1.0); u=np.linspace(0,1,12); P=np.c_[x+0.06*math.cos(az)+lean*math.cos(az)*u**1.6,y+0.06*math.sin(az)+lean*math.sin(az)*u**1.6,0.55+(H-0.55)*u]; ST.append(P)
        for k in range(34):
            v=r.uniform(0.25,1.0); i=min(int(v*11),10); p=P[i]; d=np.array([math.cos(q:=r.uniform(0,6.28)),math.sin(q),r.uniform(-0.35,0.35)]); L=r.uniform(0.13,0.24); sd=np.cross(d,(0,0,1)); sd/=np.linalg.norm(sd); W=L*0.24
            for t,wd,dz in ((0.12,0.02,0),(0.38,1,0.02),(0.70,0.8,0.0),(1.0,0.03,-0.05)): c=p+d*L*t+np.array([0,0,dz*L*3]); LV+= [c-sd*W*wd,c+np.array([0,0,-0.012]),c+sd*W*wd]
            for j in range(3): b=o+j*3; LF+= [(b,b+1,b+4,b+3),(b+1,b+2,b+5,b+4)]
            o+=12
    tubes('stem',ST,0.010,m_stem,8); mesh('leaves',np.array(LV),np.array(LF),m_leaf)
class Hall:
    def __init__(s,dawn=0.5,doors=0.0,detail=1,lamps=1.0,board=None,outside_=True):
        s.dawn=dawn; M=s.M={}; M['floor']=terrazzo(); M['steel']=metal('steel'); M['dark']=metal('darkalu',(0.10,0.105,0.115),0.42); M['wall']=paint_('wall',(0.60,0.60,0.59),0.55); M['panel']=paint_('panel',(0.46,0.40,0.32),0.42,0.10); M['white']=paint_('white',(0.72,0.72,0.71),0.5,0.03); M['ceil']=paint_('ceil',(0.055,0.058,0.064),0.8); M['black']=principled('black',(0.012,0.012,0.014),0.35); M['col']=paint_('col',(0.63,0.62,0.60),0.38,0.05); M['glass']=glass('pane'); M['frost']=frosted(); M['rail']=metal('rail',(0.70,0.70,0.70),0.17); M['yellow']=emis('ysign',(1.0,0.66,0.06),2.6); M['wsign']=emis('wsign',(1,1,1),2.6); M['seat']=paint_('seat',(0.035,0.04,0.05),0.45); M['smoke']=glass('smoke',(0.42,0.46,0.48),0.0,1.4)
        sky(dawn); 
        if outside_: outside(dawn)
        mesh('floor',np.array([(X0,Y0,0),(X1,Y0,0),(X1,Y1+9,0),(X0,Y1+9,0)]),np.array([[0,1,2,3]]),M['floor']); s.shell(); s.portal(doors); s.barriers(); s.lights(lamps)
        if detail: s.dress()
        s.board(board)
    def shell(s):
        M=s.M; ys=np.arange(Y0,Y1+0.01,2.3)
        boxes('mull',[(X0,y,HT/2,0.20,0.065,HT) for y in ys]+[(X0,(Y0+Y1)/2,z,0.16,Y1-Y0,0.07) for z in (0.06,2.55,4.9,HT-0.03)],M['dark'],0.004); mesh('panes',np.array([(X0,Y0,0),(X0,Y1,0),(X0,Y1,HT),(X0,Y0,HT)]),np.array([[0,1,2,3]]),M['glass'],smooth=False)
        boxes('ledge',[(X0+0.13,(Y0+Y1)/2,0.05,0.30,Y1-Y0,0.10)],M['dark'],0.006)
        # ceiling: dark void, white blades, light lines come later
        mesh('soffit',np.array([(X0,Y0,HT+0.6),(X1,Y0,HT+0.6),(X1,Y1,HT+0.6),(X0,Y1,HT+0.6)]),np.array([[0,1,2,3]]),M['ceil']); boxes('blades',[(x,(Y0+Y1)/2,HT+0.14,0.045,Y1-Y0,0.26) for x in np.arange(X0+0.3,X1,0.42)],M['white'])
        boxes('beamtop',[(X0+0.1,(Y0+Y1)/2,HT+0.35,0.4,Y1-Y0,0.7)],M['white'])
        # right wall with timber panels, back wall
        boxes('wallR',[(X1+0.1,(Y0+Y1)/2,HT/2+0.3,0.2,Y1-Y0,HT+0.6)],M['wall']); boxes('ribs',[(X1-0.03,y,1.35,0.06,0.05,2.7) for y in np.arange(Y0+0.2,Y1,0.16)],M['panel']); boxes('skirtR',[(X1-0.02,(Y0+Y1)/2,0.06,0.05,Y1-Y0,0.12)],M['dark'])
        boxes('back',[(-5.5,Y0,HT/2+.3,7.0,0.2,HT+.6),(8.0,Y0,HT/2+.3,10.0,0.2,HT+.6),(0.5,Y0,5.2,5.0,0.2,4.2)],M['wall']); boxes('exit',[(x,Y0,1.55,0.08,0.14,3.1) for x in (-2.0,-0.75,0.5,1.75,3.0)]+[(0.5,Y0,3.1,5.0,0.14,0.10)],M['dark'])
        # columns
        n=48; a=np.linspace(0,2*np.pi,n,endpoint=False); V=[];F=[];o=0
        for x,y in [(-6.3,q) for q in (-19.0,-12.2,-5.4,5.0)]+[(8.6,q) for q in (-15.0,-7.5,0.8)]:
            for r,z in ((0.40,0.0),(0.40,0.10),(0.36,0.11),(0.36,HT+0.6)): V+= [(x+r*math.cos(b),y+r*math.sin(b),z) for b in a]
            for i in range(3): F+= [(o+i*n+j,o+i*n+(j+1)%n,o+(i+1)*n+(j+1)%n,o+(i+1)*n+j) for j in range(n)]
            o+=4*n
        c=mesh('columns',np.array(V),np.array(F),M['col'],smooth=False); c.data.polygons.foreach_set('use_smooth',np.ones(len(F),bool)); c.modifiers.new('e','EDGE_SPLIT').split_angle=0.6
    def portal(s,op):
        M=s.M; w=1.65; h=2.55; W2=2.35; y=Y1
        # wall around the opening, clad in large panels
        P=[]; 
        for x0,x1 in [(X0,-6.6),(-6.6,-W2),(W2,5.2),(5.2,9.1),(9.1,X1)]: P.append(((x0+x1)/2,y+0.1,(HT+.6)/2,x1-x0-0.012,0.2,HT+.6))
        P.append((0,y+0.1,(3.35+HT+.6)/2,2*W2-0.012,0.2,HT+.6-3.35)); boxes('doorwall',P,M['wall'],0.004)
        # projecting frame
        boxes('frame',[(-W2-0.02,y-0.28,1.72,0.22,0.95,3.44),(W2+0.02,y-0.28,1.72,0.22,0.95,3.44),(0,y-0.28,3.33,2*W2+0.26,0.95,0.24)],M['dark'],0.008)
        # overhead light in the frame
        boxes('glow',[(0,y-0.28,3.20,2*W2-0.35,0.10,0.015)],emis('glow',(0.95,0.98,1.0),9)); area((0,y-0.28,3.17),(0,y-0.28,0),2*W2-0.4,38,(0.93,0.97,1.0),sy=0.10,spread=2.4)
        # fixed side glass, header, then the two leaves
        boxes('hdr',[(0,y-0.02,h+0.07,2*W2-0.2,0.16,0.14)],M['steel'],0.005); boxes('fan',[(0,y,(h+0.14+3.21)/2,2*W2-0.2,0.02,3.21-h-0.14)],M['frost'])
        s.leaves(op)
        # the corridor beyond: bright, cold, long
        cw=paint_('corr',(0.78,0.80,0.82),0.45,0.02); Yb=y+9
        mesh('cw',np.array([(-2.9,y+.2,0),(-2.9,Yb,0),(-2.9,Yb,3.0),(-2.9,y+.2,3.0),(2.9,y+.2,0),(2.9,Yb,0),(2.9,Yb,3.0),(2.9,y+.2,3.0)]),np.array([[0,1,2,3],[4,7,6,5],[3,2,6,7],[1,5,6,2]]),cw,smooth=False)
        boxes('ctube',[(x,yy,2.97,0.16,1.5,0.02) for x in (-1.2,1.2) for yy in np.arange(y+1.2,Yb,1.9)],emis('tube',(0.86,0.94,1.0),14)); area((0,y+4.8,2.9),(0,y+4.8,0),4.6,150,(0.86,0.94,1.0),sy=7.5); area((0,y+7.6,1.5),(0,0,1.3),4.4,60,(0.88,0.95,1.0),sy=2.4)
        # signs
        boxes('signbox',[(0,y-0.42,4.05,5.4,0.22,0.86)],M['black'],0.02); text('ARRIVALS',(0.36,y-0.535,4.05),0.62,M['yellow'],ext=0.002,space=1.06); s.planeicon((-2.12,y-0.535,4.05),0.27,M['yellow'])
        text('NO RE-ENTRY',(-W2+0.02-0.0,y-0.762,1.0),0.001,M['wsign'])
    def arrow(s,c,r,ang,m,sd=1):
        P=np.array([(0,1),(.75,.15),(.45,.0),(.14,.35),(.14,-1),(-.14,-1),(-.14,.35),(-.45,.0),(-.75,.15)])*r; a=math.radians(ang); V=[(c[0]+sd*(x*math.cos(a)-y*math.sin(a)),c[1],c[2]+x*math.sin(a)+y*math.cos(a)) for x,y in P]; me=bpy.data.meshes.new('ar'); me.from_pydata(V,[],[tuple(range(9))]); me.materials.append(m); link(bpy.data.objects.new('ar',me))
    def leaves(s,op):
        M=s.M; w=1.65; h=2.55; W2=2.35; y=Y1
        for sd in (-1,1):
            x0,x1=sd*(W2-0.10),sd*w; boxes('side',[((x0+x1)/2,y+0.03,h/2,abs(x0-x1),0.016,h)],M['frost']); cx=sd*(w/2+op*(w-0.12)); 
            boxes('leaf',[(cx,y-0.03,h/2,w-0.10,0.014,h-0.12)],M['frost']); f=0.05; boxes('stile',[(cx-(w-f)/2,y-0.03,h/2,f,0.045,h),(cx+(w-f)/2,y-0.03,h/2,f,0.045,h),(cx,y-0.03,0.05,w,0.045,0.10),(cx,y-0.03,h-0.04,w,0.045,0.08)],M['steel'],0.004)
            boxes('dots',[(cx-(w/2-0.12)+i*0.082,y-0.040,1.42,0.030,0.002,0.030) for i in range(int((w-0.2)/0.082))],M['wsign'])
    def planeicon(s,c,r,m):
        P=[(0,1.0),(.10,.82),(.12,.35),(.92,-.18),(.92,-.38),(.12,-.12),(.09,-.62),(.36,-.84),(.36,-.98),(0,-.88)]; P=P+[(-x,y) for x,y in P[::-1][1:-1]]; a=math.radians(-35); V=[(c[0]+r*(x*math.cos(a)-y*math.sin(a)),c[1],c[2]+r*(x*math.sin(a)+y*math.cos(a))) for x,y in P]; me=bpy.data.meshes.new('pl'); me.from_pydata(V,[],[tuple(range(len(V)))]); me.materials.append(m); link(bpy.data.objects.new('pl',me))
    def barriers(s):
        M=s.M; T=[];U=[];G=[]
        for sd in (-1,1):
            x=sd*2.55; y0,y1=3.3,Y1-0.75; T.append(bend([(x,y1,1.02),(x,y0,1.02),(x,y0-0.0,0.02)],0.16,10)); T.append(np.array([(x,y1,0.55),(x,(y0+y1)/2,0.55),(x,y0,0.55)])); 
            for y in np.linspace(y0,y1,5)[1:]: U.append(np.array([(x,y,0.0),(x,y,0.5),(x,y,1.0)]))
            ys=np.linspace(y0,y1,5)
            for a,b in zip(ys[:-1],ys[1:]): G.append((x,(a+b)/2,0.32,0.010,b-a-0.10,0.40)); G.append((x,(a+b)/2,0.79,0.010,b-a-0.10,0.36))
        tubes('rails',T,0.024,M['rail'],18); tubes('posts',U,0.019,M['rail'],14); boxes('railglass',G,M['smoke']); boxes('feet',[(p[0][0],p[0][1],0.006,0.12,0.12,0.012) for p in U],M['rail'])
    def lights(s,k):
        M=s.M; d=s.dawn; e=emis('line',(1.0,0.965,0.90),11*k)
        for x in (-4.9,0.0,4.9,9.8):
            boxes('line',[(x,-6.8,HT+0.02,0.09,33.5,0.02)],e)
            for y in (-19,-10.5,-2,6): area((x,y,HT-0.02),(x,y,0),0.25,72*k,(1.0,0.955,0.885),sy=8.0,spread=2.6)
    def dress(s):
        M=s.M; seats(-6.9,-1.2 if 0 else 1.2,-math.pi/2,4,M['rail'],M['seat']) if 0 else None
        for x,y,yw,n in ((-7.6,8.1,-math.pi/2,4),(-7.6,-8.8,-math.pi/2,5),(-7.6,-15.6,-math.pi/2,5),(6.2,-9.0,math.pi/2,4),(6.95,-9.0,-math.pi/2,4),(6.2,-13.0,math.pi/2,4),(6.95,-13.0,-math.pi/2,4)): seats(x,y,yw,n,M['rail'],M['seat'])
        lf=mat('leaf'); t=NT(lf); inf=t.add('ShaderNodeObjectInfo'); co=t.add('ShaderNodeTexCoord').outputs['Object']; c=t.mix(t.noise(co,5,3),(0.020,0.055,0.018),(0.055,0.120,0.030)); t.surf(t.add('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':0.38,'Transmission Weight':0.0})); pt=paint_('pot',(0.58,0.57,0.55),0.5); st=principled('stem',(0.10,0.07,0.045),0.8)
        for i,(x,y,h) in enumerate(((-7.9,3.3,2.3),(-7.9,-3.4,2.6),(12.2,4.6,2.4),(3.3,9.7,2.1),(12.1,-4.4,2.5))): leafy(x,y,lf,pt,st,h,i)
        # kiosk on the right wall: shutter half down, warm light within, counter
        wm=emis('warm',(1.0,0.62,0.28),5.0); kx=X1-0.55; ky=-0.4; kd=paint_('kiosk',(0.055,0.10,0.095),0.5); boxes('kiosk',[(kx,ky-2.3,1.45,1.1,0.12,2.9),(kx,ky+2.3,1.45,1.1,0.12,2.9),(kx,ky,2.72,1.1,4.6,0.36),(kx-0.42,ky,0.53,0.30,4.5,1.06)],kd,0.01); boxes('ktop',[(kx-0.44,ky,1.08,0.46,4.56,0.05)],paint_('oak',(0.34,0.21,0.115),0.4,0.2),0.008)
        boxes('kback',[(X1-0.06,ky,1.7,0.04,4.4,1.5)],paint_('kb',(0.35,0.20,0.10),0.6)); boxes('kshelf',[(X1-0.18,ky,z,0.24,4.2,0.03) for z in (1.45,1.95)],M['white']); r=np.random.default_rng(8); boxes('cups',[(X1-0.18,ky-2+i*0.17,z+0.07,0.075,0.075,r.uniform(0.09,0.16)) for i in range(24) for z in (1.46,1.96)],paint_('cup',(0.70,0.66,0.58),0.35,0.25),0.006); boxes('kstrip',[(X1-0.30,ky,2.50,0.05,4.2,0.03)],wm); area((X1-0.45,ky,2.48),(X1-0.5,ky,0),0.2,34,(1.0,0.66,0.34),sy=4.2); text('kaffi',(kx-0.565,ky,2.72),0.30,M['wsign'],rot=(math.pi/2,0,-math.pi/2),font='/System/Library/Fonts/Supplemental/Futura.ttc')
        # vending machine, bins, posters, a clock, a phone-shaped info totem
        boxes('vend',[(X1-0.45,6.6,0.98,0.8,1.0,1.92)],M['black'],0.02); boxes('vlit',[(X1-0.86,6.45,1.18,0.01,0.62,1.25)],emis('vl',(0.75,0.90,1.0),2.2)); 
        for i,(x,y) in enumerate(((3.2,2.1) if 0 else (4.6,9.6),(-7.8,-5.2),(8.6,-9.6))): boxes('bin',[(x,y,0.48,0.42,0.42,0.96)],M['steel'],0.02); boxes('binlid',[(x,y,0.90,0.30,0.43,0.12)],M['black'])
        for i,(y,ca,cb,cc) in enumerate(((3.4,(0.80,0.30,0.10),(0.95,0.72,0.35),(0.06,0.10,0.16)),(-5.6,(0.05,0.22,0.30),(0.75,0.84,0.80),(0.90,0.45,0.20)),(-8.4,(0.55,0.10,0.12),(0.95,0.80,0.62),(0.10,0.08,0.15)))): s.poster(X1-0.075,y,1.75,ca,cb,cc,i)
        # overhead direction sign down the hall
        boxes('osign',[(4.4,-7.0,3.45,3.4,0.14,0.52)],M['black'],0.01); text('Exit    Taxi  Bus  Train',(4.4,-7.08,3.45),0.24,M['yellow']); s.arrow((3.22,-7.08,3.45),0.10,-90,M['yellow']); text('Arrivals',(4.25,-6.92,3.45),0.26,M['yellow'],rot=(math.pi/2,0,math.pi)); s.arrow((5.4,-6.92,3.45),0.10,0,M['yellow'],-1); tubes('srod',[[(3.0,-7,3.7),(3.0,-7,5),(3.0,-7,HT)],[(5.8,-7,3.7),(5.8,-7,5),(5.8,-7,HT)]],0.012,M['dark'])
        s.clock(-4.4,Y1-0.06,4.05,0.46)
        # luggage trolleys nested by the wall
        T=[]
        for i in range(5):
            y=9.45; x=5.9+i*0.24; T+= [bend([(x,y-0.28,1.0),(x+0.12,y-0.28,0.22),(x+0.75,y-0.25,0.20)],0.08),bend([(x,y+0.28,1.0),(x+0.12,y+0.28,0.22),(x+0.75,y+0.25,0.20)],0.08),bend([(x,y-0.28,1.0),(x-0.02,y,1.02),(x,y+0.28,1.0)],0.02),bend([(x+0.08,y-0.28,0.48),(x+0.10,y,0.48),(x+0.08,y+0.28,0.48)],0.02),bend([(x+0.75,y-0.25,0.20),(x+0.78,y,0.20),(x+0.75,y+0.25,0.20)],0.02)]
        tubes('trolley',T,0.014,M['rail'],10); boxes('tw',[(5.9+i*0.24+dx,9.45+dy,0.07,0.13,0.035,0.13) for i in range(5) for dx in (0.12,0.72) for dy in (-0.26,0.26)],M['black'],0.02)
    def poster(s,x,y,z,ca,cb,cc,k):
        m=mat(f'poster{k}'); t=NT(m); co=t.add('ShaderNodeTexCoord').outputs['Generated']; _,u,v=t.add('ShaderNodeSeparateXYZ',dict(Vector=co)).outputs; hill=t.math('ADD',t.math('MULTIPLY',t.math('SINE',t.math('ADD',t.math('MULTIPLY',u,5.0+k*2),k*1.7)),0.07),0.33+0.04*k); d=t.math('SQRT',t.math('ADD',t.math('POWER',t.math('SUBTRACT',u,0.62-0.14*k),2.0),t.math('POWER',t.math('MULTIPLY',t.math('SUBTRACT',v,0.60),1.45),2.0)))
        c=t.mix(t.ramp(v,[(0.25,cb),(1.0,ca)]),cb,ca); c=t.ramp(v,[(0.30,cb),(1.0,ca)]); c=t.mix(t.math('LESS_THAN',d,0.15),c,(0.98,0.90,0.70)); c=t.mix(t.math('LESS_THAN',v,hill),c,cc); c=t.mix(t.math('LESS_THAN',v,0.10),c,(0.90,0.88,0.82)); t.surf(t.add('ShaderNodeBsdfPrincipled',{'Base Color':c,'Roughness':0.25,'Emission Color':c,'Emission Strength':0.35})); boxes('poster',[(x,y,z,0.03,1.15,1.7)],m); boxes('pframe',[(x-0.005,y-0.60,z,0.05,0.05,1.8),(x-0.005,y+0.60,z,0.05,0.05,1.8),(x-0.005,y,z+0.875,0.05,1.25,0.05),(x-0.005,y,z-0.875,0.05,1.25,0.05)],s.M['dark'])
    def clock(s,x,y,z,r,hm=(6,12)):
        M=s.M; a=np.linspace(0,2*np.pi,64,endpoint=False); f=emis('dial',(1.0,0.97,0.90),0.9)
        def disc(R,yy,m): mesh('disc',np.vstack([[x,yy,z],np.c_[x+R*np.cos(a),np.full(64,yy),z+R*np.sin(a)]]),np.array([(0,1+(i+1)%64,1+i) for i in range(64)]),m)
        disc(r,y-0.05,M['black']); disc(r*0.93,y-0.055,f); B=[]
        def bar(ang,r0,r1,w,yy):
            d=np.array([math.sin(ang),0,math.cos(ang)]); n=np.array([d[2],0,-d[0]]); c=np.array([x,yy,z]); return [c+d*r0-n*w,c+d*r1-n*w,c+d*r1+n*w,c+d*r0+n*w]
        V=[]; 
        for i in range(12): V+=bar(i*math.pi/6,r*0.74,r*0.86,0.009,y-0.060)
        V+=bar((hm[0]+hm[1]/60)*math.pi/6,-0.06*r,r*0.48,0.014,y-0.066); V+=bar(hm[1]*math.pi/30,-0.08*r,r*0.74,0.009,y-0.070); mesh('hands',np.array(V),np.arange(len(V)).reshape(-1,4),M['black'],smooth=False)
    def board(s,rows):
        """split-flap board to the right of the portal"""
        import flap; s.flap=flap.Board(s,rows)
