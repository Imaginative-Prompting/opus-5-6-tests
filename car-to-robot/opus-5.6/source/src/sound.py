"""the whole soundtrack, synthesised. reads the film's own timing (film.py, anim.json, cam.npz) -> work/sound.wav + stems"""
import numpy as np, json, sys, os, time, soundfile as sf
from numba import njit
from scipy.signal import butter, sosfilt, fftconvolve
import film
SR = 48000; DUR = film.NF/film.FPS; N = int(DUR*SR); T = np.arange(N)/SR; TAU = film.story(T); sc = lambda q: float(film.screen(q)); R = np.random.default_rng(4)
def nz(n, s=None): return (R if s is None else np.random.default_rng(s)).normal(size=n).astype(np.float64)
def bp(x, lo, hi, o=2): lo = max(lo, 12); hi = min(hi, SR*.49); return sosfilt(butter(o, [lo/(SR/2), hi/(SR/2)], 'band', output='sos'), x)
def lp(x, f, o=2): return sosfilt(butter(o, min(f, SR*.49)/(SR/2), 'low', output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f/(SR/2), 'high', output='sos'), x)
@njit(cache=True)
def svf(x, fc, q, mode):
    """state variable filter with moving cutoff. mode 0 low 1 band 2 high"""
    y = np.empty_like(x); a = b = 0.
    for i in range(len(x)):
        g = np.tan(np.pi*min(fc[i], 21000.)/48000.); k = 1./q; h = (x[i]-(g+k)*a-b)/(1+g*(g+k)); v = g*h+a; a = g*h+v; l = g*v+b; b = g*v+l; y[i] = l if mode == 0 else (v if mode == 1 else h)
    return y
def curve(keys, t=T):
    k = np.array(keys, float); return np.interp(t, k[:, 0], k[:, 1])
def ph(f): return 2*np.pi*np.cumsum(f)/SR
def saw(p): return 2*((p/(2*np.pi)) % 1)-1
def soft(x, d=1.): return np.tanh(x*d)/np.tanh(d)
class Bus:
    def __init__(s): s.b = np.zeros((N+SR*6, 2))
    def add(s, x, t, g=1., pan=0.):
        i = int(t*SR); j = 0
        if i < 0: j = -i; i = 0
        x = x[j:]; n = min(len(x), len(s.b)-i)
        if n <= 0: return
        a = (np.clip(pan, -1, 1)+1)*np.pi/4; s.b[i:i+n, 0] += x[:n]*g*np.cos(a)*1.414; s.b[i:i+n, 1] += x[:n]*g*np.sin(a)*1.414
    def addv(s, x, g=1., pan=0.): a = (np.clip(pan, -1, 1)+1)*np.pi/4; s.b[:len(x), 0] += x*g*np.cos(a)*1.414; s.b[:len(x), 1] += x*g*np.sin(a)*1.414
def ir(dur, lo, hi, seed, pre=.0, er=0):
    n = int(dur*SR); t = np.arange(n)/SR; r = np.random.default_rng(seed); o = []
    for c in range(2):
        x = np.zeros(n)
        for f0, f1, d in ((20, 250, 1.15), (250, 1500, 1.), (1500, 5000, .72), (5000, 14000, .42)): x += bp(r.normal(size=n), max(f0, lo), min(f1, hi))*np.exp(-6.9*t/(dur*d*.9))*(1 if f0 < 1500 else .8)
        for k in range(er): i = int(r.uniform(.006, .10)*SR); x[i] += r.choice([-1, 1])*8*np.exp(-i/SR*18)
        x *= np.minimum(1, t/.004); o.append(np.concatenate([np.zeros(int(pre*SR)), x]))
    o = np.stack(o, 1); return o/np.sqrt((o**2).sum(0).mean())
