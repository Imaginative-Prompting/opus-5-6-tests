"""choreography: bakes every object to (quat, loc, scale, visible) per frame -> work/anim.npz + work/anim.json"""
import sys, json, numpy as np, time, zlib
import xform as X
from rig import *
import film
import robot as RB, panels as PN
BC, BL, LEN, REST = RB.BC, RB.BL, RB.LEN, {**RB.BC, **RB.BL}
R_ = json.load(open('work/robot.json'))
MIR = X.MIR
def rnd(name, k=0): return (zlib.crc32((name+str(k)).encode()) % 100003)/100003
def ramp(tau, a, b): u = np.clip((tau-a)/(b-a), 0, 1); return u*u*(3-2*u)
def osc(tau, t0, amp, f=5.0, d=5.0): u = np.maximum(tau-t0, 0); return amp*np.exp(-d*u)*np.sin(2*np.pi*f*u)
# ------------------------------------------------------------------ performance (C-frame, story seconds)
P_POS = Curve([(-9, (-.15, 0, .50)), (0, (-.15, 0, .50)), (.30, (-.20, 0, .60)), (.62, (-.55, 0, .90)), (.95, (-.86, -.03, 1.28)), (1.30, (-1.04, -.05, 1.60)), (1.70, (-1.02, -.06, 1.74)), (2.05, (-.92, -.06, 1.62)), (2.55, (-.88, -.06, 1.66)), (3.0, (-.80, -.05, 1.86)),
               (3.45, (-.62, -.02, 2.50)), (3.95, (-.42, .02, 3.18)), (4.45, (-.34, .0, 3.50)), (4.85, (-.34, 0, 3.47)), (5.20, (-.32, .08, 3.46)), (5.60, (-.10, .19, 3.47)), (5.95, (.40, .15, 3.42)), (6.20, (.76, .04, 3.31)), (6.40, (.96, -.09, 3.24)), (6.85, (1.30, -.18, 3.46)), (7.15, (1.74, -.12, 3.42)), (7.40, (2.08, .02, 3.31)), (7.60, (2.24, .12, 3.25)), (8.02, (2.46, .17, 3.45)), (8.42, (2.70, .04, 3.36)), (8.60, (2.76, .0, 3.31)), (9.1, (2.74, 0, 3.37)), (9.8, (2.66, 0, 3.33)), (12, (2.62, 0, 3.32))], .05)
