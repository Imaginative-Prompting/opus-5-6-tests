import numpy as np, json, bpy, os
import blu, mats, math
def load(path, only=None, side=True):
    d = np.load(path); M = json.load(open(path.replace('.npz', '.json'))); R = {}
    for k, me in M.items():
        if only and k not in only: continue
        t, q = d[k+'/t'], d[k+'/q']; n = d[k+'/n'] if k+'/n' in d.files else None
        o = blu.mesh(k, d[k+'/v'], [a for a in (t, q) if len(a)], n, [mats.get(x) for x in me['mats']], d[k+'/m'])
        R[k] = o
        if side and me['mir']: R[k+'.R'] = blu.mirror(o, k+'.R')
    return R

FAX, RAX, FR, RR, FY, RY = 1.38, -1.32, .340, .362, .822, .820
def wheels(path='work/wheels.npz', steer=0.0, spin=0.0):
    """instances: returns dict name-> empty; children follow. caliper does not spin"""
    from mathutils import Matrix
    src = load(path, side=False); R = {}
    for k, o in src.items(): o.hide_render = True; o.hide_viewport = True
    for ax, x, r, y in (('F', FAX, FR, FY), ('R', RAX, RR, RY)):
        for sd, sg in (('L', 1), ('R', -1)):
            for k in ('tyre', 'rim', 'disc', 'caliper'):
                q = src[k+ax].copy(); q.name = f'{k}{ax}{sd}'; q.hide_render = False; q.hide_viewport = False
                bpy.context.scene.collection.objects.link(q)
                S = Matrix.Diagonal((1, sg, 1, 1)); st = Matrix.Rotation(steer if ax == 'F' else 0, 4, 'Z')
                ca = Matrix.Rotation(math.radians(-150 if ax == 'F' else -30), 4, 'Y')
                sp = Matrix.Rotation(spin, 4, 'Y') if k != 'caliper' else ca
                q.matrix_world = Matrix.Translation((x, sg*y, r)) @ st @ S @ sp
                R[q.name] = q
    return R
