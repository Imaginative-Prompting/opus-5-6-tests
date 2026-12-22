"""lights, grilles, aero, mirrors, louvres, interior, inner shell -> work/fit.npz"""
import numpy as np, sys
import prim as P, carshape as cs, mesher as ms, carparts as cp
from cut2d import S, Shape, spline, circle, rect, band
OUT = cp.OUT; META = cp.META
def put(name, parts, mats, grp, ang=34, mir=True):
    V, F, m = P.join(*parts)
    # keep materials through normal splitting (face order is preserved)
    V, F, N = P.split_normals(V, F, ang); cp.put(name, V, F, N, m, mats, grp, mir)
def hexmesh(shape, surf, off, cell=.021, wall=.0022, dep=.012, flip=1):
    """honeycomb in a (y,z) outline, laid at surf(y,z)+off along x"""
    b = shape.g.bounds; parts = []; s3 = np.sqrt(3); R = cell/2
    ys = np.arange(max(b[0], 0)-cell, b[2]+cell, 1.5*R*2/2*1.0); C = []
    for i, y in enumerate(np.arange(0, b[2]+cell, 1.5*R)):
        for z in np.arange(b[1]-cell, b[3]+cell, s3*R): C.append((y, z+(i % 2)*s3*R/2))
    C = np.array(C); C = C[shape.sd(C[:, 0], C[:, 1]) < cell*.40]
    a = np.arange(6)*np.pi/3; o = np.stack([np.cos(a), np.sin(a)], 1)
    ro, ri = R*1.0, R-wall
    k = len(C); pts = []
    for r, d in ((ro, 0), (ri, .0), (ri, dep), (ro, dep)): 
        yz = C[:, None]+o[None]*r; x = surf(yz[..., 0], yz[..., 1])+off-flip*d; pts.append(np.concatenate([x[..., None], yz], -1))
    V = np.stack(pts, 1).reshape(-1, 3)              # k,4,6,3
    I = (np.arange(k)*24)[:, None]; i = np.arange(6)[None]; j = (i+1) % 6; Q = []
    for a0, b0 in ((0, 1), (1, 2)): Q.append(np.stack([I+a0*6+i, I+a0*6+j, I+b0*6+j, I+b0*6+i], -1).reshape(-1, 4))
    Q = np.concatenate(Q); return V, [Q if flip > 0 else Q[:, ::-1]]

def headlight():
    # points along the lamp axis (top view), dropped under the glass
    ax = spline([(2.105,.520),(2.030,.625),(1.930,.735),(1.820,.822),(1.730,.868)], 10, False)
    def under(p, d): z = cs.drop_top(p[:, 0], p[:, 1]); q = np.column_stack([p, z]); n = cs.normals(cs.lower, q); return q-n*d, n
    parts = []
    drl = spline([(2.128,.492),(2.085,.590),(2.000,.700),(1.893,.788),(1.780,.848),(1.712,.872)], 14, False); q, n = under(drl, .016)
    V, F = P.tube(q, .0052, 10); put('drl', [(V, F, 0)], ['led'], 'headlight', 60)
    up = spline([(2.118,.482),(2.052,.522),(1.962,.608),(1.880,.708),(1.800,.795)], 12, False); q2, n2 = under(up, .024)
    V, F = P.tube(q2, .0030, 8); put('drl2', [(V, F, 0)], ['led'], 'headlight', 60)
    # three projector modules in stepped bezels
    bz = []; ln = []; chr_ = []
    for t, r in ((.20, .030), (.43, .031), (.66, .027)):
        i = int(t*(len(ax)-1)); c, nn = under(ax[i:i+1], .050); c = c[0]+np.array([.012, 0, .004])
        R = P.rot('y', -.10)
        V, F = P.lathe([(.0001, .020), (r*.45, .0175), (r*.75, .011), (r*.92, .002), (r*.95, -.004)][::-1], 40, 'x'); ln.append((P.xf(V, R, c), F, 0))
        V, F = P.lathe([(r*.96, -.004), (r*.99, .010), (r*1.10, .012), (r*1.16, .006), (r*1.18, -.06)][::-1], 40, 'x'); chr_.append((P.xf(V, R, c), F, 0))
        V, F = P.box(-.045, 0, 0, .07, r*3.0, r*2.6, .006); bz.append((P.xf(V, R, c), F, 0))
    for t in np.linspace(.08, .92, 15):                      # fine fins between modules
        i = int(t*(len(ax)-1)); c, nn = under(ax[i:i+1], .058); V, F = P.box(0, 0, 0, .05, .0022, .030); bz.append((P.xf(V, P.rot('z', -.55), c[0]), F, 0))
    put('hl_proj', ln, ['proj'], 'headlight', 60); put('hl_ring', chr_, ['chrome'], 'headlight', 40); put('hl_bezel', bz, ['gloss'], 'headlight')