P_PITCH = Curve([(-9, 90), (0, 90), (.35, 87), (.70, 80), (1.1, 68), (1.5, 57), (2.0, 53), (2.6, 51), (3.0, 47), (3.5, 30), (4.0, 10), (4.45, -3), (4.9, 0), (5.5, 4), (6.1, 7), (6.42, 9), (6.9, 4), (7.35, 7), (7.62, 9), (8.1, 4), (8.6, 7), (9.1, 5), (9.9, 9), (12, 10)], .05)
P_ROLL = Curve([(-9, 0), (.4, 0), (1.0, -4), (1.6, -7), (2.6, -6), (3.4, -4), (4.2, 1), (5.1, 0), (5.65, 4), (6.3, -2), (6.85, -4), (7.4, 2), (8.0, 3.5), (8.5, -1), (9.2, 0), (12, 0)], .06)
P_YAW = Curve([(-9, 0), (.4, 0), (1.0, 8), (1.7, 14), (2.6, 12), (3.5, 6), (4.4, 0), (5.5, -5), (6.25, 8), (6.8, 3), (7.4, -8), (8.0, -3), (8.45, 4), (9.2, 0), (12, 0)], .06)
CH_PITCH = Curve([(-9, 0), (.5, 0), (1.1, 6), (1.8, 14), (2.6, 11), (3.4, 6), (4.0, -4), (4.5, -9), (5.0, -3), (5.6, 1), (6.32, 6), (6.9, 2), (7.5, 6), (8.0, 2), (8.55, 6), (9.0, 4), (9.9, 15), (10.6, 18), (12, 18.5)], .06)
CH_YAW = Curve([(-9, 0), (.6, 0), (1.3, 12), (1.9, 17), (2.6, 14), (3.5, 5), (4.4, -3), (5.0, 0), (5.6, 9), (6.25, -10), (6.8, -4), (7.4, 11), (8.0, 4), (8.5, -4), (9.2, 0), (10.2, -4), (12, -5)], .06)
CH_ROLL = Curve([(-9, 0), (.8, 0), (1.5, 7), (2.6, 6), (3.6, 3), (4.4, 0), (5.7, -3), (6.3, 3), (6.9, 3), (7.45, -3), (8.0, -2), (8.6, 1), (9.4, 0), (10.4, -2), (12, -2)], .06)
HD_PITCH = Curve([(-9, 40), (1.7, 40), (2.15, 28), (2.55, -12), (2.95, -44), (3.5, -34), (4.1, -14), (4.6, -6), (5.2, 2), (6.2, 5), (7.0, 9), (8.0, 13), (8.8, 16), (9.6, 13), (10.4, 11), (11.0, 11.5), (11.5, 14), (12.4, 14.5)], .05)
HD_YAW = Curve([(-9, 0), (2.0, 0), (2.5, -14), (2.95, -20), (3.6, -10), (4.3, 9), (4.9, 3), (5.6, -6), (6.25, 6), (7.0, -2), (7.5, -10), (8.2, -4), (8.9, -7), (9.6, -13), (10.3, -15), (11.1, -17), (11.6, -21), (12.4, -21.5)], .05)
HD_UP = Curve([(-9, 0), (1.75, 0), (2.15, .55), (2.45, 1.04), (2.6, 1), (12, 1)], .03)
FL = Curve([(-9, (-1.95, .60, .42)), (0, (-1.95, .60, .42)), (.30, (-2.12, .70, .50)), (.55, (-2.38, .80, .72)), (.72, (-2.46, .84, .51)), (1.12, (-2.40, .85, .51)), (1.28, (-1.95, .92, .80)), (1.46, (-1.05, .90, .92)), (1.66, (-.30, .82, .51)), (6.38, (-.30, .82, .52)), (6.62, (.05, .88, .86)), (6.98, (1.45, .92, 1.10)), (7.24, (2.60, .93, .74)), (7.38, (2.78, .93, .52)), (12, (2.78, .93, .52))], .018)
FR = Curve([(-9, (-1.95, -.60, .42)), (0, (-1.95, -.60, .42)), (.28, (-2.15, -.72, .50)), (.46, (-2.55, -.86, .68)), (.60, (-2.74, -.92, .51)), (3.05, (-2.74, -.92, .51)), (3.25, (-2.45, -.95, .72)), (3.60, (-1.40, -.92, .98)), (3.95, (-.62, -.86, .52)), (5.30, (-.62, -.86, .52)), (5.52, (-.34, -.88, .82)), (5.86, (.72, -.86, 1.08)), (6.08, (1.36, -.84, .72)), (6.20, (1.46, -.83, .52)), (7.52, (1.46, -.83, .52)), (7.74, (1.68, -.90, .78)), (8.05, (2.45, -.98, .92)), (8.28, (2.98, -1.0, .64)), (8.40, (3.06, -1.0, .52)), (12, (3.06, -1.0, .52))], .018)
FPL = Curve([(-9, 90), (0, 90), (.45, 60), (.72, 0), (1.1, 0), (1.3, 28), (1.5, 10), (1.66, 0), (6.15, 0), (6.40, 14), (6.62, 32), (7.0, 2), (7.22, -16), (7.38, -3), (7.46, 0), (12, 0)], .018)          # foot pitch (toe down +)
FPR = Curve([(-9, 90), (0, 90), (.36, 62), (.60, 12), (1.0, 24), (2.8, 24), (3.15, 34), (3.6, 10), (3.95, 0), (5.1, 0), (5.32, 12), (5.52, 30), (5.86, 2), (6.06, -16), (6.20, -3), (6.28, 0), (7.3, 0), (7.52, 12), (7.74, 26), (8.08, 2), (8.28, -10), (8.40, 0), (12, 0)], .018)
WR = Curve([(-9, (-.42, -.74, .40)), (0, (-.42, -.74, .40)), (.45, (-.15, -1.04, .92)), (.80, (.55, -1.40, 1.22)), (1.08, (1.28, -1.34, 1.25)), (1.25, (1.42, -1.12, .60)), (2.75, (1.30, -1.10, .60)), (3.05, (1.18, -1.22, .95)), (3.5, (.85, -1.75, 2.10)), (4.0, (.30, -1.95, 2.72)), (4.5, (.02, -1.92, 2.92)), (5.0, (-.02, -1.88, 2.86)), (5.5, (-.40, -1.86, 2.94)), (6.05, (-.78, -1.90, 3.02)), (6.35, (-.62, -1.88, 2.86)), (6.9, (.18, -1.86, 2.84)), (7.35, (.62, -1.80, 3.02)), (7.65, (.52, -1.82, 2.92)), (8.2, (-.10, -1.92, 2.84)), (8.7, (.10, -1.98, 2.80)), (9.4, (.42, -2.02, 2.86)), (10.2, (.70, -1.98, 2.82)), (12, (.72, -1.98, 2.80))], .04)
WL = Curve([(-9, (-.42, .74, .40)), (0, (-.42, .74, .40)), (.50, (-.40, 1.10, .62)), (.95, (-.55, 1.80, 1.50)), (1.40, (-.95, 2.32, 2.62)), (1.9, (-1.05, 2.38, 3.02)), (2.6, (-.98, 2.36, 2.90)), (3.2, (-.60, 2.32, 2.80)), (3.8, (.05, 2.10, 2.72)), (4.4, (.05, 1.90, 2.92)), (5.0, (-.02, 1.88, 2.86)), (5.5, (.28, 1.84, 2.92)), (6.05, (.66, 1.80, 3.06)), (6.35, (.55, 1.82, 2.94)), (6.9, (-.20, 1.88, 2.86)), (7.35, (-.76, 1.90, 3.00)), (7.65, (-.58, 1.90, 2.86)), (8.2, (.22, 1.90, 2.86)), (8.7, (.20, 1.98, 2.80)), (9.4, (.40, 2.04, 2.84)), (10.2, (.64, 2.00, 2.80)), (12, (.66, 2.00, 2.78))], .04)
CURL = dict(L=Curve([(-9, .3), (1.0, .3), (1.6, -.15), (2.6, -.10), (3.6, .35), (4.4, .95), (4.7, 1.0), (5.3, .72), (6.3, .75), (8.6, .62), (9.3, .30), (9.9, .95), (12, .92)], .04), R=Curve([(-9, .3), (.7, .2), (1.15, -.05), (1.3, .42), (2.8, .46), (3.3, .5), (4.1, .7), (4.5, 1.0), (5.3, .75), (6.3, .8), (8.6, .60), (9.35, .28), (9.95, .95), (12, .92)], .04))
SH_OUT = Curve([(-9, 0), (.35, 0), (.95, .8), (1.25, 1.03), (1.4, 1), (12, 1)], .03)                  # shoulders slide out
SH_RAISE = dict(L=Curve([(-9, 0), (1.0, 0), (1.7, 16), (2.6, 14), (4.0, 4), (4.55, -4), (4.8, 0), (12, 0)], .05), R=Curve([(-9, 0), (.8, 0), (1.25, -10), (2.7, -8), (4.0, 2), (4.55, -4), (4.8, 0), (12, 0)], .05))
POLE = dict(L=Curve([(-9, (0, 1, .10)), (.45, (0, 1, .15)), (.95, (.25, 1, .40)), (1.30, (.75, .95, .55)), (1.66, (1, .60, .40)), (2.7, (1, .52, .35)), (3.4, (1, .36, .1)), (4.3, (1, .27, 0)), (12, (1, .27, 0))], .06),
            R=Curve([(-9, (0, 1, .10)), (.45, (0, 1, .15)), (1.1, (.35, 1, .05)), (2.75, (.50, .95, -.10)), (3.15, (.85, .70, .20)), (3.6, (1, .42, .2)), (4.3, (1, .27, 0)), (12, (1, .27, 0))], .06))   # which way each knee bends: forward, outward, up