def rev(b, h): return np.stack([fftconvolve(b[:, c], h[:, c])[:len(b)] for c in range(2)], 1)
def modal(f, d, a, dur, seed=0): r = np.random.default_rng(seed); t = np.arange(int(dur*SR))/SR; return sum(ai*np.sin(2*np.pi*fi*t+r.uniform(0, 6.28))*np.exp(-t/di) for fi, di, ai in zip(f, d, a))
# ------------------------------------------------------------------ geometry of listening
C = np.load('work/cam.npz'); cf = C['f']/film.FPS; Pc = np.stack([np.interp(T, cf, C['P'][:, i]) for i in range(3)], 1); Fw = np.stack([np.interp(T, cf, C['fw'][:, i]) for i in range(3)], 1); Rt = np.cross(Fw, [0, 0, 1.]); Rt /= np.linalg.norm(Rt, axis=1, keepdims=True)
Pr = np.stack([film.xpos(TAU), film.YP(TAU)[:, 0], np.full(N, .5)], 1); D = np.linalg.norm(Pr-Pc, axis=1); PAN = np.clip(((Pr-Pc)*Rt).sum(1)/D*1.1, -.8, .8); V = np.maximum(film.V(TAU)[:, 0], 0)
def pan_at(t): return float(PAN[min(N-1, max(0, int(t*SR)))])
# ------------------------------------------------------------------ car
def car(b):
    t0 = sc(-2.35); t1 = sc(0); rpm = curve([(0, 6500), (1.0, 7450), (1.85, 8250), (1.93, 6500), (2.5, 7050), (t0-.05, 7350), (t0+.10, 5400), (t0+.34, 7900), (t0+.62, 6900), (t0+.95, 7700), (t0+1.35, 5600), (t0+1.8, 4300), (t1, 3300), (t1+.35, 2300), (t1+.9, 1100), (t1+1.3, 400), (DUR, 300)])
    load = curve([(0, .85), (1.8, 1), (1.88, .25), (2.0, 1), (t0-.05, 1), (t0+.03, .15), (t0+.12, .9), (t0+.35, 1), (t0+.5, .45), (t0+.7, .85), (t0+1.1, .8), (t0+1.6, .3), (t1, .35), (t1+.5, .22), (t1+1.2, 0), (DUR, 0)]); cyc = np.interp(T-D/343., T, np.cumsum(rpm/120.)/SR) % 1
    n = 4096; tb = np.zeros(n); r = np.random.default_rng(8); x = np.arange(n)/n
    for k in range(10): u = (x-(k+.03*r.normal())/10) % 1; tb += (1+.22*r.normal())*(np.exp(-u*52)-1.9*np.exp(-u*30)*np.sin(u*66)*.55)
    tb -= tb.mean(); w = np.interp(cyc*n, np.arange(n+1), np.r_[tb, tb[0]]); e = np.abs(w); x = soft(w*(.8+1.6*load), 1.5); rs = nz(N, 5)
    y = .9*bp(x, 60, 420)+1.15*bp(x, 380, 1100, 1)+.95*bp(x, 1100, 2600, 1)*(.35+.65*load)+.55*bp(x, 2600, 6500, 1)*load**1.5+.20*bp(rs*e, 900, 6000, 1)*load; pops = np.zeros(N)
    for q in np.r_[t0+.04+np.cumsum(r.exponential(.045, 9)), t0+.50+np.cumsum(r.exponential(.05, 7)), t1-.5+np.cumsum(r.exponential(.09, 6))]: i = int(q*SR); m = int(.03*SR); pops[i:i+m] += nz(m)[:max(0, min(m, N-i))]*np.exp(-np.arange(m)/SR*150)*r.uniform(.6, 1.5)
    y = y+1.6*bp(pops, 120, 3000, 1); g = (.35+.65*load)*np.clip(rpm/7000, .1, 1.1)*np.clip(4.2/D, .28, 1.35)*curve([(0, 0), (.10, 1), (t1, 1), (t1+.7, .5), (t1+1.3, 0), (DUR, 0)]); b.addv(y*g, .44, PAN)
    # road: hiss of wet tyres, air
    v = V/30; wet = hp(nz(N, 6), 1800)*.5+hp(nz(N, 14), 5200)*.42+bp(nz(N, 7), 300, 1800)*.6; b.addv(wet*v**1.8*np.clip(4/D, .3, 1.3)*np.clip((.7-TAU)/.6, 0, 1), .125, PAN); w1 = svf(nz(N, 9), 260+520*v+160*np.sin(T*2.1), .8, 0); w2 = svf(nz(N, 10), 260+520*v+160*np.sin(T*1.7+2), .8, 0); b.b[:N, 0] += w1*(.10+v**2*.55)*.30; b.b[:N, 1] += w2*(.10+v**2*.55)*.30
    # tyres letting go: stick-slip resonances, wet and long
    yaw = np.radians(film.YAW(TAU)[:, 0]); slip = np.clip(np.abs(V*np.sin(yaw))+np.where((TAU > -2.15) & (TAU < -.6), 5, 0)-2.5, 0, 24)/20; slip = lp(slip, 14, 1)*np.clip((.5-TAU)/.5, 0, 1); j = lp(nz(N, 11), 7, 1); j /= np.abs(j).max(); y = 0
    for f0, a, ln in ((742, 1., .035), (1118, .8, .03), (1493, .55, .045), (2240, .38, .05)): f = f0*(1+ln*2*j+.10*(slip-.5)); y = y+a*np.sin(ph(f)+1.4*np.sin(ph(f*.5))+2.2*slip*np.sin(ph(np.full(N, 63.)*(1+j))))
    y = soft(y*.5+.35*bp(nz(N, 12), 700, 3800), 1.8); b.addv(y*slip**1.25*np.clip(5/D, .3, 1.2), .125, PAN); b.addv(bp(nz(N, 13), 180, 1500)*slip*np.clip(5/D, .3, 1.2), .30, PAN)
