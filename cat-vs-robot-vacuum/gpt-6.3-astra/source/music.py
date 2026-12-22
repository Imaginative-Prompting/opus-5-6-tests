import numpy as np,scipy.signal as sp, scipy.ndimage as ndi, soundfile as sf,random
from numpy import exp,sin,cos,pi
from movie import scenes
rr=random.Random(31949)
rn=np.random.default_rng(56)
U=rr.uniform
R=48000
T=2*pi
cut=np.cumsum([0]+[n for f,n in scenes])/24
N=int(cut[-1]*R)
master=np.zeros((N,2))
music=np.zeros_like(master)
aux=np.zeros_like(master)
def clock(d):return np.arange(round(R*d))/R
def freq(m):return 440*2**((m-69)/12)
def osc(hz):return sin(np.cumsum(hz)*(T/R))
def ph(hz):return np.cumsum(hz)*(T/R)
def shift(x,t):return np.roll(x,int(R*t))
def ramp(t,p):return np.clip(t/p,0,1)
def env(t,a=.009,r=.03):return ramp(t,a)*ramp(t[-1]-t,r)
def keys(t,*k):return np.interp(t,k[::2],k[1::2])
def filt(x,l=120,h=7200,n=2):
    if l==0:args=(h,'lowpass')
    elif h>=23000:args=(l,'highpass')
    else:args=([l,h],'bandpass')
    return sp.sosfilt(sp.butter(n,*args,fs=R,output='sos'),x)
def noise(t,l=120,h=7200,n=2):
    a=filt(rn.normal(size=len(t)),l,h,n)
    return a/(.0001+np.std(a))
def emit(time,w,v=1,pan=0,send=.16,score=False):
    k=round(time*R)
    if k<0:w=w[-k:];k=0
    if k>=N or not len(w):return
    x=w[:N-k]
    def add(a):
        if np.ndim(pan)>0:a*=np.array([np.sqrt(1-pan[:len(x)]),np.sqrt(1+pan[:len(x)])]).T
        else:a*=np.array([np.sqrt(1-pan),np.sqrt(1+pan)])
    a=np.column_stack((x,x))*v
    add(a)
    b=music if score else master
    b[k:k+len(a)]+=a
    if send:aux[k:k+len(a)]+=a*send
def puff(q,d,v,lo=270,hi=7300,pan=0,a=.001,tail=5,send=.21,score=False):
    t=clock(d)
    emit(q,noise(t,lo,hi)*env(t,a,.016)*exp(-t*tail/d),v,pan,send,score)
def tone(q,d,h,v,pan=0,tail=5,a=.004,end=None,send=.16,score=False):
    t=clock(d)
    emit(q,sin(T*t*(h+(.5*(end-h)/d*t if end else 0)))*exp(-tail*t/d)*env(t,a,.024),v,pan,send,score)
def whoosh(q,d=.5,v=.12,pan=0,z=1,shimmer=False):
    t=clock(d)
    a=t/d
    L=np.sin(pi*a)**3
    snd=noise(t,127*z,731*z)*.61+noise(t,750*z,min(15627,z*3122))*.18
    f0=230*z*(1.34-.91*a-.09*cos(a*2*T))
    snd+=osc(f0)*.25+noise(t,42,172)*.75
    if shimmer:snd+=.23*noise(t,3011,9781)+osc(f0*3.7)*.19
    emit(q-d*.61,snd*L,v,pan if np.ndim(pan)==0 else np.linspace(*pan,len(t)),.2)
def ping(q,h,v=.09,pan=0,d=.56,kind=0):
    groups=[[1,2.34,3.835,5.323,7.41],[1,1.434,1.822,2.01,2.56,3.16,4.91],[1,1.97,3,4.22,5.7,7.4]]
    t=clock(d)
    sig=t*0
    for j,ratio in enumerate(groups[kind]):
        if ratio*h<17000:sig+=sin(T*(ratio*h)*t+U(0,5))*exp(-t*(5+j*1.6)/d)/(1+.63*j)
    emit(q,sig*env(t,.0008,.01),v,pan,.29)
