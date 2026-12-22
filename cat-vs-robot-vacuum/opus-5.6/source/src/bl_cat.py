"""Assembles the cat in Blender from the caches: skin, fur, eyes, small parts, and their materials."""
import bpy, numpy as np, math, os
from bl_util import *
def m_skin():
    m=bpy.data.materials.new('CatSkin'); g=N(m); a=g.n('ShaderNodeAttribute',attribute_name='Col'); b=g.n('ShaderNodeBsdfPrincipled'); g.set(b,**{'Base Color':a.outputs[0],'Roughness':.55,'Specular IOR Level':.35,'Subsurface Weight':.25,'Subsurface Scale':.004}); b.inputs['Subsurface Radius'].default_value=(1,.35,.2); g.out(b.outputs[0]); return m
def m_fur():
    m=bpy.data.materials.new('CatFur'); g=N(m); a=g.n('ShaderNodeAttribute',attribute_name='col'); h=g.n('ShaderNodeHairInfo'); t=g.ramp(h.outputs['Intercept'],[(0,(1.10,1.10,1.12)),(.35,(1,1,1)),(1,(.94,.92,.90))]); c=g.mix(1.0,a.outputs[0],t,'MULTIPLY'); tk=g.n('ShaderNodeAttribute',attribute_name='tick'); t2=g.ramp(h.outputs['Intercept'],[(0,(1.30,1.30,1.28)),(.45,(1.12,1.10,1.06)),(.78,(.70,.62,.56)),(1,(.60,.50,.44))]); c=g.mix(g.m('MULTIPLY',tk.outputs['Fac'],.80),c,g.mix(1.0,c,t2,'MULTIPLY'))
    b=g.n('ShaderNodeBsdfHairPrincipled'); b.model='CHIANG'; b.parametrization='COLOR'; g.set(b,**{'Color':c,'Roughness':.34,'Radial Roughness':.52,'Coat':.0,'IOR':1.55,'Random Roughness':.15}); b.inputs['Offset'].default_value=math.radians(2.5); g.out(b.outputs[0]); return m
def m_eye():
    m=bpy.data.materials.new('CatEye'); g=N(m); uv=g.n('ShaderNodeUVMap',uv_map='UVMap'); s=g.n('ShaderNodeSeparateXYZ'); g.link(uv.outputs[0],s.inputs[0]); x=g.m('MULTIPLY',g.m('SUBTRACT',s.outputs[0],.5),4); y=g.m('MULTIPLY',g.m('SUBTRACT',s.outputs[1],.5),4)
    pu=g.n('ShaderNodeAttribute',attribute_type='OBJECT',attribute_name='pupil').outputs['Fac']; sh=g.n('ShaderNodeAttribute',attribute_type='OBJECT',attribute_name='shine').outputs['Fac']
    a=g.m('ADD',.055,g.m('MULTIPLY',pu,.80)); b=g.m('ADD',.74,g.m('MULTIPLY',pu,.12)); e=g.m('SUBTRACT',1.0,g.m('MULTIPLY',pu,.5)); yy=g.m('DIVIDE',y,b); q=g.m('MAXIMUM',g.m('SUBTRACT',1.0,g.m('MULTIPLY',yy,yy)),0.0); w=g.m('MULTIPLY',a,g.m('POWER',q,e))
    pm=g.m('SMOOTHSTEP' if False else 'SUBTRACT',w,g.m('ABSOLUTE',x)); pup=g.m('ADD',g.m('MULTIPLY',pm,28),.5,clamp=True); inside=g.m('LESS_THAN',g.m('ABSOLUTE',yy),1.0); pup=g.m('MULTIPLY',pup,inside)
    r=g.m('SQRT',g.m('ADD',g.m('MULTIPLY',x,x),g.m('MULTIPLY',y,y))); ang=g.m('ARCTAN2',y,x); co=g.n('ShaderNodeCombineXYZ'); g.link(g.m('MULTIPLY',ang,5.2),co.inputs[0]); g.link(g.m('MULTIPLY',r,1.6),co.inputs[1]); nt=g.n('ShaderNodeTexNoise'); g.link(co.outputs[0],nt.inputs['Vector']); nt.inputs['Scale'].default_value=3.2; nt.inputs['Detail'].default_value=5; nt.inputs['Roughness'].default_value=.62
    iris=g.ramp(r,[(0,(.62,.40,.05)),(.42,(.55,.46,.07)),(.68,(.30,.42,.10)),(.90,(.17,.30,.08)),(.975,(.030,.035,.012)),(1,(.010,.008,.006))]); fib=g.ramp(nt.outputs[0],[(.30,(.45,.45,.45)),(.52,(1,1,1)),(.72,(1.7,1.6,1.35))]); iris=g.mix(1.0,iris,fib,'MULTIPLY')
    scl=g.ramp(g.m('SUBTRACT',r,1.0),[(0,(.012,.009,.007)),(.10,(.030,.018,.014)),(.35,(.085,.048,.040))]); ball=g.mix(g.m('GREATER_THAN',r,1.0),iris,scl); col=g.mix(pup,ball,(.002,.002,.002)); bs=g.n('ShaderNodeBsdfPrincipled'); g.set(bs,**{'Base Color':col,'Roughness':.55,'Specular IOR Level':.15})
    em=g.m('MULTIPLY',pup,sh); g.set(bs,**{'Emission Color':(.55,1.0,.42)}); g.link(em,bs.inputs['Emission Strength']); g.out(bs.outputs[0]); return m
