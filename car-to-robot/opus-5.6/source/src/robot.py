"""the robot: skeleton + parts. left side designed, right side mirrored. -> work/mech.npz (meshes), work/robot.json (parts)"""
import numpy as np, json, sys, shapely.geometry as sg, shapely, time
from xform import *
import mech as M, prim as P, carparts as cp
from cut2d import S, Shape, spline
from mech import GUN, EDGE, STEEL, DARK, BRASS, CHROME, RUBBER, GLOW, PAINT
J = dict(hip=(0, .43, 3.45), knee=(.07, .60, 1.95), ankle=(-.06, .70, .52), shoulder=(-.06, 1.22, 5.34), elbow=(-.16, 1.52, 4.02), wrist=(.08, 1.56, 2.80))
def bones():
    B = {'root': T(), 'pelvis': T(0, 0, 3.55), 'spine': T(0, 0, 3.98), 'chest': T(0, 0, 4.55), 'neck': T(-.06, 0, 5.74), 'head': T(.03, 0, 5.92)}
    L = {'clav': T(-.06, .62, 5.34), 'pauld': T(*J['shoulder']), 'uarm': aim(J['shoulder'], J['elbow']), 'farm': aim(J['elbow'], J['wrist']), 'hand': aim(J['wrist'], np.array(J['wrist'])+(.10, .0, -1)),
         'thigh': aim(J['hip'], J['knee']), 'shin': aim(J['knee'], J['ankle']), 'foot': T(*J['ankle']), 'wing': T(-.50, .36, 5.42)}
    return B, L
BC, BL = bones()
LEN = dict(uarm=np.linalg.norm(np.subtract(J['elbow'], J['shoulder'])), farm=np.linalg.norm(np.subtract(J['wrist'], J['elbow'])), thigh=np.linalg.norm(np.subtract(J['knee'], J['hip'])), shin=np.linalg.norm(np.subtract(J['ankle'], J['knee'])))
PARTS = []; MESH = {}
FRONT = basis((0, 1, 0), (0, 0, 1), (1, 0, 0))        # sheet (u,v,h) -> (y,z,x)
def face(phi, r, z, tilt=0, y0=0, roll=0):
    """frame for a sheet part on a limb: phi 0 front, 90 outward, 180 back, -90 inward"""
    return T(0, y0, z)@R('z', phi)@T(r, 0, 0)@R('y', -tilt)@R('x', roll)
REL = {}
def add(name, bone, part, L=np.eye(4), side=None, ang=30, **k):
    """register a part; bone in the left/centre set. centre bones with side=True get mirrored copies too"""
    if name in MESH: raise KeyError(name)
    MESH[name] = M.finish(part, ang)
    both = bone in BL if side is None else side
    PARTS.append(dict(name=name, mesh=name, bone=bone, L=np.asarray(L).tolist(), mir=bool(both), **k))
def sheet(p):         # reorient (u,v,h) geometry to (h,u,v)=(x,y,z)
    return p[0][:, [2, 0, 1]], p[1], p[2]
def outline(w, L, st=0, c=.02, k=.72):
    h = L/2; a = w/2
    if st == 0: q = [(-a, -h), (a, -h), (a, h), (-a, h)]
    if st == 1: q = [(-a*k, -h), (a*k, -h), (a, h*.35), (a, h), (-a, h), (-a, h*.35)]                      # tapers down
    if st == 2: q = [(-a, -h), (a, -h), (a, -h*.35), (a*k, h), (-a*k, h), (-a, -h*.35)]                   # tapers up
    if st == 3: q = [(-a*k, -h), (a*k, -h), (a, -h*.55), (a, h*.5), (a*.55, h), (-a*.55, h), (-a, h*.5), (-a, -h*.55)]
    if st == 4: q = [(0, -h), (a*.8, -h*.82), (a, -h*.3), (a*.86, h*.70), (a*.4, h), (-a*.4, h), (-a*.86, h*.70), (-a, -h*.3), (-a*.8, -h*.82)]   # blade / shield
    if st == 5: q = [(-a, -h), (a*.55, -h), (a, -h*.6), (a, h*.8), (a*.7, h), (-a*.4, h), (-a, h*.55)]     # asymmetric
    if st == 6: q = [(-a*.55, -h), (a, -h), (a, h*.55), (a*.4, h), (-a*.7, h), (-a, h*.8), (-a, -h*.6)]
    return M.chamfer_poly(sg.Polygon(q), c)
