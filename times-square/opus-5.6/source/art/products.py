# Product pictures for the ads: every object is modelled here from profiles and simple solids, then rendered with Cycles on a clear background.
# render -- -P art/products.py -- name name ...
import bpy, bmesh, math, random, sys, os
from mathutils import Vector, Matrix
OUT = os.path.join(os.getcwd(), 'build', 'products'); os.makedirs(OUT, exist_ok=True)
A = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else []
SF = '/System/Library/Fonts/Supplemental/'
def clear():
    bpy.ops.wm.read_factory_settings(use_empty=True)
def rgb(h, a=1): return tuple(((int(h[i:i + 2], 16) / 255) ** 2.2) for i in (1, 3, 5)) + (a,)
def mat(c='#808080', rough=.4, metal=0, trans=0, ior=1.45, coat=0, emit=0, sheen=0, bump=None):
    m = bpy.data.materials.new('m'); m.use_nodes = True; b = m.node_tree.nodes['Principled BSDF']; b.inputs['Base Color'].default_value = rgb(c) if isinstance(c, str) else c
    b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal; b.inputs['Transmission Weight'].default_value = trans; b.inputs['IOR'].default_value = ior; b.inputs['Coat Weight'].default_value = coat; b.inputs['Sheen Weight'].default_value = sheen
    if emit: b.inputs['Emission Color'].default_value = rgb(c); b.inputs['Emission Strength'].default_value = emit
    if bump:
        t = m.node_tree; n = t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = bump[0]; n.inputs['Detail'].default_value = 6; k = t.nodes.new('ShaderNodeBump'); k.inputs['Strength'].default_value = bump[1]; k.inputs['Distance'].default_value = bump[2]; t.links.new(n.outputs['Fac'], k.inputs['Height']); t.links.new(k.outputs['Normal'], b.inputs['Normal'])
        if len(bump) > 3: r = t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = rgb(bump[3]); r.color_ramp.elements[1].color = rgb(bump[4]); r.color_ramp.elements[0].position = .35; r.color_ramp.elements[1].position = .65; t.links.new(n.outputs['Fac'], r.inputs['Fac']); t.links.new(r.outputs['Color'], b.inputs['Base Color'])
    return m
def obj(me, m, name='o', smooth=True):
    o = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(o); o.data.materials.append(m)
    if smooth: me.polygons.foreach_set('use_smooth', [True] * len(me.polygons))
    return o
def lathe(prof, m, seg=96, rfn=None, axis='z'):
    vs, fs = [], []
    for i, (r, z) in enumerate(prof):
        for k in range(seg): a = k / seg * math.tau; q = r * (rfn(a, z) if rfn else 1); vs.append((q * math.cos(a), q * math.sin(a), z))
    for i in range(len(prof) - 1):
        for k in range(seg): a = i * seg + k; b = i * seg + (k + 1) % seg; fs.append((a, b, b + seg, a + seg))
    me = bpy.data.meshes.new('l'); me.from_pydata(vs, [], fs); me.update(); return obj(me, m)
def spline(p, n=8):
    o = []
    for i in range(len(p) - 1):
        a, b, c, d = p[max(0, i - 1)], p[i], p[i + 1], p[min(len(p) - 1, i + 2)]
        for k in range(n): t = k / n; o.append(tuple(.5 * ((2 * b[j]) + (-a[j] + c[j]) * t + (2 * a[j] - 5 * b[j] + 4 * c[j] - d[j]) * t * t + (-a[j] + 3 * b[j] - 3 * c[j] + d[j]) * t ** 3) for j in range(2)))
    return o + [p[-1]]
def box(x, y, z, m, bev=.05, seg=6, loc=(0, 0, 0)):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); [setattr(v, 'co', Vector((v.co.x * x, v.co.y * y, v.co.z * z))) for v in bm.verts]
    if bev: bmesh.ops.bevel(bm, geom=bm.edges[:] + bm.verts[:], offset=bev, segments=seg, affect='EDGES', profile=.5)
    me = bpy.data.meshes.new('b'); bm.to_mesh(me); o = obj(me, m); o.location = loc
    return o
