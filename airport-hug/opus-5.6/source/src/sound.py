"""All sound for the film, synthesised here: hall, voices, objects, bodies, music. -> work/sound.wav (48 kHz stereo) + work/stems/*.wav"""
import sys,time,math,os; sys.path.insert(0,'src/lib')
import numpy as np, soundfile as sf, edl, shots as SH, perf as PF
from scipy.signal import fftconvolve,butter,sosfilt,sosfiltfilt,lfilter
SR=48000; T,DUR=edl.table(); N=int(DUR*SR)+SR; rg=np.random.default_rng(7); t00=time.time()
def bp(x,lo,hi,o=2): 
    if lo and hi: s=butter(o,[lo,hi],'band',fs=SR,output='sos')
    elif lo: s=butter(o,lo,'high',fs=SR,output='sos')
    else: s=butter(o,hi,'low',fs=SR,output='sos')
    return sosfilt(s,x,axis=0)
def env(n,a,d,p=1.0): t=np.arange(n)/SR; return np.minimum(t/max(a,1e-4),1)*np.exp(-np.maximum(t-a,0)/d)**p
def white(n): return rg.standard_normal(n).astype(np.float32)
def pan(x,p): a=(p+1)*math.pi/4; return np.stack([x*math.cos(a),x*math.sin(a)],1)
class Bus:
    def __init__(s): s.x=np.zeros((N,2),np.float32)
    def add(s,y,t,g=1.0,p=0.0):
        if t is None: return
        y=np.asarray(y); y=pan(y,p) if y.ndim==1 else y; i=int(t*SR); 
        if i<0: y=y[-i:]; i=0
        n=min(len(y),N-i)
        if n>0: s.x[i:i+n]+=g*y[:n]
def ir(sec,lo,hi,pre=0.012,seed=1,width=1.0,er=8):
    """hall response: a few early reflections, then a dense tail that darkens"""
    r=np.random.default_rng(seed); n=int(sec*SR); t=np.arange(n)/SR; o=np.zeros((n,2))
    for (a,b),k in (((lo,500),1.0),((500,1800),0.80),((1800,hi),0.48)):
        q=r.standard_normal((n,2)); q=sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),q,axis=0); o+=q*np.exp(-6.9*t/(sec*k))[:,None]
    m=o.mean(1,keepdims=True); o=m+(o-m)*width; o*=np.minimum(t/0.02,1)[:,None]; o=np.vstack([np.zeros((int(pre*SR),2)),o])
    for _ in range(er): i=int(r.uniform(.006,.075)*SR); o[i]+=r.uniform(-1,1,2)*7*math.exp(-i/SR*18)
    return (o/np.sqrt((o**2).sum(0).max())).astype(np.float32)
