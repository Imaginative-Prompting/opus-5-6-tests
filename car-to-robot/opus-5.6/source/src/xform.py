"""rigid transforms as 4x4 numpy"""
import numpy as np
def T(x=0, y=0, z=0): m = np.eye(4); m[:3, 3] = (x, y, z) if np.isscalar(x) else x; return m
def R(ax, deg):
    a = np.radians(deg); c, s = np.cos(a), np.sin(a); m = np.eye(4)
    if isinstance(ax, str): m[:3, :3] = {'x': [[1, 0, 0], [0, c, -s], [0, s, c]], 'y': [[c, 0, s], [0, 1, 0], [-s, 0, c]], 'z': [[c, -s, 0], [s, c, 0], [0, 0, 1]]}[ax]
    else:
        k = np.asarray(ax, float); k = k/np.linalg.norm(k); K = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]]); m[:3, :3] = np.eye(3)+s*K+(1-c)*K@K
    return m
def about(p, m): return T(np.array(p))@m@T(-np.array(p))
def Sc(s): m = np.eye(4); m[:3, :3] *= s; return m
MIR = np.diag([1., -1, 1, 1])
def mir(m): return MIR@m@MIR                       # mirror a rigid motion across y=0
def inv(m): r = np.eye(4); r[:3, :3] = m[:3, :3].T; r[:3, 3] = -m[:3, :3].T@m[:3, 3]; return r
def basis(x, y, z, o=(0, 0, 0)): m = np.eye(4); m[:3, 0] = x; m[:3, 1] = y; m[:3, 2] = z; m[:3, 3] = o; return m
def aim(a, b, up=(1, 0, 0)):
    """frame at a with -Z toward b, X as close as possible to up"""
    a = np.asarray(a, float); b = np.asarray(b, float); z = a-b; z /= np.linalg.norm(z); u = np.asarray(up, float); x = u-z*(u@z); x /= np.linalg.norm(x)
    return basis(x, np.cross(z, x), z, a)
def quat(m):
    """(...,3,3) -> wxyz"""
    m = np.asarray(m)[..., :3, :3]; sh = m.shape[:-2]; m = m.reshape(-1, 3, 3); q = np.empty((len(m), 4))
    t = np.stack([m[:, 0, 0]+m[:, 1, 1]+m[:, 2, 2], m[:, 0, 0]-m[:, 1, 1]-m[:, 2, 2], m[:, 1, 1]-m[:, 0, 0]-m[:, 2, 2], m[:, 2, 2]-m[:, 0, 0]-m[:, 1, 1]], 1); k = t.argmax(1)
    s = np.sqrt(np.maximum(1+t[np.arange(len(m)), k], 1e-12))*2
    a = [(.25*s, (m[:, 2, 1]-m[:, 1, 2])/s, (m[:, 0, 2]-m[:, 2, 0])/s, (m[:, 1, 0]-m[:, 0, 1])/s),
         ((m[:, 2, 1]-m[:, 1, 2])/s, .25*s, (m[:, 0, 1]+m[:, 1, 0])/s, (m[:, 0, 2]+m[:, 2, 0])/s),
         ((m[:, 0, 2]-m[:, 2, 0])/s, (m[:, 0, 1]+m[:, 1, 0])/s, .25*s, (m[:, 1, 2]+m[:, 2, 1])/s),
         ((m[:, 1, 0]-m[:, 0, 1])/s, (m[:, 0, 2]+m[:, 2, 0])/s, (m[:, 1, 2]+m[:, 2, 1])/s, .25*s)]
    for i in range(4):
        w = k == i; q[w] = np.stack(a[i], 1)[w]
    return q.reshape(*sh, 4)
def unquat(q):
    q = np.asarray(q); q = q/np.linalg.norm(q, axis=-1, keepdims=True); w, x, y, z = np.moveaxis(q, -1, 0)
    return np.stack([np.stack([1-2*(y*y+z*z), 2*(x*y-z*w), 2*(x*z+y*w)], -1), np.stack([2*(x*y+z*w), 1-2*(x*x+z*z), 2*(y*z-x*w)], -1), np.stack([2*(x*z-y*w), 2*(y*z+x*w), 1-2*(x*x+y*y)], -1)], -2)
def slerp(a, b, t):
    a = np.asarray(a, float); b = np.asarray(b, float); d = (a*b).sum(-1, keepdims=True); b = np.where(d < 0, -b, b); d = np.abs(d).clip(-1, 1); t = np.asarray(t, float)[..., None] if np.ndim(t) else t
    th = np.arccos(d); s = np.sin(th); near = s < 1e-5
    w0 = np.where(near, 1-t, np.sin((1-t)*th)/np.where(near, 1, s)); w1 = np.where(near, t, np.sin(t*th)/np.where(near, 1, s)); q = a*w0+b*w1; return q/np.linalg.norm(q, axis=-1, keepdims=True)
