"""Instruments, voices and noises, all made from sines, noise and strings of arithmetic."""
import numpy as np
from numba import njit
from scipy.signal import butter,sosfilt,sosfiltfilt,fftconvolve
SR=48000
_r=np.random.default_rng(1)
def N(d): return int(round(d*SR))
def tt(d): return np.arange(N(d))/SR
def noise(d,seed=None): return (np.random.default_rng(seed) if seed is not None else _r).standard_normal(N(d))
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[max(lo,15)/(SR/2),min(hi,SR*.49)/(SR/2)],'band',output='sos'),x)
def lp(x,f,o=2): return sosfilt(butter(o,min(f,SR*.49)/(SR/2),'low',output='sos'),x)
def hp(x,f,o=2): return sosfilt(butter(o,f/(SR/2),'high',output='sos'),x)
def fade(x,a=.004,b=.02):
    x=x.copy(); n=min(N(a),len(x)); m=min(N(b),len(x)); 
    if n: x[:n]*=np.linspace(0,1,n)
    if m: x[-m:]*=np.linspace(1,0,m)
    return x
def seg(d,pts): t=tt(d); return np.interp(t,[p[0] for p in pts],[p[1] for p in pts])
def phase(f): return 2*np.pi*np.cumsum(f)/SR
def nt(n):
    k={'C':0,'D':2,'E':4,'F':5,'G':7,'A':9,'B':11}[n[0]]; i=1
    while n[i] in '#b': k+=1 if n[i]=='#' else -1; i+=1
    return 440*2**((k+12*(int(n[i:])+1)-69)/12)
@njit(cache=True)
def _ks(x,L,d,b):
    n=len(x); y=np.zeros(n); k=int(L); fr=L-k
    for i in range(n):
        a=x[i]
        if i>k+1: a+=d*((1-b)*(y[i-k]*(1-fr)+y[i-k-1]*fr)+b*(y[i-k-1]*(1-fr)+y[i-k-2]*fr) if i>k+2 else 0.0)
        y[i]=a
    return y
def pluck(f,dur=.7,bright=.5,t60=.6,seed=0,vel=1.0):
    """plucked string"""
    n=N(dur); L=SR/f-.5; e=np.zeros(n); m=int(L); q=np.random.default_rng(seed+int(f)).uniform(-1,1,m); q=lp(np.r_[q,q],600+7000*bright*vel)[m:]; q-=q.mean(); e[:m]=q/(np.abs(q).max()+1e-9); d=10**(-3*L/SR/t60); return fade(_ks(e,L,min(d,.9995),.5-.38*bright),.001,.03)*vel
def pizz(f,vel=1.0): x=pluck(f,.55,.32,.30 if f>300 else .5,vel=vel); return (x*.7+bp(x,220,520)*1.2+bp(x,900,1500)*.35)*vel
def pbass(f,vel=1.0): x=pluck(f,.9,.22,.75,vel=vel); return (lp(x,900)*1.2+bp(x,80,200)*.8)*vel
def modal(fr,dc,am,d,seed=0): t=tt(d); r=np.random.default_rng(seed); return sum(a*np.exp(-t/c)*np.sin(2*np.pi*f*t+r.uniform(0,6.28)*(0)) for f,c,a in zip(fr,dc,am))
def celesta(f,d=1.6,vel=1.0): return fade(modal([f,f*2.0,f*4.02,f*6.8],[.55,.30,.12,.05],[1,.30,.26*vel,.12*vel],d),.001,.05)*vel*.6+fade(hp(noise(.02),3000),.0,.015)[:N(.02)].sum()*0
def bell(f,d=1.4,vel=1.0): return fade(modal([f,2*f,3*f],[.45,.22,.10],[1,.22,.08],d),.004,.1)*vel*.6
def saws(f,d,det=(-.10,-.05,0,.06,.11),vib=(5.2,.16),seed=0,glide=None):
    t=tt(d); r=np.random.default_rng(seed); o=np.zeros(len(t)); fb=np.full(len(t),float(f)) if glide is None else glide
    for k in det: v=vib[1]*np.sin(2*np.pi*vib[0]*t*(1+.04*r.normal())+r.uniform(0,6.28)); p=np.cumsum(fb*2**((k+v)/12))/SR+r.uniform(); o+=2*(p%1)-1
    return o/len(det)