WING = Curve([(-9, 0), (3.55, 0), (3.95, .80), (4.10, 1.07), (4.25, .97), (4.4, 1), (12, 1)], .02)
LAM = {'leg': Curve([(-9, .615), (0, .615), (.35, .68), (.75, .86), (1.2, .97), (1.5, 1), (12, 1)], .03), 'arm': Curve([(-9, .60), (.25, .60), (.7, .74), (1.1, .96), (1.3, 1), (12, 1)], .03), 'spine': Curve([(-9, .62), (.4, .62), (1.0, .82), (1.5, 1), (12, 1)], .03)}
# ------------------------------------------------------------------ skeleton
def skeleton(tau):
    N = len(tau); B = {}; C = film.cframe(tau); B['root'] = C
    ls = LAM['spine'](tau)[:, 0]; la = LAM['arm'](tau)[:, 0]; ll = LAM['leg'](tau)[:, 0]; br = .012*np.sin(tau*1.9)*ramp(tau, 8.8, 9.6)
    p = P_POS(tau); hits = [(1.25, -.045), (1.66, -.05), (6.20, -.06), (7.38, -.06), (8.40, -.035)]
    for t0, a in hits: p[:, 2] += osc(tau, t0, a, 3.2, 6.5)
    p[:, 2] += br
    PV = C@mT(p)@mR('z', P_YAW(tau)[:, 0])@mR('y', P_PITCH(tau)[:, 0])@mR('x', P_ROLL(tau)[:, 0]); B['pelvis'] = PV
    z = np.zeros(N)
    ch = PV@mT(np.stack([z, z, .36*ls], -1))@mR('z', CH_YAW(tau)[:, 0])@mR('y', CH_PITCH(tau)[:, 0]+osc(tau, 6.20, 2.2, 3, 6)+osc(tau, 7.38, 2.0, 3, 6)+osc(tau, 8.40, 1.2, 3, 6)+osc(tau, 1.25, 2.5, 3.5, 6))@mR('x', CH_ROLL(tau)[:, 0])@mT(np.stack([z, z, .64*ls], -1)); B['chest'] = ch
    rel = lambda a, b: X.inv(REST[a])@REST[b]
    hu = HD_UP(tau)[:, 0]; nk = ch@mT(np.stack([z-.06, z, 1.19*(.45+.55*hu)], -1)); half = mR('y', HD_PITCH(tau)[:, 0]*.45-CH_PITCH(tau)[:, 0]*.3)@mR('z', HD_YAW(tau)[:, 0]*.4); B['neck'] = nk@half
    hp = P_PITCH(tau)[:, 0]*0
    B['head'] = B['neck']@mT(np.stack([z+.09*hu, z, .18*hu-.30*(1-hu)], -1))@mR('z', HD_YAW(tau)[:, 0]*.6)@mR('y', HD_PITCH(tau)[:, 0]*.55)@mR('x', 3*np.sin(tau*.9)*ramp(tau, 8.8, 10))
    so = SH_OUT(tau)[:, 0]; k = .80+.20*so
    for s, sg in (('L', 1), ('R', -1)):
        lift = SH_RAISE[s](tau)[:, 0]
        cl = ch@mT(np.stack([z-.06, sg*(.36+.26*so), .79*k], -1))@mR('x', sg*lift); B['clav.'+s] = cl; pa = cl@mT(np.stack([z, sg*(.26+.34*so), z], -1)); B['pauld.'+s] = pa
        S = pa[:, :3, 3]; wv = (WL if s == 'L' else WR)(tau); wv[:, 0] += (p[:, 0]+.34)*(tau > 4.45); W = (C@np.concatenate([wv, np.ones((N, 1))], 1)[..., None])[:, :3, 0]
        # elbow bends back and out, in the chest's frame
        pole = -ch[:, :3, 0]*1.0+sg*ch[:, :3, 1]*.55-ch[:, :3, 2]*.15; E, W = ik(S, W, LEN['uarm']*la, LEN['farm']*la, pole)
        fw = ch[:, :3, 0]; B['uarm.'+s] = frame(S-E, fw+.0*S, S); fa = frame(E-W, fw, E); B['farm.'+s] = fa
        # hand: follows the forearm; planted hand presses to the road
        pl_ = (ramp(tau, 1.02, 1.24)*(1-ramp(tau, 2.78, 3.15)))[:, None] if s == 'R' else z[:, None]
        hz = fa[:, :3, 2]*(1-pl_)+(-C[:, :3, 0]*.62+np.array([0, 0, .78]))*pl_; hx = fa[:, :3, 0]*(1-pl_)+(C[:, :3, 0]*.9+np.array([0, 0, .5]))*pl_
        B['hand.'+s] = frame(hz, hx, W)@mR('y', -8*np.ones(N)*(1-pl_[:, 0]))
        cu = CURL[s](tau)[:, 0]
        for n in ('f1', 'f2', 'f3', 'f4', 'th'):
            par = B['hand.'+s]
            for j, q in enumerate('abc'):
                r = rel('hand' if j == 0 else n+'abc'[j-1], n+q); r = X.mir(r) if sg < 0 else r
                g = {'f1': .0, 'f2': .03, 'f3': .06, 'f4': .09, 'th': 0}[n]; ang = ((cu-g)*[62, 72, 48][j]-[10, 22, 18][j]*.9) if n != 'th' else ((cu-.3)*[26, 40, 42][j])
                sp = {'f1': -5, 'f2': -1.5, 'f3': 2, 'f4': 6, 'th': 0}[n]*np.clip(1-cu, 0, 1.2)*(j == 0)
                par = par@r@mR('y', ang)@mR('x', -sg*sp*1.0); B[n+q+'.'+s] = par
        # legs
        hip = (PV@np.stack([z, sg*(.38+.05*ramp(tau, .3, 1)), z-.10, z+1], -1)[..., None])[:, :3, 0]; A = (C@np.concatenate([(FL if s == 'L' else FR)(tau), np.ones((N, 1))], 1)[..., None])[:, :3, 0]
        pk = POLE[s](tau); pole = C[:, :3, 0]*pk[:, :1]+sg*C[:, :3, 1]*pk[:, 1:2]+C[:, :3, 2]*pk[:, 2:3]; Kn, A = ik(hip, A, LEN['thigh']*ll, LEN['shin']*ll, pole); fwd = PV[:, :3, 0]*.6+C[:, :3, 0]*.5
        B['thigh.'+s] = frame(hip-Kn, fwd+pole*.3, hip); sh = frame(Kn-A, fwd+pole*.3, Kn); B['shin.'+s] = sh
        toe = mR('z', sg*(9*ramp(tau, .4, .8)))@mR('y', (FPL if s == 'L' else FPR)(tau)[:, 0]); B['foot.'+s] = mT(A)@mT(z[:, None]*np.ones(3))@_rot(C)@toe
        w = WING(tau)[:, 0]; B['wing.'+s] = ch@mT(np.stack([z-.50, z+sg*(.30+.06*w), .87*k], -1))@mR('x', sg*(1-w)*46)@mR('z', sg*(1-w)*(-52))@mR('y', (1-w)*(-18)+osc(tau, 6.2, 3, 6, 5))
        for n in ('brow', 'eye', 'lid'):
            r = X.inv(REST['head'])@REST[n]; r = X.mir(r) if sg < 0 else r; q = B['head']@r
            nar = NARROW(tau)[:, 0]
            if n == 'brow': q = q@mT(np.stack([z, z, .030*(1-nar)-.012*np.maximum(nar-1, 0)], -1))@mR('x', -sg*5*(nar-1))
            if n == 'lid': q = q@mT(np.stack([z, z, -.024*(1-nar)], -1))
            B[n+'.'+s] = q
    return B, dict(leg=ll, arm=la, spine=ls)
