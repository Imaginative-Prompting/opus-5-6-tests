import bpy

scene = bpy.context.scene
print("Default view_transform:", scene.view_settings.view_transform, "look:", scene.view_settings.look)
for vt in ['AgX', 'Filmic', 'Standard']:
    try:
        scene.view_settings.view_transform = vt
        print("Set view_transform OK:", vt)
    except Exception as e:
        print("view_transform fail:", vt, e)
scene.view_settings.view_transform = 'AgX'
for lk in ['None', 'AgX - Punchy', 'AgX - Medium High Contrast', 'AgX - High Contrast', 'AgX - Base Contrast']:
    try:
        scene.view_settings.look = lk
        print("Set look OK:", lk)
    except Exception as e:
        print("look fail:", lk, e)

# Compositor in Blender 5.2
nt = bpy.data.node_groups.new("Comp", "CompositorNodeTree")
scene.compositing_node_group = nt
nt.interface.new_socket(name="Image", in_out='OUTPUT', socket_type='NodeSocketColor')
rl = nt.nodes.new('CompositorNodeRLayers')
out = nt.nodes.new('NodeGroupOutput')
glare = nt.nodes.new('CompositorNodeGlare')
print("Glare inputs:", [i.name for i in glare.inputs])
print("Glare props:", [p.identifier for p in glare.bl_rna.properties if not p.is_readonly])
nt.links.new(rl.outputs['Image'], glare.inputs['Image'])
nt.links.new(glare.outputs['Image'], out.inputs['Image'])
print("Compositor graph linked OK!")

# Check keyframe/shape key API + Action API in Blender 5.2
mesh = bpy.data.meshes.new("m")
mesh.from_pydata([(0,0,0),(1,0,0),(0,1,0)], [], [(0,1,2)])
obj = bpy.data.objects.new("o", mesh)
bpy.context.collection.objects.link(obj)
sk0 = obj.shape_key_add(name="Basis")
sk1 = obj.shape_key_add(name="Test")
sk1.value = 0.5
sk1.keyframe_insert(data_path="value", frame=1)
act = mesh.shape_keys.animation_data.action
print("Action dir:", [a for a in dir(act) if 'layer' in a or 'slot' in a or 'fcurve' in a])
if hasattr(act, 'layers'):
    print("Layers:", len(act.layers), "strips:", len(act.layers[0].strips))
    strip = act.layers[0].strips[0]
    print("Strip channelbags:", len(strip.channelbags), "fcurves:", len(strip.channelbags[0].fcurves))

# Check Cycles denoising options
print("Denoisers:", [i.identifier for i in scene.cycles.bl_rna.properties['denoiser'].enum_items])
print("Denoising input passes:", [i.identifier for i in scene.cycles.bl_rna.properties['denoising_input_passes'].enum_items])

# Check PC2 or Mesh Sequence Cache or frame_change_pre handler!
print("frame_change_pre handler supported:", hasattr(bpy.app.handlers, 'frame_change_pre'))