def jingle(q,v=.05,pan=0):
    for i in range(rr.randint(2,4)):
        ping(q+.052*i, U(2500,3350),v*U(.45,1),pan,d=U(.18,.46),kind=1)
        puff(q+.052*i,.046,v*.45,3516,11894,pan)
def knock(q,v=1,pan=0,pitch=1):
    t=clock(.32)
    f0=(96+57*exp(-t*47))*pitch
    tap=.25*osc(f0)*exp(-18*t)+.133*osc(f0*1.83)*exp(-54*t)
    emit(q,tap*env(t,.0012),v,pan,.18)
    puff(q,.17,.101*v,81,584,pan)
    puff(q,.085,.085*v,1024,4122,pan)
def slam(q,v=1,pan=0,m=1):
    t=clock(.96)
    snd=osc(51*m+94*exp(-t*28))*exp(-t*6)+.35*noise(t,47,146)*exp(-t*9)
    snd+=.41*osc(83*m+51*exp(-t*89))*exp(-t*12)
    emit(q,snd*env(t,.0009,.029),v*.47,pan,.19)
    puff(q,.91,v*.39,73,682,pan,tail=11)
    puff(q,.2,v*.15,873,3210,pan)
def metal(q,v=1,pan=0,sz=1):
    ping(q,444*sz*U(.89,1.15),.097*v,pan,.45,1)
    ping(q+.012,1576*sz,.064*v,pan,.368,0)
    knock(q,v*.61,pan,.85*sz)
    puff(q,.072,.201*v,2344,9224,pan)
    puff(q+.028,.14,.122*v,777,3140,pan)
def smash(q,v=1,pan=0,china=True):
    slam(q,v,pan)
    puff(q,.61,.19*v,444,6133,pan)
    for i in range(75 if china else 28):
        dt=U(0,1)**2*U(.32,1.46)
        u=int(U(0,3));pitch=U(749,5742) if china else U(130,682)
        P=np.clip(pan+U(-.58,.58),-.97,.97)
        power=v*U(.017,.073)*(1-dt*.56)
        ping(q+dt,pitch,power,P,d=U(.057,.68),kind=u)
        puff(q+dt,.091,power*1.34,1476 if china else 282,9817 if china else 3558,P)
        if i%4==2:knock(q+dt,v*U(.12,.36),P,U(.5,1.86))
def servo(q,d,v=1,hz=181,rev=False,pan=0):
    t=clock(d)
    spd=keys(t,0,.44,d*.23,.95,d*.64,1,d,.39)
    if rev:spd=1.47-spd
    p=ph(hz*spd*(1+.026*sin(33*t)+.02*sin(29*t)))
    pulse=(1+.29*sin(p*.32))
    sound=sin(p)*.85+.53*sin(p*3)+sin(p*4.05)*.32+.28*sin(6*p)
    emit(q,(sound*pulse+.41*noise(t,400,3180))*env(t,.041,.036),v*.067,pan,.1)
    puff(q+d-.035,.28,.063*v,1312,9546,pan,.024)
def twinkle(q,v=.13,pan=.3):
    for j,h in enumerate([698,1047,1568]):
        tone(q+.086*j,.32,h,v*(1-j*.18),pan,4,.004)
        tone(q+.086*j,.1,h*2,.046*v,pan)
def mew(q,v=.18,pan=0,size=1):
    t=clock(.691*size)
    a=t/size
    f=keys(a,0,351,.064,523,.15,634,.24,667,.35,630,.52,448,.643,378)
    p=ph(f*(1+.011*sin(54*a)+.006*sin(91*a)+.003*sin(171*a))*(1/size)**.42)
    formant=keys(a,0,1350,.16,2780,.33,1831,.48,1050,.68,560)
    snd=t*0
    for j in range(1,12):
        w=exp(-.5*((f*j-formant)/411)**2)+.37*exp(-.5*((f*j-3579)/590)**2)
        snd+=sin(j*p+U(0,.11))*(1.08/j**1.32+w*.73)
    snd+=.069*noise(t,1100,5600)
    emit(q,snd*keys(a,0,0,.024,.225,.11,.71,.28,.81,.37,.59,.56,.41,.636,.097,.68,0)*env(t),v,pan,.24)