def strings(f,d,att=.08,rel=.12,cut=2600,vel=1.0,trem=0,seed=0): x=saws(f,d,seed=seed); x=lp(x,min(cut,f*9),2)+.25*bp(x,280,700); e=np.minimum(1,tt(d)/att)*np.minimum(1,(d-tt(d))/rel); e*=(1-.75*(.5+.5*np.sin(2*np.pi*trem*tt(d)))) if trem else 1; return x*e*vel
def stacc(f,vel=1.0): return strings(f,.20,.008,.10,3800,vel)
def choir(f,d,att=.5,rel=.6,vel=1.0,seed=3): x=saws(f,d,(-.14,-.06,0,.07,.13),(5.4,.22),seed); x=bp(x,560,820)*1.5+bp(x,980,1250)*1.0+bp(x,2500,3000)*.30+lp(x,300)*.4; return x*np.minimum(1,tt(d)/att)*np.minimum(1,(d-tt(d))/rel)*vel
def taiko(vel=1.0,f=62,d=.9): t=tt(d); fr=f*(1+1.1*np.exp(-t/.025)); return fade(np.sin(phase(fr))*np.exp(-t/.22)+.5*lp(noise(d),500)*np.exp(-t/.03)+.12*bp(noise(d),1200,4000)*np.exp(-t/.008),.0005,.05)*vel
def tom(f=110,vel=1.0): t=tt(.5); return fade(np.sin(phase(f*(1+.6*np.exp(-t/.03))))*np.exp(-t/.12)+.2*bp(noise(.5),300,1500)*np.exp(-t/.02),.0005,.05)*vel
def tick(vel=1.0,f=6500): return fade(bp(noise(.05),f*.7,f*1.4)*np.exp(-tt(.05)/.010),.0003,.01)*vel
def shaker(vel=1.0): t=tt(.09); return bp(noise(.09),5000,12000)*np.minimum(1,t/.02)*np.exp(-np.maximum(t-.02,0)/.02)*vel*.6
def rbass(f,d,vel=1.0): x=saws(f,d,(-.07,0,.07),(0,0)); x=np.tanh(2.2*lp(x,240+900*vel)); return fade(x,.003,.04)*vel
def braam(f,d,vel=1.0): t=tt(d); x=sum(saws(f*k,d,(-.12,-.04,.05,.13),(4,.08),seed=int(10*k)) for k in (1,1.498,2)); e=np.minimum(1,t/.03)*np.exp(-t/(d*.55)); x=np.tanh(2.4*lp(x,500)*.8+1.4*bp(x,500,1800)*e); return fade(x*e,.004,.2)*vel
def boom(d=1.6,f=38,vel=1.0): t=tt(d); return fade(np.sin(phase(f*(1+1.6*np.exp(-t/.05))))*np.exp(-t/(d*.32)),.001,.1)*vel
def whoosh(d=.35,lo=300,hi=2600,vel=1.0,peak=.55): t=tt(d); n=noise(d); e=np.exp(-((t/d-peak)/.22)**2); a=lp(n,lo); b=bp(n,lo,hi); return fade(a*.5*e+b*e**1.6,.01,.03)*vel
# ---- cat
def voice(d,f0,form,tilt=1.1,breath=.05,rough=0.0,amp=None,seed=0,kmax=26):
    """additive glottal source through moving formants. f0,form: key lists"""
    t=tt(d); r=np.random.default_rng(seed); f=seg(d,f0); f=f*(1+.006*np.sin(2*np.pi*6.1*t)+.004*lp(r.standard_normal(len(t)),14)*30)
    if rough: f=f*(1+rough*.05*np.sign(np.sin(2*np.pi*31*t))); 
    ph=phase(f); F=[(seg(d,[(p[0],p[1+3*i]) for p in form]),seg(d,[(p[0],p[2+3*i]) for p in form]),seg(d,[(p[0],p[3+3*i]) for p in form])) for i in range((len(form[0])-1)//3)]; o=np.zeros(len(t))
    env=lambda q: sum(g*np.exp(-((q-c)/b)**2) for c,b,g in F)+.03
    for k in range(1,kmax):
        q=k*f
        if q.min()>9500: break
        o+=env(q)/k**tilt*np.sin(k*ph+.3*k*k)*(q<11000)
    n=r.standard_normal(len(t)); b=sum(bp(n,max(80,float(c.mean()-b.mean())),float(c.mean()+b.mean()))*float(g.mean()) for c,b,g in F); o=o+breath*b*2
    if rough: o=np.tanh(o*(1+rough*(.6+.6*np.sin(2*np.pi*43*t+2*np.sin(2*np.pi*7*t)))))
    a=seg(d,amp) if amp else np.ones(len(t)); return fade(o*a,.006,.03)
def mrrow(d=.55,p=1.0,q=True):
    """a small closed-mouth roll that opens into a question"""
    x=voice(d,[(0,430*p),(.14,455*p),(.30,690*p),(.42,(760 if q else 560)*p),(d,(700 if q else 430)*p)],[(0,420,260,1,1400,300,.10,2700,500,.04),(.15,480,260,1,1600,300,.18,2900,500,.06),(.32,930,330,1,1850,420,.75,3300,600,.35),(d,620,280,1,1350,350,.35,2900,500,.10)],amp=[(0,0),(.02,.5),(.14,.6),(.27,1),(.42,.75),(d,0)],breath=.035); t=tt(d); w=np.clip(1-(t-.12)/.05,0,1); return x*(1-.75*w*(.5+.5*np.sin(2*np.pi*27*t)))
def mrp(p=1.0): return voice(.17,[(0,520*p),(.17,790*p)],[(0,520,260,1,1500,320,.2),(.17,900,320,1,1900,400,.6)],amp=[(0,0),(.02,1),(.1,.7),(.17,0)],breath=.04)
def yowl(d=.8,p=1.0,seed=0): return voice(d,[(0,480*p),(d*.2,820*p),(d*.55,900*p),(d*.8,700*p),(d,420*p)],[(0,700,300,1,1500,350,.6,3000,600,.4),(d*.4,1150,380,1,2000,450,.9,3700,700,.6),(d,620,300,1,1200,350,.5,2800,600,.2)],tilt=.75,breath=.12,rough=.9,amp=[(0,0),(.03,.8),(d*.4,1),(d*.8,.7),(d,0)],seed=seed)
def hiss(d=1.0,seed=0): t=tt(d); n=noise(d,seed); e=np.minimum(1,t/.05)*np.exp(-np.maximum(t-d*.45,0)/(d*.20)); x=bp(n,2600,5200)*1.0+bp(n,5200,10500)*.8+bp(n,900,1800)*.18; x*=(1+.25*lp(noise(d,seed+1),30)*25); g=voice(d,[(0,130),(d,95)],[(0,500,220,1,1200,300,.5),(d,420,200,1,1000,300,.3)],rough=1.0,breath=.1); return fade(x*e+.22*g*e,.01,.08)
def growl(d=1.5,f=78,seed=0): return voice(d,[(0,f),(d*.5,f*1.25),(d,f*.95)],[(0,420,200,1,980,260,.6,2300,500,.15),(d,480,200,1,1100,260,.6,2300,500,.15)],tilt=.7,rough=1.0,breath=.15,seed=seed,kmax=40)*seg(d,[(0,0),(.15,1),(d-.2,1),(d,0)])
def purr(d,seed=0):
    t=tt(d); f=25+1.5*np.sin(2*np.pi*.42*t); br=(np.sin(2*np.pi*.42*t)>0); f=f*np.where(br,1.0,1.12); p=np.cumsum(f)/SR; q=p%1; e=np.exp(-q/.16)*(1-np.exp(-q/.02)); n=lp(noise(d,seed),700)*2.2+bp(noise(d,seed+3),900,2400)*.25; x=n*e+.5*np.sin(2*np.pi*p*2)*e*.4; g=.75+.25*np.cos(2*np.pi*.84*t); return x*g
def pad(vel=1.0,seed=0): d=.09; t=tt(d); return fade((lp(noise(d,seed),260)*3.2*np.exp(-t/.018)+bp(noise(d,seed+1),900,2600)*.10*np.exp(-t/.006))*vel,.001,.02)
def claw(vel=1.0,seed=0): r=np.random.default_rng(seed); f=r.uniform(2600,4800); d=.03; t=tt(d); return fade((modal([f,f*1.63,f*2.3],[.004,.003,.002],[1,.6,.4],d)+.5*bp(noise(d,seed),3000,9000)*np.exp(-t/.0025))*vel*.6,.0002,.005)
def scrabble(d,rate=22,vel=1.0,seed=0):
    r=np.random.default_rng(seed); o=np.zeros(N(d)+N(.1)); t=0
    while t<d: x=claw(vel*r.uniform(.4,1),int(r.integers(1e6))); i=N(t); o[i:i+len(x)]+=x; y=fade(bp(noise(.05),1800,5200)*np.hanning(N(.05)),.002,.01)*vel*.10*r.uniform(.3,1); o[i:i+len(y)]+=y; t+=r.exponential(1/rate)
    return o
def lickn(seed=0): d=.17; t=tt(d); return bp(noise(d,seed),1400,5200)*np.hanning(N(d))*(1+.8*np.sign(np.sin(2*np.pi*88*t)))*.35
def sniff(seed=0): d=.11; return bp(noise(d,seed),2200,6500)*np.hanning(N(d))**1.4*.5
# ---- machine
def motor(d,f=182,air=1.0,seed=0,am=.0):
    t=tt(d); w=1+.004*lp(noise(d,seed),6)*60; p=phase(f*w); x=.30*np.sin(p)+.22*np.sin(2*p)+.10*np.sin(3.01*p)+.09*np.sin(7*p)+.05*np.sin(13.02*p); n=noise(d,seed+1); a=bp(n,380,1500)*.35+bp(n,1500,5200)*.22+lp(n,220)*.5; b=1+.10*np.sin(2*np.pi*11*t)+.05*np.sin(2*np.pi*31*t); return (x*.33+a*air)*b*(1+am*np.sin(2*np.pi*3*t))
def servo(d,f0,f1,vel=1.0,seed=0): t=tt(d); f=np.linspace(f0,f1,len(t))*(1+.02*np.sin(2*np.pi*38*t)); p=phase(f); x=.6*np.sin(p+1.6*np.sin(2.01*p))+.25*np.sign(np.sin(p*.5)); x=bp(x,f0*.6,7000)+.10*bp(noise(d,seed),2000,7000); return fade(x*np.minimum(1,t/.012)*np.minimum(1,(d-t)/.03),.002,.02)*vel*.5
def clank(vel=1.0,f=420,seed=0,d=.55): r=np.random.default_rng(seed); k=[1,1.52,2.36,3.18,4.27,5.61,7.13]; return fade((modal([f*q*r.uniform(.97,1.03) for q in k],[.16/(1+.35*i) for i in range(7)],[1/(1+.4*i) for i in range(7)],d)*.5+lp(noise(d,seed),900)*np.exp(-tt(d)/.012)*1.2+bp(noise(d,seed+1),2500,8000)*np.exp(-tt(d)/.010)*.5),.0003,.05)*vel
def latch(vel=1.0,seed=0): return np.r_[clank(.5*vel,1300,seed,.09),clank(vel,900,seed+1,.18)]
def roar(d,seed=0):
    t=tt(d); u=t/d; f=52*(1+.35*np.sin(np.pi*np.minimum(1,u*1.3))); x=saws(1,d,(-.2,0,.17,.31),(9,.3),seed,f); x=np.tanh(3.2*(lp(x,900)+.8*bp(x,700,1500))); g=voice(d,[(0,95),(d*.3,150),(d*.75,135),(d,80)],[(0,480,220,1,900,260,.7,2300,500,.4),(d*.3,860,300,1,1350,340,.9,2900,600,.6),(d,420,200,1,800,240,.5,2100,500,.2)],tilt=.55,rough=1.0,breath=.35,seed=seed,kmax=48); tu=np.sin(phase(280+1500*smooth01(u*1.4)*np.where(u<.75,1,1-(u-.75)*2.2)))*.16; br=.62+.38*np.sign(np.sin(2*np.pi*29*t)); n=bp(noise(d,seed+5),300,3200)*.42*br; return fade((x*.55+g*.75+n+tu)*seg(d,[(0,0),(.06,.8),(d*.3,1),(d*.7,.95),(d,0)]),.01,.12)
def smooth01(u): u=np.clip(u,0,1); return u*u*(3-2*u)
def chime(vel=1.0): o=np.zeros(N(1.7)); [np.add.at(o,slice(N(a),N(a)+N(1.1)),bell(nt(n),1.1,v)) for a,n,v in ((0,'G5',.8),(.14,'B5',.85),(.28,'D6',1.0))]; return o*vel
def powerdown(d=1.1): t=tt(d); f=620*np.exp(-t*2.1)+60; return fade((np.sin(phase(f))*.5+np.sin(phase(f*2))*.18+motor(d,90,.5)*np.exp(-t*2.5))*np.exp(-t*1.3),.004,.1)
# ---- things that break
def ceramic(vel=1.0,size=.5,seed=0,d=.5): r=np.random.default_rng(seed); f=(2100/(.35+size))*r.uniform(.8,1.3); k=[1,1.71,2.43,3.37,4.6]; return fade(modal([f*q*r.uniform(.96,1.04) for q in k],[r.uniform(.02,.09) for _ in k],[r.uniform(.4,1)/(1+.3*i) for i in range(5)],d)*.45+bp(noise(d,seed),2500,11000)*np.exp(-tt(d)/.005)*.7,.0002,.03)*vel
def crash(size=.6,vel=1.0,seed=0,n=26):
    """one pot, many pieces"""
    r=np.random.default_rng(seed); o=np.zeros(N(1.5)); x=bp(noise(.22,seed),700,9000)*np.exp(-tt(.22)/.035)*1.1+lp(noise(.22,seed+1),420)*np.exp(-tt(.22)/.03)*2.0*size; o[:len(x)]+=x
    for i in range(n): a=min(1.0,r.exponential(.10)); y=ceramic(r.uniform(.2,.9)*np.exp(-a*2.2),size*r.uniform(.15,.7),int(r.integers(1e6)),.35); j=N(a); o[j:j+len(y)]+=y[:len(o)-j]
    return fade(o,.0005,.1)*vel*.8
def wood(vel=1.0,f=210,seed=0,d=.35): r=np.random.default_rng(seed); k=[1,1.9,2.9,4.3]; return fade(modal([f*q*r.uniform(.95,1.06) for q in k],[.045,.03,.02,.012],[1,.6,.4,.25],d)+lp(noise(d,seed),1500)*np.exp(-tt(d)/.010)*1.0,.0004,.03)*vel*.8
def splinter(vel=1.0,seed=0):
    r=np.random.default_rng(seed); o=np.zeros(N(1.3)); x=lp(noise(.4,seed),700)*np.exp(-tt(.4)/.05)*3+boom(.4,70)*.9; o[:len(x)]+=x
    for i in range(34): a=min(.9,r.exponential(.10)); y=wood(r.uniform(.2,1)*np.exp(-a*2),r.uniform(260,1100),int(r.integers(1e6)),.16); j=N(a); o[j:j+len(y)]+=y[:len(o)-j]
    return fade(o,.0005,.1)*vel
def soft(vel=1.0,f=120,seed=0): t=tt(.22); return fade((np.sin(phase(f*(1+.5*np.exp(-t/.02))))*np.exp(-t/.04)+lp(noise(.22,seed),500)*np.exp(-t/.03)*1.5)*vel,.001,.03)
def poof(vel=1.0): d=1.8; t=tt(d); return fade((lp(noise(d,5),900)*np.exp(-t/.10)*2.2+bp(noise(d,6),900,5000)*(np.exp(-t/.5)*.35)+boom(d,55)*.7)*vel,.002,.3)
def slats(vel=1.0,seed=0):
    r=np.random.default_rng(seed); o=np.zeros(N(1.0))
    for i in range(46): a=.13*i/46*r.uniform(.9,1.1); y=clank(.12*r.uniform(.5,1),r.uniform(1400,2600),int(r.integers(1e6)),.12); j=N(a); o[j:j+len(y)]+=y[:len(o)-j]
    y=clank(1.0,190,seed,.8)+np.r_[lp(noise(.5,seed),500)*np.exp(-tt(.5)/.04)*2,np.zeros(N(.8)-N(.5))]; j=N(.13); o[j:j+len(y)]+=y[:len(o)-j]; return o*vel
def ir(d=.9,pre=.012,bright=5200,seed=9):
    r=np.random.default_rng(seed); t=tt(d); o=[]
    for c in range(2): n=r.standard_normal(len(t)); h=lp(n,bright)*np.exp(-t/(d*.16)); h[:N(pre)]=0; [h.__setitem__(N(q),h[N(q)]+g*3) for q,g in ((.011+.003*c,.7),(.019-.002*c,-.5),(.027+.004*c,.4),(.041,.3))]; o.append(h/np.sqrt((h**2).sum()))
    return np.stack(o,1)
def wet(x,h): return np.stack([fftconvolve(x[:,c],h[:,c])[:len(x)] for c in range(2)],1)
def scr(d):
    """glazed clay sliding on wood"""
    d=max(d,.05); n=noise(d,31); t=tt(d); g=.5+.5*np.sin(2*np.pi*(95+30*np.sin(2*np.pi*3*t))*t); return fade((bp(n,380,900)*1.2+bp(n,1500,3600)*.5)*(.35+.65*g)+.25*modal([310,742],[9,9],[1,.4],d)*g,.02,.03)
def creak(d):
    t=tt(d); r=np.random.default_rng(7); f=30+70*smooth01(t/d)+8*np.sin(2*np.pi*3.1*t); p=np.cumsum(f)/SR; q=p%1; x=np.exp(-q/.07); e=bp(x-x.mean(),300,900)*1.6+bp(x-x.mean(),1200,2600)*1.0; return fade(e*np.sin(np.pi*np.clip(t/d,0,1))**.5,.02,.06)
def chatter(d):
    """the little stuttering cackle at prey"""
    o=np.zeros(N(d)+N(.1)); t=0; i=0
    while t<d: x=voice(.045,[(0,760+30*(i%3)),(.045,640)],[(0,900,300,1,2100,400,.6)],amp=[(0,0),(.006,1),(.045,0)],breath=.2,seed=i); j=N(t); o[j:j+len(x)]+=x; t+=.085+.012*((i*7)%3); i+=1
    return o
def keyin():
    o=np.zeros(N(.5)); 
    for i,a in enumerate((0,.035,.06,.085,.11,.14)): x=clank(.35+.05*i,1900+130*i,i,.08); j=N(a); o[j:j+len(x)]+=x
    x=bp(noise(.13,4),3000,8000)*np.hanning(N(.13))*.5; o[:len(x)]+=x; return o
