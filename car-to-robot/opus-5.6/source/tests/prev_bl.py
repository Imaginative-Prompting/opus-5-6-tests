"""fast motion preview"""
import sys, os; sys.path.insert(0, os.path.abspath('src'))
import scene_bl as S, bpy, blu, mats, numpy as np, time, math
a = sys.argv[sys.argv.index('--')+1:]; f0, f1, st = map(int, a[:3]); out = a[3]; w, h, spp = (int(x) for x in a[4:7]) if len(a) > 6 else (640, 360, 10)
t = time.time(); blu.clear(); s = blu.gpu(spp, (w, h), True, 4); s.render.fps = 24; s.cycles.adaptive_threshold = .1
blu.world((.42, .50, .62), .75); l = bpy.data.lights.new('sun', 'SUN'); l.energy = 4.2; l.angle = .02; l.color = (1, .74, .48); o = bpy.data.objects.new('sun', l); s.collection.objects.link(o); from mathutils import Vector
az, el = math.radians(50), math.radians(12); o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = Vector((math.cos(el)*math.cos(az), math.cos(el)*math.sin(az), math.sin(el))).to_track_quat('Z', 'Y')
g = mats._new('road'); p = g.pos(); sp = g.n('SeparateXYZ', None, Vector=p); ch = g.math('FRACT', g.math('DIVIDE', sp.outputs[0], 8.0)); ln = g.math('MULTIPLY', g.math('LESS_THAN', ch, .4), g.math('LESS_THAN', g.math('ABSOLUTE', g.math('SUBTRACT', g.math('FRACT', g.math('DIVIDE', g.math('ADD', sp.outputs[1], 1.8), 3.6)), .5)), .02))
c = g.mix(ln, g.mix(g.noise(p, 3, 5), (.05, .05, .055), (.09, .09, .095)), (.7, .7, .68)); m = g.end(mats.bsdf(g, Base_Color=c, Roughness=.32)); blu.mesh('road', [(-400, -13, 0), (400, -13, 0), (400, 13, 0), (-400, 13, 0)], [[0, 1, 2, 3]], None, m)
post = blu.principled('post', Base_Color=(.4, .4, .42, 1), Roughness=.6)
for x in range(-300, 200, 16):
    for y in (-12.6, 12.6): bpy.ops.mesh.primitive_cube_add(location=(x, y, .55), scale=(.12, .12, .55)); bpy.context.object.data.materials.append(post)
    if x % 32 == 0:
        for y in (-13, 13): bpy.ops.mesh.primitive_cylinder_add(radius=.1, depth=10, location=(x, y, 5)); bpy.context.object.data.materials.append(post)
S.load_actors(f0, f1); S.load_camera(f0, f1); s.render.use_motion_blur = True; s.render.motion_blur_shutter = .5; print('PRINT setup', round(time.time()-t, 1)); os.makedirs(out, exist_ok=True); t = time.time()
s.render.image_settings.file_format = 'JPEG'; s.render.image_settings.quality = 90
for f in range(f0, f1+1, st): s.frame_set(f); s.render.filepath = os.path.abspath(f'{out}/f_{f:04d}'); bpy.ops.render.render(write_still=True)
print('PRINT', len(range(f0, f1+1, st)), 'frames in', round(time.time()-t, 1))