def world():
    for i in [1,-1]:
        t=clock(cut[-1])
        bed=(noise(t,41,189)*.0048+noise(t,194,964)*.0028+noise(t,920,7740)*.00094)
        emit(0,bed*env(t,.6,.79)*(.83+.32*cos(.639*t+i)),1,.81*i,0)
    for q in [.31,.697,4.31,4.46,5.29,9.3,34.44,36.33,58.43,58.67,61.04]:
        t=clock(U(.135,.414))
        snd=osc(U(1686,3468)*(1+.12*sin(26*t)-.31*t))
        emit(q,snd*env(t,.055,.089)*(.64+sin(43*t)*.37),.014,U(-.7,.7),.62)
    t=clock(8.8)
    p=ph(24.1+.76*cos(7*t))
    emit(1.57,((.46*sin(2*p)+.33*sin(4*p)+.13*sin(7*p))+.39*noise(t,87,491))*(.63+.24*sin(p)+.12*sin(p*.5))*(.79+.21*sin(5.4*t))*env(t,1.6,.71),.053,-.23,.09)
def foley():
    world()
    for j,q in enumerate([.18,.304,.52,.698,.943,1.33,2.56,2.732,2.9,3.138,3.27,3.476,3.792]):
        pan=-.68+.141*q
        knock(q,U(.077,.148),pan,U(1.3,1.9))
        puff(q-.063,.162,.006,881,3075,pan,a=.036,tail=2)
        if j%2==1:jingle(q+.054,.013,pan)
    mew(5.819,.074,.033,.72)
    jingle(5.92,.017)
    for i,q in enumerate([7.58,7.992,8.383,8.735]):
        t=clock(.255)
        emit(q,(noise(t,483,2056)+.59*noise(t,2120,6888))*env(t,.123,.063),.019+.003*i,-.2,.091)
    jingle(9.18,.034,-.3)
    whoosh(10.514,.297,.033,-.24,2.79)
    knock(10.625,.47,0,2.22)
    ping(10.627,1168,.047,0,.097,1)
    twinkle(10.73,.134)
    servo(11.82,1.159,.75,196,False,.41)
    metal(13.045,.249,.41)
    # recognition
    t=clock(1.652)
    emit(13.023,osc(87+163*t*t)*env(t,.51,.33)*.23*sin(8*t),.53,0,.48)
    ping(13.941,1564,.153,0,1.4,1)
    slam(13.98,1.41,0,.73)
    servo(14.059,.26,1.06,344,True)
    for j in [.0,.169,.32]:puff(14.29+j,.146,.059,3004,7590)
    whoosh(15.24,.79,.161,0,.46)
    slam(15.349,.71,0,1.03)
    for q,v,p in [(16.172,.77,-.44),(16.433,1,.31),(16.83,.66,-.13),(17.688,1,0),(18.5,1,0),(18.96,.66,-.11),(19.666,1.15,.42),(19.998,1.18,.33)]:
        metal(q,v,p,U(.71,1.3))
        if v>.8:slam(q,v*.71,p)
    servo(16.146,.253,.97,188)
    servo(17.194,.53,1.31,111)
    servo(17.87,.759,1.56,168)
    for q,d in [(16.19,.31),(17.43,.686),(18.13,.814)]:
        puff(q,d,.116,682,4694,.22,.061,2)
    whoosh(18.481,.67,.178,[.12,.7])
    for q in [19.66,19.97]:
        whoosh(q,.29,.146,0,1.75,True);ping(q,816,.11,0,1.21,1)
    # hiss
    t=clock(.846)
    p=ph(311+46*sin(6*t)+11*sin(152*t))
    snd=.47*noise(t,2110,8721)+.57*noise(t,3571,4135)+.15*sin(p*3)*ramp(.39-t,.36)
    emit(20.376,snd*env(t,.041,.401),.109,-.43)
    jingle(20.385,.036,-.48)
    for q in [21.481,22.505,23.199,24.105,24.894,25.599]:
        whoosh(q-.035,.31,.174,[.49,-.33],1.22)
        slam(q,.86,-.14)
        metal(q+.013,.852,-.12)
        puff(q+.084,.34,.084,4176,13369,.26)
    for q in np.arange(21.52,26.15,.393):
        for w in [0,.069,.212]:
            knock(q+w,.347,-.27,U(1.07,1.71))
        jingle(q+.139,.023,-.41)
        metal(q+.12,.297,.47,.74)
    whoosh(24.593,1.12,.188,[-.74,.29],.423)
    whoosh(26.51,1.36,.258,[.53,-.64],.68)
    jingle(26.842,.038,-.18)
    knock(26.951,1,-.31)
    for j in range(7):knock(27.19+j*.094,.55,-.73,.84+j*.14)
    for q in (28.306,28.623):
        metal(q,.91);smash(q,.61,.33,q>28.46)
    for j,q in enumerate([29.702,30.171,30.787,31.664]):
        v=1 if j<3 else 1.69
        servo(q-.212,.156,.873,312,False,.58)
        whoosh(q,.398,.128*v,[-.23,.51],1.93,True)
        metal(q,v,.06,1.36)
        slam(q,v*.58,.05,1.24)
        ping(q+.016,1891,.048*v,.39,.618,2)
    jingle(32.57,.021)
    tone(32.703,.31,808,.055,.34,3,.025,1103)
    servo(34.351,.53,.42,129)
    for i,q in enumerate([35.542,36.12,36.967]):
        w=1.83 if i==2 else 1
        ping(q,1096,.065*w,.11,.39)
        knock(q,.353,.07,2)
        puff(q,.26,.055*w,317,892,.07,.037)
        t=clock(.142*w)
        emit(q,osc(593+199*sin(t*14))*(1+noise(t,32,81)*.69)*env(t,.03,.063),.032,.18)
    whoosh(37.824,1.187,.112,[.52,-.15],.71)
    t=clock(.84)
    emit(37.786,osc(1570-1211*t)*env(t,.197,.22),.053,0,.38)
    smash(38.819,1.193,-.04)
    slam(38.87,1.35,0,.752)
    metal(39.087,1.01)
    for i in range(6):
        ping(39.46+i*.145,1893,.07*.77**i,.57,.49,0)
    for j in [.36,.49,.738]:
        q=cut[22]+j
        puff(q,.081,.047,352,6122)
        tone(q,.091,1127,.077,.052,2.2,.003,550)
    slam(41.049,.71)
    servo(41.102,.533,.87,198)
    for q,p in [(41.304,-.18),(42.041,-.23),(42.526,.39),(43.071,.09),(43.388,-.32),(43.988,.66)]:
        tone(q,.167,1021,.047,p,1,.016,1963)
        whoosh(q+.04,.216,.037,p,2.27)
    for i in range(3):
        knock(44.14+.32*i,.116,-.3,1.92)
        jingle(44.18+.319*i,.013,-.29)
    whoosh(45.451,1.32,.202,0,.47,True)
    mew(45.531,.128,0,1.269)
    whoosh(46.519,.644,.262,[-.62,.42],.74)
    slam(46.711,1.52)
    metal(46.753,1.25)
    for q in np.arange(46.85,50.12,T/15):
        metal(q,.64,.23,U(.87,1.45))
        puff(q+.037,.22,.102,2114,7220,.34)
        servo(q+.17,.23,.49,199,True,.35)
        whoosh(q+.146,.37,.142,[-.69,.58],1,True)
    jingle(46.876,.048)
    smash(50.309,1.35,0,False)
    slam(50.549,1.19,.41,.77)
    smash(50.734,.889,.33)
    puff(50.52,1.31,.099,312,2186,.48,.023,3)
    for q in [51.558,51.832,52.109,52.411,52.689]:
        whoosh(q,.211,.086,0,2.33,True);metal(q,.799,0,1.41)
    # the key, latch, hinge
    jingle(52.78,.086,-.12)
    metal(52.979,.55,.264,2.2)
    knock(53.119,.57,.07,1.44);knock(53.174,.369)
    puff(53.422,.62,.087,113,1617,-.29)
    t=clock(.563)
    p=ph(517+43*sin(16*t)+297*t+8*sin(121*t))
    emit(53.59,(sin(p)+.39*sin(p*2)+.11*sin(p*4))*(.72+.31*noise(t,30,156))*env(t,.083,.137),.037,-.41)
    knock(54.373,.782,.19,.775)
    servo(54.585,.184,1.279,366,True,.34)
    whoosh(54.692,.297,.17,.33,1.81)
    metal(54.782,.691,.37,1.297);knock(54.862,.499,-.218)
    jingle(54.931,.04,-.26)
    twinkle(55.008,.144,.41)
    # the return of the regular vacuum cleaner
    t=clock(8.1)
    speed=keys(t,0,.251,.392,.97,.64,1,1.276,.967,1.81,1.036,3,.98,5,.95,8,.93)
    p=ph(163*speed*(1+.007*sin(11*t)))
    snd=sin(p)+.37*sin(2*p)+.36*sin(4*p)+.34*sin(p*5.5)+.109*sin(p*11.031)
    snd+=.54*noise(t,231,4129)+.37*noise(t,97,441)
    emit(55.309,snd*env(t,.53,1.371)*keys(t,0,0,1,.038,2.61,.047,4,.023,6,.011,8,0),1,keys(t,0,.48,1.7,.23,4,-.83,8,-.84),.23)
    for i in range(20):
        q=U(56.272,59.35)
        puff(q,.061,U(.009,.054),566,7234,-.49)
    knock(58.531,.479,-.44,.717)
    knock(58.918,.558,.421,.711)
    smash(59.765,.66,.63,False)
    jingle(61.783,.018,.09)
    mew(62.245,.178,.033,.986)
    ping(63.127,2362,.066,.41,.66)
