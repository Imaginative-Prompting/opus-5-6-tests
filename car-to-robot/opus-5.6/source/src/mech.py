"""procedural mechanical kit. parts are (V, F, m) with m indexing MATS. local axis along Z unless noted. metres."""
import numpy as np, shapely, shapely.geometry as sg, shapely.affinity as aff
import prim as P
from cut2d import S, Shape, spline, circle, rect
MATS = ['gun', 'edge', 'steel', 'dark', 'brass', 'chrome', 'rubber', 'glow', 'paint']
GUN, EDGE, STEEL, DARK, BRASS, CHROME, RUBBER, GLOW, PAINT = range(9)

def tri(F): return np.concatenate([f if f.shape[1] == 3 else np.concatenate([f[:, [0, 1, 2]], f[:, [0, 2, 3]]]) for f in F if len(f)])
def trim(F, m):
    """triangulate faces and expand materials (faces ordered tri, quad)"""
    out = []; mm = []; c = 0
    for f in F:
        k = m[c:c+len(f)]; c += len(f)
        if f.shape[1] == 3: out.append(f); mm.append(k)
        else: out += [f[:, [0, 1, 2]], f[:, [0, 2, 3]]]; mm += [k, k]
    return np.concatenate(out), np.concatenate(mm)
def refine(V, T, m, L, it=5):
    """crack-free split of edges longer than L"""
    for _ in range(it):
        E = np.sort(np.concatenate([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]), 1); n = len(V)
        u, inv = np.unique(E[:, 0].astype(np.int64)*n+E[:, 1], return_inverse=True); a, b = u//n, u % n
        sp = np.linalg.norm(V[a]-V[b], axis=1) > L
        if not sp.any(): break
        mid = np.full(len(u), -1); mid[sp] = n+np.arange(sp.sum()); V = np.concatenate([V, (V[a[sp]]+V[b[sp]])/2])
        k = len(T); e = mid[inv].reshape(3, k).T; c = (e >= 0).sum(1); out = [T[c == 0]]; mo = [m[c == 0]]
        q = c == 3
        if q.any(): t, x = T[q], e[q]; out += [np.stack(z, 1) for z in ((t[:, 0], x[:, 0], x[:, 2]), (x[:, 0], t[:, 1], x[:, 1]), (x[:, 2], x[:, 1], t[:, 2]), (x[:, 0], x[:, 1], x[:, 2]))]; mo += [m[q]]*4
        q = c == 1
        if q.any():
            t, x = T[q], e[q]; r = x.argmax(1); i = np.arange(len(t)); A, B, C, M = t[i, r], t[i, (r+1) % 3], t[i, (r+2) % 3], x[i, r]; out += [np.stack([A, M, C], 1), np.stack([M, B, C], 1)]; mo += [m[q]]*2
        q = c == 2
        if q.any():
            t, x = T[q], e[q]; r = x.argmin(1); i = np.arange(len(t)); A, B, C = t[i, r], t[i, (r+1) % 3], t[i, (r+2) % 3]; M, N = x[i, (r+1) % 3], x[i, (r+2) % 3]
            out += [np.stack([A, B, M], 1), np.stack([A, M, N], 1), np.stack([N, M, C], 1)]; mo += [m[q]]*3
        T = np.concatenate(out); m = np.concatenate(mo)
    return V, T, m
def ext(shape, h0, h1, b=.004, mat=GUN, edge=EDGE, bs=1):
    """extrude with chamfers carrying the worn-edge material"""
    g = shape.g if isinstance(shape, Shape) else shape; gs = [q for q in (g.geoms if hasattr(g, 'geoms') else [g]) if q.geom_type == 'Polygon' and q.area > 1e-6]
    out = []
    for q in gs:
        r = min(b, .3*np.sqrt(q.area))
        try: V, F = P.extrude(q, h0, h1, r, bs=bs)
        except Exception: continue
        nq = len(F[1]); per = nq//(2*bs+1); m = np.concatenate([np.full(len(F[0]), mat), np.full(nq, mat)])
        # wall strips are appended loop by loop: each loop has (2bs+1) strips
        c = len(F[0]); po = shapely.geometry.polygon.orient(q.simplify(1e-5), 1.0)
        for ring in [po.exterior, *po.interiors]:
            k = len(ring.coords)-1
            for s in range(2*bs+1):
                if s != bs: m[c:c+k] = edge
                c += k
        out.append((V, F, m))
    if not out: return np.zeros((0, 3)), [np.zeros((0, 3), int)], np.zeros(0, int)
    return jn(*out)