def pl(w, L, st=0, t=.026, seed=0, lv=2, Rc=None, fold=None, mat=GUN, det=1.0, k=.72, c=.02, mats=None):
    p = M.plate(outline(w, L, st, c, k), t, seed, lv, mat=mat, det=det, mats=mats)
    if Rc or fold:
        def fn(V):
            if Rc: V = M.curl(V, 0, Rc)
            for f in (fold or []): V = M.fold(V, *f)
            return V
        p = M.warp(p, fn, .035 if Rc else .05)
    return sheet(p)
def strut(name, bone, A, B, r, k=.55, seed=0, **kw):
    """static hydraulic between two points of one bone"""
    A = np.array(A, float); B = np.array(B, float); L = np.linalg.norm(B-A); F = aim(A, B, (1, .01, .02) if abs((B-A)[0])/L < .9 else (0, 0, 1))
    add(name+'b', bone, M.barrel(L*k, r, seed), F, **kw); add(name+'r', bone, M.mv(M.rod(L*(1-k)+.02, r*.52), None, (0, 0, 0)), F@T(0, 0, -L*k+.02), **kw)
DYN = []
def dyn(name, b1, A, b2, B, r, seed=0, k=.58, side=True, mat=GUN):
    """hydraulic whose ends live on two different bones: solved per frame. A/B are points in each bone's local frame"""
    f = lambda b: BL.get(b, BC.get(b)); wa = f(b1)@np.r_[A, 1]; wb = f(b2)@np.r_[B, 1]; L = np.linalg.norm((wa-wb)[:3])
    MESH[name+'b'] = M.finish(M.barrel(L*k, r, seed, mat)); MESH[name+'r'] = M.finish(M.rod(L*k*1.02, r*.50))
    DYN.append(dict(name=name, b1=b1, A=list(map(float, A)), b2=b2, B=list(map(float, B)), Lb=L*k, Lr=L*k*1.02, r=r, mir=side))

# ================================================================= limbs
def thigh():
    b = 'thigh'; L = LEN['thigh']
    add('th_core', b, M.block(.21, .18, 1.02, 11), T(0, 0, -.74))
    for s in (1, -1): add(f'th_truss{s}', b, M.truss(L, .215, .036, 5, 1), T(0, s*.150, 0)@(np.eye(4) if s > 0 else R('z', 180)))
    add('hip_drum', b, M.mv(M.drum(.225, .44, 3, 46), P.rot('x', np.pi/2)), T(0, 0, 0), spin=1)
    add('hip_cap', b, M.mv(M.drum(.15, .10, 5), P.rot('x', np.pi/2)), T(0, .265, 0))
    for i, y in enumerate((.082, -.082)): strut(f'th_quad{i}', b, (.185, y, -.20), (.150, y*.9, -1.36), .052, .60, i)
    for i, y in enumerate((.095, -.095)): add(f'th_ham{i}', b, M.damper(1.0, .062, i), T(-.185, y, -.26)@R('y', 2))
    # outer shells : overlapping plates down the limb
    add('th_o1', b, pl(.33, .56, 3, .034, 21, 3, Rc=.30), face(84, .245, -.50, -3))
    add('th_o2', b, pl(.29, .50, 1, .032, 22, 3, Rc=.28), face(84, .232, -1.02, 4))
    add('th_oh', b, pl(.30, .30, 4, .030, 23, 2, Rc=.24), face(90, .285, -.13, -10))
    add('th_i1', b, pl(.27, .46, 3, .028, 24, 3, Rc=.30), face(-88, .205, -.56, 0)); add('th_i2', b, pl(.24, .42, 1, .028, 25, 2, Rc=.30), face(-88, .200, -1.03, 3))
    add('th_b1', b, pl(.25, .50, 4, .030, 26, 3, Rc=.22), face(180, .262, -.52, -4)); add('th_b2', b, pl(.21, .44, 4, .028, 27, 2, Rc=.20), face(180, .255, -.98, 5))
    for i, (p, r, z0, z1) in enumerate(((40, .235, -.22, -1.30), (52, .245, -.26, -1.34), (128, .25, -.20, -1.30), (-42, .225, -.25, -1.28), (-135, .235, -.22, -1.30))):
        c, s = np.cos(np.radians(p)), np.sin(np.radians(p)); add(f'th_h{i}', b, M.hose([(c*r*.62, s*r*.62, z0+.05), (c*r, s*r, z0-.06), (c*r*1.05, s*r*1.05, (z0+z1)/2+.04*(-1)**i), (c*r*.98, s*r*.98, z1+.10), (c*r*.60, s*r*.60, z1-.02)], .0165-.002*(i % 3), i, ribs=i % 2 == 0))
    # front guard : painted, layered, under the real rear-cabin panel
    add('th_f1', b, pl(.30, .62, 4, .040, 31, 3, Rc=.26, mats=[PAINT, PAINT, GUN, STEEL]), face(0, .262, -.60, 3)); add('th_f2', b, pl(.24, .34, 1, .034, 32, 2, Rc=.24), face(0, .245, -1.10, 6))
    add('th_f3', b, pl(.22, .20, 2, .034, 33, 2, Rc=.24), face(0, .272, -.21, -9))