def rrect(w, h, r, d, m, loc=(0, 0, 0), bev=.0, seg=10): # rounded-rectangle slab in xz, thickness along y
    pts = []
    for cx, cz, a0 in ((w / 2 - r, h / 2 - r, 0), (-w / 2 + r, h / 2 - r, 90), (-w / 2 + r, -h / 2 + r, 180), (w / 2 - r, -h / 2 + r, 270)):
        for k in range(seg + 1): a = math.radians(a0 + 90 * k / seg); pts.append((cx + r * math.cos(a), cz + r * math.sin(a)))
    bm = bmesh.new(); f = bm.faces.new([bm.verts.new((x, 0, z)) for x, z in pts]); e = bmesh.ops.extrude_face_region(bm, geom=[f]); [setattr(v, 'co', v.co + Vector((0, d, 0))) for v in e['geom'] if isinstance(v, bmesh.types.BMVert)]
    if bev: bmesh.ops.bevel(bm, geom=[q for q in bm.edges if abs(q.verts[0].co.y - q.verts[1].co.y) < 1e-6], offset=bev, segments=4, affect='EDGES')
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); me = bpy.data.meshes.new('r'); bm.to_mesh(me); o = obj(me, m, smooth=False); o.location = loc; return o
def ball(r, m, loc=(0, 0, 0), sc=(1, 1, 1), seg=48):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg // 2, radius=r); me = bpy.data.meshes.new('s'); bm.to_mesh(me); o = obj(me, m); o.location = loc; o.scale = sc; return o
def word(s, font, size, m, loc, rot=(math.pi / 2, 0, 0), ext=.004):
    c = bpy.data.curves.new('t', 'FONT'); c.body = s; c.font = bpy.data.fonts.load(font); c.size = size; c.extrude = ext; c.align_x = 'CENTER'; c.align_y = 'CENTER'; o = bpy.data.objects.new('t', c); bpy.context.collection.objects.link(o); o.data.materials.append(m); o.location = loc; o.rotation_euler = rot; return o
def area(loc, at, size, power, c='#ffffff', sy=None):
    l = bpy.data.lights.new('a', 'AREA'); l.energy = power; l.size = size; l.color = rgb(c)[:3]
    if sy: l.shape = 'RECTANGLE'; l.size_y = sy
    o = bpy.data.objects.new('a', l); bpy.context.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(at) - Vector(loc)).to_track_quat('-Z', 'Y').to_euler(); return o
def shoot(name, cam=(0, -7, 1), at=(0, 0, 0), lens=70, w=640, h=640, spp=220, lights=True, world=.35):
    s = bpy.context.scene; c = bpy.data.cameras.new('c'); c.lens = lens; o = bpy.data.objects.new('c', c); s.collection.objects.link(o); o.location = cam; o.rotation_euler = (Vector(at) - Vector(cam)).to_track_quat('-Z', 'Y').to_euler(); s.camera = o
    if lights: area((-4, -3, 4), at, 3, 420); area((4.5, -2, 2), at, 1.2, 260, '#fff2e0', 5); area((0, 4, 4), at, 3, 380, '#dfe9ff'); area((-3.5, -1.5, -.5), at, .6, 120, '#ffffff', 5)
    w0 = bpy.data.worlds.new('w'); s.world = w0; w0.use_nodes = True; w0.node_tree.nodes['Background'].inputs[1].default_value = world; w0.node_tree.nodes['Background'].inputs[0].default_value = (1, 1, 1, 1)
    s.render.engine = 'CYCLES'; p = bpy.context.preferences.addons['cycles'].preferences; p.compute_device_type = 'METAL'; p.get_devices(); [setattr(d, 'use', True) for d in p.devices]; s.cycles.device = 'GPU'; s.cycles.samples = spp; s.cycles.use_denoising = False; s.cycles.use_adaptive_sampling = True; s.cycles.adaptive_threshold = .01; s.cycles.max_bounces = 14; s.cycles.transparent_max_bounces = 12; s.cycles.caustics_refractive = False; s.cycles.sample_clamp_indirect = 4
    s.render.film_transparent = True; s.cycles.film_transparent_glass = True; s.render.resolution_x = w; s.render.resolution_y = h; s.render.resolution_percentage = 100; s.view_settings.view_transform = 'Filmic'; s.view_settings.look = 'High Contrast'; s.view_settings.exposure = .35; s.render.image_settings.file_format = 'PNG'; s.render.image_settings.color_mode = 'RGBA'; s.render.filepath = os.path.join(OUT, name + '.png'); bpy.ops.render.render(write_still=True)
