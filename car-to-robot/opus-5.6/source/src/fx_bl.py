"""effects inside Blender: torn road, smoke volume, sparks, rubble, eye ignition, lamps. build() once, update(f) before every render"""
import bpy, numpy as np, math, os, json, blu, mats, carload
from mats import _new, bsdf
import scene_bl as S
G = {}
def _story():
    A = np.load('work/anim.npz'); return A['f'], A['tau']
def build(f0, f1, opt, obs):
    A_ = np.load('work/anim.npz'); G['pel'] = (A_['f'], A_['B/pelvis'][:, 0, 3]); F, T = _story(); G.update(tau=lambda f: float(np.interp(f, F, T)), obs=obs, opt=opt, f0=f0); s = bpy.context.scene; import env_bl as E
    z = np.load('work/fx.npz'); G['z'] = {k: z[k] for k in z.files if k[0] in 'sd' and k[1:].isdigit() and f0 <= int(k[1:]) <= f1}; K_ = np.load('work/cam.npz'); G['cam'] = (K_['f'], K_['P'], K_['Q'])
    # ---- road: big plane with a window, fine animated grid in the window
    R = np.load('work/fx_road.npz'); x, y = R['x'], R['y']; nx, ny = len(x), len(y); X, Y = np.meshgrid(x, y, indexing='ij'); co = np.stack([X, Y, 0*X], -1).reshape(-1, 3).astype(np.float32); i = np.arange(nx-1)[:, None]; j = np.arange(ny-1)[None]; q = np.stack([i*ny+j, (i+1)*ny+j, (i+1)*ny+j+1, i*ny+j+1], -1).reshape(-1, 4)
    m = E.road_mat(float(opt.get('wet', 1))); xa, xb, ya, yb = float(x[0]), float(x[-1]), float(y[0]), float(y[-1]); x0, x1 = -900., 2000.
    v = [(x0, -13.2, 0), (x1, -13.2, 0), (x1, ya, 0), (x0, ya, 0), (x0, ya, 0), (xa, ya, 0), (xa, yb, 0), (x0, yb, 0), (xb, ya, 0), (x1, ya, 0), (x1, yb, 0), (xb, yb, 0), (x0, yb, 0), (x1, yb, 0), (x1, 13.2, 0), (x0, 13.2, 0)]; blu.mesh('road', v, np.arange(16).reshape(4, 4), None, m)
    p = blu.mesh('patch', co, q, None, m); at = p.data.attributes.new('dmg', 'FLOAT', 'POINT'); p.cycles.use_motion_blur = False
    G['patch'] = p; G['co'] = co; G['L'] = [{k: R[f'L{i}/{k}'] for k in ('H', 'd', 't', 'xf', 'xb')} for i in range(int(R['nl']))]; G['I'] = [{k: R[f'I{i}/{k}'] for k in ('H', 'd', 't0', 'a', 'r')} for i in range(int(R['ni']))]; G['X'] = X
    # ---- sparks: thin crossed blades, rebuilt every frame (they carry their own blur)
    n = max([len(a) for k, a in G['z'].items() if k[0] == 's']+[1]); G['ns'] = n; k = np.arange(n)[:, None]*8; f = np.concatenate([k+[0, 1, 3, 2], k+[4, 5, 7, 6]]); g = _new('spark'); h = g.n('Attribute', dict(attribute_name='spk')).outputs['Fac']
    c = g.mix(g.ramp(h, .0, .35), (1.0, .16, .02), (1.0, .46, .12)); c = g.mix(g.ramp(h, .35, .85), c, (1.0, .80, .50)); em = g.n('Emission', None, Color=c, Strength=g.math('MULTIPLY', g.math('POWER', h, 1.8), float(opt.get('spark', 130)))); mt = g.end(em); mt.cycles.emission_sampling = 'NONE'          # ('heat' is a reserved volume name in Cycles: never use it for a mesh attribute)
    o = blu.mesh('sparks', np.full((n*8, 3), -60., np.float32), f, None, mt, smooth=False); o.data.attributes.new('spk', 'FLOAT', 'POINT'); ride(o); o.visible_shadow = False; G['sparks'] = o
    G['sl'] = []
    for nme in ('footL', 'footR', 'handR'):
        l = bpy.data.lights.new('sl', 'POINT'); l.color = (1, .55, .22); l.shadow_soft_size = .045; l.energy = 0; lo = bpy.data.objects.new('sl', l); s.collection.objects.link(lo); lo.cycles.use_motion_blur = False; lo.visible_camera = False; G['sl'].append((nme, lo, z['TF'], z['k/'+nme]))
    # ---- water: stretched beads that catch the low sun from behind
    n = max([len(a) for k, a in G['z'].items() if k[0] == 'd']+[1]); G['nd'] = n; k = np.arange(n)[:, None, None]*6; f = (k+np.array([[0, 2, 3], [0, 3, 4], [0, 4, 5], [0, 5, 2], [1, 3, 2], [1, 4, 3], [1, 5, 4], [1, 2, 5]])[None]).reshape(-1, 3); g = _new('water'); w1 = g.n('BsdfTranslucent', None, Color=(.96, .97, 1.)); w2 = g.n('BsdfAnisotropic', None, Color=(1, 1, 1), Roughness=.12); w3 = g.n('BsdfTransparent', None); k1 = g.n('MixShader', None, i0=.30, i1=w1, i2=w2); mt = g.end(g.n('MixShader', None, i0=g.n('Attribute', dict(attribute_name='op')).outputs['Fac'], i1=w3, i2=k1))
    o = blu.mesh('drops', np.full((n*6, 3), -60., np.float32), f, None, mt, smooth=False); o.data.attributes.new('op', 'FLOAT', 'POINT'); ride(o); o.visible_shadow = False; G['drops'] = o
    # ---- rubble
    rb = {k[4:]: z[k] for k in z.files if k.startswith('rub/')}
    import assets_bl as AB; src = AB.get('chunks'); fr = rb['f']; i0, i1 = np.searchsorted(fr, f0-1), np.searchsorted(fr, f1+1)+1; sl = slice(max(i0, 0), i1); C = bpy.data.collections.new('rubble'); s.collection.children.link(C)
    for i in range(len(rb['r'])):
        if not rb['v'][i, sl].any(): continue
        ob = bpy.data.objects.new(f'rub{i}', src[f"chunk{rb['k'][i]}"]); C.objects.link(ob); ob.scale = [float(rb['r'][i])]*3; ob.rotation_mode = 'QUATERNION'; q = S_cont(rb['q'][i, sl]); p = rb['p'][i, sl]; ch = []; ob.location = p[-1]; ob.rotation_quaternion = q[-1]
        if np.ptp(p, axis=0).max() > 1e-5: ch += [('location', k, p[:, k]) for k in range(3)]+[('rotation_quaternion', k, q[:, k]) for k in range(4)]
        if not rb['v'][i, sl].all(): ch.append(('hide_render', 0, (~rb['v'][i, sl]).astype(np.float32)))
        if ch: S.fcurves(ob, ch, fr[sl])
    # ---- smoke
    g = _new('smoke'); den = g.n('Attribute', dict(attribute_name='density')).outputs['Fac']; M = g.math; po = g.pos(); wn = g.n('TexNoise', dict(noise_dimensions='4D'), Vector=po, Scale=3.1, Detail=6., Roughness=.62, Distortion=.6); G['smw'] = wn.inputs['W']; er = M('SUBTRACT', wn.outputs[0], .5)      # fine curls the grid is too coarse to hold
    d = M('MULTIPLY', M('MAXIMUM', M('ADD', den, M('MULTIPLY', M('MULTIPLY', er, 3.4), M('MINIMUM', M('MULTIPLY', den, 2.2), .55))), 0.), float(opt.get('smoke', .42))); v = g.n('VolumePrincipled', None, Color=(.97, .97, .97), Density=0., Anisotropy=.30); g.t.links.new(d, v.inputs['Density']); g.t.links.new(v.outputs[0], g.out.inputs[1]); G['smat'] = g.m; G['vol'] = None
    # ---- headlights throw light on the road
    G['hl'] = []
    for sd in 'LR':
        l = bpy.data.lights.new('hl', 'SPOT'); l.spot_size = math.radians(50); l.spot_blend = 1.0; l.energy = 110; l.color = (.88, .94, 1.0); l.shadow_soft_size = .05; o = bpy.data.objects.new('hl', l); s.collection.objects.link(o); G['hl'].append((sd, o))
    # soft fill that only touches the actor, riding beside the camera
    l = bpy.data.lights.new('fill', 'AREA'); l.shape = 'RECTANGLE'; l.size = 3.4; l.size_y = 2.2; l.color = (.80, .88, 1.0); fo = bpy.data.objects.new('fill', l); s.collection.objects.link(fo); fo.rotation_mode = 'QUATERNION'; G['fill'] = fo; fo.cycles.use_motion_blur = False; fo.visible_camera = False
    l = bpy.data.lights.new('bounce', 'AREA'); l.shape = 'DISK'; l.size = 5.0; l.color = (1.0, .60, .30); bo = bpy.data.objects.new('bounce', l); s.collection.objects.link(bo); bo.rotation_mode = 'QUATERNION'; bo.cycles.use_motion_blur = False; bo.visible_camera = False; G['bounce'] = bo          # low sun thrown back up by the wet deck
    try: fo.light_linking.receiver_collection = bpy.data.collections['actors']; bo.light_linking.receiver_collection = bpy.data.collections['actors']
    except Exception as e: print('PRINT no light linking', e)
    G['camz'] = (K_['f'], K_['P'], K_['fw'])
    z2 = np.load('work/fit.npz'); v = z2['hl_proj/v']; G['hc'] = (v.min(0)+v.max(0))/2
    G['eye'] = [(mats.get(n).node_tree.nodes['Principled BSDF'].inputs['Emission Strength'], st) for n, st in (('eyecore', 7.5), ('eyering', 11.))]; G['core'] = (mats.get('glow').node_tree.nodes['Principled BSDF'].inputs['Emission Strength'], 12.)
