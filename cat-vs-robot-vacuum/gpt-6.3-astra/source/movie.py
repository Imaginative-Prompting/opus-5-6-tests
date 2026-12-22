import ctypes
from ink import *
from house import *
import machine as M
import cat as C
from machine import bot,light,claw,arm,red
FPS=24
scenes=[]
def shot(frames):
    def reg(f):
        scenes.append((f,frames))
        return f
    return reg
def times():
    count=0
    for j,(func,n) in enumerate(scenes):
        print('%2d %4d %5.2f %4d %s'%(j,count,count/FPS,n,func.__name__))
        count+=n
    print(count,count/FPS)
def setmood(d):
    global grade
    grade=d
def focus(x,y,z=1,r=0,X=800,Y=450):
    a,b=rot((x*z,y*z),r)
    return g(X-a,Y-b,r,z)
def tremor(t,start,size=22,rate=9):
    d=(t-start)
    return (sin(d*97+2)*size*exp(-rate*d),-cos(d*69)*size*1.36*exp(-rate*d)) if d>=0 else (0,0)
def zoomblur(z=.04,x=800,y=450):
    if z<.002:return
    arr=pixels()
    h,w=len(arr),len(arr[0])
    blur=None
    for i in range(5):
        a=1+z*i/5
        mat=np.float32([[a,0,x*w/1600*(1-a)],[0,a,y*h/900*(1-a)]])
        q=cv2.warpAffine(arr,mat,(w,h))
        blur=q if blur is None else cv2.addWeighted(q,1/(i+1),blur,i/(i+1),0)
    arr[:]=cv2.addWeighted(arr,.52,blur,.48,0)
    import ink
    ink.surf.mark_dirty()
def wash(col,alpha=.4):
    paint(fade(col,alpha))
def dim():
    wash('26183b',.35)
def flicker(t,hits):
    for m in hits:
        if m<=t<m+.048:wash('fff3c0',.3)
def glint(x,y,r=20,s=1):
    shade(x,y,r*2.1,r*2.1,'fff7a1',.57)
    spark(x,y,r,'fffce2',.14,s)
def rays(x,y,t,strength=1,crimson=False):
    r=setrnd(366)
    with g(x,y,0,1,.67):
        for j in range(153):
            a=r.random()*T
            d=(500+r.random()*900+t*r.uniform(500,2107))%1420
            if d<490:continue
            l=r.uniform(63,592)
            w=r.uniform(.002,.012)
            path([vec(a,d),vec(a+w,d+l),vec(a-w*.53,d+l*.97)],fade('ff5132' if crimson else 'fff5bc',r.uniform(.04,.54)*strength))
def blast(x,y,t,r=410,dust=False):
    if t<0 or t>.73:return
    R=setrnd(412)
    k=S(t,.68,.14)
    if t<.26:
        with g(x,y):
            for i in range(32):
                a=R.random()*T
                h=R.uniform(.001,.056)
                l=R.uniform(.26,1.2)*r*(.52+4*t)
                path([vec(a,l*t*3.8),vec(a+h,l*.64),vec(a,l),vec(a-h*.75,l*.5)],fade(R.choice(['ffe573','ff7228','fff4b3']),k*S(t,.24,.07)))
            light(0,0,301,S(t,.19,0),'ffd12a')
    if dust:
        for i in range(15):
            xx=x+R.uniform(-r,r)*(t+.25)
            yy=y-R.uniform(.04,.45)*r*(t+.38)
            rad=R.uniform(.12,.43)*r*(.2+t)
            dot(xx,yy,rad,fade('ffdd95',k*.7))
    for i in range(61):
        a=R.random()*T
        z=R.uniform(.3,1.7)*r
        pos=polar((x,y+1018*t*t),a,z*t*1.84)
        l=R.uniform(3,12)*k
        with g(*pos,a+t):
            path([(-l*(4 if i%2 else 1.1),0),(0,-l*.32),(l,0),(0,l*.43)],fade('fff8c3' if i%4 else 'ff8626',k))
def face(t,y=-70,**opts):
    with g(0,y):
        el(0,163,103,154,C.fur(20,199),ink,4)
        path([(-64,33),(-69,106,-27,145,-15,194),(-2,174),(5,206),(13,172),(24,185),(40,118,64,114,58,38)],grad(0,56,1,161,'ce816c',cream))
        with g(0,91,s=1.21):
            C.collar((0,0),0,t)
        C.head(t=t,**opts)
def fg(x,y,a=0,s=1):
    with g(x,y,a,s):
        for i in range(9):
            with g(a=i*.38-1):
                path([(0,0),(-17,-5,-69,-107,-3,-207),(71,-111,41,-21,0,0)],'243044' if i%3 else '245357')
                flick([(0,0),(13,-79),(7,-128),(-1,-184)],'376660',4)
def spot(t,f):
    return bump(t,f,f+.0833,f+.18)
@shot(108)
def hello(t,f,d):
    z=.634+.346*smooth(d)
    # allows a lingering hesitation between the first and second approaches
    p= k(t,0,-2.91,1.4,-1.59,1.84,-1.53,2.21,-1.52,4.01,.04,4.6,.04)
    x=706+315*(p-.04)
    al=S(t,1.12,1.49)-S(t,2.29,2.91)
    with focus(469+305*smooth(d),-375+114*d,z):
        room(-42,0)
        blur(1.2+2*d)
        bot(t,1157,16,turn=-pi,p=.217,on=0)
        blur(.2+2.1*al)
        with g(x,0):
            C.stand(t,phase=p,yaw=.95-.27*al-.17*S(t,3.59,4),pitch=.16+.2*S(t,3,4),tilt=-.13*al,nod=-al,pupil=.46+.15*al,gaze=(.97,.44),twitch=(-.18*spot(t,1.6),.3*spot(t,1.79)),blink=spot(t,2.33),reach=.24*S(t,3,4))
        fg(-676-315*d,78,.3,3.2)
        fg(1740+100*d,488,-.8,2.6)
    mote(t,210*d,sz=.7)
@shot(61)
def hello_close(t,f,d):
    z=2.31+.46*S(t,.15,2.6)
    with focus(0,0,z):
        room(758,433)
        blur(17)
        with g(-41+40*S(t,0,.92)-16*S(t,1.5,1.78),k(t,0,4,.77,-31,1.33,-32,1.65,-7,2.18,-13,2.6,12)):
            face(t,0,yaw=k(t,0,.256,.69,.05,1.26,.04,1.58,-.06,2.38,.06),pitch=.25+.14*d,tilt=k(t,0,-.09,.52,-.18,1.16,-.185,1.47,.31,1.68,.245,2.11,.25,2.59,.13),pupil=.69+.14*S(t,.51,1.15),gaze=(k(t,0,.23,.47,.23,.55,-.43,1.11,-.43,1.2,.22,1.93,.19,2.02,0),.79),twitch=(-.39*spot(t,.39),.24*spot(t,1.79)),blink=bump(t,.8,1,1.17),mouth=.22*bump(t,1.33,1.51,1.79))
        with g(13,203,s=1.46):M.disk(-pi,p=.23,on=0)
    mote(t+4,sz=1.28)
@shot(58)
def sniff(t,f,d):
    y=k(t,0,0,.84,.822,1,.71,1.25,.845,1.4,.748,1.71,.84,1.88,.84,2.4,.4)
    with focus(954+27*d,-201+26*d,2.03+.265*d,.021):
        room(-486,-5)
        blur(16)
        bot(t,1157,16,turn=-pi,p=.217,on=0)
        with g(718+21*y,0):
            C.stand(t,reach=y,yaw=.96,pitch=.238+.11*y,nod=-.69,blink=k(t,0,0,.61,0,.95,.65,1.36,.42,1.78,.95,2.22,0),sniff=2.9*sin(16*t),pupil=.52,gaze=(.96,.81),twitch=(.31*spot(t,1.23),0))
    mote(t+7,sz=.85)
@shot(46)
def power(t,f,d):
    hit=bump(t,1.06,1.19,1.32)
    on=S(t,1.16,1.24)
    with focus(-32,-8,2.52+.31*d,-.184):
        room(-865,228);blur(21)
        with g(0,63,s=1.45):
            M.disk(-pi,.735,0,0,on,hit)
        p=k(t,0,(-386,-229),.51,(-124,-144),.96,(-61,-116),1.023,(-61,-124),1.17,(-37,15),1.29,(-36,14),1.49,(-151,-172),1.93,(-452,-261))
        shade(p[0]+18,36,108,57,ink,.29*S(t,.23,.88)*S(t,1.61,1.28))
        with g(*p,k(t,0,.66,1,.09,1.24,.03,1.6,.95),1.85):
            tube([(-227,-56),(-132,-47),(-16,-9)],[39,28,21],C.fur(-87,117),ink,3)
            C.paw(0,0)
        if on:shade(0,26,134,68,'7afefb',on*S(t,1.88,1.23)*.39)
    mote(t+11)
