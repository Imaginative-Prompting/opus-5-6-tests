"""timeline: screen time <-> story time, and the car's motion on the road. story 0 = first click of the transformation"""
import numpy as np
from rig import Curve, mT, mR
FPS = 24
T_START, T_END = -5.6, 12.4                       # story range
RATE = [(-9, 1), (-.02, 1.0), (.22, .46), (1.05, .40), (2.2, .44), (2.9, .72), (3.5, .92), (4.2, 1.0), (12, 1.0)]
_ts = np.arange(T_START-.5, T_END+.5, .001); _r = Curve(RATE, .05)(_ts)[:, 0]; _sc = np.concatenate([[0], np.cumsum(.001/_r[:-1])]); _sc -= np.interp(T_START, _ts, _sc)
def story(t): return np.interp(t, _sc, _ts)
def screen(tau): return np.interp(tau, _ts, _sc)
DUR = float(screen(T_END)); NF = int(np.floor(DUR*FPS))
def frames(f0=0, f1=None): return np.arange(f0, NF if f1 is None else f1)
V = Curve([(-7, 27), (-3.2, 31), (-2.35, 30.5), (-1.9, 27.5), (-1.1, 21.5), (-.3, 17.2), (0, 16.2), (.45, 14.6), (.75, 12.6), (1.3, 7.9), (1.9, 3.2), (2.35, .7), (2.6, 0), (12, 0)], .05)
_xs = np.cumsum(V(_ts)[:, 0])*.001; _xs -= np.interp(0, _ts, _xs)
YAW = Curve([(-7, 0), (-2.45, 0), (-2.2, -4), (-1.95, 6), (-1.55, 48), (-1.05, 124), (-.62, 171), (-.30, 185.5), (.0, 181.5), (.3, 180), (12, 180)], .05)
YP = Curve([(-7, -1.75), (-2.6, -1.75), (-1.6, -1.1), (-.6, .1), (.3, .25), (12, .25)], .15)
def xpos(tau): return np.interp(tau, _ts, _xs)
def cframe(tau):
    tau = np.asarray(tau, float); return mT(np.stack([xpos(tau), YP(tau)[:, 0], 0*tau], -1))@mR('z', YAW(tau)[:, 0])
# suspension: body motion relative to the road (pitch nose-up +, roll), dies away as the shell opens
ROLL = Curve([(-7, 0), (-2.4, 0), (-2.1, 1.4), (-1.5, -3.2), (-.9, -2.2), (-.45, 1.5), (-.15, -.5), (.1, 0), (12, 0)], .06)
PITCH = Curve([(-7, .3), (-2.5, .4), (-2.0, -1.5), (-1.2, -.6), (-.5, .9), (-.1, .2), (.1, 0), (12, 0)], .06)
def body(tau):
    tau = np.asarray(tau, float); fade = np.clip((.6-tau)/.6, 0, 1); h = .0035*np.sin(tau*23.1)+.0025*np.sin(tau*37.7+1); h = h*fade*np.clip(V(tau)[:, 0]/20, 0, 1)
    return mT(np.stack([0*tau, 0*tau, .40+h], -1))@mR('x', ROLL(tau)[:, 0]*fade)@mR('y', -PITCH(tau)[:, 0]*fade)@mT(np.array([[0, 0, -.40]]).repeat(len(tau), 0))
STEER = Curve([(-7, 0), (-2.5, 0), (-2.25, -7), (-2.0, 16), (-1.4, 24), (-.8, -18), (-.3, -8), (.1, 0), (12, 0)], .06)
def spin_angles(tau):
    """rolling angle (deg) for front and rear wheels; rears lock with the handbrake"""
    y = np.radians(YAW(_ts)[:, 0]); roll = np.cos(y); vf = V(_ts)[:, 0]*roll*np.where(_ts > 0, np.clip(1-(_ts-0)/3.4, .0, 1), 1); vr = V(_ts)[:, 0]*np.where(_ts < -2.15, 1, np.where(_ts < -.7, .12*roll, roll*np.clip(1-_ts/3, 0, 1)*.8))
    af = np.degrees(np.cumsum(vf)*.001/.340); ar = np.degrees(np.cumsum(vr)*.001/.362); return np.interp(tau, _ts, af), np.interp(tau, _ts, ar)
if __name__ == '__main__': print('duration', DUR, 'frames', NF); [print(q, round(float(screen(q)), 2), 'x', round(float(xpos(q)), 1)) for q in (-5.6, -2.4, -.3, 0, .6, 1.25, 2.6, 4.2, 6.2, 9.6)]
