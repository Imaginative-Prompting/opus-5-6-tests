"""nose.py MODULE.ACT t t t ... : nose tip and paw positions (cm) at given times, for contact checks"""
import sys,os; sys.path.insert(0,'src'); import importlib,numpy as np; from catskel import *; import catparts as cp
m,a=sys.argv[1].split('.'); A=getattr(importlib.import_module(m),a)(); T=[float(x) for x in sys.argv[2:]]; n=hs(HC+np.array([4.6,0,-.95]))
for t,(c,R,TT) in zip(T,A.cat.solve(T)):
    h=IDX['head']; g=lambda b,p: TT[IDX[b]]+R[IDX[b]]@(np.asarray(p)-HEADS[IDX[b]]); print(f't{t:.2f} nose',np.round(g('head',n),1),*[l+str(np.round(g(('ftoe' if l[1]=="F" else 'htoe')+l[0],HEADS[IDX[('ftoe' if l[1]=="F" else 'htoe')+l[0]]]),1)) for l in ('LF','RF','LH','RH')],'yaw %.0f hipz %.1f'%(c['yaw'],c['z']))