def jn(*ps):
    """join parts with per-face materials"""
    Vs = []; T = []; Q = []; mt = []; mq = []; b = 0
    for V, F, m in ps:
        if len(V) == 0: continue
        m = np.full(sum(len(f) for f in F), m) if np.ndim(m) == 0 else np.asarray(m); c = 0
        for f in F:
            k = m[c:c+len(f)]; c += len(f)
            if f.shape[1] == 3: T.append(f+b); mt.append(k)
            else: Q.append(f+b); mq.append(k)
        Vs.append(V); b += len(V)
    F = ([np.concatenate(T)] if T else [])+([np.concatenate(Q)] if Q else [])
    return np.concatenate(Vs), F, np.concatenate(mt+mq)
def mv(p, R=None, t=(0, 0, 0), s=1.0): return P.xf(p[0], R, t, s), p[1], p[2]
def flip(p, ax):      # mirror along an axis, keeping winding
    V = p[0].copy(); V[:, ax] *= -1; return V, [f[:, ::-1] for f in p[1]], p[2]
def lat(prof, n=40, axis='z', mat=STEEL, mats=None):
    V, F = P.lathe(prof, n, axis); k = len(prof)-1
    m = np.full(len(F[0]), mat) if mats is None else np.tile(np.asarray(mats), n); return V, F, m
def zc(pts, r=.0):    # profile helper: (z, r) list from bottom to top -> outward lathe profile, closed at the axis
    p = [(1e-4, pts[0][0])]+[(q[1], q[0]) for q in pts]+[(1e-4, pts[-1][0])]; return p
def cyl(z0, z1, r, ch=.004, n=36, mat=STEEL, edge=EDGE):
    V, F = P.lathe([(1e-4, z0), (r-ch, z0), (r, z0+ch), (r, z1-ch), (r-ch, z1), (1e-4, z1)], n, 'z'); return V, F, np.tile([mat, edge, mat, edge, mat], n)
def tubes(path, r, n=10, mat=RUBBER, closed=False): V, F = P.tube(path, r, n, closed); return V, F, np.full(sum(len(f) for f in F), mat)
def bolt(r=.012, h=.008, mat=STEEL, socket=True):
    a = np.arange(6)*np.pi/3
    p = [cyl(0, h*.35, r*1.35, .001, 20, mat, EDGE)]
    p.append(mv(ext(S(np.stack([np.cos(a)*r, np.sin(a)*r], 1)), 0, h, r*.16, mat, EDGE), None, (0, 0, h*.35))); return jn(*p)
def capbolt(r=.010, h=.010):
    k = circle(0, 0, r).g.difference(sg.Polygon(np.stack([np.cos(np.arange(6)*np.pi/3)*r*.55, np.sin(np.arange(6)*np.pi/3)*r*.55], 1))); k = k.simplify(r*.02)
    return jn(ext(Shape(k), 0, h, r*.14, DARK, EDGE), cyl(0, h*.45, r*.6, .0005, 6, DARK, DARK))
BOLT = {}
def B(r=.010, kind=0):
    if (r, kind) not in BOLT: BOLT[(r, kind)] = bolt(r, r*.7) if kind == 0 else capbolt(r, r*.9)
    return BOLT[(r, kind)]
def ringbolts(R, n, z, r=.010, kind=1, ph=0.0): return [mv(B(r, kind), P.rot('z', a), (R*np.cos(a), R*np.sin(a), z)) for a in ph+np.arange(n)*2*np.pi/n]

