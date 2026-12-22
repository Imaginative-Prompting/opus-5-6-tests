"""The whole soundtrack: cues pulled from the animation and the physics, plus the score. Writes data/mix.wav (48 kHz stereo)."""
import numpy as np, sys, os, wave
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import edit, synth as s, vacrig as vr
from synth import SR,N,nt
from edit import when,shot,shots
SH={x.name:x for x in shots()}; ST={n:x.start for n,x in SH.items()}; EN={n:x.start+x.n/24 for n,x in SH.items()}; TOT=edit.total(); L=N(TOT+1)
B={k:np.zeros((L,2)) for k in ('amb','fx','vox','mus','motor','muswet','fxwet')}
rg=np.random.default_rng(4)
def add(bus,t,x,g=1.0,pan=0.0,wetg=None):
    if t is None: return
    i=N(t); 
    if i<0: x=x[-i:]; i=0
    n=min(len(x),L-i)
    if n<=0: return
    a=(np.clip(pan,-1,1)+1)*np.pi/4; B[bus][i:i+n,0]+=x[:n]*g*np.cos(a)*1.2; B[bus][i:i+n,1]+=x[:n]*g*np.sin(a)*1.2
    w={'fx':'fxwet','vox':'fxwet','mus':'muswet'}.get(bus)
    if w and wetg!=0: B[w][i:i+n,0]+=x[:n]*g*np.cos(a)*(wetg or .5); B[w][i:i+n,1]+=x[:n]*g*np.sin(a)*(wetg or .5)
def cut(bus,a,b,f=.05):
    """silence a bus between two times (for hard stops)"""
    i,j=N(a),min(N(b),L); k=N(f); B[bus][i:i+k]*=np.linspace(1,0,k)[:,None]; B[bus][i+k:j]=0
def pan_of(sh,t,p):
    """where a point in the room sits across the picture, and how far away it is"""
    u=np.interp(t,sh.times(),np.arange(sh.n)/24); c=dict(lens=35); c.update(sh.cam(u,t,sh)); e,a=np.array(c['eye'],float),np.array(c['at'],float); f=(a-e)/np.linalg.norm(a-e); r=np.cross(f,[0,0,1.]); r/=np.linalg.norm(r); d=np.asarray(p,float)-e; z=max(d@f,.05); return float(np.clip((d@r)/z*c['lens']/18,-1.2,1.2))*.7,float(np.linalg.norm(d))
# ============ from the animation: paws and steel feet
SOFTF=dict(s010=0,s020=0,s040=0)
def paws(n,g=1.0,claws=.25):
    sh=SH[n]; A=sh.act; k=A.cat; k=getattr(k,'k',None) and None or k
    if k is None or not hasattr(k,'legs') or sh.nocat: return
    T=sh.times(); lo,hi=T[0],T[-1]
    for l in k.legs:
        K=sorted(k.legs[l],key=lambda q:q['t'])
        for a,b in zip(K[:-1],K[1:]):
            if b['plant']==1 and (a['plant']==0) and lo<=b['t']<=hi and b['space']=='world':
                t=when(sh,b['t']); p,d=pan_of(sh,b['t'],b['p']*.01); r=float(np.clip(edit.rate(sh,b['t']),.3,1)); x=s.pad(1,int(b['t']*1e4)); add('fx',t,x,g*.9/(.6+d)*r**.3,p)
                if claws: add('fx',t,s.claw(1,int(b['t']*977)),g*claws*.6/(.6+d),p)
def steps(n,g=1.0):
    """the machine's feet"""
    sh=SH[n]; b=sh.act.bot
    if b is None or sh.nobot: return
    T=sh.times(); lo,hi=T[0],T[-1]
    for l in b.F:
        K=sorted(b.F[l],key=lambda q:q[0])
        for a,c in zip(K[:-1],K[1:]):
            if a[2] and not c[2] and lo<=c[0]<=hi and b.e[l][min(b.n-1,int(c[0]*b.hz))]>.9:
                t=when(sh,c[0]); p,d=pan_of(sh,c[0],c[1]); add('fx',t,s.clank(1,rg.uniform(300,520),int(c[0]*1e4)),g*.55/(.5+d),p); add('fx',max(0,t-.16),s.servo(.15,rg.uniform(260,400),rg.uniform(600,950),1,int(c[0]*991)),g*.16/(.5+d),p,.3)
# ============ from the physics: everything that hits anything
def mat(n):
    b=n.split('#')[0]
    if b.startswith(('vaseT','lampT','bowl','cactus','jar','topV','topP','topBow','shV','shP','shH','mug','plate','plant')): return 'cer'
    if b.startswith(('flour','orange','candle','pillow','roll')): return 'soft'
    if b.startswith(('flat','topBook','mag')) or b[:2] in ('bk','bo'): return 'book'
    return 'wood'
SZ=dict(vaseTall=1.0,topVase=.7,lampT=.8,bowl=.6,cactus=.4,jarB=.5,topPot=.5,topBowl=.6,plantC=.45)
def bangs(n,g=1.0,thr=55,gap=.035,skip=()):
    sh=SH[n]; A=sh.act; T=sh.times(); last=-9; E=[]
    for e in A.sim.events:
        q=e['t']+A.off; t=when(sh,q)
        if t is None: continue
        E.append((t,q,e))
    for t,q,e in [x for x in E if x[2]['b']=='BREAK']:
        p,d=pan_of(sh,q,e['p']); b=e['a']; r=float(np.clip(edit.rate(sh,q),.25,1)); 
        if b=='coffee': add('fx',t,s.splinter(1,3),g*1.0,p); add('fx',t,s.boom(1.2,44),.8*g,0); continue
        if b=='flour': add('fx',t,s.poof(1),g*1.0,p); continue
        x=s.crash(SZ.get(b,.4),1,sum(map(ord,b))); add('fx',t,x,g*1.5/(.7+d*.7),p)
    for t,q,e in sorted([x for x in E if x[2]['b']!='BREAK' and x[2]['F']>thr],key=lambda x:(round(x[0]/gap),-x[2]['F'])):
        if t-last<gap or e['a'] in skip: continue
        last=t; p,d=pan_of(sh,q,e['p']); v=min(1.6,(e['F']/420)**.45); m=mat(e['a']); sd=int(q*1e4); x=dict(cer=lambda:s.ceramic(1,rg.uniform(.15,.6),sd),wood=lambda:s.wood(1,rg.uniform(170,480),sd),book=lambda:s.wood(1,rg.uniform(110,170),sd)*.8,soft=lambda:s.soft(1,rg.uniform(90,140),sd))[m](); add('fx',t,x,g*.62*v/(.6+d*.8),p)
