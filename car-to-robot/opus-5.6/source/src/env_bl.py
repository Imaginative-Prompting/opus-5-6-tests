"""the bridge set (Blender side). road along X, sun toward azimuth SUN_AZ from +X"""
import bpy, math, numpy as np, blu, mats, os
from mats import NT, _new, bsdf
from mathutils import Matrix, Vector
import json
SUN_AZ, SUN_EL = math.radians(48), math.radians(13.6)          # resting on the cloud bank of our panorama
PYL = [-568, -248, 72, 392, 712, 1032]; HALF = 12.35
def sun_dir(): return Vector((math.cos(SUN_EL)*math.cos(SUN_AZ), math.cos(SUN_EL)*math.sin(SUN_AZ), math.sin(SUN_EL)))
def lighting(sky='work/sky.exr', sun=5.2, strength=1.0, angle=.60):
    s = bpy.context.scene; w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; nt = w.node_tree; bg = nt.nodes.get('Background')
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); mp.inputs['Rotation'].default_value = (0, 0, -SUN_AZ); im = nt.nodes.new('ShaderNodeTexEnvironment'); im.image = bpy.data.images.load(os.path.abspath(sky)); im.interpolation = 'Cubic'
    nt.links.new(tc.outputs['Generated'], mp.inputs[0]); nt.links.new(mp.outputs[0], im.inputs[0])
    # the light warms toward the sun
    dt = nt.nodes.new('ShaderNodeVectorMath'); dt.operation = 'DOT_PRODUCT'; dt.inputs[1].default_value = tuple(sun_dir()); nt.links.new(tc.outputs['Generated'], dt.inputs[0]); mr = nt.nodes.new('ShaderNodeMapRange'); mr.interpolation_type = 'SMOOTHSTEP'; mr.inputs[1].default_value = -.1; mr.inputs[2].default_value = 1.0; nt.links.new(dt.outputs['Value'], mr.inputs[0])
    tn = nt.nodes.new('ShaderNodeMix'); tn.data_type = 'RGBA'; tn.inputs[6].default_value = (1.06, .985, .96, 1); tn.inputs[7].default_value = (1.42, .93, .56, 1); nt.links.new(mr.outputs[0], tn.inputs[0]); ml = nt.nodes.new('ShaderNodeMix'); ml.data_type = 'RGBA'; ml.blend_type = 'MULTIPLY'; ml.inputs[0].default_value = 1; nt.links.new(im.outputs[0], ml.inputs[6]); nt.links.new(tn.outputs[2], ml.inputs[7]); nt.links.new(ml.outputs[2], bg.inputs[0]); bg.inputs[1].default_value = strength
    dc = nt.nodes.new('ShaderNodeMapRange'); dc.interpolation_type = 'SMOOTHSTEP'; dc.inputs[1].default_value = math.cos(.0070); dc.inputs[2].default_value = math.cos(.0056); nt.links.new(dt.outputs['Value'], dc.inputs[0]); lp = nt.nodes.new('ShaderNodeLightPath'); mu = nt.nodes.new('ShaderNodeMath'); mu.operation = 'MULTIPLY'; nt.links.new(dc.outputs[0], mu.inputs[0]); nt.links.new(lp.outputs['Is Camera Ray'], mu.inputs[1]); b2 = nt.nodes.new('ShaderNodeBackground'); b2.inputs[0].default_value = (1.0, .56, .24, 1); m2 = nt.nodes.new('ShaderNodeMath'); m2.operation = 'MULTIPLY'; m2.inputs[1].default_value = 600.; nt.links.new(mu.outputs[0], m2.inputs[0]); nt.links.new(m2.outputs[0], b2.inputs[1]); ad = nt.nodes.new('ShaderNodeAddShader'); nt.links.new(bg.outputs[0], ad.inputs[0]); nt.links.new(b2.outputs[0], ad.inputs[1]); nt.links.new(ad.outputs[0], next(n for n in nt.nodes if n.type == 'OUTPUT_WORLD').inputs[0])
    try: w.cycles.sampling_method = 'MANUAL'; w.cycles.sample_map_resolution = 2048
    except Exception: pass
    l = bpy.data.lights.new('sun', 'SUN'); l.energy = sun; l.angle = math.radians(angle); l.color = (1.0, .66, .38); o = bpy.data.objects.new('sun', l); s.collection.objects.link(o); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = sun_dir().to_track_quat('Z', 'Y'); return o