def taillight():
    y = np.linspace(0, .905, 90); z = np.interp(y, [0, .78, .90, 1.0], [.731, .731, .7485, .760])
    q = np.column_stack([cs.drop_rear(y, z), y, z]); n = cs.normals(cs.lower, q)
    V, F = P.sweep(q-n*.020, [(-.006, -.0045), (-.006, .0045), (.006, .0045), (.006, -.0045)], up=(0, 0, 1)); put('tail_bar', [(V, F, 0)], ['red'], 'taillight', 40)
    seg = []
    for a in np.linspace(.50, .86, 13):                       # ladder of light blades at the outer ends
        zz = np.interp(a, [0, .78, .90, 1.0], [.731, .731, .7485, .760]); x = cs.drop_rear(np.array([a]), np.array([zz]))[0]
        V, F = P.box(x+.030, a, zz, .012, .0050, .046, .001); seg.append((V, F, 0))
    put('tail_seg', seg, ['red'], 'taillight')

def grilles():
    fx = lambda y, z: cs.drop_front(y, z); rx = lambda y, z: cs.drop_rear(y, z)
    V, F = hexmesh(cp.CI, fx, -.060, .030, .0028, .016); put('ci_mesh', [(V, F, 0)], ['black'], 'nose')
    fins = []
    for k, y in enumerate((.625, .70, .775)):                  # turning vanes in the corner intakes
        z = np.linspace(.18, .395, 8); x = fx(np.full(8, y+.0), z)-.030
        P0 = np.stack([np.column_stack([x-d, y+.16*d+(z-.18)*.18, z]) for d in (0, .010, .09)], 1)
        V, F = P.grid(np.concatenate([P0+[0, .003, 0], P0[:, ::-1]-[0, .003, 0]], 1), False, True); fins.append((V, F, 0))
    put('si_fins', fins, ['gloss'], 'nose')
    # horizontal blade across the centre intake
    y = np.linspace(0, .50, 40); x = fx(y, np.full(40, .285)); V, F = P.sweep(np.column_stack([x-.022, y, np.full(40, .285)+.0*y]), [(-.012, -.028), (-.009, .024), (.0, .030), (.009, .024), (.012, -.028)], up=(0, 0, 1)); put('ci_blade', [(V, F, 0)], ['gloss'], 'nose', 50)
    V, F = hexmesh(cp.RP, rx, .050, .030, .0028, .016, -1); put('rp_mesh', [(V, F, 0)], ['black'], 'tail')

