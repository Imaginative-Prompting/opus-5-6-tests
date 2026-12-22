from keepsake import *
import sys,time,multiprocessing
FPS=24
N=882
impact=20.58333
CUTS=[0,3.75,6.875,10.5,13.5,16.25,17.5,19,22.5,26.75,31.25,36.75]
@contextmanager
def lens(cx,cy,scale,roll=0):
    with G(960,540,scale,roll):
        with G(-cx,-cy):yield
def sun(x,y,z=1,g=1):
    wash(x,y,830*z,740*z,'ffbf554d')
    wash(x,y,345*z,337*z,'ffe88c58')
    wash(x,y,158*z,144*z,'fffbb699')
    wash(x,y,1410*z,14*z,'ffb64e1e')
    for i in range(6):
        f=1.4+i*.192
        X,Y=lerp(x,960,f),lerp(y,540,f)
        r=7+(15+15*sin(i*13))*z
        E(X,Y,r,r,'ffad580d','ffcc8012',1.5)
    wash(1800-x,1200-y,93*z,93*z,'ff50461d')
def traffic(t,more=0):
    for x,y,delta,s,k in [(253,797,-128,.55,2),(373,798,-131,.51,6),(1820,808,110,.56,5),(2101,821,138,.65,3),(1762,802,96,.55,7),(-1412,807,126,.57,9)]:
        X=x+delta*t
        if X<-840 or X>2750: continue
        wash(X,y,246,24,'26113194')
        extra(X,y,s,t*abs(delta)/s/296,k,delta<0,k%2==1)

def waiting(t):
    # pan down from the sign to the solitary man under it
    with lens(1090+7*t,306+56*t,.907+.053*t):
        windows(t)
        schedule(1905,150,.95)
        traffic(t+4.4)
        d.blur(2.3)
        sign(1139,-81,.99)
        with G(563+18*t,522+9*t,1.29+.047*t):
            p=sm(t,1.39,3.2)
            y=4*sin(t*2.91)
            # chest to the right, looking down
            arm((38,9),(123,179),(229,92-43*p),-.74,True,.56,.14,1,True)
            body((0,10),(0,276),True)
            with G(36+12*p,-99+12*p+y,.357,.02+.36*p):profile(True,p*.41,.04)
            # photograph edge
            with G(238+16*p,85-53*p,1,.37):
                B(-22,-65,64,115,L(-17,-5,31,2,'fff0bc','e9bd87'),'673845',2,3)
                B(-16,-59,53,92,'bfa68a')
                line([(-13,-55),(-13,17)],'987972',1.4)
            arm((-13,26),(65,208),(218+9*p,119-50*p),-.99,True,.72,.08)
    def passers():
        extra(1810-1019*t,1370,1.59,2.04*t,5,True,True,True)
        extra(-3960+977*t,1573,2.17,1.67*t,3,False,False,True)
        extra(3224-542*t,1182,1.08,t*1.8,4,True,True,True)
    d.layer(12,passers)
    sun(1153-35*t,490-70*t,.89)
    airport_dust(t,.72)
def photo(t):
    with G(-353+t*38,-179+t*26,1.28,-.09):
        windows(4+t)
        extra(1283-t*350,974,1.06,1.4*t,5,True)
    d.blur(33)
    bokeh(t,1436,342,1.1)
    snapshot(t)
    wash(1350,97,921,801,'ffe5983d')
    airport_dust(t+4,.65,39)