def shin():
    b = 'shin'; L = LEN['shin']
    add('kn_drum', b, M.mv(M.drum(.180, .42, 7, 40), P.rot('x', np.pi/2)), T(0, 0, 0), spin=1)
    for s in (1, -1): add(f'kn_cap{s}', b, M.mv(M.drum(.115, .09, 8), P.rot('x', np.pi/2)), T(0, s*.245, 0))
    add('sh_core', b, M.block(.24, .21, 1.02, 12), T(0, 0, -.72))
    for s in (1, -1): add(f'sh_truss{s}', b, M.truss(L, .22, .036, 5, 2), T(0, s*.165, 0)@(np.eye(4) if s > 0 else R('z', 180)))
    add('kn_guard', b, pl(.30, .40, 4, .045, 41, 2, Rc=.20, mats=[PAINT, PAINT, PAINT, GUN]), face(0, .262, .055, -4)); add('kn_guard2', b, pl(.20, .22, 4, .03, 42, 2, Rc=.16), face(0, .305, .060, -4))
    add('sh_f1', b, pl(.25, .92, 4, .036, 43, 4, Rc=.24), face(0, .235, -.66, 2)); add('sh_f2', b, pl(.13, .70, 4, .028, 44, 2, Rc=.16, mats=[STEEL, GUN, BRASS]), face(0, .275, -.64, 2))
    add('sh_i1', b, pl(.34, .56, 3, .034, 45, 3, Rc=.32), face(-80, .240, -.42, -4)); add('sh_i2', b, pl(.30, .48, 1, .032, 46, 3, Rc=.30), face(-82, .236, -.93, 5))
    add('sh_o1', b, pl(.30, .54, 3, .030, 47, 3, Rc=.30), face(82, .235, -.42, -4)); add('sh_o2', b, pl(.27, .46, 1, .030, 48, 3, Rc=.30), face(84, .230, -.93, 5))
    for i, y in enumerate((.088, -.088)): add(f'sh_calf{i}', b, M.motor(.080, .46, i), T(-.205, y, -.18)); strut(f'sh_ach{i}', b, (-.215, y, -.60), (-.12, y*.8, -1.36), .046, .52, 3+i)
    add('sh_b1', b, pl(.30, .52, 4, .032, 49, 3, Rc=.22), face(180, .315, -.42, -5)); add('sh_b2', b, pl(.22, .40, 4, .030, 50, 2, Rc=.20), face(180, .285, -.92, 9))
    for i, (p, r, z0, z1) in enumerate(((36, .25, -.16, -1.26), (-36, .25, -.16, -1.26), (125, .27, -.14, -1.25), (140, .28, -.18, -1.20), (-130, .27, -.15, -1.25))):
        c, s = np.cos(np.radians(p)), np.sin(np.radians(p)); add(f'sh_h{i}', b, M.hose([(c*r*.6, s*r*.6, z0+.05), (c*r, s*r, z0-.07), (c*r*1.06, s*r*1.06, (z0+z1)/2+.05*(-1)**i), (c*r*.94, s*r*.94, z1+.12), (c*r*.55, s*r*.55, z1)], .0165-.002*(i % 3), 10+i, ribs=i % 2 == 1))
    add('sh_axle', b, M.mv(M.cyl(-.20, .16, .055, .006, 32, STEEL), P.rot('x', -np.pi/2)), T(-.22, .30, -.62)); add('sh_arm', b, M.truss(.62, .13, .05, 3, 4), T(-.02, .22, -.10)@R('y', 21))