def cam_at(f):
    import xform as X; F, P, Q = G['cam']; i = int(np.clip(np.searchsorted(F, f, 'right')-1, 0, len(F)-2)); w = (f-F[i])/(F[i+1]-F[i]); q = Q[i]*(1-w)+Q[i+1]*w; return P[i]*(1-w)+P[i+1]*w, X.unquat((q/np.linalg.norm(q))[None])[0]
def streak(f, a, b):
    """what the film sees while the shutter is open: the particle relative to the moving camera, from open to close (camera space)"""
    (pa, Ra), (pb, Rb) = cam_at(f-.25), cam_at(f+.25); return (a-pa)@Ra, (b-pb)@Rb
def ride(o):
    """tie a streak mesh to the camera, so that its own motion blur cancels the camera's"""
    o.parent = bpy.context.scene.camera; o.cycles.use_motion_blur = True; o.cycles.use_deform_motion = False
def S_cont(q):
    d = (q[1:]*q[:-1]).sum(1) < 0; f = np.cumprod(np.where(d, -1, 1)); q = q.copy(); q[1:] *= f[:, None]; return q
def road(t):
    H = np.zeros(G['X'].shape, np.float32); D = np.zeros_like(H); X = G['X']
    for L in G['L']:
        if t <= L['t'][0]: continue
        xf = min(float(np.interp(t, L['t'], L['xf'])), float(L['xb'])); r = np.clip((xf-X)/.16, 0, 1); r = r*r*(3-2*r); mv = np.clip((float(L['t'][-1])+.2-t)/.4, 0, 1); pile = np.exp(-((X-xf-.10)/.10)**2)*.055*np.clip(L['d'].max(1, keepdims=True), 0, 1)*(L['d'] > .02)*0; H += L['H']*r+pile; D = np.maximum(D, L['d']*r)
    for I in G['I']:
        u = t-float(I['t0'])
        if u <= 0: continue
        w = np.clip((u*26-I['r'])/.35, 0, 1); e = (1-np.exp(-u/.018))*(1+.55*np.exp(-u*7)*np.cos(u*16)); H += I['H']*w*e; D = np.maximum(D, I['d']*w)
    return H, D
