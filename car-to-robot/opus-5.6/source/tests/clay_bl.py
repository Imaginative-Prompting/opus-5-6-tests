import sys, os; sys.path.insert(0, os.path.abspath('src')); sys.path.insert(0, os.path.abspath('tests'))
import blu, bpy, numpy as np
blu.clear(); blu.gpu(48); blu.studio()
d = np.load('work/clay.npz')
paint = blu.principled('paint', Base_Color=(.75, .16, .03, 1), Metallic=.35, Roughness=.35, Coat_Weight=1.0, Coat_Roughness=.03)
glass = blu.principled('glass', Base_Color=(.012, .013, .015, 1), Roughness=.03)
tyre = blu.principled('tyre', Base_Color=(.02, .02, .02, 1), Roughness=.7)
for k, m in (('', paint), ('2', glass)):
    o = blu.mesh('b'+k, d['v'+k], d['t'+k], d['n'+k], m); blu.mirror(o)
import math
for x, r, w, y in ((1.38, .34, .25, .83), (-1.32, .362, .32, .82)):
    for s in (1, -1):
        bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=w, vertices=96, location=(x, s*(y+.012), r), rotation=(math.pi/2, 0, 0))
        bpy.context.object.data.materials.append(tyre)
blu.sheet('work/clay', sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else ['side', 'front', 'top', 'f34', 'r34', 'rear'])
if 'ortho' in sys.argv or True:
    import ortho_bl; ortho_bl.ortho('work/clay')