NARROW = Curve([(-9, 1.9), (2.55, 1.9), (2.72, .55), (2.95, .75), (3.6, 1.0), (8.8, 1.0), (9.3, .80), (9.8, 1.0), (10.3, 1.42), (12, 1.45)], .02)
def _rot(C): m = C.copy(); m[:, :3, 3] = 0; return m
# ------------------------------------------------------------------ when each limb's machinery unfolds: (start, end)
WIN = dict(foot=(.10, .85), shin=(.22, 2.1), thigh=(.40, 2.4), pelvis=(.35, 1.7), spine=(.55, 2.0), chest=(.45, 2.2), clav=(.45, 1.5), pauld=(.50, 1.9), uarm=(.50, 2.2), farm=(.45, 2.5), hand=(.55, 1.35), neck=(1.55, 2.4), head=(1.75, 2.85), brow=(2.0, 2.6), lid=(2.0, 2.6), eye=(1.9, 2.4))
LK = dict(thigh='leg', shin='leg', uarm='arm', farm='arm', spine='spine', chest='spine')
EV = []           # sound events: (story time, kind, strength, x-hint)
OBJ = {}
def out(name, mesh, W, scale=1.0, mirror=False, vis=None, mats=None, src='mech', **k):
    N = len(W); OBJ[name] = dict(mesh=mesh, src=src, mir=bool(mirror), mat=mats, q=X.quat(W[:, :3, :3]).astype(np.float32), p=W[:, :3, 3].astype(np.float32), s=np.broadcast_to(np.asarray(scale, np.float32), (N,)).copy(), v=np.ones(N, bool) if vis is None else vis)
