"""t_crop.py OUT CW CH COLS SHOT:i:x0:y0:scale ... : crops of the software view (drawn at 1920x1080 times scale)"""
import sys; sys.path.insert(0,'src/lib')
import quick as Q
from PIL import Image
from concurrent.futures import ProcessPoolExecutor
def one(a): return Image.fromarray(Q.picture(a[0],a[1],int(1920*a[4]),int(1080*a[4]))).crop((a[2],a[3],a[2]+a[5],a[3]+a[6]))
if __name__=='__main__':
    o,cw,ch,c=sys.argv[1],*map(int,sys.argv[2:5]); J=[(x.split(':')[0],int(x.split(':')[1]),int(x.split(':')[2]),int(x.split(':')[3]),float(x.split(':')[4]),cw,ch) for x in sys.argv[5:]]
    with ProcessPoolExecutor(min(6,len(J))) as ex: ims=list(ex.map(one,J))
    r=-(-len(J)//c); O=Image.new('RGB',(cw*c,ch*r)); [O.paste(im,((i%c)*cw,(i//c)*ch)) for i,im in enumerate(ims)]; O.save(o)