# ---------------------------------------------------------------- plates
def jag(g, rng, k=None):
    """split a polygon by a mechanical (jogged) line"""
    x0, y0, x1, y1 = g.bounds; w, h = x1-x0, y1-y0; c = (x0+x1)/2, (y0+y1)/2
    if (h > w) == (rng.random() < .85):          # cut across the long side
        y = y0+h*rng.uniform(.32, .68); sl = rng.choice([0, .3, -.3, .6, -.6])*w*.5; j = rng.choice([0, 0, .10, -.10, .16])*h
        xs = x0+w*rng.uniform(.3, .7); L = [(x0-1, y-sl), (x0, y-sl), (xs-abs(j)*.5, y), (xs+abs(j)*.5, y+j), (x1, y+j+sl), (x1+1, y+j+sl)]
    else:
        x = x0+w*rng.uniform(.34, .66); j = rng.choice([0, .12, -.12, .2])*w; ys = y0+h*rng.uniform(.25, .75); L = [(x, y0-1), (x, y0), (x, ys-abs(j)*.5), (x+j, ys+abs(j)*.5), (x+j, y1), (x+j, y1+1)]
    r = shapely.ops.split(g, sg.LineString(L)); return [q for q in r.geoms if q.area > 0]
import shapely.ops
def chamfer_poly(g, c, rng=None):
    """cut corners of a polygon by c (random subset)"""
    p = np.array(g.exterior.coords)[:-1]; out = []
    for i in range(len(p)):
        a, b, d = p[i-1], p[i], p[(i+1) % len(p)]; u = a-b; v = d-b; lu, lv = np.linalg.norm(u), np.linalg.norm(v); k = c*(1 if rng is None else rng.choice([.35, 1, 1.8]))
        if min(lu, lv) < 2.2*k: k = min(lu, lv)*.4
        cs = abs((u@v)/(lu*lv+1e-12))
        if cs > .97: out.append(b); continue
        out += [b+u/lu*k, b+v/lv*k]
    q = sg.Polygon(out); return q if q.is_valid else q.buffer(0)
def plate(outline, t=.02, seed=0, levels=2, gap=.0035, mat=GUN, amin=.0012, det=1.0, mats=None, b=.0035):
    """layered armour plate: base + split raised panels, vents, bolts, ports"""
    rng = np.random.default_rng(seed); g = outline.g if isinstance(outline, Shape) else outline
    ps = [ext(g, 0, t*.55, b, DARK if mat != PAINT else DARK, EDGE)]
    fr = [g.buffer(-gap*1.6, join_style='mitre')]; fr = [q for f in fr for q in (f.geoms if hasattr(f, 'geoms') else [f])]
    for _ in range(levels):
        nx = []
        for q in fr:
            if q.area > amin*4 and rng.random() < .9: nx += jag(q, rng)
            else: nx.append(q)
        fr = nx
    pal = mats or [mat, mat, mat, STEEL, DARK]
    for q in fr:
        q = q.buffer(-gap/2, join_style='mitre')
        for r in (q.geoms if hasattr(q, 'geoms') else [q]):
            if r.is_empty or r.area < amin*.25 or r.geom_type != 'Polygon': continue
            r = chamfer_poly(r.simplify(.001), .010, rng)
            if r.is_empty or r.geom_type != 'Polygon' or r.area < 1e-5: continue
            h = t*rng.uniform(.62, 1.0); mm = pal[rng.integers(len(pal))]; k = rng.random(); x0, y0, x1, y1 = r.bounds; w, hh = x1-x0, y1-y0
            if k < .20*det and min(w, hh) > .035:                      # louvred panel
                sl = []; n = int(max(w, hh)/.014); inn = r.buffer(-.008)
                for i in range(1, n):
                    c = (y0+hh*i/n) if hh > w else (x0+w*i/n); s_ = sg.box(x0-1, c-.0028, x1+1, c+.0028) if hh > w else sg.box(c-.0028, y0-1, c+.0028, y1+1); sl.append(s_)
                rr = r.difference(shapely.unary_union(sl).intersection(inn)) if sl else r
                ps.append(ext(rr, t*.35, h, min(b, .0012), mm, EDGE))
            elif k < .34*det and min(w, hh) > .05:                     # recessed window with a boss
                inn = r.buffer(-min(w, hh)*.22, join_style='mitre'); ps.append(ext(r.difference(inn), t*.3, h, b*.8, mm, EDGE))
                if not inn.is_empty and inn.geom_type == 'Polygon':
                    c = inn.representative_point(); rr = min(w, hh)*.14; ps.append(mv(cyl(t*.4, h*.95, rr, .002, 24, STEEL if rng.random() < .7 else BRASS), None, (c.x, c.y, 0)))
            else: ps.append(ext(r, t*.3, h, b*.8, mm, EDGE))
            if rng.random() < .75*det and min(w, hh) > .028:           # bolts near corners
                inn = r.buffer(-.0115)
                if not inn.is_empty and inn.geom_type == 'Polygon':
                    cc = np.array(inn.simplify(.012).exterior.coords)[:-1]; rng.shuffle(cc)
                    for c in cc[:rng.integers(1, 5)]: ps.append(mv(B(.0052, 1), None, (c[0], c[1], h)))
    return jn(*ps)
