"""Table for one. Score in G and foley made from oscillators and noise."""
import numpy as np
from scipy import signal
import soundfile as sf
from math import pi
sr=48000
duration=13.5
R=np.random.default_rng(225)
def seconds(d):return np.arange(int(d*sr))/sr
def band(sig,lo,hi,order=2):
 sos=signal.butter(order,[lo,hi],btype='bandpass',fs=sr,output='sos')
 return signal.sosfilt(sos,sig)
def hiss(t,f=370,q=12):
 n=band(R.normal(size=t.size),max(23,f/q**.5),min(21000,f*q**.5))
 return n/n.std()
def oscillator(f,t,ph=0):
 return np.sin(2*pi*(np.cumsum(f)/sr if np.ndim(f) else t*f)+ph)
def hz(note):return 440*2**((note-69)/12)
def env(t,attack=.003,release=.2,fade=.04):
 return (1-np.exp(-t/attack))*np.exp(-t/release)*np.minimum((t[-1]-t)/fade,1).clip(0,1)
def stereo():
 return np.zeros((int(duration*sr),2))
music=stereo();foley=stereo();room=stereo()
def put(at,p,vol,pan=0,dest=music):
 n=int(at*sr);a=max(n,0);b=min(n+len(p),len(dest))
 if b>a:dest[a:b]+=p[a-n:b-n,None]*np.array([np.sqrt(1-pan),np.sqrt(1+pan)])[None,:]*vol
def pluck(at,n,v,length=.48,pan=-.25,bass=False):
 t=seconds(length)
 f=hz(n)*R.uniform(.997,1.003)
 p=np.zeros_like(t)
 point=R.uniform(.13,.27)
 for j in range(1,19):
  tone=f*j*(1+(0.000035 if bass else .000075)*j*j)*(1+.012*np.exp(-t*69)+.00087*np.sin(t*33))
  a=np.sin(pi*j*point)*1.5/(j**1.08)
  if j==2 and bass:a*=1.36
  p+=oscillator(tone,t,pi*R.uniform(-.3,.3))*a*env(t,.001+.003/j,(.59 if bass else .42)/(1+.37*(j-1)),.081)
 p+=hiss(t,810 if bass else 2100)*.112*env(t,.0007,.014)
 if bass:p+=.71*oscillator(f,t,.3)*env(t,.012,.25,.055)
 else:
  p=.7*p+.27*band(p,120,401,1)+.18*band(p,800,1200)
 put(at,p,v*(.795 if bass else 1.0),pan)
def six(at,notes,v=.075,length=.45):
 for i,n in enumerate(notes):
  pluck(at+.011*i+R.uniform(-.004,.004),n,R.uniform(.84,1.1)*v,length,-.32)
def tine(at,n,v,decay=.72,pan=.28,glass=False,dest=music):
 t=seconds(decay*3.5);f=hz(n)
 p=np.zeros_like(t)
 for i,j in enumerate(([1,1.004,2.7,4.81,6.9] if glass else [1,.999,2,3.98,9.38,12.2])):
  if j*f>15800:continue
  e=env(t,.0012 if glass else .003,decay/(1+i*.9))
  phi=R.normal()
  if i<2 and not glass:phi=[-.25,.38][i]
  p+=oscillator(j*f,t,phi)*e*[.88,.49,.18,.32,.11,.05][i]
 p*=1-.115*np.cos(t*31)
 put(at,p,v,pan,dest)
def brush(at,v,length,swipe=False):
 t=seconds(length)
 x=hiss(t,6650,4.3)+.27*hiss(t,2400,2.3)
 x*=np.sin(np.pi*(t/length))**1.34 if swipe else env(t,.002,.067,.031)
 put(at,x,v,.47)
def tap(at,v):
 t=seconds(.18)
 p=.5*oscillator(710,t)*env(t,.0004,.012)+oscillator(1180,t)*env(t,.0003,.022)+.56*oscillator(1883,t)*env(t,.0002,.011)+hiss(t,2600)*env(t,.0003,.006)
 put(at,p,v,-.15)
# syncopated changes
Am=[48,55,59,64];D=[48,54,59,64];G=[47,54,57,62];E=[50,56,60,67]
for bar,(root,fifth,ch) in enumerate([(33,40,Am),(38,33,D),(31,38,G),(40,35,E),(33,40,Am),(38,33,D),(31,38,G),(31,38,[47,52,57,62])]):
 x=bar*1.6
 if bar!=6:
  pluck(x+.011,root,.218,.76,.04,True)
  if bar!=7:pluck(x+.794,fifth,.166,.53,.04,True)
  six(x+.008,ch,.062,.50)
  if bar<6:
   six(x+.61,ch[1:],.048,.25)
   six(x+1.013,ch,.06,.28)
   if bar%2==1:six(x+1.403,ch[1:],.044,.189)
 if bar<6:
  brush(x+.301,.012,.45,True)
  brush(x+1.04,.009,.471,True)
  for j in range(8):brush(x+.2*j+R.uniform(-.015,.015),.009 if j%2==0 else .015,.13)
  tap(x+.387,.04);tap(x+1.214,.049)
