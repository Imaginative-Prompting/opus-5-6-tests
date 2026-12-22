"""implicit surface -> dense triangle mesh; implicit clipping; hems. numpy only."""
import numpy as np
from skimage.measure import marching_cubes
import carshape as cs

def extract(f, lo, hi, h, chunk=40):
    """marching cubes of f<0 in a box, evaluated in x-slabs, then newton-projected onto f=0"""
    lo = np.array(lo, float); hi = np.array(hi, float)
    n = np.ceil((hi-lo)/h).astype(int)+1
    ax = [lo[i]+h*np.arange(n[i]) for i in range(3)]
    V = np.empty(n, np.float32)
    for i in range(0, n[0], chunk):
        X, Y, Z = np.meshgrid(ax[0][i:i+chunk], ax[1], ax[2], indexing='ij')
        V[i:i+chunk] = f(X, Y, Z)
    v, t, _, _ = marching_cubes(V, 0.0)
    v = lo + v*h
    v = cs.project(f, v.astype(float))
    t = t[:, ::-1] if _flip(f, v, t) else t
    return v, t
def _flip(f, v, t):
    a, b, c = v[t[::97, 0]], v[t[::97, 1]], v[t[::97, 2]]
    n = np.cross(b-a, c-a); g = cs.grad(f, (a+b+c)/3)
    return (n*g).sum() < 0

def clip(v, t, val, attrs=()):
    """keep the part where val<=0 (val per vertex, linear). returns v,t,attrs"""
    s = val <= 0
    ns = s[t].sum(1)
    keep = t[ns == 3]
    out = [keep]; newv = [v]; newa = [[a] for a in attrs]
    base = len(v); cache = {}
    T = t[(ns == 1) | (ns == 2)]
    if len(T):
        # rotate so the odd vertex is first
        S = s[T]; one = S.sum(1) == 1
        odd = np.where(one, np.argmax(S, 1), np.argmin(S, 1))
        T = np.stack([T[np.arange(len(T)), (odd+k) % 3] for k in range(3)], 1)
        def cut(i, j):
            a = np.minimum(i, j); b = np.maximum(i, j)
            w = val[a]/(val[a]-val[b]); w = np.clip(w, 1e-4, 1-1e-4)
            return a, b, w
        E = np.concatenate([np.stack([T[:, 0], T[:, 1]], 1), np.stack([T[:, 0], T[:, 2]], 1)])
        a = E.min(1); b = E.max(1)
        key = a.astype(np.int64)*len(v)+b
        uk, ui, inv = np.unique(key, return_index=True, return_inverse=True)
        a = a[ui]; b = b[ui]
        w = np.clip(val[a]/(val[a]-val[b]), 0, 1)[:, None]
        newv.append(v[a]*(1-w)+v[b]*w)
        for k, at in enumerate(attrs):
            ww = w if at.ndim > 1 else w[:, 0]
            newa[k].append(at[a]*(1-ww)+at[b]*ww)
        m = len(T); p = base+inv[:m]; q = base+inv[m:]
        one = s[T[:, 0]]
        out.append(np.stack([T[one, 0], p[one], q[one]], 1))
        two = ~one
        out.append(np.stack([p[two], T[two, 1], T[two, 2]], 1))
        out.append(np.stack([p[two], T[two, 2], q[two]], 1))
    V = np.concatenate(newv); F = np.concatenate(out)
    A = [np.concatenate(x) for x in newa]
    used = np.zeros(len(V), bool); used[F.ravel()] = True
    m = np.cumsum(used)-1
    F = m[F]
    good = (F[:, 0] != F[:, 1]) & (F[:, 1] != F[:, 2]) & (F[:, 0] != F[:, 2])
    return V[used], F[good], [x[used] for x in A]

PROJ = {'side': (0, 2), 'top': (0, 1), 'front': (1, 2)}
def cut(v, t, cons, n=None):
    """cons: list of (proj, Shape, sign, off): sign +1 keep inside, -1 keep outside; off = distance kept from the line"""
    for proj, sh, sg, off in cons:
        if proj == 'fn': val = sg*sh(v)+off
        else:
            i, j = PROJ[proj]
            val = sg*sh.sd(v[:, i], v[:, j]) + off
        if val.min() > 0: return np.zeros((0, 3)), np.zeros((0, 3), int)
        if val.max() <= 0: continue
        v, t, _ = clip(v, t, val)
    return v, t

def boundary(t, nv):
    e = np.concatenate([t[:, [0, 1]], t[:, [1, 2]], t[:, [2, 0]]])
    key = np.sort(e, 1); k = key[:, 0].astype(np.int64)*nv+key[:, 1]
    u, idx, cnt = np.unique(k, return_index=True, return_counts=True)
    return e[idx[cnt == 1]]