@shot(51)
def pivot(t,f,d):
    u=S(t,.48,1.68)
    p=bump(t,.47,.91,2.69)
    with focus(890+113*d,-208,1.244+.345*d,-.031*d):
        room(126,0);blur(4.3)
        # paw tucks up
        with g(706,0):
            C.stand(t,offset=-44*p,nod=.28-p,reach=.16-p*.07,yaw=.875,pitch=.235+.23*p,raiseP=k(t,0,(133,-151,.8),.65,(97,-130,.94),1.08,(19,-124,1.39),1.88,(-19,-17,0)),pupil=.51+.17*p,gaze=(1,.51),lift=1-.32*u,twitch=(-.3*p,.21*spot(t,.31)))
        bot(t,1157-21*u,16,turn=-pi+u*(pi-.86)+.069*spot(t,1.57),p=.217,spin=u,roll=sin(T*u)*.03)
    mote(t,132*d)
@shot(35)
def hostile(t,f,d):
    r=S(t,.47,.55);setmood(.55*r)
    x=3*sin(t*27)*bump(t,.41,.53,.76)
    with focus(0,0,6.6+1.18*d+1.79*S(t,.46,.65)):
        with g(0,-23):
            M.disk(0,.14,r,S(t,.37,.78),1)
        light(0,x,73,r,'ff1109')
        if r>0:
            el(0,x,163,1.2,fade('ff2014',.68*r))
            el(0,x,108,.28,fade('ffb473',.94*r))
            dot(0,0,3.2,'fff9c8')
    if .458<=t<.542:wash('ffbf7d',.32)
@shot(28)
def eyes(t,f,d):
    setmood(.46)
    p=S(t,.23,.46)
    with focus(0,0,4.76+.43*d+1.19*p,-.026):
        C.head(0,0,yaw=.06,pupil=.36+.64*p,flat=p*.7,gaze=(.09,.14),danger=.26*S(t,.71,1.03),t=t,red=1)
    zoomblur(.064*spot(t,.19))
@shot(23)
def stomp(t,f,d):
    setmood(.68)
    a=.31
    with g(*tremor(t,a,36)):
        with focus(236,-80,2.29+.12*d,.092):
            room(-1423,0);dim();blur(8)
            h=k(t,0,5,.22,24,.28,115,.43,164,.64,133,1,196)
            bot(t,0,0,h,turn=-.62,p=.1,rage=1)
            blast(259,0,t-a,240,True)
    flicker(t,[.333])
@shot(56)
def awake(t,f,d):
    setmood(.83)
    z=1.91-.88*S(t,0,1.46)
    a=S(t,.71,1.48)
    with g(*add(tremor(t,.67),tremor(t,1.49,34))):
        with focus(0,-249-140*d,z,-.102+.19*d):
            room(-1234,0)
            dim();blur(5.5)
            h=k(t,0,165,.28,181,.61,437,.74,394,1.38,379,1.58,398,2.4,368)
            R=k(t,.65,0,1,.29,1.12,.26,1.46,1.12,1.67,.98,2.3,1)
            hh=[((i*(154+316*R),-21-175*R+32*sin(6*t+i)),S(t,1.52,1.83),(-pi+.46 if i<0 else -.46)+i*.45*sin(5*t)) for i in [-1,1]]
            bot(t,0,0,h,turn=.09*sin(6*t),p=.062,rage=1,roll=.083*sin(6*t),arms=a,hands=hh,legwide=1.21)
            light(0,-h-60,177,1)
        rays(800,422,t,bump(t,1.14,1.47,1.79))
    zoomblur(.084*(spot(t,.51)+spot(t,1.36)))
@shot(19)
def steel(t,f,d):
    setmood(1)
    with g(*add(tremor(t,.27),tremor(t,.59))):
        with focus(31,0,3.04+.64*d,.26*d-.13):
            room(-1187,518);dim();blur(14)
            arm((-520,344),(-33,25),1,k(t,0,1,.2,1,.25,0,.42,.82,.54,.82,.584,0,.83,.51),-1,-.36+.13*d,-75)
            for j in [.25,.584]:
                blast(111,-26,t-j,104)
            glint(109,-22,19*bump(t,.53,.68,.81)+.1,1.5)
    flicker(t,[.25,.584])
def dashcat(t,p,jump=0,yaw=0,pupil=.77):
    p=p%1
    b=sin(p*T)
    if jump==0:ground(0,0,161,36)
    with g(0,-jump):
        # foreshortened rear
        C.tail((0,-204),t,custom=[(0,-204),(-40,-297),(149*sin(4*t),-408),(140*sin(4*t+.5),-331+28*b)])
        el(0,-187,99,124,C.fur(-286,203),ink,3)
        for i in [-1,1]:
            a=(p+i*.08)%1
            C.hind((i*56,-194),(87*i,-75+57*cos((a-.34)*T),.32*i),True)
        el(0,-173-14*b,87,100,C.fur(-216,161),ink,4)
        el(0,-168-14*b,54,73,cream)
        for i in [-1,1]:
            p1=(p+i*.071)%1
            f1=cos(p1*T)
            h=-94+76*f1
            x=i*(66+17*b)
            limb=[(i*46,-181-14*b),(i*68,-114+36*f1),(x,h)]
            C.limb(limb,[28,24,20])
            C.paw(x-i*3,h,.016,False,f1<-.15,scale=1+.15*f1)
        C.collar((0,-169-13*b),-.067*b,t,-.16*b)
        C.head(7*cos(p*T),-230-24*b,yaw=yaw,pitch=-.04+.11*b,tilt=-.083*cos(p*T),gaze=(0,0),flat=.81,pupil=pupil,t=t,danger=.27,scale=1.06)
def shards(x,y,t,n=22,scale=1,reach=365,seed=17,gravity=1160,cutoff=0,cold=False):
    if t<0:return
    R=setrnd(seed)
    for i in range(n):
        a=R.uniform(-pi,0)
        v=R.uniform(reach*.4,reach*1.86)
        sp=R.uniform(-11,11)
        hue=R.choice(['8fd5ed','effbff','3c75a1','fffad2'] if cold else [cream,'e4a953','883033','e68344'])
        w=R.uniform(4,23)*scale
        p=0
        dt=t
        jx,jy=vec(a,v)
        px,py=x,y
        for j in range(4):
            stop=(-jy+sqrt(max(0,jy*jy+4*gravity*(cutoff-py))))/(2*gravity)
            d=min(stop,dt)
            px+=jx*d
            py+=d*(jy+d*gravity)
            if dt<=stop:break
            jy=-(jy+2*gravity*d)*.36
            dt-=stop
            jx*=.51
            p+=stop
        with g(px,py,sp*(p+d)):
            path([(-w,0),(w*.38,-w*R.random()),(w*.8,w*.33)],hue,wdark,1.6)
def trails(t,dir=1,z=1):
    r=setrnd(241)
    for i in range(34):
        y=r.random()*900;x=(r.uniform(0,2000)+t*dir*r.uniform(3000,4400))%2000-200
        l=r.uniform(63,601)*dir;w=r.uniform(.6,8)
        if abs(y-450)<224:w*=.31
        path([(x,y),(x-l,y+w*.54),(x-27*dir,y+w)],fade(sunlit,r.uniform(.03,.5)*z))