def eye(t):
    if t < 2.60: return 0.
    u = t-2.60; return float(np.clip(u/.03, 0, 1)*(.55 if u < .05 else .05 if u < .09 else .9 if u < .13 else .15 if u < .17 else min(1.0, .4+(u-.17)*4)*(1+.9*math.exp(-max(u-.17, 0)*3.5))))
def update(f):
    t = G['tau'](f); G['w'] = bpy.context.scene
    live = any(L['t'][0] < t < L['t'][-1]+.08 for L in G['L']) or any(0 < t-float(I['t0']) < 1.25 for I in G['I']); last = G.get('tlast', -99); jump = any(last < e <= t for e in [float(L['t'][-1]) for L in G['L']]+[float(I['t0'])+1.2 for I in G['I']])
    if live or jump or last == -99:
        G['tlast'] = t; H, D = road(t); co = G['co'].copy(); co[:, 2] = H.ravel(); me = G['patch'].data; me.vertices.foreach_set('co', co.ravel()); me.attributes['dmg'].data.foreach_set('value', D.ravel()); me.update()
    P = G['z'].get(f's{f}'); n = G['ns']; co = np.tile(np.array([0, 0, 60.], np.float32), (n*8, 1)); heat = np.zeros(n*8, np.float32); cp = G['cam'][1][np.searchsorted(G['cam'][0], f)]
    if P is not None and len(P):
        m, h = (P[:, :3]+P[:, 3:6])/2, (P[:, 3:6]-P[:, :3])/2*(.75+.75*np.random.default_rng(5).random(len(P)))[:, None]; a, b = streak(f, m-h, m+h); d = b-a; L = np.linalg.norm(d, axis=1, keepdims=True); d = d/np.maximum(L, 1e-6); e = P[:, 6]; sz = P[:, 7]; m = (a+b)/2; dist = np.linalg.norm(m, axis=1); r = np.clip(dist*.00023, .0006, .0028)*(.45+.55*sz)*(.45+.55*np.sqrt(np.clip(e, 0, 1))); ext = np.maximum(r*1.6-L[:, 0]*.5, 0)[:, None]*d; a = a-ext; b = b+ext
        u = np.cross(d, m); u /= np.maximum(np.linalg.norm(u, axis=1, keepdims=True), 1e-6); w = np.cross(d, u); r = r[:, None]; q = np.stack([a-u*r*.35, a+u*r*.35, b-u*r, b+u*r, a-w*r*.35, a+w*r*.35, b-w*r, b+w*r], 1); q[(dist < .45) | (np.maximum(a[:, 2], b[:, 2]) > -.25)] = (0, 0, 60.); co[:len(P)*8] = q.reshape(-1, 3); hh = e*(.55+.45*np.minimum(sz, 1))*np.clip(.05/np.maximum(L[:, 0], .05), .25, 1)**.35; heat[:len(P)*8] = (hh[:, None]*np.array([.30, .30, 1, 1, .30, .30, 1, 1])).ravel()
    me = G['sparks'].data; me.vertices.foreach_set('co', co.ravel()); me.attributes['spk'].data.foreach_set('value', heat); me.update()
    P_ = P; P = G['z'].get(f'd{f}'); n = G['nd']; co = np.tile(np.array([0, 0, 60.], np.float32), (n*6, 1)); op = np.zeros(n*6, np.float32)
    if P is not None and len(P):
        a, b = streak(f, P[:, :3], P[:, 3:6]); r = P[:, 6]; d = b-a; L = np.linalg.norm(d, axis=1, keepdims=True); d = d/np.maximum(L, 1e-6); dist = np.linalg.norm((a+b)/2, axis=1); R0 = r; r = np.maximum(r, dist*.00022); ext = r[:, None]*d; a, b = a-ext, b+ext; u = np.cross(d, a+b); u /= np.maximum(np.linalg.norm(u, axis=1, keepdims=True), 1e-6); w = np.cross(d, u)
        o_ = np.clip((2*R0/(L[:, 0]+2*R0))**.55, 0, 1)*np.minimum(R0/r, 1)*float(G['opt'].get('dropop', .9)); r = r[:, None]; c = (a+b)/2; q = np.stack([a, b, c+u*r, c+w*r, c-u*r, c-w*r], 1); q[(dist < .40) | (np.maximum(a[:, 2], b[:, 2]) > -.25)] = (0, 0, 60.); co[:len(P)*6] = q.reshape(-1, 3); op[:len(P)*6] = np.repeat(o_, 6)
    me = G['drops'].data; me.vertices.foreach_set('co', co.ravel()); me.attributes['op'].data.foreach_set('value', op); me.update(); P = P_
    for nme, lo, TF, K in G['sl']:
        i = np.searchsorted(TF, t); p = K[min(i, len(K)-1)]; c = 0.
        if P is not None and len(P): c = float((np.exp(-(np.linalg.norm(P[:, :2]-p[:2], axis=1)/1.1)**2)*P[:, 6]).sum())
        lo.location = (p[0]-.35, p[1], .16); lo.data.energy = min(c, 260)*.30*(.75+.5*math.sin(t*911)*math.sin(t*577))
    # smoke
    G['smw'].default_value = t*.55
    if G['vol']: d = G['vol'].data; bpy.data.objects.remove(G['vol']); bpy.data.volumes.remove(d); G['vol'] = None
    fn = f'work/fx/vol_{f:04d}.npz'
    if os.path.exists(fn) and 'nosmoke' not in G['opt']:
        z = np.load(fn)
        if 'd' in z.files:
            import openvdb as vdb; a = z['d'].astype(np.float32); g = vdb.FloatGrid(); g.copyFromArray(a, tolerance=2e-3); vx = float(z['vx']); o = z['org']; g.transform = vdb.createLinearTransform([[vx, 0, 0, 0], [0, vx, 0, 0], [0, 0, vx, 0], [float(o[0])+vx/2, float(o[1])+vx/2, float(o[2])+vx/2, 1]]); g.name = 'density'; g.gridClass = vdb.GridClass.FOG_VOLUME; tmp = os.path.abspath(f'work/fx/_{os.getpid()}_{f:04d}.vdb'); vdb.write(tmp, grids=[g])
            v = bpy.data.volumes.new('smoke'); v.filepath = tmp; v.materials.append(G['smat']); ob = bpy.data.objects.new('smoke', v); bpy.context.scene.collection.objects.link(ob); G['vol'] = ob; G['tmp'] = tmp
    for sd, o in G['hl']:
        h = G['obs'].get('hl_proj.'+sd)
        if h is None: continue
        from mathutils import Vector, Matrix; m = h.matrix_world.copy(); p = m@Vector([float(c) for c in G['hc']]); fw = (m.to_3x3()@Vector((1, 0, -.045))).normalized(); o.location = p+fw*.10; o.rotation_mode = 'QUATERNION'; o.rotation_quaternion = fw.to_track_quat('-Z', 'Y')
    i = np.searchsorted(G['camz'][0], f); p, fw = G['camz'][1][i], G['camz'][2][i]; from mathutils import Vector; rt = np.cross(fw, [0, 0, 1.]); rt /= np.linalg.norm(rt); pos = p+rt*5.2-fw*.4+np.array([0, 0, 3.4]); tgt = p+fw*7.0; fo = G['fill']; fo.location = pos; fo.rotation_quaternion = Vector(tgt-pos).to_track_quat('-Z', 'Y'); q = min(1, max(0, (t+.3)/1.6)); fo.data.energy = float(G['opt'].get('fill', 240))*(.10+.90*q*q*(3-2*q))
    bx = float(np.interp(f, G['pel'][0], G['pel'][1])); bo = G['bounce']; pos = np.array([bx-3.6, 6.2, .25]); tgt = np.array([bx, .2, 4.4]); bo.location = pos; bo.rotation_quaternion = Vector(tgt-pos).to_track_quat('-Z', 'Y'); q = min(1, max(0, (t-.4)/1.4)); bo.data.energy = float(G['opt'].get('bounce', 520))*q*q*(3-2*q)
    k = eye(t)
    for s, st in G['eye']: s.default_value = st*k
    s, st = G['core']; s.default_value = st*(.05+.95*min(1, max(0, (t-.5)/.5)))*(1+.25*math.sin(t*9)*math.exp(-abs(t-2.7)))
def after():
    if G.get('tmp') and os.path.exists(G['tmp']): os.remove(G['tmp']); G['tmp'] = None