def arrivals(t):
    u1=t/3.625
    with lens(1026+19*t,477+27*t,.874+.053*t):
        door_base(t)
        extra(1424+54*t,1129,.89,1.3*t,2,False)
        extra(722-60*t,1184,.89,1.3*t,5,True)
        d.blur(5+3*u1)
        p=sm(t,.06,3.06)
        walk=sm(t,3.46,2.39)
        y=565+walk*18*sin(t*10.47)+7*sin(3.33*t)-15*sm(t,2.72,3.15)
        x=1054+walk*17*sin(5.22*t)-23*p
        with G(x,y,-.635-.55*p,0,.635+.55*p):
            b=.071*sin(5.22*t)*walk
            r=.014*sin(t*4.3)+.026*walk*sin(t*5.22)+.051*sm(t,2.23,3.23)
            headX=keys(t,0,-15,1.52,-18,2.4,2,2.83,11,3.59,15)
            eyes=keys(t,0,-9,1.43,-9,1.58,1,2.3,2,2.48,12,3.48,9)
            with G(headX,0,1,r):girl_back(.12+.06*sin(t*6))
            with G(0,0,1,b*.45):
                frontal(False)
                # arm swinging gently
                sleeve(-263,349,-354+b*838,845,101,94,False)
                sleeve(201,358,308-b*1021,828,93,92,False)
            with G(headX,0,1,r):
                girl(op=blink(t,1.04,2.26)*(.79+.21*sm(t,2.45,2.76)),gaze=eyes,gy=-.6-3*sm(t,2.51,2.94),ache=.21*sm(t,2.64,3.39),part=.04+.31*sm(t,2.66,2.97),turn=headX*.33,wind=.15*walk+.07*sin(5.23*t),back=False)
        d.layer(1.5+7*sm(t,.83,2.22),lambda:doors(t))
    d.layer(13,lambda:extra(2520-885*t,1666,1.89,1.55*t,8,True,True,True))
    d.layer(16,lambda:extra(-435+173*t,1446,1.72,1.22*t,1,False,True,True))
    wash(662,603,883,901,'ffc5533e')
    airport_dust(t+9,.58,52)
def his_eyes(t):
    with G(-462-35*t,113,1.38+.019*t):
        windows(10.5+t)
        extra(1551-123*t,825,.61,1.21*t,2,True)
    d.blur(21)
    bokeh(t,1363,684)
    k=sm(t,.29,.84)
    smile=sm(t,1.27,2.36)
    v=sm(t,2.29,3.23)
    x=812-64*k+23*v
    y=472-24*k+5*sin(4*t)+39*v
    z=1.52+.148*t
    with G(x,y,z):
        with G(0,-28*v,1,-.035*v):
            frontal(True)
            if True:
                sleeve(-248-19*v,377-26*v,-359-427*v,886-439*v,129,101,True)
                sleeve(211+27*v,372-44*v,294+442*v,808-411*v,119,115,True)
        with G(8-15*k,36-40*k-21*v+4*cos(t*4),1,.216-.258*k+.085*smile-.097*v):
            op=(.61+.39*k-.38*smile)*blink(t,.4,1.12,2.49)
            father(op,keys(t,0,2,.21,4,.33,12,1.54,12,1.76,9,3,9),11-10*k+.7*v,.26+.69*sm(t,.42,1.65),.72*smile,.28*pulse(t,.91,.34)+.49*smile-.24*sm(t,2.13,2.65),sm(t,1.34,2.92),0,0,0,.22*sin(17*t)*smile)
    if t<1.56:
        def paper():
            with G(1215,1103+395*sm(t,.43,1.37),1,.18):
                B(-231,-275,462,559,'f6c995',rad=6)
                B(-207,-249,413,461,'f3c998')
                rod(-199,-175,188,-175,'e1af82',4)
        d.layer(21,paper)
    sun(1396-60*t,454+27*t,1.12)
    airport_dust(10.5+t,.75)