def drops(o, n, seed, r=(.006, .022), zr=(-9, 9)):
    random.seed(seed); me = o.data; m = mat('#ffffff', .02, 0, 1, 1.33); F = [f for f in me.polygons if zr[0] < f.center.z < zr[1]]
    for _ in range(n): f = random.choice(F); q = random.uniform(*r) * random.random() ** .5 + .003; c = o.matrix_world @ f.center; b = ball(q, m, c + f.normal * q * .15, (1, 1, 1), 12); b.scale = (1, 1, 1.25)
def coke():
    P = [(.0, .02), (.24, .0), (.285, .04), (.30, .12), (.318, .30), (.322, .42), (.292, .62), (.268, .78), (.275, .92), (.318, 1.10), (.336, 1.24), (.326, 1.38), (.276, 1.55), (.196, 1.74), (.146, 1.90), (.124, 2.06), (.120, 2.20), (.136, 2.23), (.138, 2.28), (.122, 2.31)]
    def rib(a, z): k = max(0, math.sin((z - .10) / .72 * math.pi)) if .10 < z < .82 else (max(0, math.sin((z - 1.40) / .52 * math.pi)) if 1.40 < z < 1.92 else 0); return 1 + .022 * k * math.cos(a * 12)
    g = lathe(spline(P), mat('#e9f5ee', .02, 0, 1, 1.5), 192, rib); inn = [(max(0, r - .022), z + .02) for r, z in P if z < 1.93]; inn.append((.0, inn[-1][1])); lathe(spline(inn), mat('#2a0a04', .05, 0, .55, 1.34), 128, rib)
    lathe([(.3225, 1.02 + .0), (.3405, 1.14), (.3435, 1.24), (.3375, 1.34)], mat('#d5001c', .35, 0, 0, 1.45, .6), 128); lathe([(.0, 2.41), (.10, 2.41), (.135, 2.395), (.148, 2.34), (.152, 2.27)], mat('#d5001c', .3, .4, coat=1), 96, lambda a, z: 1 + (.035 * math.cos(a * 21) if z < 2.36 else 0)); drops(g, 520, 3, zr=(.1, 2.0)); shoot('r_coke', (0, -7.4, 1.6), (0, 0, 1.2), 72, 480, 900)
def bottle():
    P = [(0, 0), (.27, 0), (.31, .05), (.315, .5), (.315, 1.15), (.30, 1.3), (.2, 1.55), (.125, 1.75), (.115, 2.1), (.135, 2.13), (.135, 2.2), (.115, 2.22)]; g = lathe(spline(P), mat('#0f7a2f', .03, 0, 1, 1.5), 128); lathe(spline([(max(0, r - .02), z + .02) for r, z in P if z < 1.7] + [(0, 1.74)]), mat('#4f6a10', .05, 0, .8, 1.34), 96)
    lathe([(.3185, .42), (.3195, .5), (.3195, .98), (.3185, 1.06)], mat('#f4f1e4', .5), 128); lathe([(.3205, .62), (.3208, .86)], mat('#b5121b', .4), 128); lathe([(0, 2.31), (.12, 2.30), (.145, 2.24), (.148, 2.17)], mat('#c9a227', .25, 1), 96, lambda a, z: 1 + (.03 * math.cos(a * 21) if z < 2.28 else 0)); drops(g, 360, 5, zr=(.1, 1.7)); shoot('r_bottle', (0, -7.4, 1.4), (0, 0, 1.12), 74, 480, 860)
