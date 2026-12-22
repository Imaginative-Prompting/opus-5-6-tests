# Every sound is synthesised here: rain, room, fork, pasta, eating, and an original little waltz.  48 kHz stereo -> work/audio.wav
import sys, numpy as np, soundfile as sf; sys.path.insert(0,'src'); import shots as sh; from scipy.signal import butter, sosfilt, sosfiltfilt, fftconvolve, lfilter
SR=48000; START={}; t0=0
for s in sh.SHOTS: START[s['name']]=(t0/24.,s['T0']); t0+=s['n']
DUR=t0/24.+2.6; N=int((DUR+.02)*SR); rng=np.random.default_rng(77); dry=np.zeros((N,2)); wet=np.zeros((N,2)); outside=np.zeros((N,2)); music=np.zeros((N,2))
def ft(T):   # story time -> film time (first shot that contains it)
    for s in sh.SHOTS:
        if s['T0']-1e-6<=T<s['T1'] and not(s['name']=='window_in'): return START[s['name']][0]+T-s['T0']
    return None
def bp(x,lo,hi,o=2): return sosfilt(butter(o,[lo,hi],'band',fs=SR,output='sos'),x)
def lp(x,f,o=2): return sosfilt(butter(o,f,'low',fs=SR,output='sos'),x)
def hp(x,f,o=2): return sosfilt(butter(o,f,'high',fs=SR,output='sos'),x)
def put(bus,x,t,g=1.,pan=0.):
    i=int(t*SR); 
    if i>=N or i+len(x)<=0: return
    a=max(0,-i); x=x[a:]; i=max(i,0); x=x[:N-i]; l,r=np.cos((pan+1)*np.pi/4),np.sin((pan+1)*np.pi/4); bus[i:i+len(x),0]+=x*g*l*1.2; bus[i:i+len(x),1]+=x*g*r*1.2
def env(n,a,d,c=1.): t=np.arange(n)/SR; return np.minimum(t/max(a,1e-4),1)*np.exp(-np.maximum(t-a,0)/d)**c
def noise(d): return rng.normal(size=int(d*SR))
def swell(d,p=.35): u=np.linspace(0,1,int(d*SR)); return np.where(u<p,np.sin(u/p*np.pi/2)**2,np.cos((u-p)/(1-p)*np.pi/2)**2)
# ---------------------------------------------------------------- weather and room
def rain(d,dens,bright):
    n=int(d*SR); base=np.stack([lp(hp(rng.normal(size=n),300),7000) for _ in range(2)],1)*.05; slow=.8+.2*np.sin(2*np.pi*.23*np.arange(n)/SR+1)*np.sin(2*np.pi*.11*np.arange(n)/SR); base*=slow[:,None]; out=base
    for k in range(int(d*dens)):
        i=rng.integers(0,n-3000); f=rng.uniform(1400,6800); L=int(rng.uniform(.004,.022)*SR); t=np.arange(L)/SR; x=np.sin(2*np.pi*f*t*(1-.8*t))*np.exp(-t/(L/SR/4.5))*rng.lognormal(-3.6,.8)*bright; p=rng.random(); out[i:i+L,0]+=x*(1-p); out[i:i+L,1]+=x*p
    return out
R=rain(DUR+.02,150,1.)[:N]; gate=np.zeros(N); fade=lambda t,w: np.clip((np.arange(N)/SR-t)/w+.5,0,1)
a,b=START['twirl'][0],START['window_out'][0]; ext=1-fade(a,.05)+fade(b,.05); Rin=np.stack([lp(R[:,k],760,2) for k in(0,1)],1)*1.5+np.stack([lp(R[:,k],2600,1) for k in(0,1)],1)*.10
dry+=R*ext[:,None]*.95+Rin*(1-ext)[:,None]*.55; t=np.arange(N)/SR; hum=.0032*np.sin(2*np.pi*100*t)+.0016*np.sin(2*np.pi*200*t+.4)+.0010*np.sin(2*np.pi*50*t); dry+=(hum*(1-ext))[:,None]+np.stack([lp(rng.normal(size=N),320)*.010 for _ in range(2)],1)*(1-ext)[:,None]
for q in(1.3,34.6): x=lp(noise(2.6),240,3)*swell(2.6,.45); put(dry,x,q,.42,-.3)          # a car passing on the wet street
# ---------------------------------------------------------------- objects
def clink(f0=2350.,d=.34,g=1.,seed=0): 
    r=np.random.default_rng(seed); n=int(.9*SR); t=np.arange(n)/SR; x=sum(a*np.sin(2*np.pi*f0*m*t+r.uniform(0,6))*np.exp(-t/(d/(1+.55*k))) for k,(m,a) in enumerate(((1,1.),(1.51,.62),(2.27,.48),(2.94,.30),(4.1,.22),(5.3,.12)))); x[:60]*=np.linspace(0,1,60); return g*x*.12