# ------------------------------------------------------------------ metal
def clank(size, seed):
    """size 0 (latch) .. 1 (armour slab)"""
    r = np.random.default_rng(seed); base = 2600*(1-size)**1.6+95+r.uniform(0, 90)*size; n = int(9+7*size); rt = np.sort(1+np.cumsum(r.uniform(.18, .75, n))); f = base*rt; f = f[f < 15000]; d = (.030+.30*size**1.5)*(f[0]/f)**.62*r.uniform(.6, 1.5, len(f)); a = r.uniform(.3, 1, len(f))*(f[0]/f)**.42; dur = .12+1.5*size; x = modal(f, d, a, dur, seed); m = len(x); t = np.arange(m)/SR
    x = x/np.abs(x).max()+nz(m, seed+1)*np.exp(-t*(900-650*size))*.9; q = bp(nz(m, seed+2), 70, 900)*np.exp(-t*(60-38*size))*size*1.6; return (x*(1-.25*size)+q)*np.minimum(1, t/.0004)
def servo(dur, f1, seed, rough=.4):
    n = int(dur*SR); t = np.arange(n)/SR; u = t/dur; r = np.random.default_rng(seed); s = np.clip(np.minimum(u/.22, (1-u)/.16), 0, 1); s = s*s*(3-2*s); f = f1*(.30+.70*s)*(1+.015*np.sin(2*np.pi*r.uniform(5, 11)*t)); p = ph(f); g = ph(f*r.choice([7.02, 11.03, 13.5])); x = .5*saw(p)+.35*np.sin(2*p+1.1*np.sin(g))+.25*np.sin(3.01*p)+rough*.5*np.sin(g)*np.sin(p)
    x = svf(x, 500+f*3.2, 1.3, 0)+rough*.30*bp(nz(n, seed), 1800, 6500)*s; return x*s*(.75+.25*np.sin(p*.125))