def burger():
    random.seed(2); bun = mat('#c77a2c', .38, coat=.25, bump=(2.4, .25, .1, '#b0621c', '#dd9a4a')); crumb = mat('#f0d6a0', .8); P = spline([(0, .62), (.35, .60), (.72, .50), (.98, .28), (1.04, .08), (.98, -.04), (.6, -.05), (0, -.05)]); t = lathe(P, bun); t.location.z = 1.02
    s = mat('#f7ecd0', .5)
    for _ in range(150): a = random.random() * math.tau; r = math.sqrt(random.random()) * .92; z = 1.02 + .62 * math.sqrt(max(0, 1 - (r / 1.03) ** 2.2)) + .005; o = ball(.034, s, (r * math.cos(a), r * math.sin(a), z), (1.5, .8, .5), 12); o.rotation_euler = (random.random(), random.random(), random.random() * 3)
    lathe(spline([(0, -.02), (.9, -.02), (1.0, .06), (1.02, .2), (.95, .3), (0, .3)]), bun).location.z = .02
    p = lathe(spline([(0, 0), (.95, 0), (1.06, .06), (1.08, .15), (1.02, .24), (0, .24)]), mat('#4a2412', .55, bump=(9, .9, .12, '#2c1208', '#6d3a1c')), 160, lambda a, z: 1 + .018 * math.sin(a * 9) + .012 * math.sin(a * 23)); p.location.z = .34
    q = lathe(spline([(0, 0), (.95, 0), (1.06, .06), (1.08, .15), (1.02, .24), (0, .24)]), mat('#4a2412', .55, bump=(9, .9, .12, '#2c1208', '#6d3a1c')), 160, lambda a, z: 1 + .018 * math.sin(a * 8 + 1)); q.location.z = .66
    for z0, rot in ((.585, .2), (.905, .9)):
        N = 40; vs = []; fs = []
        for i in range(N + 1):
            for j in range(N + 1): x, y = (i / N - .5) * 2.05, (j / N - .5) * 2.05; r = math.hypot(x, y); vs.append((x, y, -.0 - max(0, r - .98) * .75))
        for i in range(N):
            for j in range(N): a = i * (N + 1) + j; fs.append((a, a + 1, a + N + 2, a + N + 1))
        me = bpy.data.meshes.new('ch'); me.from_pydata(vs, [], fs); o = obj(me, mat('#ffb01f', .32, coat=.3)); o.location.z = z0 + .02; o.rotation_euler.z = rot; md = o.modifiers.new('s', 'SOLIDIFY'); md.thickness = .035
    vs, fs = [], []; S = 220
    for i in range(9):
        for k in range(S): a = k / S * math.tau; r = .5 + i / 8 * .66; w = (i / 8) ** 2 * .085; vs.append((r * math.cos(a), r * math.sin(a), w * math.sin(a * 19 + math.sin(a * 5) * 2) - (i / 8) ** 3 * .05))
    for i in range(8):
        for k in range(S): a = i * S + k; b = i * S + (k + 1) % S; fs.append((a, b, b + S, a + S))
    me = bpy.data.meshes.new('le'); me.from_pydata(vs, [], fs); o = obj(me, mat('#6fae2e', .4, trans=.1, coat=.2)); o.location.z = .985; o.modifiers.new('s', 'SOLIDIFY').thickness = .014
    for k in range(3): a = k * 2.1 + .4; lathe([(0, 0), (.42, 0), (.45, .03), (.42, .06), (0, .06)], mat('#d5281c', .25, coat=.6), 48).location = (.52 * math.cos(a), .52 * math.sin(a), .93)
    shoot('r_burger', (0, -8, 2.3), (0, 0, .82), 82, 760, 600)
