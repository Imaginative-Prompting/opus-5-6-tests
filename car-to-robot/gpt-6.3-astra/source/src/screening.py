"""Run native-size picture through a silent in-memory viewer at 24 Hz.
No desktop windows, browser, audio output or display services.
Print a report of cadence, consecutive images, edges and changes in framing.
"""
import cv2 as cv, os, sys, time, json
import numpy as np
cv.setNumThreads(1)
path=sys.argv[1] if len(sys.argv)>1 else 'out/film.mp4'
directory=sys.argv[2] if len(sys.argv)>2 else 'screening'
os.makedirs(directory,exist_ok=True)
for run in [0,1]:
    cap=cv.VideoCapture(path)
    assert cap.isOpened() and cap.get(cv.CAP_PROP_FPS)==24
    data=[]
    epoch=time.perf_counter()
    count=0;last=None; gray0=None
    while True:
        ok,frame=cap.read()
        if not ok:break
        assert frame.shape==(1080,1920,3)
        target=epoch+count/24
        time.sleep(max(0.,target-time.perf_counter()))
        gray=cv.cvtColor(frame,cv.COLOR_BGR2GRAY)
        if run==0:
            # Check edge changes and exposure excursions on every adjacent pair.
            b,g,r=cv.split(cv.resize(frame,(480,270),interpolation=cv.INTER_AREA))
            w=(r>85)&(r>1.69*g)&(r>1.63*b)
            rr,cc=np.where(w[3:267,40:440])
            box=[int(v*4) for v in (rr.min()+3,cc.min()+40,rr.max()+3,cc.max()+40)] if len(rr) else []
            delta=float(cv.absdiff(gray,gray0).mean()) if count else 0
            data.append([count,round(float(np.mean(gray)),2),round(delta,3),box])
        else:
            # Record a frame-by-frame gallery before and after resolution of the central motion.
            if count in (0,16,24,37,48,54,56,58,60,62,64,66,68,70,72,74,76,78,79,80,81,82,83,84,85,86,87,88,89,90,91,92,93,94,95,96,97,98,99,100,101,102,103,104,105,106,107,108,109,110,111,112,113,114,115,116,117,118,119,120,121,122,123,124,125,126,127,128,129,130,131,132,133,134,135,136,137,138,139,140,143,147,151,155,160,165,170,178,188,195,207,218,225,231,235,239,243,247,252,258,263):
                cv.imwrite(f'{directory}/{count:04d}.jpg',frame,[cv.IMWRITE_JPEG_QUALITY,96])
            if last is not None:assert not np.array_equal(last,frame)
        last=frame;gray0=gray;count+=1
    cap.release()
    print('Pass',run+1, 'native frames',count, 'seconds',round(time.perf_counter()-epoch,2),flush=True)
    assert count==(192 if 'short.mp4' in path else 264)
    if run==0:
        values=np.array([a[:3] for a in data])
        print('Largest frame interval changes',np.argsort(values[:,2])[-10:]+0)
        print('Maximum change in exposure', np.max(abs(np.diff(values[:,1]))))
        print('Min, max pixel differences',np.min(values[1:,2]),np.max(values[:,2]))
        print('Minimum headroom before push-in',min((a[3][0],a[0]) for a in data[90:211] if a[3]))
        json.dump(data,open(directory+'/change.json','w'))
