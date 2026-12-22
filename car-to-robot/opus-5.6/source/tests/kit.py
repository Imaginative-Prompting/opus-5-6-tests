import sys, numpy as np, json; sys.path.insert(0, 'src')
import mech as M, prim as P, carparts as cp, shapely.geometry as sg, time
t0 = time.time(); X = {}
X['barrel'] = M.barrel(.7, .06); X['rod'] = M.mv(M.rod(.6, .035), None, (0, 0, -.5)); X['damper'] = M.mv(M.damper(.8, .07), None, (.35, 0, 0))
X['gear'] = M.mv(M.gear(28, .014, .05, .35, 6), P.rot('x', np.pi/2), (.8, 0, -.25)); X['drum'] = M.mv(M.drum(.2, .34, 1, 40), P.rot('x', np.pi/2), (1.35, 0, -.25)); X['motor'] = M.mv(M.motor(.1, .3), P.rot('x', -np.pi/2), (.85, .1, -.65))
a, b = M.turbine(.24, .16); q = P.rot('x', np.pi/2); X['turb'] = M.mv(a, q, (1.4, 0, -.85)); X['turb2'] = M.mv(b, q, (1.4, 0, -.85))
X['truss'] = M.mv(M.truss(.9, .2, .03), None, (1.95, 0, 0)); X['block'] = M.mv(M.block(.25, .22, .5, 3), P.rot('z', -.9), (2.35, 0, -.3)); X['vert'] = M.mv(M.vertebra(.34, .16, .22), P.rot('z', -1.2), (2.35, 0, -.85))
for i in range(6):
    o = M.chamfer_poly(sg.box(-.13, -.35, .13, .35), .05, np.random.default_rng(i)); p = M.plate(o, .035, i, 3); fn = lambda V: M.curl(V, 0, .22) if i % 2 else M.fold(V, 0, .04, .6, .02)
    p = M.warp(p, fn); V = np.stack([p[0][:, 0], -p[0][:, 2], p[0][:, 1]], 1); X[f'plate{i}'] = (V+[2.85+i*.32, 0, -.4], p[1], p[2])
X['hose'] = M.hose([(0, 0, -1.1), (.4, -.1, -1.0), (.8, .1, -1.15), (1.2, 0, -1.05)], .022, 1); X['hose2'] = M.hose([(0, 0, -1.25), (.4, .1, -1.2), (.8, -.1, -1.3), (1.2, 0, -1.2)], .02, 2, ribs=True)
for k, v in X.items(): V, F, N, m = M.finish(v); cp.put(k, V, F, N, m, M.MATS, mir=False); print(k, sum(len(f) for f in F), end=' | ')
cp.save('work/kit.npz'); print('\n', round(time.time()-t0, 1), 's')
