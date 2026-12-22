"""wheels, tyres, brakes -> work/wheels.npz. Local frame: axle = +Y pointing OUTWARD, centre at origin."""
import numpy as np, json, sys
import prim as P
from cut2d import S, Shape, spline, circle, band
import shapely.affinity as aff
OUT = {}; META = {}
def put(name, V, F, m=None, mats=('rubber',), grp=None, ang=32, N=None):
    if N is None:
        nf = sum(len(a) for a in F); m = np.zeros(nf) if m is None else m
        V, F, N = P.split_normals(V, F, ang)
    OUT[name] = (V, F, N, np.zeros(sum(len(a) for a in F)) if m is None else m); META[name] = dict(mats=list(mats), grp=grp or name, mir=False)

def tyre(R, Ri, w, nseg=576):
    """moulded tyre with directional tread. R outer radius, Ri bead radius, w section width"""
    h = w/2
    # half profile (radius, y) bead -> sidewall -> shoulder -> crown
    ctrl = [(Ri-.004, .80), (Ri+.004, .885), (Ri+.018, .945), (Ri+(R-Ri)*.45, 1.0), (Ri+(R-Ri)*.72, .985), (R-.012, .935), (R-.0045, .875)]
    side = spline(ctrl, 7, False)
    side = np.column_stack([side[:, 0], side[:, 1]*h])
    y = np.linspace(.86*h, -.86*h, 75); crown = np.column_stack([R-.0045*(np.abs(y)/(.86*h))**2.4, y])
    prof = np.concatenate([side[:-1], crown, side[::-1][1:]*[1, -1]])
    m = len(prof); A = np.arange(nseg)*2*np.pi/nseg
    rr = np.repeat(prof[None, :, 0], nseg, 0); yy = np.repeat(prof[None, :, 1], nseg, 0); aa = np.repeat(A[:, None], m, 1)
    u = yy/h; tread = np.clip((.93-np.abs(u))/.03, 0, 1)*(rr > R-.014)
    g = np.zeros_like(rr)
    for c, gw in ((-.42, .040), (-.14, .036), (.14, .036), (.42, .040)):               # circumferential grooves
        g = np.maximum(g, np.clip((gw-np.abs(u-c))/.010, 0, 1))
    np_ = 36                                                                             # directional sipes
    ph = aa*np_/(2*np.pi)+np.abs(u)*1.35
    s = np.abs(((ph) % 1)-.5); lat = np.clip((s-.455)/.012, 0, 1)*(np.abs(u) > .17)*(np.abs(u) < .90)
    ph2 = aa*np_/(2*np.pi)-np.abs(u)*1.9; s2 = np.abs((ph2 % 1)-.5); lat2 = np.clip((s2-.47)/.012, 0, 1)*(np.abs(u) < .13)
    g = np.maximum(g, np.maximum(lat, lat2*.8)); rr = rr-g*tread*.0062
    # sidewall: raised ribs + block lettering band suggestion
    sw = (np.abs(u) > .93) & (rr > Ri+.020) & (rr < R-.016); t = (rr-Ri)/(R-Ri)
    yy = yy+np.sign(yy)*sw*(.0010*(np.abs(t-.30) < .025)+.0008*(np.abs(t-.86) < .02))
    let = (np.abs(t-.58) < .085) & sw
    bl = ((aa*180/np.pi) % 120); word = (bl > 14) & (bl < 58); ch = (np.sin(aa*180) > -.55) & (np.sin(t*60) > -.7)
    yy = yy+np.sign(yy)*let*word*ch*.0009
    V = np.stack([np.cos(aa)*rr, yy, np.sin(aa)*rr], -1)
    V, F = P.grid(V, True, False); return V, [F[0][:, ::-1]]

