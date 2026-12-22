"""CPU motion preview, no render queue: z-buffer rasteriser with sun, sky, contact shadow.  previz.py f0 f1 step w outdir [side=az,el,dist]"""
import numpy as np, json, sys, os, time, cv2
from numba import njit
import film, xform as X
COL = dict(paint=(.86, .23, .05), inner=(.10, .10, .11), carbon=(.05, .05, .055), black=(.05, .05, .05), gloss=(.04, .04, .045), glass=(.10, .13, .16), lens=(.6, .65, .7), rubber=(.05, .05, .05), rim=(.12, .12, .13), gun=(.26, .265, .28), edge=(.62, .61, .58), steel=(.50, .49, .47), dark=(.085, .085, .09), brass=(.60, .40, .16), glow=(.5, .9, 1.4), cable=(.07, .07, .07), led=(1.6, 1.7, 1.8), proj=(1.6, 1.7, 1.8), eyecore=(1.2, 1.8, 2.2), eyering=(.4, 1., 2.), red=(1.8, .1, .05), chrome=(.8, .8, .8), taillens=(.5, .05, .04), caliper=(.8, .5, .05))
def load():
    M = {}
    for f in ('car', 'fit', 'mech', 'wheels'):
        z = np.load(f'work/{f}.npz'); J = json.load(open(f'work/{f}.json'))
        for k, me in J.items():
            v = z[k+'/v'].astype(np.float32); t, q = z[k+'/t'], z[k+'/q']; m = z[k+'/m']; T = [t.reshape(-1, 3)]; mt = [m[:len(t)]]
            if len(q): T += [q[:, [0, 1, 2]], q[:, [0, 2, 3]]]; mt += [m[len(t):]]*2
            M[(f, k)] = (v, np.concatenate(T).astype(np.int32), np.array([COL.get(x, (.3, .3, .3)) for x in me['mats']], np.float32)[np.concatenate(mt).astype(int)])
        if f == 'fit':
            for k in J: M[('car', k)] = M[(f, k)]
    return M
@njit(fastmath=True, cache=True)
def tri(V, W, T, C, Z, I, w, h, sun, S, sx0, sy0, sh, D, idn):
    """V: camera space, W: world"""
    for i in range(len(T)):
        a, b, c = T[i]; za, zb, zc = -V[a, 2], -V[b, 2], -V[c, 2]
        ux, uy, uz = W[b, 0]-W[a, 0], W[b, 1]-W[a, 1], W[b, 2]-W[a, 2]; vx, vy, vz = W[c, 0]-W[a, 0], W[c, 1]-W[a, 1], W[c, 2]-W[a, 2]
        gx = (W[a, 0]+W[b, 0]+W[c, 0])/3; gy = (W[a, 1]+W[b, 1]+W[c, 1])/3; gz = (W[a, 2]+W[b, 2]+W[c, 2])/3
        if gz > 0:
            ix = int((gx-gz*.25-sx0)/sh); iy = int((gy-gz*.10-sy0)/sh)
            if 0 <= ix < S.shape[0] and 0 <= iy < S.shape[1]: S[ix, iy] = 1.
        if za < .06 or zb < .06 or zc < .06: continue
        x0, y0, x1, y1, x2, y2 = V[a, 0]/za, V[a, 1]/za, V[b, 0]/zb, V[b, 1]/zb, V[c, 0]/zc, V[c, 1]/zc
        lx = max(0, int(np.floor(min(x0, x1, x2)))); hx = min(w-1, int(np.ceil(max(x0, x1, x2)))); ly = max(0, int(np.floor(min(y0, y1, y2)))); hy = min(h-1, int(np.ceil(max(y0, y1, y2))))
        if lx > hx or ly > hy: continue
        ar = (x1-x0)*(y2-y0)-(x2-x0)*(y1-y0)
        if abs(ar) < 1e-9: continue
        nx, ny, nz = uy*vz-uz*vy, uz*vx-ux*vz, ux*vy-uy*vx; l = (nx*nx+ny*ny+nz*nz)**.5
        if l < 1e-14: continue
        nx, ny, nz = nx/l, ny/l, nz/l
        if ar > 0: nx, ny, nz = -nx, -ny, -nz
        d = max(0., nx*sun[0]+ny*sun[1]+nz*sun[2]); s = .30+.28*nz+.10*abs(ny)+.95*d; r = C[i, 0]*s*(1+.25*d); g = C[i, 1]*s; bb = C[i, 2]*s*(1.08-.25*d)
        for y in range(ly, hy+1):
            for x in range(lx, hx+1):
                px, py = x+.5, y+.5; w0 = ((x1-px)*(y2-py)-(x2-px)*(y1-py))/ar; w1 = ((x2-px)*(y0-py)-(x0-px)*(y2-py))/ar; w2 = 1-w0-w1
                if w0 < -.001 or w1 < -.001 or w2 < -.001: continue
                z = 1/(w0/za+w1/zb+w2/zc)
                if z < Z[y, x]: Z[y, x] = z; I[y, x, 0] = r; I[y, x, 1] = g; I[y, x, 2] = bb; D[y, x] = idn
