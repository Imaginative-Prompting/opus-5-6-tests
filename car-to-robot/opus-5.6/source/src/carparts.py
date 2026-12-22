"""cut the car master surfaces into real panels + fittings -> work/car.npz"""
import numpy as np, sys, json, time
import carshape as cs, mesher as ms
from cut2d import S, C, circle, band, rect, spline, Shape
G = .0018; HEM = .0022            # half gap, hem radius
OUT = {}; META = {}
def put(name, v, f, n, m=None, mats=('paint', 'inner'), grp=None, mir=True):
    fs = f if isinstance(f, list) else [f]
    nf = sum(len(a) for a in fs)
    if nf == 0: print('  EMPTY', name); return
    OUT[name] = dict(v=np.asarray(v, np.float32), t=[a for a in fs if a.shape[1] == 3], q=[a for a in fs if a.shape[1] == 4],
                     n=None if n is None else np.asarray(n, np.float32), m=np.zeros(nf, np.int8) if m is None else np.asarray(m, np.int8))
    # keep face order tri.. then quads consistent with m
    order = [a.shape[1] for a in fs]; assert order == sorted(order), name
    META[name] = dict(mats=list(mats), grp=grp or name, mir=mir)

# ------------------------------------------------------------------ pressed inner frame, bolts and brackets on the hidden side of a panel
MECH = ('gun', 'edge', 'steel', 'dark', 'brass', 'chrome', 'rubber', 'glow')
def _merge(ps):
    """ps: (V, [faces..], N, m) -> one, triangles first"""
    b = 0; Vs, Ns, T, Q, mt, mq = [], [], [], [], [], []
    for V, F, N, m in ps:
        k = 0
        for f in F:
            f = np.asarray(f); mm = np.asarray(m)[k:k+len(f)]; k += len(f)
            if len(f) == 0: continue
            (T if f.shape[1] == 3 else Q).append(f+b); (mt if f.shape[1] == 3 else mq).append(mm)
        Vs.append(V); Ns.append(N); b += len(V)
    F = [np.concatenate(T)]+([np.concatenate(Q)] if Q else []); return np.concatenate(Vs), F, np.concatenate(Ns), np.concatenate(mt+mq)
