"""Offline synthesis of the 48 kHz stereo effects and score."""
import numpy as np
from scipy import signal
from scipy.io import wavfile
from scipy.ndimage import maximum_filter1d,gaussian_filter1d
fs=48000
N=11*fs
rng=np.random.default_rng(7378)
uni=rng.uniform
mix=np.zeros((N,2))
wet=np.zeros_like(mix)
def axis(length=11):return np.arange(round(fs*length))/fs
def env(t,*p):
    x,y=zip(*p)
    return np.interp(t,x,y)
def ramp(x):
    u=np.clip(x,0,1)
    return u*u*(3-2*u)
def filt(x,lo,hi,order=2):
    return signal.sosfilt(signal.butter(order,[lo,hi],fs=fs,btype='band',output='sos'),x)
def noise(t,lo,hi):
    a=filt(rng.normal(size=t.shape),lo,hi)
    return a/(np.std(a)+1e-6)
def osc(f,phase=0):
    return np.sin(np.cumsum(f)*(np.pi*2/fs)+phase)
def sine(t,f,p=0):return np.sin(2*np.pi*f*t+p)
def layer(at,x,vol=1,p=0,send=.2):
    i=round(at*fs)
    if i<0:x=x[-i:];i=0
    n=min(N-i,len(x))
    if n<=0:return
    a=(x[:n]*vol)[:,None]*np.sqrt([1-p,1+p])
    mix[i:i+n]+=a;wet[i:i+n]+=a*send
def air(start,dur,low,hi,amt,pan=0,peak=.6,send=.24):
    s=axis(dur);u=s/dur
    q=ramp(u/peak)*ramp((1-u)/(1-peak))
    layer(start,noise(s,low,hi)*q,amt,pan,send)
def boom(at,power,base=37):
    s=axis(2.5); atk=ramp(s/.004)
    x=osc(base+86*np.exp(-s*26)+13*np.exp(-s*4))*np.exp(-s*3.4)
    layer(at,(x+.4*osc(base*1.49+119*np.exp(-s*20))*np.exp(-s*7))*atk,power,0,.22)
    for p in [-.68,.68]:
        heat=noise(s,36,129)*np.exp(-s*3.3)*.39+noise(s,132,614)*np.exp(-s*5)*.157+noise(s,910,7017)*np.exp(-s*13)*.079
        layer(at,heat*atk,power,p,.45)
def clang(at,power,base=250,pan=0,dec=1):
    s=axis(dec*1.13)
    a=0
    for j,r in enumerate([1,1.45,2.34,3.44,4.93,6.51,8.17,10.2]):
        freq=base*r*uni(.97,1.03)
        if freq<12000:
            a+=sine(s,freq,uni(-3,3))*np.exp(-s*(5.3+1.64*j)/dec)/((1+j)**.65)
    a+=noise(s,400,8400)*np.exp(-s*103)*1.3+noise(s,89,870)*np.exp(-s*32)*.7
    layer(at,a*ramp(s/.0013),power,pan,.33)
def lock(frame,vol,p=0,tune=1):
    at=frame/24
    clang(at-.071,vol*.37,520*tune,p-.09,.35)
    clang(at-.044,vol*.43,291*tune,p+.076,.26)
    clang(at,vol,116*tune,p,.81)
    clang(at+.012,vol*.44,620*tune,p,.82)
    s=axis(.4)
    layer(at,osc((49+128*np.exp(-s*38))*tune)*np.exp(-s*13)*ramp(s/.002),vol*1.87,p,.26)
def hydraulics(f,length,power,pan,rev=False):
    at=f/24;dur=length/24
    t=axis(dur);u=t/dur
    envelope=ramp(u/.2)*ramp((1-u)/.11)
    speed=uni(.78,1.13)*(93+144*np.sin(u*3.05)+27*np.sin(u*8.9))
    if rev:speed=speed[::-1]
    ph=np.cumsum(speed*2*np.pi/fs)
    z=(.22+.78*np.sin(ph*.059)**2)
    synth=(.58*np.sin(ph)+.31*np.sin(2.12*ph)+.18*np.sin(3*ph+.43*np.sin(9*ph)))*z
    a=filt(synth*.73+.32*noise(t,115,880)+.084*noise(t,1160,8363),53,5401)
    layer(at,a*envelope,power,pan,.25)
    i=.057
    while i<dur*.93:
        clang(at+i,power*uni(.07,.21),uni(316,905),pan,.124)
        i+=uni(.028,.093)*(1.3-.77*i/dur)
    air(at+dur-.106,.48,2174,9440,power*.264,pan,.09)
