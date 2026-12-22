"""the head: facets given by 3D corners become chamfered, layered plates. head bone frame: x front, y left, z up, origin at the skull base"""
import numpy as np, shapely.affinity, shapely.geometry as sg
from xform import *
import mech as M, prim as P
from mech import GUN, EDGE, STEEL, DARK, BRASS, CHROME, RUBBER, GLOW, PAINT
C = np.array([0, 0, .33])
def facet(pts, t=.018, seed=1, lv=0, mat=GUN, b=.0035, gap=.0028, c=.006, mats=None, det=.8, off=0.0, ref=C, bolts=0, slot=None):
    """returns (part, local matrix). outer face lies on the given corners"""
    p = np.asarray(pts, float); m = p.mean(0); _, _, vt = np.linalg.svd(p-m); n = vt[2]
    if n@(m-ref) < 0: n = -n
    u = np.cross([0, 0, 1.], n); u = np.array([0, 1., 0]) if np.linalg.norm(u) < 1e-3 else u/np.linalg.norm(u); v = np.cross(n, u)
    q = np.stack([(p-m)@u, (p-m)@v], 1); g = sg.Polygon(q); g = g if g.is_valid else g.buffer(0)
    g = g.buffer(-gap, join_style='mitre'); g = max(g.geoms, key=lambda a: a.area) if hasattr(g, 'geoms') else g; g = M.chamfer_poly(g, c)
    part = M.ext(g, -t, 0, b, mat) if lv == 0 else M.mv(M.plate(g, t, seed, lv, mat=mat, mats=mats, det=det, gap=.0025, b=.0025), None, (0, 0, -t))
    if bolts:                                                    # small machine screws set in from the corners
        inn = g.buffer(-.0135, join_style='mitre'); inn = max(inn.geoms, key=lambda a: a.area) if hasattr(inn, 'geoms') else inn; cc = np.array(inn.simplify(.006).exterior.coords)[:-1]; cc = cc[np.argsort(-((cc-cc.mean(0))**2).sum(1))][:bolts]; part = M.jn(part, *[M.mv(M.B(.0058, 1), None, (x, y, -.0006)) for x, y in cc])
    if slot:                                                     # raised pad with a milled slot, centred
        w, h, a = slot; pad = M.chamfer_poly(shapely.affinity.rotate(sg.box(-w/2, -h/2, w/2, h/2), a), .004); o = g.representative_point(); pad = shapely.affinity.translate(pad, o.x, o.y); cut = shapely.affinity.scale(pad, .62, .30); part = M.jn(part, M.ext(pad.difference(cut), -.002, .0055, .0016, STEEL), M.ext(cut, -.004, .001, .0005, DARK))
    return part, basis(u, v, n, m+n*off)
def profile(pts, y0, y1, b=.006, mat=GUN, c=.0):
    g = sg.Polygon(pts); g = M.chamfer_poly(g, c) if c else g
    q = M.ext(g, y0, y1, b, mat); V = np.stack([q[0][:, 0], q[0][:, 2], q[0][:, 1]], 1); return V, [f[:, ::-1] for f in q[1]], q[2]