def warp(p, fn, L=.03):
    """refine then map (u,v,h)->xyz"""
    T, m = trim(p[1], p[2]); V, T, m = refine(p[0], T, m, L); return fn(V), [T], m
def fold(V, axis, s0, ang, r=.012):
    """bend the +axis side of a sheet at s0 by ang (radians, positive = toward -h). coordinates (u,v,h)"""
    V = V.copy(); s = V[:, axis]-s0; h = V[:, 2]; a = abs(ang); sg_ = np.sign(ang)
    if a < 1e-6: return V
    th = np.clip(s/(r), 0, a); H = -sg_*h if False else h*sg_
    # neutral axis at h=0, centre of curvature at distance r on the -h*sign side
    rr = r+H; x = np.where(s <= 0, s, np.sin(th)*rr+np.maximum(s-r*a, 0)*np.cos(a)); y = np.where(s <= 0, H, np.cos(th)*rr-r-np.maximum(s-r*a, 0)*np.sin(a))
    V[:, axis] = s0+x; V[:, 2] = y*sg_; return V
def curl(V, axis, R):
    """wrap a sheet round a cylinder of radius R (outward normal +h)"""
    V = V.copy(); a = V[:, axis]/R; r = R+V[:, 2]; V[:, axis] = np.sin(a)*r; V[:, 2] = np.cos(a)*r-R; return V

# ---------------------------------------------------------------- hydraulics, joints, rotating things
def barrel(L, r, seed=0, mat=GUN):
    """cylinder body from z=0 (clevis end) to z=-L (rod gland)"""
    rng = np.random.default_rng(seed)
    V, F = P.lathe([(r*.55, 0), (r*1.12, 0), (r*1.18, -r*.12), (r*1.18, -r*.55), (r*1.10, -r*.65), (r, -r*.70), (r, -L*.46), (r*1.05, -L*.465), (r*1.05, -L*.50), (r, -L*.505), (r, -L+r*1.1), (r*1.14, -L+r*1.0), (r*1.2, -L+r*.9), (r*1.2, -L+r*.25), (r*1.08, -L+r*.05), (r*.86, -L), (r*.62, -L), (r*.62, -L+.03)][::-1], 40, 'z')
    k = np.array([GUN, EDGE, mat, mat, EDGE, EDGE, mat, EDGE, STEEL, EDGE, mat, EDGE, EDGE, STEEL, EDGE, EDGE, DARK])[::-1]; ps = [(V, F, np.tile(k, 40))]
    ps += ringbolts(r*.96, 8, 0, r*.10)
    # clevis lug
    lug = Shape(sg.Point(0, r*.95).buffer(r*.62).union(sg.box(-r*.62, -r*.05, r*.62, r*.95)).difference(sg.Point(0, r*.95).buffer(r*.30)))
    for y in (-r*.42, r*.16): q = ext(lug, y, y+r*.26, r*.05, mat); ps.append((np.stack([q[0][:, 0], q[0][:, 2], q[0][:, 1]], 1), [f[:, ::-1] for f in q[1]], q[2]))
    # feed line along the barrel with banjo fittings
    a = rng.uniform(0, 2*np.pi); c, s = np.cos(a), np.sin(a); R1 = r*1.42
    path = spline([(c*r*1.05, s*r*1.05, -r*.4), (c*R1, s*R1, -r*.55), (c*R1, s*R1, -L*.3), (c*R1, s*R1, -L*.7), (c*R1, s*R1, -L+r*.8), (c*r*1.1, s*r*1.1, -L+r*.6)], 6, False) if False else np.array([(c*r*1.0, s*r*1.0, -r*.38), (c*R1*.96, s*R1*.96, -r*.42), (c*R1, s*R1, -r*.62), (c*R1, s*R1, -L*.5), (c*R1, s*R1, -L+r*.85), (c*R1*.96, s*R1*.96, -L+r*.65), (c*r*1.0, s*r*1.0, -L+r*.6)])
    ps.append(tubes(path, r*.13, 8, STEEL))
    for z in (-r*.38, -L+r*.6): q = cyl(0, r*.35, r*.22, r*.04, 6, BRASS); ps.append(mv(q, P.rot('z', a)@P.rot('y', np.pi/2), (c*r*1.02, s*r*1.02, z)))
    return jn(*ps)