@shot(45)
def sidestep(t,f,d):
    setmood(.67)
    smack=1.29166
    with g(*tremor(t,smack,43)):
        with focus(234-320*S(t,.94,1.85),-311,.96-.16*S(t,.29,1.29),.029-.08*d):
            room(108,24)
            dim();blur(3)
            h=393+32*sin(6*t)
            x=642-104*S(t,.61,1.28)
            op=S(t,.56,.88)-S(t,1.176,1.32)
            b=k(t,0,(-316,-131),.58,(-287,-148),1.03,(-147,-307),1.098,(-174,-299),smack,(-575,323),1.44,(-602,309),1.8,(-441,155))
            bot(t,x,0,h,-.845,.08,1,arms=1,roll=-.126*sin(t*7),hands=[(b,op,k(t,.84,-2.8,1.1,-3.1,smack,-4,1.64,-3.4)),None])
            # arched, frizzed silhouette
            arch=S(t,0,.23)
            J=S(t,.973,1.439)
            xx=-92*S(t,.073,.25)-56*S(t,.41,.57)-331*J
            yy=-42*spot(t,.079)-25*spot(t,.39)-240*sin(J*pi)
            if t<1.026:
                with g(xx,yy):
                    C.stand(t,yaw=.86-.61*S(t,.965,1.17),pitch=-.42+.38*J,pupil=.88,lift=1-.25*arch,puff=arch,arch=91*arch-59*J,flat=arch*.92,mouth=.86*bump(t,.19,.56,.88),hiss=True,twitch=(.1,-.19),danger=.72*arch,shadow=False,raiseP=(-46,-17-86*J,.98*J),offset=-43*arch)
                ground(xx-126,1,294,21)
            elif t<1.436:
                r=t*24
                side=1 if r<29.5 else -1
                # the cat twists through an arcing hop, with the hind legs following the shoulders
                root=k(r,24,-209,27,-296,30,-426,33,-617,35,-818)
                up=-164*sat(1-((r-29.1)/5.36)**2)
                u=S(r,24,29.5)-S(r,29.5,35.2)
                H=k(r,24,-269,27,-272,29,-242,31,-235,35,-232)
                ground(root-side*91,0,263-u*98,29)
                with g(root,up,0,side,1):
                    rump=(-234+203*u,H-4+29*u)
                    tr=off(rump,-43,-24)
                    curl=[tr,off(tr,-159+132*u,-74),off(tr,-129+117*u,-223),off(tr,-87+55*u,-279+39*u)]
                    C.body(t,rump,(0,H+25),(84-79*u,H-67+31*u),
                           [(rump[0]+29,-23-69*u,.41*u),(rump[0]-42,-28-56*u,.71*u)],
                           [(31,-34-81*u,.41*u),(-24,-31-93*u,1.21*u)],
                           tailcurve=curl,arch=67-64*u,puff=.82-.41*u,swing=.73*u,yaw=.87*(1-u)+side*.09,pitch=-.16+.32*u,flat=.79,pupil=.88,gaze=(.9-.72*u,.16),danger=.45)
            else:
                with g(-773-2404*(t-1.436),0,0,-1,1):
                    C.run(t,(t-1.436)*2.44+.225,yaw=.68+.26*S(t,1.415,1.55))
            if 1.13<t<1.4:
                for j in [0,17,53]:
                    flick([off(b,x-73+j,-h+25),(-22,-192),(181,-610),(427,-708)],fade('fff49e',.58*S(t,1.39,1.19)),15)
            B=(x-645,0)
            blast(*B,t-smack,466,True)
            shards(*B,t-smack)
        if f in (28,29,30,31):rays(609,541,t,.51)
    flicker(t,[smack])
@shot(58)
def chase(t,f,d):
    setmood(.55)
    times=(.42,1.12,1.99)
    j=min(times,key=lambda a:abs(t-a))
    X=k(t,0,561,.26,537,.66,411,1.01,472,1.45,339,1.79,488,2.41,387)
    p=t*2.53+.09
    with g(*tremor(t,j,28)):
        z=.899+.118*sin(t*3.28-.27)
        with focus(802,-258,z,.063*cos(t*4)):
            room(-1224+t*2056,6)
            dim();blur(3.1)
            # wall rush
            ar=pixels()
            ar[:]=cv2.blur(ar,(max(4,int(ar.shape[1]*.019)),1))
            import ink
            ink.surf.mark_dirty()
            dx=1364+87*cos(5.5*t)
            height=363+42*sin(2*p*T)
            V=t-j
            ts=S(V,-.196,.016)-S(V,.036,.262)
            hands=[((-285-(dx-X-837)*ts,-94+(height+44)*ts),1-ts,pi-.93*ts),((306-211*ts,-182+63*cos(t*9)),.72,-1.42)]
            bot(t,dx,1,height,-.82,.096,1,arms=1,hands=hands,step=p*.87,roll=-.162+.062*sin(5*p))
            if V>=0:
                coord=X+459+max(0,V)*2510
                blast(coord,0,V,327,True)
                shards(coord,0,V,17)
            # cat run
            with g(X,0,0,-1,1):
                C.run(t,p,yaw=.88-.49*bump(t,.42,.71,.93),gaze=(1-2*bump(t,.47,.69,.87),-.21),flat=.97)
            for i in [0,1]:
                # foreground wipe
                fx=-4753+4133*t+i*2705
                if -1115<fx<2800:fg(fx,528,-.17,2.84)
        trails(t)
    flicker(t,times)
@shot(36)
def rush(t,f,d):
    setmood(.62)
    with g(800,378,-.096+.175*d):
        walls()
        floorboards(0,0,-310)
        window(0,-64,875,903)
        for i in [-1,1]:
            with g(0,0,0,i,1):
                path([(261,-1174),(234,61),(2103,982),(2311,-1483)],grad(289,0,1147,0,'286570','193148'))
                path([(235,26),(1836,534),(1842,878),(234,62)],wdark)
                for j in range(7):
                    z=1/(.13+((j/7-1.07*t)%1))
                    with g(175*z,-32*z,0,z,z,sk=-.047):
                        path([(0,42),(4,-143),(59,-167),(56,57)],'eca668',m,4)
                        path([(9,36),(12,-135),(50,-151),(47,48)],swatches[j])
                for j in range(4):
                    seg((115*j-168,0),(1344*j-1680,900),fade(m,.42),4)
        dim();blur(6.4)
        q=t*2.51
        with g(101*sin(7*t+1),231+78*d,s=.67+.45*d):
            bot(t,0,0,340+24*sin(12*t),0,.074,1,arms=1,roll=.136*sin(t*10),hands=[((-348,-16+228*sin(9*t)),.68,2.42),((381,-8-214*sin(9*t)),.97,1.11)],step=q)
        with g(-26+145*sin(7*t),375+92*d,s=1.1+.43*d+.77*S(t,1.14,1.48)):
            dashcat(t,q,jump=142*S(t,1.17,1.5),yaw=-.09-.24*S(t,.96,1.24))
    rays(821,374,t,.87)
    zoomblur(.02+.093*S(t,1,1.46))
def soaring(t,p,stretch=0,danger=.1,drop=False):
    # origin: shoulder
    hv=sin(pi*p)
    hf=[(-397+32*i+136*stretch,86+83*i+18*stretch,1.14)for i in [-1,1]]
    ff=[(213+35*i-54*stretch,38+71*i+106*stretch,.018+i*.32)for i in [-1,1]]
    C.body(t,(-244-42*hv,23+39*hv),(0,0),(111,-51),hf,ff,arch=9+41*stretch,lift=.1+.22*p,swing=1.36,flat=.86,gaze=(.94,-.21),yaw=.96,pitch=-.196,danger=danger)
@shot(46)
def leap(t,f,d):
    setmood(.53)
    h=S(t,.294,.924)
    # top left. y -670
    with g(*tremor(t,.969,18)):
        with focus(211-751*S(t,.414,1.65),-404-356*S(t,.34,1.04),.757+.23*d,-.053):
            room(1095,13,props=False)
            dim();blur(4)
            console(-1420,0)
            plant(-1325,-670,.88,99,"358177")
            frame(-1096,-670,254,330,-.08)
            if t<.22:
                with g(1536-2861*t,0,0,-1,1):
                    C.run(t,.459+t*2.48)
            elif t<.973:
                u=sat((t-.341)/.632)
                X=660-1007*u + 187*S(t,.341,.197)
                H=k(t,.215,-171,.289,-196,.341,-286)+(-611*u-201*sin(pi*u))
                ground(X,0,238,25)
                with g(X,0,0,-1,1):
                    a=S(t,.23,.441)
                    land=S(u,.62,1)
                    hip=(-197+19*a-121*land,H+17+135*a-182*land)
                    shoulder=(0,H)
                    neck=(111-42*a+43*land,H-29-76*a+63*land)
                    # flex, load, spring with the leading feet reaching the ledge
                    backlegs=[];hands=[]
                    for i in [0,1]:
                        foot=(-152-59*i-265*S(t,.31,.56)+189*land, min(-17,H+328-144*land-10*i),1.51*S(t,.36,.51)-.89*land)
                        fore=(19-29*i+215*S(t,.215,.437)+6*i-126*land,min(-17,H+158-148*S(t,.22,.415)-52*i+183*land),-.58*S(t,.22,.437)+.76*land)
                        backlegs.append(foot)
                        hands.append(fore)
                    C.body(t,hip,shoulder,neck,backlegs,hands,arch=41-19*a+11*land,lift=.19+.26*land,flat=.72,gaze=(.94,-.56+.89*land),yaw=.94,pitch=-.12-.25*a+.45*land,pupil=.81,swing=.61-.72*land)
            else:
                u=t-.973
                # lands sliding left behind fragile goods
                with g(-326-397*(1-exp(-6*u)),-670,0,-1,1):
                    C.stand(t,yaw=k(u,0,.99,.17,.83,.46,-.035,.63,-.65,.98,-.85),pitch=k(u,0,.22,.25,.14,.46,-.06,.75,-.176),flat=.64,pupil=.8,lift=.27+.54*u,crouch=k(u,0,.05,.096,.82,.34,.21,.84,.63),offset=-30*S(u,.079,.36),gaze=(-1,.53))
            u=max(0,t-.92)
            with g(-163+643*u,-670+1963*u*u-419*u,4.65*u):
                plant(s=.62)
            v=max(0,t-1.009)
            frame(-354+826*v,-669-388*v+2218*v*v,146,176,-6*v,1)
            vase(-545,-670,1)
            if t>.946:blast(-181,-665,t-.946,169)
            for j in range(6):
                u=max(0,t-1.061-.044*(5-j))
                book(-924+j*34-435*u,-670+1132*u*u-341*u,41,198,swatches[j],-.18-u*6)
        if d<.51:trails(t,1,.3)
    zoomblur(.053*spot(t,.856))
