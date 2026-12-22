"""t_multi.py OUT W COLS SHOT:i,i SHOT:i ... : software view of frames from several shots"""
import sys; sys.path.insert(0,'src/lib')
import quick as Q, view as Vw
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
def one(a): return Image.fromarray(Q.picture(a[0],a[1],a[2],a[2]*9//16))
if __name__=='__main__':
    o,W,c=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); J=[(x.split(':')[0],int(i),W) for x in sys.argv[4:] for i in x.split(':')[1].split(',')]
    with ProcessPoolExecutor(7) as ex: ims=list(ex.map(one,J))
    Vw.sheet(ims,c,[f'{n} {i}' for n,i,_ in J]).save(o)
