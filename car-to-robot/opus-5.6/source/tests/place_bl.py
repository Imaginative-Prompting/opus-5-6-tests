import sys, os, json; sys.path.insert(0, os.path.abspath('src'))
import blu, bpy, math, mats, carload
from mathutils import Matrix
blu.clear(); blu.gpu(48, (720, 1080)); 
blu.world((.40, .46, .55), .8); blu.area((6, 6, 9), (0, 0, 4), 4, 2600, (1, .9, .8)); blu.area((5, -8, 6), (0, 0, 4), 5, 1500, (.8, .9, 1)); blu.area((-7, 2, 8), (0, 0, 4), 4, 1800)
bpy.ops.mesh.primitive_plane_add(size=80); bpy.context.object.data.materials.append(blu.principled('fl', Base_Color=(.2, .2, .21, 1), Roughness=.5))
D = json.load(open('work/place.json')); P = D['P']; J = D['J']
R = {}; R.update(carload.load('work/car.npz')); R.update(carload.load('work/fit.npz'))
mir = Matrix.Diagonal((1, -1, 1, 1))
for k, o in list(R.items()):
    b = k[:-2] if k.endswith('.R') else k
    if b not in P: o.hide_render = True; continue
    m = Matrix(P[b]); o.matrix_world = mir @ m if k.endswith('.R') else m
for k, o in carload.load('work/wheels.npz', side=False).items():
    w = 'wheel'+k[-1]
    for s in (0, 1):
        q = o.copy(); bpy.context.scene.collection.objects.link(q); m = Matrix(P[w]); q.matrix_world = mir @ m if s else m
    o.hide_render = True
dk = blu.principled('dk', Base_Color=(.05, .052, .057, 1), Metallic=.9, Roughness=.4)
def limb(a, b, r):
    a, b = [__import__('mathutils').Vector(v) for v in (a, b)]; d = b-a
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d.length, location=(a+b)/2, rotation=d.to_track_quat('Z', 'Y').to_euler(), vertices=12); bpy.context.object.data.materials.append(dk)
for s in (1, -1):
    f = lambda n: (J[n][0], s*J[n][1], J[n][2])
    for a, b, r in (('hip', 'knee', .20), ('knee', 'ankle', .20), ('shoulder', 'elbow', .15), ('elbow', 'wrist', .15)): limb(f(a), f(b), r)
    limb((0, 0, 5.35), f('shoulder'), .17); limb((0, 0, 3.5), f('hip'), .2); limb(f('wrist'), (.15, s*1.5, 2.3), .13)
limb(J['pelvis'], J['neck'], .30); limb(J['neck'], (.05, 0, 6.8), .24)
bpy.ops.mesh.primitive_cylinder_add(radius=.22, depth=1.8, location=(1.2, -2.6, .9)); bpy.context.object.data.materials.append(blu.principled('h', Base_Color=(.1, .3, .6, 1)))
cam = blu.camera((13, 0, 2.6), (0, 0, 3.5), 58)
os.makedirs('work/rob', exist_ok=True)
for n, f, t, l in (('front', (14, 0, 2.6), (0, 0, 3.5), 62), ('q', (9.5, 8.5, 1.8), (0, 0, 3.4), 55), ('side', (0, 14, 2.6), (0, 0, 3.5), 62), ('back', (-10, 8, 3.5), (0, 0, 3.5), 55)):
    blu.look(cam, f, t, l); blu.render(f'work/rob/{n}.png')
