"""numpy mesh primitives: every function returns (V, [tris, quads]) ; flat/bevelled hard-surface parts are finished with split normals"""
import numpy as np
def join(*ms):
    """merge [(V, faces, mat)] -> V, [T,Q], m   (faces: list of arrays)"""
    Vs = []; T = []; Q = []; mt = []; mq = []; b = 0
    for it in ms:
        V, fs = it[0], it[1]; m = it[2] if len(it) > 2 else 0
        fs = fs if isinstance(fs, (list, tuple)) else [fs]
        for a in fs:
            a = np.asarray(a)
            if len(a) == 0: continue
            mm = m if not hasattr(m, '__len__') else None
            (T if a.shape[1] == 3 else Q).append(a+b)
            (mt if a.shape[1] == 3 else mq).append(np.full(len(a), mm))
        Vs.append(V); b += len(V)
    F = []
    if T: F.append(np.concatenate(T))
    if Q: F.append(np.concatenate(Q))
    return np.concatenate(Vs), F, np.concatenate(mt+mq) if (mt or mq) else np.zeros(0)
def xf(V, R=None, t=(0, 0, 0), s=1.0):
    V = np.asarray(V)*s
    if R is not None: V = V@np.asarray(R).T
    return V+np.asarray(t)
def rot(ax, a):
    c, s = np.cos(a), np.sin(a)
    return np.array({'x': [[1, 0, 0], [0, c, -s], [0, s, c]], 'y': [[c, 0, s], [0, 1, 0], [-s, 0, c]], 'z': [[c, -s, 0], [s, c, 0], [0, 0, 1]]}[ax])
def lathe(prof, n=64, axis='y', close=False, a0=0, a1=2*np.pi):
    """prof: (r, h) points, revolve about axis; orientation: outward for profile going +h at the outside"""
    P = np.asarray(prof, float); full = abs(a1-a0-2*np.pi) < 1e-6
    k = n if full else n+1
    A = a0+(a1-a0)*np.arange(k)/n
    r = P[:, 0][None]; h = P[:, 1][None]
    u = np.cos(A)[:, None]*r; w = np.sin(A)[:, None]*r; hh = np.repeat(h, k, 0)
    V = {'y': np.stack([u, hh, w], -1), 'z': np.stack([u, w, hh], -1), 'x': np.stack([hh, u, w], -1)}[axis].reshape(-1, 3)
    m = len(P); I = np.arange(n)[:, None]; J = np.arange(m if close else m-1)[None]
    i2 = (I+1) % k; j2 = (J+1) % m
    q = np.stack([I*m+J, i2*m+J, i2*m+j2, I*m+j2], -1).reshape(-1, 4)
    if axis == 'y': q = q[:, ::-1]
    return V, [q]
def grid(P, closeu=False, closev=False):
    """P (nu,nv,3) -> quads"""
    nu, nv = P.shape[:2]
    I = np.arange(nu if closeu else nu-1)[:, None]; J = np.arange(nv if closev else nv-1)[None]
    q = np.stack([I*nv+J, ((I+1) % nu)*nv+J, ((I+1) % nu)*nv+(J+1) % nv, I*nv+(J+1) % nv], -1).reshape(-1, 4)
    return P.reshape(-1, 3), [q]
def frames(path, closed=False, up=(0, 0, 1)):
    """parallel transport frames"""
    P = np.asarray(path, float); n = len(P)
    T = np.roll(P, -1, 0)-np.roll(P, 1, 0) if closed else np.gradient(P, axis=0)
    T /= np.linalg.norm(T, axis=1, keepdims=True)+1e-12
    u = np.array(up, float); u = u-T[0]*(u@T[0])
    if np.linalg.norm(u) < 1e-4: u = np.array([1., 0, 0]); u = u-T[0]*(u@T[0])
    U = [u/np.linalg.norm(u)]
    for i in range(1, n):
        v = U[-1]-T[i]*(U[-1]@T[i]); U.append(v/(np.linalg.norm(v)+1e-12))
    U = np.array(U); return T, U, np.cross(T, U)
