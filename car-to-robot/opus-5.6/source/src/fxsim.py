"""effects simulated in story time (system python, numba): smoke/spray/dust density grids, sparks, rubble, contact tracks.
usage: fxsim.py [particles] [vol f0 f1]   -> work/fx.npz , work/fx/vol_####.npz"""
import numpy as np, sys, os, json, time
import film, anim
from numba import njit, prange
RNG = np.random.default_rng(77)
DT = 1/240.
TF = np.arange(film.T_START-1.6, film.T_END+.02, DT)
def kin():
    """dense kinematics of everything that touches the road"""
    B, _ = anim.skeleton(TF); K = {}
    def pt(b, p): return (B[b]@np.r_[p, 1])[:, :3]
    for s in 'LR':
        K['foot'+s] = pt('foot.'+s, (.15, 0, -.50)); K['toe'+s] = pt('foot.'+s, (.70, 0, -.48)); K['heel'+s] = pt('foot.'+s, (-.40, 0, -.48))
    K['handR'] = pt('hand.R', (.0, .0, -.62)); C = film.cframe(TF); Bd = C@film.body(TF); K['C'] = C; K['B'] = B
    for n, x, y in (('FL', 1.38, .84), ('FR', 1.38, -.84), ('RL', -1.32, .84), ('RR', -1.32, -.84)): K['w'+n] = (C@np.array([x, y, .02, 1.]))[:, :3]
    return K
def at(A, t): return np.stack([np.interp(t, TF, A[:, i]) for i in range(A.shape[1])], -1)
def vel(A): return np.gradient(A, DT, axis=0)
CONTACT = dict(footR=[(.60, 3.02)], footL=[(.72, 1.14), (1.66, 6.38)], handR=[(1.25, 2.74)])
IMPACT = [(.60, 'footR', .45), (.72, 'footL', .40), (1.25, 'handR', 1.0), (1.66, 'footL', .75), (6.20, 'footR', 1.25), (7.38, 'footL', 1.25), (8.40, 'footR', .75)]
# ------------------------------------------------------------------ smoke puffs
def noise_vec(n=48, seed=3):
    """periodic divergence-free velocity field, unit rms"""
    r = np.random.default_rng(seed); k = np.fft.fftfreq(n, 1/n); KX, KY, KZ = np.meshgrid(k, k, k, indexing='ij'); K2 = KX**2+KY**2+KZ**2; K2[0, 0, 0] = 1; amp = np.where((K2 > .5) & (K2 < (n/3)**2), K2**(-1.25), 0)
    A = [np.fft.fftn(r.normal(size=(n, n, n)))*amp for _ in range(3)]; U = [1j*(KY*A[2]-KZ*A[1]), 1j*(KZ*A[0]-KX*A[2]), 1j*(KX*A[1]-KY*A[0])]; u = np.stack([np.fft.ifftn(q).real for q in U], -1); return (u/u.std()).astype(np.float32)
def noise_tex(n=96, seed=9):
    """tileable billowy detail 0..1"""
    r = np.random.default_rng(seed); out = np.zeros((n, n, n), np.float32); g = (np.indices((n, n, n))+.5)/n; from scipy.spatial import cKDTree
    for c, a in ((5, .55), (10, .30), (20, .15)):
        p = r.random((c**3, 3)); q = (np.stack(np.meshgrid(*[np.arange(c)]*3, indexing='ij'), -1).reshape(-1, 3)+p)/c; q = np.concatenate([q+np.array(o) for o in np.ndindex(3, 3, 3)])-1; q = q[((q > -.35) & (q < 1.35)).all(1)]
        d = cKDTree(q).query(g.reshape(3, -1).T, workers=6)[0].reshape(n, n, n)*c; out += a*np.clip(1-d*1.05, 0, 1)
    return ((out-out.min())/np.ptp(out)).astype(np.float32)
@njit(parallel=True, fastmath=True)
def advect(p, v, k, buoy, turb, age, U, dt, t, wx, wy, wv):
    """three octaves of divergence-free turbulence (trilinear), drag toward the air, the car's wake dragging air along"""
    n = U.shape[0]
    for i in prange(len(p)):
        a0 = a1 = a2 = 0.; decay = turb[i]/(1+1.5*age[i])
        for o in range(3):
            L = (6.0, 1.9, .62)[o]; am = (1.0, .74, .50)[o]; x = p[i, 0]/L*n+t*(.6, 1.7, 3.1)[o]+o*7.3; y = p[i, 1]/L*n-t*(.4, 1.2, 2.3)[o]+o*3.1; z = p[i, 2]/L*n+o*11.7; ix = int(np.floor(x)); iy = int(np.floor(y)); iz = int(np.floor(z)); fx = x-ix; fy = y-iy; fz = z-iz
            for c in range(8):
                dx = c & 1; dy = (c >> 1) & 1; dz = (c >> 2) & 1; w = (fx if dx else 1-fx)*(fy if dy else 1-fy)*(fz if dz else 1-fz)*am; q = U[(ix+dx) % n, (iy+dy) % n, (iz+dz) % n]; a0 += w*q[0]; a1 += w*q[1]; a2 += w*q[2]
        hx = p[i, 0]-wx; hy = p[i, 1]-wy; wk = np.exp(-(hx/2.4)**2-(hy/1.2)**2-(p[i, 2]/1.0)**2)*.50*wv; g = min(1., p[i, 2]/.25+.15); f = min(1., k[i]*dt)
        v[i, 0] += (a0*decay+wk+.45-v[i, 0])*f; v[i, 1] += (a1*decay-.30-v[i, 1])*f; v[i, 2] += (a2*decay*g+buoy[i]-v[i, 2])*f
        p[i, 0] += v[i, 0]*dt; p[i, 1] += v[i, 1]*dt; p[i, 2] += v[i, 2]*dt
        if p[i, 2] < .02: p[i, 2] = .02; v[i, 2] = abs(v[i, 2])*.3