@shot(33)
def incoming(t,f,d):
    setmood(.58)
    with g(*add(tremor(t,.392,26),tremor(t,.687,31))):
        with focus(0,-382+49*d,1.34+.26*d,.12-.19*d):
            room(-17,6)
            dim();blur(6)
            H=k(t,0,421,.39,389,.52,292,.68,338,.77,166,.94,261,1.39,334)
            bot(t,63,0,H,-.353,.18,1,arms=1,step=None,roll=.109*sin(13*t))
            if t<.413:frame(-365+956*t,-1102+1254*t+644*t*t,220,187,7*t,1)
            else:
                u=t-.404
                frame(58+604*u,-431-304*u+1592*u*u,204,163,2.89+8*u)
                blast(-17,-465,u,287);shards(-14,-459,u,17)
            if t<.71:
                with g(-289+357*t,-1104+1266*t*t,6*t):
                    plant(s=1.03)
            else:
                blast(4,-418,t-.695,312,True)
                shards(4,-424,t-.692,39,1.32)
                for j in range(13):
                    u=t-.686
                    R=setrnd(j)
                    stem(R.uniform(-657,780)*u,-391-R.uniform(94,623)*u+1256*u*u,2+j*7*u,.86,j%6)
            if t>1.03:
                light(-4,-335,225,1)
    flicker(t,[.4166,.708])
def highwall(x=0):
    with g(x,790):
        walls()
        window(105,-362,1065,1967)
        frame(-1103,-941,621,782,theme=1)
        plant(-1884,-134,3.9)
        vine(-658,-1810,.37,2.9)
        vine(-731,-1791,.129,2.49)
        shade(114,-1461,1056,1588,'ffe699',.4)
def top():
    box(-2077,0,2077,977,grad(0,0,0,263,'b95031','6a2f39'),m,4)
    for i in range(94):box(-26-i*16,40,7,430,'a9442b',wdark,3)
    box(-2228,0,2233,39,grad(0,0,0,38,'ffe27b','d77833','913429'),wdark,3,7)
    woodgrain(-1305,4,1302,28,68)
    seg((-1827,4),(-2,4),'ffefb0',4)
def slash(pts,w=26,col='fff49f',reverse=False):
    for i in range(3):
        p=[off(v,0,(1 if not reverse else -1)*i*19)for v in pts]
        flick(p,fade(col,.57),w*.65)
        flick(p,sunlit,w*.28)
@shot(47)
def fencing(t,f,d):
    setmood(.6)
    beats=(.417,.875,1.5)
    dt=t-min(beats,key=lambda a:abs(t-a))
    j=beats.index(t-dt) if t-dt in beats else 0
    swing=S(dt,-.115,.014)-S(dt,.036,.195)
    duck=bump(t,0,.197,.4)
    with g(*tremor(dt,.0,17)):
        with focus(-236+57*d,-202+32*d,1.36+.31*d,.132*cos(4*t)):
            highwall(234)
            dim();blur(6)
            top()
            # vase in background
            vase(-684,2,.98)
            P=(-408+64*swing,0)
            with g(*P):
                C.stand(t,crouch=.33+.53*duck-.29*swing,offset=-31+18*swing,yaw=.92,pitch=.08+.28*duck-.32*swing,pupil=.81,blink=duck,flat=.95,lift=.57,puff=.26,danger=.63,mouth=.61*swing,hiss=True,gaze=(1,.046),swing=.09+.3*cos(12*t),hide=True)
            B=k(dt,-.35,(417,-252),-.19,(258,-242),-.125,(-87,-316),-.037,(-48,-242),.04,(-22,-193),.139,(133,-483),.25,(318,-406),.36,(407,-286))
            arm((642,439),B,1,.31+.48*(1-swing),1,pi+.42*sin(9*t),bend=-159)
            with g(*P):
                a=k(dt,-.39,(64,-147,1.05),-.103,(122,-144,.35),-.014,(211,-189,-.27),.04,(223,-273,-.87),.128,(137,-366,-.93),.245,(65,-165,1.1),.388,(72,-151,1.13))
                C.front((5,-159-43*swing),a,claw=swing)
                if -.062<dt<.169:slash([(153,-396),(278,-251),(199,-157),(117,-155)])
                blast(214,-217,dt,258)
        if abs(dt)<.175:rays(831,419,t,.42)
    zoomblur(.072*bump(dt,-.065,.023,.094))
@shot(20)
def bat(t,f,d):
    setmood(.7)
    with g(*tremor(t,.418,31)):
        with focus(0,0,3.6+.67*d,.42-.77*d):
            paint(grad(-181,-36,220,45,'162238','8c1b36','fc511f'))
            rays(0,0,t,1)
            u=k(t,0,233,.28,174,.416,109,.487,168,.83,388)
            arm((475,248),(u,-.49*(u-124)),1,.67,1,pi-.48+.41*d)
            with g(*k(t,0,(-177,91),.21,(-133,84),.393,(-18,38),.47,(31,-39),.76,(-28,-186)),a=-.74+.14*d,s=1.43):
                tube([(-324,-48),(-116,-31),(-9,-7)],[38,27,20],C.fur(-78,136),ink,3)
                C.paw(0,0,pads=True,spread=.86)
            if .37<t<.62:slash([(78,-136),(80,-10),(-83,125),(-161,102)],15)
            blast(12,-13,t-.416,188)
    if f==10:
        paint('fff6d4')
        with g(817,363,-.51,1.74,1):spark(0,0,683,ink)
        rays(766,400,t,1,True)
    else:rays(800,444,t,1)
@shot(40)
def idea(t,f,d):
    setmood(.12)
    u=S(t,.28,.63)
    with focus(-9,-16,2.81+.45*d):
        highwall(631);blur(14)
        face(t,7,yaw=.43-.85*u,pitch=.16+.065*u,tilt=-.18+.19*u,pupil=.73-.27*S(t,1.16,1.32),flat=.87-.82*u,danger=.32-.32*u,blink=spot(t,.271),gaze=(k(t,0,1,.27,1,.42,-1,1.13,-1,1.197,.34),.48),twitch=(.39*spot(t,1.08),-.17*spot(t,1.16)))
        with g(-187,224,s=1.14):vase()
    mote(t)
@shot(32)
def below(t,f,d):
    # steep angle over the edge
    setmood(.46)
    with focus(5,-172,.99+.48*S(t,.27,1.24),.37-.27*d):
        floorboards(-773,347,-1056)
        dim();blur(2)
        for j in range(6):book(-274+j*37,189+8*j,52,193,swatches[j],j*.61)
        shards(-426,-122,1.2,23)
        bot(t,98,134,221+14*sin(t*8),.17,.6,1,roll=.05*sin(t*6),arms=1,hands=[((-433,-34),.26,2.53),((463,35),.29,1.43)])
        light(136,-66,159,.8)
        path([(-1319,-1250),(-503,-783),(-252,581),(-1149,687)],grad(-792,0,-370,-77,'92392c','f38432'),wdark,11)
        with g(-636,86,s=2.51):
            vase()
            el(0,-281,46,20,'427599',cream,7)
        with g(-531,338,s=2.43):
            tube([(-413,-139),(-120,-51),(-6,-8)],[58,31,21],C.fur(),ink,2.8)
            C.paw(0,0)
    mote(t,sz=.54)