def cont(q):
    d = (q[1:]*q[:-1]).sum(1) < 0; f = np.cumprod(np.where(d, -1, 1)); q = q.copy(); q[1:] *= f[:, None]; return q
def mech_parts(tau, B, lam):
    on = tau > .02
    for p in R_['parts']:
        L0 = np.array(p['L']); b = p['bone']; sides = ('L', 'R') if (b in BL or p['mir']) else ('C',); w0, w1 = WIN.get(b if b in WIN else 'hand', WIN['hand'])
        for s in sides:
            sg = -1 if s == 'R' else 1; L = X.mir(L0) if sg < 0 else L0; bone = B[b+'.'+s] if b in BL else (B[b] if b in B else None); nm = p['name']+'.'+s; c = L[:3, 3]
            if p.get('link'):                                          # floats between two bones
                a, d, f = p['link']; Wr = REST['spine']@L; La = X.inv(REST[a])@Wr; Ld = X.inv(REST[d])@Wr; ls = lam['spine']; WA = B[a]@_sc_pos(La, ls); WD = B[d]@_sc_pos(Ld, ls); W = blend(WA, WD, np.full(len(tau), f)); k0 = np.zeros(3); key = True
            else: key = False
            lm = lam[LK[b]] if b in LK else np.ones(len(tau))
            lim = {'thigh': 1.5, 'shin': 1.43, 'uarm': 1.35, 'farm': 1.26, 'chest': 1.2, 'foot': .6}.get(b, 1.0); along = np.clip(abs(c[2])/lim, 0, 1); rad = np.hypot(c[0], c[1])
            dur = .50+.35*rnd(nm, 1); st = w0+(w1-w0-dur)*np.clip(.62*along+.38*rnd(p['name'], 2)+(.05 if sg < 0 else 0), 0, 1); u = (tau-st)/dur; e = lock(u); outer = rad > .17 or b == 'head'
            sc0 = .55 if outer else .80; scale = sc0+(1-sc0)*eases((tau-st)/(dur*.7))
            if not key:
                fold = np.stack([np.eye(4)]*len(tau)); r0 = .42 if outer else .7; k = r0+(1-r0)*e; fold[:, :3, :3] = L[:3, :3]; fold[:, 0, 3] = c[0]*k; fold[:, 1, 3] = c[1]*k; fold[:, 2, 3] = c[2]*(lm if b in LK else (.6+.4*e))
                if outer and b not in ('eye', 'brow', 'lid'):           # plates swing open about their own axes, alternating
                    a1 = (75+80*rnd(nm, 3))*(1 if rnd(p['name'], 4) > .5 else -1)*sg; ax = ['z', 'y', 'z', 'x'][int(rnd(p['name'], 5)*4)]; hop = bump(u)*(.05+.07*rnd(nm, 6)); d = np.array([c[0], c[1], 0])/max(rad, 1e-3)
                    fold[:, :3, 3] += d*hop[:, None]; fold = fold@mR(ax, a1*(1-e))
                W = bone@fold
            if p.get('spin'): W = W@mR('y', 220*e+40*np.sin(tau*1.7)*0)
            if p.get('spinx'): t = np.maximum(tau-.5, 0); W = W@mR('x', np.degrees(p['spinx']*(t*.8+1.3*(1-np.exp(-t)))) % 360)
            if outer and rnd(nm, 9) > .55 and b not in ('hand',): EV.append((float(st+dur), 'tick', .25+.3*rnd(nm, 7), b))
            out(nm, p['mesh'], W, scale, sg < 0, on & (tau > st-.35 if b in ('head', 'brow', 'lid', 'eye', 'neck') else (tau > .44 if (b == 'hand' or b[:-1] in ('f1', 'f2', 'f3', 'f4', 'th')) else on)), p.get('mat_over'))
def _sc_pos(L, k): m = np.stack([L]*len(k)); m[:, :3, 3] *= np.stack([.6+.4*k, .7+.3*k, k], -1); return m
def dyn_parts(tau, B):
    for d in R_['dyn']:
        for s in (('L', 'R') if d['mir'] else ('C',)):
            sg = -1 if s == 'R' else 1; f = lambda b, P: ((B[b+'.'+s] if b in BL else B[b])@np.array([P[0], sg*P[1], P[2], 1.]))[:, :3]; a = f(d['b1'], d['A']); b = f(d['b2'], d['B']); D = np.linalg.norm(a-b, axis=1)
            x = np.broadcast_to(B['pelvis' if 'pelvis' in d['b1'] else d['b1']+('.'+s if d['b1'] in BL else '')][:, :3, 0], a.shape); F = frame(a-b, x+.02, a); sc = np.clip(D/(d['Lb']*1.10), .35, 1); on = tau > .30
            out(d['name']+'b.'+s, d['name']+'b', F, sc, sg < 0, on); Fr = F.copy(); Fr[:, :3, 3] = b; Fr = Fr@mT(np.stack([0*D, 0*D, d['Lr']*sc], -1)); out(d['name']+'r.'+s, d['name']+'r', Fr, sc, sg < 0, on)