def puffs(K):
    """per-frame particle lists (pos, radius, density, ...)"""
    U = noise_vec(); tau = film.story(np.arange(film.NF)/film.FPS); r = RNG; E = []; X3 = lambda n: r.normal(size=(n, 3)); C = K['C']; f_, l_ = C[:, :3, 0], C[:, :3, 1]; Vc = vel(C[:, :3, 3])
    def burst(t, P, V, r0, gr, de, li, k, bu, tu):
        n = len(t); c = lambda a: np.broadcast_to(np.asarray(a, float), (n,)); E.append(np.column_stack([t, P, V, c(r0), c(gr), c(de), c(li), c(k), c(bu), c(tu)]))
    for w in ('FL', 'FR', 'RL', 'RR'):
        P = K['w'+w]; V = vel(P); sg = 1 if w[1] == 'L' else -1; rear = w[0] == 'R'; roll = (V*f_).sum(1); lat = (V*l_).sum(1); sp = np.linalg.norm(V, axis=1); fade = np.clip((.55-TF)/.3, 0, 1); slip = np.abs(lat)+np.where(rear & (TF > -2.15) & (TF < -.6), np.maximum(0, roll-6)*.6, 0)+np.where(TF > -.4, np.abs(roll)*.25, 0)
        puls = np.clip(1+.38*np.sin(TF*29+3*ord(w[1]))*np.sin(TF*11.3+ord(w[0]))+.18*np.sin(TF*71), .35, 1.7); i = np.repeat(np.arange(len(TF)), r.poisson(DT*620*(1.3 if rear else .8)*np.clip(slip-1.2, 0, 14)*fade*puls)); n = len(i); d = X3(n); u = V[i]/np.maximum(sp[i], 1)[:, None]
        burst(TF[i]+r.random(n)*DT, P[i]-u*(.12+.22*r.random(n))[:, None]+d*[.10, .11, .0]+np.c_[0*i, 0*i, .03+.12*r.random(n)], V[i]*np.clip(.36+.26*d[:, :1], .0, .88)+l_[i]*(np.sign(lat[i])*.5+1.0*d[:, 1])[:, None]+np.c_[.6*X3(n)[:, :2], .3+1.9*r.random(n)**1.7], .030+.045*r.random(n), .17+.24*r.random(n), (.24+.34*r.random(n))*np.interp(TF[i], [-.60, -.32, .55], [1., .34, .26]), .8+2.0*r.random(n)**1.4, 2.0+1.6*r.random(n), .10+.35*r.random(n), 2.6)
        i = np.repeat(np.arange(len(TF)), r.poisson(DT*2500*(1.25 if rear else .75)*np.clip(sp/30, 0, 1.2)**2*fade*(TF < -.3)*np.clip(1+.4*np.sin(TF*23+ord(w[1]))*np.sin(TF*7.1), .3, 2))); n = len(i); d = X3(n)            # wheel spray off the wet deck
        burst(TF[i]+r.random(n)*DT, P[i]-f_[i]*(np.sign(roll[i])*(.28+.14*r.random(n)))[:, None]+l_[i]*(sg*.09*d[:, 0])[:, None]+np.c_[0*i, 0*i, .03+.16*r.random(n)], V[i]*(.46+.17*d[:, 1:2])+l_[i]*(sg*(.6+.9*d[:, 2]))[:, None]+np.c_[0*i, 0*i, .5+1.6*r.random(n)], .020+.030*r.random(n), .15+.17*r.random(n), (.34+.36*r.random(n))*(5.4 if rear else 3.4), .40+.95*r.random(n), 2.6, .0, 2.2)
    for nme, iv in CONTACT.items():
        for a, b in iv:
            P = K[nme]; V = vel(P); sp = np.linalg.norm(V[:, :2], axis=1); i = np.repeat(np.arange(len(TF)), r.poisson(DT*420*np.clip(sp-.4, 0, 14)*(1 if nme != 'handR' else .6)*((TF >= a) & (TF < min(b, 2.6))))); n = len(i); d = X3(n)
            burst(TF[i]+r.random(n)*DT, P[i]*[1, 1, 0]+d*[.20, .19, 0]+[0, 0, .04], V[i]*(.28+.15*d[:, 2:3])+np.c_[-.8*r.random(n), 1.2*d[:, 1], .4+2.0*r.random(n)**1.6], .032+.045*r.random(n), .18+.20*r.random(n), .11+.17*r.random(n), .8+1.6*r.random(n), 2.4, .06, 2.3)
    for t0, nme, a in IMPACT:
        P = at(K[nme], np.array([t0]))[0]; V = at(Vc, np.array([t0]))[0]; n = int(5200*a); an = r.uniform(0, 2*np.pi, n); s = r.gamma(3.2, 1.0, n)*(.75+.45*a); burst(t0+.03*r.random(n)**2, P*[1, 1, 0]+np.c_[np.cos(an)*.30, np.sin(an)*.30, .03+.08*r.random(n)], V*.30+np.c_[np.cos(an)*s, np.sin(an)*s, .2+2.1*r.random(n)**2.2*(.6+.5*a)], .030+.045*r.random(n), .19+.22*r.random(n), (.30+.42*r.random(n))*(.45 if t0 < 1.5 else 1.), .8+1.9*r.random(n), 3.0, .05, 2.5)
    vents = [(1.95, 'chest', (-.2, .75, .55), (0, 1, .5)), (2.12, 'shin', (-.25, .1, -.3), (-1, .3, .3)), (2.30, 'thigh', (-.2, .15, -.4), (-1, .5, .2)), (2.55, 'pelvis', (-.2, .45, .1), (-.4, 1, .1)), (4.42, 'chest', (-.35, .35, 1.05), (-.5, .35, 1)), (4.50, 'farm', (.05, .22, -.3), (.2, 1, .3)), (4.58, 'shin', (-.25, .1, -.3), (-1, .4, .2)), (8.75, 'chest', (-.35, .35, 1.05), (-.4, .4, 1)), (9.95, 'neck', (-.1, .2, .0), (-.3, 1, .4))]
    for t0, b, p, d in vents:
        for s, sg in (('L', 1), ('R', -1)):
            M = K['B'][b+'.'+s if b+'.'+s in K['B'] else b]; d_ = np.array(d, float)*[1, sg, 1]; d_ /= np.linalg.norm(d_); n = 1500; t = t0+.05*(sg < 0)+.36*r.random(n)**1.3; i = np.searchsorted(TF, t); w = (M[i]@np.r_[np.array(p)*[1, sg, 1], 1])[:, :3]; dv = (M[i][:, :3, :3]@(d_+X3(n)*.11)[..., None])[..., 0]
            burst(t, w, dv*(3.4+3.2*r.random(n))[:, None]+Vc[i], .012+.012*r.random(n), .16+.10*r.random(n), .50+.4*r.random(n), .30+.6*r.random(n), 4.6, .5, 1.6)
    E = np.concatenate(E); E = E[np.argsort(E[:, 0])]; n = len(E); p = E[:, 1:4].copy(); v = E[:, 4:7].copy(); t0 = E[:, 0].copy(); life = E[:, 10]; k, bu, tu = E[:, 11].copy(), E[:, 12].copy(), E[:, 13].copy(); out = []; a = b = j = 0; H = 2*DT
    for i in range(0, len(TF), 2):
        t = TF[i]
        while b < n and t0[b] <= t: b += 1
        while a < b and t0[a]+3.0 < t: a += 1
        if b > a: advect(p[a:b], v[a:b], k[a:b], bu[a:b], tu[a:b], np.maximum(t-t0[a:b], 0), U, H, t, C[i, 0, 3], C[i, 1, 3], Vc[i, 0]*(t < 1.2))
        while j < film.NF and tau[j] <= t:
            age = t-t0[a:b]; ok = age < life[a:b]; e = E[a:b][ok]; ag = age[ok]; rad = e[:, 7]+e[:, 8]*np.sqrt(ag); x = ag/e[:, 10]; de = e[:, 9]*np.minimum(1, ag/.11+.04)*(1-x)**1.3*(e[:, 7]/rad)**1.15*1.5; out.append(np.column_stack([p[a:b][ok], rad, de]).astype(np.float32)); j += 1
    while len(out) < film.NF: out.append(out[-1])
    print('smoke particles', n, 'max alive', max(len(o) for o in out)); return out