def rim(Ro, w, off, ns=5):
    """forged Y-spoke rim. Ro lip radius, w width, off = how far the face sits outboard (y of lip)"""
    parts = []
    y1 = off; y0 = off-w
    barrel = [(Ro+.004, y1), (Ro+.0045, y1-.006), (Ro-.004, y1-.012), (Ro-.006, y1-.030), (Ro-.020, y1-.055), (Ro-.026, y1-.09), (Ro-.026, y0+.05), (Ro-.010, y0+.02), (Ro+.004, y0+.008), (Ro+.004, y0)]
    inn = [(Ro-.003, y0), (Ro-.010, y0+.008), (Ro-.018, y0+.022), (Ro-.034, y0+.05), (Ro-.034, y1-.092), (Ro-.028, y1-.058), (Ro-.0145, y1-.028), (Ro-.0115, y1-.008), (Ro-.0095, y1)]
    V, F = P.lathe((barrel+inn)[::-1], 180, 'y', True); parts.append((V, F, 0))
    # lip highlight ring
    V, F = P.lathe([(Ro-.0095, y1), (Ro-.0075, y1+.0022), (Ro+.0025, y1+.0022), (Ro+.004, y1)][::-1], 180, 'y'); parts.append((V, F, 1))
    # spokes : outline in rim plane, face height as function of radius (concave)
    rh = .052; Rs = Ro-.008
    def one():
        a = np.pi/ns*.52                                 # branch half angle at the lip
        def pol(r, t): return (r*np.cos(t), r*np.sin(t))
        rj = Ro*.50
        L = [pol(rh*.9, -.42), pol(rj*.72, -.130), pol(rj, -.135), pol(Rs, -a-.085), pol(Rs, -a+.062), pol(rj*1.24, -.030), pol(rj*1.16, 0),
             pol(rj*1.24, .030), pol(Rs, a-.062), pol(Rs, a+.085), pol(rj, .135), pol(rj*.72, .130), pol(rh*.9, .42)]
        return S(L, .0045)
    base = one()
    def height(r):
        t = np.clip((r-rh)/(Rs-rh), 0, 1)
        return y1-.004-.050*(1-t)**1.6-.010*np.exp(-((r-rh)/.03)**2)
    L = np.array(base.g.exterior.segmentize(.004).coords)[:-1]
    if not base.g.exterior.is_ccw: L = L[::-1]
    def inset(L, d):
        a = L-np.roll(L, 1, 0); c = np.roll(L, -1, 0)-L
        a /= np.linalg.norm(a, axis=1, keepdims=True)+1e-12; c /= np.linalg.norm(c, axis=1, keepdims=True)+1e-12
        m = np.stack([-a[:, 1]-c[:, 1], a[:, 0]+c[:, 0]], 1); return L+m*2/np.maximum((m*m).sum(1, keepdims=True), 1.)*d
    k = len(L); rings = [(inset(L, 0), -1), (inset(L, 0), -.0055), (inset(L, .0034), 0.0), (inset(L, .0050), .0)]
    # interior points for the concave face
    Q = Shape(__import__('shapely').Polygon(rings[-1][0]).buffer(0)); bb = Q.g.bounds
    X, Y = np.meshgrid(np.arange(bb[0], bb[2], .007), np.arange(bb[1], bb[3], .006)); q = np.stack([X.ravel(), Y.ravel()], 1); q = q[Q.sd(q[:, 0], q[:, 1]) < -.0035]
    pts = np.concatenate([rings[-1][0], q])
    from scipy.spatial import Delaunay
    T = Delaunay(pts).simplices; c = pts[T].mean(1); T = T[Q.sd(c[:, 0], c[:, 1]) < 0]
    e = pts[T]; ar = (e[:, 1, 0]-e[:, 0, 0])*(e[:, 2, 1]-e[:, 0, 1])-(e[:, 1, 1]-e[:, 0, 1])*(e[:, 2, 0]-e[:, 0, 0]); T[ar < 0] = T[ar < 0][:, ::-1]
    for w_ in range(ns):
        th = 2*np.pi/ns*w_+np.pi/2; Rz = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]])
        def lift(p2, dy):
            r = np.hypot(p2[:, 0], p2[:, 1]); y = height(r)+dy if dy > -.5 else height(r)-.034-.014*np.clip(1-r/Ro, 0, 1)
            p3 = p2@Rz.T; return np.stack([p3[:, 0], y, p3[:, 1]], 1)
        i = np.arange(k); j = (i+1) % k
        Vs = [lift(r_, d_) for r_, d_ in rings]
        parts.append((np.concatenate(Vs[:2]), [np.stack([i, i+k, j+k, j], 1)], 0))
        parts.append((np.concatenate(Vs[1:3]), [np.stack([i, i+k, j+k, j], 1)], 1))
        parts.append((np.concatenate([Vs[2], Vs[3]]), [np.stack([i, i+k, j+k, j], 1)], 0))
        parts.append((lift(pts, 0.0), [T[:, ::-1]], 0))
    # hub, centre lock
    V, F = P.lathe([(.001, -.002), (.046, -.002), (.056, -.010), (.060, -.030), (.060, -.075)][::-1], 96, 'y'); V[:, 1] += y1-.050; parts.append((V, F, 0))
    nut = [(np.cos(a)*r, np.sin(a)*r) for a, r in zip(np.arange(12)*np.pi/6+.1, [.031, .031]*6)]
    V, F = P.extrude(S(nut), 0, .020, .0025, 'z'); V = np.stack([V[:, 0], V[:, 2]+y1-.053, V[:, 1]], 1); F = [a[:, ::-1] for a in F]; parts.append((V, F, 2))
    V, F = P.lathe([(.0005, .0225), (.012, .0225), (.018, .020), (.018, .0)][::-1], 48, 'y'); V[:, 1] += y1-.053; parts.append((V, F, 1))
    return P.join(*parts)