def m_cornea():
    m=bpy.data.materials.new('Cornea'); g=N(m); t=g.n('ShaderNodeBsdfTransparent'); gl=g.n('ShaderNodeBsdfAnisotropic'); gl.inputs['Roughness'].default_value=.015; f=g.n('ShaderNodeFresnel'); f.inputs[0].default_value=1.45; mx=g.n('ShaderNodeMixShader'); g.link(f.outputs[0],mx.inputs[0]); g.link(t.outputs[0],mx.inputs[1]); g.link(gl.outputs[0],mx.inputs[2]); g.out(mx.outputs[0]); return m
def m_nose():
    m=bpy.data.materials.new('CatNose'); g=N(m); b=g.n('ShaderNodeBsdfPrincipled'); tc=g.n('ShaderNodeTexCoord'); v=g.n('ShaderNodeTexVoronoi'); v.inputs['Scale'].default_value=2600; g.link(tc.outputs['Object'],v.inputs[0]); bp=g.n('ShaderNodeBump'); bp.inputs['Strength'].default_value=.35; bp.inputs['Distance'].default_value=.0002; g.link(v.outputs[0],bp.inputs['Height']); col=(.62,.235,.19)
    try: ao=g.n('ShaderNodeAmbientOcclusion'); ao.samples=6; ao.inputs['Distance'].default_value=.0024; col=g.ramp(ao.outputs['AO'],[(.22,(.13,.035,.028)),(.55,(.40,.125,.10)),(.90,(.655,.26,.21))])          # darker in the nostrils, the groove and along the fur
    except Exception as e: print('NOSE',e)
    g.set(b,**{'Base Color':col,'Roughness':.33,'Specular IOR Level':.55,'Subsurface Weight':.3,'Subsurface Scale':.003,'Normal':bp.outputs[0]}); b.inputs['Subsurface Radius'].default_value=(1,.3,.2); g.out(b.outputs[0]); return m
def fur_nodes():
    ng=bpy.data.node_groups.new('FurRig','GeometryNodeTree'); it=ng.interface; it.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry'); it.new_socket('Puff',in_out='INPUT',socket_type='NodeSocketFloat'); it.new_socket('PuffTail',in_out='INPUT',socket_type='NodeSocketFloat'); it.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry')
    n=ng.nodes; l=ng.links; gi=n.new('NodeGroupInput'); go=n.new('NodeGroupOutput'); sp=n.new('GeometryNodeSetPosition'); df=n.new('GeometryNodeDeformCurvesOnSurface'); po=n.new('GeometryNodeInputPosition'); at=n.new('GeometryNodeInputNamedAttribute'); at.data_type='FLOAT_VECTOR'; at.inputs[0].default_value='puffpos'; tl=n.new('GeometryNodeInputNamedAttribute'); tl.data_type='FLOAT'; tl.inputs[0].default_value='ptail'; pm=n.new('GeometryNodeInputNamedAttribute'); pm.data_type='FLOAT'; pm.inputs[0].default_value='pbody'
    def ma(op,a,b): 
        x=n.new('ShaderNodeMath'); x.operation=op
        for i,v in enumerate((a,b)):
            if isinstance(v,(int,float)): x.inputs[i].default_value=v
            else: l.new(v,x.inputs[i])
        return x.outputs[0]
    fac=ma('ADD',ma('MULTIPLY',gi.outputs['Puff'],pm.outputs[0]),ma('MULTIPLY',gi.outputs['PuffTail'],tl.outputs[0])); mx=n.new('ShaderNodeMix'); mx.data_type='VECTOR'; l.new(fac,mx.inputs[0]); l.new(po.outputs[0],mx.inputs[4]); l.new(at.outputs[0],mx.inputs[5]); l.new(gi.outputs[0],sp.inputs[0]); l.new(mx.outputs[1],sp.inputs['Position']); l.new(sp.outputs[0],df.inputs[0]); l.new(df.outputs[0],go.inputs[0]); return ng
