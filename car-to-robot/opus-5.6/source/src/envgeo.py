"""bridge geometry (system python) -> work/env.npz + work/env.json"""
import numpy as np, json
import prim as P
PYL = [-568, -248, 72, 392, 712, 1032]
OUT = {}; MAT = {}
def put(name, V, F, N, mat):
    F = F if isinstance(F, (list, tuple)) and np.ndim(F[0]) == 2 else [F]; OUT[name+'/v'] = np.asarray(V, np.float32); OUT[name+'/n'] = np.asarray(N, np.float32)
    OUT[name+'/t'] = np.concatenate([np.asarray(f, np.int32) for f in F if len(f) and f.shape[1] == 3] or [np.zeros((0, 3), np.int32)]); OUT[name+'/q'] = np.concatenate([np.asarray(f, np.int32) for f in F if len(f) and f.shape[1] == 4] or [np.zeros((0, 4), np.int32)]); MAT[name] = mat
def inst_line(name, V, F, mat, mats_, ang=30):
    """one mesh object from many transformed copies"""
    n = len(mats_); k = len(V); VV = np.concatenate([V@m[:3, :3].T+m[:3, 3] for m in mats_]); FF = [np.concatenate([f+i*k for i in range(n)]) for f in F if len(f)]; VV, FF, N = P.split_normals(VV, FF, ang); put(name, VV, FF, N, mat)
