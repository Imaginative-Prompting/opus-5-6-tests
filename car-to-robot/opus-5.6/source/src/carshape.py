"""Master surfaces of the car as smooth implicit functions (metres; X forward, Y left, Z up).
Everything visible on the car body is cut from these. Symmetric in y."""
import numpy as np
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d, map_coordinates, spline_filter

FAX, RAX = 1.38, -1.32          # axles
FR, RR = 0.340, 0.362           # tyre radii
FARCH, RARCH = 0.385, 0.410     # arch radii

class Field2D:
    """table on (a,b) stations -> dense pchip -> gaussian fairing -> C2 lookup"""
    def __init__(s, a, b, T, sa, sb, da=0.01, db=0.01, pad=0.35, sym=None):
        a = np.asarray(a, float); b = np.asarray(b, float); T = np.asarray(T, float)
        if sym == 'a': a, T = np.concatenate([-a[:0:-1], a]), np.concatenate([T[:0:-1], T], 0)
        if sym == 'b': b, T = np.concatenate([-b[:0:-1], b]), np.concatenate([T[:, :0:-1], T], 1)
        o = np.argsort(a); a = a[o]; T = T[o]
        s.a0, s.b0, s.da, s.db = a[0]-pad, b[0]-pad, da, db
        A = np.arange(s.a0, a[-1]+pad, da); B = np.arange(s.b0, b[-1]+pad, db)
        def ext(x, xs, Y):          # pchip with linear extrapolation
            f = PchipInterpolator(xs, Y, axis=0); d = f.derivative()
            xc = np.clip(x, xs[0], xs[-1])
            sh = (len(x),)+(1,)*(Y.ndim-1)
            return f(xc) + d(xc)*(x-xc).reshape(sh)
        G = ext(A, a, T); G = ext(B, b, G.T).T
        G = gaussian_filter1d(G, sa/da, axis=0, mode='nearest')
        G = gaussian_filter1d(G, sb/db, axis=1, mode='nearest')
        s.G = spline_filter(G, order=3, mode='nearest')
    def __call__(s, a, b):
        a, b = np.broadcast_arrays(a, b)
        c = np.stack([(a.ravel()-s.a0)/s.da, (b.ravel()-s.b0)/s.db])
        return map_coordinates(s.G, c, order=3, mode='nearest', prefilter=False).reshape(a.shape)

def smax(a, b, k):
    h = np.maximum(k-np.abs(a-b), 0.0)/k
    return np.maximum(a, b) + h*h*h*k/6.0
def smin(a, b, k): return -smax(-a, -b, k)
def sstep(e0, e1, x):
    t = np.clip((x-e0)/(e1-e0), 0, 1); return t*t*(3-2*t)

# ---------- lower body ----------
_xs = [2.30, 1.90, 1.38, 0.95, 0.55, 0.10, -0.35, -0.80, -1.32, -1.80, -2.28]
_zs = [0.08, 0.18, 0.30, 0.42, 0.55, 0.66, 0.76, 0.86, 0.96, 1.05]
W_T = [
 [.90,.92,.93,.93,.92,.90,.86,.80,.74,.70],
 [.915,.935,.945,.945,.935,.91,.87,.81,.75,.70],
 [.93,.950,.962,.966,.962,.945,.90,.835,.77,.72],
 [.915,.938,.948,.946,.942,.932,.90,.85,.79,.74],
 [.905,.930,.932,.922,.918,.922,.905,.862,.81,.76],
 [.90,.930,.926,.908,.906,.920,.912,.872,.82,.77],
 [.90,.930,.930,.914,.914,.930,.926,.892,.84,.79],
 [.915,.942,.950,.948,.950,.960,.955,.926,.875,.82],
 [.945,.968,.984,.994,.997,.992,.978,.945,.89,.83],
 [.94,.955,.966,.974,.975,.968,.948,.905,.845,.79],
 [.90,.915,.925,.93,.93,.92,.89,.85,.79,.74]]
W = Field2D(_xs, _zs, W_T, .09, .022)