def foot():
    b = 'foot'
    add('an_drum', b, M.mv(M.drum(.135, .40, 9, 32), P.rot('x', np.pi/2)), T(0, 0, 0), spin=1); add('an_ball', b, M.mv(M.drum(.12, .30, 10), P.rot('y', np.pi/2)), T(0, 0, -.10))
    def sole(pts, z0, z1, seed, mat=GUN):
        q = M.ext(M.chamfer_poly(sg.Polygon(pts), .035), z0, z1, .012, mat); tr = []; g = sg.Polygon(pts).buffer(-.025); x0, y0, x1, y1 = g.bounds
        for x in np.arange(x0+.03, x1, .075):
            c = g.intersection(shapely.unary_union([sg.Polygon([(x, -1), (x+.045, -1), (x+.045+.06, 0), (x+.045, 1), (x, 1), (x+.06, 0)])])); tr.append(M.ext(c, z0-.026, z0+.004, .005, DARK))
        return M.jn(q, *tr)
    add('ft_mid', b, sole([(-.20, -.24), (.30, -.27), (.30, .30), (-.20, .27)], -.494, -.400, 1)); add('ft_toe', b, sole([(.32, -.27), (.74, -.21), (.80, -.05), (.80, .12), (.72, .26), (.32, .30)], -.494, -.415, 2)); add('ft_heel', b, sole([(-.22, -.22), (-.22, .24), (-.44, .19), (-.52, .06), (-.52, -.06), (-.44, -.18)], -.494, -.400, 3))
    add('ft_blk', b, M.block(.42, .34, .24, 14), T(.06, 0, -.30)); add('ft_heelb', b, M.block(.22, .30, .26, 15), T(-.32, 0, -.28)@R('y', -10))
    for i, y in enumerate((.17, -.17)): strut(f'ft_p{i}', b, (.02, y, -.06), (.56, y*1.05, -.36), .040, .56, 6+i); strut(f'ft_hp{i}', b, (-.05, y*.8, -.02), (-.40, y*.9, -.33), .034, .54, 8+i)
    for s in (1, -1): add(f'ft_side{s}', b, pl(.62, .20, 5 if s > 0 else 6, .034, 61+s, 3), T(.08, s*.30, -.30)@R('z', 90*s)@R('y', -14))
    for i, y in enumerate((-.13, .0, .13)): add(f'ft_rib{i}', b, pl(.105, .52, 4, .030, 64+i, 2, Rc=.12), T(.42, y, -.27)@R('y', 58)@R('z', 0))
    for i, y in enumerate((.10, -.10)): add(f'ft_claw{i}', b, M.sheet_claw(.30, .09, .05, i) if hasattr(M, 'sheet_claw') else M.block(.24, .07, .09, 70+i), T(-.56, y, -.42)@R('y', 24))
def pelvis():
    b = 'pelvis'
    add('pv_core', b, M.block(.44, .52, .42, 16), T(-.02, 0, .02)); add('pv_axle', b, M.mv(M.cyl(-.58, .58, .105, .01, 40, STEEL), P.rot('x', np.pi/2)), T(0, 0, -.10))
    add('pv_f1', b, pl(.34, .60, 4, .045, 71, 3, fold=[(1, -.02, .30, .03)], mats=[PAINT, PAINT, GUN, STEEL]), T(.262, 0, -.07)@R('y', 4)); add('pv_f2', b, pl(.17, .40, 4, .032, 72, 2), T(.312, 0, -.09)@R('y', 2))
    add('pv_f3', b, pl(.24, .26, 5, .034, 73, 2), T(.250, .245, .10)@R('z', 26)@R('y', -8), side=True); add('pv_s1', b, pl(.36, .52, 4, .040, 74, 3, Rc=.42, mats=[PAINT, PAINT, GUN]), T(.02, .640, .02)@R('z', 90)@R('y', -16), side=True)
    add('pv_s2', b, pl(.26, .38, 4, .032, 75, 2, Rc=.36), T(.03, .688, .05)@R('z', 90)@R('y', -16), side=True); add('pv_f4', b, pl(.26, .44, 4, .034, 76, 3, Rc=.30), T(.235, .455, .02)@R('z', 48)@R('y', -10), side=True)
    add('pv_b1', b, pl(.46, .50, 4, .040, 77, 3, Rc=.60), T(-.285, 0, .0)@R('z', 180)@R('y', -4)); add('pv_b2', b, pl(.26, .36, 5, .034, 78, 2), T(-.225, .34, .04)@R('z', 150)@R('y', -8), side=True)
    for i, y in enumerate((.20, .30)): add(f'pv_h{i}', b, M.hose([(.20, y*.5, .22), (.26, y, .16), (.22, y+.16, .0), (.10, y+.20, -.10)], .016, 20+i, ribs=i == 0), side=True)
    dyn('dy_hipf', 'pelvis', (.20, .26, .12), 'thigh', (.20, .0, -.30), .040, 21); dyn('dy_hipb', 'pelvis', (-.22, .24, .10), 'thigh', (-.20, .02, -.34), .042, 22)
