import sys, os; sys.path.insert(0, os.path.abspath('src')); sys.path.insert(0, os.path.abspath('tests'))
import blu, bpy, math, mats, carload
a = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
blu.clear(); s = blu.gpu(64); blu.studio()
carload.load('work/car.npz'); carload.load('work/fit.npz')
if os.path.exists('work/wheels.npz'):
    W = carload.wheels()
else:
    for x, r, w, y in ((1.38, .34, .25, .83), (-1.32, .362, .32, .82)):
        for q in (1, -1):
            bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=w, vertices=96, location=(x, q*(y+.012), r), rotation=(math.pi/2, 0, 0))
            bpy.context.object.data.materials.append(mats.get('rubber'))
v = [x for x in a if x in blu.VIEWS] or ['side', 'front', 'top', 'f34', 'r34', 'rear']
blu.sheet('work/clay', v)
if 'ortho' in a:
    import ortho_bl; ortho_bl.ortho('work/clay')
