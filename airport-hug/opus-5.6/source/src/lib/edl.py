"""Edit list: which shots, in what order, trims and fades. Everything (picture, sound) reads this."""
import shots as SH, numpy as np
ORDER=['S01','S02','S03','S04','S05','S06','S07','S08','S09','S10','S11','S12','S13','S14','S15','S17','S16','S18','S19','S20','S21']
HEAD=1.2      # black before the first picture (sound starts)
TAIL=2.6      # black after the last
def table():
    """[(shot, film time of its first frame, frames)] + total length in seconds"""
    t=HEAD; o=[]
    for n in ORDER: k=SH.nframes(n); o.append((n,t,k)); t+=k/24
    return o,t+TAIL
def film_time(shot,action):
    """film time at which an action time is seen in a shot, or None"""
    T,_=table(); n,t0,k=[x for x in T if x[0]==shot][0]; A=np.array([SH.action(n,i) for i in range(k)])
    if action<A[0] or action>A[-1]: return None
    return t0+float(np.interp(action,A,np.arange(k)))/24
def start(shot): return [x[1] for x in table()[0] if x[0]==shot][0]
def length(shot): return [x[2] for x in table()[0] if x[0]==shot][0]/24