@shot(63)
def nudge(t,f,d):
    # hesitation, then one last push
    shove=k(t,0,0,.44,0,.59,54,1.04,54,1.18,112,1.876,112,2.016,158,2.7,214)
    ang1=.063*bump(t,1.1,1.22,1.5)-.043*bump(t,1.25,1.43,1.78)+3.72*max(0,t-2.02)
    with focus(-169+149*S(t,1.69,2.6),-159+243*S(t,2.12,2.62),1.79+.39*d,-.014+.137*S(t,2.1,2.61)):
        highwall(57)
        blur(12)
        top()
        with g(-427,0):
            C.stand(t,yaw=.88,pitch=.3+.14*S(t,1.4,2.06),offset=25+shove*.13,flat=.04,pupil=.54,twitch=(.17*spot(t,1.489),0),gaze=(.97,.8),hide=True,reach=.23+.17*d)
        x=-153+shove
        with g():
            box(-641,-25,641,30);clip()
            ground(min(-34,x),-2,114*S(t,2.47,1.99),11)
        with g(x+296*max(0,t-2.11),1551*max(0,t-2.146)**2-48*sin(ang1),ang1):vase()
        pawX=k(t,0,-373,.47,-298,.59,-244,.87,-281,1.04,-245,1.18,-182,1.57,-229,1.83,-219,2.04,-115,2.34,-141,2.63,-175)
        a=k(t,0,-.32,.43,.12,.61,.05,.87,.42,1.17,.04,1.67,.6,2.04,-.02,2.5,.66)
        C.front((-435,-165),(pawX,-121-17*sin(4*t),a))
    mote(t,sz=.68)
@shot(20)
def plummet(t,f,d):
    setmood(.37)
    with focus(0,0,1,.3-.73*d):
        highwall(-109);blur(9)
        z=.77+.6*d+7.7*d**5
        with g(29-74*d,27-52*d,-.57+d*2.7,z):
            with g(0,131):vase()
            el(0,110,64,21+31*d,'417195',m,3)
            el(0,111,50,12+22*d,cream)
        rays(0,0,t,.83)
    zoomblur(.093*d)
@shot(42)
def porcelain(t,f,d):
    setmood(.72)
    hit=.29166
    u=t-hit
    with g(*tremor(t,hit,64,6)):
        with focus(0,-418+229*S(t,.193,.54),1.13-.22*S(t,.24,.47)+.51*d,-.07+.12*d):
            room(-179,13)
            dim();blur(5)
            H=k(t,0,374,hit,351,.43,34,.56,75,.82,27,1.8,33)
            q=S(t,.27,.531)
            hands=[((i*(476+q*41),-141+166*q),1-q,(-pi if i<0 else 0)+.56*i*(1-q))for i in [-1,1]]
            bot(t,0,0,H,0,.115,1-q*.851,arms=1,roll=.12*sin(t*14)*(1-q),hands=hands)
            if u<0:
                with g(162*u-111,-605+1226*u,.98+3.94*t):vase()
            else:
                R=setrnd(225)
                for j in range(11):
                    v=R.uniform(-917,917)
                    X=v*u
                    Y=-441+1602*u*u-R.uniform(11,693)*u
                    with g(X,Y,6*u+j):
                        path([(-66,-34),(-34,-11),(28,-27),(53,16),(23,46),(-9,24),(-48,21)],grad(-60,0,56,0,'fffaca','76c0e1'),m,3)
                        if j%3:fish(0,-6,.59,'125a8f')
                        else:seg((-51,-14),(26,9),'2c6996',5)
                blast(0,-388,u,607,True)
                shards(0,-435,u,102,1.41,516,67,cold=True)
                shards(0,-466,u,46,1,353,56,cutoff=-32,cold=True)
                if u>.15:
                    with g(7,-H-112,2.84+.21*sin(u*15)*exp(-2*u),.79):
                        path([(-75,9),(-53,-27),(-39,-3),(-2,-22),(19,-7),(72,-17),(54,32),(-37,28)],cream,m,3)
                        fish(s=.68)
        if .27<t<.59:rays(800,387,t,1)
    zoomblur(.095*bump(t,.26,.36,.55))
    if f==7:wash('fffea9',.47)
def beam(x,y,X,Y,t,amt=1):
    col='ff2118'
    seg((x,y),(X,Y),fade(col,.096*amt),23)
    seg((x,y),(X,Y),fade(col,.257*amt),9)
    seg((x,y),(X,Y),fade('ff5036',.48*amt),3)
    light(X,Y,88,amt)
    dot(X,Y,8,fade('ff1d11',amt))
    dot(X,Y,4.5,fade('ffffc6',amt))
@shot(39)
def reboot(t,f,d):
    setmood(.8)
    r=k(t,0,0,.34,0,.41,.5,.465,.04,.54,.83,.64,.04,.742,1,1.8,1)
    s=S(t,.88,1.34)
    with g(*tremor(t,.748,12)):
        with focus(-29,-88-64*s,3.16+.2*d-1.19*s,.13-.21*d):
            room(-138,23)
            dim();blur(7)
            shards(0,-445,2.4+t,119,1.4,536,67,cold=True)
            for i in [-1,1]:
                M.leg((i*76,-66-69*s),(i*(129+63*s),3),.32+.39*s)
            with g(0,-81-69*s):
                M.disk(-.29*s,.13,r,r,r)
                with g(0,-50-261*s,.26-3.12*s,.86):
                    path([(-75,9),(-53,-27),(-39,-3),(-2,-22),(19,-7),(72,-17),(54,32),(-37,28)],cream,m,3)
                    fish(s=.71)
            shards(0,-435,1.97+t,37,1.61,452,72,cutoff=21,cold=True)
            if f>17:
                beam(-54*s,-56-69*s,-913,-147-757*s,t,S(t,.74,.82))
                light(-54*s,-56-69*s,134)
    flicker(t,[.75])
def dotpath(t):
    return k(t,0,(-310,18),.24,(-47,11),.52,(-41,14),.81,(131,11),1.03,(112,8),1.21,(3,7),1.39,(9,9),1.64,(-129,14),1.94,(-115,14),2.17,(281,26))
@shot(52)
def hunt(t,f,d):
    # stalking
    setmood(.32)
    x,y=dotpath(t)
    X,Y=dotpath(t-.093)
    with focus(0,-82,2.39+.78*d,.033-.07*d):
        highwall(717);blur(9)
        with g(0,6):
            face(t,-121+14*sin(t*6.5)+27*S(t,.61,1.25),yaw=sat(X/371,-.42,.43),pitch=.35,tilt=X*.000955,pupil=.4+.58*S(t,.307,.59),danger=.21,flat=.31+.21*S(t,.6,1.47),gaze=(sat(x/113,-.94,.96),.93),twitch=(-.37*spot(t,.31),.38*spot(t,1.267)))
        box(-921,-21,1800,214,grad(0,-20,0,35,'ffb957','bb5834'))
        woodgrain(-361,-21,722,48,51)
        with g(400,27):
            top()
        for i in [-1,1]:
            b=bump(t,.28,.485,.84) if i<0 else bump(t,.87,1.1,1.34)
            with g(i*75-i*b*23,-11-22*b,-.06*i-.25*i*b,i,1):
                C.paw(0,0,spread=.31*b)
        beam(x+.27*(y+470),471,x,y,t)
    mote(t+18)
@shot(28)
def wiggle(t,f,d):
    setmood(.44)
    wig=sin(19*t)
    u=S(t,.927,1.27)
    with focus(-355,-196,1.63+.19*d,-.092):
        highwall(-264);blur(6);dim()
        top()
        with g(-186,0):
            ground(-54,0,265,26)
            C.body(t,(-212+18*wig,-168+11*cos(19*t)),(0,-91-96*u),(84,-116-93*u),[(-210,-17,0),(-266+8*wig,-21-5*wig,.09)],[(48,-17,0),(4,-17,0)],arch=8*sin(t*9),lift=.58+.27*sin(8*t),puff=.12,swing=.15,yaw=.93,pitch=.34-.48*u,gaze=(.94,.54-.51*u),flat=.68,pupil=.98,danger=.21)
        beam(518,-241,-11+398*S(t,.36,.82),2+252*S(t,.33,.69),t,S(t,.93,.58))
