"""procedural materials (Cycles). Object coordinates are metres everywhere."""
import bpy, math
_cache = {}
class NT:
    """tiny node-graph helper"""
    def __init__(s, m):
        if not m.use_nodes: m.use_nodes = True
        s.m = m; s.t = m.node_tree; s.t.nodes.clear()
        s.out = s.t.nodes.new('ShaderNodeOutputMaterial')
    def n(s, typ, props=None, **ins):
        k = s.t.nodes.new('ShaderNode'+typ)
        for a, v in (props or {}).items(): setattr(k, a, v)
        for a, v in ins.items(): s.set(k, a, v)
        return k
    def set(s, k, a, v):
        a = a.replace('_', ' ')
        sock = k.inputs[int(a[1:])] if a[0] == 'i' and a[1:].isdigit() else k.inputs[a]
        if isinstance(v, bpy.types.NodeSocket): s.t.links.new(v, sock)
        elif isinstance(v, bpy.types.Node): s.t.links.new(v.outputs[0], sock)
        elif isinstance(v, (tuple, list)) and len(v) == 3 and sock.type == 'RGBA': sock.default_value = (*v, 1)
        else: sock.default_value = v
    def math(s, op, a, b=0.0, c=0.0, clamp=False):
        k = s.n('Math', dict(operation=op, use_clamp=clamp), i0=a, i1=b)
        if op in ('MULTIPLY_ADD', 'SMOOTH_MIN', 'SMOOTH_MAX', 'WRAP', 'COMPARE'): s.set(k, 'i2', c)
        return k.outputs[0]
    def mix(s, f, a, b, mode='MIX'):
        k = s.n('Mix', dict(data_type='RGBA', blend_type=mode)); k.inputs[0].default_value = 1
        for i, v in ((0, f), (6, a), (7, b)):
            if isinstance(v, bpy.types.Node): v = v.outputs[0]
            if isinstance(v, bpy.types.NodeSocket): s.t.links.new(v, k.inputs[i])
            elif i == 0: k.inputs[i].default_value = v
            else: k.inputs[i].default_value = (*v, 1) if isinstance(v, (tuple, list)) and len(v) == 3 else ((v, v, v, 1) if isinstance(v, (int, float)) else v)
        return k.outputs[2]
    def ramp(s, f, a, b, lo=0.0, hi=1.0, smooth=True):
        return s.n('MapRange', dict(interpolation_type='SMOOTHSTEP' if smooth else 'LINEAR'), Value=f, From_Min=a, From_Max=b, To_Min=lo, To_Max=hi).outputs[0]
    def noise(s, vec, scale, detail=4, rough=.55, dist=0.0, dim='3D'):
        return s.n('TexNoise', dict(noise_dimensions=dim), Vector=vec, Scale=scale, Detail=detail, Roughness=rough, Distortion=dist).outputs[0]
    def obj(s): return s.n('TexCoord').outputs['Object']
    def pos(s): return s.n('NewGeometry').outputs['Position']
    def scale(s, v, x, y, z): return s.n('Mapping', None, Vector=v, Scale=(x, y, z)).outputs[0]
    def bump(s, h, strength, dist, normal=None):
        k = s.n('Bump', None, Height=h, Strength=strength, Distance=dist)
        if normal is not None: s.set(k, 'Normal', normal)
        return k.outputs[0]
    def end(s, shader, vol=None):
        s.t.links.new(shader.outputs[0] if isinstance(shader, bpy.types.Node) else shader, s.out.inputs[0]); return s.m

def _new(name): return NT(bpy.data.materials.new(name))
def bsdf(g, **k): return g.n('BsdfPrincipled', None, **k)

PAINT = (.60, .062, .008)          # molten orange-red (linear)
def paint(name='paint', col=PAINT, dirt=.35):
    g = _new(name); o = g.obj()
    lw = g.n('LayerWeight', None, Blend=.35).outputs['Facing']
    c1 = tuple(min(1, x*1.25) for x in col); c2 = (col[0]*.42, col[1]*.20, col[2]*.4)
    base = g.mix(g.ramp(lw, .15, .95), c1, c2)
    # metal flake: tiny random normal tilt under the clear coat
    fl = g.n('TexVoronoi', None, Vector=o, Scale=1400.0)
    nrm = g.n('NewGeometry').outputs['Normal']
    jit = g.n('VectorMath', dict(operation='SUBTRACT'), i0=fl.outputs['Color'], i1=(.5, .5, .5)).outputs[0]
    jit = g.n('VectorMath', dict(operation='SCALE'), i0=jit, Scale=.16).outputs[0]
    fn = g.n('VectorMath', dict(operation='NORMALIZE'), i0=g.n('VectorMath', dict(operation='ADD'), i0=nrm, i1=jit).outputs[0]).outputs[0]
    # road film + fine dust: heavier low down
    z = g.n('SeparateXYZ', None, Vector=o).outputs['Z']
    d1 = g.noise(o, 3.1, 6, .62); d2 = g.noise(o, 38, 3, .6)
    dm = g.math('MULTIPLY', g.ramp(d1, .42, .72), g.ramp(d2, .30, .75, .45, 1))
    dm = g.math('MULTIPLY', dm, dirt)
    base = g.mix(g.math('MULTIPLY', dm, .55), base, (.075, .062, .050))
    peel = g.bump(g.noise(o, 160, 1, .5), .035, .001)
    b = bsdf(g, Base_Color=base, Metallic=.62, Roughness=g.ramp(dm, 0, 1, .30, .62), Normal=fn, IOR=1.5,
             Coat_Weight=1.0, Coat_Roughness=g.ramp(dm, 0, 1, .012, .42), Coat_IOR=1.55, Coat_Normal=peel)
    return g.end(b)