# jaunty tag
pluck(10.385,38,.153,.47,0,True)
six(10.807,[48,54,58,63],.052,.271)
six(11.8,[47,52,57,62],.078,.295)
pluck(12.011,31,.22,1.44,0,True)
six(12.008,[43,50,59,64,69],.077,1.33)
brush(11.691,.018,.3,True);tap(12.029,.077)
for t,n,v,leng in [
 (.07,76,.08,.45),(.36,79,.09,.36),(.6,83,.073,.59),(1.19,81,.09,.32),(1.41,79,.07,.27),(1.61,78,.074,.47),(2.2,76,.061,.41),
 (2.62,74,.07,.49),(2.83,78,.068,.38),(3.01,81,.081,.41),(3.19,83,.102,.72),(4.03,81,.079,.35),(4.2,78,.056,.31),(4.42,74,.063,.42),
 (4.81,76,.067,.54),(5.02,80,.064,.35),(5.22,83,.08,.61),(5.62,86,.092,.28),(6.2,84,.066,.35),
 (6.42,83,.061,.65),(7.01,79,.058,.29),(7.23,76,.052,.6),(8.06,78,.071,.65),(8.8,76,.06,.4),(9,74,.06,.31),(9.25,69,.053,.28),
 (10.84,75,.067,.35),(11.21,74,.074,.4),(11.43,76,.065,.29),(11.6,78,.071,.35),(11.8,81,.073,.41),(12.01,83,.092,.74),(12.19,86,.079,.69)]:
 tine(t,n,v,leng)
# Background terrace. Remote traffic and soft murmur
t=seconds(13.5)
for pan in [-.95,.95]:
 x=hiss(t,97,11)*.005+hiss(t,641,6)*.0033
 put(0,x,1,pan,room)
 for i in range(30):
  f=R.uniform(96,238);at=R.uniform(-.8,12.8)
  a=seconds(R.uniform(.23,1.8))
  y=oscillator(f*(1+.07*np.sin(a*8+f)+.03*np.cos(a*17)),a)
  y=band(np.tanh(y*2.7),250,820)
  put(at,y*np.sin(pi*a/a[-1])**2,.003,pan,room)
for at in [.13,1.7,1.81,4.38,8.62,8.75,10.02,12.91]:
 tine(at,R.uniform(82,97),.009,.22,.83,True,room)
# Clinks and metal winding
for at,n,v in [(.39,98,.046),(.53,103,.027),(.712,86,.079),(.72,100,.047),(.89,90,.033),(1.49,89,.041),(1.612,93,.063),(2.37,86,.039),(2.56,94,.028),(6.29,89,.024),(12.2,97,.081),(12.243,103,.066),(12.33,107,.046)]:
 tine(at,n,v,.35,-.25 if at<8 else .4,True,foley)
def pop(at,vol,pitch=500,pan=0,l=.042,dest=foley):
 t=seconds(l)
 p=oscillator(pitch*(.78+.91*(t/l)**.69),t)*env(t,.0009,l*.29,.006)
 put(at,p,vol,pan,dest)
def wet(at,d,amp,pan=.0,bubb=1):
 t=seconds(d)
 shape=(np.sin(t*pi/d)**.66)*(.68+.18*np.sin(t*97)+.14*np.cos(t*251))
 p=hiss(t,981,2.6)*.37+hiss(t,2718,1.82)*.27+hiss(t,325,4.6)*.42
 put(at,shape*p,amp,pan,foley)
 for i in range(int(d*105*bubb)):
  u=R.random()
  pop(at+d*u,amp*R.uniform(.14,1.26)*np.sin(u*pi),R.uniform(309,1542),pan+R.uniform(-.04,.04),R.uniform(.011,.046))
for x in [.88,1.68]:
 t=seconds(.594);sh=np.sin(t*pi/.594)**1.6
 p=hiss(t,3124,1.4)+.58*hiss(t,6115,2)+oscillator(2206+29*np.sin(30*t),t)*.46
 put(x,p*sh*.008,1,-.25,foley)
 wet(x-.06,.693,.022,-.26)