def sweep(path, prof, closed=False, up=(0, 0, 1), scale=None, caps=True):
    """prof: (k,2) closed loop in (U,W)"""
    P = np.asarray(path, float); T, U, W = frames(P, closed, up); pr = np.asarray(prof, float)
    s = np.ones(len(P)) if scale is None else np.asarray(scale)
    G = P[:, None]+U[:, None]*(pr[None, :, :1]*s[:, None, None])+W[:, None]*(pr[None, :, 1:]*s[:, None, None])
    V, F = grid(G, closed, True)
    F = [F[0][:, ::-1]]
    if caps and not closed:
        k = len(pr); c0 = len(V); V = np.concatenate([V, P[:1], P[-1:]]); i = np.arange(k); b = (len(P)-1)*k
        F = [np.concatenate([np.stack([np.full(k, c0), (i+1) % k, i], 1), np.stack([np.full(k, c0+1), b+i, b+(i+1) % k], 1)]), F[0]]
        F[0] = F[0][:, ::-1] if False else F[0]
    return V, F
def ring(r, n=12, a0=0): a = a0+np.arange(n)*2*np.pi/n; return np.stack([np.cos(a)*r, np.sin(a)*r], 1)
def tube(path, r, n=10, closed=False, **k): return sweep(path, ring(r, n), closed, **k)
def box(cx, cy, cz, sx, sy, sz, b=0.0):
    """box with chamfered edges (b)"""
    if b <= 0:
        s = np.array([[x, y, z] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)])*[sx/2, sy/2, sz/2]+[cx, cy, cz]
        return s, [np.array([[0, 1, 3, 2], [4, 6, 7, 5], [0, 4, 5, 1], [2, 3, 7, 6], [0, 2, 6, 4], [1, 5, 7, 3]])]
    from scipy.spatial import ConvexHull
    pts = []
    for sg in np.array([[x, y, z] for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]):
        h = np.array([sx/2, sy/2, sz/2])
        for k in range(3):
            q = h-b; q[k] = h[k]; pts.append(sg*q)
    return hull(np.array(pts)+[cx, cy, cz])
def hull(P):
    from scipy.spatial import ConvexHull
    P = np.asarray(P, float); H = ConvexHull(P); t = H.simplices.copy(); c = P[H.vertices].mean(0)
    n = np.cross(P[t[:, 1]]-P[t[:, 0]], P[t[:, 2]]-P[t[:, 0]]); fl = (n*(P[t[:, 0]]-c)).sum(1) < 0
    t[fl] = t[fl][:, ::-1]; u, inv = np.unique(t, return_inverse=True)
    return P[u], [inv.reshape(-1, 3)]
def extrude(shape, h0, h1, b=0.0, axis='z', bs=1):
    """shapely polygon (with holes) extruded h0..h1 with chamfer/round b on both rims"""
    import shapely, shapely.geometry as sg
    g = shape.g if hasattr(shape, 'g') else shape
    polys = list(g.geoms) if hasattr(g, 'geoms') else [g]
    out = []
    for p in polys:
        if p.is_empty or p.area < 1e-9: continue
        p = shapely.geometry.polygon.orient(p.simplify(1e-5), 1.0)
        loops = [np.array(r.coords)[:-1] for r in [p.exterior, *p.interiors]]
        def inset(L, d):       # vertex offset along mitre, keeps vertex count
            a = L-np.roll(L, 1, 0); c = np.roll(L, -1, 0)-L
            a /= np.linalg.norm(a, axis=1, keepdims=True)+1e-12; c /= np.linalg.norm(c, axis=1, keepdims=True)+1e-12
            na = np.stack([-a[:, 1], a[:, 0]], 1); nc = np.stack([-c[:, 1], c[:, 0]], 1); m = na+nc
            k = 2/np.maximum((m*m).sum(1, keepdims=True), .5); return L+m*k*d
        lev = [(h0+b*(1-np.sin(t)), b*(1-np.cos(t))) for t in np.linspace(0, np.pi/2, bs+1)][::1]
        lev = [(h0+b*(1-np.cos(t)), b*(1-np.sin(t))) for t in np.linspace(0, np.pi/2, bs+1)]+[(h1-b*(1-np.cos(t)), b*(1-np.sin(t))) for t in np.linspace(np.pi/2, 0, bs+1)] if b > 0 else [(h0, 0), (h1, 0)]
        rows = []; base = 0; Vs = []; Q = []; idx = {}
        for li, L in enumerate(loops):
            k = len(L); st = []
            for (h, d) in lev:
                q = inset(L, d); Vs.append(np.column_stack([q, np.full(k, h)])); st.append(base); base += k
            i = np.arange(k); j = (i+1) % k
            for a, c in zip(st[:-1], st[1:]): Q.append(np.stack([a+i, a+j, c+j, c+i], 1))
            idx[li] = (st[0], st[-1], k)
        V = np.concatenate(Vs)
        # caps by constrained triangulation of the inset loops
        def cap(which):
            ls = [V[idx[li][which]:idx[li][which]+idx[li][2], :2] for li in range(len(loops))]
            ids = np.concatenate([idx[li][which]+np.arange(idx[li][2]) for li in range(len(loops))])
            P = np.concatenate(ls); t = tri_poly(ls); return ids[t]
        top = cap(1); bot = cap(0)[:, ::-1]
        out.append((V, [np.concatenate([top, bot]), np.concatenate(Q)]))
    V, F, _ = join(*out)
    if axis == 'x': V = V[:, [2, 0, 1]]
    if axis == 'y': V = V[:, [1, 2, 0]]
    return V, F