def her_eyes(t):
    with G(-1477+t*35,-548+t*24,2.27):
        door_base(t)
        doors(2)
    d.blur(32)
    bokeh(t,382,361,1.31)
    gasp=sm(t,.05,.49)
    smile=sm(t,.89,1.66)
    go=sm(t,2.18,2.95)
    z=2.17+.14*t+.25*go
    with G(1094+22*gasp-86*go,525-44*gasp+51*smile+125*go,-z,0,z):
        r=.034+.052*smile+.047*sin(t*3.3)+.073*go
        with G(6,0,1,r):girl_back()
        with G(0,-9*smile-12*go):frontal(False)
        with G(6+9*go,4*sin(5*t),1,r):
            girl(op=(.94+.06*gasp-.34*smile+.17*go)*blink(t,.78)*(1-sm(t,1.846,1.939)*sm(t,2.213,2.075)),gaze=9+3*sm(t,.28,.48)-3*sm(t,1.18,1.33),gy=-3-2*gasp+3*smile,ache=.22+.78*sm(t,.39,1.63),joy=.89*smile-.18*go+.021*sin(28*t),part=.28+.22*gasp-.48*sm(t,.44,.91)+.57*smile-.38*sm(t,1.61,2.09)+.12*go,wet=sm(t,.6,1.8),wind=.034*sin(t*4.6)+.32*go,trem=.6*sin(23*t)*smile,turn=3,back=False)
            glint(-145,-95,.49*pulse(t,1.47,.16))
    sun(396-12*t,385+13*t,1.19)
    airport_dust(13.5+t,.68)
def release(t):
    with G(-1601+t*110,-1193,2.51):windows(16.25+t)
    d.blur(23)
    bokeh(t,171,498)
    v=sm(t,.16,.87)
    take=sm(t,.33,1.21)
    with G(171-1681*sm(t,.41,1.37),-132-168*v,4.87,.06-.15*sm(t,0,1.25)):
        # skirt being whipped out of frame
        body((0,-12),(7,261),False)
    x=1031+163*t-1763*take
    y=480+44*t-224*v-140*take
    with G(x,y,7.29,-.01-.17*v):
        # the thumb hooks under the grip, behind the handle
        P([(-7,-12),(17,-15,30,-9),(33,-6,43,9-v*6),(53,13-9*v,46,21-13*v),(42,24-14*v,27,18-10*v),(-14,13)],L(0,18,46,3,"ba554d","ee805e"),ink,1.35)
    with G(1236+163*t,514+44*t,4.51,.014+t*.012):
        with G(0,429,1,0):roller(0,0,1,'327c86',True)
        with alpha(1-v):
            wash(3,.6,69,13,'0c0b21f2')
    # fingers unwind successively
    with G(x,y,7.29,-.01-.17*v):
        P("M-23 -13 C-7 -13 8 -21 22 -18 Q36 -20 43 -12 L40 10 Q25 18 14 14 L-15 12",L(3,-17,2,13,"ffd999","ffb583","ec8c6c"),"82313a",1.25)
        for i in range(4):
            k=sm(t,.116+i*.041,.502+i*.053)
            tx=lerp(21+10*i,[46,58,66,69][i],k)
            ty=lerp([21,24,25,19][i],[19,14,6,-4][i],k)
            kx=lerp(tx-2,tx-12,k)
            ky=lerp(5-i*5,[14,9,3,-7][i],k)
            with G():
                # knuckle and nail
                sh=[(6+5*i,8-7.3*i),(kx-13,ky-7,kx-4,ky-7,kx,ky-5.6),
                   (kx+6,ky-5,tx+5,ty-6,tx+4.5,ty-.3),
                   (tx+4.5,ty+6,tx-4.2,ty+6,tx-4.7,ty-.4),(kx-5,ky+5),
                   (kx-7,ky+3,11+5*i,14.5-i*7)]
                P(sh,L(3,-17,2,13,"ffd999","ffb583","ec8c6c"))
                with clipped(sh):
                    wash(kx,ky,17,12,"ffd986cf")
                    wash(tx,ty,10,13,"ec68549b")
                line([sh[1][-2:]]+sh[2:],"79293b",1.28)
                if i==3:line(sh[:2],"79293b",1.34)
                E(tx-.24,ty-.81,2.7,3.59,"ffdb9e","cf6655",.54,r=-.91*k)
                line([(kx-3,ky-4),(kx-.4,ky-4,kx-.1,ky-2)],"d76753",.9)
                wash(kx,ky,5,4,"ee645634")
        line("M-2 -7 Q10 -10 19 -12 M-1 0 Q6 0 12 -4","c4554646",.73)
        sleeve(-122,-44,-12,1,30,23,False,cuff=True,squeeze=1-v)
    sun(1597,211,1)
    airport_dust(16.25+t,.7)
