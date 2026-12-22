import bpy
bpy.ops.wm.read_factory_settings(use_empty=True)
me=bpy.data.meshes.new('m'); o=bpy.data.objects.new('o',me); bpy.context.scene.collection.objects.link(o)
ng=bpy.data.node_groups.new('g','GeometryNodeTree'); ng.interface.new_socket('Geometry',in_out='INPUT',socket_type='NodeSocketGeometry'); s=ng.interface.new_socket('Puff',in_out='INPUT',socket_type='NodeSocketFloat'); ng.interface.new_socket('Geometry',in_out='OUTPUT',socket_type='NodeSocketGeometry')
md=o.modifiers.new('rig','NODES'); md.node_group=ng
print('PROPS',[p.identifier for p in md.bl_rna.properties])
for n in ('properties','inputs','input_values'):
    if hasattr(md,n):
        x=getattr(md,n); print(n,type(x),[a for a in dir(x) if not a.startswith('__')][:60])
        try:
            i=getattr(x,'inputs',x); print('inputs',[a for a in dir(i) if not a.startswith('__')][:40])
            v=getattr(i,s.identifier); print('val',type(v),[a for a in dir(v) if not a.startswith('_')][:20], v.path_from_id('value') if hasattr(v,'path_from_id') else '')
        except Exception as e: print('ERR',e)
c=bpy.data.hair_curves.new('h'); c.add_curves([3]*2); print('hair pts',[a for a in dir(c.points[0]) if not a.startswith('_')]); print([a.name for a in c.attributes])
