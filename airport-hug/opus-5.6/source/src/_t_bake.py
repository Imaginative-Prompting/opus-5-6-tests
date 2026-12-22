import sys,time,os; sys.path.insert(0,'src/lib')
t0=time.time(); c0=time.process_time()
import numpy as np, dress as DR, perf as PF
def lap(n):
    global t0,c0; print(f'{n:10s} wall {time.time()-t0:6.2f} cpu {time.process_time()-c0:6.2f}',flush=True); t0=time.time(); c0=time.process_time()
lap('import'); D=DR.Dress('NORA'); lap('init'); PF.raw(); lap('raw')
for t in (8.0,8.1):
    for p in ('head','hair','neck','hands','shoes','cloth'): D.all(t,{p}); lap(p)