def airy(m, L=880., k=1.0):
    """aerial perspective inside the material: a veil that grows with distance and glows toward the sun. antialiased, motion blurred, right behind smoke"""
    g = object.__new__(NT); g.m = m; g.t = m.node_tree; out = next(n for n in g.t.nodes if n.type == 'OUTPUT_MATERIAL'); src = out.inputs[0].links[0].from_socket; M = g.math
    d = g.n('CameraData').outputs['View Distance']; a = M('MULTIPLY', M('SUBTRACT', 1., M('EXPONENT', M('DIVIDE', M('MAXIMUM', M('SUBTRACT', d, 14.), 0.), -L))), k)
    cs = M('MAXIMUM', g.n('VectorMath', dict(operation='DOT_PRODUCT'), i0=g.n('NewGeometry').outputs['Incoming'], i1=tuple(-sun_dir())).outputs['Value'], 0.); g5, g42 = M('POWER', cs, 5.), M('POWER', cs, 42.); w = M('ADD', M('MULTIPLY', g5, 1.0), M('MULTIPLY', g42, 2.3)); c = M('MULTIPLY', M('SUBTRACT', 1., g5), .50)
    col = g.n('CombineXYZ', None, X=M('ADD', M('MULTIPLY', w, 1.30), M('MULTIPLY', c, .30)), Y=M('ADD', M('MULTIPLY', w, .74), M('MULTIPLY', c, .36)), Z=M('ADD', M('MULTIPLY', w, .37), M('MULTIPLY', c, .47)))
    g.t.links.new(g.n('MixShader', None, i0=a, i1=src, i2=g.n('Emission', None, Color=col.outputs[0], Strength=1.)).outputs[0], out.inputs[0]); m.cycles.emission_sampling = 'NONE'; return m
