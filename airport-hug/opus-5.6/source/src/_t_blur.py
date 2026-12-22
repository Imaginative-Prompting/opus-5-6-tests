import sys,os; sys.path.insert(0,'src/lib')
import bl,bpy,numpy as np,time
bl.reset(); s=bl.setup(960,400,48,mb=True); s.render.motion_blur_shutter=0.5
def grid(ox):
    g=np.linspace(-.3,.3,30); X,Y=np.meshgrid(g,g); V=np.c_[X.ravel()+ox,0*X.ravel(),Y.ravel()]; n=30; F=[(i*n+j,i*n+j+1,(i+1)*n+j+1,(i+1)*n+j) for i in range(n-1) for j in range(n-1)]; return V,np.array(F)
V,F=grid(-1.2); a=bl.mesh('still',V,F,bl.principled('m',(.8,.2,.1)))
V,F=grid(-0.3); b=bl.mesh('velattr',V,F,bl.principled('m2',(.2,.8,.1)),attrs=dict(velocity=np.tile([8.0,0,0],(len(V),1))))
b2=bl.mesh('velmod',*grid(0.6),bl.principled('m3',(.2,.3,.9)),attrs=dict(vel=np.tile([8.0/24,0,0],(900,1))))
def gn(o):
    g=bpy.data.node_groups.new('mb','GeometryNodeTree'); g.interface.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry'); g.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry')
    n=g.nodes; i=n.new('NodeGroupInput'); u=n.new('NodeGroupOutput'); sp=n.new('GeometryNodeSetPosition'); at=n.new('GeometryNodeInputNamedAttribute'); at.data_type='FLOAT_VECTOR'; at.inputs[0].default_value='vel'; tm=n.new('GeometryNodeInputSceneTime'); m=n.new('ShaderNodeMath'); m.operation='SUBTRACT'; m.inputs[1].default_value=10.0; v=n.new('ShaderNodeVectorMath'); v.operation='SCALE'
    l=g.links; l.new(i.outputs[0],sp.inputs[0]); l.new(tm.outputs['Frame'],m.inputs[0]); l.new(at.outputs[0],v.inputs[0]); l.new(m.outputs[0],v.inputs['Scale']); l.new(v.outputs[0],sp.inputs['Offset']); l.new(sp.outputs[0],u.inputs[0]); md=o.modifiers.new('mb','NODES'); md.node_group=g
gn(b2)
G=np.stack([np.c_[np.full(8,1.2+0.02*k),np.zeros(8),np.linspace(-.3,.3,8)] for k in range(20)]); h=bl.hair('h',G,np.full((20,8),.004),bl.principled('m4',(.9,.8,.1))); h.data.attributes.new('velocity','FLOAT_VECTOR','POINT').data.foreach_set('vector',np.tile([8.0,0,0],(160,1)).astype(np.float32).ravel())
G2=G+np.array([0.6,0,0]); h2=bl.hair('h2',G2,np.full((20,8),.004),bl.principled('m5',(.9,.2,.8))); h2.data.attributes.new('vel','FLOAT_VECTOR','POINT').data.foreach_set('vector',np.tile([8.0/24,0,0],(160,1)).astype(np.float32).ravel()); gn(h2)
bl.world((1,1,1),1.0); bl.camera((0.3,-6,0),(0.3,0,0),50); s.frame_set(10); t=time.time(); bl.shoot('work/_blur.png'); print('RENDER',round(time.time()-t,1))
