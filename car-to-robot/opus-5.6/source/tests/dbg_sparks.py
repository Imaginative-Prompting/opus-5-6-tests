import sys, os; sys.path.insert(0, os.path.abspath('src'))
sys.argv = sys.argv[:1]+['--', '192,40', '0', '1', 'work/dbg', '960', '540', '12', 'lanes=99', 'nosmoke=1', 'sky=work/sky_lo.exr']
src = open('src/film_bl.py').read().split("n = 0\nfor f in frames:")[0]; exec(compile(src, 'film_bl', 'exec'))
import bpy, numpy as np
f = 192; s.frame_set(f); fx_bl.update(f); G = fx_bl.G; dg = bpy.context.evaluated_depsgraph_get()
P = G['z'].get('s192'); print('DBG P', None if P is None else P.shape, 'ns', G['ns'], 'nd', G['nd'])
for k in ('sparks', 'drops', 'patch'):
    o = G[k]; e = o.evaluated_get(dg); m = e.to_mesh(); v = np.empty(len(m.vertices)*3, np.float32); m.vertices.foreach_get('co', v); v = v.reshape(-1, 3); g = v[np.abs(v[:, 2]) < 50]
    print('DBG', k, 'verts', len(v), 'polys', len(m.polygons), 'live', len(g), g.min(0).round(2) if len(g) else '', g.max(0).round(2) if len(g) else '', 'mats', [x.name for x in m.materials], 'hide', o.hide_render, o.visible_camera, 'parent', o.parent and o.parent.name, 'loc', tuple(round(x, 2) for x in e.matrix_world.translation), 'users', [c_.name for c_ in o.users_collection], 'attrs', [(a_.name, a_.domain, a_.data_type) for a_ in m.attributes])
    h = m.attributes.get('spk') or m.attributes.get('op')
    if h: q = np.empty(len(h.data), np.float32); h.data.foreach_get('value', q); print('DBG   attr max', q.max(), 'mean', q[q > 0].mean() if (q > 0).any() else 0)
c.device = 'CPU'; c.use_denoising = False; s.render.use_motion_blur = False; s.render.use_persistent_data = False
for o in bpy.data.objects:
    if o.type == 'MESH' and o.name not in ('sparks', 'drops', 'road', 'patch'): o.hide_render = True
im = s.render.image_settings
try: im.media_type = 'IMAGE'
except Exception: pass
im.file_format = 'PNG'; s.render.use_file_extension = True; s.render.filepath = os.path.abspath('work/dbg/a'); os.makedirs('work/dbg', exist_ok=True); bpy.ops.render.render(write_still=True); print('DBG rendered')
s.render.use_motion_blur = True; s.render.filepath = os.path.abspath('work/dbg/b'); bpy.ops.render.render(write_still=True); print('DBG rendered blur')
c.use_denoising = True; s.render.filepath = os.path.abspath('work/dbg/c'); bpy.ops.render.render(write_still=True); print('DBG rendered denoised')
