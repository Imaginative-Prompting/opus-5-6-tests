# Full-resolution silent decode. Save every frame for inspection and detect cuts,
# zero-motion regions, shifts in exposure or unsteady motion between frames.
import numpy as np, cv2 as cv, sys, os, time, json
cv.setNumThreads(2)
folder=sys.argv[1]
os.makedirs(folder,exist_ok=True)
cap=cv.VideoCapture(sys.argv[2] if len(sys.argv)>2 else 'out/film.mp4')
f=0
metrics=[]
start=time.time()
while True:
    ok,p=cap.read()
    if not ok:break
    assert p.shape==(1080,1920,3)
    thumb=cv.resize(p,(480,270),interpolation=cv.INTER_AREA)
    gray=cv.cvtColor(thumb,cv.COLOR_BGR2GRAY)
    if f:
        diff=cv.absdiff(p,past).mean()
        flow=cv.calcOpticalFlowFarneback(g0,gray,None,.5,4,21,3,5,1.2,0)
        mag=cv.magnitude(flow[:,:,0],flow[:,:,1])
        metrics.append([float(round(v,3)) for v in (diff,gray.mean(),np.percentile(mag,95)*4,np.median(mag[68:222,163:317])*4)])
    g0=gray
    past=p
    cv.imwrite(f'{folder}/{f:04d}.jpg',p,[cv.IMWRITE_JPEG_QUALITY,96])
    f+=1
cap.release()
data=np.array(metrics)
print('decoded',f,'frames in',time.time()-start)
assert f==264 and np.isfinite(data).all()
json.dump(metrics,open(folder+'/motion.json','w'))
for i,label in enumerate(('pixel changes','brightness','95% flow','subject flow')):
    top=np.argsort(data[:,i])[-7:][::-1]
    print(label, 'min, mean, max',data[:,i].min(),round(data[:,i].mean(),3),data[:,i].max(),'at',top+1)
