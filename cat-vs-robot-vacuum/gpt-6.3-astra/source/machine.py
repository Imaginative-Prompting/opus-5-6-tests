from ink import *
from cat import ink,cream
dark='211e31'
gasket='312c42'
red='ff2a18'
orange='f86228'
sun='fff9d7'
steel='a4abb6'
def alloy(x,y,X,Y):
    return grad(x,y,X,Y,'69647a',(.25,'d5dad2'),(.42,'fff9d9'),(.45,'9c929c'),(.7,'70677c'),(.75,'524765'),'342a45')
def white(x,y,X,Y):
    return grad(x,y,X,Y,'f9e5c2',(.22,'fffde5'),(.55,'eaddcc'),(.72,'c8b5b5'),(.76,'a795a2'),'897887')
def light(x,y,r,amt=1,col=red):
    if amt<=0:return
    shade(x,y,r,r,col,.48*amt)
    shade(x,y,r*2,r*.045,col,.74*amt)
def bolt(x,y,r):
    dot(x,y,r,'282539','6c6077',r*.22)
    dot(x,y,r*.6,'9a8790')
    seg((x-r*.35,y+r*.17),(x+r*.35,y-r*.17),gasket,r*.33)
def lens(rage=0,lock=0,off=0):
    el(0,1,38,36,dark,ink,2)
    dot(0,0,33,alloy(0,-31,0,31),ink,1)
    dot(0,0,29,'4c4256',ink,1.2)
    for i in range(32):
        seg(vec(i*T/32+.02,24),vec(i*T/32+.02,27),ink if i%3 else steel,.95)
    col=blend('46ffed',red,rage)
    dot(0,0,24,rad(2,4,23,'15132f','191631','392144','0d1220'),ink,.7)
    dot(0,0,22,None,fade(col,.87-.6*off),1)
    with g(a=lock*.89):
        for i in range(9):
            with g(a=i*T/9):
                path([(5,0),(14,-14),(21,-2),(8,6)],fade('498496' if rage<.3 else '883956',.35),ink,.7)
    r=14-8*lock
    dot(0,0,r,'120f23',col,1.3)
    el(-2,-9,19,7,fade('fff',.12),a=-.33)
    el(-9,-12,4.7,2.6,fade('ffffea',.83),a=-.64)
    if rage:
        dot(0,0,r+12,rad(0,0,r+12,fade('ff5225',rage),fade(red,.5*rage),fade(red,0)))
    dot(0,0,r*.7,fade(col,1-.9*off))
    dot(0,0,r*.33,fade('fffed8',1-off))
    dot(11,11,1.9,'ff716b' if rage else '62aabd')
def barrel(r,y,h,p,fill,o=ink,l=2,top=None):
    path([(-r,y),(0,y-p*r*1.98,r,y),(r,y+h),(r,y+h+p*r*.5523,r*.5523,y+h+p*r,0,y+h+p*r),(-r*.5523,y+h+p*r,-r,y+h+p*r*.5523,-r,y+h)],fill,o,l)
    if top:el(0,y,r,r*p,top,o,l)
def button(x=0,y=0,p=.36,hit=0,on=0):
    with g(x,y):
        barrel(31,-6+5*hit,7-4*hit,p,'8d838c',gasket,1.5,'302d44')
        with g(0,-6+5*hit,0,1,p):
            col=blend('a2c7bf','47ffde',on)
            dot(0,0,25,None,fade(col,.88),1)
            line([vec(-.85+j*4.84/24,12) for j in range(25)],col,3.2)
            seg((0,-15),(0,-2),col,3.5)
            if on:shade(0,0,53,53,'53fff9',on*.6)