def frame(f, A, J, M, w, view=None, pick=None):
    ss = 2; W_, H_ = w*ss, w*9//16*ss; F = A['f']; i = np.searchsorted(F, f); C = np.load('work/cam.npz'); j = np.searchsorted(C['f'], f); P, R, L = C['P'][j].astype(np.float32), X.unquat(C['Q'][j][None])[0].astype(np.float32), float(C['lens'][j])
    if view:                                                       # free camera around the robot: azimuth from its front, elevation, distance, look height
        az, el, di, lz = view; c = A['B/pelvis'][i][:3, 3]; a = np.radians(az); P = np.array([c[0]-np.cos(a)*di, c[1]+np.sin(a)*di, lz+np.sin(np.radians(el))*di], np.float32); z = P-np.array([c[0], c[1], lz]); z /= np.linalg.norm(z); x = np.cross([0, 0, 1.], z); x /= np.linalg.norm(x); R = np.stack([x, np.cross(z, x), z], 1).astype(np.float32); L = 40.
    k = L/36*W_; Z = np.full((H_, W_), 1e9, np.float32); I = np.zeros((H_, W_, 3), np.float32); D = np.full((H_, W_), -1, np.int32); sun = np.array([np.cos(.16)*np.cos(.84), np.cos(.16)*np.sin(.84), np.sin(.16)], np.float32); S = np.zeros((900, 500), np.float32); cx = float(A['B/pelvis'][i][0, 3]); x0, y0 = cx-9, -5.
    q, p, s, v = A['q'][:, i], A['p'][:, i], A['s'][:, i], A['v'][:, i]
    for n, o in enumerate(J['obj']):
        if not v[n]: continue
        V, T, c = M[(o['src'], o['mesh'])]; m = X.unquat(q[n][None])[0].astype(np.float32); sc = s[n]*np.array([1, -1 if o['mir'] else 1, 1], np.float32); W = (V*sc)@m.T+p[n]; U = (W-P)@R; U[:, 0] = U[:, 0]*k+U[:, 2]*-W_/2; U[:, 1] = -U[:, 1]*k+U[:, 2]*-H_/2; c = np.broadcast_to(np.array(COL[o['mat']], np.float32), c.shape) if o['mat'] in COL else c; tri(U.astype(np.float32), W.astype(np.float32), T, np.ascontiguousarray(c), Z, I, W_, H_, sun, S, x0, y0, .02, D, n)
    if pick is not None: return [(J['names'][D[int(y*ss), int(x*ss)]] if D[int(y*ss), int(x*ss)] >= 0 else '-') for x, y in pick]
    yy, xx = np.mgrid[0:H_, 0:W_].astype(np.float32); d = np.stack([(xx+.5-W_/2)/k, -(yy+.5-H_/2)/k, -np.ones_like(xx)], -1)@R.T; t = np.where(d[..., 2] < -1e-4, -P[2]/np.minimum(d[..., 2], -1e-4), 1e9); G = P+d*t[..., None]; bg = np.where((d[..., 2:3] > 0), np.array([.55, .62, .72])*(1.0-.5*np.clip(d[..., 2:3]*1.2, 0, 1)), 0).astype(np.float32)
    S = cv2.GaussianBlur(S, (0, 0), 1.6); S = np.clip(S*2.2, 0, 1); gx, gy = ((G[..., 0]-x0)/.02).astype(np.float32), ((G[..., 1]-y0)/.02).astype(np.float32); shd = cv2.remap(S, gy, gx, cv2.INTER_LINEAR, borderValue=0); line = ((np.abs(np.abs(G[..., 1])-.15) < .06) | ((np.abs(np.abs(G[..., 1])-3.6) < .07) & (np.mod(G[..., 0], 9) < 3))); road = np.where(line[..., None], .55, .20+.02*(np.mod(np.floor(G[..., 0]), 2)[..., None]))*(1-.72*shd[..., None]); road = np.where(np.abs(G[..., 1:2]) > 12.3, .42, road); fog = np.clip(t/400, 0, 1)[..., None]; road = road*(1-fog)+np.array([.6, .6, .62])*fog
    on = (t < 1e8) & (t < Z); img = np.where((Z < 1e8)[..., None], I, bg); img[on] = road[on]; img = cv2.resize(img.astype(np.float32), (w, w*9//16), interpolation=cv2.INTER_AREA); img = np.clip(img, 0, None); img = np.clip(img/(1+.25*img)*1.15, 0, 1)**(1/2.0)
    out = (img*255).astype(np.uint8)[..., ::-1].copy(); cv2.putText(out, f'{f}  t{float(A["tau"][i]):.2f}', (8, 18), 0, .5, (255, 255, 255), 1); return out
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if '=' not in x]; o = dict(x.split('=') for x in sys.argv[1:] if '=' in x); fr = [int(x) for x in a[0].split(',')] if ',' in a[0] else range(int(a[0]), int(a[1])+1, int(a[2])); w = int(a[3]); os.makedirs(a[4], exist_ok=True); t = time.time(); z = np.load('work/anim.npz'); A = {k: z[k] for k in ('f', 'tau', 'q', 'p', 's', 'v', 'B/pelvis')}; J = json.load(open('work/anim.json')); M = load(); t1 = time.time(); view = [float(x) for x in o['side'].split(',')] if 'side' in o else None; n = 0
    if 'pick' in o: print(frame(fr[0], A, J, M, w, view, [tuple(float(v) for v in q.split(',')) for q in o['pick'].split('/')])); sys.exit()
    for f in fr: cv2.imwrite(f'{a[4]}/f_{f:04d}.jpg', frame(f, A, J, M, w, view), [1, 88]); n += 1
    print(n, 'frames', round((time.time()-t1)/max(n, 1), 2), 's each, load', round(t1-t, 1))