# ------------------------------------------------------------------ car pieces: group -> (start, duration, pop (C-frame, left side), arc, [(axis, degrees, mode)])
SPEC = dict(
 nose=(.42, 1.45, (.10, .05, -.01), (.34, .16, .22), []), headlight=(.46, 1.45, (.09, .05, .02), (.36, .18, .24), []),
 hoodf=(.30, 1.55, (.03, .03, .10), (.10, .14, .58), [('y', -26, 'b')]), hoodr=(.22, 1.70, (-.02, .05, .13), (-.10, .20, .80), [('y', 34, 'b'), ('x', -18, 'b')]),
 fendert=(.32, 1.25, (.02, .12, .05), (.12, .62, .34), [('x', -38, 'b')]), fenderr=(.26, 1.60, (-.02, .13, .02), (-.10, .85, .30), [('z', 60, 'b')]),
 doorup=(.12, 1.90, (.0, .12, .04), (.10, .72, 1.05), [('y', -30, 'b')]), sideglass=(.12, 1.92, (.0, .13, .05), (.10, .72, 1.05), [('y', -30, 'b')]), mirror=(.02, 2.0, (.0, .10, .05), (.05, .80, 1.10), [('x', 60, 'b')]),
 doorlof=(.36, 1.55, (.04, .14, -.01), (.10, .55, .10), [('x', 50, 'b')]), doorlor=(.44, 1.65, (-.04, .14, -.01), (-.10, .60, .14), [('x', 65, 'b')]), skirt=(.16, 1.75, (.0, .11, -.02), (.0, .62, .02), [('x', 80, 'b')]), blade=(.12, 1.95, (.0, .14, -.02), (.0, .70, .04), [('x', -90, 'b')]),
 rearcabf=(.34, 1.70, (.0, .07, .11), (-.05, .55, .55), [('x', 40, 'b')]), rearcabr=(.24, 1.75, (-.04, .08, .11), (-.20, .60, .62), [('x', 55, 'b')]), louvres=(.40, 1.55, (.0, .03, .08), (-.10, .42, .50), [('x', 48, 'b')]),
 q_front=(.30, 1.75, (.03, .13, .02), (.05, .66, .18), [('y', 25, 'b')]), q_top=(.22, 1.60, (-.02, .13, .07), (-.10, .72, .30), [('y', -30, 'b')]), q_rear=(.18, 1.55, (-.06, .13, .02), (-.22, .66, .16), [('z', 30, 'b')]),
 tail=(.06, .95, (-.11, .05, .02), (-.42, .12, .10), []), tailtop=(.08, 1.15, (-.09, .04, .10), (-.40, .10, .42), [('y', -30, 'b')]), taillight=(.06, .97, (-.12, .05, .02), (-.44, .12, .10), []), diffuser=(.04, 1.05, (-.10, .05, -.02), (-.36, .14, .06), []),
 tailstrip=(.16, 1.3, (-.03, .12, .0), (-.15, .5, .15), [('z', 60, 'b')]),
 roofr=(.28, 1.50, (-.03, .05, .12), (-.25, .16, .62), [('y', 30, 'b')]), rooff=(.20, 1.80, (.04, .08, .12), (-.10, .30, .82), [('y', -70, 'b')]), screen=(.26, 1.70, (.05, .06, .10), (-.05, .24, .76), [('y', -60, 'b')]))
LATE = dict(q_front=.9, q_top=.8, q_rear=.7, rearcabf=1.0, rearcabr=.9, louvres=1.0, doorlof=.6, doorlor=.7, skirt=.8, blade=.7, fenderr=.5, doorup=1.5, sideglass=1.5, mirror=1.5, rooff=.5, screen=.4, roofr=.4, hoodf=.4, hoodr=.45, nose=.2, headlight=.2, fendert=.5)
CEN = {}; VTX = {}; PW = {}
def centres():
    for f in ('car', 'fit'):
        z = np.load(f'work/{f}.npz')
        for k in z.files:
            if k.endswith('/v'): v = z[k]; CEN[k[:-2]] = (v.min(0)+v.max(0))/2; VTX[k[:-2]] = v