def build(add, dyn, pl, strut, face):
    b = 'head'
    def F(name, pts, side=True, bone=b, **k): p, L = facet(pts, **k); add(name, bone, p, L, side=side)
    # skull core
    add('hd_core', b, M.jn(M.mv(M.block(.40, .36, .46, 201), None, (-.03, 0, .36)), M.mv(M.block(.26, .24, .24, 202), None, (.08, 0, .10))))
    # ---- helmet
    A1, B1, B2 = (.350,.040,.420), (.300,.170,.398), (.212,.238,.372); C1, C2 = (.292,.045,.600), (.188,.205,.560); D1, D2 = (.115,.052,.742), (.070,.176,.678)
    E1, E2 = (-.165,.052,.742), (-.170,.180,.668); F2, F3 = (.085,.262,.530), (-.165,.262,.510)
    F('hd_fore', [A1, B1, C2, C1], mat=PAINT, lv=1, seed=4, t=.026, mats=[PAINT]); F('hd_temple', [B1, B2, F2, C2], mat=PAINT, t=.022)
    F('hd_top', [C1, C2, D2, D1], mat=PAINT, lv=1, seed=9, t=.024, mats=[PAINT, PAINT, GUN]); F('hd_crown', [D1, D2, E2, E1], mat=GUN, lv=2, seed=6, t=.024)
    F('hd_bev', [C2, F2, F3, E2, D2], mat=GUN, lv=2, seed=12, t=.022, mats=[PAINT, GUN, STEEL])
    I1, I2, I3, I4 = (-.305,.040,.615), (-.300,.165,.550), (-.305,.180,.270), (-.245,.150,.020)
    F('hd_bk1', [E1, E2, I2, I1], mat=GUN, lv=2, seed=14, t=.024); F('hd_bk2', [I1, I2, I3, (-.310,.030,.270)], mat=GUN, lv=2, seed=15, t=.026); F('hd_bk3', [(-.310,.030,.260), I3, I4, (-.250,.030,.020)], mat=DARK, lv=2, seed=16, t=.024)
    F('hd_sd', [(-.165,.262,.500), (-.300,.170,.540), (-.305,.185,.270), (-.150,.268,.240)], mat=GUN, lv=2, seed=18, t=.024)
    # crest : painted blade with a steel keel
    add('hd_crest', b, profile([(.392,.372),(.348,.500),(.268,.672),(.130,.812),(-.060,.868),(-.215,.800),(-.215,.742),(.090,.730),(.262,.596),(.330,.440)], -.026, .026, .009, PAINT, .010))
    add('hd_keel', b, profile([(.408,.360),(.366,.505),(.284,.690),(.140,.834),(-.050,.888),(-.120,.872),(.118,.806),(.256,.672),(.338,.495),(.372,.372)], -.009, .009, .004, STEEL))
    # ---- ear pods + fins
    add('hd_ear', b, M.mv(M.jn(M.lat([(1e-4, -.03), (.104, -.03), (.108, -.024), (.108, .008), (.100, .018), (.078, .018), (.074, .008), (.056, .008), (.052, .026), (.030, .030), (.026, .018), (1e-4, .018)], 56, 'z', mats=[DARK, EDGE, GUN, EDGE, STEEL, EDGE, DARK, EDGE, BRASS, EDGE, CHROME]), *M.ringbolts(.089, 10, .018, .0055)), P.rot('x', -np.pi/2)), T(-.030, .292, .395), side=True)
    add('hd_fin', b, profile([(-.020,.372),(.062,.455),(.056,.560),(-.030,.700),(-.215,.900),(-.180,.735),(-.150,.560),(-.090,.415)], -.017, .017, .008, PAINT, .012), T(0, .318, .42)@R('x', -13)@T(0, 0, -.42), side=True)
    add('hd_fin2', b, profile([(-.095,.400),(-.140,.560),(-.165,.680),(-.300,.800),(-.262,.620),(-.190,.430)], -.010, .010, .005, STEEL, .008), T(0, .300, .42)@R('x', -10)@T(0, 0, -.42), side=True)
    # ---- face. brow plates ride on their own bones so the eyes can narrow
    BR = [(.394,.010,.356), (.360,.090,.352), (.298,.190,.394), (.284,.194,.438), (.345,.080,.434), (.388,.012,.452)]
    F('hd_brow', BR, mat=GUN, t=.030, b=.005, off=.012, bone='brow', bolts=4); F('hd_brow2', [(.404,.012,.368), (.370,.088,.364), (.324,.150,.388), (.364,.084,.400)], mat=STEEL, t=.016, b=.003, off=.016, bone='brow')
    add('hd_sock', b, M.mv(M.lat([(.030, -.05), (.062, -.05), (.066, -.030), (.062, -.004), (.054, .002), (.050, -.006), (.046, -.045), (.030, -.05)], 40, 'z', mats=[DARK, DARK, GUN, EDGE, STEEL, DARK, DARK]), P.rot('y', np.pi/2)), T(.312, .106, .338)@R('z', 15)@R('y', -4), side=True)
    add('eye_g', 'eye', M.mv(M.lat([(1e-4, .006), (.012, .0055), (.020, .003)][::-1], 40, 'z', GLOW), P.rot('y', np.pi/2)), T(), side=True, mat_over='eyecore')
    add('eye_r', 'eye', M.mv(M.jn(*[M.lat([(r, -.002), (r+w, -.002), (r+w, .003), (r, .003), (r, -.002)][::-1], 44, 'z', GLOW) for r, w in ((.026, .0045), (.0355, .0028))]), P.rot('y', np.pi/2)), T(-.004, 0, 0), side=True, mat_over='eyering')
    add('eye_i', 'eye', M.mv(M.jn(M.lat([(1e-4, -.014), (.050, -.014), (.050, -.010), (1e-4, -.010)], 40, 'z', DARK), *[M.mv(P.box(0, .031, -.005, .0022, .010, .006, 0)+(STEEL,), P.rot('z', a)) for a in np.arange(20)*np.pi/10]), P.rot('y', np.pi/2)), T(), side=True)
    a = np.linspace(0, .062/.075, 12); add('eye_c', 'eye', (lambda v, f: (v, f, np.zeros(len(f[0]), int)))(*P.lathe([(np.sin(t_)*.075, np.cos(t_)*.075-.061) for t_ in a][::-1], 44, 'z')), T()@R('y', 90), side=True, mat_over='lens')
    F('hd_lid', [(.374,.028,.312), (.334,.120,.312), (.288,.182,.338), (.276,.196,.262), (.336,.110,.238), (.372,.040,.262)], mat=STEEL, t=.022, b=.004, off=.004, bone='lid', bolts=5, slot=(.062, .014, 4))
    add('hd_nose', b, profile([(.396,.392),(.420,.300),(.428,.232),(.398,.214),(.352,.230),(.340,.392)], -.017, .017, .007, STEEL)); F('hd_nose2', [(.392,.018,.385), (.414,.018,.236), (.372,.052,.232), (.360,.040,.300), (.372,.030,.380)], mat=GUN, t=.014, b=.003)
    F('hd_cheek', [(.366,.050,.248), (.284,.196,.256), (.262,.212,.176), (.350,.076,.176)], mat=GUN, t=.024, b=.004, lv=1, seed=33)
    # mask: three overlapping chevrons, lowest tucks under the chin
    F('hd_m1', [(.424,.004,.212), (.372,.066,.206), (.276,.192,.170), (.284,.186,.112), (.384,.062,.116), (.436,.004,.122)], mat=STEEL, t=.024, b=.005, off=.0, bolts=6)
    F('hd_m1b', [(.402,.034,.194), (.316,.146,.170), (.318,.142,.152), (.408,.032,.170)], mat=DARK, t=.010, b=.0015, off=.004); F('hd_m1c', [(.408,.030,.162), (.320,.142,.144), (.322,.138,.128), (.412,.028,.140)], mat=DARK, t=.010, b=.0015, off=.004)
    F('hd_m2', [(.426,.004,.108), (.378,.060,.102), (.280,.180,.098), (.270,.166,.022), (.360,.058,.012), (.404,.004,.012)], mat=GUN, t=.026, b=.005, off=-.004, lv=0, bolts=5, slot=(.070, .020, -3)); F('hd_m3', [(.396,.004,.000), (.354,.056,.000), (.262,.156,.010), (.238,.110,-.066), (.318,.004,-.092)], mat=STEEL, t=.024, b=.005, off=-.006, bolts=4)
    # cheek guards
    F('hd_g1', [(.222,.240,.352), (.272,.226,.180), (.286,.206,.010), (.206,.206,-.108), (.120,.236,-.060), (.092,.276,.140), (.110,.284,.300)], mat=PAINT, lv=1, seed=41, t=.030, mats=[PAINT], off=.010)
    F('hd_g2', [(.246,.226,.250), (.268,.216,.060), (.218,.214,-.030), (.158,.238,.040), (.160,.254,.210)], mat=GUN, lv=1, seed=43, t=.018, off=.026); F('hd_g3', [(.085,.284,.300), (.075,.276,.130), (.095,.244,-.050), (-.060,.230,-.020), (-.120,.262,.200), (-.090,.284,.290)], mat=GUN, lv=2, seed=44, t=.026)
    for i, (y, z) in enumerate(((.215, .060), (.200, -.02))): strut(f'hd_j{i}', b, (-.02, y, z+.07), (.225, y-.03, z), .017, .55, 60+i, side=True)
    strut('hd_j2', b, (.085, .235, .150), (.262, .186, .064), .012, .52, 65, side=True); strut('hd_j3', b, (.070, .238, .060), (.236, .160, -.030), .012, .52, 66, side=True)
    for i, (z0, z1) in enumerate(((.232, .205), (.222, .150), (.150, .095))): add(f'hd_w{i}', b, M.hose([(.120, .225, z0), (.190, .236, z0+.018), (.248, .214, z1+.012), (.292, .176, z1)], .0062, 80+i, ribs=False), side=True)
    for i in range(4): add(f'hd_h{i}', b, M.hose([(-.22, .05+.045*i, .16-.02*i), (-.31, .06+.05*i, .06), (-.27, .07+.05*i, -.12), (-.14, .05+.035*i, -.20)], .0145-.0015*(i % 2), 70+i, ribs=i % 2 == 0), side=True)
def head_bones(BL, H):
    s = 1.16; BL['brow'] = H@T(.33*s, .10*s, .43*s); BL['eye'] = H@T(.330*s, .106*s, .338*s)@R('z', 13)@R('y', -4); BL['lid'] = H@T(.33*s, .10*s, .27*s)