def spine():
    b = 'spine'
    for i in range(5): add(f'sp_v{i}', b, M.vertebra(.34, .150, .24, i), T(-.06, 0, -.27+i*.155), link=('pelvis', 'chest', (i+.5)/5))
    for i, (z, w) in enumerate(((-.20, .185), (.0, .205), (.20, .225))): add(f'sp_a{i}', b, pl(w, .185, 3, .034, 81+i, 2, Rc=.30), T(.235+.018*i, w*.54, z)@R('z', 17)@R('y', -3+i*2), side=True, link=('pelvis', 'chest', (i+.8)/3.6))
    for i, z in enumerate((-.14, .08, .30)): add(f'sp_o{i}', b, pl(.24, .20, 5, .030, 85+i, 2, Rc=.28), T(.09, .345+.012*i, z-.04)@R('z', 74)@R('y', -4), side=True, link=('pelvis', 'chest', (i+.7)/3.4))
    for i, z in enumerate((-.10, .16)): add(f'sp_b{i}', b, pl(.30, .24, 3, .030, 88+i, 2, Rc=.40), T(-.225, .20, z)@R('z', 160), side=True, link=('pelvis', 'chest', (i+.7)/2.4))
    add('sp_core', b, M.mv(M.motor(.165, .80, 2), None, (0, 0, .42)), T(-.02, 0, 0), link=('pelvis', 'chest', .5))
    dyn('dy_ab1', 'pelvis', (.17, .20, .20), 'chest', (.24, .36, -.02), .042, 23); dyn('dy_ab2', 'pelvis', (.02, .36, .18), 'chest', (.02, .52, .02), .044, 24); dyn('dy_ab3', 'pelvis', (-.20, .22, .20), 'chest', (-.26, .40, .0), .042, 25); dyn('dy_ab4', 'pelvis', (.12, .33, .20), 'chest', (.20, .20, .02), .030, 26)
def chest():
    b = 'chest'
    add('ch_core', b, M.block(.52, .86, .86, 17), T(-.10, 0, .52)); add('ch_low', b, M.block(.44, .60, .22, 18), T(-.02, 0, .03))
    add('ch_yoke', b, M.mv(M.cyl(-1.02, 1.02, .125, .012, 48, STEEL), P.rot('x', np.pi/2)), T(-.06, 0, .79))
    for i in range(4): add(f'ch_rib{i}', b, pl(.52-.03*i, .150, 5, .034, 91+i, 2, Rc=.42), T(-.06, .475+.03*i, .08+.185*i)@R('z', 72)@R('y', -6), side=True)
    for i in range(3): add(f'ch_ribf{i}', b, pl(.30, .16, 6, .030, 95+i, 2, Rc=.34), T(.235+.02*i, .30, .02+.17*i)@R('z', 24), side=True)
    a, c = M.turbine(.205, .16, 19); q = P.rot('y', -np.pi/2)
    add('ch_fan', b, M.mv(a, q), T(-.44, .34, .56)@R('z', -8)@R('y', 6), side=True); add('ch_fanb', b, M.mv(c, q), T(-.44, .34, .56)@R('z', -8)@R('y', 6), side=True, spinx=9.0)
    for i in range(6): add(f'ch_sp{i}', b, M.vertebra(.24, .135, .20, i), T(-.40, 0, .06+.15*i)@R('z', 180))
    add('ch_bk1', b, pl(.34, .44, 4, .036, 101, 3, Rc=.50), T(-.405, .33, .92)@R('z', 168)@R('y', -24), side=True); add('ch_bk2', b, pl(.32, .40, 1, .034, 102, 3, Rc=.50), T(-.40, .34, .14)@R('z', 168)@R('y', 6), side=True)
    # reactor behind the split hood
    a, c = M.turbine(.165, .12, 13); q = P.rot('y', np.pi/2); RE = T(.625, 0, .765)@R('y', 6); add('ch_eye', b, M.mv(a, q), RE); add('ch_eyeb', b, M.mv(c, q), RE, spinx=14.0)
    add('ch_bez', b, M.mv(M.jn(M.lat([(.110, -.24), (.140, -.24), (.166, -.18), (.166, .010), (.158, .024), (.139, .024), (.134, .010)], 64, 'z', mats=[DARK, GUN, GUN, EDGE, STEEL, EDGE]), *M.ringbolts(.1485, 12, .022, .0055)), q), RE)          # housing between the hood halves
    add('ch_glow', b, M.jn(M.mv(M.lat([(.118, -.004), (.128, -.004), (.128, .004), (.118, .004), (.118, -.004)], 60, 'z', GLOW), P.rot('y', np.pi/2))), RE@T(.016, 0, 0))
    for i, (y, z) in enumerate(((.14, .30), (.20, .42), (.26, .30), (.32, .44))): add(f'ch_h{i}', b, M.hose([(.18, y*.5, z-.20), (.30, y, z-.12), (.33, y+.05, z+.12), (.22, y+.12, z+.34)], .018, 30+i, ribs=i % 2 == 0), side=True)
    for i in range(3): add(f'ch_col{i}', b, pl(.30, .17, 5, .032, 105+i, 2, Rc=.28), T(.14-.14*i, .24+.035*i, 1.15+.02*i)@R('z', 36+42*i)@R('y', -30), side=True)
    # exhaust stacks over the shoulders
    for i in range(2): add(f'ch_ex{i}', b, M.jn(M.lat([(.028, .0), (.040, .0), (.040, .30), (.048, .32), (.048, .42), (.040, .425), (.034, .42), (.034, .1)][::-1], 28, 'z', STEEL)), T(-.42, .16+.115*i, 1.02)@R('y', -20)@R('x', -8), side=True)