def hiss(dur, seed, f=5200): n = int(dur*SR); t = np.arange(n)/SR; x = svf(nz(n, seed), f*np.exp(-t/dur*1.3)+900, .9, 1)+.35*hp(nz(n, seed+1), 5000); return x*np.minimum(1, t/.006)*np.exp(-t/dur*3.6)
def chirp(seed):                                                    # one syllable of the machine's own voice
    r = np.random.default_rng(seed); dur = r.uniform(.045, .11); n = int(dur*SR); t = np.arange(n)/SR; f = r.choice([310, 415, 522, 690, 880, 1170])*r.uniform(.94, 1.06)*np.exp(-t/dur*r.uniform(-.5, 1.1)); p = ph(f); m = ph(f*r.choice([1.414, 2.236, 2.76, .5])); x = np.sin(p+(5.5*np.exp(-t/dur*3)+.6)*np.sin(m)); return soft(x*1.5, 1.6)*np.minimum(1, t/.002)*np.exp(-t/dur*3.0)
def mech(b):
    M = json.load(open('work/anim.json')); r = np.random.default_rng(21); sizeof = dict(pop=.22, tick=.10, lock=.55); last = {}
    for t0, k, s, bone in M['ev']:
        t = sc(t0)
        if k == 'tick' and r.random() < .35: continue
        if t-last.get(k, -1) < (.018 if k != 'lock' else .034): continue
        last[k] = t; z = np.clip(sizeof[k]*(.55+.8*s)*(1.25 if bone in ('chest', 'thigh', 'shin', 'pauld') else .85), .03, .95); b.add(clank(z, int(r.integers(1e6))), t, {'pop': .10, 'tick': .055, 'lock': .165}[k]*(.6+.6*s), np.clip(pan_at(t)+r.normal()*.38, -.9, .9))
    import anim
    for g, (t0, dur, *_) in anim.SPEC.items():
        a, e = sc(t0), sc(t0+dur+anim.LATE.get(g, 0)*.35)
        for q in range(2): b.add(servo(max(.25, (e-a)*r.uniform(.45, .95)), r.choice([146.8, 174.6, 220, 293.7, 349.2, 440, 587.3])*r.choice([1, 1, 2]), int(r.integers(1e6)), r.uniform(.2, .6)), a+r.uniform(0, .25)*(e-a), .030, r.uniform(-.7, .7))
    # the voice: bursts of chirps that rush, stall and rush again
    for a, e, d0, d1 in ((sc(.06), sc(.40), .105, .048), (sc(.47), sc(.95), .085, .040), (sc(1.05), sc(1.55), .070, .052), (sc(1.66), sc(2.30), .040, .090), (sc(2.34), sc(2.58), .060, .120), (sc(3.62), sc(4.18), .085, .042)):
        t = a
        while t < e: u = (t-a)/(e-a); b.add(chirp(int(r.integers(1e6))), t, .080*(.6+.5*r.random()), r.uniform(-.55, .55)); t += (d0+(d1-d0)*u)*r.choice([1, 1, 1, 2])
    for t0, k in ((1.95, .8), (2.12, .6), (2.30, .7), (2.55, .9), (4.42, 1.1), (4.50, .7), (4.58, .7), (8.75, .9), (9.95, .6)): b.add(hiss(.55+.35*k, int(t0*100)), sc(t0), .10*k, r.uniform(-.5, .5))
    # limbs: heavy drives under every big move
    for a, e, f, g in ((.55, 1.25, 98, .10), (1.0, 1.7, 82, .10), (2.75, 3.6, 73.4, .15), (3.2, 4.35, 110, .15), (3.55, 4.1, 220, .09), (5.30, 6.15, 87.3, .14), (6.40, 7.32, 82.4, .15), (7.54, 8.34, 87.3, .12), (8.9, 9.9, 65.4, .13), (9.0, 9.35, 196, .05), (9.4, 9.95, 247, .055)): b.add(servo(sc(e)-sc(a), f, int(a*97), .8), sc(a), g, r.uniform(-.25, .25))
    for t0 in (9.05, 9.32, 9.80, 10.05, 10.32): b.add(servo(.11, 880*r.uniform(.8, 1.3), int(t0*31), .2), sc(t0), .035, .05); b.add(clank(.05, int(t0*77)), sc(t0)+.10, .05, .05)
