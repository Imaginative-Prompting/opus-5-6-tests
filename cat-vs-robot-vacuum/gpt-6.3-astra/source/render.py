import multiprocessing as mp,ctypes as ct, time
from movie import *
import movie
cf=ct.CDLL('./finish.dylib').finish
cf.argtypes=[ct.c_void_p]*3+[ct.c_int]*3+[ct.c_float]*2
cf.restype=None
total=sum(n for _,n in scenes)
def fromframe(f):
    for i,(fn,n) in enumerate(scenes):
        if f<n:return i,fn,f,n
        f-=n
def first(i):return sum(n for _,n in scenes[:i])
def draw(frame,w,ss=1):
    i,fn,f,n=fromframe(frame)
    h=int(w*9/16)
    start(int(w*ss),int(h*ss))
    setmood(0)
    paint('171329')
    fn(f/24,f,f/(n-1))
    pic=pixels()
    if ss!=1:pic=cv2.resize(pic,(w,h),interpolation=cv2.INTER_AREA)
    # short shutter for the chase and action accents
    if w>=1600 and active(i,f):
        if ss==1:pic=pic.copy()
        a,b=shutter(frame,w,fn,f,n)
        pic=cv2.addWeighted(pic,.713,cv2.addWeighted(a,.5,b,.5,0),.287,0)
    ilum=gaussian(pic,w/52)
    out=np.empty((h,w,3),np.uint8)
    cf(pic.ctypes.data,ilum.ctypes.data,out.ctypes.data,w,h,frame,movie.grade,1)
    return out
def active(i,f):
    if i==10:return 21<=f<=38 and f!=31
    if i==3:return 24<=f<=36
    if i==8:return 25<=f<=38
    return i in (11,12,13,14,15,26,27,28,29) or (i==21 and f in range(2,7))
def shutter(frame,w,fn,f,n):
    samples=[]
    h=int(w*9/16)
    for bias in [-.045,.045]:
        start(w*3//4,h*3//4)
        paint('171329')
        sub=sat(f+bias,0,n-1)
        fn(sub/24,f,sub/(n-1))
        samples.append(cv2.resize(cv2.GaussianBlur(pixels(),(5,5),1.03),(w,h)))
    return samples
def single(job):
    f,w,ss,folder=job
    op=draw(f,w,ss)
    if folder:cv2.imwrite(folder+'/%05d.jpg'%f,op,[1,98])
    else:return op
def batch(fs,folder='frames',w=1920,ss=1,threads=13):
    with mp.get_context("fork").Pool(threads) as p:
        starttime=time.time()
        if folder:os.makedirs(folder,exist_ok=True)
        result=[]
        for n,r in enumerate(p.imap(single,[(f,w,ss,folder)for f in fs])):
            if n%80==79:print(n+1,'/',len(fs),round(time.time()-starttime,2),flush=True)
            if not folder:result.append(r)
        return result
def board(seq,out='board',cols=4,w=436):
    fs=[first(i)+j if type(j)==int else first(i)+int(j*(scenes[i][1]-1))for i,j in seq]
    im=batch(fs,'',w)
    while len(im)%cols:im.append(im[0]*0)
    cv2.imwrite('test/'+out+'.jpg',np.vstack([np.hstack(im[i:i+cols])for i in range(0,len(im),cols)]),[1,95])
if __name__=='__main__':
    if len(sys.argv)==1:times()
    elif sys.argv[1]=='single':
        for q in sys.argv[2:]:
            f=int(q) if '.' not in q else first(int(q.split('.')[0]))+int(q.split('.')[1])
            cv2.imwrite('test/t%s.png'%q,draw(f,1920))
    elif sys.argv[1]=='board':
        a=int(sys.argv[2]);b=int(sys.argv[3]) if len(sys.argv)>3 else len(scenes)
        board([(i,j)for i in range(a,b)for j in [.08,.4,.68,.94]])
    else:
        a=int(sys.argv[1]);b=int(sys.argv[2])
        extra=sys.argv[3:]
        batch(range(first(a),first(b)),extra[0] if extra else 'frames',int(extra[1]) if len(extra)>1 else 1920,float(extra[2]) if len(extra)>2 else 1)