def road_mat(wet=1.0):
    g = _new('road'); p = g.pos(); s = g.n('SeparateXYZ', None, Vector=p); x, y = s.outputs[0], s.outputs[1]
    M = g.math; ab = lambda a: M('ABSOLUTE', a); flat = g.scale(p, 1, 1, 0)
    # aggregate: two stone sizes
    v1 = g.n('TexVoronoi', dict(feature='F1'), Vector=flat, Scale=95., Randomness=1.); v2 = g.n('TexVoronoi', dict(feature='F1'), Vector=flat, Scale=210., Randomness=1.); st = M('SUBTRACT', 1., g.ramp(v1.outputs['Distance'], .15, .75)); st2 = M('SUBTRACT', 1., g.ramp(v2.outputs['Distance'], .15, .75))
    n0 = g.noise(flat, .11, 5, .55); n1 = g.noise(flat, .75, 6, .6); n2 = g.noise(flat, 6.5, 5, .6); n3 = g.noise(flat, 46., 3, .6)
    # wheel tracks: two polished bands per lane
    ly = M('SUBTRACT', M('MULTIPLY', M('FRACT', M('DIVIDE', M('ADD', y, 36.), 3.6)), 3.6), 1.8); tr = M('SUBTRACT', 1., g.ramp(ab(M('SUBTRACT', ab(ly), .82)), .10, .48)); tr = M('MULTIPLY', tr, g.ramp(n1, .30, .62))
    # cracks with sealant
    dv = g.n('VectorMath', dict(operation='ADD'), i0=flat, i1=g.n('VectorMath', dict(operation='SCALE'), i0=g.n('TexNoise', None, Vector=flat, Scale=1.4, Detail=5., Roughness=.6).outputs[1], Scale=.95).outputs[0]).outputs[0]
    ce = g.n('TexVoronoi', dict(feature='DISTANCE_TO_EDGE'), Vector=g.scale(dv, .16, .27, 0), Scale=1., Randomness=1.).outputs[0]; keep = g.ramp(g.noise(flat, .13, 3, .5), .47, .56); seal = M('MULTIPLY', M('SUBTRACT', 1., g.ramp(M('ADD', ce, M('MULTIPLY', M('SUBTRACT', n3, .5), .006)), .0050, .0092)), keep)
    ce2 = g.n('TexVoronoi', dict(feature='DISTANCE_TO_EDGE'), Vector=g.scale(dv, .9, 1.1, 0), Scale=1., Randomness=1.).outputs[0]; hair = M('MULTIPLY', M('SUBTRACT', 1., g.ramp(ce2, .0, .010)), g.ramp(g.noise(flat, .21, 3, .5), .56, .66))
    # longitudinal paving joints
    jt = M('SUBTRACT', 1., g.ramp(M('ADD', ab(M('SUBTRACT', M('MULTIPLY', M('FRACT', M('DIVIDE', M('ADD', y, 37.93), 3.6)), 3.6), 1.8)), M('MULTIPLY', M('SUBTRACT', n2, .5), .02)), .006, .016))
    # paint
    wear = M('MULTIPLY', g.ramp(M('ADD', M('MULTIPLY', n2, .55), M('MULTIPLY', n3, .45)), .36, .50), M('SUBTRACT', 1., M('MULTIPLY', hair, .8)))
    def line(c, w): return M('SUBTRACT', 1., g.ramp(ab(M('SUBTRACT', y, c)), w/2-.004, w/2+.004))
    dash = M('LESS_THAN', M('FRACT', M('DIVIDE', M('ADD', x, 600.), 12.)), .27); wh = 0.
    for c in (3.6, -3.6, 7.2, -7.2): wh = M('MAXIMUM', wh, M('MULTIPLY', line(c, .13), dash))
    for c in (10.95, -10.95): wh = M('MAXIMUM', wh, line(c, .16))
    ye = M('MAXIMUM', line(.14, .115), line(-.14, .115)); wh = M('MULTIPLY', wh, wear); ye = M('MULTIPLY', ye, wear)
    # water: lies in the low places and the wheel tracks
    low = M('ADD', M('ADD', M('MULTIPLY', n0, .62), M('MULTIPLY', n1, .30)), M('ADD', M('MULTIPLY', n2, .055), M('MULTIPLY', tr, .035))); edge = g.ramp(ab(y), 9.5, 12.2, 0, .045); low = M('ADD', low, edge)
    pud = M('MULTIPLY', g.ramp(low, .492, .520), wet); damp = M('MULTIPLY', g.ramp(low, .36, .50, .35, 1.), wet)
    stone = g.mix(v1.outputs['Color'], (.050, .049, .049), (.110, .104, .098), 'MIX'); base = g.mix(g.ramp(st, .15, .75), (.020, .020, .021), stone); base = g.mix(M('MULTIPLY', st2, .25), base, (.12, .115, .11))
    base = g.mix(g.ramp(n0, .35, .65, 0, .5), base, (.052, .050, .049)); base = g.mix(M('MULTIPLY', tr, .45), base, (.026, .026, .027))
    base = g.mix(M('MULTIPLY', hair, .9), base, (.006, .006, .006)); base = g.mix(M('MAXIMUM', seal, jt), base, (.009, .009, .010)); base = g.mix(M('MULTIPLY', wh, .93), base, (.66, .65, .62)); base = g.mix(M('MULTIPLY', ye, .93), base, (.60, .33, .035))
    # fresh broken asphalt where the robot has torn it up
    dm = g.n('Attribute', dict(attribute_name='dmg')).outputs['Fac']; dm = g.ramp(M('ADD', dm, M('MULTIPLY', M('SUBTRACT', n3, .5), .35)), .30, .62); p3 = g.pos(); vb = g.n('TexVoronoi', dict(feature='F1'), Vector=p3, Scale=62., Randomness=1.); brk = g.mix(vb.outputs['Color'], (.030, .029, .028), (.150, .142, .132)); brk = g.mix(g.ramp(vb.outputs['Distance'], .35, .75), brk, (.016, .015, .015)); un = M('SUBTRACT', 1., dm); pud = M('MULTIPLY', pud, un); damp = M('MULTIPLY', damp, M('SUBTRACT', 1., M('MULTIPLY', dm, .55))); wh = M('MULTIPLY', wh, un); ye = M('MULTIPLY', ye, un)
    base = g.mix(dm, base, brk); base = g.mix(M('MULTIPLY', damp, .62), base, (0., 0., 0.)); base = g.mix(M('MULTIPLY', pud, .45), base, (.003, .003, .003))
    hgt = M('ADD', M('ADD', M('MULTIPLY', st, .0030), M('MULTIPLY', st2, .0010)), M('ADD', M('MULTIPLY', n3, .0025), M('MULTIPLY', n2, .006))); hgt = M('SUBTRACT', hgt, M('MULTIPLY', M('MULTIPLY', M('MAXIMUM', wh, ye), 1.), M('MULTIPLY', st, .0018))); hgt = M('SUBTRACT', hgt, M('MULTIPLY', hair, .006)); hgt = g.mix(M('MAXIMUM', seal, jt), hgt, .0045)
    hgt = g.mix(dm, hgt, M('ADD', M('MULTIPLY', M('SUBTRACT', 1., g.ramp(vb.outputs['Distance'], .1, .8)), .008), M('MULTIPLY', n3, .004)))
    nb = g.n('Bump', None, Height=hgt, Strength=.85, Distance=1.0).outputs[0]; rip = g.n('Bump', None, Height=g.noise(flat, 9., 3, .5), Strength=.10, Distance=.0035).outputs[0]; nn = g.n('NewGeometry').outputs['Normal']
    rough = g.mix(M('MAXIMUM', wh, ye), g.mix(st, .80, .62), .55); rough = g.mix(M('MULTIPLY', damp, .8), rough, .30); rough = g.mix(seal, rough, .24); film = M('MAXIMUM', pud, M('MULTIPLY', damp, .30))
    cn = g.n('Mix', dict(data_type='VECTOR'), i0=1.); cn.inputs[4].default_value = (0, 0, 1); g.t.links.new(pud, cn.inputs[0]); g.t.links.new(nb, cn.inputs[4]); g.t.links.new(rip, cn.inputs[5])
    b = bsdf(g, Base_Color=base, Roughness=rough, Normal=nb, Specular_IOR_Level=.42, Coat_Weight=film, Coat_Roughness=g.mix(pud, .16, .018), Coat_IOR=1.33, Coat_Normal=cn.outputs[1]); return airy(g.end(b))