def TT(x, y, z, flip=False): m = np.eye(4); m[:3, 3] = (x, y, z); m[1, 1] = -1 if flip else 1; return m
def flipf(F): return [f[:, ::-1] for f in F]
def build(x0=-560, x1=1050):
    # parapets: jersey profile in 4 m lengths
    pr = np.array([(12.02, 0), (12.02, .08), (12.20, .32), (12.27, .86), (12.31, .90), (12.52, .90), (12.56, .86), (12.62, 0)]); xs = np.arange(x0, x1, 4.0); a = np.stack([np.zeros(8), pr[:, 0], pr[:, 1]], 1); b = a+[3.975, 0, 0]; V = np.concatenate([a, b]); i = np.arange(7); Q = np.stack([i, i+1, i+9, i+8], 1); cap = np.array([[0, 7, 6, 1], [1, 6, 5, 2], [2, 5, 4, 3]]); Q = np.concatenate([Q[:, ::-1], cap[:, ::-1]*1, cap+8])
    for s in (0, 1): inst_line(f'para{s}', V if not s else V*[1, -1, 1], [Q if not s else Q[:, ::-1]], 'concrete', [TT(x, 0, 0) for x in xs])
    # rail posts, tubes
    post = P.join(P.box(0, 12.42, 1.13, .07, .10, .46, .008), P.box(0, 12.42, .915, .20, .20, .03, .005)); px = np.arange(x0, x1, 2.0)
    for s in (1, -1):
        Vp = post[0]*[1, s, 1]; Fp = post[1] if s > 0 else flipf(post[1]); inst_line(f'post{s}', Vp, Fp, 'rail', [TT(x, 0, 0) for x in px])
        for z, r in ((1.12, .036), (1.36, .050)): V1, F1 = P.tube([(x0, s*12.42, z), (x1, s*12.42, z)], r, 14); V1, F1, N1 = P.split_normals(V1, F1, 60); put(f'tube{s}{z}', V1, F1, N1, 'rail')
    # lamp posts every 32 m
    ps = []; V1, F1 = P.lathe([(.001, 0), (.16, 0), (.16, .05), (.115, .06), (.105, .9), (.095, .92), (.055, 9.6), (.001, 9.62)][::-1], 20, 'z'); ps.append((V1, F1)); arm = np.array([(0, 0, 9.3), (0, -.25, 9.75), (0, -.9, 10.05), (0, -1.9, 10.18), (0, -2.5, 10.2)]); ps.append(P.tube(arm, .042, 12)); ps.append(P.box(0, -2.95, 10.19, .30, .95, .085, .02)); lamp = P.join(*ps); lx = np.arange(x0+8, x1, 32.0); led = P.box(0, -2.98, 10.140, .20, .70, .012)
    lxs = {1: np.where(lx == 24, 20., lx), -1: lx}     # the lamp behind the head reveal stands 4 m further back so it clears the robot's head
    for s in (1, -1): f = (lambda F: F) if s > 0 else flipf; inst_line(f'lamp{s}', lamp[0]*[1, s, 1], f(lamp[1]), 'rail', [TT(x, s*12.95, .0) for x in lxs[s]]); inst_line(f'led{s}', led[0]*[1, s, 1], f(led[1]), 'lampled', [TT(x, s*12.95, .0) for x in lxs[s]])
    # outer girder edge + anchor blocks
    for s in (1, -1): V1, F1 = P.box((x0+x1)/2, s*13.55, -.42, x1-x0, 1.9, .8, .04); V1, F1, N1 = P.split_normals(V1, F1); put(f'gird{s}', V1, F1, N1, 'concrete')
    # pylons + stays
    for px_ in PYL:
        def leg(p0, p1, w0, w1):
            c = np.array([(-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5)]); ch = .10; pr_ = np.array([(-.5+ch, -.5), (.5-ch, -.5), (.5, -.5+ch), (.5, .5-ch), (.5-ch, .5), (-.5+ch, .5), (-.5, .5-ch), (-.5, -.5+ch)]); V = np.concatenate([np.column_stack([p[0]+pr_[:, 0]*w[0], p[1]+pr_[:, 1]*w[1], np.full(8, p[2])]) for p, w in ((p0, w0), (p1, w1))]); i = np.arange(8); j = (i+1) % 8; return V, [np.stack([i, j, j+8, i+8], 1), np.array([[8, 9, 10, 11], [8, 11, 12, 15], [12, 13, 14, 15]])]
        L = [leg((px_, s*17.8, -60), (px_, s*2.4, 82), (7.5, 4.2), (5.2, 3.4)) for s in (1, -1)]+[leg((px_, 0, 78), (px_, 0, 126), (5.2, 6.4), (4.0, 4.4)), leg((px_, 0, 126), (px_, 0, 128.5), (3.0, 3.2), (2.6, 2.8))]; V1, F1 = P.box(px_, 0, -4.2, 5.0, 33, 3.4, .3); L.append((V1, F1)); V1, F1, _ = P.join(*L); V1, F1, N1 = P.split_normals(V1, F1, 20); put(f'pyl{px_}', V1, F1, N1, 'pylon')
        T = []; Sl = []
        for k in range(12):
            for sx in (1, -1):
                for s in (1, -1):
                    A = np.array([px_+sx*(20+12.0*k), s*13.75, .1]); B = np.array([px_+sx*1.8, s*1.6, 84+3.2*k]); T.append(P.tube([A, B], .088, 12)); d = (B-A)/np.linalg.norm(B-A); Sl.append(P.tube([A-d*.6, A+d*2.4], .155, 16)); Sl.append(P.tube([A+d*2.35, A+d*2.55], .185, 16)); Sl.append((P.box(A[0], A[1], .12, .75, .60, .50, .03)))
        V1, F1, _ = P.join(*T); V1, F1, N1 = P.split_normals(V1, F1, 60); put(f'stays{px_}', V1, F1, N1, 'stay'); V1, F1, _ = P.join(*Sl); V1, F1, N1 = P.split_normals(V1, F1, 40); put(f'sleeve{px_}', V1, F1, N1, 'sleeve')
    V1, F1 = P.box(0, 0, 129.2, .7, .7, .7, .1); inst_line('beacon', V1, F1, 'beacon', [TT(x, 0, 0) for x in PYL])
    # sign gantries the car has just passed
    for gx in (-120, 232): 
        ms_ = [P.box(gx, s*12.95, 3.6, .30, .30, 7.2, .03) for s in (1, -1)]+[P.box(gx, 0, z, .16, 25.9, .16, .02) for z in (6.4, 7.3)]+[P.box(gx, y, 6.85, .08, .08, .9) for y in np.arange(-12, 12.1, 1.5)]; V1, F1, _ = P.join(*ms_); V1, F1, N1 = P.split_normals(V1, F1); put(f'gan{gx}', V1, F1, N1, 'rail')
        V1, F1, _ = P.join(P.box(gx-.14, -5.4, 6.9, .06, 5.6, 2.3, .02), P.box(gx-.14, -10.0, 6.9, .06, 2.6, 2.3, .02)); V1, F1, N1 = P.split_normals(V1, F1); put(f'sgn{gx}', V1, F1, N1, 'sign')
    # expansion joints + drains + lane studs
    V1, F1 = P.box(0, 0, .004, .34, 24.0, .010, .002); inst_line('joint', V1, F1, 'rail', [TT(x, 0, 0) for x in np.arange(-440, 900, 80.)+32]); V1, F1, _ = P.join(*[P.box(0, .036*i, .006, .55, .016, .012, .002) for i in range(-6, 7)], P.box(0, 0, .002, .60, .52, .006)); inst_line('drain', V1, F1, 'gant', [TT(x, s*11.72, 0) for x in np.arange(-552, 1000, 16.) for s in (1, -1)])
    V1, F1 = P.hull([(-.05, -.05, 0), (.05, -.05, 0), (.05, .05, 0), (-.05, .05, 0), (-.03, -.04, .017), (.03, -.04, .017), (.03, .04, .017), (-.03, .04, .017)]); inst_line('studs', V1, F1, 'stud', [TT(x+8.2, y, 0) for x in np.arange(-600, 400, 12.) for y in (3.6, -3.6, 7.2, -7.2)])

if __name__ == '__main__':
    build(); np.savez('work/env.npz', **OUT); json.dump(MAT, open('work/env.json', 'w')); print(len(MAT), 'meshes', sum(len(v) for k, v in OUT.items() if k.endswith('/v')), 'verts')