HALL=ir(2.6,90,6500,seed=3); BIG=ir(4.2,70,5200,0.03,seed=5); ROOM=ir(1.1,120,8000,.006,seed=9)
def verb(x,h,wet,dry=1.0): y=np.stack([fftconvolve(x[:,c],h[:,c])[:len(x)] for c in (0,1)],1); return x*dry+y*wet
FT=edl.film_time
# ------------------------------------------------------------------ voices for the murmur and the announcer
VOW=[(730,1090,2440),(530,1840,2480),(390,1990,2550),(570,840,2410),(440,1020,2240),(300,870,2240),(640,1190,2390),(490,1350,1690)]
def voice(sec,f0,seed,rate=4.4,breath=.10):
    """speech-like mumble: glottal pulses through moving formants, no words"""
    r=np.random.default_rng(seed); n=int(sec*SR); t=np.arange(n)/SR; k=int(sec*rate)+3; tt=np.arange(k)/rate; it=lambda v:np.interp(t,tt,v)
    f=f0*(1+.12*it(np.convolve(r.standard_normal(k+2),[.3,.4,.3],'valid')))*(1-.05*np.mod(t,2.3)/2.3); ph=np.cumsum(f)/SR; g=np.mod(ph,1); src=np.where(g<.6,np.sin(np.pi*g/.6)**2,0)-.3; src=np.diff(src,prepend=0)*6+breath*r.standard_normal(n); amp=np.clip(it(np.abs(r.standard_normal(k))*.8+.15)*(it((r.random(k)>.18).astype(float))),0,1.4); ps=it((np.sin(np.arange(k)*.55+r.random()*6)>-.45).astype(float)); vi=r.integers(0,len(VOW),k); o=np.zeros(n); B=960
    F=np.stack([it(np.array([VOW[q][j] for q in vi],float)) for j in range(3)],1); sc=1.0 if f0<150 else 1.16
    for j,(bw,gn) in enumerate(((90,1.0),(110,.55),(170,.28))):
        zi=np.zeros(2); y=np.zeros(n)
        for b in range(0,n,B): fr=F[min(b+B//2,n-1),j]*sc; R=math.exp(-math.pi*bw/SR); a=[1,-2*R*math.cos(2*math.pi*fr/SR),R*R]; y[b:b+B],zi=lfilter([1-R],a,src[b:b+B],zi=zi)
        o+=y*gn
    return (o*amp*ps/ (np.abs(o).max()+1e-9)).astype(np.float32)
# ------------------------------------------------------------------ objects
def step(kind='heel',v=1.0,seed=0):
    r=np.random.default_rng(seed); n=int(.35*SR); t=np.arange(n)/SR; y=np.zeros(n)
    if kind=='heel': M=((182,.030,.9),(410,.016,.55),(1150*r.uniform(.94,1.06),.008,.42),(2350*r.uniform(.92,1.08),.005,.30),(3900,.003,.14))
    elif kind=='run': M=((120,.040,1.2),(265,.022,.8),(900*r.uniform(.94,1.06),.009,.40),(2100*r.uniform(.92,1.08),.005,.24))
    else: M=((95,.045,1.0),(210,.022,.5),(640,.010,.16))
    for f,d,a in M: y+=a*np.sin(2*np.pi*f*t*(1-.02*t))*np.exp(-t/d)
    y+=bp(r.standard_normal(n),700,6500)*np.exp(-t/.006)*.45; tap=int(r.uniform(.055,.085)*SR); q=bp(r.standard_normal(n),900,5200)*np.exp(-t/.010)*.16; y[tap:]+=q[:n-tap]; return y*v
def cloth(sec,dens=1.0,seed=0,lo=500,hi=5200):
    """rubbing wool: noise whose level is stirred by small random motions"""
    r=np.random.default_rng(seed); n=int(sec*SR); k=max(4,int(sec*26)); e=np.interp(np.arange(n)/SR,np.arange(k)/26,np.abs(np.convolve(r.standard_normal(k+4),np.ones(5)/5,'valid'))**1.5); return bp(r.standard_normal(n),lo,hi,1)*e*dens*2
def paper(sec,rate,seed=0,lo=1500):
    r=np.random.default_rng(seed); n=int(sec*SR); y=np.zeros(n)
    for _ in range(int(rate*sec)):
        i=r.integers(0,max(1,n-2500)); m=int(r.uniform(60,1500)); y[i:i+m]+=bp(r.standard_normal(m),lo*r.uniform(.7,1.6),min(11000,lo*r.uniform(3,6)),1)*np.exp(-np.arange(m)/(m*.22))*r.uniform(.15,1)**2
    return y
def breath(sec,inn=True,seed=0,f=(520,1500,2600),v=1.0):
    r=np.random.default_rng(seed); n=int(sec*SR); t=np.arange(n)/n; e=np.sin(np.pi*t**(.7 if inn else .45))**1.6; x=r.standard_normal(n); y=sum(bp(x,q*.72,q*1.38,1)*g for q,g in zip(f,(1,.7,.45))); return y*e*v*(.55+.45*np.convolve(r.standard_normal(n//400+3),np.ones(3)/3,'same').repeat(400)[:n]*.4)
def sob(seed=0,f0=290,v=1.0):
    """caught breaths on the way in, then a small voiced let-go"""
    r=np.random.default_rng(seed); o=np.zeros(int(1.25*SR)); 
    for k,(a,d) in enumerate(((0,.11),(.15,.10),(.29,.13))): y=breath(d,True,seed+k,(900,2100,3300),.9); o[int(a*SR):int(a*SR)+len(y)]+=y
    n=int(.55*SR); t=np.arange(n)/SR; f=f0*(1+.10*np.exp(-t/.10)-.22*t/.55+.012*np.sin(2*np.pi*6.5*t)); p=np.cumsum(f)/SR; s=np.where(np.mod(p,1)<.5,np.sin(2*np.pi*np.mod(p,1)),0); s=np.diff(s,prepend=0)*5+r.standard_normal(n)*.16; y=sum(bp(s,q*.85,q*1.18,1)*g for q,g in ((420,1),(1250,.30),(2700,.10)))*np.sin(np.pi*(t/.55)**.6)**1.5; i=int(.52*SR); o[i:i+n]+=y*.55; return bp(o,None,2600,1)*v
amb,fx,body,mus=Bus(),Bus(),Bus(),Bus(); S=edl.start; Ln=edl.length
# ---- ambience: air, distant crowd that thins out, aircraft
t=np.arange(N)/SR; pink=lambda seed:sum(bp(np.random.default_rng(seed+i).standard_normal(N),a,b,1)*g for i,(a,b,g) in enumerate(((40,120,1.0),(120,400,.55),(400,1400,.22),(1400,5000,.07)))); air=np.stack([pink(11),pink(31)],1); lev=np.interp(t,[0,1.5,S('S05'),S('S08'),S('S14'),S('S14')+1.2,S('S16'),DUR-3,DUR],[0,1,1.05,.75,.7,.25,.45,.40,0]); amb.x+=(air*lev[:,None]*.0085).astype(np.float32)
hum=sum(np.sin(2*np.pi*f*t+i)*g for i,(f,g) in enumerate(((100,1),(200,.35),(300,.18)))); amb.x+=(hum*lev*.0011)[:,None].astype(np.float32)
cr=np.zeros((N,2),np.float32); cend=S('S05')
for k in range(16):
    r=np.random.default_rng(100+k); st=r.uniform(-1,cend-9); ln=r.uniform(5,9); v=voice(ln,r.choice([105,118,132,190,205,225])*r.uniform(.94,1.06),200+k,r.uniform(3.8,5)); e=np.minimum(1,np.minimum(np.arange(len(v))/SR/.8,(len(v)-np.arange(len(v)))/SR/1.2)); i=max(0,int(st*SR)); m=min(len(v),N-i); cr[i:i+m]+=pan(v[:m]*e[:m]*r.uniform(.35,1),r.uniform(-.9,.9))
cl=np.interp(t,[0,1.5,S('S02'),S('S02')+1,S('S03'),S('S04'),S('S04')+3,cend,cend+1.5],[0,.55,.75,1.0,.7,.8,.5,.10,0]); amb.x+=(verb(cr,BIG,1.0,.12)*cl[:,None]*.055).astype(np.float32)
for a,b,g,p0,p1 in ((S('S02')+.5,9,.8,-.9,.2),(S('S20')+.5,8,.6,-.6,.8)):
    n=int(b*SR); q=bp(rg.standard_normal(n),45,420,1)*np.sin(np.pi*np.arange(n)/n)**2; amb.add(q*.030*g,a,1,-.4)
# ---- chime and announcement
def ding(f,sec=2.2): n=int(sec*SR); x=np.arange(n)/SR; return sum(np.sin(2*np.pi*f*h*x)*g*np.exp(-x/d) for h,g,d in ((1,1,.75),(2.0,.35,.45),(3.01,.12,.25),(4.2,.05,.12)))*np.minimum(x/.004,1)
pa=np.zeros((N,2),np.float32); b=Bus(); c0=S('S02')+.35
for k,f in enumerate((659.3,523.3,784.0)): b.add(ding(f)*.12,c0+k*.42)
ann=voice(3.4,205,900,4.9,.05); b.add(bp(ann,380,3200)*.75,c0+1.75); amb.x+=verb(b.x,BIG,.9,.18)*.21
c1=S('S05')+.5; b=Bus(); b.add(ding(523.3)*.10,c1); amb.x+=verb(b.x,BIG,1.0,.08)*.12
# ---- split flaps
b=Bus(); r=np.random.default_rng(50); 
import boardanim
for (c,tm) in boardanim.clicks(): n=int(.03*SR); x=np.arange(n)/SR; y=(bp(r.standard_normal(n),1500,7500)*np.exp(-x/.0035)+.7*np.sin(2*np.pi*r.uniform(700,980)*x)*np.exp(-x/.006)); b.add(y*r.uniform(.5,1.0)*.055,S('S03')+tm,1,-.25+.5*c/8)
fx.x+=verb(b.x,HALL,.35)
# ---- doors
b=Bus(); a=S('S06')+.12; n=int(1.75*SR); x=np.arange(n)/SR; sp=np.sin(np.pi*np.clip(x/1.05,0,1))**1.2; w=bp(rg.standard_normal(n),180,900,1)*sp*.09+bp(rg.standard_normal(n),1800,5200,1)*sp*.018+np.sin(2*np.pi*np.cumsum(62+38*sp)/SR)*sp*.05; b.add(w,a); 
for tt,g in ((a-.10,.5),(a+1.06,.8)): m=int(.16*SR); y=np.arange(m)/SR; b.add((np.sin(2*np.pi*135*y)*np.exp(-y/.03)+bp(rg.standard_normal(m),400,3000)*np.exp(-y/.012)*.5)*.10*g,tt)
fx.x+=verb(b.x,HALL,.55); 
# ---- feet, wheels, the case
b=Bus()
def steps(shot,who,g=1.0,extra=0.0):
    G=PF.NS if who=='N' else PF.PS
    for q in 'LR':
        for i,(td,tu,xx,y,yw,run) in enumerate(G[q]):
            ft=FT(shot,td)
            if ft is None or td<-.5: continue
            d=np.interp(y,[0,900],[1.0,.32]); b.add(step('run' if run else ('heel' if who=='N' else 'soft'),1,int(td*100)+ord(q)),ft,g*d*(.34 if run else .17),.12*(1 if q=='L' else -1)+(.15 if who=='N' else -.15))
for sh in ('S06','S07'): steps(sh,'N',.8 if sh=='S06' else 1.0)
for sh in ('S11','S12','S13','S14'): steps(sh,'N',1.0 if sh!='S14' else .7)
for sh in ('S13','S14','S15'): steps(sh,'P',1.1 if sh=='S13' else .6)
def wheels(shot):
    k=SH.nframes(shot); A=np.array([SH.action(shot,i) for i in range(k)]); rt=np.array([PF.at(PF.raw()[1]['root'],max(PF.T0,min(q,PF.T1)))[1] for q in A]); sp=np.abs(np.gradient(rt,A)); n=int(k/24*SR); x=np.arange(n)/SR; s=np.interp(x,np.arange(k)/24,sp)/150; yy=np.interp(x,np.arange(k)/24,rt); j=np.abs(np.diff(np.floor(yy/60.0),prepend=np.floor(yy[0]/60.0)))>0; y=bp(rg.standard_normal(n),240,1500,1)*.6+bp(rg.standard_normal(n),1500,4200,1)*.18; y*=np.clip(s,0,1.3)*(1+.25*np.sin(2*np.pi*np.cumsum(s*9)/SR)); cl_=np.zeros(n)
    for i in np.where(j)[0]:
        for o in (0,int(.035*SR)): m=min(900,n-i-o); 
        if m>0: cl_[i:i+m]+=bp(rg.standard_normal(m),500,3600)*np.exp(-np.arange(m)/150)*1.6
    return (y+cl_)*.05
for sh,g in (('S06',.7),('S07',1.0)): b.add(wheels(sh),S(sh),g,-.1)
cf=FT('S11',PF.CASE['drop']+.46)
if cf:
    n=int(.9*SR); x=np.arange(n)/SR; y=sum(a_*np.sin(2*np.pi*f*x)*np.exp(-x/d) for f,d,a_ in ((74,.09,1.3),(148,.06,.9),(310,.035,.55),(690,.02,.35),(1420,.012,.22)))+bp(rg.standard_normal(n),600,5000)*np.exp(-x/.018)*.8
    for dt,g in ((.12,.35),(.17,.22),(.235,.12)): i=int(dt*SR); y[i:]+=y[:n-i]*g*.8
    b.add(y*.30,cf,1,-.2)
    for k in range(7): m=int(.05*SR); z=np.arange(m)/SR; b.add(np.sin(2*np.pi*rg.uniform(1800,3300)*z)*np.exp(-z/.008)*.035,cf+.02+k*.028+rg.uniform(0,.02),1,-.2)
fx.x+=verb(b.x,HALL,.50)
# ---- bodies: the impact, wool, breath, paper
b=Bus(); hit=FT('S14',PF.TC+.02); HIT=hit
n=int(.8*SR); x=np.arange(n)/SR; th=(np.sin(2*np.pi*np.cumsum(70*np.exp(-x/.12)+44)/SR)*np.exp(-x/.13)*1.0+bp(rg.standard_normal(n),60,420,1)*np.exp(-x/.075)*1.4+bp(rg.standard_normal(n),500,3000,1)*np.exp(-x/.05)*.30); b.add(th*.42,hit); b.add(cloth(1.5,.55,3)*env(int(1.5*SR),.02,.45),hit-.03,.55); b.add(breath(.75,False,4,(480,1150,2500),.55),hit+.06,.55,.15); b.add(breath(.6,False,5,(380,900,2200),.5),hit+.18,.45,-.2)
b.add(cloth(1.6,.45,6)*env(int(1.6*SR),.3,.7),FT('S14',9.72),.5)
b.add(cloth(3.4,.40,7),S('S15'),.45); b.add(cloth(1.3,.8,8)*env(int(1.3*SR),.35,.5),FT('S15',10.85),.55,.1)
b.add(cloth(3.4,.32,9),S('S17'),.40); b.add(paper(1.9,34,10)*env(int(1.9*SR),.4,.8),S('S17')+.5,.16,-.1); b.add(paper(3.0,7,12),S('S17'),.10,-.1)
b.add(cloth(4.4,.28,13),S('S16'),.35); b.add(cloth(4.4,.26,14),S('S18'),.35)
for sh in ('S16','S17','S18'):
    for q in (10.95,13.9):
        f_=FT(sh,q-.10)
        if f_ and not (sh=='S17' and q<11): b.add(sob(int(q*10),300 if q<12 else 280,1.0),f_,.115,.12)
b.add(sob(77,255,.8),S('S16')+2.35,.075,.1); b.add(breath(1.1,False,21,(430,1000,2400),.5),S('S16')+3.5,.16,.1); b.add(breath(1.0,True,22,(560,1300,2700),.4),S('S18')+.7,.12,-.15); b.add(breath(1.5,False,23,(330,820,2300),.5),S('S18')+1.9,.15,-.15); b.add(breath(.55,True,24,(900,2000,3200),.5),S('S09')+1.15,.16,.0); b.add(breath(.4,True,25,(950,2100,3300),.6),S('S09')+2.5,.13); b.add(breath(.5,True,26,(700,1700,2900),.45),S('S10')+.6,.12)
# paper on the floor
pf=FT('S19',PF.TC*0+14.45+1.72); b.add(paper(1.5,16,30)*env(int(1.5*SR),.5,.6),(pf or S('S19')+1.6)-1.35,.10); b.add(paper(.35,60,31,1100)*env(int(.35*SR),.004,.07),pf,.45); 
b.add(paper(5.2,5,33),S('S01')+.4,.13,.05); b.add(paper(.9,26,34)*env(int(.9*SR),.2,.3),S('S01')+1.4,.13,.05); b.add(cloth(4.0,.2,35),S('S01')+.5,.20); b.add(paper(1.3,12,36),S('S05')+1.0,.05)
# hearts, only just there, after the impact
for k in range(5):
    for d,g in ((0,1),(.26,.7)): m=int(.25*SR); z=np.arange(m)/SR; b.add(np.sin(2*np.pi*np.cumsum(38+26*np.exp(-z/.03))/SR)*np.exp(-z/.07)*np.minimum(z/.004,1),hit+.95+k*.98+d,.15*g*(1-.12*k))
body.x+=verb(b.x,ROOM,.22)
# ------------------------------------------------------------------ music
def midi(n): return 440*2**((n-69)/12)
_pc={}
def piano(n,v=.6,sec=5.0):
    """felt piano: stretched partials, two slightly detuned strings, soft hammer"""
    key=(n,round(v,2),round(sec,1))
    if key in _pc: return _pc[key]
    f=midi(n); m=int(sec*SR); x=np.arange(m)/SR; B=3.2e-4*2**((n-60)/14); y=np.zeros((m,2)); r=np.random.default_rng(n); 
    for k in range(1,26):
        fk=f*k*math.sqrt(1+B*k*k)
        if fk>9000: break
        a=(1/k**1.05)*math.exp(-(fk/ (900+3400*v))**1.0)*abs(math.sin(math.pi*k*.118))*3.0; d=4.8*(220/f)**.45/(1+.16*k+(fk/2600)**1.2); e=(.72*np.exp(-x/(d*.32))+.28*np.exp(-x/d)); 
        for dt,pn in ((-.00022,-.35),(.00025,.35)): y+=pan(a*np.sin(2*np.pi*fk*(1+dt)*x+r.random()*.6)*e,pn+(n-64)/60)
    y*=np.minimum(x/.0035,1)[:,None]; h=int(.09*SR); y[:h]+=(bp(r.standard_normal(h),90,900,1)*np.exp(-x[:h]/.014)*.22*(.4+v))[:,None]; y*=np.minimum((m-np.arange(m))/(.25*SR),1)[:,None]; _pc[key]=(y*v*.24).astype(np.float32); return _pc[key]
_sc={}
def strings(n,sec,v=.5,att=.9,rel=1.4,br=1.0,seed=0):
    """small section: seven detuned players, own vibrato, bow noise, bright only when loud"""
    f=midi(n); m=int((sec+rel)*SR); x=np.arange(m)/SR; o=np.zeros((m,2)); r=np.random.default_rng(seed*131+n); e=np.minimum(x/att,1)**1.4*np.where(x>sec,np.clip(1-(x-sec)/rel,0,1)**1.6,1); K=min(16,int(6500/f))
    for p in range(7):
        vb=.0028*np.minimum(x/1.2,1)*np.sin(2*np.pi*r.uniform(4.9,5.8)*x+r.random()*6)+.0012*np.interp(x,np.arange(int(sec+rel)+3),r.standard_normal(int(sec+rel)+3)); ph=np.cumsum(f*(1+r.normal(0,.0016)+vb))/SR*2*np.pi+r.random()*6; y=np.zeros(m)
        for k in range(1,K+1): fk=f*k; y+=np.sin(ph*k)/k*math.exp(-(fk/(1700*br+300))**1.1)*(1+.5*math.exp(-((fk-480)/160)**2))
        o+=pan(y,r.uniform(-.7,.7)+(64-n)/70)
    o+=(bp(r.standard_normal(m),1500,5200,1)*.018)[:,None]; return (o*e[:,None]*v*.050).astype(np.float32)
P=Bus(); Q=Bus()
def pn(n,t,v=.5,sec=5.0): P.add(piano(n,v,sec),t+rg.uniform(-.008,.012))
def st(ns,t,sec,v=.5,**k):
    for i,n in enumerate(ns): Q.add(strings(n,sec,v,seed=i+int(t*7),**k),t)
def chord(ns,t,v=.35,roll=.045,sec=6.0):
    for i,n in enumerate(ns): pn(n,t+i*roll,v*(1-.03*i),sec)
bt=.92      # one beat
# "Wel-come home" = E D _  : the last note keeps missing the home note C until the embrace
a=S('S01')-.55
for n,b_,v in ((76,0,.42),(74,1,.36),(67,2,.40)): pn(n,a+b_*bt,v,6)
chord((45,52,60),a+2*bt+.02,.26); 
a=a+5.0*bt
for n,b_,v in ((76,0,.40),(74,1,.36),(69,2,.42)): pn(n,a+b_*bt,v,6)
chord((41,48,57),a+2*bt+.02,.28); st((57,64),a+1.5*bt,4.6,.22,att=2.0,rel=2.2,br=.5)
a=a+5.2*bt
for n,b_,v in ((79,0,.40),(76,1,.36),(74,2,.42),(71,3.4,.30)): pn(n,a+b_*bt,v,6)
chord((43,50,59),a+2*bt+.02,.28); 
a=S('S04')+.25
for n,b_,v in ((76,0,.42),(74,1,.36),(67,2,.40),(76,4,.36),(74,5,.34),(72+0,6,.0),(69,6,.38)): 
    if v: pn(n,a+b_*bt,v,6)
chord((45,52,60),a+2*bt+.02,.25); chord((41,48,57),a+6*bt+.02,.25); st((57,60,64),a+2*bt,6.0,.24,att=2.4,rel=3,br=.5); st((45,),a+2*bt,6.0,.20,att=2.0,rel=3,br=.5)
a=S('S05')+.2
pn(76,a+.3,.30,7); pn(74,a+.3+1.35*bt,.24,7); chord((40,47,55),a+.3+2.6*bt,.18,.06,7)
# doors: one thin high line; recognition: almost nothing
st((88,),S('S06')+.4,6.2,.085,att=2.6,rel=2.6,br=.6); st((76,),S('S07')+.6,3.6,.08,att=2.0,rel=2.0,br=.5)
a=S('S08')+.35; pn(76,a,.34,7); pn(74,a+1.25,.30,7); st((53,60,64),a+1.2,3.4,.22,att=1.8,rel=1.6,br=.6)
a=S('S09')
prog=[((41,48,57,60,64),0.0,3.0),((43,50,59,62,67),2.9,2.9),((45,52,60,64,69),5.6,2.9),((41,53,57,60,65),8.2,2.0),((43,55,59,62,65,71),9.9,3.0)]
for ns,o_,l in prog: st(ns,a+o_,l,.20+.030*o_,att=.9 if o_<8 else .5,rel=.8,br=.65+.06*o_)
for i,(n,o_,v) in enumerate(((76,.3,.40),(74,1.2,.38),(72+7,2.9,.42),(76,3.8,.40),(74,4.7,.38),(81,5.6,.46),(79,6.4,.44),(76,7.2,.44),(77,8.2,.50),(76,8.75,.48),(74,9.3,.50))): pn(n,a+o_,v,4)
# the run: rising broken chords, faster, louder
rs=S('S11')+.55; re=HIT-.10; k=0; tt=rs; arp=[53,57,60,65,69,72,77,81,55,59,62,67,71,74,79,83]
while tt<re-.05: u=(tt-rs)/(re-rs); pn(arp[k%16]+(0 if k<16 else 0),tt,.30+.34*u,2.2); tt+=.235-.095*u; k+=1
st((67,71,74,77,79,83),S('S12'),max(.4,re-S('S12')-.05),.44,att=1.5,rel=.16,br=1.5); st((31,43),S('S12')-.2,max(.4,re-S('S12')+.15),.46,att=1.2,rel=.16,br=1.0)
# impact: the music stops with their breath, then opens on the home chord
h=HIT+1.05
def theme(h,v=1.0,full=True):
    """C major at last: E D C over warm strings"""
    b_=1.02; mel=[(76,0),(74,1),(72,2),(79,4),(77,5),(76,6),(74,7),(76,8),(74,9),(69,10),(72,12),(71,13),(72,14)]; ch=[((48,55,64,67,72),0,4.2),((45,52,60,64,72),4,4.2),((41,53,57,60,65),8,4.2),((43,55,59,62,67),12,1.6),((48,55,60,64,67),14,5.5)]
    for n,o_ in mel: pn(n,h+o_*b_,.50*v,6); Q.add(strings(n+0,1.25*b_ if n!=72 or o_ in(12,) else 2.2*b_,.42*v,att=.35,rel=.9,br=1.25,seed=o_+3),h+o_*b_)
    for ns,o_,l in ch:
        st(ns,h+o_*b_-.12,l*b_,.40*v,att=.8,rel=1.6,br=1.0); st((ns[0]-12,),h+o_*b_-.12,l*b_,.42*v,att=.6,rel=1.6,br=.9)
        for j in range(4 if l>3 else 2): pn(ns[1+j%3],h+(o_+j)*b_+.5*b_,.26*v,4)
        chord((ns[0]-12,ns[0]),h+o_*b_,.36*v,.02,7)
    return h+14*b_
e1=theme(h,1.0); 
# second statement, quieter, thinning to the piano alone
h2=e1+2.0*1.02
left=DUR-1.0-h2; b2=1.10; mel=[(76,0),(74,1),(72,2),(79,4),(76,5),(74,6),(76,8),(74,9.1),(72,10.4)]
for n,o_ in mel: pn(n,h2+o_*b2,.44-.012*o_,8)
for ns,o_,l,v in (((45,52,60,64),0,4,.27),((41,53,57,60),4,4,.24),((43,55,59,62),8,2.2,.20),((36,48,55,64),10.4,4.5,.20)): st(ns,h2+o_*b2-.1,l*b2,v,att=1.2,rel=2.4,br=.75); chord(ns[:3],h2+o_*b2,.26,.05,8)
print('hit at',round(HIT,2),'theme',round(h,2),'second',round(h2,2),'last note',round(h2+10.4*b2,2),'length',round(DUR,2))
mus.x+=verb(P.x,BIG,.42,.9)*1.0+verb(Q.x,BIG,.55,.75)*1.0
# ------------------------------------------------------------------ mix
fade=np.interp(t,[0,.02,DUR-2.2,DUR-.05,DUR+1],[0,1,1,0,0])[:,None]; duck=np.interp(t,[HIT-.12,HIT-.02,HIT+.8,HIT+1.3],[1,.10,.10,1])[:,None]
G=dict(amb=1.9,fx=1.0,body=1.05,mus=.40); stems=dict(amb=amb.x*G['amb'],fx=fx.x*G['fx'],body=body.x*G['body'],mus=mus.x*G['mus']*duck); mix=sum(stems.values())*fade; mix=mix-0; mix=bp(mix,28,None,1)
os.makedirs('work/stems',exist_ok=True); pk=np.abs(mix).max(); 
def lim(x,c=.86,look=.004,rel=.12):
    from scipy.ndimage import maximum_filter1d,gaussian_filter1d
    p=np.abs(x).max(1); g=np.minimum(1,c/np.maximum(maximum_filter1d(p,int(look*SR*2)+1),1e-9)); d=8; gg=g[::d]; o=np.empty_like(gg); y=1.0; a=math.exp(-d/(SR*rel))
    for i,v in enumerate(gg): y=v if v<y else 1-(1-y)*a if False else y+(v-y)*(1-a); o[i]=y
    g2=np.interp(np.arange(len(p)),np.arange(len(o))*d,o); return x*np.minimum(g2,g)[:,None]
out=lim(mix*float(sys.argv[1]) if len(sys.argv)>1 else mix*2.0); sf.write('work/sound.wav',out[:int(DUR*SR)].astype(np.float32),SR,subtype='PCM_24')
for k,v in stems.items(): sf.write(f'work/stems/{k}.wav',(v*fade)[:int(DUR*SR)].astype(np.float32),SR,subtype='FLOAT'); print(k,'rms dB',round(20*np.log10(np.sqrt((v**2).mean())+1e-9),1),'peak',round(float(np.abs(v).max()),3))
print('mix peak before',round(float(pk),3),'after',round(float(np.abs(out).max()),3),'took',round(time.time()-t00,1),'s')