_ys = [0, .2, .4, .55, .68, .78, .88, 1.0]
_xh = [2.30, 2.10, 1.90, 1.65, 1.38, 1.10, 0.80, 0.40, 0.0, -0.40, -0.80, -1.32, -1.80, -2.28]
H_T = [
 [.500,.498,.488,.470,.450,.430,.41,.38],
 [.588,.585,.575,.570,.565,.555,.53,.50],
 [.648,.644,.634,.640,.655,.655,.63,.60],
 [.702,.696,.688,.704,.738,.748,.722,.68],
 [.746,.738,.730,.754,.798,.812,.788,.74],
 [.786,.778,.770,.784,.814,.824,.802,.76],
 [.82,.815,.81,.81,.815,.818,.80,.77],
 [.84,.84,.835,.83,.822,.818,.805,.78],
 [.86,.86,.855,.85,.842,.835,.822,.80],
 [.88,.88,.875,.872,.868,.862,.850,.83],
 [.90,.90,.90,.902,.908,.908,.895,.87],
 [.915,.915,.92,.935,.954,.958,.942,.90],
 [.905,.905,.91,.922,.932,.932,.915,.88],
 [.88,.88,.882,.886,.888,.884,.87,.84]]
H = Field2D(_xh, _ys, H_T, .09, .035, sym='b')

_yf = [0, .3, .55, .72, .84, .95, 1.05]
_zf = [.08, .18, .30, .40, .49, .58, .70]
F_T = [
 [2.255,2.245,2.225,2.245,2.300,2.290,2.18],
 [2.235,2.225,2.205,2.225,2.278,2.268,2.16],
 [2.165,2.155,2.135,2.150,2.195,2.185,2.08],
 [2.065,2.058,2.040,2.050,2.085,2.070,1.97],
 [1.945,1.940,1.925,1.930,1.955,1.935,1.84],
 [1.76,1.755,1.745,1.745,1.76,1.735,1.65],
 [1.50,1.495,1.485,1.485,1.50,1.475,1.40]]
F = Field2D(_yf, _zf, F_T, .05, .025, sym='a')

_yr = [0, .5, .75, .88, .97, 1.05]
_zr = [.10, .22, .36, .50, .64, .77, .86, .95]
R_T = [
 [-2.02,-2.10,-2.180,-2.185,-2.165,-2.195,-2.270,-2.31],
 [-2.01,-2.09,-2.168,-2.172,-2.152,-2.180,-2.250,-2.29],
 [-1.97,-2.05,-2.125,-2.130,-2.112,-2.130,-2.185,-2.215],
 [-1.89,-1.97,-2.040,-2.050,-2.035,-2.045,-2.080,-2.10],
 [-1.76,-1.83,-1.895,-1.905,-1.895,-1.895,-1.910,-1.92],
 [-1.56,-1.62,-1.68,-1.69,-1.68,-1.675,-1.68,-1.69]]
R = Field2D(_yr, _zr, R_T, .05, .022, sym='a')

def ridge(d, w, r=.004):          # crest at d=0 with crisp (r) edge and exponential shoulders
    return np.exp(-(np.sqrt(d*d+r*r)-r)/w)
def line(p, a, b):               # signed distance of 2d points to the line a->b, and running parameter
    a = np.array(a, float); b = np.array(b, float); d = b-a; L = np.hypot(*d); d /= L
    q0 = p[0]-a[0]; q1 = p[1]-a[1]
    return q0*(-d[1])+q1*d[0], (q0*d[0]+q1*d[1])/L

def Wf(x, z):
    w = W(x, z)
    # shoulder character line: leaves the front arch, climbs to the haunch
    d, u = line((x, z), (1.05, .672), (-1.10, .775))
    w = w + .017*ridge(d, .055)*sstep(-.02, .22, u)*sstep(1.12, .78, u)
    # lower door line, rising to the rear intake
    d, u = line((x, z), (.95, .250), (-.95, .395))
    w = w + .013*ridge(d, .045)*sstep(-.02, .2, u)*sstep(1.05, .82, u)
    # scoop between the two lines, deepening to the intake
    u = np.clip((.6-x)/1.35, 0, 1)
    zc = .47+.10*u
    w = w - .030*u*u*(3-2*u)*np.exp(-((z-zc)/.10)**2)*sstep(-1.0, -.78, x)
    return w

def Hf(x, y):
    h = H(x, y)
    # hood: two creases running from the cowl to the nose, a proud centre panel between them
    d, u = line((x, y), (1.02, .43), (2.22, .20))
    h = h + .011*ridge(d, .07)*sstep(-.05, .25, u)*sstep(1.02, .75, u)
    # deck spine
    h = h + .012*ridge(y-.36, .06)*sstep(-.7, -1.1, x)*sstep(-2.25, -1.9, x)
    # duck tail: the trailing edge kicks up
    h = h + .035*sstep(-1.92, -2.26, x)*(1-.4*sstep(.5, .95, y))
    return h