def rod(L, r, clev=True):
    """piston rod from z=0 (inside the barrel) to z=-L (eye at the end)"""
    ps = [lat([(1e-4, -L+r*1.4), (r, -L+r*1.4), (r, 0), (1e-4, 0)], 28, 'z', CHROME)]
    ps.append(lat([(1e-4, -L+r*.6), (r*1.5, -L+r*.6), (r*1.6, -L+r*.8), (r*1.6, -L+r*2.0), (r*1.35, -L+r*2.2), (r, -L+r*2.3)], 24, 'z', STEEL))
    if clev:
        eye = Shape(sg.Point(0, 0).buffer(r*1.7).difference(sg.Point(0, 0).buffer(r*.8))); q = ext(eye, -r*.8, r*.8, r*.18, STEEL); ps.append((np.stack([q[0][:, 0], q[0][:, 2], q[0][:, 1]-L], 1), [f[:, ::-1] for f in q[1]], q[2]))
        pin = cyl(-r*1.9, r*1.9, r*.78, r*.12, 20, CHROME); ps.append(mv(pin, P.rot('x', np.pi/2), (0, 0, -L)))
    return jn(*ps)
def spring(L, R, w, turns, mat=STEEL):
    t = np.linspace(0, 1, int(turns*22)); z = -L*(t+0); a = t*turns*2*np.pi; return tubes(np.stack([np.cos(a)*R, np.sin(a)*R, z], 1), w, 8, mat)
def damper(L, r, seed=0):
    """coil-over: z=0 top, z=-L bottom"""
    return jn(spring(L*.62, r, r*.13, 8.5, BRASS if seed % 3 == 0 else STEEL), mv(cyl(-.06, 0, r*1.25, .006, 36, GUN), None, (0, 0, .02)), mv(cyl(-.03, 0, r*1.25, .006, 36, GUN), None, (0, 0, -L*.62)),
              cyl(-L*.70, .0, r*.62, .004, 28, DARK), cyl(-L, -L*.68, r*.34, .003, 24, CHROME), mv(rod(.10, r*.30), None, (0, 0, -L+.02)))
def gear(n, mod, w, hub=.3, spokes=0, mat=STEEL):
    """spur gear, axis Z, centred"""
    R = n*mod/2; pts = []
    for i in range(n):
        a = 2*np.pi*i/n; k = 2*np.pi/n
        for f, r in ((-.27, R-1.1*mod), (-.20, R-.2*mod), (-.11, R+.9*mod), (.11, R+.9*mod), (.20, R-.2*mod), (.27, R-1.1*mod)): pts.append((r*np.cos(a+f*k), r*np.sin(a+f*k)))
    g = sg.Polygon(pts).difference(sg.Point(0, 0).buffer(R*hub*.45))
    if spokes:
        for i in range(spokes):
            a = 2*np.pi*(i+.5)/spokes; h = sg.Point(np.cos(a)*R*.58, np.sin(a)*R*.58).buffer(R*min(.24, 1.1/spokes)); g = g.difference(h)
    return jn(ext(g, -w/2, w/2, mod*.16, mat), mv(cyl(-w*.75, w*.75, R*hub, .003, 32, GUN), None), *[mv(q, P.rot('x', 0 if s > 0 else np.pi), (0, 0, 0)) for s in (1,) for q in ringbolts(R*hub*.72, 6, w*.75, max(.004, R*.035))])