@shot(22)
def pounce(t,f,d):
    setmood(.52)
    z=.94+.88*d+2.83*d**4
    with focus(0,0,1,.29*d-.19):
        highwall(-178)
        dim();blur(6)
        with g(841,177+271*d):top()
        with g(0,42-129*sin(pi*d),-.192*d,z):
            C.tail((0,36),t,custom=[(0,26),(-93,14),(-287,-201),(-111,-251)])
            el(0,28,85,122,C.fur(),ink,4)
            for i in [-1,1]:
                x=i*(53+13*d)
                el(39*i,114,38,45,C.fur(63,73),ink,3)
                C.paw(x,137,-.24*i,True,True)
            C.collar((0,61),-.02,t,.26)
            C.head(yaw=.08-.09*d,pitch=.08,tilt=.04*sin(7*t),flat=.86,pupil=.84,danger=.58,gaze=(0,.097),mouth=.21+.46*d,hiss=True,red=.87,t=t)
            for i in [-1,1]:
                x=i*(97+51*d);y=107-137*d
                C.limb([(i*42,93),(i*88,72),(x,y)],[29,27,22])
                with g(x,y,-.86*i,s=1.42+.29*d):
                    C.paw(0,0,pads=True,spread=.78)
    rays(822,438,t,.48+.48*d)
    zoomblur(.036+.085*d)
def feather(x,y,a=0,s=1):
    with g(x,y,a,s):
        path([(0,0),(-22,-9,-14,-39,-6,-43),(0,-36),(0,-50),(11,-73,21,-65,19,-40),(12,-32),(20,-34),(19,-21,9,-1,0,0)],cream,'b87055',1.4)
        flick([(-4,7),(4,-9),(6,-23),(13,-48)],'c79165',2.3)
def snow(t,n=74,origin=0,seed=108):
    R=setrnd(seed)
    for i in range(n):
        x=R.uniform(-190,1866)+96*sin(i+3*t)+84*t
        y=R.uniform(-1115,0)+t*R.uniform(154,506)
        if -134<y<1032:
            feather(x,y,.63*sin(i+t*7)+R.uniform(-1.92,1.92),R.uniform(.17,1.29))
def rider(t,phase=1,attack=0):
    # in disk coordinates, turning and hooking the edge
    p=t*15
    left=sin(p)
    C.body(t,(-42,-181+27*left),(115,-160-22*left),(178,-105-31*left),
        [(-32,-73,.1),(-127+31*left,-71,-.23)],
        [(128+19*left,-31,-.42),(101-65*left,-48+62*left,1.45+left)],
        arch=36,lift=.61+.28*sin(t*8),yaw=.33+.12*left,pitch=.27,flat=.82,pupil=.92,danger=.54,claw=.66,red=.67,gaze=(-.44,1))
@shot(34)
def connect(t,f,d):
    setmood(.68)
    hit=.539
    q=S(t,hit,hit+.103)
    with g(*tremor(t,hit,41)):
        with focus(185+716*S(t,.32,1.48),-536+179*S(t,.26,.891),.71+.47*S(t,.23,1.16),.146-.17*d):
            room(1166-363*S(t,.66,1.27),props=False)
            dim();blur(4)
            shards(254,-341,3,74,1.44,425,65,cold=True)
            H=k(t,0,206,.51,317,.625,118,.82,296,1.4,314)
            X=482+465*S(t,.5,1.48)
            a=.22+.242*sin(14*t)
            bot(t,X,0,H,-.21,.11,1,arms=1,step=t*2,roll=a)
            if t<hit:
                u=t/hit
                with g(-418+997*u,-876+303*u,0):
                    # descending from the top of the sideboard
                    v=S(u,.46,1)
                    hip=(-231+88*v,-171+86*v)
                    fore=[(161+22*i-104*v,139+47*i-43*v,-.2+1.2*v)for i in [-1,1]]
                    backfeet=[(-376+73*i+307*v,-126+66*i+233*v,1.5-1.22*v)for i in [-1,1]]
                    C.body(t,hip,(0,0),(123,20+12*v),backfeet,fore,arch=19+17*v,lift=.71,pupil=.92,flat=.79,swing=.28,yaw=.83-.4*v,pitch=.389-.117*v,gaze=(.39,.92),red=.5,danger=.48)
            else:
                with g(X,-H-68,a,s=1,sy=1):
                    rider(t)
            blast(X-119,-412,t-hit,423)
    flicker(t,[.541])
def spinroom(x,t):
    room(x,-13,props=False)
    dim();blur(5.8)
    ar=pixels()
    ar[:]=cv2.blur(ar,(max(1,int(len(ar[0])*.035)),1))
    import ink
    ink.surf.mark_dirty()
@shot(52)
def rodeo(t,f,d):
    setmood(.75)
    q=sin(t*13)
    with focus(0,-339,1.134+.48*bump(t,.084,.96,1.61),-.184*q):
        spinroom(1416-3298*d,t)
        H=272+63*abs(q)
        a=.36*q
        X=84*sin(t*8)
        hands=[((i*(338+161*sin(t*10+i)),82+196*cos(11*t+i)),.77+sin(9*t)*.32,i*t*7.45)for i in [-1,1]]
        bot(t,X,0,H,.9*sin(t*8),.177,1,arms=1,hands=hands,step=2.3*t,roll=a)
        with g(X,-H-72,a,1,1):
            rider(t)
            if (t*15)%T<3:
                blast(65,-35,((t*15)%T)/15,202)
        for i in range(8):
            y=23-755*sin(2.4*d+.34*i)
            v=-2360+4193*d+291*i
            if i%3:book(v,y,63,252,swatches[i],-t*8-i*.7)
            else:stem(v,y,t*11+i,1.61,i%5)
    trails(t,-1)
    zoomblur(.046)
@shot(42)
def wreck(t,f,d):
    setmood(.55)
    hit=.556
    u=t-hit
    with g(*tremor(t,hit,75,4)):
        with focus(838+493*S(t,.13,1.04),-386,.789-.21*S(t,.4,.74)+.22*S(t,.79,1.83),-.093+.17*d):
            room(-12,-62,broken=t>hit)
            dim();blur(2)
            if t>hit:
                box(-177,-1287,3028,1432,fade('fed18b',sat(exp(-u*9))*.37))
                with g(322-u*1132,-4-271*u,a=-u*1.89):
                    lamp(0,0,1.1)
            h=266+67*sin(t*14)
            x=min(2450,-540+2782*t)
            if u<.64:
                bot(t,x,1,h,.14,.07,1,arms=1,step=t*2.28,roll=-.212)
                with g(x,-h-85,-.2,1,1):rider(t)
            if u>.0:
                for j in range(3):
                    with g(1060+(j-1)*1115*u,-304-1361*u+j*95*u+1224*u*u,2.4*u*(j-2)):
                        cushion(0,0,0,'ffc043' if j else '3b947b')
                blast(847,-211,u,771,True)
                blast(1580,-301,u-.18,810,True)
                shards(871,-317,u,46,2.7,1297)
                shards(1606,-217,u-.12,29,2.7,1028)
                R=setrnd(21)
                for j in range(151):
                    V=R.uniform(-1826,2127)
                    Y=R.uniform(-1987,-293)
                    feather(1148+V*u,-119+Y*u+706*u*u,11*j+t*6,R.uniform(.47,2.37))
            if u>.35:
                for j in range(7):
                    w=u-.35
                    book(2017-1246*w+129*j,-291-811*w+1219*w*w,77,297,swatches[j%10],-j*1.247+w*j)
    zoomblur(.095*bump(t,.413,.611,.931))
    if t>.59:snow(t-.44,125)
def hole(px,py,w=1,seed=55):
    R=setrnd(seed)
    with g(px,py,-.17,w):
        path([(0,0),(-49,4),(-88,-63),(-18,-21),(-8,-42),(4,-14),(67,-34),(45,0),(83,41),(22,18),(7,54),(-8,11),(-59,56)],wdark,'e8a352',4)
        for j in range(21):
            a=R.random()*T
            x,y=vec(a,R.uniform(0,65))
            r=R.uniform(7,28)
            el(x,y,r,r*.8,cream if j%4 else 'ffcb86')
        for j in range(7):
            feather(R.uniform(-145,145),R.uniform(-179,93),R.random()*T,.76)