def shoulder():
    add('cl_arm', 'clav', M.block(.24, .46, .22, 19), T(-.02, .22, 0)); add('cl_p', 'clav', pl(.30, .42, 5, .032, 111, 2, Rc=.30), T(.12, .28, .03)@R('x', 90)); 
    dyn('dy_cl', 'chest', (.16, .52, .40), 'pauld', (.05, .02, -.16), .044, 31); dyn('dy_cl2', 'chest', (-.30, .50, .44), 'pauld', (-.12, .02, -.14), .044, 32)
    b = 'pauld'
    add('pa_drum', b, M.mv(M.drum(.225, .38, 13, 44), P.rot('x', np.pi/2)), T(0, .02, 0), spin=1); add('pa_u1', b, pl(.52, .34, 5, .036, 112, 3, Rc=.32), T(.0, .20, .20)@R('z', 90)@R('y', -58)); add('pa_u2', b, pl(.46, .30, 6, .034, 113, 3, Rc=.32), T(.02, .285, .02)@R('z', 90)@R('y', -14))
    add('pa_ax', b, M.mv(M.cyl(-.16, .22, .055, .006, 32, STEEL), P.rot('x', -np.pi/2)), T(-.44, .20, .06)); add('pa_arm', b, M.truss(.46, .13, .05, 2, 5), T(-.02, .10, .02)@R('y', 97))
def uarm():
    b = 'uarm'; L = LEN['uarm']
    add('ua_core', b, M.block(.17, .15, .78, 20), T(0, 0, -.66))
    for s in (1, -1): add(f'ua_truss{s}', b, M.truss(L, .175, .032, 4, 3), T(0, s*.125, 0)@(np.eye(4) if s > 0 else R('z', 180)))
    for i, y in enumerate((.06, -.06)): strut(f'ua_tri{i}', b, (-.145, y, -.22), (-.10, y, -1.14), .042, .56, 11+i)
    add('ua_o1', b, pl(.29, .50, 4, .034, 121, 3, Rc=.24, mats=[PAINT, PAINT, GUN, STEEL]), face(88, .205, -.52, -3)); add('ua_o2', b, pl(.24, .36, 1, .030, 122, 2, Rc=.22), face(88, .190, -.93, 4))
    add('ua_f1', b, pl(.22, .46, 3, .030, 123, 3, Rc=.20), face(4, .188, -.54, -2)); add('ua_i1', b, pl(.23, .48, 3, .028, 124, 2, Rc=.24), face(-88, .172, -.60, 0)); add('ua_b1', b, pl(.22, .50, 4, .030, 125, 3, Rc=.20), face(180, .205, -.56, 0))
    dyn('dy_bic1', 'uarm', (.135, .055, -.34), 'farm', (.120, .050, -.22), .040, 33); dyn('dy_bic2', 'uarm', (.135, -.055, -.34), 'farm', (.120, -.050, -.22), .040, 34)
    for i, (p, r) in enumerate(((45, .195), (-48, .19), (135, .20), (-135, .19))): c, s = np.cos(np.radians(p)), np.sin(np.radians(p)); add(f'ua_h{i}', b, M.hose([(c*r*.6, s*r*.6, -.12), (c*r, s*r, -.24), (c*r*1.05, s*r*1.05, -.66), (c*r, s*r, -1.05), (c*r*.6, s*r*.6, -1.18)], .0145, 40+i, ribs=i % 2 == 0))