def candy():
    C = ['#e4002b', '#ffd100', '#0072ce', '#43b02a', '#ff6a13']; pos = [(-.62, 0, .1, .5, .2), (.62, .1, .0, -.45, -.3), (0, -.55, .55, .2, .1), (-.1, -.2, -.62, .4, -.2), (.15, .5, .35, .1, .6)]; w = mat('#ffffff', .5)
    for c, (x, y, z, rx, rz) in zip(C, pos): o = ball(.62, mat(c, .22, coat=.8), (x, y, z), (1, .56, 1)); o.rotation_euler = (rx * .6, 0, rz); t = word('m', SF + 'Arial Rounded Bold.ttf', .62, w, (0, -.632, .03), ext=.01); t.parent = o
    shoot('r_candy', (0, -7, .4), (0, 0, 0), 78)
def speaker():
    d = mat('#141416', .5, bump=(160, .7, .01)); o = lathe(spline([(0, -1.1), (.40, -1.1), (.46, -1.04), (.48, -.9), (.48, .9), (.46, 1.04), (.40, 1.1), (0, 1.1)]), d); o.rotation_euler = (0, math.pi / 2, 0)
    for s in (-1, 1): r = lathe(spline([(0, 1.13), (.28, 1.12), (.34, 1.09)]), mat('#2a2a2e', .25, .6)); r.rotation_euler = (0, s * math.pi / 2, 0); k = lathe([(.36, 1.10), (.39, 1.12), (.42, 1.10)], mat('#a50034', .3, .7)); k.rotation_euler = (0, s * math.pi / 2, 0)
    word('LG', SF + 'Arial Bold.ttf', .2, mat('#e8e8ea', .3, .8), (0, -.485, 0)); shoot('r_speaker', (2.6, -7, 1.5), (0, 0, 0), 84, 760, 480)
def phone():
    fr = mat('#7d8894', .22, 1); gl = mat('#050608', .05, coat=1)
    def ph(loc, rz, back):
        e = bpy.data.objects.new('e', None); bpy.context.collection.objects.link(e); b = rrect(1.02, 2.14, .15, .10, fr, bev=.02); s = rrect(.97, 2.09, .13, .004, mat('#a9b6d6', .35, .2) if back else gl, (0, -.003 if not back else .102, 0)); P = [b, s]
        if back:
            for k in range(3): c = lathe([(0, .045), (.115, .045), (.125, .03), (.125, 0)], mat('#1a1c20', .15, .8)); c.rotation_euler = (-math.pi / 2, 0, 0); c.location = (.31, .10, .82 - k * .30); g = lathe([(0, .05), (.075, .05)], mat('#06070c', .03, coat=1)); g.rotation_euler = (-math.pi / 2, 0, 0); g.location = c.location; P += [c, g]
        else:
            m = bpy.data.materials.new('scr'); m.use_nodes = True; t = m.node_tree; p = t.nodes['Principled BSDF']; tc = t.nodes.new('ShaderNodeTexCoord'); n = t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.1; n.inputs['Distortion'].default_value = 3.0; r = t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = rgb('#1b2cff'); r.color_ramp.elements[1].color = rgb('#ffb36b'); q = r.color_ramp.elements.new(.5); q.color = rgb('#c23bff'); t.links.new(tc.outputs['Object'], n.inputs['Vector']); t.links.new(n.outputs['Fac'], r.inputs['Fac']); t.links.new(r.outputs['Color'], p.inputs['Emission Color']); p.inputs['Emission Strength'].default_value = 1.3; p.inputs['Base Color'].default_value = (0, 0, 0, 1); p.inputs['Roughness'].default_value = .05
            P += [rrect(.935, 2.05, .115, .002, m, (0, -.006, 0)), ball(.028, mat('#000000', .1), (0, -.008, .93), (1, .2, 1), 16)]
        for o in P: o.parent = e
        e.location = loc; e.rotation_euler = (0, 0, rz); return e
    ph((-.42, 0, 0), .32, False); ph((.50, .55, .12), math.pi + .42, True) if False else ph((.52, .5, .1), -.35 + math.pi, True); shoot('r_phone', (0, -8, .35), (0, .1, 0), 88, 600, 760)