# ============ ambience
def tone(d,seed): return s.lp(s.noise(d,seed),380)*.020+s.bp(s.noise(d,seed+1),380,1400)*.0035
def birds(a,b,g=1.0,seed=3):
    r=np.random.default_rng(seed); t=a+.4
    while t<b-.5:
        f=r.uniform(2900,4600); k=int(r.integers(2,6)); p=r.uniform(-.8,.8); v=r.uniform(.3,1)*g
        for i in range(k): d=r.uniform(.05,.11); q=s.tt(d); y=np.sin(s.phase(f*(1+r.uniform(-.12,.2)*q/d+.03*np.sin(2*np.pi*40*q))))*np.hanning(len(q)); add('amb',t+i*r.uniform(.10,.15),y,.020*v,p)
        t+=r.exponential(1.4)+.5
def build_amb():
    d0=ST['s120']+.45; x=tone(TOT,1); y=tone(TOT,7); e=np.interp(np.arange(len(x))/SR,[0,1.2,d0,d0+.1,ST['s410'],ST['s410']+.02,ST['s430'],ST['s430']+.6,EN['s470']-.01,EN['s470']],[0,1,1,.6,.6,.35,.35,1,1,0]); B['amb'][:len(x),0]+=x*e; B['amb'][:len(y),1]+=y*e
    birds(0,ST['s100']+2.0,1.0,3); birds(ST['s430']+.9,EN['s470'],1.0,8)
    for t in np.arange(.5,ST['s120'],1.0): add('amb',t,s.tick(1,3200 if int(t)%2 else 2700),.010,.45)
    # dark: a floor of low electricity
    a,b=ST['s120']+1.1,ST['s410']; d=b-a; t=s.tt(d); h=(np.sin(2*np.pi*50*t)*.5+np.sin(2*np.pi*100*t+1)*.25+s.lp(s.noise(d,11),110)*2.0)*s.seg(d,[(0,0),(1.2,1),(d-.03,1),(d,0)]); add('amb',a,h,.045)
# ============ act one
def act1():
    pu=s.purr(6.9,2); add('fx',0.3,pu*s.seg(6.9,[(0,0),(1.2,.6),(5.8,1.0),(6.3,.9),(6.5,0),(6.9,0)]),.20,.05,.15)
    c=when('s020',9.0); add('fx',c,s.chime(1.0),.16,.5,1.2)                              # the dock, far away
    add('vox',when('s020',10.0),s.mrp(.8)*.4,.10,0)
    q=ST['s030']; [add('fx',q+x-.25,s.bell(nt(n),.5,.7),.07,0) for x,n in ((.75,'G5'),(1.45,'B5'))]; add('fx',when('s030',2.3),s.latch(.7,2),.18,-.1)
    def mot(n,g,air=1.0,a=None,b=None,f=182):
        sh=SH[n]; T=np.array(sh.times()); bt=sh.act.bot; t0=ST[n]+(a or 0); t1=ST[n]+(b if b is not None else sh.n/24); d=t1-t0+.10; x=s.motor(d,f,air,int(t0*10)); 
        g_=np.ones(len(x)); g_*=np.minimum(1,s.tt(d)/.06)*np.minimum(1,(d-s.tt(d))/.10); add('motor',t0,x*g_,g)
    mot('s030',.42,a=2.0); mot('s040',.10); mot('s050',.22); mot('s060',.12); 
    # rolls, pauses, rolls
    for a,b,g in ((0,1.62,.30),(3.02,5.05,.36)): mot('s070',g,a=a,b=b)
    for a in (1.75,2.0,2.35,2.62): add('fx',ST['s070']+a,s.servo(.12,300,520 if a<2.3 else 420,1,int(a*100)),.09,.1)
    mot('s080',.075,.35,f=120); mot('s090',.085,.35,b=4.72,f=120)
    # the bump, and the head tilt
    bt=SH['s050'].act.bot; T=np.array(SH['s050'].times()); kb=None
    try: off=12.4; tb=np.arange(0,bt.T,.01); v=np.hypot(np.gradient(np.interp(tb,bt.t,bt.c['x']),.01),np.gradient(np.interp(tb,bt.t,bt.c['y']),.01)); sel=[i for i in range(5,len(tb)-5) if v[i-4]>.15 and v[i+2]<.06]; kb=tb[sel[0]] if sel else None
    except Exception: pass
    c=when('s050',kb) if kb is not None else None; c=c if c is not None else ST['s050']+1.0; print('bonk at',round(c-ST['s050'],2),'into s050'); add('fx',c,s.wood(1,230,5),.55,-.15); add('fx',c+.02,s.soft(1,150,3),.35,-.15); add('vox',c+1.35,s.mrp(1.0),.14,.05)
    paws('s060',.9,.2); paws('s070',.55,.12); paws('s080',.4,0); add('fx',when('s060',2.14),s.soft(.8,110,8),.30,.05)
    for i,q in enumerate((.25,.55,.80,1.05,1.30,1.52,1.72)): add('fx',ST['s080']+q,s.sniff(i),.16,.1,.1)
    c=when('s080',2.88); add('fx',c,s.bell(nt('E6'),.35,1),.20,.2); add('fx',c+.10,s.bell(nt('A5'),.35,1),.16,.2); add('vox',c+.14,s.mrp(1.25),.20,.05); add('fx',c+.16,s.scrabble(.16,30,1,4),.22)
    for q,v in ((5.54,.8),(6.55,.7),(6.83,.8),(7.11,.9)): t=when('s090',q); add('fx',t,s.modal([520,1240,2100],[.03,.02,.01],[1,.5,.3],.2)+s.pad(.7,int(q*100))[:N(.09)].sum()*0,.20*v,.05); add('fx',t,s.pad(1,int(q*99)),.5*v,.05)
    t=when('s090',9.30); add('fx',t,s.latch(.6,9),.18,.1); add('fx',t+.05,s.bell(nt('D6'),.3,.8),.16,.1); add('fx',t+.16,s.bell(nt('G5'),.3,.8),.16,.1); add('fx',t+.28,s.powerdown(1.2),.30,.1)
