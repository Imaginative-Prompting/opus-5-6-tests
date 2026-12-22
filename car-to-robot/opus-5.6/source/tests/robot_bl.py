import sys, os, json, math, zlib; sys.path.insert(0, os.path.abspath('src'))
import blu, bpy, mats, carload, numpy as np
from mathutils import Matrix, Vector
a = sys.argv[sys.argv.index('--')+1:]
D = json.load(open('work/robot.json')); PN = json.load(open('work/panels.json'))
blu.clear(); blu.gpu(64, (720, 1080)); blu.world((.40, .46, .55), .55); blu.area((8, 7, 9), (0, 0, 4), 3, 3800, (1, .84, .66)); blu.area((5, -9, 5), (0, 0, 4), 5, 1300, (.75, .87, 1)); blu.area((-8, 3, 8), (0, 0, 4), 4, 2200, (1, .9, .8))
bpy.ops.mesh.primitive_plane_add(size=80); bpy.context.object.data.materials.append(blu.principled('fl', Base_Color=(.15, .15, .16, 1), Roughness=.35))
MI = Matrix.Diagonal((1, -1, 1, 1)); C = bpy.context.scene.collection
def inst(o, m, right):
    q = o.copy(); C.objects.link(q); k = zlib.crc32(o.name.split('.')[0].encode()); q.color = ((k % 997)/997, (k % 991)/991+(.37 if right else 0), 0, 1); q.matrix_world = (MI @ m) if right else m; return q
R = carload.load('work/mech.npz', side=False)
for p in D['parts']:
    if p.get('mat_over'):
        me = R[p['mesh']].data
        for i in range(len(me.materials)): me.materials[i] = mats.get(p['mat_over'])
B = {k: Matrix(v) for k, v in {**D['BC'], **D['BL']}.items()}
for p in D['parts']:
    m = B[p['bone']] @ Matrix(p['L']); inst(R[p['mesh']], m, False)
    if p['mir']: inst(R[p['mesh']], m, True)
for d in D['dyn']:
    wa = B[d['b1']] @ Vector(d['A']); wb = B[d['b2']] @ Vector(d['B']); z = (wa-wb).normalized(); x = Vector((1, .01, .02)); x = (x-z*x.dot(z)).normalized(); y = z.cross(x)
    M0 = Matrix((x, y, z)).transposed().to_4x4(); L = (wa-wb).length; mb = Matrix.Translation(wa) @ M0; mr = Matrix.Translation(wb) @ M0 @ Matrix.Translation((0, 0, d['Lr']))
    for s in ((False, True) if d['mir'] else (False,)): inst(R[d['name']+'b'], mb, s); inst(R[d['name']+'r'], mr, s)
for o in R.values(): o.hide_render = True
if 'mech' not in a:
    CR = {}; CR.update(carload.load('work/car.npz', side=False)); CR.update(carload.load('work/fit.npz', side=False)); used = set()
    for g in PN['G'].values():
        for n in g['names']:
            m = Matrix(g['M']); used.add(n); inst(CR[n], m, False); inst(CR[n], m, True)
    for o in CR.values(): o.hide_render = True
    W = carload.load('work/wheels.npz', side=False)
    for k, o in W.items(): m = Matrix(PN['W'][k[-1]][1]) @ (Matrix.Rotation(math.radians(-120), 4, 'Y') if 'caliper' in k else Matrix()); inst(o, m, False); inst(o, m, True); o.hide_render = True
    print('PRINT unused', [k for k in CR if k not in used])
V = {'front': ((14, 0, 2.4), (0, 0, 3.45), 62), 'q': ((9.5, 8.5, 1.4), (0, 0, 3.4), 55), 'side': ((0, 14, 2.6), (0, 0, 3.5), 62), 'back': ((-10, 8, 3.5), (0, 0, 3.5), 55),
     'chest': ((6.0, 3.2, 4.6), (0, 0, 5.05), 62), 'leg': ((4.6, 3.6, 1.5), (0, .5, 1.6), 50), 'arm': ((4.0, 5.2, 3.6), (0, 1.4, 4.0), 60), 'foot': ((3.2, 2.6, .9), (.1, .7, .45), 60), 'head': ((3.0, 1.1, 6.0), (0, 0, 6.35), 75), 'headf': ((3.4, 0, 6.2), (0, 0, 6.35), 75), 'hand': ((2.4, 4.0, 2.4), (.1, 1.55, 2.5), 70)}
cam = blu.camera((13, 0, 2.6), (0, 0, 3.5), 58); os.makedirs('work/rob', exist_ok=True)
for n in [x for x in a if x in V]:
    s = bpy.context.scene; s.render.resolution_x, s.render.resolution_y = (720, 1080) if n in ('front', 'q', 'side', 'back') else (1080, 900); blu.look(cam, *V[n]); blu.render(f'work/rob/{n}.png')