def squish(d=.16,f=700.,sw=1.6): n=int(d*SR); x=rng.normal(size=n); u=np.linspace(0,1,n); y=np.zeros(n); z1=z2=0.; fc=f*(1+(sw-1)*u); w=2*np.pi*fc/SR; r_=.955; c=2*r_*np.cos(w)
    
def reson(x,fc,q):
    # time-varying two-pole resonator
    n=len(x); y=np.zeros(n); fc=np.broadcast_to(fc,(n,)); r_=np.exp(-np.pi*fc/q/SR); c=2*r_*np.cos(2*np.pi*fc/SR); a=b=0.; g=1-r_
    for i in range(n): v=g[i]*x[i]+c[i]*a-r_[i]**2*b; b=a; a=v; y[i]=v
    return y
def wetburst(d,f0,f1,q=4.,g=1.):
    n=int(d*SR); u=np.linspace(0,1,n); x=rng.normal(size=n)*(rng.random(n)<.5+.5*np.sin(u*np.pi)); return g*reson(x,f0*(f1/f0)**u,q)*np.sin(np.pi*u**.6)**1.5
def drip(f=750.): n=int(.10*SR); t=np.arange(n)/SR; return np.sin(2*np.pi*(f*t+f*5*t*t))*np.exp(-t/.018)*np.minimum(t/.002,1)*.25
T=ft(.72); put(wet,clink(2180,.30,1,1),T,.55,.05); put(wet,clink(2620,.22,1,2),T+.055,.22,.05); put(dry,lp(noise(.05),900)*env(int(.05*SR),.002,.012),T,.5,0)
for k in range(5):  # the twirl: steel whispering on the plate, strands dragging round
    c=ft(.98+k*.655); d=.62; x=hp(noise(d),2600)*swell(d,.5); x=bp(x,3000,8200)*.8; put(wet,x*(1+.4*np.sin(np.arange(len(x))/SR*2*np.pi*23)),c,.030+.006*k,.25*np.sin(k)); put(wet,clink(3300+170*k,.10,1,10+k),c+.31,.045,.1)
    for j in range(5): put(dry,wetburst(rng.uniform(.05,.13),rng.uniform(420,900),rng.uniform(700,1500)),c+rng.uniform(0,.6),rng.uniform(.10,.24),rng.uniform(-.3,.3))
for k in range(26):  # the lift: strands letting go of the sauce
    c=ft(4.6+2.0*rng.random()**1.25); put(dry,wetburst(rng.uniform(.03,.11),rng.uniform(500,1200),rng.uniform(900,2300),5.),c,rng.uniform(.06,.22),rng.uniform(-.35,.35))
