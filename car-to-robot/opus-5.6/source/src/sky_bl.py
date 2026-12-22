"""renders the sky/sea/skyline panorama used as light + backdrop -> work/sky.exr   args: -- width samples [preview]"""
import sys, os, math; sys.path.insert(0, os.path.abspath('src'))
import bpy, numpy as np, blu
from mats import NT, _new
from mathutils import Vector
a = sys.argv[sys.argv.index('--')+1:]; WID = int(a[0]); SPP = int(a[1]); OUT = a[2] if len(a) > 2 else 'work/sky.exr'
blu.clear(); s = blu.gpu(SPP, (WID, WID//2), True, 12); c = s.cycles
c.volume_bounces = 5; c.volume_step_rate = 1.0; c.sample_clamp_indirect = 20; c.adaptive_threshold = .015
SUN_AZ, SUN_EL = math.radians(0), math.radians(9.0)           # panorama is rendered with the sun toward +X; the film rotates it
sd = Vector((math.cos(SUN_EL)*math.cos(SUN_AZ), math.cos(SUN_EL)*math.sin(SUN_AZ), math.sin(SUN_EL)))
# ---- physical sky without disc (the film uses its own sun lamp)
w = bpy.data.worlds.new('w'); s.world = w; w.use_nodes = True; nt = w.node_tree; bg = nt.nodes.get('Background')
sk = nt.nodes.new('ShaderNodeTexSky'); print('PRINT sky types', [e.identifier for e in sk.bl_rna.properties['sky_type'].enum_items])
for t in ('MULTIPLE_SCATTERING', 'NISHITA', 'SINGLE_SCATTERING'):
    try: sk.sky_type = t; break
    except TypeError: pass
sk.sun_disc = False; sk.sun_elevation = SUN_EL; sk.sun_rotation = math.pi/2-SUN_AZ; sk.altitude = 60
for k, v in (('air_density', 1.0), ('dust_density', 2.2), ('aerosol_density', 2.2), ('ozone_density', 1.6)):
    if hasattr(sk, k): setattr(sk, k, v)
nt.links.new(sk.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = .10
print('PRINT', sk.sky_type, sk.sun_rotation)
l = bpy.data.lights.new('sun', 'SUN'); l.energy = 7.5; l.angle = math.radians(.54); l.color = (1.0, .66, .36); lo = bpy.data.objects.new('sun', l); s.collection.objects.link(lo)
lo.rotation_mode = 'QUATERNION'; lo.rotation_quaternion = sd.to_track_quat('Z', 'Y')
C = s.collection
def haze(g, shader, dist0, amt=1.0):
    """aerial perspective: fade to the horizon glow with distance; warmer toward the sun"""
    cd = g.n('CameraData').outputs['View Distance']; geo = g.n('NewGeometry').outputs['Incoming']
    d = g.n('VectorMath', dict(operation='DOT_PRODUCT'), i0=geo, i1=tuple(-sd)).outputs['Value']
    col = g.mix(g.math('POWER', g.math('MAXIMUM', d, 0), 6.0), (.34, .36, .44), (1.55, .86, .42)); col = g.mix(g.math('POWER', g.math('MAXIMUM', d, 0), 60.0), col, (3.2, 1.75, .80))
    f = g.math('MULTIPLY', g.math('SUBTRACT', 1.0, g.math('EXPONENT', g.math('DIVIDE', cd, -dist0))), amt)
    return g.n('MixShader', None, i0=f, i1=shader, i2=g.n('Emission', None, Color=col, Strength=.62))
# ---- sea
g = _new('sea'); p = g.pos(); n1 = g.noise(g.scale(p, .035, .035, .035), 1.0, 8, .62); n2 = g.noise(g.scale(p, .0022, .0022, .0022), 1.0, 5, .55)
b = g.n('BsdfPrincipled', None, Base_Color=(.010, .022, .028), Roughness=g.ramp(n2, .3, .7, .16, .30), IOR=1.33, Normal=g.bump(n1, .55, 1.4))
sea = blu.mesh('sea', [(-6e4, -6e4, -55), (6e4, -6e4, -55), (6e4, 6e4, -55), (-6e4, 6e4, -55)], [[0, 1, 2, 3]], None, g.end(haze(g, b, 14000)))
# ---- hills: ridged noise islands on both shores
rng = np.random.default_rng(5)
def fbm(x, y, sc, seed, o=7):
    r = np.random.default_rng(seed); v = 0; amp = 1
    for i in range(o):
        an = r.uniform(0, 6.28, 3); ph = r.uniform(0, 6.28, 3); f = sc*2**i; q = sum(np.sin((x*np.cos(t)+y*np.sin(t))*f+h+1.7*np.sin((x*np.sin(t)-y*np.cos(t))*f*.7+h*2)) for t, h in zip(an, ph))/3; v = v+amp*(1-np.abs(q)); amp *= .5
    return v/2
def hills(name, az0, az1, r0, r1, H, seed):
    A = np.linspace(math.radians(az0), math.radians(az1), 700); Rr = np.linspace(r0, r1, 60); AA, RR = np.meshgrid(A, Rr, indexing='ij'); X = np.cos(AA)*RR; Y = np.sin(AA)*RR
    u = (AA-A[0])/(A[-1]-A[0]); v = (RR-r0)/(r1-r0); env = np.sin(np.pi*np.clip(u, 0, 1))**.55*np.sin(np.pi*np.clip(v, 0, 1))**.8*(.45+.55*fbm(AA*1000, AA*0, .006, seed+1, 3))
    Z = -58+H*env*fbm(X, Y, .00045, seed)**1.6; P = np.stack([X, Y, Z], -1); nu, nv = Z.shape; I = np.arange(nu-1)[:, None]; J = np.arange(nv-1)[None]; q = np.stack([I*nv+J, (I+1)*nv+J, (I+1)*nv+J+1, I*nv+J+1], -1).reshape(-1, 4)
    g = _new(name); p = g.pos(); b = g.n('BsdfPrincipled', None, Base_Color=g.mix(g.ramp(g.noise(g.scale(p, .004, .004, .004), 1.0, 6), .4, .6), (.030, .040, .020), (.080, .070, .045)), Roughness=.95)
    return blu.mesh(name, P.reshape(-1, 3), q, None, g.end(haze(g, b, 9000)))
hills('h1', 18, 118, 7000, 11000, 760, 3); hills('h2', -105, -22, 8500, 13000, 900, 8); hills('h3', 128, 232, 6000, 9500, 420, 14); hills('h4', -16, 24, 15000, 21000, 1000, 21); hills('h5', 236, 262, 9000, 12000, 500, 30)
# ---- skyline: towers with lit windows, two clusters
g = _new('tower'); p = g.pos(); sp = g.n('SeparateXYZ', None, Vector=p); rnd = g.n('ObjectInfo').outputs['Random']
fz = g.math('FRACT', g.math('DIVIDE', sp.outputs[2], 3.8)); fx = g.math('FRACT', g.math('DIVIDE', g.math('ADD', sp.outputs[0], sp.outputs[1]), 5.2)); win = g.math('MULTIPLY', g.math('GREATER_THAN', fz, .35), g.math('GREATER_THAN', fx, .25))
cell = g.n('TexWhiteNoise', dict(noise_dimensions='3D'), Vector=g.n('VectorMath', dict(operation='FLOOR'), i0=g.scale(p, 1/5.2, 1/5.2, 1/3.8)).outputs[0]).outputs[0]
b = g.n('BsdfPrincipled', None, Base_Color=g.mix(win, (.16, .15, .15), (.03, .04, .05)), Roughness=g.mix(win, (.8,)*3, (.08,)*3), Emission_Color=(1, .72, .42), Emission_Strength=g.math('MULTIPLY', win, g.math('MULTIPLY', g.math('GREATER_THAN', cell, .86), 1.6)))
tm = g.end(haze(g, b, 7500)); V = []; F = []
for az, spread, r, n, hm in ((136, 17, 4600, 190, 300), (-128, 12, 5600, 130, 260), (44, 7, 8200, 60, 210)):
    for i in range(n):
        t = math.radians(az+rng.normal(0, spread*.55)); R = r+rng.uniform(-500, 1100); w_ = rng.uniform(22, 58); d_ = rng.uniform(22, 58); h = 30+hm*rng.random()**2.2*math.exp(-((math.degrees(t)-az)/spread)**2); x, y = math.cos(t)*R, math.sin(t)*R; k = len(V)
        for zz, sc in ((-55, 1), (h*.72-55, 1), (h*.72-55, .82), (h-55, .82)): V += [(x-w_*sc/2, y-d_*sc/2, zz), (x+w_*sc/2, y-d_*sc/2, zz), (x+w_*sc/2, y+d_*sc/2, zz), (x-w_*sc/2, y+d_*sc/2, zz)]
        for q in range(3): F += [(k+q*4+j, k+q*4+(j+1) % 4, k+q*4+4+(j+1) % 4, k+q*4+4+j) for j in range(4)]
        F.append((k+12, k+13, k+14, k+15))
blu.mesh('city', V, np.array(F), None, tm, smooth=False)
# ---- clouds: a broken stratocumulus deck, volumetric, lit by the low sun
def cloudbox(name, z0, z1, ext, sc, thr, dens, seed, stretch=(1, 1, 1), lac=.60, warp=.8, puff=0.0, edge=.09):
    me = blu.mesh(name, [(x, y, z) for z in (z0, z1) for x, y in ((-ext, -ext), (ext, -ext), (ext, ext), (-ext, ext))], np.array([(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)]), None, None, smooth=False)
    g = _new(name); p = g.pos(); p = g.n('VectorMath', dict(operation='ADD'), i0=p, i1=(seed*7919., seed*3571., 0)).outputs[0]
    q = g.scale(p, stretch[0]/sc, stretch[1]/sc, stretch[2]/sc); z = g.n('SeparateXYZ', None, Vector=g.pos()).outputs[2]; h = g.ramp(z, z0, z1, 0, 1, False)
    big = g.noise(q, .55, 2, .5); n = g.n('TexNoise', None, Vector=q, Scale=1.6, Detail=9, Roughness=lac, Distortion=warp).outputs[0]
    f = g.math('ADD', g.math('MULTIPLY', n, .72), g.math('MULTIPLY', big, .42)); prof = g.math('MULTIPLY', g.ramp(h, 0, .12), g.ramp(h, 1.0, .25))
    if puff:                                       # cauliflower erosion: three octaves of cells eat into the edges
        wq = g.n('VectorMath', dict(operation='ADD'), i0=q, i1=g.n('VectorMath', dict(operation='SCALE'), i0=g.n('TexNoise', None, Vector=q, Scale=5., Detail=4.).outputs[1], Scale=.10).outputs[0]).outputs[0]
        for sc_, am in ((3.4, 1.0), (8.5, .55), (21., .30)): f = g.math('SUBTRACT', f, g.math('MULTIPLY', g.n('TexVoronoi', dict(feature='F1'), Vector=wq, Scale=sc_).outputs[0], puff*am))
        f = g.math('ADD', f, puff*.80)
    f = g.math('SUBTRACT', f, g.math('ADD', thr, g.math('MULTIPLY', g.math('SUBTRACT', 1, prof), .22))); d = g.math('MULTIPLY', g.ramp(f, 0, edge), dens)
    v = g.n('VolumeScatter', None, Color=(.985, .985, .99), Density=d, Anisotropy=.55); g.t.links.new(v.outputs[0], g.out.inputs[1]); me.data.materials.append(g.m); return me
if 'nocloud' not in a:
    cloudbox('sc', 1500, 2600, 42000, 3300, .590, .040, 1, lac=.62, warp=.25, puff=.115, edge=.05); cloudbox('ci', 6200, 6900, 70000, 9000, .60, .0011, 4, (1, .28, 1), .66, 2.2)
cam = bpy.data.cameras.new('pano'); cam.type = 'PANO'
try: cam.panorama_type = 'EQUIRECTANGULAR'
except Exception: cam.cycles.panorama_type = 'EQUIRECTANGULAR'
cam.clip_end = 2e5; co = bpy.data.objects.new('pano', cam); C.objects.link(co); s.camera = co; co.location = (0, 0, 3); co.rotation_euler = (math.pi/2, 0, -math.pi/2)      # centre of image = +X (sun)
s.render.image_settings.file_format = 'OPEN_EXR'; s.render.image_settings.color_depth = '16'; s.render.filepath = os.path.abspath(OUT); bpy.ops.render.render(write_still=True)
s.render.image_settings.file_format = 'PNG'; s.view_settings.exposure = 0; bpy.data.images['Render Result'].save_render(os.path.abspath(OUT.replace('.exr', '.png')))
