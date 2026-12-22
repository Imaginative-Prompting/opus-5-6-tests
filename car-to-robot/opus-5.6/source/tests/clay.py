import sys, time, numpy as np
sys.path.insert(0, 'src')
import carshape as cs, mesher as ms
t0 = time.time()
h = float(sys.argv[1]) if len(sys.argv) > 1 else .016
v, t = ms.extract(cs.lower, (-2.4, -.02, .05), (2.42, 1.08, 1.02), h)
g = cs.green(*v.T)
v, t, _ = ms.clip(v, t, -g)
for ax, rz, ra in ((cs.FAX, cs.FR+.01, cs.FARCH), (cs.RAX, cs.RR+.01, cs.RARCH)):
    v, t, _ = ms.clip(v, t, np.where(v[:, 1] > .5, ra-np.hypot(v[:, 0]-ax, v[:, 2]-rz), -1))
n = cs.normals(cs.lower, v)
print('lower', len(v), len(t), time.time()-t0)
v2, t2 = ms.extract(cs.green, (-2.4, -.02, .70), (1.4, 1.0, 1.2), h)
l = cs.lower(*v2.T)
v2, t2, _ = ms.clip(v2, t2, -l)
n2 = cs.normals(cs.green, v2)
print('green', len(v2), len(t2), time.time()-t0)
np.savez('work/clay.npz', v=v, t=t, n=n, v2=v2, t2=t2, n2=n2)