for T_,f in((5.95,690),(6.45,820),(6.98,760),(8.1,880)): put(wet,drip(f),ft(T_),.42,rng.uniform(-.2,.2))
def breath_(d,lo,hi,g,p=.6): return bp(noise(d),lo,hi)*swell(d,p)*g
put(dry,breath_(1.05,700,3400,.05,.62),ft(7.42),1.,-.05); put(dry,breath_(.9,350,1500,.04,.25),ft(8.62),1.,-.05); put(dry,breath_(.35,600,2600,.06,.7),ft(10.08),1.,0)
T=ft(11.03); put(dry,wetburst(.09,380,250,3.,1.)+0,T,.9,0); put(dry,lp(noise(.06),500)*env(int(.06*SR),.004,.02),T,.5,0)
n=int(.62*SR); u=np.linspace(0,1,n); x=(bp(rng.normal(size=n),4200,9800)*.5+.06*np.sin(2*np.pi*(3900*u*.62+900*u*u*.62))+.04*np.sin(2*np.pi*(6150*u*.62+1200*u*u*.62)))*np.sin(np.pi*u**.7)**2; put(wet,x,ft(11.10),.085,-.15); put(wet,clink(4100,.20,1,31),ft(11.70),.05,-.2)
# the slurp: air and sauce through pursed lips, climbing, ending in a whip
T1,T2=12.42,13.42; d=T2-T1; n=int(d*SR); u=np.linspace(0,1,n); flut=.55+.45*np.sin(2*np.pi*np.cumsum(26+38*u**2+6*np.sin(u*31))/SR); src=rng.normal(size=n); f1=620*(2350/620)**(u**1.35)*(1+.05*np.sin(u*43)); x=1.0*reson(src*flut,f1,7.)+.42*reson(src*np.roll(flut,300),f1*2.15,8.)+.10*hp(src,4200)*flut; x*=np.minimum(u/.07,1)*(.55+.55*u)*np.minimum((1-u)/.012,1); put(dry,x,ft(T1),1.25,0.)
n=int(.11*SR); t=np.arange(n)/SR; put(dry,np.sin(2*np.pi*(900*t+13000*t*t))*np.exp(-t/.020)*np.minimum(t/.0015,1),ft(T2)-.012,.40,.08); put(dry,lp(noise(.03),1800)*env(int(.03*SR),.0006,.006),ft(T2)+.012,1.1,0)
put(dry,lp(noise(.05),700)*env(int(.05*SR),.001,.011),ft(13.575),.9,.12); put(dry,wetburst(.05,900,500,3.),ft(13.575),.45,.12)
import choreo as ch
k=0
while True:  # chewing: closed mouth, so mostly low and soft
    T=ch.CHEW0+(k+.60)/1.45
    if T>ch.CHEW1: break
    c=ft(T); g=1-.45*(T-ch.CHEW0)/5.; put(dry,lp(wetburst(rng.uniform(.10,.15),rng.uniform(330,460),rng.uniform(560,820),3.),1500),c,.60*g,rng.uniform(-.1,.1)); put(dry,lp(wetburst(.06,520,900,4.),1900),c+.17,.27*g,0); put(dry,lp(noise(.05),260)*env(int(.05*SR),.006,.02),c+.01,.36*g,0); k+=1
def hum(d,f0,f1,g=1.):
    # closed-mouth "mmm": glottal pulses through nasal resonances
    n=int(d*SR); u=np.linspace(0,1,n); f=f0+(f1-f0)*(3*u*u-2*u**3)+3.5*np.sin(np.pi*u)+.8*np.sin(2*np.pi*4.7*u*d)*u; ph=np.cumsum(f*(1+.006*lp(rng.normal(size=n),18)*20))/SR; p=ph%1.; g_=np.where(p<.6,np.sin(np.pi*p/.6)**2,0.); g_=np.diff(g_,prepend=g_[0]); y=1.*reson(g_,248.,5.)+.30*reson(g_,960.,8.)+.16*reson(g_,2150.,9.)+.0016*lp(rng.normal(size=n),1800); y*=np.minimum(u*d/.07,1)*np.minimum((1-u)*d/.16,1)*(.8+.2*np.sin(np.pi*u)); return g*y/np.abs(y).max()
put(dry,hum(.95,128,104),ft(16.15),.105,0); put(dry,hum(.36,122,132),ft(17.35),.080,0); put(dry,hum(.62,134,98),ft(17.78),.090,0)
put(dry,breath_(.85,500,2400,.040,.3),ft(18.75),1.,0); put(dry,lp(wetburst(.07,480,240,4.),900),ft(19.58),1.0,0); put(dry,lp(wetburst(.06,300,520,4.),900),ft(19.69),.7,0)
put(dry,breath_(.45,500,2200,.045,.25),ft(24.25),1.,0)                                          # caught
put(dry,bp(noise(.55),900,5200)*swell(.55,.4),ft(24.72),.034,0); put(dry,bp(noise(.4),900,4600)*swell(.4,.4),ft(25.85),.024,0)  # knit on the shrug
put(dry,breath_(.42,450,1900,.055,.2),ft(25.32),1.,0); put(wet,clink(2350,.24,1,44),START['window_out'][0]+.95,.05,0)
# ---------------------------------------------------------------- music: waltz in D minor, bar = 1.1042 s
BAR=106/24./4; B0=START['twirl'][0]; Q_=BAR/3; bar=lambda b,q=0.: B0+BAR*b+Q_*q
nf=lambda m: 440*2**((m-69)/12)
def pluck(m,d,bright=.5,damp=.996,body=(),seed=None):
    f=nf(m); L=SR/f; n=int(d*SR); r=np.random.default_rng(seed if seed is not None else int(m*7)); li=int(L); fr=L-li-.5; exc=r.uniform(-1,1,li+2); exc=lp(exc,min(1200+9000*bright,20000),1); exc-=exc.mean(); pick=int(li*.17)+1; exc=exc-np.roll(exc,pick)*.7; x=np.zeros(n); x[:len(exc)]=exc; a=np.zeros(li+3); a[0]=1; s=.5-.32*bright; g=damp**(1); a[li]-=g*(1-s)*(1-max(fr,0)); a[li+1]-=g*((1-s)*max(fr,0)+s*(1-max(fr,0))); a[li+2]-=g*s*max(fr,0); y=lfilter([1.],a,x)
    y*=np.minimum(np.arange(n)/40.,1)*np.minimum((n-np.arange(n))/(.05*SR),1); 
    for fb,q,gb in body: y=y+gb*bp(y,fb/1.25,fb*1.25,1)
    return y/np.abs(y).max()