@njit(parallel=True, fastmath=True)
def splat(P, start, order, org, vx, nx, ny, nz):
    """particles are bucketed by x slab so every slab writes only its own cells"""
    G = np.zeros((nx, ny, nz), np.float32); nb = len(start)-1; per = 16
    for s in prange(nb):
        x0 = s*per; x1 = min(nx, x0+per)
        for sb in range(max(0, s-2), min(nb, s+3)):
            for q in range(start[sb], start[sb+1]):
                i = order[q]; r = P[i, 3]; cx = (P[i, 0]-org[0])/vx-.5; cy = (P[i, 1]-org[1])/vx-.5; cz = (P[i, 2]-org[2])/vx-.5; R = r/vx; ir = 1/(R*R); a0 = max(x0, int(np.ceil(cx-R))); a1 = min(x1-1, int(np.floor(cx+R)))
                if a0 > a1: continue
                b0 = max(0, int(np.ceil(cy-R))); b1 = min(ny-1, int(np.floor(cy+R))); c0 = max(0, int(np.ceil(cz-R))); c1 = min(nz-1, int(np.floor(cz+R)))
                for ix in range(a0, a1+1):
                    for iy in range(b0, b1+1):
                        e = ((ix-cx)**2+(iy-cy)**2)*ir
                        if e >= 1: continue
                        for iz in range(c0, c1+1):
                            g = 1-e-(iz-cz)**2*ir
                            if g > 0: G[ix, iy, iz] += P[i, 4]*g*g
    return G