# ============ it turns around
def act2():
    [add('fx',when('s100',q-.02),s.lickn(i),.20,-.15,.15) for i,q in enumerate((.18,.62,1.06,1.50,1.94,2.38))]
    for q in (1.46,1.74): add('fx',when('s100',q),s.bell(nt('C4'),.22,1)+0,.10,.35)
    add('fx',when('s100',1.95),s.servo(.9,70,130,1,3)*np.linspace(0,1,N(.9)),.20,.4)
    for i,q in enumerate((2.15,2.62,3.05,3.72,4.50)): add('fx',when('s100',q),s.servo(.13,240+30*i,420+50*i,1,i),.17+.03*i,.4); add('fx',when('s100',q+.12),s.latch(.8,i),.16+.035*i,.4)
    a=ST['s110']; d=1.35; add('mus',a,sum(s.strings(f,d,.9,.02,5000,1,9,i) for i,f in enumerate((nt('A5'),nt('Bb5'),nt('B5'),nt('E6'))))*np.linspace(.15,1,N(d))**1.6,.10); add('fx',a+.10,s.taiko(1,48),.35); add('fx',a+.40,s.taiko(.7,44),.30); add('fx',a+.82,s.taiko(1,48),.5); add('fx',a+1.08,s.taiko(.8,44),.45)
    for i,(q,w) in enumerate(((.32,.13),(.72,.13),(1.06,.12))): add('fx',ST['s120']+q,s.slats(1,i),.60,(-.5,0,.5)[i]); add('fx',ST['s120']+q+w,s.boom(1.3,42),.75); add('mus',ST['s120']+q+w,s.taiko(1,56),.7)
    add('mus',ST['s120']+1.18,s.braam(nt('D1'),3.2),.30); 
    d=EN['s160']-ST['s120']-1.2; add('mus',ST['s120']+1.2,(s.lp(s.saws(nt('D2'),d,(-.1,0,.12)),260)+.35*s.strings(nt('Eb4'),d,1.5,.1,1800,1,0,3))*np.linspace(.3,1,N(d)),.17)
    add('fx',ST['s130']+.02,s.servo(.7,90,210,1,2),.28); add('fx',ST['s130']+.10,s.latch(1,3),.35); add('fx',ST['s130']+.30,s.modal([233,571,933,1490],[.3,.2,.2,.1],[1,.6,.4,.3],.7),.10)
    # legs, arms: servos then steel
    b=SH['s140'].act.bot
    for n,parts in (('s140',vr.LEG),('s150',vr.ARM)):
        sh=SH[n]; T=sh.times()
        for j,l in enumerate(parts):
            e=b.e[l]; on=np.where((e[1:]>.02)&(e[:-1]<=.02))[0]; fu=np.where((e[1:]>.97)&(e[:-1]<=.97))[0]
            for i in on: t=when(sh,b.t[i]); add('fx',t,s.servo(.22,180,820,1,j),.26,(-.4,.4,-.2,.2)[j])
            for i in fu: t=when(sh,b.t[i]); add('fx',t,s.clank(1,300+60*j,j),.60 if n=='s140' else .40,(-.4,.4,-.2,.2)[j]); (add('fx',t,s.boom(.7,52),.5) if n=='s140' and t is not None else None)
    steps('s140',1.4); [add('fx',ST['s150']+q,s.modal([2300,3480,5200],[.12,.09,.05],[1,.7,.5],.4),.10,p) for q,p in ((.42,-.3),(.55,.3),(.80,0))]
    sh=SH['s160']; e=np.interp(sh.times(),b.t,b.c['eye'])
    for j in range(6):
        i=np.where(e*7-j-.5>0)[0]
        if len(i): t=ST['s160']+i[0]/24; add('fx',t,s.bell(nt(['D3','F3','Ab3','B3','D4','F4'][j]),.8,1)+.8*np.r_[s.clank(.5,700+90*j,j,.3),np.zeros(N(.8)-N(.3))],.20,(-.3,.3)[j%2])
    a=ST['s170']; j=b.c['jaw']; T=np.array(sh.times()); q=SH['s170'].times(); jj=np.interp(q,b.t,j); i=int(np.argmax(jj>.55*jj.max())); t0=a+i/24-.06; print('roar at',round(t0-a,2),'into s170'); add('fx',a+.02,s.servo(.6,60,240,1,8),.30); add('vox',t0,s.roar(EN['s170']-t0+.10,2),.42,.15); add('fx',t0,s.boom(1.8,34),.8); steps('s170',1.0); add('mus',a,s.braam(nt('Eb1'),2.7),.26)
    t=when('s180',9.60); add('vox',t,s.hiss(1.15,1),.30,-.05); add('vox',t+.02,s.yowl(.9,.72,3)*.6,.15,-.05)
    a=ST['s190']; [add('mus',a+q,s.taiko(1,50),.42) for q in (.10,1.05,2.0)]; [add('mus',a+q+.16,s.taiko(.6,46),.34) for q in (.10,1.05,2.0)]
    for q,n in ((.30,'D4'),(1.22,'A3')): add('mus',a+q,s.pluck(nt(n),2.2,.8,2.4,3)*(1+.0),.30)             # high noon
    add('vox',a+.7,s.growl(1.9,84,4),.12,-.4); add('fx',a+1.65,s.latch(.5,4),.10,.4)