def running(t):
    with G(59+t*1662,-244,1.41):
        for x in [-2380,-460,1460]:
            with G(x,0):
                door_base(1.8)
                doors(2)
    d.blur(15)
    tau=t+17.5-impact
    p=(tau+.04)/.405*2*pi
    run=cos(p)
    reach=sm(t,.23,1.35)
    with G(1291-197*t,628+51*run-69*reach,3.04-.59*t,-.039*sin(p*.5)):
        a=(6,20)
        arm(a,*swing(tau,a,True),False,.24*(1-reach),.53,-1,True)
        body(a,(80-17*reach,277),False)
        with G(-44-24*(1-reach),-86+5*sin(p),-.365,-.094+.123*reach+.043*sin(p),.365):
            profile(False,.98*pulse(t,.43,.046),1,1.11+.35*cos(p-1.41))
        a=(13,36)
        arm(a,*swing(tau,a),False,.5*(1-reach),.24+.41*reach,-1)
    def wipe():
        extra(3880*t-2533,1991,2.62,1.45*t,3,False,False,True)
    d.layer(25,wipe)
    sun(88+t*233,291+53*t,1.24)
    airport_dust(17.5+t,.56)
def two(t,last=False):
    event=t+(31.25 if last else 19)
    T=event-impact
    if last:
        z=1.04-.48*sm(t,-1.35,5.42)
        center=(962+104*sm(t,0,5.11),492-98*sm(t,0,4.71))
        theta=.017*sm(t,0,5)
    else:
        z=.88+.76*sm(t,-.16,3.87)
        center=(1141-189*sm(t,-.5,2.15)+18*sin(t*3),539-231*sm(t,.41,3.68)+16*pulse(T,.17,.21))
        theta=-.016+.029*sm(t,-.1,2.79)+.013*pulse(T,.14,.21)
    with lens(*center,z,theta):
        windows(event)
        if last:
            sign(671,-296,.83)
            schedule(2250,87,1.19)
            traffic(t+3.2)
            traffic(t+16)
        else: traffic(t+.47)
        d.blur(2.4 if last else 2+2*t)
        if last:
            # unattended luggage
            with G(2187,1029,1,0,-.82):
                d.layer(6,lambda:roller(0,0,1.06,'347380'),.24)
            wash(2221,1024,332,31,'2f2345c3')
            roller(2187,1025,1.08,'367784',True)
        with G(0,1950,1,0,-1):
            d.layer(3.6,lambda:hug(T),.22)
        for x,y in [(759,973),(903,973),(1040+590*max(0,-T),973),(1174+590*max(0,-T),973)]:
            if T<-.15 and x<940:x+=min(0,128*(T+.39))
            wash(x,y,149,15,'211735be')
        for x in [835+128*min(0,T+.29),1123+590*max(0,-T)]:
            w=141+71*sm(T,.27,-.45)
            wash(x-81,1248,w,440,'38153468',.27)
            wash(x,981,w,40,'21133bb8')
        d.backlit(lambda:hug(T),.91)
        # light leaks between them, then rims their silhouettes
        X=1155+28*sin(t*2)
        if not last:
            sun(1160+77*sin(t*2.27),157,.27+.54*pulse(T,-.44,.38))
        else:sun(1193,303,.48+.12*t)
        wash(1084,290,417,698,'ffa34c26')
    if last:
        def closepass():
            extra(-644+861*t,1530,1.87,t*1.58,0,False,True,True)
        d.layer(22,closepass)
    airport_dust(event,.89,127)
