import sys,time; sys.path.insert(0,'src'); import film,numpy as np, catrig as cr
b=film.baker(); m=b.cat.mush; X=b.cat.V; m(X); t=time.perf_counter(); c=time.process_time(); m(X); print('mush wall',round(time.perf_counter()-t,3),'cpu',round(time.process_time()-c,3),'verts',len(m.keep),'nbr',len(m.ix)/len(m.keep))
Y=X[m.keep]; S=np.empty_like(Y); 
for it in (1,45): t=time.perf_counter(); c=time.process_time(); cr._smooth(Y.copy(),m.ip,m.ix,it,S,m.free); print('smooth',it,round(time.perf_counter()-t,4),round(time.process_time()-c,4))
O=np.empty_like(Y); t=time.perf_counter(); c=time.process_time(); cr._undelta(Y,S,m.F,m.fp,m.fx,m.ip,m.ix,m.D,m.mask,O); print('undelta',round(time.perf_counter()-t,4),round(time.process_time()-c,4)); print(np.abs(S).min(),np.isfinite(S).all())
