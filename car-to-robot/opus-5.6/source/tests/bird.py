"""fast check of the drops/sparks from the film camera: projected points per frame -> /tmp/refs03/drops.png"""
import numpy as np, sys, cv2, film; import xform as X
z = np.load('work/fx.npz'); C = np.load('work/cam.npz'); ims = []
for f in map(int, sys.argv[1:]):
    i = np.searchsorted(C['f'], f); P, R, L = C['P'][i], X.unquat(C['Q'][i][None])[0], float(C['lens'][i]); im = np.zeros((360, 640, 3), np.float32)
    for k, col in (('d', (1, .8, .55)), ('s', (.2, .5, 1.))):
        q = z.get(f'{k}{f}')
        if q is None or not len(q): continue
        a, b = ((q[:, j:j+3]-P)@R for j in (0, 3)); ok = (a[:, 2] < -.4) & (b[:, 2] < -.4); a, b = a[ok], b[ok]; pr = lambda v: np.stack([v[:, 0]/-v[:, 2]*L/36*640+320, 180-v[:, 1]/-v[:, 2]*L/36*640], 1)
        for u, v in zip(pr(a), pr(b)): cv2.line(im, tuple(int(c) for c in np.clip(u, -2000, 2000)), tuple(int(c) for c in np.clip(v, -2000, 2000)), col, 1, cv2.LINE_AA)
    im = np.clip(im*255, 0, 255).astype(np.uint8); cv2.putText(im, f'{f} n={len(z[f"d{f}"])}', (6, 16), 0, .45, (0, 255, 0), 1); ims.append(im)
n = 3; rows = [np.hstack(ims[i:i+n]+[np.zeros_like(ims[0])]*(n-len(ims[i:i+n]))) for i in range(0, len(ims), n)]; cv2.imwrite('/tmp/refs03/drops.png', np.vstack(rows))
