import sys; sys.path.insert(0,'src/lib')
import quick as Q, view as Vw, shots as SH
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
def one(a):
    n,i,c,W,H=a; 
    if c: SH.SHOTS[n]['cam']=[(0,)+c,(99,)+c]
    return Image.fromarray(Q.picture(n,i,W,H))
if __name__=='__main__':
    n=sys.argv[1]; T=0
    C=[None]
    J=[(n,i,c,720,405) for c in C for i in map(int,sys.argv[2].split(','))]
    with ProcessPoolExecutor(6) as ex: ims=list(ex.map(one,J))
    Vw.sheet(ims,3,[f'{n} {j[1]}' for j in J]).save(f'work/t_cam_{n}.png')