def disk(turn=0,p=.17,rage=0,lock=0,on=1,press=0,t=0,spin=0):
    # center at axle
    r=193
    for i in [-1,1]:
        with g(i*134,49+110*p,0,1,p):
            for j in range(3):
                a=t*spin*18+j*T/3+i
                for d in (-.06,0,.06):
                    path([(0,0),vec(a+d,85),vec(a+.03+d,85)],gasket,ink,2)
            dot(0,0,25,'7d6170',ink,2)
    barrel(176,15,33,p,gasket,ink,3)
    barrel(193,20,14,p,white(-192,0,177,0),ink,3)
    barrel(194,-33,57,p,grad(-192,0,192,10,'3f3446','605063','281e35','0f1221','2e253c'),ink,3)
    # rotating bumper
    with g():
        barrel(193,-31,52,p,None,None);clip()
        for x in [-153,-116,40,91]:
            path([(x-11,-49),(x+13,-49),(x-38,98),(x-68,98)],fade('f9cbca',.077))
        for a in [1.06,-1.06,1.2,-1.2,pi]:
            u=a+turn
            if cos(u)<=0:continue
            x=192*sin(u)
            line([(x-1,-31+192*p*cos(u)),(x-1,24+192*p*cos(u))],ink,3)
            seg((x,-31+192*p*cos(u)),(x,23+192*p*cos(u)),'696276',1.3)
        if cos(turn)<-.15:
            u=turn+pi
            for i in range(-16,17):
                a=u+i*.044
                if cos(a)>.16:
                    with g(192*sin(a),190*cos(a)*p,0,cos(a),1):
                        box(-2.8,-18,5.6,29,ink,'605468',.76,2.7)
        for i in [-1,1]:
            for j in range(3):
                a=turn+i*(.45+.101*j)
                if cos(a)>.02:
                    with g(193*sin(a),191*p*cos(a)-4,-sin(a)*p,cos(a),1):
                        box(-6,-3,12,6,fade(blend('6ec3c2',red,rage),on*.79+.14),r=2.5)
    barrel(191,-51,18,p,white(-171,2,182,0),ink,3,grad(-65,-80,90,10,'fffedf','ece0d2','c4b0b5'))
    if p>.013:
        with g(0,-51,0,1,p):
            dot(0,0,181,None,'a8999d',1.5)
            dot(0,1,179,None,sun,1)
            with g(a=-turn):
                path([(-100,150),(-105,-49),(-97,-95,0,-94),(97,-95,105,-49),(100,150)],None,'ac989f',1.6)
                for i in (-1,1):
                    for j in range(-8,8):
                        box(133*i-9,-4+j*9,18,4,'937e8a',r=1.8)
                for j in range(3):dot(-9+9*j,134,2,'725767')
        button(-sin(turn)*38,-51-cos(turn)*38*p,p,press,on)
    if cos(turn)>-.24:
        with g(192*sin(turn),193*p*cos(turn)-3,-sin(turn)*p,max(.17,.16+.84*cos(turn)),1):
            lens(rage,lock,1-on)
            light(0,0,142,rage*.8)
def rod(a,b,r=18,heavy=False,detail=True):
    d=length(sub(a,b))
    with g(*a,ang(a,b)):
        box(0,-r*.6,d,r*1.2,alloy(0,-r*.6,0,r*.6),ink,2.8,4)
        if detail and d>48:
            seg((4,r*.81),(d-8,r*.81),ink,5)
            seg((4,r*.81),(d-8,r*.81),'ad635b',1.9)
            X=d*(.68 if heavy else .54)
            box(0,-r,X,r*2,white(0,-r,0,r),ink,2.5,4)
            path([(X*.19,-r),(X*.43,-r),(X*.54,r),(X*.31,r)],orange,ink,1.3)
            box(X-10,-r*1.06,11,r*2.12,gasket,ink,1.7,2)
            box(X-6,-r*.83,2,r*1.24,steel)
            for i in range(3):seg((d-5-i*6,-r*.61),(d-5-i*6,r*.61),ink,2)
            if X>55:bolt(X-21,0,4)
def hub(x,y,r,hot=True):
    dot(x,y,r,alloy(x,y-r,x,y+r),ink,3)
    dot(x,y,r*.76,gasket,ink,1.6)
    dot(x,y,r*.52,ink,'766176',1.5)
    if hot:
        dot(x,y,r*.29,red)
        dot(x,y,r*.13,'fffcb6')
    else:bolt(x,y,r*.38)