# induction and exhaust
t=axis(4.9)
rpm=env(t,(0,4520),(.55,6410),(.91,7900),(1.016,5570),(1.447,6540),(1.88,7630),(2.26,5420),(2.34,6810),(2.797,4270),(3.059,4970),(3.56,1900),(4.227,711),(4.9,250))
rpm+=32*np.sin(49*t)+28*noise(t,2,26)
crank=np.cumsum(rpm*(np.pi*2/fs/60))
thr=env(t,(0,.78),(.88,1),(.94,.57),(1.037,.944),(1.86,1),(2.227,.6),(2.355,.87),(2.8,.51),(3.15,.7),(3.72,.22),(4.23,.05),(4.9,0))
for ch in [-1,1]:
    z=0
    for h,b in zip([.5,1,1.5,2,2.5,3,4,5,6,7.5,10,12.5,15,17.5,20,25,30],[.3,.67,.19,.28,.38,.23,.17,.81,.25,.12,.49,.18,.23,.06,.12,.052,.036]):
        z+=b*np.sin(h*crank+uni(-.4,.4)+np.sin(crank*.5)*.108)
    z+=noise(t,42,2013)*.17
    layer(0,np.tanh(z*1.73)*thr,.272,.52*ch,.178)
    layer(0,(noise(t,36,206)*.114+noise(t,620,5110)*.037)*ramp((4.66-t)/1.72),.87,ch*.86,.31)
    for i in range(11):
        air(i*.286+ch*.093,.325,86,1300,.055,.8*ch)
# skidding tires
t=axis(1.957)
for i in range(3):
    fre=uni(644,970)+119*np.sin(t*3.753)+66*noise(t,2,18)
    layer(1.89,(osc(fre)+.32*osc(fre*1.992)+.86*noise(t,680,4116))*ramp(t/.31)*ramp((1.83-t)/1.23),.048,[.69,-.5,.05][i],.42)
for at in [.95,2.261,2.36,2.68]:
    boom(at,.211,55);clang(at,.06,138)
# servos lock in sequence
for f,l,v,p in [(54,13,.153,.16),(62,18,.28,-.49),(65,22,.25,.58),(75,10,.19,-.55),(79,21,.37,.34),(88,15,.22,-.37),(94,15,.33,.48),(101,14,.22,-.62),(113,11,.2,.56),(122,11,.2,.29),(135,11,.11,-.44),(143,13,.21,0),(151,24,.27,-.62),(159,17,.32,.56),(171,9,.133,.03),(185,9,.118,.44),(222,12,.139,-.37),(237,6,.083,.15)]:
    hydraulics(f,l,v,p,f%2)
for f,v,p in [(58,.13,0),(65,.29,.56),(69,.178,-.52),(76,.242,-.16),(83,.32,.39),(89,.193,-.34),(95,.323,-.64),(99,.311,.67),(105,.24,.03),(112,.292,-.36),(118,.552,-.48),(124,.19,.74),(132,.536,.42),(138,.182,-.3),(145,.13,.21),(157,.322,.1),(166,.162,-.63),(175,.37,-.44),(179,.34,.51),(184,.171,.2),(191,.107,-.4),(234,.221,-.19),(244,.175,.02)]:
    lock(f,v,p,uni(.739,1.236))
for f,v,k in [(63,.58,39),(83,.77,36),(100,.56,53),(118,1.03,34),(132,1.28,31),(157,.48,48),(177,1.17,37),(234,.62,36.7)]:
    boom(f/24,v,k)
    if f in [118,132]:
        for j in range(28):clang(f/24+uni(.021,.617),uni(.009,.057),uni(430,1352),uni(-.9,.9),.412)
for x,y,z in [(2.15,1.52,.173),(2.869,1.738,.27),(4.1,1.07,.23),(4.93,.89,.125),(5.363,1.192,.154),(6.0,1.78,.246),(7.44,2.274,.108),(9.12,1.343,.15)]:
    air(x,y,44,477,z,.217)
    air(x+.044,y,806,3908,z*.313,-.473)
# layered analog brass: low D, climbing fourth and fifth
def horn(at,key,dur,amp,attack=.133):
    freq=36.708*2**(key/12)
    t=axis(dur)
    for p in [-.7,.7]:
        phase=np.cumsum(freq*(1+uni(-.004,.004)-.026*np.exp(-t*8)+.0019*np.sin(24*t))*(2*np.pi/fs))
        v=0
        for n in range(1,18):
            v+=np.sin(n*phase+uni(-.6,.6))*n**-.882
        v=np.tanh(v*(.76+.23*np.sin(t*2.9)))
        layer(at,v*ramp(t/attack)*ramp((dur-t)/(.63*dur)),amp,p,.508)
for at,n,dur,vol in [(0,0,3.8,.167),(0,7,2.84,.094),(1.23,19,1.68,.071),(2.62,0,2.38,.21),(3.27,10,1.58,.084),(3.423,17,1.416,.113),(4.918,-2,1.312,.223),(5.5,-5,1.53,.269),(5.49,7,1.633,.142),(6.07,14,1.285,.137),(6.519,17,1.524,.114),(7.278,0,3.817,.36),(7.32,7,3.526,.205),(7.388,12,3.222,.158),(7.44,15,2.716,.088),(8.13,19,2.161,.115),(8.84,22,1.886,.069),(9.62,24,1.504,.081),(9.719,0,1.374,.221)]:
    horn(at,n,dur,vol)
