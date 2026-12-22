"""2D outlines (shapely) with fast signed distance (numba). negative = inside"""
import numpy as np, numba as nb
from shapely.geometry import Polygon, LineString, Point, box
from shapely.ops import unary_union
import shapely.affinity as aff

@nb.njit(parallel=True, fastmath=True, cache=True)
def _sd(px, py, ax, ay, bx, by):
    n = len(px); m = len(ax); out = np.empty(n)
    for i in nb.prange(n):
        x = px[i]; y = py[i]; best = 1e18; ins = False
        for j in range(m):
            ex = bx[j]-ax[j]; ey = by[j]-ay[j]; wx = x-ax[j]; wy = y-ay[j]
            t = (wx*ex+wy*ey)/(ex*ex+ey*ey+1e-18)
            t = 0. if t < 0 else (1. if t > 1 else t)
            dx = wx-t*ex; dy = wy-t*ey; d = dx*dx+dy*dy
            if d < best: best = d
            if (ay[j] > y) != (by[j] > y):
                if x < (bx[j]-ax[j])*(y-ay[j])/(by[j]-ay[j])+ax[j]: ins = not ins
        out[i] = -np.sqrt(best) if ins else np.sqrt(best)
    return out

class Shape:
    def __init__(s, g): s.g = g
    def segs(s):
        A = []; B = []
        gs = s.g.geoms if hasattr(s.g, 'geoms') else [s.g]
        for p in gs:
            for r in [p.exterior, *p.interiors]:
                c = np.array(r.coords); A.append(c[:-1]); B.append(c[1:])
        return np.concatenate(A), np.concatenate(B)
    def sd(s, x, y):
        a, b = s.segs()
        return _sd(np.ascontiguousarray(x, float), np.ascontiguousarray(y, float), *(np.ascontiguousarray(q) for q in (a[:, 0], a[:, 1], b[:, 0], b[:, 1])))
    def __or__(s, o): return Shape(s.g.union(o.g))
    def __and__(s, o): return Shape(s.g.intersection(o.g))
    def __sub__(s, o): return Shape(s.g.difference(o.g))
    def grow(s, d): return Shape(s.g.buffer(d, quad_segs=12))
    def round(s, r): return Shape(s.g.buffer(-r, quad_segs=12).buffer(2*r, quad_segs=12).buffer(-r, quad_segs=12))
    def mirrored(s): return Shape(unary_union([s.g, aff.scale(s.g, 1, -1, origin=(0, 0))]))      # y -> -y second coord
    def mirrored0(s): return Shape(unary_union([s.g, aff.scale(s.g, -1, 1, origin=(0, 0))]))     # first coord

def S(pts, r=0.0):
    g = Shape(Polygon(pts).buffer(0))
    return g.round(r) if r else g
def spline(pts, n=14, closed=True):
    P = np.array(pts, float); N = len(P); out = []
    for i in range(N if closed else N-1):
        p0, p1, p2, p3 = (P[(i-1) % N], P[i], P[(i+1) % N], P[(i+2) % N]) if closed else (P[max(i-1, 0)], P[i], P[i+1], P[min(i+2, N-1)])
        # centripetal catmull-rom
        t0 = 0; t1 = t0+np.linalg.norm(p1-p0)**.5+1e-9; t2 = t1+np.linalg.norm(p2-p1)**.5+1e-9; t3 = t2+np.linalg.norm(p3-p2)**.5+1e-9
        for t in np.linspace(t1, t2, n, endpoint=False):
            A1 = (t1-t)/(t1-t0)*p0+(t-t0)/(t1-t0)*p1 if t1 > t0 else p1
            A2 = (t2-t)/(t2-t1)*p1+(t-t1)/(t2-t1)*p2; A3 = (t3-t)/(t3-t2)*p2+(t-t2)/(t3-t2)*p3
            B1 = (t2-t)/(t2-t0)*A1+(t-t0)/(t2-t0)*A2; B2 = (t3-t)/(t3-t1)*A2+(t-t1)/(t3-t1)*A3
            out.append((t2-t)/(t2-t1)*B1+(t-t1)/(t2-t1)*B2)
    if not closed: out.append(P[-1])
    return np.array(out)
def C(pts): return Shape(Polygon(spline(pts)).buffer(0))
def circle(x, y, r): return Shape(Point(x, y).buffer(r, quad_segs=64))
def band(pts, w, smooth=True, cap='flat'):       # thickened open curve
    p = spline(pts, closed=False) if smooth else pts
    return Shape(LineString(p).buffer(w/2, cap_style=cap, quad_segs=12))
def rect(x0, y0, x1, y1): return Shape(box(x0, y0, x1, y1))
