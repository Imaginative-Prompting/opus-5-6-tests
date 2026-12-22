import numpy as np, soundfile
a,r=soundfile.read('music.wav')
def db(x):return np.round(10*np.log10(np.maximum(x,1.e-12)),1)
print('time peak rms <90 90-200 200-500 500-1400 1400-3000 3000-6000 6000+')
for i in range(37):
    v=a[i*r:i*r+r]
    sp=2*np.mean(abs(np.fft.rfft(v*np.hanning(len(v))[:,None],axis=0)/len(v))**2,axis=1)*8/3
    print(i,db(np.max(v*v)),db(np.mean(v*v)),db(np.array([sum(x) for x in np.split(sp,[90,200,500,1400,3000,6000])])))