def grind(b):
    import fxsim; amp = np.zeros(N)
    for n, iv in fxsim.CONTACT.items():
        for a, e in iv: amp += np.clip(np.minimum((TAU-a)/.03, (min(e, 2.6)-TAU)/.10), 0, 1)*np.clip(V/11, 0, 1.2)*(.8 if n == 'handR' else 1)
    j = lp(nz(N, 31), 22, 1); j /= j.std(); y = .9*bp(nz(N, 32), 110, 650)+.45*bp(nz(N, 33), 650, 2400)
    for k, (f, q) in enumerate(((1480, 5), (2310, 6), (3420, 7), (4900, 6))): w = lp(nz(N, 400+k), 3.5+k, 1); w /= w.std(); c = lp(nz(N, 420+k), 11+3*k, 1); c /= c.std(); y += .62*svf(nz(N, int(f)), f*np.clip(1+.13*w, .5, 1.8), q, 1)*np.clip(.55+.75*c, 0, 2.6)
    y *= np.clip(1+.55*j, .15, 3); b.addv(soft(y*.6, 1.2)*amp**.8, .145, PAN*.7)
def sizzle(b):
    """the spark shower: thousands of tiny bright clicks that follow the number of sparks on screen"""
    z = np.load('work/fx.npz'); n = np.array([len(z[f's{f}']) for f in range(film.NF)], float)/3600.; a = np.clip(lp(np.interp(T, np.arange(film.NF)/film.FPS, n), 16, 1), 0, None); r = np.random.default_rng(88)
    for k, (f, q, g, w) in enumerate(((2900, 3.5, .8, -.35), (4300, 5, 1., .30), (6200, 6, 1., -.15), (8800, 6, .9, .45), (12500, 4, .7, -.5))):
        i = np.nonzero(r.random(N) < 1300*a**.85/SR)[0]; x = np.zeros(N); x[i] = r.lognormal(0, .5, len(i))*r.choice([-1, 1], len(i)); b.addv(svf(x, np.full(N, float(f)), q, 1)*g, .24, np.clip(PAN*.6+w, -1, 1))
    j = lp(nz(N, 90), 30, 1); j /= j.std(); air_ = hp(nz(N, 91), 5200)*a*np.clip(.6+.5*j, .1, 2.2); b.addv(air_, .030, PAN*.6)
def impact(a, seed, metal=1.):
    n = int(2.6*SR); t = np.arange(n)/SR; r = np.random.default_rng(seed); f = 30+62*np.exp(-t*13); x = np.sin(ph(f))*np.exp(-t/(.34+.20*a))*1.5; x += lp(nz(n, seed), 240)*np.exp(-t*9)*2.4; x += bp(nz(n, seed+1), 300, 4200)*np.exp(-t*32)*1.1; cr = np.zeros(n)
    for q in range(int(110*a)): i = int(min(n-900, r.exponential(.16)*SR)); m = int(r.uniform(.002, .012)*SR); cr[i:i+m] += nz(m)*np.exp(-np.arange(m)/m*4)*r.uniform(.15, 1)*np.exp(-i/SR*2.4)
    x += bp(cr, 350, 6500, 1)*1.1; m = clank(.95, seed+5); x[:len(m)] += m[:n]*.55*metal; return soft(x*.72, 1.4)
