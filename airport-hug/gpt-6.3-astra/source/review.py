# Decode every image at full size and find outliers in time for each cut.
import sys,numpy as np,cv2,os
from film import CUTS
cv2.setNumThreads(2)
def inspect(src):
    v=cv2.VideoCapture(src)
    assert v.isOpened()
    n=0; cuts=np.rint(np.array(CUTS)*24).astype(int)
    scores=[]; maxw=0;last=None
    while True:
        ok,im=v.read()
        if not ok:break
        assert im.shape==(1080,1920,3)
        if n not in cuts:
            diff=cv2.cvtColor(cv2.absdiff(im,last),cv2.COLOR_BGR2GRAY)
            energy=cv2.resize(diff,(32,18),interpolation=cv2.INTER_AREA)
            scores.append((n,round(float(np.mean(energy)),2),int(energy.max()),np.unravel_index(np.argmax(energy),energy.shape)))
        if n+1 in cuts:
            print(n,sorted([x[:3] for x in scores],key=lambda s:s[1],reverse=True)[:4],'peaks',sorted([x[:3] for x in scores],key=lambda s:s[2],reverse=True)[:3],flush=True)
            scores=[]
        last=im;n+=1
    print('frames decoded',n,flush=True)
    assert n==882
if __name__=='__main__':inspect(sys.argv[1])