def leg(a,b,q,back=False):
    # ankle from b
    d=sub(b,a)
    side=1 if b[0]>0 else -1
    elbow=off(mix(a,b,.45),side*(86*q),-136*q)
    ankle=off(b,side*27*q,-80*q)
    rod(a,elbow,23,True)
    rod(elbow,ankle,17)
    with g(*b,0,side*q,q):
        path([(-19,1),(3,-56),(12,-88),(42,-82),(39,-41),(25,-10),(31,0)],grad(7,-62,43,-48,'afa3aa',dark),ink,3)
        path([(-13,-19),(30,-14),(25,2),(-20,2)],ink)
        seg((-1,-34),(31,-28),orange,7)
        seg((-4,-26),(29,-20),orange,2.4)
    hub(*elbow,26,not back)
    hub(*ankle,18,False)
def claw(x,y,a=0,opened=1,scale=1):
    with g(x,y,a,scale):
        # parallel pincers
        for i in [-1,1]:
            with g(10,i*19,i*(.59*opened-.06),1,i):
                path([(0,-11),(71,4),(95,-16),(129,-25),(97,11),(80,28),(-2,20)],alloy(5,-10,7,27),ink,4)
                path([(2,-7),(67,5),(71,27),(0,17)],grad(0,0,2,22,orange,'bd2532'),ink,1.8)
                path([(68,12),(77,18),(124,-23),(94,-12)],sun)
                for j in range(3):
                    path([(12+j*18,-5+j*2),(20+j*18,-4+j*2),(10+j*18,19+j*2),(2+j*18,17+j*2)],gasket)
                bolt(79,9,6)
        box(-36,-39,52,78,white(0,-37,0,32),ink,3,9)
        for i in [-1,1]:hub(8,21*i,17,False)
        box(-36,-33,10,66,'f46427',ink,2,2)
        dot(-14,0,8,ink)
        dot(-14,0,5,red)
def arm(a,b,q=1,open=1,side=1,angle=None,bend=0):
    e=off(mix(a,b,.4),side*(95+bend)*q,-q*146)
    # accordion
    r=26
    d=length(sub(b,e))
    rod(a,e,r*.91)
    with g(*e,ang(e,b)):
        box(0,-r*.82,d,1.64*r,ink)
        n=max(2,round(d/13))
        for j in range(n):
            box(j*d/n,-r,d/n-1,r*2,grad(0,-r,0,r,'716578','463d57',dark,ink),ink,2,4)
            seg((j*d/n+3,-r*.6),(j*d/n+3,-r*.27),'8d7c89',2)
    hub(*e,32)
    hub(*a,30)
    if angle==None:angle=ang(e,b)
    claw(*b,angle,open,q)
def bot(t,x=0,y=0,height=0,turn=0,p=.17,rage=0,lock=None,on=1,press=0,spin=0,arms=0,hands=None,step=None,roll=0,shadow=True,legwide=1):
    q=sat(height/240)
    if shadow:ground(x,y,243+height*.4,30+height*.06)
    if lock==None:lock=rage
    with g(x,y-51-height-134*p):
        if height>0:
            for j in range(4):
                i=[1,-1,-1,1][j]
                front=j>1
                u=(step+.5*(j in (0,2)))%1 if step!=None else 0
                sx=0 if step==None else 167*sin(u*T)
                sy=0 if step==None else -108*max(0,sin(u*T+pi*.5))
                yy=height+51+134*p
                xx=(101+q*(179*legwide if front else 37))*i
                b=(xx+sx,yy+sy-(0 if front else 121*p+32*q))
                if shadow:shade(b[0],yy,96,13,ink,.72*(1-sy/-108))
                leg((i*(120 if front else 74),14),b,q,not front)
        with g(a=roll):
            disk(turn,p,rage,lock,on,press,t,spin)
        if arms>0:
            for j in range(2):
                i=j*2-1
                if hands and hands[j]!=None:
                    hand,op,angle,*rest=hands[j]
                else:
                    hand=(i*(149+278*arms),-83*arms+18*sin(5*t+i))
                    op,angle,rest=(.7+.25*sin(t*5+i),i*.6+(-pi if i<0 else 0),[])
                    angle=(-pi+.49 if i<0 else -.49)
                arm((164*i,16+roll*151*i),hand,arms,op,i,angle,*rest)
if __name__=='__main__':
    start();paint('78b4b5')
    for i in range(4):
        with g(240+i*384,223,s=.93):
            bot(0,turn=pi*(1-i/3),rage=1 if i==3 else 0,p=.29)
    with g(780,855,s=1.04):bot(.3,height=355,p=.11,rage=1,arms=1)
    save('test/bot.png')