def drum(R, w, seed=0, teeth=0, mat=GUN):
    """joint hub, axis Z, centred: stepped bearing housing with bolt circles on both faces"""
    rng = np.random.default_rng(seed); h = w/2
    f = [(1e-4, h*.80), (R*.20, h*.80), (R*.22, h*.86), (R*.30, h*.86), (R*.32, h*.70), (R*.44, h*.70), (R*.46, h*.96), (R*.50, h), (R*.74, h), (R*.78, h*.95), (R*.80, h*.82), (R*.90, h*.82), (R*.94, h*.76), (R, h*.68), (R, h*.34), (R*.955, h*.32), (R*.955, h*.14), (R, h*.12)]
    km = [CHROME, EDGE, STEEL, EDGE, DARK, EDGE, EDGE, mat, EDGE, EDGE, STEEL, EDGE, mat, mat, EDGE, DARK, EDGE]
    pr = f+[(r, -z) for r, z in f[::-1]]; V, F = P.lathe(pr[::-1], 64, 'z'); ps = [(V, F, np.tile((km+[mat]+km[::-1])[::-1], 64))]
    n = int(rng.choice([8, 10, 12])); top = ringbolts(R*.62, n, h, R*.045); ps += top+[flip(q, 2) for q in top]
    if teeth: ps.append(gear(teeth, 2*R*1.06/teeth, w*.10, .5)); 
    return jn(*ps)
def motor(R, L, seed=0):
    """finned actuator can, axis Z from 0 to -L"""
    pr = [(1e-4, 0), (R*.35, 0), (R*.38, -.006), (R*.8, -.010), (R*.86, -.02), (R*.86, -.05)]; z = -.055; n = max(3, int((L-.12)/.022))
    for i in range(n): pr += [(R, z), (R, z-.009), (R*.88, z-.010), (R*.88, z-.021)]; z -= .022
    pr += [(R*1.02, z), (R*1.04, z-.006), (R*1.04, -L+.006), (R*1.0, -L), (1e-4, -L)]; V, F = P.lathe(pr[::-1], 48, 'z')
    return jn((V, F, GUN), *ringbolts(R*.62, 6, -.004, R*.08), lat([(1e-4, .03), (R*.18, .03), (R*.2, .026), (R*.2, 0)][::-1], 24, 'z', CHROME))
def turbine(R, w, blades=17):
    """ducted fan, axis Z, face at z=0"""
    ps = [lat([(R*.93, -w), (R, -w), (R*1.08, -w*.9), (R*1.08, -.01), (R*1.03, .008), (R*.97, .008), (R*.93, -.01), (R*.93, -w)][::-1], 72, 'z', GUN)]
    rot_ = [lat([(1e-4, .02), (R*.10, .012), (R*.24, -.02), (R*.26, -w*.8)][::-1], 40, 'z', STEEL)]
    r = np.linspace(R*.22, R*.915, 9)
    for i in range(blades):
        a0 = 2*np.pi*i/blades; tw = np.linspace(.95, .42, 9); c = np.linspace(R*.13, R*.22, 9); sw = .35*((r/R)**2)
        A = [np.stack([r*np.cos(a0+sw+q*c*np.cos(tw)/r), r*np.sin(a0+sw+q*c*np.cos(tw)/r), -w*.35-q*c*np.sin(tw)+k], 1) for q, k in ((-1, 0), (0, .0035), (1, 0), (0, -.0015))]
        V, F = P.grid(np.stack(A, 1), False, True); rot_.append((V, F, STEEL))
    return jn(*ps), jn(*rot_)
def vertebra(w, h, d, seed=0):
    """spine segment, stacked along Z, centred"""
    a = S([(-w*.5, -h*.10), (-w*.42, h*.36), (-w*.18, h*.46), (w*.18, h*.46), (w*.42, h*.36), (w*.5, -h*.10), (w*.34, -h*.44), (-w*.34, -h*.44)]); q = ext(a, -d/2, d/2, .008, GUN)
    V = np.stack([q[0][:, 2], q[0][:, 0], q[0][:, 1]], 1); ps = [(V, q[1], q[2])]
    for s in (1, -1): ps.append(mv(cyl(-h*.40, h*.40, .032, .005, 24, STEEL), None, (d*.40, s*w*.27, 0))); ps.append(mv(B(.012, 1), P.rot('y', np.pi/2), (d/2, s*w*.10, 0)))
    ps.append(mv(cyl(-w*.56, w*.56, h*.16, .004, 24, CHROME), P.rot('x', np.pi/2), (-d*.15, 0, -h*.05))); return jn(*ps)
