"""frame-to-frame stability of finished frames: motion-compensated residual (median flow) per frame -> spikes show pops/flicker.   flicker.py pngdir f0 f1"""
import sys, cv2, numpy as np, os
d, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); cv2.setNumThreads(3); P = None; R = []
fl = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST)
for f in range(a, b+1):
    p = f'{d}/f_{f:04d}.png'
    if not os.path.exists(p): P = None; continue
    g = cv2.GaussianBlur(cv2.resize(cv2.imread(p, 0), (640, 360), interpolation=cv2.INTER_AREA), (0, 0), 1.0)
    if P is not None:
        w = fl.calc(g, P, None); y, x = np.mgrid[0:360, 0:640].astype(np.float32); q = cv2.remap(P, x+w[..., 0], y+w[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); e = np.abs(g.astype(np.float32)-q); R.append((f, float(e.mean()), float(np.percentile(e, 99)), float(g.mean())))
    P = g
R = np.array(R); m = np.array([np.median(R[max(0, i-6):i+7, 1]) for i in range(len(R))]); s = R[:, 1]/m; print('frames', len(R), 'mean residual', R[:, 1].mean().round(2), 'levels'); print('spikes >1.6x:', [(int(R[i, 0]), round(float(s[i]), 2)) for i in np.nonzero(s > 1.6)[0]]); db = np.diff(R[:, 3]); print('exposure steps >1.2:', [(int(R[i+1, 0]), round(float(db[i]), 1)) for i in np.nonzero(np.abs(db) > 1.2)[0]])