# Score. Pizzicato, felt mallets, bowed section, stopped brass, skins
def pizz(q,m,v=.086,d=.686,pan=-.17):
    t=clock(d)
    f=freq(m)*U(.998,1.002)
    p=ph(f*(1+.013*exp(-t*38)+.0014*sin(23*t)))
    snd=t*0
    loc=U(.136,.29)
    for j in range(1,14):
        damp=exp(-t*(3.81+.9*j)/d)
        snd+=sin(j*loc*pi)*damp*sin(j*p*(1+.00006*j*j)+.21)/j**.93
    snd+=noise(t,653,3678)*exp(-t*84)*.161
    emit(q,snd*env(t,.0018,.036),v*1.48,pan,.33,True)
def felt(q,m,v=.096,d=1.56,pan=.16):
    t=clock(d)
    p=t*T*freq(m)
    a=exp(-5*t/d)
    y=(sin(p)+.14*sin(2.008*p)+.1*sin(3.001*p)+.039*sin(5.02*p))
    y+=(sin(p*3.991)*.364+sin(7.02*p)*.09)*exp(-t*23)
    y+=noise(t,442,2448)*exp(-91*t)*.31
    emit(q,y*a*env(t,.003,.056),v,pan,.55,True)
def strings(q,ms,d,v=.045,attack=.25,release=.2,horn=False):
    for j,m in enumerate(ms):
        for l in [-1,1]:
            t=clock(d)
            h=freq(m)
            p=ph(h*U(.997,1.003)*(1+l*.002+.0032*sin(t*U(27,36)+j*l)+.001*sin(t*U(14,21))))
            shape=env(t,attack,release)**.81
            if horn:
                shape*=.89+.125*cos(T*t/d)
                snd=np.arctan((sin(p)+.52*sin(2*p-.61)+.213*sin(3*p+.11))*(1+shape*3))*.84
                snd+=(.63*sin(2*p)+.25*sin(4*p+.41))*shape
            else:
                snd=sin(p)+.57*sin(2*p+.7)+.398*sin(3*p)+.19*sin(4*p+.35)
                for z in [5,6,7,9]:snd+=.65*sin(z*p+U(0,5))/z
                snd+=noise(t,1200,4472)*.043
            emit(q+U(0,.021),snd*shape*(1+.063*sin(t*U(18,29))),v*.645,l*.29+(-1)**j*.23,.53,True)
