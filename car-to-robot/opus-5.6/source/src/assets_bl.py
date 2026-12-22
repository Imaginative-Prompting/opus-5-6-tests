"""prepares every mesh once -> work/assets.blend ; get() pulls them back in seconds, with live materials"""
import sys, os, json, bpy, numpy as np
FILES = ('car', 'fit', 'mech', 'wheels', 'chunks'); PATH = 'work/assets.blend'
def fresh(): return os.path.exists(PATH) and all(os.path.getmtime(PATH) > os.path.getmtime(f'work/{f}.npz') for f in FILES+('env',))
def make():
    """all meshes from the npz files (slow path)"""
    import blu; info = {}; dm = {}; R = {}
    def m(n):
        if n not in dm: dm[n] = bpy.data.materials.new('slot_'+n)
        return dm[n]
    def keep(o, f, k, ms): me = o.data; me.name = f'{f}/{k}'; me.use_fake_user = True; bpy.data.objects.remove(o); info[f'{f}/{k}'] = ms; R.setdefault(f, {})[k] = me
    for f in FILES:
        d = np.load(f'work/{f}.npz'); M = json.load(open(f'work/{f}.json'))
        for k, me in M.items(): t, q = d[k+'/t'], d[k+'/q']; n = d[k+'/n'] if k+'/n' in d.files else None; keep(blu.mesh(k, d[k+'/v'], [a for a in (t, q) if len(a)], n, [m(x) for x in me['mats']], d[k+'/m']), f, k, me['mats'])
    z = np.load('work/env.npz')
    for n, mt in json.load(open('work/env.json')).items(): keep(blu.mesh(n, z[n+'/v'], [f for f in (z[n+'/t'], z[n+'/q']) if len(f)], z[n+'/n'], m('env_'+mt)), 'env', n, [mt])
    return info, R
def build():
    import blu; blu.clear(); info, R = make(); bpy.data.libraries.write(os.path.abspath(PATH+'.new'), set(bpy.data.meshes), compress=False); json.dump(info, open('work/assets.json', 'w')); os.replace(PATH+'.new', PATH); print('PRINT assets', len(info))
_c = {}
def get(kind):
    """dict name -> mesh datablock for one npz file, materials assigned from mats.py"""
    import mats
    if not _c:
        if fresh():
            info = json.load(open('work/assets.json'))
            with bpy.data.libraries.load(os.path.abspath(PATH), link=False) as (a, b): b.meshes = list(a.meshes)
            for me in b.meshes: f, k = me.name.split('/', 1); _c.setdefault(f, {})[k] = me
        else: print('PRINT assets are stale: slow path'); info, R = make(); _c.update(R)
        for q, ms in info.items():
            f, k = q.split('/', 1)
            if f == 'env': continue
            me = _c[f][k]
            for i, n in enumerate(ms): me.materials[i] = mats.get(n)
    return _c[kind]
if __name__ == '__main__': sys.path.insert(0, os.path.abspath('src')); build()
