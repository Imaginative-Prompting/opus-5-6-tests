"""numbers on the choreography: foot slide while planted, body speed/accel spikes, big parts under the road, object jumps between frames"""
import sys, json, numpy as np; sys.path.insert(0, 'src'); import film, xform as X
A = np.load('work/anim.npz'); M = json.load(open('work/anim.json')); f, tau = A['f'], A['tau']; P, V, S = A['p'], A['v'], A['s']; n = M['names']
dt = np.diff(tau)
for b, iv in (('foot.R', [(3.96, 5.28), (6.21, 7.50), (8.41, 11.5)]), ('foot.L', [(2.7, 6.36), (7.39, 11.5)])):
    B = A['B/'+b][:, :3, 3]
    for a, e in iv: k = (tau > a) & (tau < e); print(b, a, e, 'slide', np.round(np.ptp(B[k], axis=0), 4))
for b in ('pelvis', 'chest', 'head', 'hand.L', 'hand.R'):
    p = A['B/'+b][:, :3, 3]; v = np.diff(p, axis=0)*24; a = np.linalg.norm(np.diff(v, axis=0), axis=1)*24; k = np.argsort(-a)[:4]; print(b, 'largest screen accel', [(int(f[i+1]), round(float(tau[i+1]), 2), round(float(a[i]), 1)) for i in k])
car = film.xpos(tau); J = np.linalg.norm(np.diff(P-np.stack([car, 0*car, 0*car], 1)[None], axis=1), axis=2)*(V[:, 1:] & V[:, :-1]); sc = J.max(1); k = np.argsort(-sc)[:12]; print('fastest parts (m/frame rel. to car):', [(n[i], round(float(sc[i]), 2), int(f[J[i].argmax()]), round(float(tau[J[i].argmax()]), 2)) for i in k])
low = [(n[i], round(float((P[i, :, 2]).min()), 2), int(f[P[i, :, 2].argmin()])) for i in range(len(n)) if P[i, :, 2].min() < -.05 and M['obj'][i]['src'] != 'car']; print('origins under the road:', low[:14], len(low))
