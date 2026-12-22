"""the single camera move. keys at story times, splined in screen time, relative to the car/robot"""
import numpy as np, film
from rig import Curve
from scipy.interpolate import PchipInterpolator, CubicSpline
from scipy.ndimage import gaussian_filter1d
# world-axis offsets from the car while it drives:  story, (dx,dy,dz), look offset (x,y,z), focal mm, focus distance bias
DRIVE = [(-5.6, (9.0, 1.5, .62), (1.2, .1, .55), 48), (-4.9, (6.4, 2.1, .50), (1.2, .2, .52), 38), (-4.2, (4.6, 2.9, .48), (.9, .4, .50), 32), (-3.5, (2.2, 3.6, .55), (.2, .4, .52), 28), (-2.9, (-1.1, 3.7, .72), (-.1, .3, .55), 26), (-2.35, (-4.6, 2.9, .88), (.2, .2, .55), 26),
         (-1.7, (-6.4, 1.6, .84), (.3, .1, .56), 27), (-1.0, (-6.6, 1.1, .74), (.1, .0, .56), 29), (-.4, (-6.0, .95, .66), (0, 0, .56), 31)]
# polar orbit in the robot's frame: story, (phi deg from robot front toward +y world, radius, height), look (x_c, y_c, z), focal
ORB = [(.05, (10, 5.75, .62), (.30, .0, .58), 32), (.55, (-1, 5.55, .60), (.05, .0, .86), 29), (1.0, (-17, 6.1, .72), (-.20, .0, 1.45), 26), (1.5, (-35, 7.0, .90), (-.40, .0, 2.08), 24.5), (2.05, (-49, 7.35, .95), (-.42, .0, 2.36), 24.5), (2.65, (-53, 7.25, .84), (-.30, .0, 2.52), 25.5),
       (3.3, (-49, 7.6, .64), (-.25, .0, 2.85), 24), (4.0, (-39, 9.2, .50), (-.30, .0, 3.30), 24), (4.7, (-29, 9.9, .46), (-.25, .0, 3.42), 24), (5.4, (-21, 9.9, .44), (.0, .0, 3.40), 24.5), (6.2, (-14, 9.5, .44), (.75, .0, 3.30), 25), (7.38, (-8, 9.3, .50), (2.0, .0, 3.95), 25.5), (8.4, (-3, 9.1, .78), (2.75, .0, 4.75), 29), (9.5, (4, 8.7, 1.30), (3.35, .0, 5.55), 39), (10.5, (9.5, 8.3, 1.72), (3.60, .0, 5.92), 52), (11.6, (12.5, 8.1, 1.86), (3.62, .0, 5.98), 60), (12.5, (13.5, 7.95, 1.94), (3.62, .0, 6.02), 65)]
def _noise(t, seed, f):
    r = np.random.default_rng(seed); return sum(a*np.sin(2*np.pi*f*k*t+p) for a, k, p in zip((.5, .3, .2, .12), (1, 1.73, 2.9, 5.1), r.uniform(0, 6.28, 4)))
def path(tau):
    """camera position, forward, up, focal, focus distance for story times tau"""
    tau = np.asarray(tau, float); t = film.screen(tau); K = []
    for k, off, look, f in DRIVE:
        p = np.array([film.xpos(k), film.YP(np.array([k]))[0, 0], 0]); K.append((film.screen(k), np.array(off), np.array(look), f))
    y0 = .25; ORx = -.5
    for k, (ph, r, h), look, f in ORB:
        a = np.radians(ph); off = np.array([-r*np.cos(a)-ORx, r*np.sin(a), h]); K.append((film.screen(k), off, np.array([-look[0], -look[1], look[2]]), f))     # C frame x -> -X world
    kt = np.array([k[0] for k in K]); sm = lambda v: np.stack([gaussian_filter1d(CubicSpline(kt, v[:, i], bc_type='natural')(G), 9, mode='nearest') for i in range(v.shape[1])], 1)
    G = np.arange(kt[0]-1, kt[-1]+1, .02); Gc = np.clip(G, kt[0], kt[-1]); 
    def sp(v):
        f = PchipInterpolator(kt, v, axis=0)(Gc)*.45+CubicSpline(kt, v, axis=0, bc_type='natural')(Gc)*.55; return gaussian_filter1d(f, 10, axis=0, mode='nearest')
    O, Lk, F = (sp(np.array([k[i] for k in K]).reshape(len(K), -1)) for i in (1, 2, 3)); at = lambda A: np.stack([np.interp(t, G, A[:, i]) for i in range(A.shape[1])], 1)
    base = np.stack([film.xpos(tau), film.YP(tau)[:, 0], 0*tau], 1); P = base+at(O); L = base+at(Lk); f = at(F)[:, 0]
    # operator: breathing drift + road buzz + impacts
    v = np.clip(film.V(tau)[:, 0]/30, 0, 1); amp = .010+.012*v
    P = P+np.stack([_noise(t, 1, .45), _noise(t, 2, .5), _noise(t, 3, .6)], 1)*amp[:, None]; L = L+np.stack([_noise(t, 4, .4)*0, _noise(t, 5, .55), _noise(t, 6, .5)], 1)*(.022+.02*v)[:, None]
    P = P+np.stack([0*t, _noise(t, 7, 5.3), _noise(t, 8, 6.1)], 1)*(.0045*v)[:, None]
    sh = 0
    for th, a in ((.60, .35), (.72, .3), (1.25, 1.0), (1.66, .55), (6.20, 1.4), (7.38, 1.7), (8.40, .8)):
        u = np.maximum(t-film.screen(th), 0); sh = sh+a*np.exp(-u*5.5)*(u > 0)
    L = L+np.stack([0*t, np.sin(t*61)*.6+np.sin(t*97+1)*.4, np.sin(t*71+2)*.7+np.sin(t*113)*.3], 1)*(sh*.045)[:, None]; P = P+np.stack([0*t, np.sin(t*53)*.4, np.sin(t*67+1)*.6], 1)*(sh*.016)[:, None]
    P[:, 2] = np.maximum(P[:, 2], .32); fw = L-P; d = np.linalg.norm(fw, axis=1, keepdims=True); fw /= d; roll = np.radians(.5*_noise(t, 9, .3)-1.2*np.exp(-((t-film.screen(-1.4))/.7)**2)+.8*sh*np.sin(t*47)*.4)
    return P, fw, f, d[:, 0], roll
def matrix(P, fw, roll):
    z = -fw; x = np.cross([0, 0, 1.], z); x /= np.linalg.norm(x, axis=1, keepdims=True); y = np.cross(z, x); c, s = np.cos(roll)[:, None], np.sin(roll)[:, None]; X_ = x*c+y*s; Y_ = -x*s+y*c
    m = np.zeros((len(P), 4, 4)); m[:, :3, 0] = X_; m[:, :3, 1] = Y_; m[:, :3, 2] = z; m[:, :3, 3] = P; m[:, 3, 3] = 1; return m