def lipstick():
    g = mat('#d9a441', .18, 1); lathe([(0, 0), (.30, 0), (.31, .02), (.31, .78), (.30, .8), (0, .8)], mat('#0a0a0c', .12, coat=1)); lathe([(.24, .8), (.255, .82), (.255, 1.2), (.245, 1.22), (0, 1.22)], g); r = lathe(spline([(.20, 1.2), (.205, 1.7), (.205, 2.02), (.19, 2.18), (.14, 2.3), (.07, 2.36), (0, 2.38)]), mat('#c4122f', .28, coat=.4), 96)
    for v in r.data.vertices:
        if v.co.z > 1.72: v.co.z -= max(0, (v.co.z - 1.72)) * (.5 + v.co.x / .42) * .8
    shoot('r_lipstick', (0, -7.5, 1.7), (0, 0, 1.15), 76, 380, 860)
def perfume():
    box(1.3, .5, 1.4, mat('#fff6e8', .01, 0, 1, 1.5), .09, 8, (0, 0, .72)); box(1.08, .32, 1.02, mat('#f2a93b', .02, 0, .9, 1.34), .05, 6, (0, 0, .64)); g = mat('#e0b04a', .15, 1); lathe([(0, 1.40), (.22, 1.40), (.22, 1.52), (.0, 1.52)], g).location.z = .02; box(.52, .4, .5, mat('#141014', .08, coat=1), .05, 6, (0, 0, 1.80)); word('NUIT', SF + 'Didot.ttc', .2, g, (0, -.262, .72)); word('NEW YORK', SF + 'Didot.ttc', .07, g, (0, -.262, .56)); shoot('r_perfume', (1.0, -7.5, 1.7), (0, 0, 1.0), 82, 540, 760)
def gear(n, r, t, m, loc, hole=.3):
    vs = [];
    for k in range(n * 4): a = k / (n * 4) * math.tau; q = r if k % 4 < 2 else r * .84; vs.append((q * math.cos(a), q * math.sin(a)))
    bm = bmesh.new(); O = [bm.verts.new((x, y, 0)) for x, y in vs]; I = [bm.verts.new((x * hole / math.hypot(x, y) * r, y * hole / math.hypot(x, y) * r, 0)) for x, y in vs]; N = len(vs); [bm.faces.new((O[i], O[(i + 1) % N], I[(i + 1) % N], I[i])) for i in range(N)]; me = bpy.data.meshes.new('g'); bm.to_mesh(me); o = obj(me, m, smooth=False); o.location = loc; o.modifiers.new('s', 'SOLIDIFY').thickness = t; return o
def watch(name, case, dial, strap, hands, mech):
    e = bpy.data.objects.new('e', None); bpy.context.collection.objects.link(e); B = [lathe(spline([(.74, -.13), (.86, -.11), (.92, 0), (.88, .13), (.80, .17), (.76, .16)]), case, 128), lathe([(0, .0), (.78, .0)], dial, 96), lathe([(0, .175), (.70, .172), (.765, .15)], mat('#ffffff', .0, 0, 1, 1.4), 96)]
    c = lathe([(0, 0), (.09, 0), (.1, .02), (.1, .12), (.0, .13)], case, 40, lambda a, z: 1 + .04 * math.cos(a * 16)); c.rotation_euler = (0, math.pi / 2, 0); c.location = (.9, 0, 0); B.append(c)
    for k in range(12): a = k * math.tau / 12; b = box(.05 if k % 3 else .075, .16, .02, hands, .006, 2, (.62 * math.sin(a), .62 * math.cos(a), .03)); b.rotation_euler.z = -a; B.append(b)
    for L, w, a in ((.42, .055, 1.0), (.60, .04, -.95)): b = box(w, L, .02, hands, .006, 2, (L / 2 * math.sin(a) * .86, L / 2 * math.cos(a) * .86, .09)); b.rotation_euler.z = -a; B.append(b)
    B.append(ball(.05, hands, (0, 0, .1), (1, 1, .5), 24))
    if mech:
        go = mat('#c98a3a', .25, 1); st = mat('#b9c0c8', .25, 1)
        for n, r, x, y, m in ((40, .30, -.22, -.26, go), (28, .20, .24, -.18, st), (24, .17, .12, .30, go), (18, .13, -.30, .22, st), (14, .10, .36, .16, go)): B.append(gear(n, r, .03, m, (x, y, .02)))
    vs, fs = [], []; W = .46
    for sgn in (1, -1):
        base = len(vs)
        for i in range(25): t = i / 24; y = sgn * (.80 + t * 1.25); z = -.02 - .95 * t ** 1.7; w = W * (1 - .22 * t); vs += [(-w, y, z), (w, y, z)]
        for i in range(24): a = base + i * 2; fs.append((a, a + 1, a + 3, a + 2))
    me = bpy.data.meshes.new('st'); me.from_pydata(vs, [], fs); o = obj(me, strap); o.modifiers.new('s', 'SOLIDIFY').thickness = .085; bv = o.modifiers.new('b', 'BEVEL'); bv.width = .025; bv.segments = 3; B.append(o)
    for b in B: b.parent = e
    e.rotation_euler = (math.radians(68), 0, math.radians(-14)); shoot(name, (0, -8, .9), (0, 0, -.12), 84, 620, 760)