def hits(b, sub):
    import fxsim
    for k, (t0, n, a) in enumerate(fxsim.IMPACT): b.add(impact(a, 300+k), sc(t0), .30+.36*min(a, 1.25), .12*(1 if n.endswith('R') else -1)*-1)
    # leaving real time: the world drops in pitch
    t = sc(.02); n = int(2.6*SR); u = np.arange(n)/SR; f = 210*np.exp(-u*2.2)+27; sub.add(np.sin(ph(f))*np.minimum(1, u/.02)*np.exp(-u*1.05), t, .46); w = svf(nz(n, 41), 5200*np.exp(-u*3.1)+140, 1.1, 0)*np.minimum(1, u/.015)*np.exp(-u*1.7); b.add(w, t, .22, -.3); b.add(np.roll(w, 977), t, .22, .3)
    # wings
    for k in range(6): b.add(clank(.42+.05*k, 700+k), sc(3.62+.075*k), .16, (-1)**k*.55)
    b.add(impact(.55, 720), sc(4.10), .34, 0)
    # eyes: charge, stutter, catch
    a = sc(2.12); e = sc(2.60); n = int((e-a)*SR); u = np.arange(n)/n; f = 130*2**(u**1.7*4.1); x = (np.sin(ph(f))+.5*np.sin(ph(f*1.503))+.25*saw(ph(f*.5)))*u**1.6; b.add(svf(x, 400+u*5000, 1.2, 0), a, .13)
    for q, g in ((2.60, .5), (2.69, .8), (2.77, 1.)): t = sc(q); n = int(.07*SR); u = np.arange(n)/SR; b.add(soft(np.sin(ph(np.full(n, 118.)))*3+nz(n, int(q*100))*.6, 2)*np.exp(-u*28), t, .16*g)
    t = sc(2.78); n = int(2.4*SR); u = np.arange(n)/SR; sub.add(np.sin(ph(46+58*np.exp(-u*7)))*np.exp(-u*1.7), t, .50); b.add((np.sin(ph(587.3+0*u))+.6*np.sin(ph(880*1.003+0*u))+.4*np.sin(ph(1174.7*.998+0*u)))*np.minimum(1, u/.01)*np.exp(-u*2.6), t, .055)
    # the thing is alive: a reactor hum that breathes
    g = np.clip((TAU-2.7)/.8, 0, 1)*(.75+.25*np.sin(T*1.9*.99)); h = sum(a_*np.sin(ph(np.full(N, f_))+q) for f_, a_, q in ((55., 1, 0), (55.4, .8, 1), (110.2, .45, 2), (165.1, .25, 0), (220.7, .16, 1))); sub.b[:N] += (h*g*.030)[:, None]
# ------------------------------------------------------------------ score: D minor, brass-like low end, string swell, skins
def voice(freqs, t0, dur, cut, att, rel, seed, det=.006, nv=7, drive=1.2):
    n = int((dur+rel)*SR); t = np.arange(n)/SR; r = np.random.default_rng(seed); o = np.zeros((n, 2)); e = np.minimum(1, t/att)*np.where(t < dur, 1, np.exp(-(t-dur)/rel*4.5))
    for f in freqs:
        for v in range(nv): d = 1+det*r.normal(); s = saw(ph(f*d*(1+.0022*np.sin(2*np.pi*r.uniform(4.2, 5.8)*t+r.uniform(0, 6.28))))+r.uniform(0, 6.28)); a = r.uniform(.15, .85); o[:, 0] += s*(1-a); o[:, 1] += s*a
    c = np.interp(t, *cut); g = 1/(len(freqs)*np.sqrt(nv)); return np.stack([soft(svf(o[:, k]*g, c, .9, 0)*e, drive) for k in range(2)], 1)