def bass(m,d=1.3): return lp(pluck(m,d,.10,.9840,((95,2,.8),(190,2,.5))),1500,1)
def guit(m,d=.75): return pluck(m,d,.32,.9868,((210,2,.6),(420,2,.35)))
def mand(m,d=.5): return pluck(m,d,.75,.990,((520,2,.4),(1100,2,.3)))*1.
def reed(m,d,vib=5.1):
    # small accordion: two detuned reeds
    n=int(d*SR); t=np.arange(n)/SR; y=0
    for c in(-6.,7.): f=nf(m)*2**(c/1200); ph=2*np.pi*f*t+.06*np.sin(2*np.pi*vib*t); y=y+sum(a*np.sin(k*ph+k*.7) for k,a in((1,1.),(2,.72),(3,.52),(4,.30),(5,.26),(6,.12),(7,.10),(9,.05)))
    e=np.minimum(t/.13,1)*np.minimum((d-t)/.22,1); return lp(y*e*(.85+.15*np.sin(np.pi*t/d)),3600,1)*.12
CH=dict(Dm=(38,(57,62,65)),Gm=(43,(58,62,67)),A7=(45,(57,61,67)),Bb=(34,(58,62,65)),Gm6=(43,(58,64,67)),D=(38,(57,62,66)),Bm=(35,(59,62,66)),Em=(40,(59,64,67)),D9=(38,(57,64,66)),F=(41,(57,60,65)))
def waltz(b,c,g=1.,soft=0): 
    r,tri=CH[c]; put(music,bass(r),bar(b),.42*g,-.12)
    for q in(1,2):
        for j,m in enumerate(tri): put(music,guit(m),bar(b,q)+.011*j,(.135-.02*j)*g*(1-.25*(q==2)),.28)
def mel(notes,g=1.,f=mand,pan=-.22):
    for b,q,m,d in notes: put(music,f(m,d),bar(b,q)+rng.uniform(-.006,.006),.16*g,pan)