def watch1(): watch('r_watch', mat('#3a3d42', .28, 1), mat('#101216', .4, .5), mat('#17181b', .7, bump=(60, .4, .02)), mat('#ff7a2a', .3, .3), True)
def watch2(): watch('r_watch2', mat('#19c2b5', .3, coat=.6), mat('#ff8a1f', .4), mat('#f2f4f5', .35, coat=.4), mat('#1233c9', .3), False)
def donut():
    random.seed(9)
    def tor(R, r, m, fn=None, seg=128, sg=48):
        vs, fs = [], []
        for i in range(seg):
            for j in range(sg): a, b = i / seg * math.tau, j / sg * math.tau; q = r * (fn(a, b) if fn else 1); vs.append(((R + q * math.cos(b)) * math.cos(a), (R + q * math.cos(b)) * math.sin(a), q * math.sin(b)))
        for i in range(seg):
            for j in range(sg): fs.append((i * sg + j, ((i + 1) % seg) * sg + j, ((i + 1) % seg) * sg + (j + 1) % sg, i * sg + (j + 1) % sg))
        me = bpy.data.meshes.new('t'); me.from_pydata(vs, [], fs); return obj(me, m)
    tor(.72, .40, mat('#d08a3c', .55, bump=(3, .3, .1, '#b9722a', '#e2a75c'))); tor(.72, .42, mat('#ff7fb2', .18, coat=.8), lambda a, b: (1.0 if math.sin(b) > -.05 + .22 * math.sin(a * 7) + .1 * math.sin(a * 13 + 1) else .93)); C = [mat(c, .3) for c in ('#ffffff', '#ffd100', '#00a3e0', '#e4002b', '#43b02a')]
    for _ in range(170): a, b = random.random() * math.tau, random.uniform(.35, 2.8); r = .43; o = box(.12, .032, .032, random.choice(C), .014, 3, ((.72 + r * math.cos(b)) * math.cos(a), (.72 + r * math.cos(b)) * math.sin(a), r * math.sin(b))); o.rotation_euler = (random.random() * .6, b - math.pi / 2 if False else random.random() * .5, random.random() * 3.1)
    shoot('r_donut', (0, -6, 5.2), (0, 0, 0), 88, 640, 560)