def load(cache,tag='Cat',fur='data/cat_fur.npz',keep=1.0):
    """cache: folder written by catbake. returns dict of objects"""
    d=np.load(f'{ROOT}/{fur}'); b=np.load(f'{ROOT}/data/cat_bits.npz'); pr=np.load(f'{cache}/props.npz'); s0=float(pr['start']); n=int(pr['n']); fr=np.arange(n)+s0; col=bpy.data.collections.new(tag); bpy.context.scene.collection.children.link(col)
    sk=mesh(tag+'Skin',d['V'],d['F'],[m_skin()],uv=d['UV'].reshape(-1,2),col=d['skinC'],coll=col); sk.add_rest_position_attribute=True; pc2(sk,cache+'/skin.pc2',s0)
    mt=[m_nose(),pbr('Tooth',(.86,.82,.70),.22,spec=.6,sss=.1),pbr('Tongue',(.62,.17,.17),.42,sss=.3),pbr('Claw',(.80,.70,.58),.25,sss=.2),pbr('Pad',(.70,.30,.27),.55,sss=.3),pbr('Whisker',(.93,.92,.90),.30)]
    bi=mesh(tag+'Bits',np.zeros((int(b['nb']),3)),b['bF'],mt,b['bM'],coll=col); pc2(bi,cache+'/bits.pc2',s0)
    ey=mesh(tag+'Eyes',b['eV'],b['eF'],[m_eye(),m_cornea()],b['eM'],uv=b['eU'],coll=col); pc2(ey,cache+'/eyes.pc2',s0); ey['pupil']=.4; ey['shine']=0.0
    if n>1: fcurve_set(ey,'["pupil"]',0,fr,pr['pupil']); fcurve_set(ey,'["shine"]',0,fr,pr['shine'])
    else: ey['pupil']=float(pr['pupil'][0]); ey['shine']=float(pr['shine'][0])
    X=d['X'];M=len(X); idx=np.arange(M) if keep>=1 else np.random.default_rng(1).permutation(M)[:int(M*keep)]; K=X.shape[1]; Mk=len(idx); cu=bpy.data.hair_curves.new(tag+'Fur'); cu.add_curves([K]*Mk); cu.points.foreach_set('position',X[idx].ravel()) if hasattr(cu.points[0],'position') else cu.attributes['position'].data.foreach_set('vector',X[idx].ravel())
    def attr(name,ty,dom,val,key): a=cu.attributes.get(name) or cu.attributes.new(name,ty,dom); a.data.foreach_set(key,np.asarray(val,np.float32).ravel())
    wid=1.0/np.sqrt(keep); attr('radius','FLOAT','POINT',d['R'][idx]*wid,'value'); attr('puffpos','FLOAT_VECTOR','POINT',d['Xp'][idx],'vector'); attr('col','FLOAT_COLOR','CURVE',np.concatenate([d['C'][idx],np.ones((Mk,1))],1),'color'); attr('surface_uv_coordinate','FLOAT2','CURVE',d['ruv'][idx],'vector')
    attr('ptail','FLOAT','CURVE',d['ptail'][idx],'value'); attr('pbody','FLOAT','CURVE',d['pbody'][idx],'value'); attr('tick','FLOAT','CURVE',d['tick'][idx],'value')
    cu.surface=sk; cu.surface_uv_map='UVMap'; cu.materials.append(m_fur()); fo=bpy.data.objects.new(tag+'Fur',cu); col.objects.link(fo); fo.parent=None; md=fo.modifiers.new('rig','NODES'); md.node_group=fur_nodes(); ids=[i.identifier for i in md.node_group.interface.items_tree if i.in_out=='INPUT' and i.name!='Geometry']
    for i,k in zip(ids,('puff','puffb')):
        getattr(md.properties.inputs,i).value=float(pr[k][0])
        if n>1 and np.ptp(pr[k])>1e-4: fcurve_set(fo,f'modifiers["rig"].properties.inputs.{i}.value',0,fr,pr[k])
    return dict(skin=sk,bits=bi,eyes=ey,fur=fo,coll=col,head=pr['head'],frames=fr)