# ============ the fight
def act3():
    t=when('s200',.54); add('fx',t,s.clank(1,170,1,.8),.9); add('fx',t,s.splinter(.7,8),.55); add('fx',t,s.boom(1.6,38),1.0); add('fx',when('s200',.33),s.servo(.2,500,180,1,3),.3,.3); add('fx',t-.16,s.whoosh(.22),.35); add('vox',t+.03,s.yowl(.55,1.25,5),.30,-.1); add('fx',when('s200',1.02),s.pad(1.5,3),.8); steps('s200',.8)
    for i,q in enumerate((1.36,1.52,1.68,1.86,2.02,2.18)): t=when('s210',q); add('fx',t,s.modal([640+40*i,1530,2700],[.05,.03,.02],[1,.6,.4],.2),.24,.1); add('fx',t,s.pad(1.2,i),.9,.05); add('fx',t-.05,s.whoosh(.09,800,5000),.16)
    add('vox',ST['s210']+.05,s.growl(1.35,92,6),.13,-.15)
    a=ST['s220']; add('fx',a+.03,s.scrabble(1.10,34,1.0,5),.50,-.05,.4); add('vox',a+.55,s.mrp(1.3),.16); [add('fx',when('s220',q),s.clank(1,230,int(q*50),.6),.7,.25) for q in (.36,.82)]; [add('fx',when('s220',q),s.boom(.6,60),.5) for q in (.36,.82)]; steps('s220',.6)
    for n,g in (('s230',1.0),('s240',.9),('s260',.9),('s265',1.0)): paws(n,g*1.5,.6); steps(n,1.2)
    d=1.55; add('fx',ST['s230'],s.motor(d,240,1.2,3)*np.minimum(1,s.tt(d)/.1),.20,.3); [add('fx',ST['s230']+q,s.whoosh(.22),.22,.3) for q in (.25,.72,1.2)]
    bangs('s240',1.0); add('vox',when('s240',.66),s.yowl(.5,1.35,7),.20)
    bangs('s260',1.0); bangs('s265',.55); bangs('s270',1.2); [add('fx',when('s260',q),s.whoosh(.2),.25,.4) for q in (.2,.44,.68,.92)]; add('vox',ST['s265']+.45,s.yowl(.6,1.1,9),.20,-.2)
    # silence, then a scrape
    b=SH['s280'].act.bot; a=ST['s280']; [add('fx',a+q,s.servo(.28,f0,f1,1,int(q*90)),.13,p) for q,f0,f1,p in ((.22,220,330,-.2),(.62,330,250,.2),(.98,250,300,-.1))]; steps('s280',.55); add('fx',when('s280',1.44),s.scr(.20),.22,.1); add('fx',when('s280',1.62),s.servo(.35,200,420,1,7),.15)
    sc=lambda n,a,b,g=.30: add('fx',when(n,a),s.scr(when(n,b)-when(n,a)) if when(n,a) is not None and when(n,b) is not None else np.zeros(10),g)
    sc('s290',2.16,2.55); sc('s300',3.46,3.72,.34); sc('s305',4.32,4.61,.36); add('vox',when('s290',2.72),s.mrp(.9),.12)
    for i in range(6): add('fx',when('s300',3.10+.2*i),s.servo(.12,520+60*(i%2),700-60*(i%2),1,i),.13,.1)
    bangs('s310',1.5,skip=()); t=when('s310',5.285); add('fx',t,s.clank(1,360,4,.7),.7); add('fx',t,s.boom(1.0,60),.7); add('fx',t+.25,s.servo(.5,900,160,1,5),.25,.1)
    bangs('s320',1.3); [add('fx',when('s320',q),s.clank(1,f,i,.6),.7) for i,(q,f) in enumerate(((6.26,330),(6.42,392),(6.84,440)))]; [add('mus',when('s320',q),s.tom(f,1),.5) for q,f in ((6.26,98),(6.42,123),(6.84,147))]
    a=ST['s330']; add('fx',a,s.creak(1.5),.40,.1); add('vox',a+.1,s.roar(.9,4),.16,.1); bangs('s330',.35,140,.05); t=when('s330',1.39); add('fx',t,s.boom(2.0,32),1.2); add('fx',t,s.splinter(1,12),1.0); add('fx',t,s.crash(.8,1,5),.5); add('vox',when('s330',.75),s.yowl(.8,1.0,11),.20)
    for n in ('s340','s345'): steps(n,.8); d=EN[n]-ST[n]; add('fx',ST[n],s.motor(d,300,1.3,9,.8)*np.minimum(1,s.tt(d)/.03),.22)
    a=ST['s340']; add('vox',a+.12,s.yowl(.9,1.0,12),.22,-.1); add('vox',a+1.0,s.yowl(.7,1.2,14),.18,.1); [add('fx',a+q,s.servo(.2,rg.uniform(300,700),rg.uniform(300,900),1,int(q*77)),.14,rg.uniform(-.5,.5)) for q in np.arange(.1,3.0,.27)]
    for q in np.arange(ST['s345']+.05,EN['s345']-.05,1/12.8): add('fx',q,s.pad(1.0,int(q*991)),.55,0); add('fx',q,s.modal([410,980],[.03,.02],[1,.5],.12),.10)
    add('vox',ST['s345']+.05,s.growl(1.05,110,15),.22); 
    a=ST['s350']; add('fx',a,s.whoosh(.5,200,1800),.4); add('fx',when('s350',.22),s.pad(1.6,4),1.0); add('fx',when('s350',.24),s.scrabble(1.15,30,1.0,7),.45); bangs('s350',1.1); t=when('s350',SH['s350'].act.tf); add('fx',t,s.poof(1),1.0); add('vox',when('s350',.30),s.yowl(.6,1.3,17),.18)
    # fog
    a=ST['s360']; b=EN['s370']; d=b-a; add('mus',a,(s.lp(s.saws(nt('D2'),d,(-.1,0,.1)),200)+.5*s.strings(nt('C#5'),d,1.0,.1,3000,.5,0,5))*s.seg(d,[(0,0),(.5,.6),(d-.1,1),(d,1)]),.15); steps('s360',.7); [add('fx',a+q,s.servo(.4,120,190,1,int(q*50)),.12,.1) for q in (.5,1.25)]; [add('mus',q,s.taiko(1,46),.42) for q in np.arange(a+.2,b,.95)]; [add('mus',q+.17,s.taiko(.6,42),.34) for q in np.arange(a+.2,b,.95)]; add('fx',a+.1,s.motor(1.9,70,.7,4)*np.hanning(N(1.9)),.22)
    a=ST['s370']; [add('mus',q,s.shaker(1),.30,.2) for q in np.arange(a+.35,a+1.85,1/11.6)]; add('vox',a+.5,s.chatter(.9),.16,0); add('fx',when('s370',3.6),s.scrabble(.10,40,1,8),.35)
    a=ST['s400']; add('fx',a+.10,s.whoosh(.55,200,2200),.55); add('vox',a+.16,s.yowl(1.0,.95,19),.26,.3); add('vox',a+.20,s.roar(1.0,6),.24,-.3); d=EN['s400']-a-.35; add('fx',a+.35,s.lp(s.noise(d,3),240)*s.seg(d,[(0,0),(.5,1),(d,1.0)]),.16)