def put2(bus, x, t, g): i = int(t*SR); n = min(len(x), len(bus.b)-i); bus.b[i:i+n] += x[:n]*g
def drum(a, seed, f0=58): n = int(1.6*SR); t = np.arange(n)/SR; x = sum(q*np.sin(ph(f0*m*(1+.55*np.exp(-t*30))))*np.exp(-t*d) for m, q, d in ((1, 1, 4.2), (1.59, .55, 6.5), (2.14, .35, 9), (2.65, .22, 12))); return soft((x+lp(nz(n, seed), 1400)*np.exp(-t*48)*1.4)*a, 1.5)
def score(m, sub):
    D1, F1, G1, A1, B1, C2 = 36.71, 43.65, 49.0, 55.0, 58.27, 65.41; t1 = sc(0); r = np.random.default_rng(61)
    # drive: sixteenth-note pulse that tightens toward the spin
    st = .1172; t = 0.; k = 0
    while t < t1-.05: n = int(.19*SR); u = np.arange(n)/SR; g = .30+.70*(t/t1); f = D1*2*(1.0 if (k//16) % 2 == 0 else 1.189); x = svf(saw(ph(np.full(n, f)))+saw(ph(np.full(n, f*1.006))), 180+(900+1500*(t/t1)**2)*np.exp(-u*22)*(1.3 if k % 4 == 0 else .8), 1.6, 0)*np.exp(-u*13)*np.minimum(1, u/.002); m.add(x, t, .115*g*(1.25 if k % 4 == 0 else .8), .25*(-1)**k); k += 1; t += st
    for q, a in ((0.02, .8), (1.875, .9), (3.05, .7), (3.28, .85), (3.52, 1.)): m.add(drum(1.1, int(q*10)+9), q, .34*a, 0)
    n = int((t1-2.2)*SR); u = np.arange(n)/n; m.add(svf(nz(n, 66), 300+u**2.2*7600, 1.4, 1)*u**2.4, 2.2, .16); put2(m, voice([D1*4, D1*6, D1*8], 2.2, t1-2.25, ([0, t1-2.2], [240, 3600]), 2.6, .06, 67, .010), 2.2, .20)
    # braams on the beats of the transformation
    for q, fs, d, g in ((.0, (D1, D1*2, D1*3), 1.3, .62), (1.25, (B1/2, B1, B1*2), 1.1, .55), (1.66, (F1, F1*2, F1*3), .9, .40), (2.79, (D1, D1*2, A1*2, D1*4), 1.7, .66), (4.10, (D1, D1*2, A1*2, F1*4), 1.7, .72)): put2(m, voice(fs, 0, d, ([0, .05, .35, d, d+1], [260, 2600, 1150, 420, 180]), .022, 1.1, int(q*100)+70, .007, 9, 1.8), sc(q), g*.62); sub.add(np.sin(ph(np.full(int(1.5*SR), fs[0])))*np.exp(-np.arange(int(1.5*SR))/SR*1.8), sc(q), .30*g)
    # strings climb through the slow motion, hold their breath before the eyes, then open out
    a, e = sc(.25), sc(2.42); L = e-a; cl = [(0, (D1*4, A1*4)), (.34, (D1*4, B1*4)), (.62, (F1*4, C2*4, D1*8)), (.82, (G1*4, D1*8, A1*8))]
    for i, (u0, fs) in enumerate(cl): u1 = cl[i+1][0] if i+1 < len(cl) else 1.; d = (u1-u0)*L; put2(m, voice(fs, 0, d, ([0, d], [900+u0*2300, 1500+u1*2700]), .55, .18 if i == 3 else .7, 90+i, .008, 8), a+u0*L, .15+.17*u0)
    for q, fs, d, g in ((2.95, (D1*4, F1*4, A1*4), sc(3.62)-sc(2.95), .22), (3.62, (B1*2, D1*4, F1*4, B1*4), sc(4.08)-sc(3.62), .28), (4.10, (D1*4, A1*4, D1*8, F1*8), 1.7, .33), (5.35, (B1*2, D1*4, F1*4), sc(6.20)-sc(5.35), .20), (6.20, (F1*2, C2*2, A1*4, C2*4), sc(7.38)-sc(6.20), .25), (7.38, (C2*2, G1*4, C2*4, 164.8*2), sc(8.40)-sc(7.38), .28), (8.40, (D1*4, A1*4, D1*8, F1*8, A1*8), sc(10.6)-sc(8.40), .30)): put2(m, voice(fs, 0, d, ([0, d*.6, d+1], [900, 3000, 1500]), .22, .8, int(q*100)+3, .008, 8), sc(q), g)
    for q, a_ in ((2.79, 1.), (3.30, .5), (3.46, .5), (3.62, .7), (4.10, 1.2), (5.75, .55), (5.98, .7), (6.20, 1.2), (6.95, .6), (7.17, .75), (7.38, 1.25), (8.05, .6), (8.23, .75), (8.40, 1.2), (10.62, 1.35)): m.add(drum(1.2, int(q*50), 52), sc(q), .40*a_, 0)
    t = sc(10.62); put2(m, voice((D1, D1*2, A1*2, D1*4), 0, .55, ([0, .04, .5, 2], [300, 2600, 700, 160]), .015, 1.3, 991, .006, 9, 1.9), t, .55); sub.add(np.sin(ph(np.full(int(1.8*SR), D1)))*np.exp(-np.arange(int(1.8*SR))/SR*1.6), t, .34)
def limiter(x, ceil=.80, look=.004, rel=.09):
    p = np.abs(x).max(1); from scipy.ndimage import maximum_filter1d, uniform_filter1d; k = int(look*SR); g = np.minimum(1, ceil/np.maximum(maximum_filter1d(p, 2*k+1), 1e-9)); y = _rel(g, np.exp(-1/(rel*SR))); return x*uniform_filter1d(y, k)[:, None]
@njit(cache=True)
def _rel(g, a):
    y = np.empty_like(g); s = 1.
    for i in range(len(g)): s = g[i] if g[i] < s else a*s+(1-a)*g[i]; y[i] = s
    return y
if __name__ == '__main__':
    t0 = time.time(); fx, mc, gr, ht, mu, sb = (Bus() for _ in range(6)); car(fx); mech(mc); grind(gr); sizzle(gr); hits(ht, sb); score(mu, sb); air = ir(1.5, 90, 9000, 1, .012, 24); hall = ir(3.6, 60, 8000, 2, .03)
    st = dict(car=fx.b+.055*rev(fx.b, air), mech=mc.b*1.95+.10*rev(mc.b, air)+.05*rev(mc.b, hall), grind=gr.b+.06*rev(gr.b, air), hits=ht.b+.09*rev(ht.b, air)+.05*rev(ht.b, hall), music=mu.b*.80+.16*rev(hp(mu.b.T, 90).T, hall), sub=sb.b)
    duck = 1-.45*np.clip(np.convolve(np.abs(st['hits']).max(1), np.ones(2400)/2400, 'same')*3.5, 0, 1); st['music'] *= duck[:, None]; mix = sum(st.values()); mix = hp(mix.T, 24).T; end = N; fade = np.ones(len(mix)); k = int(.85*SR); fade[end-k:end] = np.linspace(1, 0, k)**1.4; fade[end:] = 0; k = int(.05*SR); fade[:k] *= np.linspace(0, 1, k); mix = (mix*fade[:, None])[:N]
    g = float(sys.argv[1]) if len(sys.argv) > 1 else .74; mix = limiter(soft(mix*g*.9, .8)); sf.write('work/sound.wav', mix.astype(np.float32), SR, subtype='PCM_24')
    for k_, v in st.items(): print(f'{k_:6s} peak {np.abs(v[:N]).max():.2f} rms {20*np.log10(np.sqrt((v[:N]**2).mean())+1e-9):.1f} dB')
    print('mix peak', round(float(np.abs(mix).max()), 3), 'seconds', round(len(mix)/SR, 2), 'made in', round(time.time()-t0, 1)); np.savez_compressed('work/stems.npz', **{k_: v[:N:4].astype(np.float16) for k_, v in st.items()})
