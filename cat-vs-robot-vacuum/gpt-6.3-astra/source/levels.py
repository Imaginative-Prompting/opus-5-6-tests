import numpy as np,soundfile as sf,scipy.signal as s
a,r=sf.read('mix.wav')
for i,j in [(0,13),(13,16),(16,22),(22,29),(29,32),(32,37),(37,41),(41,45),(45,53),(53,55),(55,61),(61,64.375)]:
    b=a[int(r*i):int(r*j)]
    f,p=s.welch(b.mean(axis=1),r,nperseg=8192)
    db=[]
    bins=[0,50,100,250,500,1000,2200,4500,8000,16000]
    for l,h in zip(bins,bins[1:]):
        db.append(round(10*np.log10(np.sum(p[(f>l)&(f<=h)])*f[1])))
    print(i,db, round(np.corrcoef(b.T)[0,1],2))
