"""evaluates every object's rigid transform over all frames. vectorised over time. C-frame = car frame (x forward = robot front)."""
import numpy as np, json
from scipy.interpolate import PchipInterpolator, CubicSpline
from scipy.ndimage import gaussian_filter1d
import xform as X
I4 = np.eye(4)
def eases(u, a=2.2, b=2.6):                # asymmetric ease in-out
    u = np.clip(u, 0, 1); return u**a/(u**a+(1-u)**b+1e-12)
def lock(u, back=.035):                    # travels, hesitates just short of home, then snaps in
    u = np.clip(u, 0, 1); m = eases(u/.84, 1.9, 2.3)*(1-back); k = np.clip((u-.88)/.12, 0, 1); return m+back*(k*k*(3-2*k))
def bump(u): u = np.clip(u, 0, 1); return np.sin(np.pi*u)**1.0
class Curve:
    """keys (t, value or vector); pchip then a touch of smoothing"""
    def __init__(s, keys, sm=.04, kind='p'):
        k = np.array([q[0] for q in keys], float); v = np.array([np.atleast_1d(q[1]) for q in keys], float); s.k0, s.k1 = k[0], k[-1]
        f = PchipInterpolator(k, v, axis=0) if kind == 'p' else CubicSpline(k, v, axis=0, bc_type='clamped'); s.dt = .005
        g = np.arange(k[0]-.5, k[-1]+.5, s.dt); y = f(np.clip(g, k[0], k[-1])); s.g = g; s.y = gaussian_filter1d(y, max(sm/s.dt, .01), axis=0, mode='nearest')
    def __call__(s, t):
        t = np.clip(t, s.g[0], s.g[-1]); return np.stack([np.interp(t, s.g, s.y[:, i]) for i in range(s.y.shape[1])], -1)
def mT(v): v = np.asarray(v, float); m = np.zeros(v.shape[:-1]+(4, 4)); m[..., range(4), range(4)] = 1; m[..., :3, 3] = v; return m
def mR(ax, deg):
    a = np.radians(np.asarray(deg, float)); c, s = np.cos(a), np.sin(a); m = np.zeros(a.shape+(4, 4)); m[..., 3, 3] = 1
    if isinstance(ax, str): k = dict(x=(1, 0, 0), y=(0, 1, 0), z=(0, 0, 1))[ax]
    else: k = ax
    k = np.asarray(k, float); k = k/np.linalg.norm(k); K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]]); m[..., :3, :3] = np.eye(3)+s[..., None, None]*K+(1-c)[..., None, None]*(K@K); return m
def frame(z, x, o):
    """orthonormal frames from z axis and approximate x"""
    z = z/np.linalg.norm(z, axis=-1, keepdims=True); x = x-z*(x*z).sum(-1, keepdims=True); x = x/np.maximum(np.linalg.norm(x, axis=-1, keepdims=True), 1e-9); y = np.cross(z, x)
    m = np.zeros(z.shape[:-1]+(4, 4)); m[..., :3, 0] = x; m[..., :3, 1] = y; m[..., :3, 2] = z; m[..., :3, 3] = o; m[..., 3, 3] = 1; return m
def ik(A, B, l1, l2, pole):
    """two-bone: joint position for chain A-B; pole = preferred bend direction"""
    d = B-A; L = np.linalg.norm(d, axis=-1, keepdims=True); u = d/np.maximum(L, 1e-9); l1 = np.asarray(l1)[..., None]; l2 = np.asarray(l2)[..., None]
    Lc = np.minimum(L, (l1+l2)*.9995); a = (l1*l1-l2*l2+Lc*Lc)/(2*Lc); h = np.sqrt(np.maximum(l1*l1-a*a, 0)); p = pole-u*(pole*u).sum(-1, keepdims=True); p = p/np.maximum(np.linalg.norm(p, axis=-1, keepdims=True), 1e-9)
    B2 = A+u*np.minimum(L, (l1+l2)*.9995); return A+u*a+p*h, B2
def cont(q):
    """remove sign flips along time"""
    d = (q[1:]*q[:-1]).sum(1) < 0; f = np.cumprod(np.where(d, -1, 1)); q = q.copy(); q[1:] *= f[:, None]; return q
def blend(WA, WB, s, arc=None):
    """rigid blend of two (N,4,4) motions; arc = extra world offset (N,3). the turning direction is chosen once, so nothing flips mid-way"""
    s = np.broadcast_to(np.asarray(s, float), (len(WA),)); rel = cont(X.quat(np.swapaxes(WA[:, :3, :3], 1, 2)@WB[:, :3, :3])); w = np.exp(-((s-.5)/.22)**2)+1e-6
    if (rel[:, 0]*w).sum() < 0: rel = -rel
    a = np.arccos(np.clip(rel[:, 0], -1, 1)); ax = rel[:, 1:]/np.maximum(np.linalg.norm(rel[:, 1:], axis=1, keepdims=True), 1e-9); h = a*s; q = np.concatenate([np.cos(h)[:, None], ax*np.sin(h)[:, None]], 1)
    m = np.zeros_like(WA); m[:, 3, 3] = 1; m[:, :3, :3] = WA[:, :3, :3]@X.unquat(q); m[:, :3, 3] = WA[:, :3, 3]*(1-s[:, None])+WB[:, :3, 3]*s[:, None]
    if arc is not None: m[:, :3, 3] += arc
    return m
def blend_at(WA, WB, s, pivot, arc=None):
    """blend about a pivot point given in the part's own coordinates (its centre), so rotation happens in place"""
    P = X.T(np.asarray(pivot, float)); return blend(WA@P, WB@P, s, arc)@X.inv(P)