# ============ the door
def act4():
    a=ST['s410']; add('fx',a+.10,s.keyin(),.42,.1,.7); t=when('s410',.52); add('fx',t,s.latch(1.2,31),.62,.1,.9); add('fx',when('s410',1.06),s.clank(.5,520,32,.3),.26,.1); add('fx',when('s410',1.22),s.creak(.35)*.7,.16,.1)
    a=ST['s420']; add('fx',a,s.lp(s.noise(1.5,5),200)*s.seg(1.5,[(0,0),(.1,1),(1.4,1),(1.5,0)]),.10); add('fx',a+.30,s.servo(.14,300,520,1,3),.12,-.3); add('fx',a+.42,s.latch(.4,3),.10,-.3); add('vox',when('s420',.530),s.mrp(1.05)*.8,.16,.3); add('fx',when('s420',.557),s.bell(nt('E6'),.45,1),.16,-.35); add('fx',when('s420',.557)+.09,s.bell(nt('A6'),.45,1),.12,-.35)
    a=ST['s430']; add('fx',a,s.creak(.7),.20,-.6); [add('fx',a+.45+.055*i,s.servo(.10,900,220,1,i),.20,(-.3,.3)[i%2]) for i in range(6)]; [add('fx',a+.52+.05*i,s.latch(.8,40+i),.20,(-.3,.3)[i%2]) for i in range(6)]
    t=when('s430',.875); add('fx',t,s.modal([180,420,760],[.09,.05,.03],[1,.5,.3],.4)+np.r_[s.soft(1.2,95,4),np.zeros(N(.4)-N(.22))],.70,.05); add('fx',when('s430',.99),s.modal([200,460],[.05,.03],[1,.4],.25),.30,.05); add('fx',when('s430',.96),s.pad(1.6,5),1.0,-.05); add('fx',when('s430',1.0),s.pad(1.4,6),.8,-.05)
    c=when('s430',1.02); add('fx',c,s.chime(1.0),.22,.1,.8); m0=c+.45
    for i in range(3): add('fx',a+.55+.07*i,s.slats(.45,60+i)[::-1][N(.6):],.16,(-.5,0,.5)[i])
    # a tidy little hum to the end
    d=EN['s470']-m0; x=s.motor(d,182,1.0,12); u=m0+s.tt(d); g=np.interp(u,[m0,m0+.5,ST['s450']-.01,ST['s450'],ST['s460']-.01,ST['s460'],ST['s470'],ST['s470']+1.6,ST['s470']+2.6,ST['s470']+3.75,EN['s470']],[0,.30,.30,.13,.15,.08,.06,.12,.26,.26,.17]); add('motor',m0,x*g,1.0,.0)
    A=SH['s450'].act; t=ST['s450']+(1.35-.15); add('fx',t-.55,s.creak(.35),.10,.55); add('fx',t+.29,s.wood(1.3,150,5),.55,.5); add('fx',t+.30,s.crash(.5,.7,71),.40,.5); add('fx',t+.72,s.wood(1.2,120,6),.45,.5); add('fx',t+1.55,s.ceramic(1,.3,8,.4),.10,.4)
    add('vox',when('s460',6.02),s.mrrow(.52,1.05),.30,0,.35)
    a=ST['s470']; r=2*(1.18-.0355)/9.81; t0=1.05
    for i,(dt,v) in enumerate(((0,1.0),(.16,.8),(.30,.7))): t=a+t0+dt+np.sqrt(r); add('fx',t,s.soft(v,120,i),.40,-.3); add('fx',t+.36,s.soft(v*.5,130,i+5),.30,-.25); add('fx',t+.54,s.soft(v*.3,140,i+9),.25,-.2)
    d=2.4; add('fx',a+t0+1.0,s.lp(s.noise(d,8),300)*np.exp(-s.tt(d)/.9),.12,-.15); add('fx',a+2.45,s.servo(.28,300,460,1,3),.12,-.2); add('fx',a+3.04,s.bell(nt('C4'),.45,1),.12,-.15); add('fx',a+3.68,s.servo(.28,460,300,1,4),.10,-.15); add('vox',a+3.25,s.growl(.7,120,3),.030,.3)