def aero():
    # splitter: blade following the chin
    y = np.concatenate([np.linspace(0, .70, 44), np.linspace(.715, .905, 22)]); x = cs.drop_front(y, np.full(len(y), .125))
    p = np.column_stack([x, y, np.full(len(y), .098)]); t = np.gradient(p, axis=0); t /= np.linalg.norm(t, axis=1, keepdims=True); o = np.column_stack([t[:, 1], -t[:, 0], 0*t[:, 0]])
    w = .050+.012*np.exp(-((y-.62)/.16)**2); rise = .020*cs.sstep(.70, .92, y)
    sec = [(-.16, -.0045), (0, -.0055), (.65, -.0050), (.93, -.0030), (1.0, .0), (.93, .0032), (.65, .0045), (0, .0055), (-.16, .0055)]
    G = np.stack([p+o*(np.where(u < 0, -.16, u*w)[:, None])+[0, 0, 1]*np.column_stack([h+rise]*3)*[0, 0, 1] for u, h in [(np.full(len(y), a), b) for a, b in sec]], 1)
    V, F = P.grid(G, False, True); put('splitter', [(V, [F[0][:, ::-1]], 0)], ['carbon'], 'nose', 50)
    # splitter stays
    st = []
    for yy in (.28,):
        xx = cs.drop_front(np.array([yy]), np.array([.17]))[0]; V, F = P.tube([(xx+.030, yy, .102), (xx-.02, yy, .185)], .0032, 8); st.append((V, F, 0))
    put('stays', st, ['steel'], 'nose', 60)
    # side blade
    X = np.linspace(.985, -.945, 90); yy = cs.drop_side(X, np.full(90, .115)); up = .012*cs.sstep(-.70, -.94, X)
    p = np.column_stack([X, yy, np.full(90, .088)+up]); w = .055+.030*cs.sstep(.9, -.9, X)
    G = np.stack([p+np.column_stack([0*X, np.where(a < 0, -.12, a*w), np.full(90, b)]) for a, b in sec], 1); V, F = P.grid(G, False, True)
    parts = [(V, F, 0)]
    fin = S(spline([(-.70,.094),(-.80,.160),(-.915,.235),(-.950,.232),(-.945,.094)], 8, False)); V, F = P.extrude(fin, -.004, .004, .0015); V = np.stack([V[:, 0], V[:, 2]+cs.drop_side(-.8, .12)+.072, V[:, 1]], 1); parts.append((V, [a[:, ::-1] for a in F], 0))
    put('blade', parts, ['carbon'], 'skirt', 50)
    # diffuser strakes
    d = []
    for yy, zt in ((.0, .335), (.21, .335), (.42, .330), (.60, .290)):
        f = S(spline([(-1.70,.110),(-1.95,.150),(-2.17,zt-.02),(-2.185,zt-.06),(-2.14,.150),(-2.06,.090),(-1.75,.084)], 6)); V, F = P.extrude(f, -.0045, .0045, .0015)
        V = np.stack([V[:, 0], V[:, 2]+yy, V[:, 1]], 1); d.append((V, [a[:, ::-1] for a in F], 0))
    put('strakes', d, ['carbon'], 'diffuser')
    # twin central exhausts
    ex = []
    for r0, x0 in ((.052, -2.215),):
        c = np.array([x0, .155, .560])
        V, F = P.lathe([(r0-.010, .16), (r0-.0045, .02), (r0-.0045, -.004), (r0-.002, -.007), (r0+.001, -.004), (r0+.001, .10), (r0+.006, .16)][::1], 72, 'x'); ex.append((V+c, [a[:, ::-1] for a in F], 0))
        V, F = P.lathe([(r0+.004, .030), (r0+.004, .012), (r0+.014, .010), (r0+.016, .016), (r0+.016, .040)], 72, 'x'); ex.append((V+c, F, 1))
    put('exhaust', ex, ['heat', 'gloss'], 'tail', 40)

def mirrors():
    """slim aero pod, close to the glass, on a flat blade"""
    c = np.array([.565, .985, .880]); AX = .085
    def loc(x, y, z): Y = (y-c[1])/.112; X = x-c[0]+.030*Y; Z = z-c[2]-.012*Y; return X, Y, Z
    def f(x, y, z):
        X, Y, Z = loc(x, y, z); hz = .047*(1-.20*Y); xf = np.where(X > -.045, (X+.045)/(.128*(1-.14*Y)), 0); up = np.where(Z > 0, 1.0, 1.12)
        q = (np.abs(xf)**2.1+np.abs(Y)**3.2+np.abs(Z*up/hz)**2.5); body = (q**(1/2.3)-1)*.047; body = cs.smax(body, -.050-X, .009)
        a = np.array([.600, .800, .796]); b = np.array([.560, .935, .846]); ab = b-a; t = np.clip(((x-a[0])*ab[0]+(y-a[1])*ab[1]+(z-a[2])*ab[2])/(ab@ab), 0, 1)
        dx = x-a[0]-t*ab[0]; dy = y-a[1]-t*ab[1]; dz = z-a[2]-t*ab[2]; st = np.sqrt((dx/4.2)**2+dy**2+dz**2)-.0085; return cs.smin(body, st, .022)
    v, t = ms.extract(f, (.42, .76, .76), (.76, 1.14, .96), .004); n = cs.normals(f, v); X, Y, Z = loc(*v[t].mean(1).T); y_ = v[t][:, :, 1].mean(1); m = np.where((Z > -.004) & (y_ > .885), 1, 0)
    cp.put('mirror', v, t, n, m, ['gloss', 'paint'], 'mirror')
    def g(x, y, z): X, Y, Z = loc(x, y, z); return ((np.abs(Y)**3.2+np.abs(Z/(.047*(1-.20*Y)))**2.5)**(1/2.3)-.80)*.05
    yy, zz = np.meshgrid(np.linspace(-.12, .12, 70), np.linspace(-.06, .06, 40), indexing='ij'); Yn = yy/.112; V, F = P.grid(np.stack([c[0]-.030*Yn-.0525, yy+c[1], zz+c[2]+.012*Yn], -1))
    T = np.concatenate([F[0][:, [0, 1, 2]], F[0][:, [0, 2, 3]]])[:, ::-1]; V, T, _ = ms.clip(V, T, g(*V.T)); cp.put('mirrorglass', V, T, np.tile([-1., 0, 0], (len(V), 1)), None, ['chrome'], 'mirror')

