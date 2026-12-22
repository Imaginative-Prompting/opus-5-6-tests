"""finishing: haze, sun + flare, bloom, film response, grade, grain. usage: comp.py exrdir outdir f0 f1 [step] [ev=..]"""
import sys, os, json, numpy as np, cv2, OpenEXR, time
import film, xform as X
cv2.setNumThreads(4)
SUN_AZ, SUN_EL = np.radians(48), np.radians(13.6); SUN = np.array([np.cos(SUN_EL)*np.cos(SUN_AZ), np.cos(SUN_EL)*np.sin(SUN_AZ), np.sin(SUN_EL)])
def read(p):
    with OpenEXR.File(p) as f:
        c = f.parts[0].channels if len(f.parts) == 1 else {k: v for q in f.parts for k, v in q.channels.items()}; k = {n: v.pixels for n, v in c.items()}
    b = next((v for n, v in k.items() if n.endswith('Combined') or n in ('RGBA', 'RGB')), None); m = next((v for n, v in k.items() if 'Mist' in n), None)
    if b is None: s = next(n for n in k if n.endswith('Combined.R'))[:-1]; b = np.stack([k[s+c_] for c_ in 'RGB'], -1)
    return b[..., :3].astype(np.float32), (None if m is None else np.asarray(m, np.float32).reshape(b.shape[:2]))
def lum(a): return a@np.array([.2126, .7152, .0722], np.float32)
def cam(f):
    z = np.load('work/cam.npz'); i = np.searchsorted(z['f'], f); return z['P'][i], X.unquat(z['Q'][i][None])[0], float(z['lens'][i])