def inner():
    g = _new('inner'); o = g.obj(); a = g.noise(o, 9, 5); b = g.noise(o, 120, 2)
    c = g.mix(g.ramp(a, .35, .7), (.030, .031, .034), (.062, .060, .058))
    return g.end(bsdf(g, Base_Color=c, Metallic=.55, Roughness=g.ramp(b, .3, .7, .36, .55), Normal=g.bump(b, .10, .002)))
def carbon():
    g = _new('carbon'); o = g.obj()
    s = g.n('SeparateXYZ', None, Vector=o)
    # 2x2 twill from two stripe families
    u = g.math('ADD', s.outputs[0], g.math('MULTIPLY', s.outputs[2], .6)); v = g.math('ADD', s.outputs[1], g.math('MULTIPLY', s.outputs[2], .8))
    a = g.math('FRACT', g.math('MULTIPLY', g.math('ADD', u, v), 125.0)); w = g.math('GREATER_THAN', a, .5)
    c = g.mix(w, (.010, .0105, .012), (.028, .029, .032))
    return g.end(bsdf(g, Base_Color=c, Roughness=g.mix(w, (.42,)*3, (.30,)*3), Metallic=.0, Coat_Weight=1.0, Coat_Roughness=.04))
def simple(name, col, rough, metal=0.0, coat=0.0, bump=0.0, bs=60, var=.25, **k):
    g = _new(name); o = g.obj(); a = g.noise(o, 14, 5, .6)
    c = g.mix(g.ramp(a, .3, .75), tuple(x*(1-var) for x in col), tuple(min(1, x*(1+var)) for x in col))
    kw = dict(Base_Color=c, Roughness=g.ramp(a, .3, .7, rough*.85, min(1, rough*1.2)), Metallic=metal, Coat_Weight=coat, Coat_Roughness=.05); kw.update(k)
    if bump: kw['Normal'] = g.bump(g.noise(o, bs, 3), bump, .002)
    return g.end(bsdf(g, **kw))
def metal(name, col, rough, wear=.35, grime=.5, metal=1.0, scale=1.0, warm=(.030, .023, .018)):
    """machined metal: fine brushing, smudged roughness, oil and road dirt settled in the crevices. object colour carries (shade, offset), shared by mirrored halves"""
    g = _new(name); o = g.obj(); oc = g.n('SeparateColor', None, Color=g.n('ObjectInfo').outputs['Color']); shade, ofs = oc.outputs[0], oc.outputs[1]; M = g.math
    o2 = g.n('VectorMath', dict(operation='ADD'), i0=o, i1=g.n('CombineXYZ', None, X=M('MULTIPLY', ofs, 37.0), Y=M('MULTIPLY', ofs, 11.0))).outputs[0]
    big = g.noise(o2, 3.1*scale, 4, .55); mid = g.noise(o2, 17*scale, 5, .62); scr = g.noise(g.scale(o2, 420, 420, 9), 1.0, 3, .6); fine = g.noise(o2, 520, 2, .5)
    ao = g.n('AmbientOcclusion', dict(samples=4, only_local=True), Distance=.05).outputs['AO']; crev = M('SUBTRACT', 1., g.ramp(ao, .30, .88)); crev = M('MULTIPLY', crev, g.ramp(mid, .15, .55, .55, 1.0))
    c = g.mix(g.ramp(big, .30, .72), tuple(x*.90 for x in col), tuple(min(1, x*1.10) for x in col)); c = g.mix(M('MULTIPLY', shade, .34), c, tuple(x*.52 for x in col))
    film_ = M('MULTIPLY', M('MULTIPLY', g.ramp(big, .50, .74), g.ramp(mid, .38, .62)), .34*grime); gm = M('MINIMUM', M('ADD', M('MULTIPLY', crev, .62+.45*grime), film_), .96); c = g.mix(gm, c, warm)
    r = M('ADD', g.ramp(mid, .25, .75, rough*.80, rough*1.22), M('MULTIPLY', M('SUBTRACT', scr, .5), .16)); r = M('ADD', r, M('MULTIPLY', gm, .30))
    n = g.bump(M('ADD', M('MULTIPLY', scr, .8), M('MULTIPLY', fine, .5)), .045, .0012)
    return g.end(bsdf(g, Base_Color=c, Metallic=M('SUBTRACT', metal, M('MULTIPLY', gm, .75)), Roughness=r, Normal=n))