def louvres():
    s = []
    for k, x in enumerate(np.linspace(-.76, -1.66, 8)):
        hw = np.interp(-x, [.70, 1.0, 1.45, 1.72, 1.8], [.425, .405, .350, .285, .15]); y = np.linspace(-.0003, hw, 24)
        A = np.column_stack([np.full(24, x), y, cs.drop_top(np.full(24, x), y, cs.green)-.004]); B = np.column_stack([np.full(24, x-.105), y, cs.drop_top(np.full(24, x-.105), y, cs.green)-.036])
        n = np.array([.25, 0, 1.])*.0035; G = np.stack([A+n, B+n, B-n, A-n], 1); V, F = P.grid(G, False, True); s.append((V, F, 0))
    put('louvres', s, ['gloss'], 'rearcab')

def interior():
    def cap(x, y, z, a, b, r):
        a, b = np.array(a), np.array(b); ab = b-a; t = np.clip(((x-a[0])*ab[0]+(y-a[1])*ab[1]+(z-a[2])*ab[2])/(ab@ab), 0, 1); return np.sqrt((x-a[0]-t*ab[0])**2+(y-a[1]-t*ab[1])**2+(z-a[2]-t*ab[2])**2)-r
    def bx(x, y, z, c, h, r): q = [np.abs(x-c[0])-h[0]+r, np.abs(y-c[1])-h[1]+r, np.abs(z-c[2])-h[2]+r]; return np.sqrt(sum(np.maximum(k, 0)**2 for k in q))+np.minimum(np.maximum.reduce(q), 0)-r
    def seat(x, y, z):
        Y = y-.36; u = (x+.33)*.0; lean = .42*(z-.30); X = x+.30+lean
        back = bx(X, Y, z, (0, 0, .60), (.055, .225-.0*z, .33), .05); wing = np.minimum(bx(X-.06, np.abs(Y)-.205, z, (0, 0, .56), (.09, .035, .20), .03), 9)
        base = bx(x, Y, z-.10*(x-.05), (.0, 0, .235), (.27, .235, .07), .05); bol = bx(x, np.abs(Y)-.215, z-.10*x, (.0, 0, .29), (.24, .035, .06), .03)
        head = bx(X, Y, z, (.0, 0, .93), (.045, .13, .085), .04)
        return cs.smin(cs.smin(cs.smin(back, wing, .05), cs.smin(base, bol, .05), .06), head, .06)
    v, t = ms.extract(seat, (-.75, .05, .12), (.40, .68, 1.04), .012); cp.put('seat', v, t, cs.normals(seat, v), None, ['alcantara'], 'interior')
    def dash(x, y, z):
        d = bx(x, y, z, (.70, 0, .70+0), (.20, .70, .085), .06); d = cs.smin(d, bx(x, y-.36, z, (.55, 0, .77), (.10, .19, .035), .03), .05); return cs.smin(d, bx(x, y, z, (.15, 0, .38), (.55, .10, .12), .04), .08)
    v, t = ms.extract(dash, (-.45, -.75, .20), (.95, .75, .86), .016); cp.put('dash', v, t, cs.normals(dash, v), None, ['leather'], 'interior', False)
    a = np.linspace(0, 2*np.pi, 60, endpoint=False); C = np.array([.36, .36, .70]); R = P.rot('y', -.42)
    ring = np.column_stack([0*a, np.cos(a)*.175*np.where(np.sin(a) < -.6, 1, 1), np.maximum(np.sin(a)*.175, -.135)]); w = [(*P.tube(P.xf(ring, R, C), .015, 10, True, up=(1, 0, 0)), 0)]
    for q in (0, np.pi, -np.pi/2): V, F = P.box(0, .085, 0, .012, .15, .034, .004); w.append((P.xf(V@P.rot('x', q).T, R, C), F, 1))
    V, F = P.box(0, 0, 0, .035, .10, .09, .015); w.append((P.xf(V, R, C), F, 1)); V, F = P.tube([C, C+[.25, 0, -.09]], .025, 12); w.append((V, F, 1))
    put('steering', w, ['alcantara', 'gloss'], 'interior', 40, False)

