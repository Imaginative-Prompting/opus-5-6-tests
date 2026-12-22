import bpy, struct, numpy as np, os

mesh = bpy.data.meshes.new("Tri")
verts = [(0.0, 0.0, 0.0), (1.0, 0.0, 0.0), (0.5, 1.0, 0.0)]
mesh.from_pydata(verts, [], [(0, 1, 2)])
obj = bpy.data.objects.new("TriObj", mesh)
bpy.context.collection.objects.link(obj)

# Write a 5-frame PC2 file
pc2_path = os.path.abspath("work/test.pc2")
n_verts = 3
n_samples = 5
with open(pc2_path, "wb") as f:
    # Header: 12-byte signature, version(i), numPoints(i), startFrame(f), sampleRate(f), numSamples(i)
    f.write(struct.pack("<12s i i f f i", b"POINTCACHE2\x00", 1, n_verts, 1.0, 1.0, n_samples))
    for s in range(n_samples):
        arr = np.array([[0.0, 0.0, float(s)], [1.0, 0.0, float(s)], [0.5, 1.0, float(s)]], dtype=np.float32)
        f.write(arr.tobytes())

mod = obj.modifiers.new("Cache", "MESH_CACHE")
mod.cache_format = 'PC2'
mod.filepath = pc2_path
mod.frame_start = 1.0
mod.frame_scale = 1.0

deps = bpy.context.evaluated_depsgraph_get()
for fr in [1, 3, 5]:
    bpy.context.scene.frame_set(fr)
    ev = obj.evaluated_get(deps)
    m_ev = ev.to_mesh()
    print(f"Frame {fr} vert0:", tuple(round(c, 3) for c in m_ev.vertices[0].co))
    ev.to_mesh_clear()