def remesh_plate(sh, h):
    """2D shape -> fine triangulated two-sided plate, z=1 front, z=0 back, side walls"""
    import shapely
    g = sh.g; b = g.bounds
    ring = np.array(g.exterior.segmentize(h).coords)[:-1]
    if shapely.geometry.polygon.signed_area(g.exterior) < 0 if hasattr(shapely.geometry.polygon, 'signed_area') else not g.exterior.is_ccw: ring = ring[::-1]
    X, Y = np.meshgrid(np.arange(b[0], b[2], h), np.arange(b[1], b[3], h*.866)); X = X+(np.arange(X.shape[0]) % 2)[:, None]*h/2
    q = np.stack([X.ravel(), Y.ravel()], 1); q = q[sh.sd(q[:, 0], q[:, 1]) < -h*.55]
    # extra rows hugging the rim for a crisp crown
    ins = g.buffer(-.0035)
    ex = [np.array(r.segmentize(h).coords)[:-1] for r in ([ins.exterior] if hasattr(ins, 'exterior') else [i.exterior for i in ins.geoms])]
    pts = np.concatenate([ring]+ex+[q[sh.sd(q[:, 0], q[:, 1]) < -.0060]])
    from scipy.spatial import Delaunay
    T = Delaunay(pts).simplices; c = pts[T].mean(1); T = T[sh.sd(c[:, 0], c[:, 1]) < 0]
    a = pts[T]; ar = (a[:, 1, 0]-a[:, 0, 0])*(a[:, 2, 1]-a[:, 0, 1])-(a[:, 1, 1]-a[:, 0, 1])*(a[:, 2, 0]-a[:, 0, 0]); T[ar < 0] = T[ar < 0][:, ::-1]
    n = len(pts); k = len(ring); i = np.arange(k); j = (i+1) % k
    V = np.concatenate([np.column_stack([pts, np.ones(n)]), np.column_stack([pts, np.zeros(n)])])
    return V, [np.concatenate([T, T[:, ::-1]+n]), np.stack([i+n, j+n, j, i], 1)]

