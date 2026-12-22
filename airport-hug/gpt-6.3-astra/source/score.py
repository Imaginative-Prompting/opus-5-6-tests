# Offline stereo score and foley. All oscillators, noises and impulse responses
# are calculated here. There are no audio inputs.
import numpy as np
from scipy import signal
from math import pi
import soundfile
import random
R=48000
duration=36.75
n=int(R*duration)
rng=np.random.default_rng(317210)
random.seed(45)
sin=np.sin
exp=np.exp
def samples(d):return np.arange(int(R*d))/R
def empty():return np.zeros((n,2))
pno=empty()
strings=empty()
terminal=empty()
fx=empty()
def env(t,*points):
    return np.interp(t,points[::2],points[1::2])
def freq(k):return 440*2**((k-69)/12)
def taper(t,a,b):
    return np.sin(np.minimum(1,t/a)*pi/2)**2*np.sin(np.minimum(1,(t[-1]-t)/b)*pi/2)**2
def rms(a):return np.mean(a*a)**.5
def norm(a):return a/(np.max(np.abs(a))+1e-14)
def band(a,f,order=2,typ='bandpass'):
    return signal.sosfilt(signal.butter(order,f,fs=R,btype=typ,output='sos'),a)
def noise(t,lo,hi):
    a=band(rng.standard_normal(len(t)),[lo,hi])
    return a/max(1e-10,rms(a))
def mix(track,t,x,pan=0):
    start=int(R*t); stop=min(n,start+len(x))
    if stop<=0 or start>=n:return
    a=max(0,-start)
    track[start+a:stop,0]+=((np.sqrt((1-pan)*.5))*x)[a:stop-start]
    track[start+a:stop,1]+=((np.sqrt((1+pan)*.5))*x)[a:stop-start]
def reverb(x,rt60,size,damp,early=.037):
    # decorrelated stochastic late field plus discrete early reflections
    t=samples(rt60*1.21)
    y=empty()
    for side in range(2):
        ir=rng.standard_normal(len(t))*(1-exp(-t*size))*exp(-6.91*t/rt60)
        ir=band(ir,[98,damp],2)
        ir/=np.linalg.norm(ir)
        for i in np.array([.005,.0071,.015,.037,.049,.072,.086,.101,.128,.154])+rng.uniform(-.003,.003,10):
            ir[int(i*R)]+=rng.choice([-1,1])*.39*exp(-10*i)
        delay=int(R*(early+.003*side))
        y[delay:,side]=signal.oaconvolve(x[:,side]*.76+x[:,1-side]*.24,ir)[:n-delay]
    return y

def bell(time,k,v,pan):
    t=samples(2.6)
    y=sum(a*exp(-d*t)*sin(t*2*pi*f*freq(k)) for f,a,d in [(1,1,3),(2,.24,4),(2.993,.13,6),(4.12,.058,9),(6.38,.015,14)])
    mix(terminal,time,v*y*taper(t,.011,.22),pan)
def key(time,k,v=1,hold=2.3):
    # felt hammer against detuned strings with inharmonicity and double decay
    f=freq(k)
    t=samples(hold+1.1)
    y=t*0
    B=.000062+.000087*(f/580)**2
    for i in range(1,15):
        F=f*i*np.sqrt(1+B*i*i)
        if F>7800:break
        vol=np.exp(-F/(990+v*1140))*abs(np.sin(pi*i/8.85))**.84/(i**1.54)
        if i==1:vol*=min(1,.63+f/234)
        fast=exp(-(.56+F*.0024+i*.54)*t)
        slow=exp(-(.35+F*.00091+i*.137)*t)
        decay=fast*.63+slow*.37
        phase=rng.uniform(-.84,.84)
        w=2*pi*F
        y+=vol*decay*(sin(w*t+phase+.035*sin(3.6*t))+.58*sin(w*1.00081*t+phase+.25)+.29*sin(w*.99866*t+phase-.13))
    y=y*taper(t,.007+.8/f,.23)*exp(-np.maximum(t-hold,0)*6)
    t2=samples(.23)
    attack=noise(t2,214,2294)*.013+noise(t2,51,191)*.027
    y[:len(t2)]+=attack*exp(-29*t2)*taper(t2,.004,.089)
    mix(pno,time,(.88 if k<59 else 1.15 if k<71 else 1.31)*v*y,.014*(k-62))
def chord(t,keys,g=1,d=2.25,r=.024):
    for i,k in enumerate(keys):key(t+r*i+random.uniform(-.006,.006),k,g*random.uniform(.7,.98),d)