for b,c in((-3.62,'Dm'),(-2.62,'Gm'),(-1.62,'A7'),(-.62,'Dm')): pass
for b,c in((0,'Dm'),(1,'Gm'),(2,'A7'),(3,'Dm')): waltz(b,c,.85)
mel([(0,0,74,.5),(0,2,77,.4),(1,0,79,.5),(1,1,77,.4),(1,2,74,.4),(2,0,76,.5),(2,2,73,.4),(3,0,74,.8),(3,2,69,.4)])
for b,c in((4,'Bb'),(5,'Gm6'),(6,'A7')): waltz(b,c,.95)
mel([(4,0,70,.4),(4,1,74,.4),(4,2,77,.4),(5,0,79,.4),(5,1,82,.4),(5,2,85,.4),(6,0,86,.4),(6,1,85,.4),(6,2,88,.9)],1.05)
for k in range(17): put(music,mand(81 if k%2 else 85,.30),bar(7)+k*Q_/2.6,.052*(1+.05*k),-.2+.02*k)       # tremolo on the dominant: waiting
put(music,bass(45,1.8),bar(7),.42,-.1); put(music,bass(33,1.6),bar(8,1),.34,-.1)
for m,g in((50,.10),(57,.09),(62,.09),(66,.10),(69,.07)): put(music,reed(m,4.9*BAR),bar(14.55),g*.85,-.1)      # bliss: D major opens up
for b,c in((14.6,'D'),(15.6,'Bm'),(16.6,'Em'),(17.6,'A7')): waltz(b,c,.72)
mel([(14.6,0,78,.8),(14.6,2,81,.5),(15.6,0,83,.8),(15.6,2,81,.5),(16.6,0,79,.7),(16.6,1,78,.4),(16.6,2,76,.5),(17.6,0,73,.7),(17.6,2,76,.5)],.95)
put(music,guit(62,1.4),bar(18.65),.12,.2); put(music,guit(66,1.4),bar(18.65)+.03,.10,.2)
dt=START['dot'][0]; put(music,bass(38,1.6),dt+.02,.55,0); put(music,pluck(74,.8,.55,.992),dt+.05,.13,.1); put(music,pluck(68,1.0,.55,.992),dt+.52,.12,.1)
s0=ft(25.05)
def at(q): return (s0+q*Q_-B0)/BAR
for k,c in enumerate(('D','A7','D')): waltz(at(3*k),c,.8)
mel([(at(0),0,78,.3),(at(0),1,81,.3),(at(0),1.5,83,.25),(at(0),2,81,.35),(at(3),0,79,.3),(at(3),1,76,.3),(at(3),2,73,.35),(at(6),0,74,.8)],1.)
m0=music.copy(); music[:]=0
wo=at(9)
for k,c in enumerate(('Bb','Gm','A7','D9')): waltz(wo+k,c,1.)
mel([(wo,0,77,.6),(wo,2,74,.4),(wo+1,0,79,.6),(wo+1,2,77,.4),(wo+2,0,76,.6),(wo+2,2,73,.4),(wo+3,0,74,1.2),(wo+3,1.5,78,1.0),(wo+3,3,81,1.6)],1.)
for m,g in((50,.08),(57,.07),(62,.07),(66,.06)): put(music,reed(m,2.0*BAR),bar(wo+3),g,-.1)
m1=np.stack([lp(music[:,k],620,2)*1.25+lp(music[:,k],2200,1)*.13 for k in(0,1)],1)
# the street hears the first bars through the glass
music[:]=0
for b,c in((-3.45,'Dm'),(-2.45,'Bb'),(-1.45,'A7')): waltz(b,c,.9)
m2=np.stack([lp(music[:,k],560,2)*1.2 for k in(0,1)],1)*np.clip((START['twirl'][0]-np.arange(N)/SR)/.04,0,1)[:,None]
# ---------------------------------------------------------------- space and mix
def ir(d,br,seed): r=np.random.default_rng(seed); n=int(d*SR); t=np.arange(n)/SR; x=np.stack([lp(r.normal(size=n),br,1) for _ in range(2)],1)*np.exp(-t/(d/6.2))[:,None]; x[:int(.004*SR)]*=.0; return x/np.sqrt((x**2).sum(0))
def rev(x,d,br,g,seed): h=ir(d,br,seed); return np.stack([fftconvolve(x[:,k],h[:,k])[:N] for k in(0,1)],1)*g
mix=dry+wet+rev(dry,.7,3800,.16,1)+rev(wet,1.1,5200,.34,2)+1.30*(m0+rev(m0,1.6,4200,.30,3))+1.25*m1+1.15*m2+rev(m1+m2,1.0,900,.25,4)
e=np.ones(N); e*=np.minimum(np.arange(N)/(.5*SR),1)*np.clip((N/SR-np.arange(N)/SR)/1.9,0,1)**1.3; mix*=e[:,None]; mix=hp(mix.T,28).T if False else np.stack([hp(mix[:,k],28) for k in(0,1)],1); mix/=np.abs(mix).max(); ev=np.abs(mix).max(1); ev=sosfiltfilt(butter(1,9.,'low',fs=SR,output='sos'),ev); ev=np.maximum(ev,1e-5); gr=np.minimum((ev/.15)**-.34,1.); mix*=gr[:,None]; mix*=.95/np.abs(mix).max(); mix=np.tanh(mix*1.7)/np.tanh(1.7*.95)*.80
sf.write('work/audio.wav',mix.astype(np.float32),SR,subtype='PCM_24'); print('audio %.2f s, peak %.2f, finite %s'%(len(mix)/SR,np.abs(mix).max(),np.isfinite(mix).all()))
for s in sh.SHOTS: a=int(START[s['name']][0]*SR); q=mix[a:a+int(s['n']/24*SR)]; print('%-10s rms %.1f dB'%(s['name'],20*np.log10(np.sqrt((q**2).mean())+1e-9)))
