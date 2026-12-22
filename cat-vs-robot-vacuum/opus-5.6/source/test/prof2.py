import sys,time,cProfile,pstats; sys.path.insert(0,'src'); import film,acts1,numpy as np
A=acts1.contact(); b=film.baker(); F=A.cat.solve(list(np.linspace(1,4,6))); b.pose_rt(*F[0]); p=cProfile.Profile(); p.enable(); [b.pose_rt(*f) for f in F]; p.disable(); pstats.Stats(p).sort_stats('tottime').print_stats(9)
