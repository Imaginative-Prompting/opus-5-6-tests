import sys, os
sys.path.insert(0, os.path.abspath("src"))
import bpy
from mathutils import Vector
from character_mesh import build_character_meshes
from character_rig import build_armature

bpy.ops.wm.read_factory_settings(use_empty=True)
col = bpy.context.scene.collection
parts = build_character_meshes("maya", col)
rig = build_armature(parts, col)
bpy.context.view_layer.update()

spec = parts["spec"]
ex, ey, ez = spec["eye_x"], spec["eye_y"], spec["head_center_z"] + spec["eye_z_rel"]
print(f"Expected eye_R center: ({ex:.4f}, {ey:.4f}, {ez:.4f}), front Y={ey+spec['eye_r']:.4f}")
for name in ["eye_R", "lids", "lashes", "head"]:
    o = parts[name]
    ev = o.evaluated_get(bpy.context.evaluated_depsgraph_get())
    m = ev.to_mesh()
    pts = [o.matrix_world @ v.co for v in m.vertices]
    # Filter near right eye (x > 0.015, x < 0.048, z near ez)
    near = [p for p in pts if 0.015 < p.x < 0.048 and abs(p.z - ez) < 0.020 and p.y > 0.05]
    if near:
        ys = [p.y for p in near]
        zs = [p.z for p in near]
        print(f"  {name:8s}: n={len(near):4d}  Y=[{min(ys):.4f}, {max(ys):.4f}]  Z=[{min(zs):.4f}, {max(zs):.4f}]")
    else:
        ys_all = [p.y for p in pts]
        zs_all = [p.z for p in pts]
        print(f"  {name:8s}: NO verts near eye! All Y=[{min(ys_all):.4f}, {max(ys_all):.4f}] Z=[{min(zs_all):.4f}, {max(zs_all):.4f}]")
    ev.to_mesh_clear()

# Check Eye_R UV & material
er = parts["eye_R"]
print("Eye_R location:", er.location, "mat:", er.data.materials[0].name)
uvs = [lp.uv[:] for lp in er.data.uv_layers.active.data[:6]]
print("Eye_R sample UVs:", uvs)
# Check center front vertex of Eye_R
front_v = max(er.data.vertices, key=lambda v: v.co.y)
print("Eye_R frontmost local vert:", front_v.co[:])
for poly in er.data.polygons:
    if front_v.index in poly.vertices:
        for li in poly.loop_indices:
            if er.data.loops[li].vertex_index == front_v.index:
                print("Eye_R frontmost UV:", er.data.uv_layers.active.data[li].uv[:])
                break
        break