# D major / B minor. The rhythm of the bell returns as a piano figure.
def music():
    bell(.68,78,.077,-.46)
    bell(1.132,81,.071,-.42)
    bell(1.704,74,.065,-.42)
    chord(3.66,[43,50,59,66],.44,3.1,.042)
    chord(5.45,[45,52,61],.31,1.32,.061)
    chord(6.95,[35,47,54,62],.58,3.46,.035)
    chord(8.67,[50,59],.36,1.61)
    chord(10.44,[43,50,59,66],.55,2.79,.052)
    chord(12.02,[45,52,64],.39,1.44,.029)
    chord(13.41,[42,50,57,62],.58,1.58,.031)
    chord(14.93,[40,47,55,62],.54,1.32,.028)
    chord(16.24,[43,50,59,62],.65,1.19)
    chord(17.55,[45,52,57,62,64],.71,1.82)
    chord(18.96,[45,52,61,67],.51,.78)
    # broken melody
    for x,k,v,d in [
        (3.92,78,.62,2.4),(4.51,81,.48,2.34),(5.22,74,.59,1.68),
        (6.36,73,.39,.65),(6.98,71,.55,2.94),(7.62,66,.42,2.67),(8.72,69,.41,1.69),
        (9.71,62,.21,.65),(10.62,66,.54,2.11),(11.51,69,.48,1.53),(12.12,76,.52,1.28),
        (12.95,73,.45,.48),(13.52,74,.77,2.23),(14.42,69,.44,1.69),(14.99,71,.69,1.98),
        (15.44,74,.46,.75),(15.9,76,.53,1.09),(16.25,78,.61,1.18),(16.72,74,.47,.84),
        (17.13,71,.59,.62),(17.58,76,.76,1.03),(17.98,78,.58,1.12),(18.44,79,.73,1.01),
        (18.99,81,.72,.87),(19.48,73,.49,.42)]:
        key(x,k,v,d)
    chord(20.58,[38,45,50,57,62,66],.91,2.14,.016)
    chord(22.57,[37,45,52,57,64],.59,1.95,.041)
    chord(24.48,[35,42,50,59,62],.65,1.95,.045)
    chord(26.43,[33,45,54,62],.54,2.06,.039)
    chord(28.31,[43,50,57,59],.48,2.1,.037)
    chord(30.18,[45,52,57,62],.39,1.4,.044)
    key(31.13,61,.38,.75)
    chord(31.97,[38,45,50,57,62,66],.43,3.6,.051)
    for x,k,v,d in [
        (20.69,86,.82,1.96),(21.48,81,.63,1.3),(21.97,78,.53,1.5),
        (22.67,76,.72,1.86),(23.59,73,.53,1.06),(24.54,74,.69,2.13),
        (25.19,71,.53,1.14),(25.88,69,.41,1.87),(26.52,66,.56,2.44),
        (27.47,69,.5,1.82),(28.39,71,.52,1.86),(29.28,74,.43,1.15),
        (30.31,76,.47,1.42),(31.15,69,.3,.81),
        (32.21,78,.51,2.9),(32.84,81,.41,2.3),(33.67,74,.55,2.65),(34.8,86,.16,1.57)]:
        key(x,k,v,d)
def bow(start,end,k,gain,pos=0,slow=.48,players=3):
    # ensemble: individual bow speed and independent vibrato per player
    for i in range(players):
        rate=rng.uniform(4.61,5.64)
        det=rng.normal(0,.0023)
        f=freq(k)*(1+det)
        t=samples(end-start+.57)
        vibr=rng.uniform(.0022,.0057)*np.minimum(1,t*2)
        velocity=sin(t*1.4+rng.uniform(0,pi*2))*.14+1+.073*sin(4.75*t+i)
        phase=np.cumsum((1+vibr*sin(2*pi*rate*t+sin(t*2.34)+i)+.0013*sin(t*3+i)-.011*exp(-t*16))*(2*pi*f/R))
        rad=rng.uniform(-pi,pi)
        z=t*0
        for j in range(1,16):
            F=f*j
            if F>5100:break
            a=(.68+1.5*exp(-((F-512)/112)**2)+.9*exp(-((F-986)/281)**2)+.7*exp(-((F-2550)/357)**2))*exp(-F/3200)*j**(-1.09)
            z+=a*sin(j*phase+rad+rng.uniform(-1,1))
        z+=noise(t,330,3800)*.025
        z/=rms(z)
        curve=taper(t,slow+rng.uniform(-.073,.18),.73+rng.uniform(0,.22))
        pos1=np.clip(pos+rng.uniform(-.36,.36),-.94,.94)
        mix(strings,start-.24+rng.uniform(-.08,.08),gain*z*curve*velocity/players**.57,pos1)