def ruin():
    room(-178,-19,broken=True)
    with g(-1628,-389,-.67):
        frame(0,0,267,346,-.075)
    # the strip of torn curtain
    with g(-1172,-2091,.19,1.41):
        path([(-107,0),(89,-10),(44,461),(121,791),(169,1023),(105,966),(84,1107),(24,1037),(-21,1081),(-34,1022),(-73,1048),(-54,681)],grad(-112,911,131,831,'a44639','ffe394','e8864e','aa4343'),m,3)
        for a in range(4):
            path([(24*a,0),(41*a-51,983),(19*a,753)],fade('a43f3a',.43))
        for a in range(3):path([(-23+32*a,896),(6+23*a,955),(-4+33*a,928)],'6a3d46')
    # uprooted lamp
    with g(599,2,-1.66):
        lamp(0,0,1.12)
    hole(463,-561,1.35)
    hole(1473,-337,1.03,321)
    hole(657,-269,.9,91)
    # place where the framed print was
    path([(651,-1954),(1281,-1954),(1281,-1054),(647,-1054)],fade('b6e2a5',.27))
    line([(731,-1531),(886,-1396),(876,-1358),(949,-1326),(972,-1155)],'30364a',7)
    line([(1000,-1357),(957,-1468),(969,-1478),(804,-1729),(907,-1657),(899,-1715)],'2c4551',7)
    for j in range(5):
        with g(-1692+4*j,0,j*.428):book(0,-28,77,312,swatches[j])
    # scratched wallpaper and flying stuffing
    for j in [0,63,112]:
        with g(1400+j,-1038):
            path([(0,0),(110,157),(91,161),(188,308),(58,168),(76,162)],'51283a')
            line([(0,0),(110,157),(91,161),(188,308)],'db9a6a',4)
    R=setrnd(365)
    for i in range(17):
        x=R.uniform(-2088,1973)
        y=R.uniform(-88,117)
        book(x,y,R.randint(54,93),R.randint(140,311),swatches[i%10],1.64+R.uniform(-.336,.33))
    cushion(655,-42,-.47)
    cushion(-605,87,1.03,'3b8c83')
    frame(1768,16,382,424,.46,1)
    for j in range(3):
        with g(430+j*18,-21):
            path([(-119,129),(224,119),(419,131),(619,119),(1183,178),(674,168),(212,147)],fade('642632',.79))
        with g(-1214,-84+j*42,-.27):
            path([(-58,49),(509,7),(597,18),(610,0),(782,-2),(642,16),(614,37),(440,27)],'833831','ffb65b',3)
    for j in range(14):stem(-869,-54,j*.39,.73+(j%4)*.21,j%6)
    with g(-685,36,-1.48):plant(s=.79)
    with g(1673,29,1.54):lamp(0,0,.87)
    for i in range(139):
        x=R.gauss(-665,189)
        if x<-244:
            el(x,R.gauss(25,41),R.uniform(4,21),R.uniform(2,9),R.choice([m,'512335','813b35']))
    for j in range(5):
        x=R.uniform(-1601,1193)
        y=R.uniform(8,172)
        shards(x,y,6,32,1.41,493,51+j,cutoff=y,cold=j%3!=1)
    for i in range(21):
        with g(R.uniform(-1999,1980),R.uniform(59,413),R.uniform(-.57,.6),R.uniform(.45,1.07)):
            if i%6==0:
                book(0,38,83,271,swatches[i%9],pi/2)
                continue
            path([(-101,0),(-66,-43),(16,-29),(53,-34),(114,-11),(81,16),(-46,1)],'f9e4b6',m,2)
            for j in range(4):seg((j*4-51,4*j-24),(54,j*5-17),'b58b70',2)
    for j in range(158):
        feather(R.uniform(-1957,2190),R.uniform(-81,266),R.choice([-1,1])*1.55+R.uniform(-.6,.57),R.uniform(.3,1.06))
def sitting(t,up=0,squash=0,yaw=0,blink=0,meow=0,mess=1,eyes=(0,0),over=0,flat=.16,pupil=.78,tilt=0,twitch=(0,0)):
    # fluffy dishevelled haunches
    q=sin(t*2.94)
    y=-273+6*q+92*squash+41*over-17*up
    ground(-16,2,213,46)
    C.tail((-99,-38),t,custom=[(-72,-36),(-141,-48),(-268,44),(-335+39*sin(t*5.19),-71+32*cos(4.3*t))])
    for i in [-1,1]:
        with g(0,0,0,i,1):
            el(81,-88+11*squash,62,76,C.fur(-164,126),ink,3,.48)
            el(91,-37,38,21,'cc876a',ink,3)
            C.paw(99,-31,.038,True)
            flick([(90,-148),(117,-121),(156,-93),(134,-71)],'66506a',4)
    el(0,y*.55,103,abs(y)*.52,C.fur(y,-y),ink,4)
    path([(-61,y+23),(-49,-137,-57,-136,-29,-79),(-17,-92),(0,-42),(13,-84),(24,-73),(47,-156,57,-141,67,y+23)],grad(0,y+71,0,-94,'ce846b',cream))
    for i in [-1,1]:
        with g(0,0,0,i,1):
            path([(30,y+80),(81,y+50,97,y+95,87,-88),(79,-65,72,-32,69,-19),(37,-14),(20,-69,36,-124,30,y+80)],grad(68,y+98,22,-29,'25213b','31304c','1c1a30'))
            flick([(81,y+94),(108,-163),(84,-112),(71,-27)],'19152b',4)
            flick([(30,-29),(31,-85),(44,-119),(29,y+83)],ink,5)
            stocking=[(75,-55),(73,-33),(77,-32,90,-27,90,-12),(92,-4,85,1,77,1),(40,1),(27,0,27,-8,28,-20),(31,-47)]
            path(stocking+[(42,-55),(58,-49)],grad(51,-21,53,1,cream,'ffd79c'))
            line(stocking,ink,3)
            for X in [69,80]:flick([(X,0),(X+3,-9),(X,-13),(X-4,-14)],'773f41',2.6)
    with g(0,y+82,0,1.25,1.09):
        C.collar((0,0),0,t,.21*sin(t*4))
    with g(6*yaw,y,tilt):
        C.head(yaw=yaw,pitch=-.372*up-.13*over,pupil=pupil,flat=flat,t=t,blink=blink,mouth=meow,gaze=eyes,twitch=twitch)
        if mess:
            feather(27,-82,.93+.17*sin(4*t),.87)
            feather(-103,17,-1.86+.19*sin(6*t),.42)
            for i in range(4):el(-33+8*i,-63-i*3,2+i,.9+i%2,'bd8557',a=.38)
def duel(t,wind=0):
    v=sin(22*t)
    aim=(74+52*v,-258+31*cos(t*22))
    h=286+23*sin(14*t)
    bot(t,516,0,h,-.78,.11,1,arms=1,roll=-.14+.16*v,hands=[((aim[0]-516,aim[1]+h+64),.57+.23*v,pi-.34*v),((339,111*v),.72,-1.03*v)])
    with g(-307,0):
        ground(-85,5,282,36)
        C.body(t,(-177,-154+19*v),(0,-214-21*v),(81,-301+21*v),[(-112,-17,0),(-218,-17,0)],[(181,-219-29*v,-.28),(206+63*v,-238-57*v,-.38*v)],arch=44+12*v,lift=.38+.23*sin(7*t),puff=.49,swing=-.43*v,yaw=.93,pitch=.24+.21*v,flat=.92,pupil=.86,danger=.53,mouth=.6,hiss=True,near=True,claw=1,gaze=(.93,.02))
    u=(t-0.053)%(T/22)
    blast(-51,-241,u,244)
    if u<.1:slash([(-132,-351),(-22,-358),(33,-220),(-143,-177)])
@shot(30)
def tussle(t,f,d):
    setmood(.71)
    with focus(-4,-241,2.18-1.26*S(t,.23,1.27),-.18+.27*d):
        ruin()
        dim();blur(6)
        duel(t)
    snow(t+.95,73)
    rays(741,423,t,.53)
@shot(20)
def latch(t,f,d):
    with focus(0,0,1.92+.21*d,-.123+.104*d):
        box(-771,-751,1523,1509,grad(-400,0,294,139,'235968','4d8875','1e5059'))
        box(-356,-441,218,831,None,'1e4854',22)
        box(-350,-434,218,829,None,'9ab389',7)
        box(194,-484,28,980,'1c3540')
        box(212,-461,116,983,grad(200,0,306,6,'dc9b66','ffe7a6','945240'))
        light(190,0,471,S(t,.611,.81),'ffaf58')
        box(199,-468,22*S(t,.68,.846),939,'fffed2')
        shade(54,40,232,203,'180e24',.68)
        with g(0,0):
            gold=grad(-92,-72,52,87,'dc8438','fff699','e08a37','a54930','db6732')
            box(-86,-215,174,434,gold,wdark,6,69)
            box(-75,-206,150,414,None,'ffd782',3,67)
            for y in [-178,171]:M.bolt(0,y,9)
            dot(0,121,20,m)
            path([(-1,103),(9,147),(-8,148)],m)
            dot(0,-9,65,gold,m,4)
            with g(0,-12,-.45*S(t,.27,.53)+.09*S(t,.58,.8)):
                box(-298,-22,316,56,gold,m,4,21)
                box(-277,-19,143,5,'fffaa7',r=2)
                dot(0,4,48,gold,m,4)
                el(-17,-16,17,8,'ffefae',a=-.64)
    mote(t)
