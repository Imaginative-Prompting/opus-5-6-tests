"""the film scene. args after --:  f0 f1 step outdir w h spp [key=value ...]
   writes half-float EXR (beauty + mist) or JPEG previews (fmt=jpg)"""
import sys, os, math, time; sys.path.insert(0, os.path.abspath('src'))
import bpy, numpy as np, blu, mats, scene_bl as S, env_bl as E
from mathutils import Vector
a = sys.argv[sys.argv.index('--')+1:]; opt = dict(x.split('=', 1) for x in a if '=' in x); a = [x for x in a if '=' not in x]
ov = a[3]+'/frames.txt'          # a waiting job can still be given other frames
if os.path.exists(ov): a[0] = open(ov).read().strip()
frames = [int(x) for x in a[0].split(',')] if ',' in a[0] else list(range(int(a[0]), int(a[1])+1, int(a[2]))); f0, f1 = min(frames), max(frames); out = a[3]; w, h, spp = map(int, a[4:7]); jpg = opt.get('fmt', 'exr') == 'jpg'
def gate(lanes, wait=100):
    """my own render jobs together must stay under the machine's memory allowance: never more than `lanes` scenes loaded at once"""
    import glob; L = os.path.join(os.path.dirname(os.path.abspath(out)), 'locks'); os.makedirs(L, exist_ok=True); me = f'{L}/{os.getpid()}'
    def alive(p):
        try: os.kill(p, 0); return True
        except ProcessLookupError: return False
        except PermissionError: return True
    e = time.time()+wait
    while True:
        o = [x for x in glob.glob(L+'/*') if x != me and alive(int(os.path.basename(x)))]
        if len(o) < lanes: open(me, 'w').write(' '.join(sys.argv)); return me
        if time.time() > e: print('PRINT gate closed', flush=True); os._exit(75)
        time.sleep(3)
def released():
    """tickets may be queued early; they only render ranges I have approved ('a-b,c-d' in the go file)"""
    if not opt.get('go'): return True
    try: return any(int(r.split('-')[0]) <= f0 and f1 <= int(r.split('-')[1]) for r in open(opt['go']).read().strip().split(',') if '-' in r)
    except OSError: return False
if not released(): print('PRINT gate closed (not released)', flush=True); os._exit(75)
LOCK = gate(int(opt.get('lanes', 2)))
t = time.time(); blu.clear(); s = blu.gpu(spp, (w, h), True, 8); s.render.fps = 24; c = s.cycles
c.adaptive_threshold = float(opt.get('thr', .03)); c.diffuse_bounces = 3; c.glossy_bounces = 5; c.transmission_bounces = 6; c.transparent_max_bounces = 24; c.sample_clamp_indirect = 6; c.sample_clamp_direct = 0; c.blur_glossy = .6; c.caustics_reflective = False; c.caustics_refractive = False; c.use_light_tree = True
s.view_settings.view_transform = 'AgX'; s.view_settings.look = 'AgX - Medium High Contrast'; s.view_settings.exposure = float(opt.get('ev', 0))
E.lighting(opt.get('sky', 'work/sky.exr'), sun=float(opt.get('sun', 8.0)), strength=float(opt.get('env', 1.0)))
FX = 'nofx' not in opt
E.build(road=not FX); obs, _, _ = S.load_actors(f0, f1); cam = S.load_camera(f0, f1, float(opt.get('fstop', 3.2)))
if FX: import fx_bl; fx_bl.build(f0, f1, opt, obs)
if opt.get('only') == 'sparks':          # sparks as their own layer: everything else only blocks them. no lights, no smoke, no denoiser
    s.render.film_transparent = True; c.use_denoising = False; c.use_adaptive_sampling = False; c.max_bounces = 0
    for o in bpy.data.objects:
        if o.type == 'LIGHT': o.hide_render = True
        elif o.type == 'MESH' and o.name != 'sparks': o.is_holdout = True
    fx_bl.G['sparks'].visible_shadow = True; bpy.data.objects['drops'].hide_render = True
s.render.use_motion_blur = True; s.render.motion_blur_shutter = .5
for q in (s.render, c):
    if hasattr(q, 'motion_blur_position'): q.motion_blur_position = 'CENTER'
vl = s.view_layers[0]; vl.use_pass_mist = True; s.world.mist_settings.start = 0; s.world.mist_settings.depth = 1200; s.world.mist_settings.falloff = 'LINEAR'
print('PRINT setup', round(time.time()-t, 1), 's'); os.makedirs(out, exist_ok=True); t = time.time(); im = s.render.image_settings
if jpg: im.file_format = 'JPEG'; im.quality = 92
else:
    try: im.media_type = 'MULTI_LAYER_IMAGE'
    except Exception: pass
    im.file_format = 'OPEN_EXR_MULTILAYER'; im.color_depth = '16'; im.exr_codec = 'DWAA'
n = 0
for f in frames:
    p = os.path.abspath(f'{out}/f_{f:04d}'); ext = '.jpg' if jpg else '.exr'
    if opt.get('skip') and os.path.exists(p+ext): continue
    s.frame_set(f); c.seed = (f*131+int(opt.get('seed', 0))*7919) % 2147483000
    if FX: fx_bl.update(f)
    s.render.filepath = p+'.part'+ext if not jpg else p; s.render.use_file_extension = jpg; bpy.ops.render.render(write_still=True); n += 1
    if FX: fx_bl.after()
    if not jpg: os.replace(p+'.part'+ext, p+ext)
print('PRINT', n, 'frames in', round(time.time()-t, 1), 's')
os.path.exists(LOCK) and os.remove(LOCK)
