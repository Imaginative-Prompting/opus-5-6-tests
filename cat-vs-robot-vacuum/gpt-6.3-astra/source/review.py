# decode the actual reel, cut by cut and at delivery size
from render import fromframe,scenes,total
import cv2,numpy as np,sys,os
cv2.setNumThreads(2)
prefix='test/'+sys.argv[1]
os.makedirs(prefix,exist_ok=True)
s=cv2.VideoCapture('out/film.mp4')
assert s.get(cv2.CAP_PROP_FPS)==24
lastf=None
stats=[]
for i,(fn,n) in enumerate(scenes):
    sheet=[];diff=[]
    for x in range(n):
        ok,f=s.read()
        assert ok and f.shape==(1080,1920,3)
        g=cv2.cvtColor(f,cv2.COLOR_BGR2GRAY)
        sheet.append(cv2.resize(f,(336,189),interpolation=cv2.INTER_AREA))
        if x>0:
            ab=cv2.absdiff(g,lastf)
            v=ab.mean()
            # check percentage changing in middle
            frac=(ab[200:890,580:1340]>34).mean()
            diff.append([v,frac,ab.max()])
        lastf=g
        stats.append([i,x,g.mean(),g.std(),np.mean(g<11),np.mean(g>238)])
    a=np.array(diff)
    print(fn.__name__,len(a)+1,'median',round(float(np.median(a[:,0])),2),'peak',round(float(a[:,0].max()),2),'at',1+a[:,0].argmax(),'centre cut rate',round(float(a[:,1].max()),2),flush=True)
    for j in range(0,n,30):
        sub=sheet[j:j+30]
        while len(sub)%5:sub.append(sheet[0]*0)
        cv2.imwrite(f'{prefix}/c{i}_{j}.jpg',np.vstack([np.hstack(sub[k:k+5]) for k in range(0,len(sub),5)]),[1,94])
assert not s.read()[0]
print(len(stats),total)
np.savetxt(f'{prefix}/stats.txt',stats,fmt='%.5f')