def frame_of(name, v, t, n, depth):
    import mech as M, prim as P, zlib; from scipy.spatial import cKDTree
    r = np.random.default_rng(zlib.crc32(name.encode())); ids, O, E = ms.rim(v, t, n); ids = ids[np.abs(v[ids, 1]) > 4e-4]; d = cKDTree(v[ids]).query(v)[0]
    if d.max() < .045: return []
    c = v.mean(0); _, _, vt = np.linalg.svd((v-c)[::max(1, len(v)//3000)], full_matrices=False); a, b = (v-c)@vt[0], (v-c)@vt[1]; th = np.radians(r.choice([38, 52, 64])); s = r.uniform(.15, .19)
    rib = np.full(len(v), 9.)
    for sg in (1, -1): q = (a*np.cos(th)+sg*b*np.sin(th))/s; rib = np.minimum(rib, np.abs(q-np.round(q))*s)
    phi = np.maximum(.0135-np.abs(d-.036), np.minimum(.0095-rib, d-.030)); v3, t3, _ = ms.clip(v, t, -phi); ps = []
    if len(t3):
        k = cKDTree(v).query(v3)[1]; n3 = n[k]; V, F, N, m = ms.solid(v3-n3*(depth+.010), t3[:, ::-1], -n3, .0018, .013, False); ps.append((V, F, N, np.where(m == 0, 2, 2)))
    # fasteners along the pressed rim, brackets where ribs cross
    T_ = cKDTree(v); room = T_.query(v-n*(depth+.066))[0] > .050          # nothing may poke out through a thin lip or into a wheel arch
    for ax_, r_, ra_ in ((cs.FAX, cs.FR, cs.FARCH), (cs.RAX, cs.RR, cs.RARCH)): room &= ~((np.hypot(v[:, 0]-ax_, v[:, 2]-r_) < ra_+.085) & (np.abs(v[:, 1]) > .55))
    ring = np.nonzero(room & (np.abs(d-.036) < .004) & ((np.abs(v[:, 1]) > .16) | (v[:, 0] < 1.9)))[0]; r.shuffle(ring); pts = []
    for i in ring[:1500]:
        if all(((v[i]-v[j])**2).sum() > .105**2 for j in pts): pts.append(i)
        if len(pts) > 26: break
    def place(p, i, dz, spin=0.): z = -n[i]; x = vt[0]-z*(vt[0]@z); x /= np.linalg.norm(x); R = np.stack([x, np.cross(z, x), z], 1)@P.rot('z', spin); return M.mv(p, R, v[i]+z*(depth+dz))
    gg = [place(M.B(.0062, int(r.integers(0, 2))), i, .0100) for i in pts]
    core = np.nonzero(room & (d > .055) & (rib < .012) & ((np.abs(v[:, 1]) > .16) | (v[:, 0] < 1.9)))[0]; r.shuffle(core); q = []
    for i in core[:1500]:
        if all(((v[i]-v[j])**2).sum() > .20**2 for j in q): q.append(i)
        if len(q) > 5: break
    for j, i in enumerate(q): gg.append(place(M.block(r.uniform(.07, .12), r.uniform(.045, .07), r.uniform(.022, .034), int(r.integers(1e6))) if j % 3 else M.drum(r.uniform(.026, .036), r.uniform(.030, .040), int(r.integers(1e6))), i, .022, r.choice([0, np.pi/2])))
    if gg: V, F, m = M.jn(*gg); V, F, N = P.split_normals(np.asarray(V, float), F, 30); ps.append((V, F, N, np.asarray(m)+2))
    return ps
# ------------------------------------------------------------------ outlines
ARCHF = circle(cs.FAX, cs.FR+.008, cs.FARCH); ARCHR = circle(cs.RAX, cs.RR+.010, cs.RARCH)
DOOR = S(spline([(.93,1.0),(.845,.80),(.775,.60),(.725,.42),(.680,.285),(.655,.185),(.610,.130),(.0,.130),(-.430,.130),(-.470,.200),(-.490,.290),(-.540,.42),(-.60,.60),(-.622,.76),(-.60,1.0)], 10), .045)
SKIRT = S(spline([(1.25,-.1),(1.25,.180),(.95,.184),(.2,.196),(-.55,.206),(-.80,.222),(-.93,.285),(-1.05,.36),(-1.40,.36),(-1.40,-.1)], 8))
INTAKE = S(spline([(-.655,.735),(-.62,.62),(-.565,.46),(-.505,.335),(-.60,.325),(-.74,.375),(-.845,.47),(-.880,.60),(-.835,.70),(-.745,.735)], 8), .015)
HOOD = S(spline([(1.35,-.2),(1.35,.0),(1.35,.3),(1.30,.62),(1.10,.655),(.80,.70),(.80,.80),(1.12,.70),(1.12,.665)][:3], 3)+0 if False else
         [(.6,-.3),(.6,.62),(.90,.618),(1.20,.600),(1.50,.565),(1.78,.518),(1.97,.462),(2.055,.405),(2.105,.30),(2.128,.16),(2.135,0),(2.135,-.3)], .03)
HL = S(spline([(2.150,.470),(2.105,.590),(2.020,.705),(1.905,.800),(1.775,.862),(1.690,.880),(1.775,.800),(1.875,.700),(1.965,.590),(2.060,.500)], 8), .006)
VENT = S([(1.13,.20),(1.10,.47),(1.33,.455),(1.42,.23)], .02)
FBL = 1.735                                                   # fender / bumper line (x)
CI = S([(-.1,.165),(.44,.165),(.555,.405),(.50,.435),(-.1,.435)], .018)           # centre intake (front view y,z)
SI = S([(.545,.165),(.90,.175),(.925,.30),(.875,.40),(.665,.425),(.625,.405)], .018)
LIP = rect(-.2, -.1, 1.2, .150)
RBL = S([(-1.50,-.05),(-1.50,.47),(-1.735,.52),(-1.80,.600),(-1.905,.650),(-1.93,.70),(-1.93,1.2),(-2.6,1.2),(-2.6,0)], .03)   # rear bumper zone (side)
TL = S([(-.1,.700),(.78,.700),(.90,.715),(1.1,.735),(1.1,.790),(.90,.782),(-.1,.762)], .008)       # tail light band (rear view y,z)
RP = S([(-.1,.425),(.60,.425),(.70,.50),(.795,.660),(.780,.682),(-.1,.682)], .015)     # mesh panel
DTUN = S([(-.1,-.1),(-.1,.350),(.50,.350),(.64,.315),(.70,.20),(.70,-.1)], .012)
DIF = S([(-.1,-.1),(-.1,.395),(.60,.395),(.735,.360),(.86,.240),(1.2,.200),(1.2,-.1)], .01)

HANDLE = S([(-.335,.668),(-.335,.694),(-.485,.704),(-.485,.678)], .011)
FUEL = circle(-.765,.845,.055)
def side_of_cabin(v):       # >0 where the greenhouse surface is side glass, <0 roof/screen
    ya = np.abs(v[:, 1]); return (ya-cs.Gs(v[:, 0], v[:, 2]))-(v[:, 2]-cs.Gt(v[:, 0], ya))
DLO = S(spline([(.80,.70),(.835,.822),(.62,.905),(.40,.985),(.20,1.040),(.0,1.072),(-.25,1.086),(-.45,1.070),(-.62,1.020),(-.76,.955),(-.80,.905),(-.70,.60)], 10), .02)
WS = S([(1.5,-.2),(1.5,.9),(.80,.735),(.55,.665),(.30,.590),(.165,.530),(.145,.40),(.135,.2),(.13,0),(.13,-.2)], .03)
LOUV = S([(-.70,-.2),(-.70,.44),(-1.0,.42),(-1.45,.365),(-1.72,.30),(-1.80,.15),(-1.81,0),(-1.81,-.2)], .04)

# hidden transformation seams: (projection, region) successively split a panel into inside/outside
def _jx(x, d=.06, y0=.12, y1=.34): return S([(4,-2),(x,-2),(x,y0),(x-d,y0+.05),(x-d,y1-.02),(x,y1+.03),(x,2),(4,2)])          # x>line, jogged (top view)
def _jz(pts): return S([(3,-2)]+pts+[(-3,-2)])                                                                                 # below a jogged line (side view)
SPLIT = {
 'hood': [('top', _jx(1.58))],
 'nose': [('front', S([(.53,-1),(.53,.44),(.60,.50),(.60,2),(3,2),(3,-1)]))],
 'fender': [('side', S([(1.02,-1),(1.02,.60),(.96,.68),(.96,2),(-3,2),(-3,-1)])), ('top', S([(3,.66),(1.42,.655),(1.36,.70),(-3,.70),(-3,2),(3,2)]))],
 'door': [('side', _jz([(3,.47),(.45,.49),(.38,.53),(-.10,.55),(-.16,.51),(-3,.53)])), ('side', S([(.20,-1),(.20,.38),(.14,.44),(.14,.62),(.22,.70),(.22,2),(3,2),(3,-1)]))],
 'quarter': [('side', S([(-.93,-1),(-.93,.70),(-.98,.78),(-.98,2),(3,2),(3,-1)])), ('side', S([(-1.40,-1),(-1.40,.84),(-1.46,.88),(-1.46,2),(-4,2),(-4,-1)])), ('top', S([(3,.72),(-1.2,.72),(-1.26,.77),(-3,.77),(-3,2),(3,2)]))],
 'tail': [('side', S([(-1.0,-1),(-1.0,.500),(-1.735,.530),(-1.82,.42),(-1.82,-1)])), ('front', S([(-1,.80),(.70,.80),(.76,.84),(2,.84),(2,2),(-1,2)])), ('front', S([(.74,-1),(.74,2),(2,2),(2,-1)]))],
 'roof': [('top', S([(3,-1),(.10,-1),(.10,.28),(.04,.34),(.04,2),(3,2)])), ('top', S([(-3,.36),(-.3,.36),(-.36,.42),(3,.42),(3,2),(-3,2)]))],
 'rearcab': [('top', S([(-4,-1),(-1.24,-1),(-1.24,.44),(-1.30,.50),(-1.30,2),(-4,2)]))],
 'difpanel': [('front', S([(.70,-1),(.70,2),(2,2),(2,-1)]))],
}
def build(h=.006):
    t0 = time.time()
    import hashlib, os
    key = hashlib.md5(open(cs.__file__, 'rb').read()+open(ms.__file__, 'rb').read()+str(h).encode()).hexdigest()[:10]; cf = f'work/master_{key}.npz'
    if os.path.exists(cf): z = np.load(cf); lv, lt, gv, gt = z['lv'], z['lt'], z['gv'], z['gt']
    else:
        lv, lt = ms.extract(cs.lower, (-2.42, -.02, .05), (2.42, 1.10, 1.02), h)
        lv, lt, _ = ms.clip(lv, lt, -cs.green(*lv.T)+G+.001)
        lv, lt, _ = ms.clip(lv, lt, -lv[:, 1]-.0003)
        gv, gt = ms.extract(cs.green, (-2.4, -.02, .70), (1.5, 1.0, 1.2), h)
        gv, gt, _ = ms.clip(gv, gt, -cs.lower(*gv.T)-.012)
        gv, gt, _ = ms.clip(gv, gt, -gv[:, 1]-.0003)
        gv, gt, _ = ms.clip(gv, gt, -(gv[:, 0]+1.93))
        np.savez(cf, lv=lv, lt=lt, gv=gv, gt=gt)
    print('master', len(lt), len(gt), round(time.time()-t0, 1))
    M = {'low': (lv, lt, cs.lower), 'grn': (gv, gt, cs.green)}
    vis = G+HEM
    def piece(name, master, cons, mats=('paint', 'inner'), depth=.014, grp=None, hem=HEM, back=True, hidden=()):
        v, t, f = M[master]
        v, t = ms.cut(v, t, [(p, s, k, vis) for p, s, k in cons]+[(p, s, k, 0.0) for p, s, k in hidden])
        if len(t) == 0: print('  EMPTY', name); return None
        # drop crumbs
        n = cs.normals(f, v)
        def rf(pb):
            nonlocal hidden
            r = np.full(len(pb), hem); r[np.abs(pb[:, 1]) < 4e-4] = 0
            for p, s, k in hidden:
                d = s(pb) if p == 'fn' else s.sd(pb[:, ms.PROJ[p][0]], pb[:, ms.PROJ[p][1]])
                r[np.abs(d) < 2e-4] = 0
            return r
        subs = [(name, v, t, [])]
        for p, sh in SPLIT.get(name, []):
            nx = []
            for nm, vv, tt, hid in subs:
                for q, sg in (('a', 1), ('b', -1)):
                    v2, t2 = ms.cut(vv, tt, [(p, sh, sg, 0.0)])
                    if len(t2) == 0: continue
                    ar = np.linalg.norm(np.cross(v2[t2[:, 1]]-v2[t2[:, 0]], v2[t2[:, 2]]-v2[t2[:, 0]]), axis=1).sum()/2
                    if ar < .004: continue
                    nx.append((nm+q, v2, t2, hid+[(p, sh, sg)]))
            subs = nx
        base_hidden = hidden
        for nm, vv, tt, hid in subs:
            hidden = list(base_hidden)+hid; n = cs.normals(f, vv)
            V, F, N, m = ms.solid(vv, tt, n, rf, depth, back, nocentre=mats[0] in ('glass', 'lens', 'taillens')); mm = mats
            if mats[0] in ('paint', 'carbon') and name not in ('fuel', 'handle'):
                fr = frame_of(nm, vv, tt, n, depth)
                if fr: V, F, N, m = _merge([(V, F, N, m)]+fr); mm = tuple(mats)+MECH
            put(nm, V, F, N, m, mm, grp or name)
        return v, t, n
    def open_(name, master, cons, d, depth, taper=.85, mats=('black',), grp=None):
        v, t, f = M[master]
        v, t = ms.cut(v, t, [(p, s, k, 0.0) for p, s, k in cons]); n = cs.normals(f, v)
        V, F, N = ms.duct(v, t, n, d, depth, taper)
        F = [F[0], F[1]]; put(name, V-n.mean(0)*.004*0, F, N, None, mats, grp)
        return v, t, n
    front = ('fn', lambda v: -(v[:, 0]-.55), 1)            # front half
    rear = ('fn', lambda v: v[:, 0]+1.0, 1)
    NOSEZ = S([(1.55,-.1),(1.55,.47),(FBL,.50),(FBL,1.4),(3,1.4),(3,-.1)])       # side view zone ahead of the fender line
    # ---- front
    piece('hood', 'low', [('top', HOOD, 1), ('top', VENT, -1), front], grp='hood')
    open_('hoodvent', 'low', [('top', VENT, 1), front], (-.35, 0, -1), .05, .92, grp='hood')
    piece('nose', 'low', [('side', NOSEZ, 1), ('top', HOOD, -1), ('top', HL, -1), ('front', CI, -1), ('front', SI, -1), ('front', LIP, -1), ('side', ARCHF, -1)], grp='nose')
    piece('lip', 'low', [('side', NOSEZ, 1), ('front', LIP, 1), ('side', ARCHF, -1), ('fn', lambda v: .100-v[:, 2], 1)], ('carbon', 'inner'), grp='nose')
    open_('ci_duct', 'low', [('front', CI, 1), front], (-1, 0, .05), .16, .92, grp='nose')
    open_('si_duct', 'low', [('front', SI, 1), front], (-1, -.25, .05), .15, .85, grp='nose')
    piece('hl_glass', 'low', [('top', HL, 1), front], ('lens', 'lens'), .004, grp='headlight', hem=.001, back=False)
    open_('hl_bucket', 'low', [('top', HL, 1), front], (-.75, -.12, -.55), .11, .86, ('gloss',), grp='headlight')
    piece('fender', 'low', [('side', NOSEZ, -1), ('side', DOOR, -1), ('top', HOOD, -1), ('top', HL, -1), ('side', ARCHF, -1), ('side', SKIRT, -1), ('fn', lambda v: -(v[:, 0]-.30), 1)], grp='fender')
    # ---- side
    piece('door', 'low', [('side', DOOR, 1), ('side', SKIRT, -1), ('side', HANDLE, -1)], grp='door')
    piece('handle', 'low', [('side', HANDLE, 1), ('fn', lambda v: .5-v[:, 1], 1)], grp='door')
    piece('skirt', 'low', [('side', SKIRT, 1), ('side', ARCHF, -1), ('side', ARCHR, -1), ('fn', lambda v: .845-v[:, 1], 1)], ('carbon', 'inner'), grp='skirt')
    piece('quarter', 'low', [('side', DOOR, -1), ('side', SKIRT, -1), ('side', ARCHR, -1), ('side', INTAKE, -1), ('side', RBL, -1), ('side', FUEL, -1), ('fn', lambda v: v[:, 0]-.30, 1)], grp='quarter')
    open_('intake_duct', 'low', [('side', INTAKE, 1), ('fn', lambda v: .5-v[:, 1], 1)], (-.75, -1, 0), .16, .82, grp='quarter')
    piece('fuel', 'low', [('side', FUEL, 1), ('fn', lambda v: .5-v[:, 1], 1)], grp='quarter')
    # ---- rear
    piece('tail', 'low', [('side', RBL, 1), ('side', ARCHR, -1), ('front', TL, -1), ('front', RP, -1), ('front', DIF, -1), ('fn', lambda v: .110-v[:, 2], 1)], grp='tail')
    piece('tl_glass', 'low', [('side', RBL, 1), ('front', TL, 1), ('fn', lambda v: v[:, 0]+1.5, 1)], ('taillens', 'taillens'), .004, grp='taillight', hem=.001, back=False)
    open_('tl_bucket', 'low', [('side', RBL, 1), ('front', TL, 1), rear], (1, 0, 0), .05, .97, ('gloss',), grp='taillight')
    open_('rp_duct', 'low', [('front', RP, 1), rear], (1, 0, 0), .14, .95, grp='tail')
    piece('difpanel', 'low', [('side', RBL, 1), ('front', DIF, 1), ('side', ARCHR, -1), ('front', DTUN, -1), ('fn', lambda v: .100-v[:, 2], 1)], ('carbon', 'inner'), grp='diffuser')
    open_('dif_tun', 'low', [('front', DTUN, 1), rear], (1, 0, -.42), .42, .98, ('black',), grp='diffuser')
    # ---- cabin
    sd = ('fn', lambda v: -side_of_cabin(v)-.015, 1); tp = ('fn', lambda v: side_of_cabin(v)+.0, 1)
    piece('screen', 'grn', [('top', WS, 1), tp], ('glass', 'glass'), .005, grp='screen')
    piece('sideglass', 'grn', [('side', DLO, 1), sd], ('glass', 'glass'), .005, grp='door')
    ROOFB = rect(-.655, -2, 2.0, 2)
    # painted arch and roof
    v, t, f = M['grn']
    notdlo = ('fn', lambda v: -np.maximum(DLO.sd(v[:, 0], v[:, 2]), -side_of_cabin(v)-.015), 1)
    piece('roof', 'grn', [('top', WS, -1), notdlo, ('top', ROOFB, 1)], grp='roof')
    piece('rearcab', 'grn', [notdlo, ('top', ROOFB, -1), ('top', LOUV, -1)], grp='rearcab')
    open_('louv_well', 'grn', [('top', LOUV, 1), ('fn', lambda v: v[:, 0]+.5, 1)], (.0, 0, -1), .045, .97, grp='rearcab')
    print('panels', round(time.time()-t0, 1), 'tris', sum(sum(len(a) for a in o['t'])+2*sum(len(a) for a in o['q']) for o in OUT.values()))

def save(path):
    D = {}
    for k, o in OUT.items():
        D[k+'/v'] = o['v']; D[k+'/m'] = o['m']
        D[k+'/t'] = np.concatenate(o['t']).astype(np.int32) if o['t'] else np.zeros((0, 3), np.int32)
        D[k+'/q'] = np.concatenate(o['q']).astype(np.int32) if o['q'] else np.zeros((0, 4), np.int32)
        if o['n'] is not None: D[k+'/n'] = o['n']
    import os; q = path.replace('.npz', '_tmp.npz'); np.savez(q, **D); json.dump(META, open(q.replace('.npz', '.json'), 'w'), indent=0); os.replace(q.replace('.npz', '.json'), path.replace('.npz', '.json')); os.replace(q, path)          # swapped in whole

if __name__ == '__main__':
    build(float(sys.argv[1]) if len(sys.argv) > 1 else .010)
    save('work/car.npz')