def tri_poly(loops):
    """ear clipping via shapely constrained delaunay"""
    import shapely
    P = np.concatenate(loops); poly = shapely.Polygon(loops[0], loops[1:])
    if not poly.is_valid: poly = poly.buffer(0)
    g = shapely.constrained_delaunay_triangles(poly)
    from scipy.spatial import cKDTree
    tr = cKDTree(P); T = []
    for q in g.geoms:
        c = np.array(q.exterior.coords)[:3]; _, i = tr.query(c)
        if len(set(i)) < 3: continue
        a = np.cross(P[i[1]]-P[i[0]], P[i[2]]-P[i[0]]) if False else (P[i[1]][0]-P[i[0]][0])*(P[i[2]][1]-P[i[0]][1])-(P[i[1]][1]-P[i[0]][1])*(P[i[2]][0]-P[i[0]][0])
        T.append(i if a > 0 else i[::-1])
    return np.array(T)
def split_normals(V, F, ang=32):
    """unweld at hard edges: returns new V, F, N (smooth inside angle). fast, vertex based"""
    F = [np.asarray(a) for a in F if len(a)]
    cn = []
    for a in F:
        p = V[a]; n = np.cross(p[:, 1]-p[:, 0], p[:, 2]-p[:, 0]) if a.shape[1] == 3 else np.cross(p[:, 2]-p[:, 0], p[:, 3]-p[:, 1])
        cn.append(n)
    # per-corner arrays
    vid = np.concatenate([a.ravel() for a in F]); fid = np.concatenate([np.repeat(np.arange(len(a)), a.shape[1])+o for a, o in zip(F, np.cumsum([0]+[len(a) for a in F])[:-1])])
    N = np.concatenate(cn); A = np.linalg.norm(N, axis=1, keepdims=True); U = N/np.maximum(A, 1e-14)
    o = np.argsort(vid, kind='stable'); vs = vid[o]; fs = fid[o]
    st = np.flatnonzero(np.r_[True, vs[1:] != vs[:-1]]); cnt = np.diff(np.r_[st, len(vs)]); mx = cnt.max()
    cos = np.cos(np.radians(ang)); acc = np.zeros((len(vs), 3)); pos = np.arange(len(vs))-np.repeat(st, cnt)
    S = np.repeat(st, cnt); C = np.repeat(cnt, cnt)
    for k in range(mx):
        ok = k < C; j = np.where(ok, S+np.minimum(k, C-1), 0)
        d = (U[fs]*U[fs[j]]).sum(1); w = ok & (d > cos)
        acc += np.where(w[:, None], N[fs[j]], 0)
    acc /= np.maximum(np.linalg.norm(acc, axis=1, keepdims=True), 1e-14)
    # weld corners with same vertex and same normal
    key = np.column_stack([vs, np.round(acc*4096).astype(np.int64)])
    h = key[:, 0]*1000003 ^ key[:, 1]*7368787 ^ key[:, 2]*91279 ^ key[:, 3]*5915587
    h = h*2654435761 % (1 << 61)
    u, fi, inv = np.unique(np.column_stack([vs, h]).view([('a', np.int64), ('b', np.int64)]).ravel(), return_index=True, return_inverse=True)
    new = np.empty(len(vs), np.int64); new[o] = inv
    out = []; c = 0
    for a in F: out.append(new[c:c+a.size].reshape(a.shape)); c += a.size
    return V[vs[fi]], out, acc[fi]