def lower(x, y, z):
    ya = np.sqrt(y*y+1e-8)
    w = Wf(x, z)
    # arch flares: a soft lip that swells toward the opening
    for ax, rz, ra, amp in ((FAX, FR, FARCH, .016), (RAX, RR, RARCH, .020)):
        r = np.hypot(x-ax, (z-rz))
        w = w + amp*np.exp(-np.maximum(r-ra, 0)/.055)*sstep(.12, .3, z)
    s = ya-w
    t = z-Hf(x, ya)
    # shoulder radius: crisp over the haunch, softer at the doors
    k = .10 + .05*np.exp(-((x-.2)/.6)**2) - .035*np.exp(-((x+1.4)/.5)**2)
    d = smax(s, t, k)
    d = smax(d, x-F(ya, z), .055+.09*sstep(.55, .85, ya))
    d = smax(d, R(ya, z)-x, .035+.08*sstep(.6, .92, ya))
    d = smax(d, .09-z, .02)
    return d

# ---------- greenhouse ----------
_xg = [2.60, 1.30, 1.10, 1.0, .8, .6, .4, .2, .05, -.15, -.35, -.6, -.9, -1.2, -1.5, -1.8, -2.1, -2.3]
_zg = [.22,.700,.775,.815,.892,.962,1.025,1.080,1.110,1.134,1.140,1.130,1.096,1.046,.990,.932,.875,.84]
_cg = [.24,.24,.24,.24,.24,.23,.20,.16,.12,.10,.10,.10,.11,.12,.13,.13,.13,.13]
_yy = np.array([-.9,-.75,-.6,-.45,-.3,-.15,0,.15,.3,.45,.6,.75,.9])
Gt = Field2D(_xg, _yy, [[z-c*y*y for y in _yy] for z, c in zip(_zg, _cg)], .06, .03)
_xq = [1.3, .9, .4, 0., -.5, -1., -1.5, -2.1]
_yq = [.66, .745, .795, .800, .765, .690, .590, .47]
_lq = [.52, .55, .58, .60, .60, .60, .58, .55]
_zz = np.array([.7,.82,.95,1.05,1.15])
Gs = Field2D(_xq, _zz, [[y-l*(z-.82)-.10*max(z-.95,0) for z in _zz] for y, l in zip(_yq, _lq)], .10, .03)

def green(x, y, z):
    ya = np.sqrt(y*y+1e-8)
    a = ya-Gs(x, z); b = z-Gt(x, ya)
    k = .075 + .03*sstep(-.6, -1.2, x)
    return np.maximum(np.maximum(smax(a, b, k), H(x, ya)-.10-z), -1.93-x)

def grad(f, p, e=1e-4):
    x, y, z = p.T
    g = np.stack([f(x+e, y, z)-f(x-e, y, z), f(x, y+e, z)-f(x, y-e, z), f(x, y, z+e)-f(x, y, z-e)], 1)/(2*e)
    return g
def project(f, p, it=6):
    p = p.copy()
    for _ in range(it):
        v = f(*p.T); g = grad(f, p); n2 = np.maximum((g*g).sum(1), 1e-9)
        p -= (np.clip(v, -.02, .02)/n2)[:, None]*g
    return p
def normals(f, p):
    g = grad(f, p); return g/np.maximum(np.linalg.norm(g, axis=1, keepdims=True), 1e-9)

def bis(f, a, b, n=40):
    """vector bisection f(a)<0<f(b)"""
    for _ in range(n):
        m = .5*(a+b); s_ = f(m) < 0; a = np.where(s_, m, a); b = np.where(s_, b, m)
    return .5*(a+b)
def drop_top(x, y, f=lower):  x, y = np.broadcast_arrays(np.float64(x), np.float64(y)); return bis(lambda z: f(x, y, z), np.full(x.shape, .45), np.full(x.shape, 1.3))
def drop_front(y, z): y, z = np.broadcast_arrays(np.float64(y), np.float64(z)); return bis(lambda x: lower(x, y, z), np.full(y.shape, 1.2), np.full(y.shape, 2.7))
def drop_rear(y, z): y, z = np.broadcast_arrays(np.float64(y), np.float64(z)); return bis(lambda x: lower(x, y, z), np.full(y.shape, -1.4), np.full(y.shape, -2.7))
def drop_side(x, z): x, z = np.broadcast_arrays(np.float64(x), np.float64(z)); return bis(lambda y: lower(x, y, z), np.full(x.shape, .3), np.full(x.shape, 1.3))