def concrete(name='concrete', col=(.33, .32, .30), form=0.0, wet=.35):
    g = _new(name); p = g.pos(); M = g.math; a = g.noise(p, .35, 6, .62); b = g.noise(p, 3.1, 6, .62); c = g.noise(p, 60, 3, .6); st = g.noise(g.scale(p, 2.2, 2.2, .16), 1.0, 5, .62); z = g.n('SeparateXYZ', None, Vector=p).outputs[2]
    k = g.mix(g.ramp(a, .3, .7), tuple(x*.72 for x in col), tuple(x*1.12 for x in col)); k = g.mix(g.ramp(b, .40, .72, 0, .35), k, tuple(x*.45 for x in col)); k = g.mix(M('MULTIPLY', g.ramp(st, .52, .72), .55), k, (.085, .078, .070)); h = M('ADD', M('MULTIPLY', b, .004), M('MULTIPLY', c, .0016))
    if form:
        f = ab_ = M('ABSOLUTE', M('SUBTRACT', M('FRACT', M('DIVIDE', z, form)), .5)); ln = M('SUBTRACT', 1., g.ramp(M('SUBTRACT', .5, f), .0, .012)); k = g.mix(M('MULTIPLY', ln, .55), k, (.07, .065, .06)); h = M('SUBTRACT', h, M('MULTIPLY', ln, .02))
    return g.end(bsdf(g, Base_Color=k, Roughness=g.ramp(st, .45, .7, .78, .38 if wet else .7), Normal=g.bump(h, .8, 1.0)))
def build(x0=-560, x1=1050, wet=1.0, road=True):
    M = dict(concrete=lambda: concrete('con'), rail=lambda: mats.metal('rail', (.36, .37, .38), .42, grime=.6), gant=lambda: mats.simple('gant', (.05, .055, .06), .5, metal=.6), lampled=lambda: mats.emit('lamp', (1.0, .80, .58), 26.0),
        pylon=lambda: concrete('pylon', (.42, .405, .38), 4.0), stay=lambda: mats.simple('stay', (.62, .62, .60), .42, coat=.25, var=.10), sleeve=lambda: mats.metal('sleeve', (.20, .21, .22), .4), beacon=lambda: mats.emit('beacon', (1, .03, .01), 60.), sign=lambda: mats.simple('sign', (.012, .085, .050), .35, var=.08), stud=lambda: mats.simple('stud', (.55, .54, .50), .25, coat=.6))
    import assets_bl as AB; c = {}; E = AB.get('env')
    for n, m in json.load(open('work/env.json')).items():
        if m not in c: c[m] = M[m](); c[m] = c[m] if m in ('lampled', 'beacon', 'stud') else airy(c[m])
        me = E[n]; me.materials[0] = c[m]; bpy.context.scene.collection.objects.link(bpy.data.objects.new(n, me))
    if road: return blu.mesh('road', [(x0-300, -13.2, 0), (x1+900, -13.2, 0), (x1+900, 13.2, 0), (x0-300, 13.2, 0)], [[0, 1, 2, 3]], None, road_mat(wet))
