"""Inspect picture timing in display order. Headless, silent, no display required."""
import cv2,numpy as np
from film import CUTS,FPS,N
import time,os
from pathlib import Path
cv2.setNumThreads(2)
def run(pass_number,folder='test'):
    Path(folder).mkdir(exist_ok=True)
    v=cv2.VideoCapture('out/film.mp4')
    assert int(v.get(cv2.CAP_PROP_FRAME_COUNT))==N
    old=None
    samples=[]
    stats=[]
    start=time.monotonic()
    cover=[13,26,48,71,87,96,127,156,164,176,184,193,208,224,241,248,254,268,283,297,311,321,329,342,358,371,383,395,404,415,423,432,441,448,452,457,465,478,483,490,493,497,503,513,526,539,540,549,555,562,570,582,599,619,636,644,654,665,675,684,695,705,714,721,735,747,750,759,775,788,799,808,815,829,837,845,854,862,874,880]
    for i in range(N):
        ok,img=v.read()
        assert ok
        target=start+i/FPS
        time.sleep(max(0,target-time.monotonic()))
        if old is not None and i not in [int(c*FPS) for c in CUTS]:
            # count detailed regions with high frame-to-frame acceleration
            if prev is not None:
                pred=cv2.addWeighted(prev,.5,img,.5,0)
                a=cv2.cvtColor(cv2.absdiff(pred,old),cv2.COLOR_BGR2GRAY)
                values=cv2.resize(a,(60,36),interpolation=cv2.INTER_AREA)
                y,x=np.unravel_index(values.argmax(),values.shape)
                stats.append((i-1,int(values[y,x]),int(x),int(y),round(float(values.mean()),2)))
            prev=old
        else:prev=None
        if i in cover:
            shot=cv2.resize(img,(432,243),interpolation=cv2.INTER_AREA)
            cv2.putText(shot,str(i),(8,19),cv2.FONT_HERSHEY_SIMPLEX,.46,(238,244,244),1,cv2.LINE_AA)
            samples.append(shot)
            if len(samples)==20:
                q=np.vstack([np.hstack(samples[j:j+4]) for j in range(0,len(samples),4)])
                cv2.imwrite(f'{folder}/cut{cover.index(i)//20}.jpg',q,[cv2.IMWRITE_JPEG_QUALITY,93])
                samples=[]
        old=img
    print('Pass',pass_number,'display order at 24 frames per second',i+1,'full-size frames',round(time.monotonic()-start,3),'seconds',flush=True)
    print('Largest three-frame local changes by shot')
    for c,e in zip(CUTS,CUTS[1:]):
        s=[p for p in stats if c*FPS<=p[0]<e*FPS]
        print(c,sorted(s,key=lambda x:x[1],reverse=True)[:3],flush=True)
    return stats
if __name__=='__main__':
    a=run(1)
    b=run(2)
    assert a==b