wet(2.43,.51,.029,-.29)
pop(3.482,.048,484,-.32,.073)
pop(4.986,.061,573,-.3,.08)
# inhalation, bite, last strand
t=seconds(.522)
put(5.104,(hiss(t,1207,2.3)+.48*hiss(t,2944,2.1))*np.sin(pi*t/.522)**1.36,.016,0,foley)
wet(5.73,.39,.056)
pop(6.09,.089,308)
for j,(x,d) in enumerate([(6.15,.54),(6.62,.46),(7.09,.87)]):
 t=seconds(d)
 p=hiss(t,552,2.2)+.82*hiss(t,1624,1.71)+.51*hiss(t,3422,1.86)
 p*=np.sin(pi*t/d)**.49*(.86+.09*np.cos(t*81)+.05*np.cos(t*183))
 put(x,p,.016+.005*j,-.04,foley)
 wet(x,d,.029,.0,1.57)
pop(7.967,.149,591,0,.068)
pop(8.01,.103,358,.01,.036)
for j,x in enumerate([8.36,8.778,9.17,9.65,10.14]):
 wet(x-.07,.142,.034-j*.003,(-1)**j*.06,.61)
 t=seconds(.162)
 put(x,hiss(t,222,3.6)*env(t,.004,.033,.03),.046-j*.003,0,foley)
 pop(x+.011,.058-j*.007,346,0,.041)
# gulp
t=seconds(.36)
put(10.39,(oscillator(161+132*np.sin(np.pi*t/.36),t)+hiss(t,242,2.1))*.025*np.sin(np.pi*t/.36),1,0,foley)
pop(10.565,.069,215,.01,.1)
wet(10.468,.18,.023)
# Answer the bars on a tremolo of paired strings. Slightly different tuning on the two courses.
def mandolin(t0,n,span,amp):
 q=0
 while q<span:
  tt=seconds(.246)
  pitch=hz(n)
  p=.047*hiss(tt,3320,3.7)*env(tt,.00033,.012)
  for j in range(1,10):
   for mult in [1.0023,.9984]:
    h=oscillator(pitch*j*mult*(1+.00007*j*j),tt,pi*R.uniform(-.12,.12))
    p+=h*(np.sin(j*.72)/(j**.94))*env(tt,.003,.065/j**.32,.068)
  p=band(p,230,5700)
  level=(.41+.59*np.sin(pi*q/span))
  put(t0+q,p,level*amp*R.uniform(.8,1.15),-.53)
  q+=R.uniform(.077,.097)
for tt,n,span,v in [(2.584,66,.23,.017),(2.815,69,.33,.019),(3.19,71,.75,.023),(4.01,69,.19,.018),(4.2,66,.20,.024),(4.4,62,.3,.019),(4.81,64,.31,.018),(5.122,68,.24,.022),(5.4,71,.24,.025),(11.21,62,.16,.014),(11.425,64,.15,.019),(11.62,66,.16,.019),(11.8,69,.18,.021),(12.01,71,.43,.023),(12.2,74,.67,.022)]:
 mandolin(tt,n,span,v)
# The tail of the score drops away for the swallow
time=seconds(duration)
duck=1.-.24*np.minimum(np.clip((time-5.25)*2.8,0,1),np.clip((9.03-time)*1.5,0,1))
music*=duck[:,None]
foley*=(1+.18*np.minimum(np.clip((time-4.76)*6,0,1),np.clip((11.-time)*4,0,1)))[:,None]
# Early reflections and tail
def hall(x,amount):
 irt=seconds(1.25)
 for i in [0,1]:
  h=hiss(irt,1213,19)*env(irt,.027,.164,.09)
  h*=.78/np.linalg.norm(h)
  h[:1093]=0
  for n in range(8):h[R.integers(939,4104)]+=R.uniform(.07,.28)
  x[:,i]+=amount*signal.fftconvolve(x[:,i],h,mode='full')[:len(x)]
 return x
hall(foley,.128);hall(music,.229);hall(room,.33)
music*=.78
track=music+room+foley
track=signal.sosfilt(signal.butter(2,39,btype='high',fs=sr,output='sos'),track,axis=0)
track*=np.minimum(seconds(duration)*32,1)[:,None]*np.minimum((duration-seconds(duration))*2.5,1)[:,None]
track=.88*np.tanh(track*1.61)
sf.write('mix.wav',track,sr,subtype='PCM_24')
for x in [room,music,foley,track]:
 print('Peak %.3f, RMS %.3f, 1/2-second levels (dB)'%(abs(x).max(),np.mean(x*x)**.5),np.round(10*np.log10(np.mean(x.reshape(27,-1)**2,axis=1)+1e-12)))