def drum(q,v=1,m=1,pan=0):
    t=clock(.83)
    p=ph(m*(68+57*exp(-t*41)+66*exp(-t*186)))
    sig=(sin(p)+.48*sin(1.5*p)*exp(-t*2)+.26*sin(p*2.24)*exp(-t*13))*exp(-t*6.71)
    sig+=noise(t,247,1626)*.46*exp(-47*t)
    emit(q,sig*env(t,.001,.026),v*.316,pan,.364,True)
def clap(q,v=1):
    puff(q,.25,v*.134,1207,9875,-.18,.001,5,.49,True)
    puff(q+.011,.356,v*.126,287,2264,.279,.001,6,.35,True)
    drum(q,v*.373,3.346,.21)
def opening():
    # F6/9
    strings(.14,[53,60,69,74],3.51,.024,.93,1.66)
    for q,m,w in [(0,41,1.23),(.36,48,.72),(.75,53,1),(.924,60,.69),(1.153,65,.91),(1.54,69,1),(2.48,60,.7),(2.943,55,.69),(3.381,53,.83),(3.64,50,.47),(3.862,46,1),(4.472,58,.8),(4.8,65,.7),(5.55,58,.6),(6.057,53,1),(6.374,60,.7),(6.655,65,.88),(7.23,48,1),(7.619,55,.6),(8.063,60,.82),(8.451,67,.71),(8.877,72,.62),(9.412,47,.99),(9.941,62,.84)]:
        pizz(.126+q,m,.125*w,.91 if m<50 else .614)
    for q,m,w in [(.47,77,1.12),(.79,81,.64),(1.634,84,.95),(1.768,86,.42),(2.17,84,.61),(3.41,81,.67),(3.89,77,.58),(4.633,74,1.04),(5.026,77,.74),(5.975,81,.78),(6.29,82,.56),(6.931,81,.69),(8.38,79,.62),(9.037,76,.61),(9.671,71,.87),(10.267,77,.46)]:felt(q,m,.089*w,1.21)
    strings(3.981,[50,57,65,69],3.39,.021,.46,1.62)
    strings(7.54,[48,55,64,70],2.91,.024,.7,.91)
    strings(10.974,[49,56,65,67],2.65,.034,.84,.27)
    for i in range(6):felt(11.38+i*.299,[65,64,62,61,59,58][i],.038+i*.004,.73,.26)
