"""screen-space bounds of the actor per frame, in units of half-frame (|1| = edge). usage: framing.py f0 f1 step"""
import sys, json, numpy as np; sys.path.insert(0, 'src')
import xform as X, film
A = np.load('work/anim.npz'); M = json.load(open('work/anim.json')); C = np.load('work/cam.npz'); R = {}
for f in ('car', 'fit', 'mech', 'wheels'):
    z = np.load(f'work/{f}.npz')
    for k in z.files:
        if k.endswith('/v'): v = z[k]; a, b = v.min(0), v.max(0); R[k[:-2]] = np.array([[x, y, w] for x in (a[0], b[0]) for y in (a[1], b[1]) for w in (a[2], b[2])])
f0, f1, st = map(int, sys.argv[1:4])
def bounds(f, sel=None):
    i = np.searchsorted(A['f'], f); j = np.searchsorted(C['f'], f); m = np.eye(4); m[:3, :3] = X.unquat(C['Q'][j][None])[0]; m[:3, 3] = C['P'][j]; V = np.linalg.inv(m); L = C['lens'][j]/18.0; P = []
    for k, (n, o) in enumerate(zip(M['names'], M['obj'])):
        if not A['v'][k, i] or (sel and not sel(n)): continue
        c = R[o['mesh']]*A['s'][k, i]*([1, -1, 1] if o['mir'] else [1, 1, 1]); P.append(c@X.unquat(A['q'][k, i][None])[0].T+A['p'][k, i])
    P = np.concatenate(P)@V[:3, :3].T+V[:3, 3]; d = -P[:, 2]; ok = d > .1; return P[ok, 0]/d[ok]*L, P[ok, 1]/d[ok]*L*16/9, d[ok]
if __name__ == '__main__':
    print('frame  tau   left  right  bottom top   | head x,y   dist  lens')
    for f in range(f0, f1+1, st):
        x, y, d = bounds(f); q = lambda a: np.percentile(a, [1, 99]); hx, hy, hd = bounds(f, lambda n: n.startswith('hd_')) if A['v'][[i for i, n in enumerate(M['names']) if n.startswith('hd_')][0], np.searchsorted(A['f'], f)] else (np.zeros(1),)*3
        a, b = q(x); c, e = q(y); print(f"{f:4d} {float(film.story(f/24)):6.2f}  {a:5.2f} {b:5.2f}   {c:5.2f} {e:5.2f}  | {hx.mean():5.2f} {hy.mean():5.2f}  {d.min():4.1f}-{d.max():4.1f} {C['lens'][np.searchsorted(C['f'], f)]:.0f}")
