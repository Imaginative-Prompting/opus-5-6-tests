import sys; sys.path.insert(0,'src/lib'); a=sys.argv[1:]; sys.argv=['x']
import numpy as np, view as Vw
from multiprocessing import Pool
def f(j):
    import quick as Q
    return Q.picture(j[0],j[1],640,360)
if __name__=='__main__':
    from PIL import Image
    n=a[0]; I=list(range(int(a[1]),int(a[2]),int(a[3]))); c=int(a[4]) if len(a)>4 else 4
    with Pool(8) as p: R=p.map(f,[(n,i) for i in I],chunksize=1)
    Vw.sheet([Image.fromarray(r) for r in R],c,[f'{n} {i}' for i in I]).save(f'work/strip_{n}.png')