def battle(q,bars,step=.194):
    for i in range(bars):
        root=[38,38,39,34,31,33,38,39][i%8]
        offs=[0,7,12,15] if root not in [33,34,39] else [0,7,12,16]
        Q=q+i*step*8
        if i%2==0:
            strings(Q,[root,root+7,root+12],step*6.43,.043,.055,.37,True)
        elif i%4==3:
            strings(Q,[root+12,root+16,root+19],step*7.71,.037,.38,.171)
        for j in range(8):
            time=Q+step*j+U(-.005,.005)
            a=offs[([0,1,3,2,3,1,0,2] if i%2==0 else [2,1,2,3,1,2,0,1])[j]]
            if j in [0,3,6]:
                strings(time,[root+a+12,root+7],step*1.31,.061,.026,.092)
                pizz(time,root-12,.182,.473,-.06)
                drum(time,.77 if j==0 else .53,1.16 if j==0 else .83,(-1)**i*.21)
            else:
                pizz(time,root+a+12,.129,.278,.13)
                if j in [1,7]:drum(time,.274,2.112,-.21)
            if j==4 or (i%2 and j==7):clap(time,.777)
            puff(time,.072,.033 if j%2 else .052,5276,12772,(-1)**j*.447,score=True)
def score():
    opening()
    for q,m,d in [(13.88,26,1.33),(15.337,26,.73),(16.19,26,1.017),(17.34,27,1.541),(18.574,21,1.536)]:
        strings(q,[m,m+12,m+19],d,.081,.045,.56,True)
        drum(q,.98,.71)
    strings(14.071,[62,69,75],2.8,.033,1.675,.25)
    strings(16.673,[62,65,69,75],2.717,.041,1.39,.443)
    for i in range(12):drum(17.749+i*.132,.32+.053*i,1.69+.58*(i%2),(-1)**i*.41)
    battle(20.283,7,.201)
    strings(20.908,[50,57,65,69],.643,.066,.079,.305,True)
    for i in range(3):
        strings(30.981+.254*i,[36+3*i,48+3*i],.267,.103,.023,.126,True)
        drum(30.983+.254*i,.897,.694)
    # a deadpan pause
    pizz(32.559,53,.103,.91)
    felt(33.317,81,.103,1.197)
    pizz(34.313,41,.128,1.053)
    for j,q in enumerate([35.541,36.15,37.043]):
        pizz(q,[60,64,72][j],.092,.466)
    strings(37.666,[46,53,65,69],1.173,.039,.672,.146)
    drum(38.841,1,.86)
    strings(38.844,[29,41,48],1.56,.048,.054,.55,True)
    strings(40.572,[38,45,51,62],1.575,.041,.641,.366)
    for j,q in enumerate([41.99,42.271,42.592,42.744,43.071,43.421,43.532,43.879,44.129,44.317,44.471,44.599,44.731,44.879,44.999,45.116]):
        pizz(q,50+[0,12,7,0,7,3,12,19,0,7,12,15,19,22,24,27][j],.105+j*.003,.367)
        if j>=8:drum(q,.252+j*.014,2.07)
    strings(43.976,[50,57,65,69],1.411,.029,.93,.185)
    strings(45.272,[26,38,45,50],1.357,.078,.103,.23,True)
    battle(46.779,4,.183)
    strings(49.986,[43,53,67],1.015,.042,.314,.26,True)
    # small reprise in the silence
    pizz(57.264,41,.073,.99)
    pizz(57.613,48,.052,.877)
    pizz(58.031,53,.082,1.177)
    felt(58.373,77,.048,1.063)
    felt(58.697,81,.051,1.362)
    for j,n in enumerate([41,48,60,69,74,77,84]):
        pizz(63.103+.051*j,n,.132,.872)
        if n>=74:felt(63.156+.044*j,n,.068,.942)