def glass(name='glass', tint=(.10, .115, .115), rough=0.0):
    """thin tinted pane: straight-through tint + fresnel reflection (no refraction: panes are thin)"""
    g = _new(name)
    fr = g.n('Fresnel', None, IOR=1.52).outputs[0]
    tr = g.n('BsdfTransparent', None, Color=tint); gl = g.n('BsdfAnisotropic', None, Color=(1, 1, 1), Roughness=.012)
    k = g.n('MixShader', None, i0=g.math('ADD', g.math('MULTIPLY', fr, 1.35), .01), i1=tr, i2=gl)
    return g.end(k)
def heat():
    g = _new('heat'); o = g.obj(); x = g.n('SeparateXYZ', None, Vector=o).outputs[0]
    c = g.mix(g.ramp(x, -2.215, -2.10), (.30, .26, .24), (.16, .13, .22)); c = g.mix(g.ramp(x, -2.12, -2.05), c, (.32, .20, .09))
    return g.end(bsdf(g, Base_Color=c, Metallic=1.0, Roughness=.24))
def emit(name, col, strength, base=(.8, .8, .8)):
    g = _new(name); return g.end(bsdf(g, Base_Color=base, Roughness=.3, Emission_Color=col, Emission_Strength=strength))

def rubble():
    g = _new('rubble'); po = g.obj(); vv = g.n('TexVoronoi', None, Vector=po, Scale=3.2); c = g.mix(vv.outputs['Color'], (.028, .027, .026), (.15, .142, .132)); c = g.mix(.5, c, (.03, .029, .028)); return g.end(bsdf(g, Base_Color=c, Roughness=.9, Normal=g.bump(g.noise(po, 9, 4), .6, .08)))
def get(name):
    if name in _cache: return _cache[name]
    f = {
     'paint': paint, 'inner': inner, 'carbon': carbon,
     'black': lambda: simple('black', (.012, .012, .013), .48, bump=.15, bs=300),
     'gloss': lambda: simple('gloss', (.010, .010, .011), .10, coat=.6),
     'glass': glass, 'lens': lambda: glass('lens', (.93, .95, .97)), 'taillens': lambda: glass('taillens', (.55, .035, .03)),
     'rubber': lambda: simple('rubber', (.020, .020, .021), .72, bump=.25, bs=220),
     'rim': lambda: simple('rim', (.055, .056, .060), .30, metal=.9, var=.12),
     'rimcut': lambda: simple('rimcut', (.62, .62, .64), .22, metal=1.0, var=.06),
     'gun': lambda: metal('gun', (.115, .118, .126), .36), 'edge': lambda: metal('edge', (.50, .49, .47), .27, grime=.25),
     'steel': lambda: metal('steel', (.40, .395, .385), .31), 'dark': lambda: metal('dark', (.030, .031, .034), .46, metal=.8, grime=.7),
     'brass': lambda: metal('brass', (.46, .27, .10), .30, grime=.6), 'glow': lambda: emit('glow', (.35, .75, 1.0), 12.0),
     'cable': lambda: simple('cable', (.03, .03, .032), .5),
     'disc': lambda: simple('disc', (.33, .32, .31), .34, metal=1.0, var=.2),
     'caliper': lambda: simple('caliper', (.75, .42, .02), .25, coat=.8, var=.05),
     'led': lambda: emit('led', (.86, .93, 1.0), 40.0), 'proj': lambda: emit('proj', (.90, .95, 1.0), 90.0),
     'eyecore': lambda: emit('eyecore', (.62, .88, 1.0), 26.0), 'eyering': lambda: emit('eyering', (.10, .46, 1.0), 16.0),
     'red': lambda: emit('red', (1.0, .035, .012), 14.0, (.3, .02, .02)),
     'chrome': lambda: simple('chrome', (.78, .78, .79), .08, metal=1.0, var=.03),
     'heat': heat, 'rubble': rubble,
     'leather': lambda: simple('leather', (.018, .017, .017), .55, bump=.2, bs=260),
     'alcantara': lambda: simple('alcantara', (.030, .028, .028), .9),
    }[name]
    _cache[name] = f(); return _cache[name]