def orchestra():
    for a,b,ks,g in [
        (3.92,6.92,[43,62],.062),
        (6.86,10.41,[47,54,62],.081),
        (10.39,11.93,[43,59,66],.089),
        (11.95,13.44,[45,57,64],.084),
        (13.45,14.88,[42,57,62,69],.109),
        (14.88,16.24,[40,55,62,71],.116),
        (16.24,17.52,[43,55,59,74],.128),
        (17.53,18.96,[45,57,64,74],.152),
        (18.92,19.94,[45,57,61,76],.171),
        (20.54,22.55,[38,50,57,66,74],.181),
        (22.55,24.42,[37,52,57,64,76],.166),
        (24.43,26.41,[35,50,59,66,78],.155),
        (26.4,28.31,[33,50,57,62,74],.144),
        (28.31,30.19,[43,50,59,66,71],.12),
        (30.18,31.91,[45,52,57,64,69],.094),
        (31.91,35.24,[38,50,57,62,66],.077)]:
        for i,k in enumerate(ks):
            bow(a,b,k,g*(.87 if i==0 else .68 if k>68 else .73),[.26,-.35,.28,-.34,.05][i],.5 if b-a>1.8 else .34)
    # cello counterpoint
    for a,b,k in [(13.5,15,54),(15,16.22,52),(16.22,17.48,50),(17.47,18.45,52),(18.45,19.85,57),
     (20.52,22.51,54),(22.5,24.4,52),(24.41,25.32,50),(25.32,26.34,52),(26.37,27.35,54),
     (27.34,28.28,57),(28.29,29.18,59),(29.2,30.11,54),(30.15,31.85,52),(31.9,34.7,50)]:
        bow(a,b,k,.111,.16,.3,2)
def puff(bus,time,length,low,high,v,pan=0,shape=.17):
    t=samples(length)
    mix(bus,time,noise(t,low,high)*v*taper(t,length*shape,length*(1-shape)),pan)
def thunk(bus,time,f,g,l,pan=0):
    t=samples(l)
    k=f*t-.62*exp(-48*t)
    mix(bus,time,g*(sin(2*pi*k)+.3*sin(2*pi*1.77*k))*taper(t,.002,l*.79)*exp(-t*6/l),pan)
def steps(at,pan,v,bus=terminal):
    for i in at:
        f=random.uniform(.87,1.09)
        g=v*random.uniform(.85,1.13)
        thunk(bus,i,122*f,.132*g,.23,pan)
        thunk(bus,i+.013,276*f,.044*g,.106,pan)
        puff(bus,i,.109,538,4800,.023*g,pan,.025)
        puff(bus,i+.021,.14,144,812,.041*g,pan,.21)
        puff(bus,i+.064,.179,1143,4406,.014*g,pan,.14)
def breath(x,l,g,pan,catch=False):
    t=samples(l)
    shape=taper(t,l*.5,l*.75)*(.85+.15*sin(23*t))
    z=.67*noise(t,811,1799)+.23*noise(t,2201,3694)+noise(t,315,640)+.06*noise(t,3311,7793)
    if catch:
        shape*=.6+.4*sin(t*20+1.2*sin(7*t))
        z+=.2*sin(2*pi*(273*t-30*t*t+sin(20*t)*.22))
    mix(fx,x,z*shape*g,pan)