def shell():
    """dark structure under the skin so gaps, vents and arches never show daylight"""
    off = .034
    f = lambda x, y, z: cs.lower(x, y, z)+off
    v, t = ms.extract(f, (-2.42, -.02, .05), (2.42, 1.10, 1.02), .022); v, t, _ = ms.clip(v, t, -v[:, 1]-.0003)
    for sh in (circle(cs.FAX, cs.FR+.008, cs.FARCH+.012), circle(cs.RAX, cs.RR+.01, cs.RARCH+.012)): v, t = ms.cut(v, t, [('fn', lambda q, sh=sh: np.maximum(sh.sd(q[:, 0], q[:, 2]), .50-q[:, 1]), -1, 0)])
    cab = lambda q: np.maximum.reduce([np.abs(q[:, 0]-.10)-.80, np.abs(q[:, 1])-.70, .60-q[:, 2]]); v, t = ms.cut(v, t, [('fn', cab, -1, 0)])
    for sh, pr, dp in ((cp.CI, 'front', 1), (cp.SI, 'front', 1), (cp.RP, 'front', -1), (cp.DTUN, 'front', -1)): v, t = ms.cut(v, t, [('fn', lambda q, sh=sh, dp=dp: np.maximum(sh.sd(q[:, 1], q[:, 2]), 1.5-dp*q[:, 0]), -1, 0)])
    v, t = ms.cut(v, t, [('fn', lambda q: np.maximum(cp.HL.grow(.02).sd(q[:, 0], q[:, 1]), .3-q[:, 2]), -1, 0), ('fn', lambda q: np.maximum(cp.INTAKE.grow(.01).sd(q[:, 0], q[:, 2]), .3-q[:, 1]), -1, 0), ('fn', lambda q: np.maximum(cp.VENT.grow(.01).sd(q[:, 0], q[:, 1]), .3-q[:, 2]), -1, 0), ('fn', lambda q: np.maximum(cp.TL.grow(.01).sd(q[:, 1], q[:, 2]), 1.5+q[:, 0]), -1, 0)])
    cp.put('shell', v, t, cs.normals(f, v), None, ['black'], 'shell')
    w = []
    for ax, r, ra in ((cs.FAX, cs.FR+.008, cs.FARCH), (cs.RAX, cs.RR+.010, cs.RARCH)):      # wheel-arch liners
        a = np.linspace(-.72, np.pi+.72, 80); V, F = P.grid(np.stack([np.column_stack([ax+np.cos(a)*q, np.full(80, y), r+np.sin(a)*q]) for q, y in ((.02, .52), (ra*.96, .52), (ra+.010, .56), (ra+.012, .90))], 1)); w.append((V, F, 0))
    V, F = P.box(-.05, .40, .115, 3.4, .80, .02); w.append((V, F, 0))
    put('liners', w, ['black'], 'shell', 50)
    cab = [(*P.box(-.62, .36, .55, .05, .74, .62, .01), 0)]; put('bulkhead', cab, ['alcantara'], 'interior')

if __name__ == '__main__':
    for f in (headlight, taillight, grilles, aero, mirrors, louvres, interior, shell): f()
    cp.save('work/fit.npz'); print('fittings', len(OUT))
