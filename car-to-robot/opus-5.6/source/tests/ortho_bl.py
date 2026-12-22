# orthographic blueprint renders with known scale -> grid drawn by ortho_grid.py
import sys, os; sys.path.insert(0, os.path.abspath('src')); sys.path.insert(0, os.path.abspath('tests'))
import blu, bpy, math
from mathutils import Matrix, Vector
def ortho(outdir, H=1.6, span=4.9, res=(1960, 640)):
    os.makedirs(outdir, exist_ok=True)
    s = bpy.context.scene
    s.render.resolution_x, s.render.resolution_y = res
    c = bpy.data.cameras.new('o'); c.type = 'ORTHO'; c.ortho_scale = span
    o = bpy.data.objects.new('o', c); s.collection.objects.link(o); s.camera = o
    o.rotation_mode = 'QUATERNION'
    V = {'side': ((0, 20, .55), 'Y'), 'top': ((0, 0, 20), 'Z'), 'front': ((20, 0, .55), 'X'), 'rear': ((-20, 0, .55), '-X')}
    for n, (p, ax) in V.items():
        o.location = p
        # image right = -x for side (nose left), up = z ; top: right=-x, up=-y ... keep nose left everywhere
        if ax == 'Y': R = Matrix(((-1, 0, 0), (0, 0, 1), (0, 1, 0))).transposed()
        if ax == 'Z': R = Matrix(((-1, 0, 0), (0, -1, 0), (0, 0, 1))).transposed()
        if ax == 'X': R = Matrix(((0, 1, 0), (0, 0, 1), (1, 0, 0))).transposed()
        if ax == '-X': R = Matrix(((0, -1, 0), (0, 0, 1), (-1, 0, 0))).transposed()
        o.rotation_quaternion = R.to_quaternion()
        blu.render(f'{outdir}/o_{n}.png')