def brake(R, y):
    """ventilated drilled disc + 6-pot caliper"""
    t = .017
    holes = []
    for r, n, ph in ((R*.70, 24, 0), (R*.79, 24, .5), (R*.88, 24, 1.0)):
        holes += [circle(r*np.cos(a), r*np.sin(a), .0042).g for a in (np.arange(n)+ph/3)*2*np.pi/n]
    import shapely
    face = Shape(circle(0, 0, R).g.difference(circle(0, 0, R*.58).g).difference(shapely.unary_union(holes)))
    ms = []
    for s in (1, -1):
        V, F = P.extrude(face, 0, .0085, .0008); V = np.stack([V[:, 0], V[:, 2]+(y+.0035 if s > 0 else y-.012), V[:, 1]], 1); ms.append((V, [a[:, ::-1] for a in F], 0))
    vane = [P.xf(P.box(R*.78, y, 0, R*.40, .008, .004)[0], P.rot('y', a)) for a in np.arange(48)*2*np.pi/48]
    for v in vane: ms.append((v, P.box(0, 0, 0, 1, 1, 1)[1], 0))
    V, F = P.lathe([(R*.60, y+.004), (R*.57, y+.010), (R*.42, y+.030), (.05, y+.032), (.05, y-.01), (R*.60, y-.01)][::-1], 96, 'y'); ms.append((V, F, 1))
    disc = P.join(*ms)
    # caliper : arc block straddling the disc (rear-upper quadrant)
    a = np.linspace(-.62, .62, 34); ri, ro = R*.62, R*1.075
    pl = np.concatenate([np.stack([np.cos(a)*ro, np.sin(a)*ro], 1), np.stack([np.cos(a[::-1])*ri, np.sin(a[::-1])*ri], 1)])
    sh = S(pl, .012); cs_ = []
    V, F = P.extrude(sh, .013, .046, .006, bs=3); cs_.append((V, F, 0)); V, F = P.extrude(sh, -.050, -.016, .006, bs=3); cs_.append((V, F, 0))
    br = S(np.concatenate([np.stack([np.cos(a)*ro, np.sin(a)*ro], 1), np.stack([np.cos(a[::-1])*(R*1.015), np.sin(a[::-1])*(R*1.015)], 1)]))
    V, F = P.extrude(br, -.03, .03, .002); cs_.append((V, F, 0))
    for q in (-.38, 0, .38):
        V, F = P.lathe([(.0001, .0515), (.013, .0515), (.0165, .049), (.0165, .040)][::-1], 28, 'z')
        cs_.append((P.xf(V, None, (np.cos(q)*R*.84, np.sin(q)*R*.84, 0)), [f[:, ::-1] for f in F], 1))
    V, F, m = P.join(*cs_); V = np.stack([V[:, 0], V[:, 2]+y, V[:, 1]], 1); F = [f[:, ::-1] for f in F]
    return disc, (V, F, m)

def build():
    for ax, R, Ro, w, off in (('F', .340, .262, .255, .108), ('R', .362, .275, .325, .140)):
        V, F = tyre(R, Ro+.002, w); put('tyre'+ax, V, F, None, ('rubber',), ang=50)
        V, F, m = rim(Ro, w-.030, off); put('rim'+ax, V, F, m, ('rim', 'rimcut', 'steel'), ang=38)
        d, c = brake(.198 if ax == 'F' else .190, -.030 if ax == 'F' else -.030)
        put('disc'+ax, d[0], d[1], d[2], ('disc', 'black')); put('caliper'+ax, c[0], c[1], c[2], ('caliper', 'steel'), ang=40)
        print(ax, len(V))
def save(path):
    D = {}
    for k, (v, F, n, m) in OUT.items():
        D[k+'/v'] = v.astype(np.float32); D[k+'/n'] = n.astype(np.float32); D[k+'/m'] = np.asarray(m).astype(np.int8)
        D[k+'/t'] = np.concatenate([a for a in F if a.shape[1] == 3] or [np.zeros((0, 3), int)]).astype(np.int32)
        D[k+'/q'] = np.concatenate([a for a in F if a.shape[1] == 4] or [np.zeros((0, 4), int)]).astype(np.int32)
    np.savez(path, **D); json.dump(META, open(path.replace('.npz', '.json'), 'w'), indent=0)
if __name__ == '__main__':
    build(); save('work/wheels.npz')
