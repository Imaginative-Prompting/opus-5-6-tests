"""in-between test on software pictures: t_tween_q.py SHOT a b OUT : the middle of a..b made from its neighbours, next to the real middle"""
import sys,os; sys.path.insert(0,'src'); sys.path.insert(0,'src/lib'); os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import numpy as np, post as P, quick as Q
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
def pic(a): return Q.picture(a[0],a[1],1920,1080)
if __name__=='__main__':
    n,a,b,o=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; m=(a+b)//2
    with ProcessPoolExecutor(3) as ex: A,M,B=[x.astype(np.float32)/255 for x in ex.map(pic,[(n,a),(n,m),(n,b)])]
    T=P.tween(A,B,.5); e=np.abs(T-M).max(2); print(n,a,b,'pixels off by more than .12: %.2f%%'%(100*(e>.12).mean()))
    x=np.concatenate([np.concatenate([M,T],1)[::2,::2],np.repeat(np.concatenate([e,np.abs(A-M).max(2)],1)[::2,::2,None],3,2)],0); Image.fromarray((np.clip(x,0,1)*255).astype(np.uint8)).save(o)