def farm():
    b = 'farm'; L = LEN['farm']
    add('el_drum', b, M.mv(M.drum(.150, .36, 15, 34), P.rot('x', np.pi/2)), T(), spin=1); add('el_cap', b, M.mv(M.drum(.10, .08, 16), P.rot('x', np.pi/2)), T(0, .21, 0)); add('el_g', b, pl(.24, .30, 4, .034, 131, 2, Rc=.17), face(180, .205, .0, 0))
    add('fa_core', b, M.block(.20, .18, .92, 21), T(0, 0, -.64))
    for s in (1, -1): add(f'fa_truss{s}', b, M.truss(L, .18, .032, 4, 4), T(0, s*.14, 0)@(np.eye(4) if s > 0 else R('z', 180)))
    add('fa_f1', b, pl(.27, .78, 4, .036, 132, 4, Rc=.22), face(6, .222, -.62, 2)); add('fa_f2', b, pl(.15, .56, 4, .028, 133, 2, Rc=.15, mats=[PAINT, STEEL, PAINT]), face(6, .262, -.58, 2))
    add('fa_i1', b, pl(.30, .56, 3, .032, 134, 3, Rc=.26), face(-86, .212, -.46, -3)); add('fa_i2', b, pl(.25, .40, 1, .030, 135, 2, Rc=.24), face(-86, .205, -.90, 4)); add('fa_b1', b, pl(.27, .72, 4, .034, 136, 4, Rc=.22), face(180, .225, -.60, 0))
    add('fa_o1', b, pl(.30, .84, 3, .034, 137, 4, Rc=.28), face(88, .215, -.60, 0))
    for i, (p, r) in enumerate(((44, .235), (-44, .23), (136, .235), (-136, .23))): c, s = np.cos(np.radians(p)), np.sin(np.radians(p)); strut(f'fa_s{i}', b, (c*r*.9, s*r*.9, -.18), (c*r*.72, s*r*.72, -1.12), .034, .58, 14+i)
    add('wr_ring', b, M.jn(M.lat([(.10, -.05), (.165, -.05), (.175, -.04), (.175, .02), (.165, .03), (.10, .03), (.10, -.05)], 48, 'z', GUN), *M.ringbolts(.14, 10, .03, .009)), T(0, 0, -L+.06))
def finger(n, l, r, seed):
    """one phalanx, z=0 .. -l, palm side = -x ... built as knuckle + body + pad"""
    k = M.mv(M.drum(r*1.18, r*2.0, seed), P.rot('x', np.pi/2)); body = M.block(r*1.7, r*1.55, l*.74, seed)
    pad = M.ext(outline(r*1.4, l*.62, 0, r*.25), 0, r*.30, r*.10, RUBBER); pad = M.mv(sheet(pad), P.rot('z', np.pi), (-r*.92, 0, -l*.54))
    top = M.mv(sheet(M.plate(outline(r*1.9, l*.80, 4, r*.3), r*.45, seed, 1)), None, (r*.92, 0, -l*.48)); return M.jn(k, M.mv(body, None, (0, 0, -l*.54)), pad, top)
FING = [('f1', .115, .235, .0), ('f2', .040, .255, .0), ('f3', -.037, .245, .0), ('f4', -.108, .215, .0)]     # y offset, length of first phalanx (index outermost? thumb side = +x front)
def hand():
    b = 'hand'
    add('ha_wr', b, M.mv(M.drum(.105, .22, 17), P.rot('x', np.pi/2)), T(0, 0, 0)); add('ha_palm', b, M.block(.30, .135, .30, 22), T(.0, 0, -.22))
    add('ha_back', b, pl(.30, .30, 1, .034, 141, 3, k=.86), T(0, .085, -.21)@R('z', 90)); add('ha_knk', b, pl(.31, .09, 0, .040, 142, 2), T(0, .095, -.355)@R('z', 90)@R('y', 14))
    for i, y in enumerate((.09, .03, -.03, -.09)): add(f'ha_t{i}', b, M.mv(M.rod(.24, .010, False), None), T(y, .108, -.08)@R('x', 2))
    for i, (n, x, l, _) in enumerate(FING):
        r = .036 if i < 3 else .032
        for j, (s, q) in enumerate((('a', 1.0), ('b', .72), ('c', .58))): add(n+s+'_m', n+s, finger(n, l*q, r*(1-.09*j), 150+i*3+j))
    for j, (s, q) in enumerate((('a', .20), ('b', .165), ('c', .13))): add('th'+s+'_m', 'th'+s, finger('th', q, .042*(1-.08*j), 170+j))
def finger_bones():
    H = BL['hand']; 
    for i, (n, x, l, _) in enumerate(FING):
        # hand frame: x front, y outward (back of the hand), fingers spread along x
        F = H@T(x, .0, -.385)@R('z', 90); 
        for j, (s, q) in enumerate((('a', 1.0), ('b', .72), ('c', .58))): BL[n+s] = F@R('y', [10, 22, 18][j]); F = BL[n+s]@T(0, 0, -l*q)
    F = H@T(.155, -.03, -.14)@R('y', 52)@R('z', 55)
    for j, (s, q) in enumerate((('a', .20), ('b', .165), ('c', .13))): BL['th'+s] = F@R('y', [8, 18, 14][j]); F = BL['th'+s]@T(0, 0, -q)