def blur(a, s):
    if s < 2.5: return cv2.GaussianBlur(a, (0, 0), s)
    k = int(max(1, min(32, s/1.8))); h, w = a.shape[:2]; q = cv2.resize(a, (max(8, w//k), max(8, h//k)), interpolation=cv2.INTER_AREA); q = cv2.GaussianBlur(q, (0, 0), s/k, borderType=cv2.BORDER_REPLICATE); return cv2.resize(q, (w, h), interpolation=cv2.INTER_CUBIC if k > 1 else cv2.INTER_LINEAR)
M1 = np.array([[.842479062253094, .0784335999999992, .0792237451477643], [.0423282422610123, .878468636469772, .0791661274605434], [.0423756549057051, .0784336, .879142973793104]], np.float32)
M2 = np.array([[1.19687900512017, -.0980208811401368, -.0990297440797205], [-.0528968517574562, 1.15190312990417, -.0989611768448433], [-.0529716355144438, -.0980434501171241, 1.15107367264116]], np.float32)
def agx(c, slope=(1, 1, 1), power=1.18, sat=1.22):
    v = np.maximum(c, 1e-10)@M1.T; v = (np.log2(np.maximum(v, 1e-10))+12.47393)/(4.026069+12.47393); x = np.clip(v, 0, 1); x2 = x*x; x4 = x2*x2
    y = 15.5*x4*x2-40.14*x4*x+31.96*x4-6.868*x2*x+.4298*x2+.1191*x-.00232; y = np.maximum(y, 0)*np.array(slope, np.float32); y = np.power(y, power); L = lum(y)[..., None]; y = L+(y-L)*sat
    return np.clip(np.maximum(y, 0)@M2.T, 0, 1)
def shafts(m, sx, sy, a=.972, n=5):
    """light spilling away from the sun through every gap: repeated zoom blur about the sun"""
    h, w = m.shape
    for i in range(n): k = a**(2**i); m = .5*(m+cv2.warpAffine(m, np.float32([[k, 0, sx*(1-k)], [0, k, sy*(1-k)]]), (w, h), flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_CONSTANT))
    return m
_dirt = {}
def dirt(w, h):
    """faint smears and dust on the front element, only seen when light floods it"""
    if (w, h) not in _dirt:
        r = np.random.default_rng(12); q = np.zeros((270, 480), np.float32)
        for _ in range(150): x, y, s_, a = r.uniform(0, 480), r.uniform(0, 270), r.gamma(1.6, 1.5)+.8, r.uniform(.2, 1); cv2.circle(q, (int(x), int(y)), int(s_), float(a), -1, cv2.LINE_AA)
        q = cv2.GaussianBlur(q, (0, 0), 1.1); n = cv2.GaussianBlur(r.normal(size=q.shape).astype(np.float32), (0, 0), sigmaX=22, sigmaY=7); q = q*.6+np.clip(n/n.std()*.35, 0, 1.2); _dirt[(w, h)] = cv2.resize(q, (w, h), interpolation=cv2.INTER_CUBIC)
    return _dirt[(w, h)]
def sunpos(f, w, h):
    P, R, lens = cam(f); s = R.T@SUN
    if s[2] >= -.05: return None
    return (s[0]/-s[2])*lens/36*w+w/2, -(s[1]/-s[2])*lens/36*w+h/2, .0062*lens/36*w
def measure(img, f):
    h, w = img.shape[:2]; q = sunpos(f, w, h)
    if q is None: return 0.
    sx, sy, rd = q
    if not (0 <= sx < w and 0 <= sy < h): return np.nan                      # outside the picture: nothing to measure, treated as open
    x0, x1, y0, y1 = int(max(0, sx-rd*2)), int(min(w, sx+rd*2+1)), int(max(0, sy-rd*2)), int(min(h, sy+rd*2+1)); yy, xx = np.mgrid[y0:y1, x0:x1]; m = np.hypot(xx-sx, yy-sy) < rd*1.7
    return float(np.clip((lum(img[y0:y1, x0:x1])[m] > 45).sum()/(np.pi*rd*rd), 0, 1)) if m.any() else 0.
def veil_track(d, f, sg=2.4):
    """flare that floods the whole picture breathes over a few frames instead of flashing when a panel crosses the sun"""
    p = f'{d}/sunvis.json'
    if not os.path.exists(p): return None
    V = {int(k): v for k, v in json.load(open(p)).items()}; a = b = 0.
    for k in range(f-8, f+9):
        if k in V: v = 1. if V[k] is None else V[k]; g = np.exp(-.5*((k-f)/sg)**2); a += g*v; b += g
    return a/b if b else None
def tidy(img, f):
    """one street lamp leaves through the top of the picture, then its head would peek back in at the left edge while the camera pushes in: put the open sky beside it there"""
    if not 370 <= f <= 425: return img
    h, w = img.shape[:2]; k = w/1920.; P, R, lens = cam(f); c = np.array([[20+a*.17, 10.0+b*.50, 10.19+e*.07] for a in (-1, 1) for b in (-1, 1) for e in (-1, 1)]); q = (c-P)@R
    if q[:, 2].max() > -.3: return img
    s = lens/36*w; u = q[:, 0]/-q[:, 2]*s+w/2; v = h/2-q[:, 1]/-q[:, 2]*s; x1 = u.max()+16*k; y0 = v.min()-15*k; y1 = v.max()+15*k; n = int(np.ceil(x1))
    if n < 2 or y1 < 1 or n > 220*k: return img
    a, b = max(0, int(y0)), min(h, int(np.ceil(y1))); yy, xx = np.mgrid[a:b, 0:n].astype(np.float32); e = 11*k; sm = lambda z: (lambda z: z*z*(3-2*z))(np.clip(z, 0, 1))
    al = sm((x1-xx)/e)*sm((yy-y0)/e if y0 > 0 else np.ones_like(yy))*sm((y1-yy)/e); src = cv2.GaussianBlur(img[a:b, n:2*n][:, ::-1], (0, 0), 2.5*k); img = img.copy(); img[a:b, :n] = img[a:b, :n]*(1-al[..., None])+src*al[..., None]
    return img
def finish(img, mist, f, ev=0.0, grain=.75, old=False, veil=None):
    h, w = img.shape[:2]; k = w/1920.; P, R, lens = cam(f); t = float(film.story(f/film.FPS)); img = np.nan_to_num(img, nan=0, posinf=200, neginf=0); np.clip(img, 0, 400, out=img)
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); u = (xx+.5-w/2)/w*36/lens; v = -(yy+.5-h/2)/w*36/lens; d = np.stack([u, v, -np.ones_like(u)], -1); d /= np.linalg.norm(d, axis=-1, keepdims=True); d = d@R.T.astype(np.float32); cs = np.clip(d@SUN.astype(np.float32), 0, 1)
    warm = np.array([1.30, .72, .34], np.float32); cool = np.array([.30, .36, .47], np.float32)
    # the sun is in the render; measure how much of it is showing, then add what a lens does with it
    s = R.T@SUN; vis = 0.; L0 = lum(img)
    if s[2] < -.05:
        sx = (s[0]/-s[2])*lens/36*w+w/2; sy = -(s[1]/-s[2])*lens/36*w+h/2; rd = .0062*lens/36*w; rp = np.hypot(xx-sx, yy-sy); r = rp/w; ins = 0 <= sx < w and 0 <= sy < h
        if ins:
            if old: op_ = np.clip((cv2.GaussianBlur(L0, (0, 0), 2*k)-1.1)/.7, 0, 1); img = img+(np.clip((rd-rp)/1.2+.5, 0, 1)*op_)[..., None]*np.array([600., 336., 144.], np.float32); L0 = lum(img)
            vis = float(np.clip((L0[rp < rd*1.7] > 45).sum()/(np.pi*rd*rd), 0, 1)) if (rp < rd*1.7).any() else 0.
        off = np.hypot(max(0, -sx, sx-w), max(0, -sy, sy-h))/w; op = (vis if ins else 1.) if veil is None else .25*(vis if ins else 1.)+.75*veil; fall = np.exp(-off*4.5); warm = np.array([1.32, .76, .37], np.float32)
        img = img+((16.*np.exp(-(r/.0115)**2)+4.2*np.exp(-r/.017)+.50*np.exp(-r/.060))*vis+(np.exp(-r*7.5)*.150+np.exp(-r*2.3)*.046)*op*fall)[..., None]*warm
        if off < .6:
            q = 4; wq, hq = w//q, h//q; gq = r[::q, ::q][:hq, :wq]; mk = np.clip((cv2.resize(L0, (wq, hq), interpolation=cv2.INTER_AREA)-1.0)/3., 0, 1)*(np.exp(-(gq/.055)**2)+.10*np.exp(-gq*9)); sh = np.maximum(shafts(mk, sx/q, sy/q)-.12*mk, 0); img = img+cv2.resize(cv2.GaussianBlur(sh, (0, 0), 1.2), (w, h), interpolation=cv2.INTER_CUBIC)[..., None]*warm*.88*np.exp(-off*5)
        cx, cy = w/2, h/2
        for q, rr, am, c in ((-.42, .030, .020, (.5, .9, .7)), (-.75, .055, .013, (1., .55, .25)), (.45, .018, .025, (.4, .7, 1.)), (-1.25, .085, .010, (.55, .75, 1.)), (1.55, .012, .030, (1., .7, .4))): gx, gy = cx+(sx-cx)*q, cy+(sy-cy)*q; e = np.hypot(xx-gx, yy-gy)/w; gh = np.clip((rr-e)/(rr*.18), 0, 1)*(.45+.55*np.clip(e/rr, 0, 1)**3); img = img+(gh*am*op*np.exp(-off*5))[..., None]*np.array(c, np.float32)
    # lens bloom: energy leaves the highlights and spreads
    B = 0; wt = ((1.6, .055), (5, .030), (14, .018), (40, .011), (110, .0065), (260, .0032)); src = np.minimum(img, 90.)
    for sg, a in wt: B = B+blur(src, sg*k)*a
    B = B+blur(np.minimum(np.maximum(img-1.2, 0), 60.), 150*k)*dirt(w, h)[..., None]*.016
    img = img*(1-sum(a for _, a in wt))+B
    hi = np.maximum(img-5.0, 0); hi = np.minimum(hi, 26.); q = cv2.resize(hi, (w//4, h//4), interpolation=cv2.INTER_AREA); st = np.zeros_like(q)                                                     # faint anamorphic streaks
    for sg, a in ((9*k, .55), (34*k, .32), (95*k, .16)): st += cv2.GaussianBlur(q, (0, 0), sigmaX=sg, sigmaY=.55*max(k, .7))*a
    img = img+cv2.resize(st, (w, h), interpolation=cv2.INTER_LINEAR)*np.array([.085, .092, .118], np.float32)
    # lens: vignette + a breath of lateral colour
    rr = np.hypot((xx-w/2)/(w/2), (yy-h/2)/(w/2)); img = img*(1-.30*np.clip(rr, 0, 1.2)**2.6)[..., None]; ca = .00055
    for c, sc in ((0, 1+ca), (2, 1-ca)): mx = (xx-w/2)*sc+w/2; my = (yy-h/2)*sc+h/2; img[..., c] = cv2.remap(img[..., c], mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    fo = np.clip((film.NF-3-f)/17., 0, 1); fi = np.clip((f+1)/5., 0, 1); img = img*2.0**ev*float(fo**1.8*fi**1.5); out = agx(img); L = lum(out)[..., None]
    sh = np.array([-.012, .001, .016], np.float32); hl = np.array([.020, .004, -.022], np.float32); out = out+sh*(1-L)**3*np.minimum(L*8, 1)+hl*np.clip(L*1.5-.35, 0, 1)*(1-L)*2.0                                # split tone
    fine = out-cv2.GaussianBlur(out, (0, 0), 1.15*max(k, .7)); out = out+np.clip(fine*.42, -.045, .045)*(1-np.clip((L-.72)/.2, 0, 1))                                  # a touch of acutance before the grain, none in the glare
    r = np.random.default_rng(1000+f); g1 = r.normal(size=(h, w, 1)).astype(np.float32); g3 = r.normal(size=(h, w, 3)).astype(np.float32); gr = cv2.GaussianBlur(g1, (0, 0), .62*max(k, .8))[..., None]*1.55*.8+cv2.GaussianBlur(g3, (0, 0), .7*max(k, .8))*.42; out = out+gr*(.0125*grain)*(1.15-L)*np.minimum(L*7+.25, 1)
    return (np.clip(out, 0, 1)*255+.5).astype(np.uint8)
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if '=' not in x]; o = dict(x.split('=') for x in sys.argv[1:] if '=' in x); src, dst = a[:2]; f0, f1 = int(a[2]), int(a[3]); st = int(a[4]) if len(a) > 4 else 1; os.makedirs(dst, exist_ok=True); t = time.time(); n = 0
    if 'measure' in o:                                             # first pass: comp.py exrdir outdir f0 f1 measure=1  (updates outdir/sunvis.json)
        p = f'{dst}/sunvis.json'; V = json.load(open(p)) if os.path.exists(p) else {}; fr = [f for f in range(f0, f1+1) if os.path.exists(f'{src}/f_{f:04d}.exr') and (str(f) not in V or 'all' in o)]
        from concurrent.futures import ThreadPoolExecutor
        def one(f): v = measure(read(f'{src}/f_{f:04d}.exr')[0], f); return str(f), (None if v != v else round(v, 4))
        with ThreadPoolExecutor(int(o['measure'])) as ex: V.update(dict(ex.map(one, fr)))
        json.dump(V, open(p, 'w')); print('measured', len(fr), 'frames', round(time.time()-t, 1), 's'); sys.exit()
    for f in range(f0, f1+1, st):
        p = f'{src}/f_{f:04d}.exr'
        if not os.path.exists(p): continue
        b, m = read(p); q = f'{o["sparkdir"]}/f_{f:04d}.exr' if 'sparkdir' in o else None
        if q and os.path.exists(q): b = b+np.minimum(read(q)[0], 400)*float(o.get('spark', 1))
        im = finish(tidy(b, f), m, f, float(o.get('ev', 0)), float(o.get('grain', .75)), 'old' in o, veil_track(dst, f)); cv2.imwrite(f'{dst}/f_{f:04d}.'+o.get('ext', 'png'), im[..., ::-1]); n += 1
    print(n, 'frames', round((time.time()-t)/max(n, 1), 2), 's each')
