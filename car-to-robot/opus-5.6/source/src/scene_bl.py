"""assembles the animated scene for a frame range and renders it.
args after --:  f0 f1 step outdir [w h spp] [flags: prev]"""
import sys, os, json, math, time, zlib; sys.path.insert(0, os.path.abspath('src'))
import bpy, numpy as np, blu, mats, carload
from mathutils import Matrix, Quaternion, Vector
def fcurves(obj, chans, frames, idtype='OBJECT', interp=1):
    """chans: [(data_path, index, values)]"""
    act = bpy.data.actions.new(obj.name); slot = act.slots.new(id_type=idtype, name=obj.name); cb = act.layers.new('l').strips.new(type='KEYFRAME').channelbag(slot, ensure=True); n = len(frames)
    co = np.empty(2*n, np.float32); co[0::2] = frames
    for path, i, v in chans:
        fc = cb.fcurves.new(path, index=i); fc.keyframe_points.add(n); co[1::2] = v; fc.keyframe_points.foreach_set('co', co); fc.keyframe_points.foreach_set('interpolation', np.full(n, interp if path != 'hide_render' else 0, np.int32)); fc.update()
    ad = obj.animation_data or obj.animation_data_create(); ad.action = act; ad.action_slot = slot
def load_actors(f0, f1, lite=False):
    A = np.load('work/anim.npz'); M = json.load(open('work/anim.json')); F = A['f']; i0, i1 = np.searchsorted(F, f0-1), np.searchsorted(F, f1+1)+1; sl = slice(max(i0, 0), i1); fr = F[sl]; q, p, s, v = A['q'][:, sl], A['p'][:, sl], A['s'][:, sl], A['v'][:, sl]
    import assets_bl as AB; src = {k: AB.get(k) for k in ('car', 'mech', 'wheels')}; src['car'] = {**src['car'], **AB.get('fit')}; C = bpy.data.collections.new('actors'); bpy.context.scene.collection.children.link(C); obs = {}
    for i, (n, o) in enumerate(zip(M['names'], M['obj'])):
        if not v[i].any(): continue
        ob = bpy.data.objects.new(n, src[o['src']][o['mesh']])
        if o['mat']:
            for k in range(len(ob.material_slots)): ob.material_slots[k].link = 'OBJECT'; ob.material_slots[k].material = mats.get(o['mat'])
        k_ = zlib.crc32(n.rsplit('.', 1)[0].encode()); ob.color = ((k_ % 997)/997, (zlib.crc32(n.encode()) % 991)/991, 0, 1)
        C.objects.link(ob); ob.rotation_mode = 'QUATERNION'; sg = -1.0 if o['mir'] else 1.0; ch = []
        st = lambda a: np.ptp(a, axis=0).max() < 1e-6
        ob.location = p[i, 0]; ob.rotation_quaternion = q[i, 0]; ob.scale = (s[i, 0], sg*s[i, 0], s[i, 0])
        if not st(p[i]): ch += [('location', k, p[i, :, k]) for k in range(3)]
        if not st(q[i]): ch += [('rotation_quaternion', k, q[i, :, k]) for k in range(4)]
        if not st(s[i][:, None]): ch += [('scale', k, s[i]*(sg if k == 1 else 1)) for k in range(3)]
        if not v[i].all(): ch.append(('hide_render', -1, (~v[i]).astype(np.float32)))
        if ch: fcurves(ob, [(a, max(k, 0), w) for a, k, w in ch], fr)
        obs[n] = ob
    return obs, A, M
def load_camera(f0, f1, fstop=3.2):
    import film_cam; fr = np.arange(f0-1, f1+2); P, Q, lens, fd = film_cam.get(fr); c = bpy.data.cameras.new('cam'); o = bpy.data.objects.new('cam', c); bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera = o; o.rotation_mode = 'QUATERNION'
    fcurves(o, [('location', k, P[:, k]) for k in range(3)]+[('rotation_quaternion', k, Q[:, k]) for k in range(4)], fr); c.clip_start = .05; c.clip_end = 5000; c.sensor_width = 36; c.dof.use_dof = True; c.dof.aperture_fstop = fstop; c.dof.aperture_ratio = 1.6; c.dof.aperture_blades = 0
    fcurves(c, [('lens', 0, lens), ('dof.focus_distance', 0, fd)], fr, 'CAMERA'); return o
