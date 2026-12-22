"""Loads the house into Blender with procedural materials, blinds, daylight, and lighting moods."""
import bpy, json, numpy as np, math
from bl_util import *
from mathutils import Matrix, Euler
SUN=Vector((.25,-.85,-.43)).normalized()
def G(m): g=N(m); return g
def coords(g,kind='gco'):
    if kind=='gco': return g.n('ShaderNodeAttribute',attribute_name='gco').outputs['Vector']
    return g.n('ShaderNodeTexCoord').outputs[kind]
def scaled(g,v,s,off=(0,0,0)): m=g.n('ShaderNodeMapping'); m.inputs['Scale'].default_value=s; m.inputs['Location'].default_value=off; g.link(v,m.inputs[0]); return m.outputs[0]
def noise(g,v,scale,det=5,rough=.55,dist=0): n=g.n('ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=det; n.inputs['Roughness'].default_value=rough; n.inputs['Distortion'].default_value=dist; g.link(v,n.inputs['Vector']); return n.outputs[0]
def bump(g,h,st=.2,dist=.001,nrm=None): b=g.n('ShaderNodeBump'); b.inputs['Strength'].default_value=st; b.inputs['Distance'].default_value=dist; g.link(h,b.inputs['Height']); 
def bumpn(g,h,st=.2,dist=.001): b=g.n('ShaderNodeBump'); b.inputs['Strength'].default_value=st; b.inputs['Distance'].default_value=dist; g.link(h,b.inputs['Height']); return b.outputs[0]
def P(g,**k):
    b=g.n('ShaderNodeBsdfPrincipled'); g.set(b,**{a.replace('__',' '):v for a,v in k.items()}); return b
def new(name): return bpy.data.materials.new(name)
def wood(name,a,b,c,rough=.38,grain=1.0,coat=.15):
    """long-grained wood: a light, b mid, c dark pore colour"""
    m=new(name); g=N(m); v=coords(g); w=noise(g,scaled(g,v,(1.1,9,9)),2.1*grain,4,.55,.9); f=noise(g,scaled(g,v,(3.5,95,95)),2.2,3,.6); base=g.ramp(w,[(.30,b),(.50,a),(.70,b)]); pores=g.ramp(f,[(.42,(.35,.35,.35)),(.56,(1,1,1))]); col=g.mix(.55,base,pores,'MULTIPLY')
    bs=P(g,Base__Color=col,Specular__IOR__Level=.4,Coat__Weight=coat,Coat__Roughness=.18); g.link(g.ramp(f,[(.35,(rough*1.35,)*3),(.65,(rough*.85,)*3)]),bs.inputs['Roughness']); g.link(bumpn(g,f,.12,.0006),bs.inputs['Normal']); g.out(bs.outputs[0]); return m
def floor():
    m=new('floor'); g=N(m); o=coords(g,'Object'); s=g.n('ShaderNodeSeparateXYZ'); g.link(o,s.inputs[0]); pw,pl=.118,1.55; yy=g.m('DIVIDE',s.outputs[1],pw); row=g.m('FLOOR',yy); rn=g.n('ShaderNodeTexWhiteNoise',noise_dimensions='1D'); g.link(row,rn.inputs['W']); xx=g.m('ADD',g.m('DIVIDE',s.outputs[0],pl),g.m('MULTIPLY',rn.outputs[0],7.3)); cell=g.m('FLOOR',xx); cv=g.n('ShaderNodeCombineXYZ'); g.link(row,cv.inputs[0]); g.link(cell,cv.inputs[1]); wn=g.n('ShaderNodeTexWhiteNoise',noise_dimensions='2D'); g.link(cv.outputs[0],wn.inputs['Vector']); r=wn.outputs[0]
    fy=g.m('ABSOLUTE',g.m('SUBTRACT',g.m('FRACT',yy),.5)); fx=g.m('ABSOLUTE',g.m('SUBTRACT',g.m('FRACT',xx),.5)); gap=g.m('MAXIMUM',g.m('MULTIPLY',g.m('SUBTRACT',fy,.5-.0016/pw),pw/.0016),g.m('MULTIPLY',g.m('SUBTRACT',fx,.5-.0014/pl),pl/.0014)); gp=g.m('MAXIMUM',g.m('MINIMUM',gap,1.0),0.0)
    va=g.n('ShaderNodeVectorMath',operation='ADD'); sh=g.n('ShaderNodeCombineXYZ'); g.link(g.m('MULTIPLY',r,37.0),sh.inputs[0]); g.link(g.m('MULTIPLY',r,91.0),sh.inputs[1]); g.link(o,va.inputs[0]); g.link(sh.outputs[0],va.inputs[1]); v=va.outputs[0]
    w=noise(g,scaled(g,v,(1.0,10,1)),2.4,5,.6,1.1); f=noise(g,scaled(g,v,(4,130,1)),2.0,3,.6); tone=g.ramp(r,[(0,(.185,.095,.046)),(.35,(.255,.140,.070)),(.7,(.215,.110,.052)),(1,(.300,.170,.088))]); gr=g.ramp(w,[(.32,(.62,.58,.54)),(.52,(1.05,1.03,1.0)),(.70,(.70,.66,.62))]); col=g.mix(1.0,tone,gr,'MULTIPLY'); col=g.mix(.5,col,g.ramp(f,[(.40,(.45,.42,.40)),(.55,(1,1,1))]),'MULTIPLY'); col=g.mix(gp,col,(.018,.010,.006))
    wear=noise(g,o,1.6,6,.65); bs=P(g,Base__Color=col,Specular__IOR__Level=.42,Coat__Weight=.22,Coat__Roughness=.14); g.link(g.m('ADD',g.m('MULTIPLY',wear,.26),.20),bs.inputs['Roughness']); g.link(bumpn(g,g.m('SUBTRACT',g.m('MULTIPLY',f,.25),g.m('MULTIPLY',gp,1.0)),.35,.0011),bs.inputs['Normal']); g.out(bs.outputs[0]); return m
def plaster(name,col,b=.10,rough=.85):
    m=new(name); g=N(m); o=coords(g,'Object'); n=noise(g,o,55,5,.6); n2=noise(g,o,1.1,3,.5); c=g.mix(1.0,col,g.ramp(n2,[(.3,(.95,.95,.95)),(.7,(1.04,1.04,1.04))]),'MULTIPLY'); bs=P(g,Base__Color=c,Roughness=rough,Specular__IOR__Level=.25); g.link(bumpn(g,n,b,.0015),bs.inputs['Normal']); g.out(bs.outputs[0]); return m
def fabric(name,col,scale=950,sheen=.35,b=.35,var=.14):
    m=new(name); g=N(m); v=coords(g,'Object'); wv=g.n('ShaderNodeTexWave',wave_type='BANDS',bands_direction='X'); wv.inputs['Scale'].default_value=scale/6.28*2; wv.inputs['Distortion'].default_value=1.4; wv.inputs['Detail Scale'].default_value=2; g.link(v,wv.inputs[0]); wz=g.n('ShaderNodeTexWave',wave_type='BANDS',bands_direction='Z'); wz.inputs['Scale'].default_value=scale/6.28*2; wz.inputs['Distortion'].default_value=1.4; g.link(v,wz.inputs[0]); wy=g.n('ShaderNodeTexWave',wave_type='BANDS',bands_direction='Y'); wy.inputs['Scale'].default_value=scale/6.28*2; g.link(v,wy.inputs[0])
    h=g.m('MULTIPLY',g.m('ADD',g.m('ADD',wv.outputs[1],wz.outputs[1]),wy.outputs[1]),.33); mott=noise(g,v,34,4,.6); c=g.mix(1.0,col,g.ramp(mott,[(.3,(1-var,)*3),(.7,(1+var,)*3)]),'MULTIPLY'); c=g.mix(.35,c,g.ramp(h,[(.25,(.55,.55,.55)),(.7,(1.15,1.15,1.15))]),'MULTIPLY'); bs=P(g,Base__Color=c,Roughness=.88,Specular__IOR__Level=.2,Sheen__Weight=sheen,Sheen__Roughness=.35); bs.inputs['Sheen Tint'].default_value=(*[min(1,x*2.2+.15) for x in col],1); g.link(bumpn(g,h,b,.0008),bs.inputs['Normal']); g.out(bs.outputs[0]); return m
def glaze(name,col,col2,rough=.16,speck=.0):
    m=new(name); g=N(m); v=coords(g,'Object'); n=noise(g,v,9,4,.55); c=g.mix(g.ramp(n,[(.38,(0,0,0)),(.62,(1,1,1))]),col,col2); 
    if speck: q=noise(g,v,520,2,.5); c=g.mix(g.ramp(q,[(.64,(0,0,0)),(.69,(speck,)*3)]),c,(.06,.045,.035))
    bs=P(g,Base__Color=c,Roughness=rough+.10,Specular__IOR__Level=.5,Coat__Weight=.6,Coat__Roughness=rough*.5); g.out(bs.outputs[0]); return m
def pic(name,file,rough=.55,coat=0,proj='uv',spec=.3,bmp=0.0,size=(1,1)):
    m=new(name); g=N(m); im=g.n('ShaderNodeTexImage'); im.image=bpy.data.images.load(f'{ROOT}/data/tex/{file}.png',check_existing=True); im.extension='EXTEND'; im.interpolation='Cubic'; g.link(g.n('ShaderNodeUVMap',uv_map='UVMap').outputs[0],im.inputs[0]); bs=P(g,Base__Color=im.outputs[0],Roughness=rough,Specular__IOR__Level=spec,Coat__Weight=coat,Coat__Roughness=.04)
    if bmp: n=noise(g,coords(g,'Object'),430,3,.7); g.link(bumpn(g,n,bmp,.004),bs.inputs['Normal'])
    g.out(bs.outputs[0]); return m
def leafm(name,a,b,tr=.35):
    m=new(name); g=N(m); n=noise(g,coords(g,'Object'),14,3); c=g.ramp(n,[(.35,a),(.65,b)]); bs=P(g,Base__Color=c,Roughness=.38,Specular__IOR__Level=.45); t=g.n('ShaderNodeBsdfTranslucent'); g.link(g.mix(1.0,c,(1.6,1.9,.9),'MULTIPLY'),t.inputs[0]); mx=g.n('ShaderNodeMixShader'); mx.inputs[0].default_value=tr; g.link(bs.outputs[0],mx.inputs[1]); g.link(t.outputs[0],mx.inputs[2]); g.out(mx.outputs[0]); return m
def shadem(name,col,e=0.0):
    m=new(name); g=N(m); d=g.n('ShaderNodeBsdfDiffuse'); g.set(d,Color=col); t=g.n('ShaderNodeBsdfTranslucent'); g.set(t,Color=col); mx=g.n('ShaderNodeMixShader'); mx.inputs[0].default_value=.55; g.link(d.outputs[0],mx.inputs[1]); g.link(t.outputs[0],mx.inputs[2]); g.out(mx.outputs[0]); return m
def windowglass():
    m=new('glass'); g=N(m); t=g.n('ShaderNodeBsdfTransparent'); gl=g.n('ShaderNodeBsdfAnisotropic'); gl.inputs['Roughness'].default_value=.01; f=g.n('ShaderNodeFresnel'); f.inputs[0].default_value=1.45; mx=g.n('ShaderNodeMixShader'); lp=g.n('ShaderNodeLightPath'); g.link(g.m('MULTIPLY',f.outputs[0],lp.outputs['Is Camera Ray']),mx.inputs[0]); g.link(t.outputs[0],mx.inputs[1]); g.link(gl.outputs[0],mx.inputs[2]); g.out(mx.outputs[0]); return m
def emis(name,col,key=None,s=1.0,base=(.8,.8,.8)):
    m=new(name); g=N(m); b=P(g,Base__Color=base,Roughness=.4); e=g.n('ShaderNodeEmission'); g.set(e,Color=col)
    if key: g.link(g.m('MULTIPLY',g.n('ShaderNodeAttribute',attribute_type='OBJECT',attribute_name=key).outputs['Fac'],s),e.inputs['Strength'])
    else: e.inputs['Strength'].default_value=s
    a=g.n('ShaderNodeAddShader'); g.link(b.outputs[0],a.inputs[0]); g.link(e.outputs[0],a.inputs[1]); g.out(a.outputs[0]); return m
def tile():
    m=new('tile'); g=N(m); o=coords(g,'Object'); s=g.n('ShaderNodeSeparateXYZ'); g.link(o,s.inputs[0]); c=g.n('ShaderNodeCombineXYZ'); g.link(s.outputs[1],c.inputs[0]); g.link(s.outputs[2],c.inputs[1]); b=g.n('ShaderNodeTexBrick'); g.link(c.outputs[0],b.inputs[0]); b.inputs['Scale'].default_value=1; b.inputs['Brick Width'].default_value=.15; b.inputs['Row Height'].default_value=.075; b.inputs['Mortar Size'].default_value=.0022; b.inputs['Color1'].default_value=(.72,.70,.64,1); b.inputs['Color2'].default_value=(.62,.61,.56,1); b.inputs['Mortar'].default_value=(.35,.33,.30,1); bs=P(g,Base__Color=b.outputs[0],Roughness=.16,Specular__IOR__Level=.5); g.link(bumpn(g,g.m('SUBTRACT',1.0,b.outputs[1]),.3,.002),bs.inputs['Normal']); g.out(bs.outputs[0]); return m
def paperm():
    m=new('paper'); g=N(m); v=coords(g); s=g.n('ShaderNodeSeparateXYZ'); g.link(v,s.inputs[0]); w=noise(g,scaled(g,v,(1,1,260)),3,1,.5); bs=P(g,Base__Color=g.ramp(w,[(.35,(.62,.55,.43)),(.6,(.80,.75,.64))]),Roughness=.9); g.out(bs.outputs[0]); return m
def materials():
    M=dict(jeans=fabric('jeans',(.030,.055,.115),800,.35),boot=pbr('boot',(.115,.050,.022),.38,coat=.3),sole=pbr('sole',(.02,.016,.013),.7),coat=fabric('coat',(.040,.058,.085),620,.5),scarf=fabric('scarf',(.36,.040,.032),500,.6),skin=pbr('skin',(.52,.29,.20),.5,sss=.2),hair=pbr('hairm',(.045,.022,.012),.45),kraft=pbr('kraft',(.50,.335,.185),.78,spec=.25),crust=plaster('crust',(.48,.26,.085),.5,.8)); M.update(
      floor=floor(),wall=plaster('wall',(.70,.655,.57)),ceiling=plaster('ceiling',(.72,.70,.66)),wallS=plaster('wallS',(.052,.118,.122),.08,.78),trim=pbr('trim',(.74,.71,.65),.35),door=wood('door',(.050,.125,.120),(.045,.110,.108),(.03,.07,.07),.35,1,.3),
      walnut=wood('walnut',(.215,.105,.050),(.120,.054,.024),(.03,.015,.01),.36),oak=wood('oak',(.46,.30,.16),(.36,.22,.11),(.2,.12,.06),.42),teal=fabric('teal',(.020,.135,.140),1100,.55),mustard=fabric('mustard',(.50,.255,.035),900,.4),cream=plaster('cream',(.62,.55,.43),.6,.95),mat=fabric('mat',(.16,.11,.065),420,.1,.8,.3),
      glazeW=glaze('glazeW',(.72,.67,.57),(.64,.57,.46),.30,.8),glazeT=glaze('glazeT',(.030,.190,.185),(.055,.270,.235),.10),glazeB=glaze('glazeB',(.024,.055,.130),(.045,.105,.200),.10),glazeG=glaze('glazeG',(.300,.330,.210),(.200,.240,.140),.16),terracotta=plaster('terracotta',(.42,.155,.070),.10,.75),porcelain=pbr('porcelain',(.78,.77,.73),.12,coat=.4),
      brass=pbr('brass',(.62,.40,.15),.26,metal=1),black=pbr('blackm',(.014,.014,.015),.42),steel=pbr('steel',(.46,.46,.45),.28,metal=1),dark=pbr('darkm',(.02,.02,.022),.6),sage=pbr('sage',(.205,.275,.225),.42),stone=glaze('stone',(.66,.64,.60),(.58,.56,.52),.18),wax=pbr('wax',(.80,.72,.58),.45,sss=.4),cork=plaster('cork',(.42,.26,.13),.5,.9),wicker=wood('wicker',(.42,.27,.13),(.30,.18,.08),(.1,.06,.03),.7,4,0),carton=wood('carton',(.42,.28,.155),(.38,.25,.135),(.3,.2,.1),.85,1,0),card=pbr('card',(.4,.35,.27),.9),tissue=plaster('tissue',(.80,.79,.77),.25,.95),paper=paperm(),
      orange=None,cactus=leafm('cactus',(.060,.150,.055),(.095,.205,.075),.05),leaf=leafm('leaf',(.022,.095,.028),(.045,.150,.040)),stem=leafm('stem',(.06,.13,.035),(.10,.17,.05),.1),bark=wood('bark',(.16,.10,.06),(.09,.055,.03),(.03,.02,.01),.8,3,0),soil=plaster('soil',(.032,.020,.013),.9,.95),straw=pbr('straw',(.56,.41,.22),.75),
      shade=shadem('shade',(.80,.70,.54)),shadein=pbr('shadein',(.85,.80,.70),.6),bulb=emis('bulb',(1,.62,.30),'on',18),glass=windowglass(),tile=tile(),shell=pbr('dshell',(.80,.80,.785),.3),dockdark=pbr('dockdark',(.02,.02,.022),.25),dockled=emis('dockled',(.55,.85,1),'on',6,(.05,.05,.05)),
      art0=pic('art0','art0',.5,.0),art1=pic('art1','art1',.5,.5),art2=pic('art2','art2',.5,.5),artcat=pic('artcat','artcat',.5,.5),artcat2=pic('artcat2','artcat2',.5,.5),globe=pic('globe','globe',.35,.4),rug=pic('rug','rug',.95,0,spec=.1,bmp=.8))
    m=new('orange'); g=N(m); n=noise(g,coords(g,'Object'),900,2,.5); bs=P(g,Base__Color=(.80,.245,.018),Roughness=.42,Specular__IOR__Level=.45,Subsurface__Weight=.12,Subsurface__Scale=.004); g.link(bumpn(g,n,.45,.0009),bs.inputs['Normal']); g.out(bs.outputs[0]); M['orange']=m
    cv=[(.42,.075,.040),(.030,.105,.115),(.52,.305,.070),(.68,.60,.46),(.060,.080,.135),(.235,.270,.170),(.50,.180,.085),(.10,.045,.050),(.72,.66,.55),(.150,.230,.235)]
    for i,c in enumerate(cv): M[f'cov{i}']=fabric(f'cov{i}',c,1500,.05,.15,.08); M[f'cov{i}'].node_tree.nodes['Principled BSDF'].inputs['Roughness'].default_value=.62
    return M
def uvs(name,V,F,mi,ms):
    """planar picture coordinates for framed art and the rug, spherical for the globe"""
    U=np.zeros((len(V),2)); 
    for k,m in enumerate(ms):
        if m.startswith('art') or m=='rug':
            i=np.unique(F[mi==k]); a=V[i]; e=1 if m=='rug' else 2; lo,hi=a.min(0),a.max(0); u=(a[:,0]-lo[0])/(hi[0]-lo[0]); U[i]=np.stack([u if m=='rug' else 1-u if False else 1-u,(a[:,e]-lo[e])/(hi[e]-lo[e])],1)
            if m!='rug': U[i,0]=1-U[i,0]
        if m=='globe': i=np.unique(F[mi==k]); a=V[i]-V[i].mean(0); a/=np.linalg.norm(a,axis=1)[:,None]; U[i]=np.stack([.5+np.arctan2(a[:,1],a[:,0])/(2*np.pi),.5+np.arcsin(np.clip(a[:,2],-1,1))/np.pi],1)
    return U
class House:
    def __init__(s,only=None,skip=()):
        s.d=np.load(f'{ROOT}/data/house.npz'); s.meta=json.loads(str(s.d['meta'])); s.M=materials(); s.O={}; s.col=bpy.data.collections.new('House'); bpy.context.scene.collection.children.link(s.col)
        for n,q in s.meta.items():
            if (only and n not in only) or n in skip: continue
            V,F,mi=s.d[n+'|V'],s.d[n+'|F'],s.d[n+'|M']; pics=any(m.startswith('art') or m in('rug','globe') for m in q['mats']); o=mesh(n,V,F,[s.M[m] for m in q['mats']],mi,uv=uvs(n,V,F,mi,q['mats']) if pics else None,coll=s.col); a=o.data.attributes.new('gco','FLOAT_VECTOR','POINT'); a.data.foreach_set('vector',s.d[n+'|G'].ravel()); crease(o.data); o.location=q['loc']; o.rotation_mode='QUATERNION'; o.rotation_quaternion=Matrix(q['R']).to_quaternion() if q['R'] else Euler((0,0,q['rot'])).to_quaternion(); o['on']=0.0; s.O[n]=o
    def place(s,states):
        """states: name -> dict(p,q) or None to hide"""
        for n,v in states.items():
            if n not in s.O: continue
            if v is None: s.O[n].hide_render=True
            else: s.O[n].location=v[0]; s.O[n].rotation_quaternion=v[1]
    def hide(s,*names):
        for n in names:
            for k,o in s.O.items():
                if k==n or (n.endswith('*') and k.startswith(n[:-1])): o.hide_render=True
def crease(me,ang=40):
    n=len(me.polygons); a=np.empty(n*3,np.float32); me.polygons.foreach_get('normal',a); a=a.reshape(-1,3); le=np.empty(len(me.loops),np.int32); me.loops.foreach_get('edge_index',le); poly=np.repeat(np.arange(n),3); o=np.argsort(le,kind='stable'); e=le[o]; p=poly[o]; cnt=np.bincount(le,minlength=len(me.edges)); st=np.concatenate([[0],np.cumsum(cnt)])[:-1]; two=np.where(cnt==2)[0]; c=(a[p[st[two]]]*a[p[st[two]+1]]).sum(1); sh=np.zeros(len(me.edges),bool); sh[two]=c<math.cos(math.radians(ang)); at=me.attributes.get('sharp_edge') or me.attributes.new('sharp_edge','BOOLEAN','EDGE'); at.data.foreach_set('value',sh)
def blinds(M,frames=None,states=None,coll=None):
    """states: list of (drop,tilt) per frame (or a single one)"""
    import house_blinds as hb
    mt=pbr('blind',(.70,.66,.58),.5); g=mt.node_tree; O=[]
    st=states if isinstance(states,list) else [states]
    for w in range(3):
        S=[(s[w] if isinstance(s[0],(tuple,list)) else s) for s in st]; V,F=hb.window(w,*S[0]); o=mesh(f'blind{w}',V,F,[mt],smooth=False); O.append(o)
        if len(S)>1 and len(set(S))>1:
            import struct; p=f'{ROOT}/data/tmp_blind{w}_{os.getpid()}.pc2'; f=open(p,'wb'); f.write(struct.pack('<12siiffi',b'POINTCACHE2\0',1,len(V),float(frames[0]),1.0,len(S))); [f.write(hb.window(w,*q)[0].astype(np.float32).tobytes()) for q in S]; f.close(); pc2(o,p,frames[0])
    return O
def outside(day=1.0):
    """soft garden seen through the glass and the open door"""
    m=new('garden'); g=N(m); o=coords(g,'Object'); n=noise(g,scaled(g,o,(1,1,1.4)),.55,3,.5,.6); n2=noise(g,o,1.9,2,.5); s=g.n('ShaderNodeSeparateXYZ'); g.link(o,s.inputs[0]); c=g.ramp(n,[(.30,(.10,.20,.05)),(.48,(.34,.46,.13)),(.60,(.80,.78,.42)),(.75,(1.0,.93,.70))]); sky=g.ramp(g.m('MULTIPLY',g.m('ADD',s.outputs[2],g.m('MULTIPLY',n2,1.6)),.25),[(.42,(0,0,0)),(.72,(1,1,1))]); c=g.mix(sky,c,(.86,.95,1.0)); e=g.n('ShaderNodeEmission'); g.link(c,e.inputs[0]); e.inputs[1].default_value=day; lp=g.n('ShaderNodeLightPath'); mx=g.n('ShaderNodeMixShader'); tr=g.n('ShaderNodeBsdfTransparent'); g.link(lp.outputs['Is Shadow Ray'],mx.inputs[0]); g.link(e.outputs[0],mx.inputs[1]); g.link(tr.outputs[0],mx.inputs[2]); g.out(mx.outputs[0])
    a=mesh('garden',[(-9,8,-2),(10,8,-2),(10,8,8),(-9,8,8)],[(0,1,2,3)],[m]); b=mesh('gardenW',[(-9.5,-7,-2),(-9.5,6,-2),(-9.5,6,8),(-9.5,-7,8)],[(0,1,2,3)],[m]); p=mesh('porch',[(-9.5,-7,-.05),(-4.2,-7,-.05),(-4.2,6,-.05),(-9.5,6,-.05)],[(0,1,2,3)],[plaster('porchm',(.52,.48,.42))]); 
    for q in (a,b): q.visible_shadow=False
    return m,(a,b,p)
def sun(power=5.0,col=(1,.74,.48),ang=.8,dir=SUN):
    l=bpy.data.lights.new('Sun','SUN'); l.energy=power; l.color=col; l.angle=math.radians(ang); o=bpy.data.objects.new('Sun',l); bpy.context.scene.collection.objects.link(o); o.rotation_euler=Vector(dir).to_track_quat('-Z','Y').to_euler(); return o
def mood(kind,k=1.0):
    """returns dict of lights. day: golden afternoon. dark: blinds shut. bright: door open, noon-white."""
    L={}
    if kind=='day':
        world((.66,.74,.86),.42); L['sun']=sun(13.0*k,(1,.70,.42)); L['win']=area((.3,2.93,1.4),(.3,-3,.6),3.8,150*k,(1.0,.95,.88),2.0,'Win',160); L['bounce']=area((.2,-.4,2.60),(.2,-.4,0),7.0,150*k,(1,.88,.72),4.6,'Bounce'); m,_=outside(3.2)
    if kind=='dark':
        world((.10,.22,.30),.10); L['sun']=sun(6.0*k,(.55,.86,1.0),.5); L['win']=area((.3,2.86,1.45),(.3,-3,.5),3.8,26*k,(.34,.72,.95),2.0,'Win',140); L['top']=area((.6,-.4,2.60),(.6,-.4,0),3.2,9*k,(.30,.60,.80),2.4,'Top'); m,_=outside(1.2)
    if kind=='bright':
        world((.80,.90,1.0),.55); L['sun']=sun(7.0*k,(1,.90,.76)); L['win']=area((.3,2.93,1.4),(.3,-3,.6),3.8,150*k,(.92,.97,1.0),2.0,'Win',160); L['door']=area((-4.35,-1.07,1.10),(0,-1.0,.5),.95,130*k,(1,.95,.86),2.05,'Door',150); L['bounce']=area((.2,-.2,2.60),(.2,-.2,0),6.0,75*k,(1,.95,.88),4.0,'Bounce'); m,_=outside(4.5)
    for q in L.values(): q.visible_camera=False; q.visible_glossy=q.data.type!='AREA' or q.name.startswith(('Win','Door'))
    return L
