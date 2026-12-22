"""The cut: shot order, lengths, and where any moment of any act lands on the film's clock."""
import numpy as np, sys, os
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
FPS=24
ORDER='s010 s020 s030 s040 s050 s060 s070 s080 s090 s100 s110 s120 s130 s140 s150 s160 s170 s180 s190 s200 s210 s220 s230 s240 s260 s265 s270 s280 s290 s300 s305 s310 s320 s330 s340 s345 s350 s360 s370 s400 s410 s420 s430 s450 s460 s470'.split()
import title; TITLE=title.DUR
_S=None
def shots():
    global _S
    if _S is None:
        import shots1,shots2,shots3,shots4; D={s.name:s for m in (shots1,shots2,shots3,shots4) for s in m.SH}; _S=[D[n] for n in ORDER]; t=0
        for s in _S: s.start=t/FPS; t+=s.n
    return _S
def shot(n): return next(s for s in shots() if s.name==n)
def total(): s=shots()[-1]; return s.start+s.n/FPS+TITLE
def when(s,q,pad=0.0):
    """film time of scene time q in shot s, or None when it is not on screen"""
    s=shot(s) if isinstance(s,str) else s; T=np.array(s.times()); u=np.arange(s.n)/FPS
    if q<T[0]-pad or q>T[-1]+pad: return None
    return s.start+float(np.interp(q,T,u))+(min(0,q-T[0]) if q<T[0] else max(0,q-T[-1]))
def rate(s,q): T=np.array(s.times()); d=np.gradient(T)*FPS; return float(np.interp(q,T,d))
if __name__=='__main__':
    for s in shots(): print(s.name,round(s.start,2),s.n,s.note)
    print('total',total())