# ============ the score. one small tune, asked to do several jobs
TUNE=[(0,'A4',.5),(.75,'C5',.25),(1.5,'E5',.5),(2,'D#5',.5),(2.5,'E5',.5),(3.5,'C5',.5),(4,'A4',.5),(5.5,'G#4',.5),(6,'A4',.5),(6.5,'B4',.5),(7,'C5',1),(8,'D5',.5),(8.75,'F5',.25),(9.5,'A5',.5),(10,'G#5',.5),(10.5,'A5',.5),(11.5,'F5',.5),(12,'E5',.5),(13,'D#5',.5),(13.5,'E5',.5),(14,'B4',.5),(14.5,'G#4',.5),(15,'E4',1)]
BASS=[(0,'A2'),(2,'E2'),(4,'A2'),(6,'E2'),(8,'D3'),(10,'A2'),(12,'E2'),(14,'G#2')]
def play(t0,beat,notes,inst,g,pan=0,a=0,b=1e9,tr=0,sw=0.0):
    for q in notes:
        t=t0+(q[0]+(sw if (q[0]%1)==.5 else 0))*beat
        if a<=t<b: add('mus',t,inst(nt(q[1])*2**(tr/12)),g,pan)
def score():
    # asleep: the tune, half remembered
    bt=.62; lull=[(0,'E5'),(1,'C5'),(1.5,'D5'),(2,'E5'),(3,'G5'),(4,'A5'),(5,'G5'),(6,'E5'),(7,'D5'),(8,'C5'),(9,'A4')]; add('mus',.3,sum(s.strings(nt(n),6.6,1.6,1.2,1100,1,0,i) for i,n in enumerate(('A2','E3','C4','G4')))*.5,.060); play(.9,bt,lull,lambda f:s.celesta(f,1.8,.6),.11,.1,0,ST['s020']+.55)
    # it wakes up: tiptoe
    bt=.52; t0=when('s030',2.6); e=ST['s070']-.05; nb=int((e-t0)/bt)+1
    for r in range(0,nb,16): play(t0+r*bt,bt,BASS,lambda f:s.pbass(f,1),.50,-.1,0,e-.25); play(t0+r*bt,bt,[(k+.5,'E4') for k in range(16)]+[(k+.5,'C4') for k in range(16)],lambda f:s.pizz(f,.5),.20,.2,0,e-.25)
    play(t0+4*bt,bt,TUNE,lambda f:s.pizz(f,1),.55,.05,t0+4*bt,e-.25); play(t0+20*bt,bt,TUNE,lambda f:s.pizz(f,1),.55,.05,0,e-.25); play(t0+4*bt,bt,TUNE,lambda f:s.celesta(f*2,.5,.5),.045,.35,ST['s050'],e-.25)
    # red light, green light: the music only moves when they do
    a=ST['s070']; 
    for w0,w1,st in ((0.04,1.62,0),(3.05,5.08,4)):
        ph=[(i*.5,n) for i,n in enumerate(['A3','C4','E4','D#4','E4','C4','A3','G#3','A3','C4','D4','F4','E4','D#4','E4','B3','G#3','E3'])]; q0=st*2
        for i in range(int((w1-w0)/.225)): add('mus',a+w0+i*.225,s.pizz(nt(ph[(q0+i)%len(ph)][1]),1),.52,.05); (add('mus',a+w0+i*.225,s.pbass(nt(['A2','E2'][(i//4)%2]),1),.45,-.1) if i%4==0 else None)
    for t in (a+1.66,a+5.12): add('mus',t,s.strings(nt('E6'),1.05,.02,.5,6000,1,13,2)+s.strings(nt('F6'),1.05,.02,.5,6000,1,13,4),.028,.2)
    add('mus',a+2.35,s.pizz(nt('D#5'),1),.35,.2); add('mus',a+2.62,s.pizz(nt('E5'),1),.35,.2)
    c=when('s080',2.96); [add('mus',c+i*.035,s.pizz(nt(n),1),.40,.1) for i,n in enumerate(('A4','C5','D#5','F#5','A5'))]
    a=ST['s090']; [add('mus',when('s090',q)+.14,s.pizz(nt(n),1),.38) for q,n in ((5.54,'E5'),(6.55,'C5'),(6.83,'D#5'),(7.11,'E5'))]
    t=when('s090',10.5); [add('mus',t+i*.13,s.celesta(nt(n),1.5,.8),.13,.1) for i,n in enumerate(('A4','C#5','E5','A5'))] if t else None
    # victory, premature
    a=ST['s100']; bt=.44; play(a+.05,bt,[(0,'A2'),(1,'C#3'),(2,'E3'),(3,'F#3'),(4,'A3')],lambda f:s.pbass(f,1),.50,-.1,0,when('s100',2.15)); play(a+.05,bt,[(0,'C#5'),(.5,'E5'),(1.5,'F#5'),(2,'A5'),(3,'E5'),(3.5,'F#5'),(4,'A5')],lambda f:s.celesta(f,1.0,.8),.12,.15,0,when('s100',2.15),sw=.16); [add('mus',a+.05+(k+.5)*bt,s.pizz(nt(n),.6),.26,.2) for k in range(4) for n in ('E4','A4')]
    add('mus',when('s100',2.6),s.strings(nt('D2'),EN['s110']-when('s100',2.6),2.2,.05,900,1,0,2),.12); add('mus',when('s100',3.72),s.strings(nt('Eb3'),EN['s110']-when('s100',3.72),1.4,.05,1500,1,0,3),.09)
    # ---- the fight: 168 to the minute, in D
    bt=60/168; a=when('s200',.54); e=EN['s270']-.02; k=0; t=a+bt*2
    RF=['D2','D2','F2','D2','G2','D2','Ab2','G2']; 
    while t<e:
        bar=(k//8); r=nt(RF[k%8])*(1 if (bar%4)<2 else 2**(-2/12) if (bar%4)==2 else 2**(1/12)); add('mus',t,s.rbass(r,bt*.46,.8),.20); add('mus',t+bt/2,s.rbass(r,bt*.30,.5),.13)
        if k%4==0: add('mus',t,s.taiko(1,58),.60)
        if k%8 in (3,6): add('mus',t,s.taiko(.8,66),.48)
        if k%2==1: add('mus',t,s.tom(150,.7),.26,.2)
        for h in range(2): add('mus',t+h*bt/2,s.shaker(.8 if h==0 else 1),.16,.3)
        ch={0:('D4','F4','A4'),1:('D4','F4','A4'),2:('C4','F4','G#4'),3:('Eb4','G4','Bb4')}[bar%4]
        for h,on in enumerate((1,0,1,1)): 
            if on and k%2==0: [add('mus',t+h*bt/2,s.stacc(nt(n),1),.050,p) for n,p in zip(ch,(-.4,0,.4))]
        t+=bt; k+=1
    # the tune, in trouble, over the chase
    t1=ST['s230']; play(t1,bt,TUNE,lambda f:s.stacc(f,1)+.0,.15,-.1,t1,e,tr=5); play(t1,bt,TUNE,lambda f:s.stacc(f*2,1),.06,.3,t1,e,tr=5); [add('mus',t,s.braam(nt(n),1.6),.24) for t,n in ((a,'D1'),(when('s240',.505),'Bb0'),(ST['s260'],'F1'))]
    cut('muswet',e+.05,e+1.2,.5); 
    # comedy needs quiet
    a=ST['s280']; [add('mus',a+.2+i*.45,s.pbass(nt(n),1),.40) for i,n in enumerate(('D3','C#3','C3','B2'))]
    d=when('s310',5.25)-when('s290',1.70); add('mus',when('s290',1.70),s.strings(nt('A5'),d,1.0,.03,5000,1,0,7)*np.linspace(.5,1,N(d)),.022,.1); [add('mus',when(n,q),s.pizz(nt(p),1),.45) for n,q,p in (('s290',2.17,'A3'),('s300',3.47,'Bb3'),('s305',4.31,'B3'))]
    # timber
    a=ST['s330']; [add('mus',a+.02+i*.125,s.tom(90+4*i,.4+.035*i),.42) for i in range(14)]; d=EN['s330']-a; add('mus',a,(s.choir(nt('D4'),d,.8,.1)+s.choir(nt('A3'),d,.8,.1,1,5)+s.choir(nt('F4'),d,1.0,.1,1,6))*np.linspace(.3,1,N(d)),.13)
    # rodeo
    a,e=ST['s340'],EN['s345']-.03; bt=60/178; H=['D4','F#4','A4','F#4','D5','A4','F#4','A4','E4','G4','B4','G4','C#5','A4','G4','E4']; n=int((e-a)/(bt/2))
    for i in range(n): add('mus',a+i*bt/2,s.pluck(nt(H[i%16])*(2 if (i//16)%2 else 1),.4,.85,.5,i),.34,.25*(-1)**i); (add('mus',a+i*bt/2,s.pbass(nt(['D3','A2'][(i//2)%2]),1),.55,-.1) if i%2==0 else add('mus',a+i*bt/2,s.stacc(nt('A4'),1)+s.stacc(nt('F#4'),1),.075,.1)); (add('mus',a+i*bt/2,s.taiko(.7,70),.32) if i%4==0 else None)
    FID=[(0,'A5'),(.5,'B5'),(1,'D6'),(1.5,'B5'),(2,'A5'),(2.5,'F#5'),(3,'E5'),(3.5,'D5'),(4,'E5'),(4.5,'F#5'),(5,'A5'),(5.5,'F#5'),(6,'E5'),(6.5,'D5'),(7,'B4'),(7.5,'D5')]; play(a,bt,FID,lambda f:s.strings(f,.17,.012,.05,5200,1),.12,-.2,a,e); play(a+8*bt,bt,FID,lambda f:s.strings(f,.17,.012,.05,5200,1),.12,-.2,a,e)
    # mid-air: everything, at once, slowly
    a=ST['s400']; d=EN['s400']-a; [add('mus',a+.05,s.choir(nt(n),d+.2,.7,.02,1,i)*s.seg(d+.2,[(0,.2),(d*.8,1),(d+.2,1)]),.16,p) for i,(n,p) in enumerate((('D3',0),('A3',-.3),('D4',.3),('F4',-.2),('A4',.2),('D5',0)))]; add('mus',a+.05,s.braam(nt('D1'),d,1),.34); [add('mus',a+q,s.taiko(1,52),.62) for q in (.05,.42,1.25,1.95)]; [add('mus',a+.05+q,s.strings(nt(n),.55,.05,.2,4200,1),.09,.1) for q,n in ((.42,'D5'),(.98,'F5'),(1.42,'A5'),(1.86,'C#6'))]
    for bus in ('mus','muswet','fx','fxwet','vox'): 
        i,j=N(EN['s400']-.012),N(ST['s410']+.09); B[bus][i:j]*=np.linspace(1,0,j-i)[:,None]**3
    add('mus',ST['s420']+.95,s.pizz(nt('B4'),1),.26,.2); add('mus',ST['s420']+1.18,s.pizz(nt('F5'),1),.26,.2)
    # daylight
    a=ST['s430']+.12; [add('mus',a,s.choir(nt(n),1.9,.35,1.2,1,i),.055,p) for i,(n,p) in enumerate((('A3',0),('C#4',-.3),('E4',.3),('A4',0),('E5',.2)))]
    bt=.50; a=ST['s450']+.10; MJ=[(0,'A4'),(.75,'C#5'),(1.5,'E5'),(2,'D#5'),(2.5,'E5'),(3.5,'C#5'),(4,'A4')]; play(a,bt,MJ,lambda f:s.celesta(f,1.4,.6),.12,.1,a,ST['s450']+1.2); 
    a=ST['s460']+.3; play(a,bt,[(0,'A2'),(2,'E2'),(4,'A2')],lambda f:s.pbass(f,1),.36,-.1); play(a,bt,[(.5,'E4'),(.5,'C#4'),(1.5,'E4'),(1.5,'C#4'),(2.5,'D4'),(2.5,'G#3'),(3.5,'D4'),(3.5,'G#3')],lambda f:s.pizz(f,.5),.18,.2)
    a=ST['s470']+.2; play(a,bt,[(0,'A2'),(2,'E2'),(4,'A2')],lambda f:s.pbass(f,1),.38,-.1,0,ST['s470']+2.95); play(a,bt,[(0,'A4'),(.75,'C5'),(1.5,'E5'),(2,'D#5'),(2.5,'E5'),(3.5,'C5'),(4,'A4')],lambda f:s.pizz(f,.9),.36,.1,0,ST['s470']+2.9)
    t=ST['s470']+3.04; add('mus',t,s.strings(nt('D2'),1.0,.03,.5,700,1,0,2)+s.strings(nt('Eb3'),1.0,.05,.5,1200,1,0,4),.16)
    t=EN['s470']; [add('mus',t+q,x,g) for q,x,g in ((-1.45,s.pizz(nt('G#4'),1),.40),(-1.0,s.pizz(nt('A4'),1),.40),(.05,s.pbass(nt('A2'),1)+s.rbass(nt('A1'),.9,.3)*0,.75),(.05,s.pizz(nt('E4'),1),.45),(.05,s.pizz(nt('A4'),1),.45))]; add('mus',t+1.25,s.celesta(nt('A5'),1.6,.6),.10,.1); add('mus',t+1.43,s.celesta(nt('E6'),1.6,.6),.08,.2)
def ride():
    """the mixer's hand on the fader: quiet scenes come up, the fight stays put"""
    return [(0,2.2),(ST['s100'],2.2),(ST['s110']-.3,2.0),(ST['s110'],1.5),(ST['s120'],1.15),(ST['s130'],1.0),(EN['s270'],1.0),(EN['s270']+.05,1.7),(ST['s310'],1.7),(when('s310',5.20),1.4),(when('s310',5.28),1.0),(EN['s350'],1.0),(EN['s350']+.4,1.35),(EN['s370'],1.3),(EN['s370']+.05,1.0),(EN['s400'],1.0),(EN['s400']+.05,1.6),(EN['s420'],1.7),(ST['s430']+.5,1.9),(EN['s470'],1.9),(TOT,1.7)]
def titles():
    """it crosses the title and takes the letters with it"""
    a=EN['s470']; t0,t1=.80,4.05; d=t1-t0; x=s.motor(d,182,1.0,21); q=s.tt(d); u=np.clip((q+t0-.95)/2.8,0,1); g=np.interp(q,[0,.5,d-.7,d],[0,1,1,0]); p=(np.interp(u,[0,1],[-.95,.95])+1)*np.pi/4; i=N(a+t0); n=min(len(x),L-i); B['motor'][i:i+n,0]+=(x*g*np.cos(p))[:n]*.34; B['motor'][i:i+n,1]+=(x*g*np.sin(p))[:n]*.34
    for k in range(7): c=a+.95+2.8*(.16+.68*k/6); add('fx',c,s.poof(.5)[:N(.22)]*np.linspace(1,0,N(.22))**2,.10,-.7+1.4*k/6)          # each letter goes up the nozzle
def master():
    H=s.ir(.75,.008,5200,9); HM=s.ir(1.5,.018,4200,12); fx=B['fx']+B['vox']+s.wet(B['fxwet'],H)*.30; mus=B['mus']+s.wet(B['muswet'],HM)*.42; mot=B['motor']; e=np.abs(B['vox']).max(1)+.5*np.abs(B['fx']).max(1); k=N(.01); env=np.maximum.reduceat(e,np.arange(0,len(e),k)); env=np.maximum.accumulate(env)*0+env
    g=np.empty_like(env); y=0
    for i,v in enumerate(env): y=max(v,y*.94); g[i]=y
    duck=1/(1+.9*np.clip(np.interp(np.arange(L),np.arange(len(g))*k,g)-.12,0,1.0)); x=fx+mus*duck[:,None]*1.0+mot*.55+B['amb']; x=np.stack([s.hp(x[:,c],24) for c in (0,1)],1); x=x*np.interp(np.arange(L)/SR,*zip(*ride()))[:,None]
    p=np.abs(x).max(1); k=N(.005); P=np.maximum.reduceat(p,np.arange(0,len(p),k)); P=np.maximum(P,np.r_[P[1:],0]); lim=.80; gr=np.minimum(1,lim/np.maximum(P,1e-9)); y=1.0; o=np.empty_like(gr)
    for i,v in enumerate(gr): y=min(v,y+(1-y)*.035); o[i]=y
    x=x*np.interp(np.arange(L),(np.arange(len(o))+.0)*k,o)[:,None]; x=np.tanh(x*1.05)/np.tanh(1.05*1.0); x=x[:N(TOT)]; f=N(.05); x[-f:]*=np.linspace(1,0,f)[:,None]; return x*.80/max(np.abs(x).max(),1e-9)
def save(x,p):
    w=wave.open(p,'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x+np.random.default_rng(0).uniform(-1,1,x.shape)/65536,-1,1)*32767).astype('<i2').tobytes()); w.close()
if __name__=='__main__':
    import time; t=time.time()
    for f in (build_amb,act1,act2,act3,act4,score,titles): f(); print(f.__name__,round(time.time()-t,1),'s',flush=True)
    raw={k:float(np.abs(v).max()) for k,v in B.items()}; x=master(); save(x,'data/mix.wav'); print('peaks',{k:round(v,2) for k,v in raw.items()},'length',round(len(x)/SR,2),round(time.time()-t,1),'s')
    for sh in shots(): a,b=N(sh.start),N(sh.start+sh.n/24); print(sh.name,'rms dB %.1f'%(20*np.log10(np.sqrt((x[a:b]**2).mean())+1e-9)),'peak %.2f'%np.abs(x[a:b]).max(),end=' | ')