def neck():
    b = 'neck'
    add('nk_col', b, M.jn(M.lat([(.095, -.135), (.225, -.140), (.246, -.128), (.250, -.105), (.238, -.088), (.190, -.074), (.160, -.052), (.095, -.050)], 64, 'z', mats=[DARK, EDGE, GUN, EDGE, STEEL, GUN, EDGE]), *M.ringbolts(.214, 14, -.081, .0065)))          # collar: closes the throat of the chest
    add('nk_blk', b, M.block(.27, .50, .22, 23), T(-.17, 0, -.20)); add('nk_sd', b, M.block(.22, .15, .15, 27), T(.03, .235, -.215)@R('z', 14), side=True)
    add('nk_core', b, M.jn(*[M.lat([(1e-4, z), (.105-.006*i, z), (.112-.006*i, z+.008), (.112-.006*i, z+.034), (.105-.006*i, z+.042), (1e-4, z+.042)], 40, 'z', [GUN, STEEL][i % 2]) for i, z in enumerate(np.arange(-.08, .20, .052))]))
    for i, a in enumerate((35, 80, 140)): c, s = np.cos(np.radians(a)), np.sin(np.radians(a)); strut(f'nk_p{i}', b, (c*.165, s*.165, -.03), (c*.12, s*.12, .22), .020, .55, 18+i, side=True); add(f'nk_h{i}', b, M.hose([(c*.19, s*.22, -.06), (c*.18, s*.20, .08), (c*.14, s*.15, .20), (c*.10, s*.12, .22)], .013, 50+i, ribs=True), T()@R('z', 14), side=True)

HS = 1.16                                                              # the helmet was drawn at 1.0, worn a size larger
def strut_head(name, bone, A, B, r, k=.55, seed=0, **kw): strut(name, bone, np.array(A)*HS, np.array(B)*HS, r*HS, k, seed, **kw)
def add_head(name, bone, part, L=np.eye(4), side=None, **k):
    part = (np.asarray(part[0])*HS, part[1], part[2]); L = np.array(L, float); L[:3, 3] *= HS
    if bone in ('brow', 'lid'): L = inv(BL[bone])@BC['head']@L          # facets are given in head space
    add(name, bone, part, L, side, **k)
LINK = {}
def links():
    """shared pieces of the arms that carry the car's panels while they travel"""
    for k, r, Lb, Lr in (('s', .019, .30, .32), ('m', .027, .40, .43), ('l', .036, .50, .54)):
        MESH['lk_b'+k] = M.finish(M.barrel(Lb, r, 300)); MESH['lk_r'+k] = M.finish(M.rod(Lr, r*.56)); MESH['lk_j'+k] = M.finish(M.drum(r*1.75, r*3.3, 301))
        q = M.plate(M.chamfer_poly(sg.box(-r*3.4, -r*2.2, r*3.4, r*2.2), r*.7), r*.5, 302, 1); lug = [M.mv(M.block(r*1.5, r*.55, r*2.4, 303), None, (0, s*r*1.05, r*1.2)) for s in (1, -1)]
        MESH['lk_f'+k] = M.finish(M.jn(q, *lug, *[M.mv(M.B(r*.30, 1), None, (sx*r*2.7, sy*r*1.6, r*.5)) for sx in (1, -1) for sy in (1, -1)])); LINK[k] = dict(r=r, Lb=Lb, Lr=Lr)
def save():
    cp.OUT.clear(); cp.META.clear()
    for k, (V, F, N, m) in MESH.items(): cp.put(k, V, F, N, m, M.MATS, mir=False)
    cp.save('work/mech.npz')
    json.dump(dict(parts=PARTS, dyn=DYN, link=LINK, BC={k: v.tolist() for k, v in BC.items()}, BL={k: v.tolist() for k, v in BL.items()}), open('work/robot.json', 'w'))
def build():
    t = time.time(); finger_bones(); import head; head.head_bones(BL, BC['head'])
    for f in (thigh, shin, foot, pelvis, spine, chest, shoulder, uarm, farm, hand, neck): f()
    head.build(add_head, dyn, pl, strut_head, face); links()
    save(); print('robot', len(PARTS), 'left/centre parts', sum(1+p['mir'] for p in PARTS)+4*len(DYN), 'objects', sum(sum(len(f) for f in m[1]) for m in MESH.values()), 'faces', round(time.time()-t, 1), 's')
if __name__ == '__main__': build()