def closeup(t,dad=False):
    if dad:
        with G(-233,264,1.32):windows(26.75+t)
    else:
        with G(-413,-219,1.41):door_base(1.4)
    d.blur(26)
    bokeh(t,1610 if not dad else 342,241,1.17)
    k=t*2.26-.47
    sc=1.046+.12*sm(t,0,4.55)
    with lens(972+41*sin(k),524+22*cos(k)+13*sin(t*4.51),sc,.021*sin(k)+.016*sin(2.08*t)):
        with G(1920 if dad else 0,0,-1 if dad else 1,0,1):over(t,dad)
    if dad:
        sun(1066+48*sin(k),-72,1.28)
        wash(35,69,748,619,'ffb55751')
    else:
        sun(842+73*sin(k),-85,1.33)
        wash(1783,153,562,483,'feaa4d47')
    airport_dust(t+22.5,.75,44)
def last(t):return two(t,True)
def reverse(t):return closeup(t,True)
scenes=[waiting,photo,arrivals,his_eyes,her_eyes,release,running,two,closeup,reverse,last]
@functools.lru_cache(4)
def paper(W,H):
    r=np.random.RandomState(719)
    tex=np.zeros((H,W),np.float32)
    for i,s in [(1,1.52),(2,.97),(5,.73),(14,.64),(32,.73),(97,1.07)]:
        tex+=cv2.resize(r.normal(0,s,(H//i,W//i)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC)
    xx,yy=np.meshgrid(np.linspace(-1,1,W,dtype=np.float32),np.linspace(-1,1,H,dtype=np.float32))
    vignette=1-.072*(xx**2+yy**2)**1.7
    return cv2.merge([tex]*3),cv2.merge([vignette]*3)
def grade(a,t):
    H,W=a.shape[:2]
    texture,vi=paper(W,H)
    small=cv2.resize(a,(320,180),interpolation=cv2.INTER_AREA)
    # halation
    b=cv2.cvtColor(small,cv2.COLOR_BGR2GRAY)
    p=cv2.subtract(b,167)
    p=cv2.GaussianBlur(p,(0,0),3.2)
    p=cv2.merge([p*.24,p*.26,p*.31]).astype('float32')
    flare=cv2.resize(p,(W,H),interpolation=cv2.INTER_LINEAR)
    a=cv2.GaussianBlur(a,(3,3),.49*W/1920).astype(np.float32)
    a=(a+flare)*vi+texture
    rng=np.random.RandomState(int(t*24)+814)
    grain=rng.normal(0,1.48,(H,W)).astype('float32')
    a+=cv2.merge([grain]*3)
    a*=sm(t,-.02,.61)*sm(t,36.58,35.21)
    return cv2.convertScaleAbs(a)
def render(frame,W=1920,post=True):
    T=frame/FPS
    shot=max(i for i,cut in enumerate(CUTS[:-1]) if T>=cut)
    d.init(W)
    scenes[shot](T-CUTS[shot])
    a=d.frame()
    # temporal samples through a short shutter
    if W>=1920 and (396<=frame<417 or 421<=frame<455 or 457<=frame<=501 or 154<=frame<=163):
        for offset in (-.119,.119):
            d.init(W)
            scenes[shot](T-CUTS[shot]+offset/FPS)
            a=cv2.addWeighted(a,.69 if offset<0 else .765,d.frame(),.31 if offset<0 else .235,0)
    return grade(a,T) if post else a
def export(args):
    n,w,folder=args
    a=render(n,w)
    cv2.imwrite(f'{folder}/f{n:04d}.jpg',a,[cv2.IMWRITE_JPEG_QUALITY,98])
    return n
if __name__=='__main__':
    folder=sys.argv[1]
    w=int(sys.argv[2])
    ids=[]
    for a in sys.argv[3:]:
        if ':' in a:ids.extend(range(*map(int,a.split(':'))))
        else:ids.append(int(round(float(a)*FPS)))
    t=time.time()
    with multiprocessing.get_context('spawn').Pool(int(os.getenv("JOBS",9))) as pool:
        for i,s in enumerate(pool.imap_unordered(export,[(n,w,folder) for n in ids])):
            if i%30==0:print(i,s,time.time()-t,flush=True)
    print('elapsed:',time.time()-t)