def mixdown():
    for i in range(2):
        t=clock(1.37)
        impulse=noise(t,127,6132)*exp(-t*5.652)*ramp(t-.011,.065)
        impulse*=.59/np.linalg.norm(impulse)
        for j,delay in enumerate([.017,.029,.053,.078,.102]):
            impulse[round(R*(delay+U(-.003,.003)))]=U(-1,1)*.45
        x=aux[:,i]*.43+aux[:,1-i]*.57
        master[:,i]+=sp.oaconvolve(x,impulse)[:N]
        master[:,i]+=.864*music[:,i]
        master[:,i]=filt(master[:,i],29,17202)
    # soft knee bus compressor + lookahead limiter
    near=ndi.uniform_filter1d(np.mean(master**2,axis=1),int(R*.083))**.5
    near=np.maximum(near,.052)
    g=np.minimum(1.6,(.12/near)**.51)
    x=master*g[:,None]*1.09
    pp=ndi.maximum_filter1d(np.max(np.abs(x),axis=1),int(R*.068))
    x*=ndi.uniform_filter1d(np.minimum(1,.91/np.maximum(.052,pp)),int(.041*R))[:,None]
    x=np.tanh(1.28*x)*.945
    x[-13461:]*=np.linspace(1,0,13461)[:,None]
    for i in range(len(cut)-1):
        a=x[int(cut[i]*R):int(cut[i+1]*R)]
        print(f'{i} {cut[i]:.3f} rms={10*np.log10(np.mean(a*a)):.1f} peak={np.max(np.abs(a)):.2f}')
    print('Integrated rms',10*np.log10(np.mean(x*x)),'peak',np.max(np.abs(x)))
    sf.write('mix.wav',x,R,subtype='PCM_24')
if __name__=='__main__':
    foley()
    score()
    mixdown()