def sneaker():
    L = 2.9; N, M = 90, 44; white = mat('#f7f7f5', .45, coat=.15); up = mat('#f04a23', .6, bump=(90, .35, .01)); acc = mat('#12131a', .4, coat=.3)
    W = lambda t: .43 * (1 - .22 * math.exp(-((t - .42) / .16) ** 2)) * (1 - max(0, (t - .80) / .20) ** 2.6 * .82) * (1 - max(0, (.10 - t) / .10) ** 2 * .45); Hh = lambda t: (1.02 if t < .10 else 1.02 - .10 * (t - .10) / .22 if t < .32 else .92 - .50 * ((t - .32) / .36) ** .9 if t < .68 else .42 - .15 * ((t - .68) / .32) ** 1.4); toe = lambda t: .0 if t < .7 else .16 * ((t - .7) / .3) ** 2; yoff = lambda t: .05 * math.sin(t * 5.2)
    vs, fs = [], []
    for i in range(N + 1):
        t = i / N; w = W(t); h = Hh(t)
        for j in range(M + 1): a = math.pi * j / M; c, s = math.cos(a), math.sin(a); x = w * math.copysign(abs(c) ** .72, c) * (1 - .30 * s * (1 if t < .55 else .6)); z = h * abs(s) ** .80; vs.append((t * L - L / 2, x + yoff(t), .22 + z * (1 - toe(t)) + toe(t)))
    for i in range(N):
        for j in range(M):
            t = i / N; a = j / M
            if t < .40 and abs(a - .5) < .17 * (1 - (max(0, t - .1) / .32) ** 2): continue
            k = i * (M + 1) + j; fs.append((k, k + M + 1, k + M + 2, k + 1))
    me = bpy.data.meshes.new('u'); me.from_pydata(vs, [], fs); o = obj(me, up); o.data.materials.append(white); o.data.materials.append(acc)
    for f in o.data.polygons:
        t = (f.center.x + L / 2) / L; zz = f.center.z
        if t > .86 or (t < .10 and zz < .62): f.material_index = 1
        d = zz - (.36 + .9 * (max(0, .74 - t)) ** 1.6 * .9)
        if .12 < t < .72 and abs(d) < .055 + .07 * (1 - abs(t - .52) / .4) and abs(f.normal.y) > .4: f.material_index = 2
    o.modifiers.new('s', 'SOLIDIFY').thickness = .05
    vs, fs = [], []; Q = [(1.0, .28), (1.10, .25), (1.13, .14), (1.10, .02), (1.0, -.02), (.0, -.02)]
    for i in range(N + 1):
        t = i / N; w = W(t) + .03
        for sg in (1, -1):
            for (a, z) in (Q if sg > 0 else Q[::-1]): vs.append(((t - .5) * (L + .16), sg * a * w + yoff(t), z * (1 + .35 * max(0, .45 - t)) + toe(t) * .8 + (0 if z > .1 else 0)))
    for i in range(N):
        for j in range(11): k = i * 12 + j; fs.append((k, k + 1, k + 13, k + 12))
    fs.append(tuple(range(12))); fs.append(tuple(range(N * 12 + 11, N * 12 - 1, -1))); me = bpy.data.meshes.new('so'); me.from_pydata(vs, [], fs); obj(me, white)
    for k in range(7):
        t = .36 + k * .052; i = int(t * N); pts = [Vector((t * L - L / 2, W(t) * math.copysign(abs(math.cos(a)) ** .72, math.cos(a)) * (1 - .3 * math.sin(a)) * 1.04 + yoff(t), .255 + Hh(t) * abs(math.sin(a)) ** .8 * 1.02)) for a in [math.pi * (.30 + .40 * q / 14) for q in range(15)]]; c = bpy.data.curves.new('la', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = .026; s = c.splines.new('POLY'); s.points.add(14)
        for p, q in zip(s.points, pts): p.co = (*q, 1)
        lo = bpy.data.objects.new('la', c); bpy.context.collection.objects.link(lo); lo.data.materials.append(white)
    shoot('r_sneaker', (-1.8, -8, 2.1), (0, 0, .55), 82, 860, 560)
JOBS = dict(coke=coke, bottle=bottle, burger=burger, candy=candy, speaker=speaker, phone=phone, lipstick=lipstick, perfume=perfume, watch=watch1, watch2=watch2, donut=donut, sneaker=sneaker)
for n in (A or JOBS): clear(); JOBS[n](); print('MADE', n)