def rim(v, t, n):
    """boundary verts, their outward in-surface direction, and boundary edges (indices into v)"""
    be = boundary(t, len(v))
    d = v[be[:, 1]]-v[be[:, 0]]; L = np.linalg.norm(d, axis=1, keepdims=True); ok = L[:, 0] > 1e-9
    be = be[ok]; d = d[ok]
    nn = n[be[:, 0]]+n[be[:, 1]]
    o = np.cross(d, nn); o /= np.maximum(np.linalg.norm(o, axis=1, keepdims=True), 1e-12)
    ids, inv = np.unique(be.ravel(), return_inverse=True)
    O = np.zeros((len(ids), 3)); w = np.linalg.norm(d, axis=1)
    np.add.at(O, inv.reshape(-1, 2)[:, 0], o*w[:, None]); np.add.at(O, inv.reshape(-1, 2)[:, 1], o*w[:, None])
    # smooth direction a little along the rim to hide slivers
    for _ in range(3):
        S = O.copy(); E = inv.reshape(-1, 2)
        np.add.at(S, E[:, 0], O[E[:, 1]]); np.add.at(S, E[:, 1], O[E[:, 0]]); O = S
    nb_ = n[ids]; O -= (O*nb_).sum(1, keepdims=True)*nb_
    O /= np.maximum(np.linalg.norm(O, axis=1, keepdims=True), 1e-12)
    return ids, O, inv.reshape(-1, 2)

def solid(v, t, n, r=.0022, depth=.014, back=True, seg=3, nocentre=False):
    """outer skin + rolled hem + flange + inner skin. returns v, faces list, n, material idx per face (0 skin,1 inner)"""
    ids, O, E = rim(v, t, n)
    pb = v[ids]; nb_ = n[ids]
    if nocentre: E = E[~(np.abs(pb[E][:, :, 1]) < 4e-4).all(1)]
    if callable(r): r = r(pb)[:, None]          # per-rim-vertex hem radius (0 on hidden seams)
    elif r > 0: r = np.full((len(ids), 1), r)
    else: r = np.zeros((len(ids), 1))
    Vs = [v]; Ns = [n]; tris = [t]; quads = []; mi = [np.zeros(len(t), int)]; qm = []
    prev = ids; base = len(v)
    a = np.linspace(0, np.pi/2, seg+1)[1:]
    rows = [(pb+O*r*np.sin(x)-nb_*r*(1-np.cos(x)), nb_*np.cos(x)+O*np.sin(x)) for x in a]
    rows.append((pb+O*r-nb_*depth, O.copy()))
    for p, q in rows:
        cur = base+np.arange(len(ids)); base += len(ids)
        Vs.append(p); Ns.append(q)
        quads.append(np.stack([prev[E[:, 1]], prev[E[:, 0]], cur[E[:, 0]], cur[E[:, 1]]], 1)); qm.append(np.zeros(len(E), int))
        prev = cur
    if back:
        Vs.append(v-n*depth); Ns.append(-n); tris.append(t[:, ::-1]+base); mi.append(np.ones(len(t), int))
    V = np.concatenate(Vs); N = np.concatenate(Ns)
    T = np.concatenate(tris); Q = np.concatenate(quads)
    return V, [T, Q], N, np.concatenate(mi+qm)

def duct(v, t, n, d, depth, taper=.85, rows=5):
    """walls going inward from an opening's outline along direction d, closed by a floor"""
    ids, O, E = rim(v, t, n); pb = v[ids]; E = E[~(np.abs(pb[E][:, :, 1]) < 4e-4).all(1)]; c = pb.mean(0)
    if np.abs(pb[:, 1]).min() < 4e-4: c[1] = 0     # openings that cross the centreline taper about it
    d = np.array(d, float); d /= np.linalg.norm(d)
    Vs = []; Ns = []; quads = []; base = 0; prev = None
    for k in range(rows+1):
        u = k/rows; s = 1-(1-taper)*u
        q = c+(pb-c)*s; q = q+d*depth*u
        cur = base+np.arange(len(ids)); base += len(ids)
        Vs.append(q); Ns.append(-O)
        if prev is not None: quads.append(np.stack([prev[E[:, 0]], prev[E[:, 1]], cur[E[:, 1]], cur[E[:, 0]]], 1))
        prev = cur
    Vs.append(c+(v-c)*taper+d*depth); Ns.append(n)
    return np.concatenate(Vs), [t+base, np.concatenate(quads)], np.concatenate(Ns)
