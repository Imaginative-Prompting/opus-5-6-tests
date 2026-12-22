import numpy as np
import soundfile as sf
def analyze(path):
 x,sr=sf.read(path)
 print(f"{path}: {x.shape}, {sr} Hz")
 print("Mono correlation", np.corrcoef(*x.T)[0,1])
 print("Loudest impulse",np.amax(abs(x)), "at",np.argmax(abs(x[:,0]))/sr)
 y=x.mean(axis=1)
 print('band energy for bands starting at Hz (dBFS)')
 bands=[20,60,120,240,480,960,1920,3840,7680,15360,24000]
 print(' '*6,*['%5d'%n for n in bands[:-1]])
 T=sr//2
 fs=np.fft.rfftfreq(T,1/sr)
 for i in range(0,len(y)-T+1,T):
  spec=np.abs(np.fft.rfft(y[i:i+T]))**2/T**2
  print('%5.2f '%(i/sr),*[('%5d'%round(10*np.log10(1e-14+2*spec[(fs>a)&(fs<=b)].sum()))) for a,b in zip(bands,bands[1:])])
if __name__=='__main__':
 import sys
 analyze(sys.argv[1] if len(sys.argv)>1 else 'mix.wav')