def car_parts(tau, B):
    centres(); C0 = film.cframe(tau)@film.body(tau); used = set(); N = len(tau)
    for g, G in PN.G.items():
        t0, dur, pop, arc, rots = SPEC[g]; dur = dur+LATE.get(g, 0)*.35; b = G['bone']
        for i, n in enumerate(G['names']):
            used.add(n)
            for s, sg in (('L', 1), ('R', -1)):
                m = np.array([1, sg, 1.]); L = X.inv(REST[b])@G['M']; L = X.mir(L) if sg < 0 else L; bone = B[b+'.'+s] if b in BL else B[b]; c = CEN[n]*m
                st = t0+.10*rnd(n, 1)*(len(G['names']) > 2)+(.045 if sg < 0 else 0); u = (tau-st)/dur; e = lock(u, .03)
                op = ramp(tau, st-.02-.22*rnd(n, 2)-.05, st+.16)*(1-ramp(tau, st+dur*.35, st+dur*.8)); A = C0[:, :3, :3]
                off = (np.asarray(pop)*m)[None]*op[:, None]*1.0+(np.asarray(arc)*m)[None]*(bump(u)**1.2)[:, None]; off = (A@off[..., None])[..., 0]
                W = blend_at(C0, bone@L, e, c, off)
                for ax, deg, mode in rots:
                    f = bump(u) if mode == 'b' else e; dg = deg*(sg if ax in 'xz' else 1); W = W@X.T(c)@mR(ax, dg*f)@X.inv(X.T(c))
                for th in (1.25, 1.66, 6.20, 7.38, 8.40):                      # loose panels rattle on every impact
                    if st+dur < th+.6: j = osc(tau, th+.01*rnd(n, 3), .9+.9*rnd(n+s, 4), 13+5*rnd(n, 5), 9); W = W@X.T(c)@mR(['x', 'y', 'z'][int(rnd(n, 6)*3)], j)@X.inv(X.T(c))
                EV.append((float(st+dur*.98), 'lock', .5+.5*rnd(n, 7), b)); EV.append((float(st), 'pop', .4+.4*rnd(n, 8), b))
                out(n+'.'+s, n, W, 1.0, sg < 0, None, None, 'car'); PW[n+'.'+s] = (W, b, L, st, dur, sg)
    meta = {**json.load(open('work/car.json')), **json.load(open('work/fit.json'))}
    for n, mm in meta.items():                                           # interior, inner shell, ducts: stow and vanish
        if n in used: continue
        t0, dur = (.30, .42) if mm['grp'] in ('interior',) else ((.16, .50) if n in ('shell', 'liners') else (.10, .35)); k = 1-.9*eases((tau-t0)/dur); piv = X.T(np.array([-.2, 0, .45])) if mm['grp'] in ('interior', 'shell') else X.T(CEN[n])
        for s, sg in ((('L', 1), ('R', -1)) if mm['mir'] else (('C', 1),)):
            P = X.T((np.diag([1, sg, 1])@piv[:3, 3])); W = C0@P@mT(np.stack([0*tau]*3, -1)); W2 = W.copy(); W2[:, :3, 3] += -(W[:, :3, :3]@(P[:3, 3][:, None]))[..., 0]*k[:, None]; W2[:, :3, 3] = (C0@P)[:, :3, 3]-(C0[:, :3, :3]@P[:3, 3])*k[:, None]
            out(n+'.'+s, n, W2, k, sg < 0, tau < t0+dur*.92, None, 'car')
# ------------------------------------------------------------------ carrying arms: mount on the bone -> elbow -> bracket on the panel
ARMS = dict(nosea='l', noseb='l', lip='m', hl_bucket='m', hooda='ll', hoodb='ll', fenderba='mm', fenderbb='l', fenderaa='m', fenderab='m', doorba='ll', doorbb='l', dooraa='mm', doorab='mm', skirt='ss', blade='s', rearcabb='mm', rearcaba='m', louvres='s',
            quarteraba='m', quarterabb='m', quarterbba='l', quarterbbb='m', quarterbaa='m', quarterbab='m', tailbba='l', tailbbb='m', tailbaa='m', tailbab='s', difpanela='m', difpanelb='s', roofba='m', roofbb='s', roofaa='m', roofab='s', screen='mm', sideglass='s', mirror='s', splitter='s')
