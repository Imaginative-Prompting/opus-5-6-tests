"""Blender helpers"""
import bpy, numpy as np, math, os, sys
from mathutils import Matrix, Vector

def gpu(samples=64, res=(960, 540), denoise=True, bounces=8):
    p = bpy.context.preferences.addons['cycles'].preferences
    p.compute_device_type = 'METAL'; p.refresh_devices()
    for d in p.devices: d.use = d.type == 'METAL'
    s = bpy.context.scene
    s.render.engine = 'CYCLES'; c = s.cycles
    c.device = 'GPU'; c.samples = samples; c.use_denoising = denoise
    c.denoising_use_gpu = True; c.use_adaptive_sampling = True; c.adaptive_threshold = .02
    c.max_bounces = bounces; c.sample_clamp_indirect = 8
    s.render.resolution_x, s.render.resolution_y = res; s.render.resolution_percentage = 100
    s.render.use_persistent_data = True
    s.view_settings.view_transform = 'AgX'
    return s

def clear():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def mesh(name, v, f, n=None, mat=None, midx=None, smooth=True, coll=None):
    """f: (m,3) or (m,4) int array, or list of such arrays"""
    me = bpy.data.meshes.new(name)
    fs = f if isinstance(f, (list, tuple)) and np.ndim(f[0]) == 2 else [f]
    fs = [np.asarray(a, np.int32) for a in fs if len(a)]
    nl = sum(a.size for a in fs); nf = sum(len(a) for a in fs)
    me.vertices.add(len(v)); me.vertices.foreach_set('co', np.asarray(v, np.float32).ravel())
    me.loops.add(nl); me.loops.foreach_set('vertex_index', np.concatenate([a.ravel() for a in fs]))
    tot = np.concatenate([np.full(len(a), a.shape[1], np.int32) for a in fs])
    st = np.concatenate([[0], np.cumsum(tot)[:-1]]).astype(np.int32)
    me.polygons.add(nf); me.polygons.foreach_set('loop_start', st)
    if midx is not None: me.polygons.foreach_set('material_index', np.asarray(midx, np.int32))
    me.update(calc_edges=True)
    me.polygons.foreach_set('use_smooth', np.full(nf, smooth))
    if n is not None: me.normals_split_custom_set_from_vertices(np.asarray(n, np.float32))
    o = bpy.data.objects.new(name, me)
    (coll or bpy.context.scene.collection).objects.link(o)
    if mat is not None:
        for m in (mat if isinstance(mat, (list, tuple)) else [mat]): me.materials.append(m)
    return o

def mirror(o, name=None):
    q = o.copy(); q.name = name or o.name+'_R'; q.scale = (1, -1, 1)
    o.users_collection[0].objects.link(q); return q

def principled(name, **kw):
    m = bpy.data.materials.new(name)
    if not m.use_nodes: m.use_nodes = True
    b = m.node_tree.nodes.get('Principled BSDF')
    for k, val in kw.items():
        b.inputs[k.replace('_', ' ')].default_value = val
    return m

def look(cam, frm, to, lens=50, roll=0):
    cam.location = frm
    d = Vector(to)-Vector(frm)
    q = d.to_track_quat('-Z', 'Y')
    cam.rotation_mode = 'QUATERNION'
    cam.rotation_quaternion = q @ Matrix.Rotation(roll, 3, 'Z').to_quaternion()
    cam.data.lens = lens

def camera(frm, to, lens=50):
    c = bpy.data.cameras.new('cam'); o = bpy.data.objects.new('cam', c)
    bpy.context.scene.collection.objects.link(o); bpy.context.scene.camera = o
    look(o, frm, to, lens); return o

def area(loc, to, size, power, color=(1, 1, 1), sy=None):
    l = bpy.data.lights.new('area', 'AREA'); l.energy = power; l.size = size; l.color = color
    if sy: l.shape = 'RECTANGLE'; l.size_y = sy
    o = bpy.data.objects.new('area', l); bpy.context.scene.collection.objects.link(o)
    o.location = loc; o.rotation_mode = 'QUATERNION'
    o.rotation_quaternion = (Vector(to)-Vector(loc)).to_track_quat('-Z', 'Y'); return o

def world(color=(.5, .5, .5), strength=1.0):
    w = bpy.data.worlds.new('w'); bpy.context.scene.world = w
    if not w.use_nodes: w.use_nodes = True
    bg = w.node_tree.nodes.get('Background')
    bg.inputs[0].default_value = (*color, 1); bg.inputs[1].default_value = strength
    return w

def render(path):
    bpy.context.scene.render.filepath = os.path.abspath(path)
    bpy.context.scene.render.image_settings.file_format = 'PNG'
    bpy.ops.render.render(write_still=True)

def studio():
    """neutral car studio: dark floor, big overhead softboxes for readable highlights"""
    world((.32, .35, .40), .55)
    area((0, 0, 5.5), (0, 0, 0), 3.0, 420, sy=7.5)
    area((7, 5, 2.8), (0, 0, .5), 2.2, 380, (1, .93, .85), sy=5)
    area((-7, 4.5, 3.0), (0, 0, .5), 2.2, 330, (.85, .92, 1), sy=5)
    fl = bpy.data.meshes.new('floor'); s = 40
    fl.from_pydata([(-s, -s, 0), (s, -s, 0), (s, s, 0), (-s, s, 0)], [], [(0, 1, 2, 3)])
    o = bpy.data.objects.new('floor', fl); bpy.context.scene.collection.objects.link(o)
    fl.materials.append(principled('floor', Base_Color=(.16, .165, .17, 1), Roughness=.35))

VIEWS = {
 'side': ((0, 12, .75), (0, 0, .58), 85), 'front': ((13, 0, .9), (0, 0, .55), 110),
 'rear': ((-13, 0, .9), (0, 0, .55), 110), 'top': ((0.01, 0, 14), (0, 0, 0), 92),
 'f34': ((6.2, 4.6, 1.5), (.25, 0, .48), 46), 'r34': ((-6.0, 4.8, 1.9), (-.25, 0, .5), 46),
 'low': ((4.6, 2.9, .55), (.6, 0, .52), 35), 'wheelF': ((1.9, 2.9, .55), (1.38, .9, .34), 70), 'wheelR': ((-2.0, 2.9, .55), (-1.32, .9, .36), 70),
 'nose': ((4.1, 1.3, .75), (1.9, .35, .42), 50), 'tail': ((-4.2, 1.6, .95), (-1.9, .3, .55), 45), 'side34': ((1.2, 4.6, 1.2), (-.3, .5, .55), 50),
 'detail': ((3.6, 1.9, .95), (1.5, .55, .55), 50)}
def sheet(outdir, names, res=(960, 540)):
    os.makedirs(outdir, exist_ok=True)
    cam = bpy.context.scene.camera or camera((5, 5, 2), (0, 0, 0))
    for nme in names:
        f, t, l = VIEWS[nme]; look(cam, f, t, l)
        if nme == 'top': cam.rotation_quaternion = Matrix.Rotation(math.pi/2, 3, 'Z').to_quaternion()
        render(f'{outdir}/{nme}.png')