# induction rises at the final look
t=axis(2.7)
q=ramp(t/1.62)*ramp((2.59-t)/.62)
layer(8.3,(osc(82+65*q)+.3*osc(150+144*q)+.16*osc(518+653*q)+noise(t,96,634)*.29)*q,.151,0,.5)
for p in [-.69,.69]:air(0,13,76,1035,.052,p,.45)
# Granular spray, brake chatter, relay pings and a rising charge
for f,side in [(118,-.57),(132,.49)]:
    for k in range(82):
        s=axis(.114)
        start=f/24+uni(.009,.493)
        tone=uni(1440,6598)
        x=noise(s,3100,12000)*.638+osc(tone*(1.56-np.exp(-s*127)))
        layer(start,x*ramp(s/.0012)*np.exp(-s*64),uni(.003,.022),np.clip(side+uni(-.54,.64),-.97,.97),.171)
    air(f/24,.755,995,7080,.115,side,.106)
    air(f/24+.021,.663,93,343,.205,side,.078)
    # detuned metallic plate resonance
    s=axis(1.28)
    x=0
    for k in [73,112,123,217,283,418,671,732,1148,1612,2301,3581,3780]:
        x+=osc(k*uni(.861,1.173)*(1+.173*np.exp(-s*98)))*np.exp(-s*(3.721+k*.007))*(100/k)**.42
    layer(f/24+.017,x*ramp(s/.005),.116,side,.426)
for f,g in [(100,.39),(151,.38),(228,.731)]:
    for side in [-.73,.73]:
        t=axis(.902)
        env1=ramp(t/.167)*np.exp(-np.maximum(t-.18,0)*6.52)
        roll=env(t,(0,419),(.128,1376),(.162,1581),(.184,1021),(.223,932),(.901,870))+1.728*side
        sig=osc(roll)*.122+osc(roll*2.012)*.052+osc(roll*.251)*.214
        layer(f/24,sig*env1,g,side,.543)
    air(f/24-.1,.904,1018,7833,.074*g,.034,.37)
# high sustained voicing over the low brass
for f,key,dur,amp in [(5.52,24,1.74,.046),(6.31,26,1.621,.062),(7.29,27,2.349,.056),(7.31,31,3.124,.067),(8.13,34,2.52,.054),(9.6,36,1.364,.048)]:
    for side in [-.78,.78]:
        t=axis(dur)
        pitch=36.708*2**(key/12)*uni(.997,1.002)
        ph=np.cumsum(pitch*(np.pi*2/fs)*(1+.0028*np.sin(31*t+side)+.00148*noise(t,.38,12)))
        voice=sum(np.sin(j*ph+uni(-1.9,1.9))*j**-1.22 for j in range(1,10))
        layer(f,voice*ramp(t/.327)*ramp((dur-t)/(.725*dur)),amp,side,.698)

for ch in [0,1]:
    t=axis(1.9)
    ir=noise(t,155,7021)*np.exp(-4.01*t)*ramp((t-.022)/.043)
    ir/=np.linalg.norm(ir)
    mix[:,ch]+=signal.fftconvolve(wet[:,ch]+.389*wet[:,1-ch],ir)[:N]*.66
    for j in range(5):
        delay=round(fs*uni(.052,.372))
        mix[delay:,ch]+=wet[:-delay,1-ch]*uni(.067,.22)
    mix[:,ch]=filt(mix[:,ch],27,16500)
# bus compression
t=axis()
mix*=ramp(t/.067)[:,None]*ramp((11-t)/.381)[:,None]
levels=np.sqrt(np.maximum(1.e-7,signal.fftconvolve(np.mean(mix**2,axis=1),np.ones(6048)/6048,'same')))
mix*=((.25/np.maximum(.159,levels))**.366)[:,None]
express=env(t*24,(0,.78),(18,.944),(22,.735),(27,.856),(44,.935),(55,.762),(63,1.011),(69,.95),(85,1.092),(98,1.014),(105,.889),(114,.557),(117,.549),(118,1.135),(123,1.019),(129,.715),(131,.727),(132,1.133),(142,.941),(151,.762),(157,.944),(165,.852),(171,.784),(175,1.131),(180,1.126),(191,.917),(214,.782),(227,.844),(233,1.071),(243,1.037),(261,.929))
mix*=express[:,None]
mix=np.tanh(mix*.818)*.66
print('rms',20*np.log10(np.mean(mix**2)**.5),'max',abs(mix).max(),'correlation',np.corrcoef(mix.T)[0,1])
wavfile.write('render/mix.wav',fs,(mix*32767).astype(np.int16))