def pants(x,y,side,scale=1,fold=0,rear=False):
    with g(x,y,fold,scale*side,scale):
        if not rear:ground(31,-11,172,24)
        box(-73,-244,137,194,'c67343',ink,4,29)
        for i in range(4):
            box(-71,-213+28*i,130,11,'ffba41',r=4)
        path([(-91,-105),(-42,-147,54,-145,66,-123),(124,-84,191,-73,186,-31),(163,-4,-22,0,-89,-19),(-105,-27,-101,-64,-91,-105)],
             grad(41,-111,31,-19,'814041','ab4b33','692b37'),ink,5)
        path([(-97,-44),(-19,-30,114,-21,184,-36),(194,-31,186,-14),(169,0,-49,7,-93,-9),(-99,-19)],'3c2533',ink,4)
        line([(-94,-29),(11,-13,94,-11,182,-25)],'fbbd79',3)
        for j in range(3):seg((7+16*j,-119+14*j),(58+15*j,-130+12*j),'ffb571',6)
        if rear:
            path([(-91,-107),(-21,-129,53,-111,70,-77),(76,-27),(54,-14,-66,-21,-93,-34)],'612336',ink,3)
        path([(-147,-1459),(115,-1431),(99,-449),(114,-332),(89,-281),(93,-161),(-91,-136),(-120,-281),(-89,-342),(-119,-345)],
             grad(-107,-159,122,-181,'22253e','344963','1d2037'),ink,5)
        path([(-96,-165),(-119,-278),(37,-371),(-71,-288)],'222338')
        path([(61,-371),(94,-481),(100,-347),(16,-271)],'192238')
        path([(-113,-199),(93,-227),(106,-155),(-103,-128)],'3f5670',ink,4)
        seg((-94,-139),(98,-166),'899184',3)
        seg((-94,-1146),(-61,-311),'587378',6)
@shot(23)
def openwide(t,f,d):
    u=S(t,-.087,.65)
    with focus(0,-362,.89,.031):
        walls();floorboards(-19)
        box(-568,-1773,1150,1788,'f9c67a',m,11)
        box(-503,-1756,1014,1752,grad(0,-926,0,0,'fff9b3','ffde79','fb9753'))
        path([(-505,-7),(502,-7),(1370,456),(-609,456)],fade('ffdf7b',u*.63))
        with g(60,0):
            pants(-163,-82,-1,.88)
            with g(0,-85*sin(pi*S(t,.231,.873))):
                pants(106+64*d,-89+112*d,1,.87+.171*d,-.14*sin(pi*d))
        with g(-487,-1,0,1-.895*u,1,sk=-.124*u):
            box(0,-1753,1021,1753,grad(0,0,731,-1165,'265056','508379'),m,8)
            box(47,-794,919,722,None,'708d77',23)
            box(72,-763,865,671,None,'133345',22)
            box(56,-154,907,59,'426962',r=7)
        shade(26,-640,1121,1094,'fffcb2',.36*u)
    mote(t,sz=1.56)
@shot(46)
def innocent(t,f,d):
    q=S(t,.032,.247)
    setmood(.64*(1-q))
    with g(*tremor(t,.25,19)):
        with focus(78,-242,1.034+.09*S(t,.7,1.82)):
            ruin()
            wash('2a1d36',.32*(1-q));blur(3.42)
            path([(-955,551),(-759,-217*q),(139,-398*q),(1577,728)],fade(cream,.17*q))
            if f<2:duel(1.25+f/48)
            else:
                if f<6:
                    u=S(t,.052,.25)
                    ground(-344+113*u,0,235,28)
                    C.body(t,(-466+126*u,-152-16*u),(-299+86*u,-214-47*u),(-212+12*u,-294-66*u),[(-398+174*u,-17,0),(-485+202*u,-17,0)],[(-97-68*u,-199+29*u,.27),(-75-104*u,-247+94*u,.66)],yaw=.88-.59*u,pitch=.15-.18*u,danger=.67*(1-u),flat=.8,lift=.42-.26*u,arch=16,gaze=(.63,-.54))
                else:
                    with g(-189,-86*bump(t,.05,.219,.376)):
                        sitting(t,up=.97*S(t,.32,.61),squash=.88*bump(t,.224,.396,.54),yaw=.545-.53*S(t,.159,.392),flat=.76-.61*S(t,.19,.47),eyes=(.77-1.03*S(t,.19,.39),-.73),blink=spot(t,.29),twitch=(.27*spot(t,1.09),.16*spot(t,1.08)))
                x=516-296*S(t,.748,1.98)
                h=294*(1-q)
                hands=[((i*(137+348*(1-q)),-37*(1-q)),.56,pi if i<0 else 0)for i in [-1,1]]
                bot(t,x,14,h,-.69+.51*q-.817*S(t,.6,.88),.18,1-q,arms=1-q,spin=4*S(t,.35,.61),hands=hands)
                if .32<t<.8:glint(x-66,-82,sin((t-.32)/.48*pi)*32+.01,1.43)
    snow(1.61+t,64)
def crumbs(x,t):
    r=setrnd(21)
    for i in range(48):
        a=r.uniform(-1194,847);y=r.uniform(135,239)
        z=r.uniform(8,29)
        if a<x-141:
            b=S(x-a,285,136)
            px=a+127*b
            if i%3:feather(px,y-.49*z*b,1.63+b*2+i*.6,.64-b*.41)
            else:path([(px,y),(px+z,y-16),(px+z*1.5,y+9)],'8ed2dc',m,2)
@shot(102)
def reveal(t,f,d):
    u=smooth(d)
    with focus(-116,-291-175*u,.848-.506*u):
        ruin()
        blur(1.36)
        with g(-188,31):
            shock=bump(t,3.22,3.35,3.61)
            sitting(t+1.88,up=1-.42*shock,squash=.56*shock,yaw=k(t,0,-.06,.8,.046,1.22,-.18,1.66,.035,3.195,.04,3.45,.38,4.2,-.033),eyes=(k(t,0,.31,.637,.2,1.009,-.46,1.32,-.56,1.42,.09,3.14,.09,3.28,.86,3.61,.92,3.89,.023),-.86+.51*shock),twitch=(.335*spot(t,2.07),.31*shock),blink=spot(t,2.08)+shock,flat=.17+.59*shock)
        x=242-419*t
        crumbs(x,t)
        bot(t,x,207+29*sin(4*t),turn=-1.01+.24*sin(6*t),p=.21,spin=3.73)
        fall=sat(t-2.48,0,.81)
        settle=max(0,t-3.29)
        angle=-.19-1.23*(fall/.81)**2-.21*S(t,3.294,3.53)+.063*sin(settle*18)*exp(-4*settle)
        shade(897,33,654,64,ink,.58*S(t,3,3.29))
        with g(763+131*fall*fall,-1509+1748*fall**2-81*abs(sin(12*settle))*exp(-4*settle),angle):
            frame(0,436,641,873)
        if t>3.28:
            n=t-3.28
            R=setrnd(7)
            for i in range(20):
                feather(602+R.uniform(-601,967)*n,28-R.uniform(74,843)*n+991*n*n,6*n+i,.85)
    if d>.135:
        v=S(d,.14,.82)
        with g(0,0):
            pants(-536+621*v,1060,-1,2.19,-.091,True)
            pants(2187-668*v,1026,1,2.28,.24,True)
    snow(3.15+t,92)
    mote(t+31,sz=.81)
@shot(88)
def alibi(t,f,d):
    with focus(0,-198-31*d,1.85+.29*d):
        floorboards(-916,-516,-1199)
        shards(7,-167,4.36,22,1.42,701,48,cutoff=128,cold=True)
        for j in range(16):
            a=j*2.39
            x=411*sin(a);y=-113+296*cos(a)
            feather(x,y,a+.05,1.21)
        with g(258,-296,1.2):book(0,0,78,229,swatches[4])
        blur(3.75)
        v=bump(t,1.69,1.81,2.23)
        sitting(t+4.7,up=.91,over=.44,yaw=.051+.08*v,flat=.22-.085*S(t,1.021,1.374),pupil=.93,meow=k(t,0,0,1.56,0,1.76,.58,1.95,.49,2.187,0),eyes=(k(t,0,.036,.33,.036,.39,-.41,.82,-.41,.91,.023),-.41),blink=bump(t,1.013,1.17,1.371)+spot(t,2.812),tilt=.044+.159*S(t,1.539,1.84)-.143*S(t,2.54,2.96),twitch=(-.21*spot(t,.37),.39*spot(t,2.55)))
    mote(1.2+t)
    if t>3.29:paint('110e21')
