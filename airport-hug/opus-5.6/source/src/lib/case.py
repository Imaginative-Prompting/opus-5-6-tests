"""NORA's suitcase: pulled on two wheels, let go, falls. Local frame: wheel line at the origin, +z up the case, -y its face; grip 98 cm up. World cm."""
import numpy as np, math, rig as K, perf as PF
GRIP=98.0; LIE=math.radians(83.0); _f={}
def grip(t): (R,P),_=PF.pose('NORA',t); h=K.JI['haR']; d0=K.NORA.ad*np.array([-1,1,1.0]); return P[h]+R[h]@d0*7.6
def tilt(g): return math.acos(np.clip((g[2]-2.5)/GRIP,-1,1))
def fall():
    if not _f:
        t0=PF.CASE['drop']; g=grip(t0); th=tilt(g); w=np.array([g[0],g[1]+GRIP*math.sin(th),2.5]); T=[t0]; A=[th]; v=0.10; dt=1/480
        while T[-1]<t0+3:
            v+=22.0*math.sin(min(A[-1],1.5))*dt; a=A[-1]+v*dt
            if a>LIE: a=LIE; v=-0.24*v if v>0.6 else 0.0
            T.append(T[-1]+dt); A.append(a)
        _f.update(w=w,T=np.array(T),A=np.array(A),g=g)
    return _f
def frame(t):
    """-> R (3,3), wheel line position"""
    if t<=PF.CASE['drop']: g=grip(t); th=tilt(g); return K.rx(math.degrees(th)),np.array([g[0],g[1]+GRIP*math.sin(th),2.5])
    f=fall(); return K.rx(math.degrees(np.interp(t,f['T'],f['A'])))@K.rz(0),f['w']