def hose(pts, r, seed=0, mat=RUBBER, ribs=False, n=9):
    """hose through control points with crimped end fittings"""
    path = spline(np.asarray(pts, float), 9, False) if len(pts) > 2 else np.asarray(pts, float); k = len(path); sc = None
    if ribs: 
        d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(path, axis=0), axis=1))]; s = np.arange(0, d[-1], r*.45); path = np.stack([np.interp(s, d, path[:, i]) for i in range(3)], 1); sc = 1+.16*(np.arange(len(s)) % 2)
    V, F = P.sweep(path, P.ring(r, n), scale=sc); ps = [(V, F, mat)]
    for a, b in ((path[0], path[min(2, len(path)-1)]), (path[-1], path[-min(3, len(path))])):
        d = b-a; L = np.linalg.norm(d); 
        if L < 1e-6: continue
        z = d/L; x = np.cross(z, [.3, .5, .8]); x /= np.linalg.norm(x); R = np.stack([x, np.cross(z, x), z], 1)
        ps.append(mv(lat([(1e-4, -.002), (r*1.25, -.002), (r*1.32, .004), (r*1.32, r*1.3), (r*1.12, r*1.4), (r*1.12, r*3.2), (r*1.0, r*3.3)], 6 if seed % 2 else 14, 'z', STEEL if seed % 3 else BRASS), R, a))
    return jn(*ps)
def truss(L, w, t, holes=5, seed=0, mat=GUN, ends=1.25):
    """dog-bone side plate in the XZ plane, thickness along Y, from z=0 to z=-L"""
    e = w*ends/2; g = shapely.unary_union([sg.Point(0, 0).buffer(e, quad_segs=10), sg.Point(0, -L).buffer(e*.9, quad_segs=10), sg.Polygon([(-w*.42, 0), (w*.42, 0), (w*.36, -L*.5), (w*.40, -L), (-w*.40, -L), (-w*.36, -L*.5)])]).buffer(-.012).buffer(.024).buffer(-.012)
    for i in range(holes):
        z = -L*(i+1)/(holes+1); h = L/(holes+1)*.36; hw = w*.20; q = sg.Polygon([(-hw, z-h), (hw, z-h*(.55 if i % 2 else 1)), (hw, z+h), (-hw, z+h*(1 if i % 2 else .55))]).buffer(-.006).buffer(.006); g = g.difference(q)
    g = g.difference(sg.Point(0, 0).buffer(e*.42)).difference(sg.Point(0, -L).buffer(e*.38)); q = ext(g.simplify(.0008), -t/2, t/2, .004, mat)
    ps = [q]; 
    for z in (0, -L):
        for a in np.arange(8)*np.pi/4: ps.append(mv(B(.008, 1), None, (np.cos(a)*e*.70, z+np.sin(a)*e*.70, t/2)))
    V, F, m = jn(*ps); return np.stack([V[:, 0], -V[:, 2], V[:, 1]], 1), F, m
def block(sx, sy, sz, seed=0, mat=GUN):
    """machined block: chamfered body with plated faces (+x, +y, -y, -x)"""
    rng = np.random.default_rng(seed); V, F = P.box(0, 0, 0, sx*.86, sy*.86, sz*.96, .008); ps = [(V, F, DARK)]
    for ax, sg_, w, h, d in ((0, 1, sy, sz, sx), (0, -1, sy, sz, sx), (1, 1, sx, sz, sy), (1, -1, sx, sz, sy)):
        q = plate(chamfer_poly(sg.box(-w*.46, -h*.48, w*.46, h*.48), min(w, h)*.10), min(d*.12, .028), int(rng.integers(1e6)), 1 if min(w, h) < .12 else 2, mat=mat); V = q[0]
        V = np.stack([V[:, 2]+d*.42, V[:, 0], V[:, 1]], 1); R = np.eye(3) if ax == 0 and sg_ > 0 else P.rot('z', {(0, -1): np.pi, (1, 1): np.pi/2, (1, -1): -np.pi/2}.get((ax, sg_), 0)); ps.append(mv((V, q[1], q[2]), R))
    return jn(*ps)
def finish(p, ang=30):
    V, F, m = p; V, F, N = P.split_normals(np.asarray(V, float), F, ang); return V, F, N, m