def soundscape():
    t=samples(duration)
    for side in [-.76,.83]:
        # distant ventilation, low traffic bed
        mix(terminal,0,noise(t,42,152)*.042+noise(t,215,493)*.013+noise(t,1332,5334)*.003,side)
        # many blurred overlapping speech-like formants
        for run in range(7):
            a=t*0
            k=0
            while k<n:
                s=samples(random.uniform(.6,1.7))
                low=random.uniform(120,253)
                syll=random.uniform(2.4,4.7)
                phi=random.uniform(-pi,pi)
                f0=low*(1+.072*sin(s*11+phi)+.04*sin(s*28)+.16*sin(s*5.1+phi))
                ph=np.cumsum(f0*2*pi/R)
                y=np.zeros(len(s))
                f1=random.uniform(300,1040)
                for j in range(1,9):
                    y+=sin(ph*j+phi)*(.23/j+.42*exp(-((low*j-f1)/260)**2)+.24*exp(-((low*j-1490)/480)**2))
                y*=taper(s,.27,.44)*(.24+.67*sin(s*pi*syll+sin(9*s)+phi)**2)
                a[k:k+len(s)]+=y[:max(0,n-k)]
                k+=len(s)+int(R*random.uniform(.1,.56))
            mix(terminal,0,a*.018,side)
    # receding turbines outside the glass
    t=samples(9.5)
    ph=np.cumsum((1.08-.17*t/10)*2*pi*92/R)
    mix(terminal,0,(noise(t,32,110)*.049+noise(t,244,661)*.014+sin(ph)*.017+sin(ph*6.8)*.0036)*taper(t,1.62,8),.77-.14*t)
    for at,dir in [(.13,-1),(2.8,1),(7.13,-1),(17.69,1),(32.6,1)]:
        dur=2.7
        t=samples(dur)
        pan=dir*(t/dur-.5)*1.65
        z=(noise(t,135,343)*.051+noise(t,912,3224)*.013)*(.9+.1*sin(t*172))
        mix(terminal,at,z*taper(t,1.52,1.59),pan)
        steps(np.arange(at+.16,at+dur,.45),dir*.43,.53)
        for j in range(6):
            thunk(terminal,at+.11+.426*j,317,.072,.119,dir*(j-3)*.29)
    for j in range(48):
        steps([rng.uniform(.17,36)],rng.uniform(-.88,.88),rng.uniform(.08,.41))
    # handling the photo
    for at in [2.27,4.72,6.41,6.59]:
        puff(fx,at,.25,631,6132,.011,-.25)
        puff(fx,at+.046,.31,146,781,.023,-.33)
    # opening doors
    thunk(fx,6.97,128,.17,.52)
    t=samples(1.83)
    for dir in [-1,1]:
        mix(fx,7.03,(noise(t,161,630)*.021+noise(t,1100,3811)*.011+.009*sin(2*pi*(172*t-9*t*t)))*taper(t,.44,1.1),t*dir*.48)
    thunk(fx,8.67,104,.12,.47)
    breath(10,.57,.012,.22)
    breath(11.02,.79,.018,-.2)
    breath(13.64,.73,.021,.19)
    breath(14.92,.86,.022,.18,True)
    # handle and launch
    for i,f in [(16.65,644),(16.72,388),(16.78,1203)]:
        thunk(fx,i,f,.083,.16,.26)
        puff(fx,i,.11,981,7609,.022,.26,.05)
    puff(fx,16.48,.93,213,1521,.042,.33,.54)
    puff(fx,16.72,.61,1053,4517,.014,.28,.36)
    steps([17.11,17.55,17.98,18.43,18.83,19.25,19.66,20.06,20.46],.23,1.09,fx)
    steps([19.48,20.057],-.3,.86,fx)
    for at in [17.23,17.64,18.05,18.47,18.87,19.27,19.65]:
        puff(fx,at,.43,348,2513,.017,.25,.53)
    # impact, then wool pulling, catching breath 
    thunk(fx,20.522,64,.38,.73,.05)
    thunk(fx,20.57,102,.18,.44,-.16)
    for at,l,g in [(20.44,.68,1.7),(20.62,.51,1.6),(20.89,.82,1.15),(21.55,.58,.81),(22.71,.82,.75),(23.31,.67,.85),(26.78,.75,.54),(28.2,.97,.88),(29.38,.72,.63)]:
        puff(fx,at,l,115,632,.044*g,.1,.28)
        puff(fx,at,l,492,2399,.021*g,-.26,.34)
        puff(fx,at+.14,l*.74,912,4721,.009*g,.27,.17)
    breath(20.68,.83,.029,-.19)
    breath(22.61,1.2,.032,.23)
    breath(24.09,.93,.041,.22,True)
    breath(25.48,.94,.023,.15)
    breath(27.47,.74,.033,-.1,True)
    breath(28.88,1.8,.027,-.19)
def master():
    t=samples(duration)
    soundscape()
    print('terminal',flush=True)
    music()
    print('piano',flush=True)
    orchestra()
    print('strings',flush=True)
    air=terminal+.49*reverb(terminal,2.17,49,3155)
    air*=env(t,0,.74,3,1,4,.58,7,.69,9.5,.87,10.6,.51,13.5,.28,16.51,.13,19.83,.06,20.53,.014,29.3,.02,31.25,.18,33.28,.65,35.36,.36,36.71,0)[:,None]
    soft=fx+.22*reverb(fx,1.61,55,5814)
    p=pno+.50*reverb(pno,3.75,20,5291)
    s=strings+.73*reverb(strings,3.9,24,4485)
    focus=env(t,0,1,19.48,1,20.35,.08,20.51,.08,20.63,1,32,1,35.28,.78,36.7,0)[:,None]
    sound=.73*air+.96*soft+focus*(p*.384+s*.244)
    # keep the low midrange clear, lift the bow and cloth details
    sound+=.33*signal.sosfilt(signal.butter(1,1650,fs=R,btype="high",output="sos"),sound,axis=0)
    print('RMS', [rms(x) for x in (air,soft,p,s,sound)],flush=True)
    sound=signal.sosfilt(signal.butter(2,31,fs=R,btype='high',output='sos'),sound,axis=0)
    sound*=taper(t,.43,1.32)[:,None]
    y=.87*np.tanh(sound*1.23)
    print('mix',rms(y),np.max(abs(y)),flush=True)
    soundfile.write('music.wav',y,R,subtype='PCM_24')
if __name__=='__main__':master()