def volumes(f0, f1, st=1):
    z = np.load('work/fx_puffs.npz'); os.makedirs('work/fx', exist_ok=True); cam = np.load('work/cam.npz'); vx = .036; per = 16
    for f in range(f0, f1+1, st):
        P = z[f'f{f}']; t = film.story(f/film.FPS); fn = f'work/fx/vol_{f:04d}.npz'; cp = cam['P'][np.searchsorted(cam['f'], f)]; x = float(film.xpos(t)); P = P[(P[:, 0] > x-13) & (P[:, 0] < x+13) & (np.abs(P[:, 1]) < 7.5) & (P[:, 2] < 8.5)]
        dc = np.linalg.norm(P[:, :3]-cp, axis=1); P = P.copy(); P[:, 4] *= np.clip((dc-P[:, 3]-.45)/1.3, 0, 1)**1.2; P[:, 3] = np.maximum(P[:, 3], vx*1.25); P = P[P[:, 4] > 1e-3]
        if len(P) < 5: np.savez(fn+'.tmp.npz', empty=1); os.replace(fn+'.tmp.npz', fn); continue
        lo = (P[:, :3]-P[:, 3:4]).min(0); hi = (P[:, :3]+P[:, 3:4]).max(0); lo[2] = max(lo[2], 0); n = np.ceil((hi-lo)/vx).astype(int)+1; b = np.clip(((P[:, 0]-lo[0])/vx/per).astype(int), 0, (n[0]-1)//per); order = np.argsort(b, kind='stable'); start = np.searchsorted(b[order], np.arange((n[0]-1)//per+2)); G = splat(P.astype(np.float64), start, order, lo.astype(np.float64), vx, *map(int, n)); np.savez(fn+'.tmp.npz', d=G.astype(np.float16), org=lo, vx=vx); os.replace(fn+'.tmp.npz', fn)
# ------------------------------------------------------------------ sparks
def sparks(K):
    r = RNG; S = []; fr = np.arange(film.NF); tau = film.story(fr/film.FPS)
    for n, iv in CONTACT.items():
        for a, b in iv:
            V = vel(K[n]); ac = 0.
            for i in np.nonzero((TF >= a) & (TF < min(b, 2.45)))[0]:
                sp = np.linalg.norm(V[i, :2]); ac += DT*(330 if n != 'handR' else 380)*np.clip(sp-.9, 0, 14)*(.35+.9*(np.sin(TF[i]*37)*np.sin(TF[i]*23.7+1) > -.2))
                while ac > 1:
                    ac -= 1; an = r.normal(); s = abs(r.normal(3.4, 2.1)); el = r.uniform(.10, 1.05); pt = K[n][i]*[1, 1, 0]+[r.uniform(-.45, .45), r.uniform(-.22, .22), .03]
                    S.append((TF[i]+r.random()*DT, *pt, V[i, 0]*r.uniform(.05, .45)-s*np.cos(el)*.7, V[i, 1]+s*np.cos(el)*np.sin(an*1.1), s*np.sin(el)*1.35+.5, r.uniform(.30, 1.05)**1.1, r.uniform(.4, 1.6)))
    for t0, n, a in IMPACT:
        P = at(K[n], np.array([t0]))[0]
        for q in range(int(620*a*(1 if t0 < 5 else .22))): an = r.uniform(0, 6.283); s = abs(r.normal(5.0, 2.6)); el = r.uniform(.1, 1.1); V = at(vel(K['C'][:, :3, 3]), np.array([t0]))[0]; S.append((t0+.012*r.random(), *(P*[1, 1, 0]+[r.uniform(-.3, .3), r.uniform(-.22, .22), .04]), V[0]*.3+s*np.cos(el)*np.cos(an), s*np.cos(el)*np.sin(an), s*np.sin(el), r.uniform(.2, .85), r.uniform(.6, 1.6)))
    joints = [(.62, 'thigh', 'L'), (.95, 'uarm', 'R'), (1.35, 'clav', 'L'), (1.62, 'chest', ''), (1.95, 'shin', 'R'), (2.2, 'farm', 'L'), (2.45, 'thigh', 'R'), (4.1, 'wing', 'L'), (4.13, 'wing', 'R')]
    for t0, b, s in joints:                                     # metal finding its seat
        M = K['B'][b+('.'+s if s else '')]
        for q in range(150): t = t0+.09*r.random(); i = np.searchsorted(TF, t); w = (M[i]@np.array([r.normal()*.05, r.normal()*.05, (-.3 if b != 'chest' else .5), 1]))[:3]; d = r.normal(size=3); d /= np.linalg.norm(d); S.append((t, *w, *(d*r.uniform(.8, 4.2)+[film.V(np.array([t]))[0, 0]*.8, 0, .8]), r.uniform(.18, .6), r.uniform(.4, 1.1)))
    S = np.array(sorted(S)); t0 = S[:, 0]; p = S[:, 1:4].copy(); v = S[:, 4:7].copy(); life = S[:, 7]; a = b = 0; j = 0; out = []; prev = {}; sh = .5/film.FPS; rate = np.gradient(tau, 1/film.FPS); n = len(S)
    for t in TF:
        while b < n and t0[b] <= t: b += 1
        while a < b and t0[a]+1.05 < t: a += 1
        if b > a:
            q = p[a:b]; w = v[a:b]; w[:, 2] -= 9.81*DT; w *= (1-1.1*DT); q += w*DT; h = q[:, 2] < .012; q[h, 2] = .012; w[h, 2] = np.abs(w[h, 2])*.42; w[h, :2] *= .72
        while j < film.NF and tau[j] <= t:
            ag = t-t0[a:b]; ok = ag < life[a:b]; q, w = p[a:b][ok], v[a:b][ok]; d = w*(rate[j]*sh*2.1+.0022); e = 1-(ag[ok]/life[a:b][ok]); out.append(np.column_stack([q-d*.5, q+d*.5, e, S[a:b, 8][ok]]).astype(np.float32)); j += 1
    print('sparks', n, 'max alive', max(len(o) for o in out)); return out
# ------------------------------------------------------------------ water: single drops, big enough to fly (streaks on film)
def drops(K):
    r = np.random.default_rng(404); S = []; C = K['C']; Vc = vel(C[:, :3, 3]); f_, l_ = C[:, :3, 0], C[:, :3, 1]; tau = film.story(np.arange(film.NF)/film.FPS); rate = np.gradient(tau, 1/film.FPS); sh = .5/film.FPS
    def add(t, P, V, n): S.append(np.column_stack([t, P, V, np.clip(np.exp(r.normal(np.log(1.25), .48, n)), .5, 4.6)*1e-3]))
    def pick(lam): i = np.repeat(np.arange(len(TF)), r.poisson(np.maximum(lam, 0)*DT)); return i, len(i)
    for w in ('FL', 'FR', 'RL', 'RR'):
        P = K['w'+w]; V = vel(P); sp = np.linalg.norm(V, axis=1); sg = 1 if w[1] == 'L' else -1; rear = w[0] == 'R'; roll = (V*f_).sum(1); lat = (V*l_).sum(1); fade = np.clip((.35-TF)/.3, 0, 1); puls = np.clip(.6+.9*np.sin(TF*31+ord(w[1]))*np.sin(TF*12.7+3*ord(w[0]))+.4*np.sin(TF*83), .1, 2)
        i, n = pick(3600*(1.3 if rear else .7)*np.clip(np.abs(roll)/30, 0, 1.2)**2*(TF < -.4)*puls); th = np.radians(r.uniform(4, 23, n)); q = np.sign(roll[i]); R = .35
        add(TF[i]+r.random(n)*DT, P[i]-f_[i]*(q*np.sin(th)*R)[:, None]+l_[i]*(sg*r.normal(0, .10, n))[:, None]+np.c_[0*i, 0*i, .01+R*(1-np.cos(th))], V[i]*(1-np.cos(th)+.10*r.random(n))[:, None]+l_[i]*(sg*(.35+1.0*np.abs(r.normal(size=n))))[:, None]+np.c_[0*i, 0*i, np.minimum(np.sin(th)*sp[i]*r.uniform(.15, .62, n), 5.2)], n)
        i, n = pick(5200*np.clip(np.abs(lat)-1, 0, 14)/6*fade*puls); u = V[i]/np.maximum(sp[i], 1)[:, None]; side = np.column_stack([-u[:, 1], u[:, 0], 0*i])
        add(TF[i]+r.random(n)*DT, P[i]+u*.16+side*r.normal(0, .13, n)[:, None]+np.c_[0*i, 0*i, .015+.02*r.random(n)], V[i]*r.uniform(.45, 1.12, n)[:, None]+side*r.normal(0, 1.5, n)[:, None]+np.c_[0*i, 0*i, .5+3.0*r.random(n)**1.8], n)
    for nme, iv in CONTACT.items():
        for a, b in iv:
            P = K[nme]; V = vel(P); sp = np.linalg.norm(V[:, :2], axis=1); i, n = pick(480*np.clip(sp-.6, 0, 14)*(TF >= a)*(TF < min(b, 2.6))); d = r.normal(size=(n, 3))
            add(TF[i]+r.random(n)*DT, P[i]*[1, 1, 0]+d*[.22, .2, 0]+[0, 0, .02], V[i]*r.uniform(.3, 1.05, n)[:, None]+np.c_[.6*d[:, 0], 1.5*d[:, 1], .5+3.2*r.random(n)**1.7], n)
    for t0, nme, a in IMPACT:
        P = at(K[nme], np.array([t0]))[0]; V = at(Vc, np.array([t0]))[0]; n = int(2600*a); an = r.uniform(0, 2*np.pi, n); el = np.radians(np.clip(r.normal(47, 15, n), 12, 84)); s = np.clip(r.gamma(4.5, .62, n), .6, 7.5)*(.72+.38*a); lobes = 1+.35*np.sin(an*5+t0*9)+.25*np.sin(an*11+2)
        s = s*lobes; add(t0+.035*r.random(n)**2, P*[1, 1, 0]+np.c_[np.cos(an)*(.34+.1*r.random(n)), np.sin(an)*(.30+.1*r.random(n)), .015+0*an], V*.35+np.c_[np.cos(an)*np.cos(el)*s, np.sin(an)*np.cos(el)*s, np.sin(el)*s], n)
    n = 5200; t = r.uniform(.06, 2.3, n)**1.0; t = np.sort(np.where(r.random(n) < .55, r.uniform(.10, 1.0, n), t)); i = np.searchsorted(TF, t); bones = [('chest', .75, .9), ('thigh.L', .28, .8), ('thigh.R', .28, .8), ('shin.L', .3, .8), ('shin.R', .3, .8), ('uarm.L', .3, .6), ('uarm.R', .3, .6), ('farm.L', .3, .6), ('farm.R', .3, .6), ('pelvis', .5, .5)]; k = r.integers(0, len(bones), n); Pp = np.zeros((n, 3)); Vv = np.zeros((n, 3))      # shaken off the opening panels
    for j, (b, ra, le) in enumerate(bones):
        q = np.nonzero(k == j)[0]; M = K['B'][b]; an = r.uniform(0, 6.283, len(q)); lo = np.column_stack([np.cos(an)*ra, np.sin(an)*ra*1.3, r.uniform(-le, le*.6, len(q)), np.ones(len(q))]); Pp[q] = (M[i[q]]@lo[..., None])[:, :3, 0]; i2 = np.minimum(i[q]+4, len(TF)-1); Vv[q] = ((M[i2]@lo[..., None])[:, :3, 0]-Pp[q])/(4*DT)
    out_ = Pp-(C[i][:, :3, 3]+[0, 0, 1.0]); out_ /= np.maximum(np.linalg.norm(out_, axis=1, keepdims=True), .2); add(t, np.maximum(Pp, [-1e9, -1e9, .05]), Vv*.92+out_*r.gamma(2., .55, n)[:, None]+r.normal(size=(n, 3))*.45, n)
    S = np.concatenate(S); S = S[np.argsort(S[:, 0])]; n = len(S); t0 = S[:, 0].copy(); p = S[:, 1:4].copy(); v = S[:, 4:7].copy(); R = S[:, 7]; kd = 9.81/np.clip(R*1e3*3.6, 2.2, 9.); live = np.ones(n, bool); a = b = j = 0; out = []
    for t in TF:
        while b < n and t0[b] <= t: b += 1
        while a < b and (not live[a] or t0[a]+2.2 < t): a += 1
        if b > a:
            q, w = p[a:b], v[a:b]; w *= (1-kd[a:b]*DT)[:, None]; w[:, 2] -= 9.81*DT; q += w*DT; live[a:b] &= q[:, 2] > .004
        while j < film.NF and tau[j] <= t:
            ok = live[a:b]; q, w = p[a:b][ok], v[a:b][ok]; d = w*(rate[j]*sh); out.append(np.column_stack([q-d*.5, q+d*.5, R[a:b][ok]]).astype(np.float32)); j += 1
    while len(out) < film.NF: out.append(out[-1])
    print('water drops', n, 'max alive', max(len(o) for o in out)); return out
# ------------------------------------------------------------------ rubble
def rubble(K):
    r = RNG; S = []
    for n, iv in CONTACT.items():
        for a, b in iv:
            V = vel(K[n]); ac = 0.
            for i in np.nonzero((TF >= a) & (TF < min(b, 2.5)))[0]:
                sp = np.linalg.norm(V[i, :2]); ac += DT*17*np.clip(sp-.5, 0, 14)*(1 if n != 'handR' else .6)
                while ac > 1: ac -= 1; S.append((TF[i], *(K[n][i]*[1, 1, 0]+[r.uniform(-.3, .3), r.choice([-1, 1])*r.uniform(.05, .32), .03]), V[i, 0]*r.uniform(.2, .75), r.normal()*1.1, r.uniform(.6, 3.6), .008+.034*r.random()**2.6))
    for t0, n, a in IMPACT:
        P = at(K[n], np.array([t0]))[0]; V = at(vel(K['C'][:, :3, 3]), np.array([t0]))[0]
        for q in range(int(52*a)): an = r.uniform(0, 6.283); s = r.uniform(.6, 3.4)*(.6+.5*a); S.append((t0+.01*r.random(), *(P*[1, 1, 0]+[np.cos(an)*.3, np.sin(an)*.3, .03]), V[0]*.45+np.cos(an)*s, np.sin(an)*s, r.uniform(.8, 3.8)*(.6+.4*a), .010+.045*r.random()**2.2))
    S = np.array(sorted(S)); n = len(S); p = S[:, 1:4].copy(); v = S[:, 4:7].copy(); rad = S[:, 7]; w = r.normal(size=(n, 3))*11; import xform as X
    q = r.normal(size=(n, 4)); q /= np.linalg.norm(q, axis=1, keepdims=True); fr = np.arange(-1, film.NF+2); tau = film.story(fr/film.FPS); Q = np.zeros((n, len(fr), 4), np.float32); PP = np.zeros((n, len(fr), 3), np.float32); VV = np.zeros((n, len(fr)), bool); j = 0; j = np.searchsorted(tau, TF[0]) if tau[0] < TF[0] else 0
    for t in TF:
        on = S[:, 0] <= t
        if on.any():
            v[on, 2] -= 9.81*DT; p[on] += v[on]*DT; g = rad*.55; h = on & (p[:, 2] < g); p[h, 2] = g[h]; hit = h & (v[:, 2] < -.25); v[hit, 2] *= -.30; v[h & ~hit, 2] = 0; fr_ = np.where(hit, .80, np.where(h, .955, 1.))[:, None]; v[:, :2] *= fr_; w *= np.where(hit, .75, np.where(h, .95, 1.))[:, None]
            a = w*DT*.5; dq = np.column_stack([-(a*q[:, 1:]).sum(1), a*q[:, :1]+np.cross(a, q[:, 1:])]); q = np.where(on[:, None], q+dq, q); q /= np.linalg.norm(q, axis=1, keepdims=True)
        while j < len(tau) and tau[j] <= t: Q[:, j] = q; PP[:, j] = p; VV[:, j] = on; j += 1
    Q[:, j:] = q[:, None]; PP[:, j:] = p[:, None]; VV[:, j:] = True; print('rubble', n); return dict(q=Q, p=PP, v=VV, r=rad.astype(np.float32), k=r.integers(0, 14, n), f=fr)
def road():
    """static fields for the torn road: a fine grid with one layer per drag track and per impact. revealed over time in fx_bl"""
    from scipy.ndimage import gaussian_filter, map_coordinates; from scipy.spatial import cKDTree
    K = kin(); r = np.random.default_rng(31); h = .0125; x0, x1, y0, y1 = 8.2, 25.4, -2.1, 2.9; X_ = np.arange(x0, x1+h/2, h); Y_ = np.arange(y0, y1+h/2, h); X, Y = np.meshgrid(X_, Y_, indexing='ij'); sh = X.shape
    def ns(s, seed): q = gaussian_filter(np.random.default_rng(seed).normal(size=sh), s/h, mode='wrap'); return (q/q.std()).astype(np.float32)
    n1, n2, n3, n4 = ns(.20, 1), ns(.055, 2), ns(.022, 3), ns(.011, 4); L = []; edge = np.minimum.reduce([X-x0, x1-X, Y-y0, y1-Y]); mask = np.clip(edge/.25, 0, 1)
    for n, a, b, w, dep, gr in (('footR', .60, 2.62, .275, .062, 3), ('footL', .72, 1.12, .27, .045, 3), ('footL', 1.66, 2.62, .27, .055, 3), ('handR', 1.25, 2.62, .20, .034, 4)):
        P = K[n]; ia, ib = np.searchsorted(TF, a), np.searchsorted(TF, b); xs, ys = P[ia:ib, 0], P[ia:ib, 1]; yc = np.interp(X, xs, ys); u = (Y-yc)+.022*n1+.010*n2; au = np.abs(u); xa, xb = xs[0], xs[-1]
        ww = w*(1+.10*n1); core = np.clip((ww-au)/.045, 0, 1); core = core*core*(3-2*core); grooves = .62+.38*np.cos(u/w*np.pi*gr); inn = -dep*core*grooves*(1+.25*n1)+core*(.007*n2+.0055*n3+.0030*n4)
        rd = np.exp(-((au-ww-.035)/.050)**2)*(.052*np.clip(.55+.55*n1+.35*n2, 0, 2.2)+.010*n3+.004*n4); out_ = np.exp(-np.maximum(au-ww-.05, 0)/.10)*(.010*np.clip(n2+.4*n3-.9, 0, 3)); H = inn+rd+out_*(au > ww); d = np.clip(core+np.exp(-(np.maximum(au-ww, 0)/.085)**2)*np.clip(.8+.5*n2, 0, 1.3), 0, 1)
        start = np.clip((X-xa+.12+.05*n1)/.22, 0, 1); L.append(dict(H=(H*start*mask).astype(np.float32), d=(d*start*mask).astype(np.float32), t=TF[ia:ib:4], xf=xs[::4]+(.30 if n != 'handR' else .05), xb=xb+(.30 if n != 'handR' else .05)))
    I = []
    for t0, n, a in IMPACT:
        P = at(K[n], np.array([t0]))[0]; R = .62+.62*a; sd = []
        for j, (rr, m) in enumerate(((.10, 3), (.26, 6), (.46, 9), (.70, 12), (.98, 15), (1.32, 18), (1.75, 22))):
            for i in range(m): an = 2*np.pi*(i+r.uniform(-.32, .32))/m+j*.7; q = rr*r.uniform(.86, 1.14)*R/1.25; sd.append((P[0]+np.cos(an)*q, P[1]+np.sin(an)*q))
        sd = np.array(sd); wx, wy = X+.020*n1+.008*n2, Y+.020*np.roll(n1, 400, 0)+.008*np.roll(n2, 300, 0); dd, ii = cKDTree(sd).query(np.stack([wx, wy], -1).reshape(-1, 2), k=2); dd = dd.reshape(*sh, 2); ii = ii.reshape(*sh, 2)[..., 0]; gap = dd[..., 1]-dd[..., 0]; rc = np.linalg.norm(sd-P[:2], axis=1); fall = np.clip(1-rc/R, 0, 1)**1.2; dirv = (sd-P[:2])/np.maximum(rc, .05)[:, None]; tl = dirv*(.10+.10*r.random(len(sd)))[:, None]*fall[:, None]+r.normal(size=(len(sd), 2))*.045*fall[:, None]
        lift = fall*r.uniform(-.012, .042, len(sd))-.050*np.exp(-(rc/.30)**2); H = lift[ii]+tl[ii][..., 0]*(X-sd[ii][..., 0])+tl[ii][..., 1]*(Y-sd[ii][..., 1]); cr = np.clip(1-gap/.016, 0, 1)*(fall[ii] > .02); H = np.where(fall[ii] > .02, H, 0)-cr*.030; rad = np.hypot(X-P[0], Y-P[1]); d = np.clip(cr*1.0+.9*np.exp(-(rad/(.24+.10*a))**2)+.10*(fall[ii] > .02), 0, 1); H = H+np.exp(-(rad/.30)**2)*(.006*n2+.006*n3)
        I.append(dict(H=(H*a*mask).astype(np.float32), d=(d*mask).astype(np.float32), t0=t0, a=a, r=rad.astype(np.float32)))
    out = dict(x=X_.astype(np.float32), y=Y_.astype(np.float32), nl=len(L), ni=len(I))
    for i, q in enumerate(L): out.update({f'L{i}/{k}': v for k, v in q.items()})
    for i, q in enumerate(I): out.update({f'I{i}/{k}': v for k, v in q.items()})
    np.savez('work/fx_road.npz', **out); print('road grid', sh, X.size, 'verts; tracks', [(round(float(q['xf'][0]), 1), round(float(q['xb']), 1)) for q in L])
def chunks():
    """angular asphalt lumps, unit radius"""
    from scipy.spatial import ConvexHull; import prim as P, carparts as cp; cp.OUT.clear(); cp.META.clear()
    for i in range(14):
        r = np.random.default_rng(500+i); q = r.normal(size=(r.integers(9, 15), 3)); q /= np.linalg.norm(q, axis=1, keepdims=True); q *= r.uniform(.72, 1.0, (len(q), 1))*[1.0, r.uniform(.65, .95), r.uniform(.45, .8)]; V, F = P.hull(q); V, F, N = P.split_normals(V, F if isinstance(F, list) else [F], 20); cp.put(f'chunk{i}', V, F, N, None, ['rubble'], mir=False)
    cp.save('work/chunks.npz')
if __name__ == '__main__':
    t = time.time(); a = sys.argv[1:]
    if not a or a[0] == 'particles':                                     # independent parts, side by side
        import subprocess; js = [subprocess.Popen([sys.executable, __file__, k]) for k in ('puffs', 'sparks', 'rubble', 'drops')]; assert not any([j.wait() for j in js]); z = {}
        for k in ('sparks', 'rubble', 'drops'): z.update(np.load(f'work/fx_{k}.npz'))
        np.savez('work/fx_new.npz', **z); os.replace('work/fx_new.npz', 'work/fx.npz'); print('particles', round(time.time()-t, 1), 's')
    if a and a[0] == 'puffs': np.savez('work/fx_puffs.npz', **{f'f{i}': o for i, o in enumerate(puffs(kin()))})
    if a and a[0] == 'sparks': K = kin(); np.savez('work/fx_sparks.npz', **{f's{i}': o for i, o in enumerate(sparks(K))}, TF=TF.astype(np.float32), **{'k/'+k: K[k].astype(np.float32) for k in ('footL', 'footR', 'handR')})
    if a and a[0] == 'rubble': np.savez('work/fx_rubble.npz', **{'rub/'+k: v for k, v in rubble(kin()).items()}); chunks()
    if a and a[0] == 'drops': np.savez('work/fx_drops.npz', **{f'd{i}': o for i, o in enumerate(drops(kin()))})
    if not a or a[0] == 'road': road(); print('road', round(time.time()-t, 1), 's')
    if a and a[0] == 'vol': volumes(int(a[1]), int(a[2]), int(a[3]) if len(a) > 3 else 1); print('volumes', round(time.time()-t, 1), 's')