def arms(tau, B, lam):
    N = len(tau); up = np.array([0, 0, 1.]); C = B['root']
    for n, sizes in ARMS.items():
        V = VTX[n]; c = V.mean(0); _, _, vt = np.linalg.svd(V[::max(1, len(V)//4000)]-c, full_matrices=False); ex = np.ptp((V-c)@vt[0])
        for i, sz in enumerate(sizes):
            tgt = c+vt[0]*ex*(0 if len(sizes) == 1 else (.27 if i else -.27)); a0 = V[np.argmin(((V-tgt)**2).sum(1))].astype(float); inw = np.array([a0[0]*.92, 0, .46])-a0; inw /= np.linalg.norm(inw); a0 = a0+inw*.028; K = R_['link'][sz]
            for s, sg in (('L', 1), ('R', -1)):
                W, b, L, st, dur, _ = PW[n+'.'+s]; m = np.array([1, sg, 1.]); bone = B[b+'.'+s] if b in BL else B[b]; f = L@np.r_[a0*m, 1]; f = f[:3]; ax = np.array([0, 0, f[2]]) if b not in ('foot', 'chest') else np.array([0, 0, f[2]*.8+(.1 if b == 'chest' else -.05)]); mt = ax+(f-ax)*(.36 if b != 'chest' else .5); mz = np.full(N, mt[2])
                if b in ('thigh', 'shin', 'uarm', 'farm'): mt[2] = np.clip(mt[2], -.90*LEN[b], -.10*LEN[b]); mz = mt[2]*lam[LK[b]]          # mounts stay on the limb, and shorten with it
                elif b == 'chest': mt = np.clip(mt, [-.42, -.50, .10], [.25, .50, .92]); mz = mt[2]*(.35+.65*lam['spine'])
                elif b == 'wing': bone = B['chest']; mt = np.array([-.30+.10*i, sg*(.30+.12*rnd(n, 12)), .55+.12*rnd(n, 13)]); mz = mt[2]*(.35+.65*lam['spine'])          # wing panels hang from arms rooted in the back
                else: k_ = np.linalg.norm(mt); mt = mt*min(1., .34/max(k_, 1e-6)); mz = np.full(N, mt[2])
                A = (W@np.r_[a0*m, 1])[:, :3]; Mw = (bone@np.stack([np.full(N, mt[0]), np.full(N, mt[1]), mz, np.ones(N)], 1)[..., None])[:, :3, 0]; d = A-Mw; D = np.linalg.norm(d, axis=1); u = np.clip((tau-st)/dur, 0, 1); q = np.sin(np.pi*u); e = .06+.30*q*(1 if sz != 's' else .7); l = .5*np.sqrt(D*D+e*e)
                rad = (bone[:, :3, :3]@((f-ax)/max(np.linalg.norm(f-ax), 1e-6)))*.7+up*.55+bone[:, :3, 2]*(.5 if rnd(n, 11) > .5 else -.5); E, _ = ik(Mw, A, l, l, rad); nz = np.cross(d, E-Mw); nz = nz/np.maximum(np.linalg.norm(nz, axis=1, keepdims=True), 1e-9)
                grow = eases((tau-st+.04)/.25); fold = 1-.45*eases((tau-st-dur*.80)/(dur*.2)); on = (tau > st-.03) & (tau < st+dur+.06); tag = f'lk_{n}{i}'
                for j, (P0, P1) in enumerate(((Mw, E), (E, A))):
                    sc = np.clip(l/(K['Lb']*1.12), .25, 1)*fold*(.4+.6*grow); sc = np.maximum(sc, l/(K['Lb']+K['Lr'])*1.06); F = frame(P0-P1, nz, P0); out(f'{tag}b{j}.{s}', 'lk_b'+sz, F, sc, sg < 0, on); G = F.copy(); G[:, :3, 3] = P1; out(f'{tag}r{j}.{s}', 'lk_r'+sz, G@mT(np.stack([0*D, 0*D, K['Lr']*sc], -1)), sc, sg < 0, on)
                for P0, t_ in ((Mw, 'm'), (E, 'e')): out(f'{tag}{t_}.{s}', 'lk_j'+sz, frame(nz, d, P0), sc*1.05, sg < 0, on)
                nn = W[:, :3, :3]@(inw*m); out(f'{tag}f.{s}', 'lk_f'+sz, frame(nn, nz, A-nn*.022), 1.0, sg < 0, on)
def wheel_parts(tau, B):
    C0 = film.cframe(tau); Cb = C0@film.body(tau); af, ar = film.spin_angles(tau); st_ = film.STEER(tau)[:, 0]; N = len(tau)
    for ax, x, r, y, (b, M), (t0, dur), arc, tw in (('F', 1.38, .340, .822, PN.WHEEL['F'], (.34, 1.35), (.05, .72, .25), 40), ('R', -1.32, .362, .820, PN.WHEEL['R'], (.14, 1.25), (-.10, .78, .20), 35)):
        for s, sg in (('L', 1), ('R', -1)):
            L = X.inv(REST[b])@M; L = X.mir(L) if sg < 0 else L; u = (tau-t0-(.05 if sg < 0 else 0))/dur; e = lock(u, .03); hub = mT(np.tile([x, sg*y, r], (N, 1)))
            WA = C0@hub@mR('z', st_ if ax == 'F' else 0*tau); off = (np.array(arc)*[1, sg, 1])[None]*bump(u)[:, None]; off = (C0[:, :3, :3]@off[..., None])[..., 0]; W = blend(WA, B[b+'.'+s]@L, e, off)@mR('x', sg*tw*bump(u))
            sp = af if ax == 'F' else ar; free = 900*(1-np.exp(-np.maximum(tau-t0, 0)*.9)); sp = sp+free+osc(tau, 4.35, 0, 1, 1)
            EV.append((float(t0+dur), 'lock', 1.0, b))
            for k in ('tyre', 'rim', 'disc'): out(f'{k}{ax}.{s}', k+ax, W@mR('y', sp), 1.0, sg < 0, None, None, 'wheels')
            out(f'caliper{ax}.{s}', 'caliper'+ax, W@mR('y', np.full(N, -150. if ax == 'F' else -30.)), 1.0, sg < 0, None, None, 'wheels')
def bake(tau):
    OBJ.clear(); EV.clear(); B, lam = skeleton(tau); mech_parts(tau, B, lam); dyn_parts(tau, B); car_parts(tau, B); arms(tau, B, lam); wheel_parts(tau, B); return B, lam
def main():
    t = time.time(); f = np.arange(-1, film.NF+2); tau = film.story(f/film.FPS); B, lam = bake(tau); names = list(OBJ)
    np.savez('work/anim.npz', f=f, tau=tau, q=np.stack([cont(OBJ[n]['q']) for n in names]), p=np.stack([OBJ[n]['p'] for n in names]), s=np.stack([OBJ[n]['s'] for n in names]), v=np.stack([OBJ[n]['v'] for n in names]), **{'B/'+k: v.astype(np.float32) for k, v in B.items()})
    json.dump(dict(names=names, obj=[{k: OBJ[n][k] for k in ('mesh', 'src', 'mir', 'mat')} for n in names], ev=sorted(EV), NF=film.NF, FPS=film.FPS), open('work/anim.json', 'w'))
    print('baked', len(names), 'objects', len(f), 'frames', round(time.time()-t, 1), 's')
if __name__ == '__main__': main()
