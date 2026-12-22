"""which part is at a pixel? usage: pick.py frame x y [w h] : lists parts whose sampled vertices project nearest, sorted by depth"""
import sys, json, numpy as np; sys.path.insert(0, 'src')
import xform as X
f, px, py = int(sys.argv[1]), float(sys.argv[2]), float(sys.argv[3]); w, h = (float(a) for a in sys.argv[4:6]) if len(sys.argv) > 5 else (1280., 720.)
A = np.load('work/anim.npz'); M = json.load(open('work/anim.json')); C = np.load('work/cam.npz'); Z = {k: np.load(f'work/{k}.npz') for k in ('car', 'fit', 'mech', 'wheels')}; F = A['f']; i = np.searchsorted(F, f); j = np.searchsorted(C['f'], f)
Q, P, S, VI = A['q'][:, i], A['p'][:, i], A['s'][:, i], A['v'][:, i]
m = np.eye(4); m[:3, :3] = X.unquat(C['Q'][j][None])[0]; m[:3, 3] = C['P'][j]; V = np.linalg.inv(m); L = C['lens'][j]/36*w; R = []; cache = {}
for k, (n, o) in enumerate(zip(M['names'], M['obj'])):
    if not VI[k]: continue
    me = o['mesh']
    if me not in cache: z = Z[next(q for q in Z if me+'/v' in Z[q].files)]; v = z[me+'/v']; cache[me] = v[np.random.default_rng(0).permutation(len(v))[:1500]]
    p = (cache[me]*S[k]*([1, -1, 1] if o['mir'] else [1, 1, 1]))@X.unquat(Q[k][None])[0].T+P[k]; p = p@V[:3, :3].T+V[:3, 3]; d = -p[:, 2]; ok = d > .1
    if not ok.any(): continue
    x = p[ok, 0]/d[ok]*L+w/2; y = h/2-p[ok, 1]/d[ok]*L; r = np.hypot(x-px, y-py); q = r.argmin(); R.append((r[q], d[ok][q], n))
R.sort(); print('\n'.join(f'{r:6.1f}px depth {d:5.2f}  {n}' for r, d, n in sorted([q for q in R if q[0] < 14], key=lambda a: a[1])[:9]))
