from ink import *
ink='151224'
coal='232037'
back='423b56'
rim='ffbf79'
cream='fff3ce'
buff='e29b77'
pink='fa8680'
def fur(y=-100,d=180):
    return grad(-21,y,0,y+d,'544964',(.28,'393551'),(.68,'25263e'),'1c1a30')
def ear(x,y,side,yaw,flat,twitch,far):
    with g(x,y,side*(flat*.97+twitch-.05*yaw),side*(1-.18*yaw),1-.18*flat):
        P=[(-47,7),(-31,-33,9,-87,31,-94),(41,-99,47,-67,47,-19),(47,-5,45,9,41,24),(48,23),(41,34),(46,35),(34,49),(-18,42)]
        path(P,grad(14,-94,2,25,'974962','3c2d47','322c46'),ink,3.8)
        # sun
        path([(-29,-24),(-11,-58,24,-93,30,-94),(40,-100,42,-74,43,-63),(36,-86,34,-87,27,-84),(9,-73,-10,-50,-29,-24)],'ffb06d')
        opening=1-yaw*.88 if side<0 else 1-.44*yaw
        with g(23*(1-opening),-3,0,opening,1):
            path([(-34,0),(-28,-22,25,-87,31,-80),(38,-75,43,-16,25,25),(7,4,-5,-5,-34,0)],grad(10,-84,13,18,'ffb471','f47977','a04262','562443'),ink,2.1)
            flick([(30,-74),(31,-55),(12,-60),(0,-20)],'ffc079',4)
            path([(22,25),(36,0,36,-36,32,-55),(28,-29,13,-5,5,-3),(13,-20),(2,-14,0,-7,-2,-6),(-9,-12),(-6,8)],'612b48')
            path([(-31,3),(-19,-7,-3,-19,9,-20),(-1,-8),(18,-14),(15,-4,5,0),(21,-3),(14,13),(28,8),(23,24)],'b56374')
            path([(-22,10),(-5,-7),(0,1),(14,-6),(10,10),(22,4),(20,24)],'4e384f')
        if not far:
            flick([(40,-47),(46,-15),(41,19),(29,43)],'c06c68',4.5)
def eye(x,y,rx,ry,side,gaze,pupil,blink,danger,yaw,red):
    # iris with shaded cornea
    if rx<1:return
    with g(x,y,-side*(.075-.15*danger),side*rx/32,ry/35):
        op=1-sat(blink)
        shape=[(-31,5),(-31,-18,-16,-36,3,-36),(25,-36,34,-20,33,-3),(31,21,23,34,0,35),(-18,35,-30,24,-31,5)]
        el(-1,3,33,37,fade('110c20',.48*(1-blink)))
        flick([(-26,23),(-16,42),(18,47),(26,22)],'976a71',3.7)
        def lid(H):
            y0=mix(-37,6,blink)
            z=mix(-1,11,blink)-19*danger
            return [(-31,7+danger*2),(-27,mix(-18,6,blink)+danger*27,-17,y0+18*danger,3,y0+6*danger),
            (25,y0-6*danger,34,mix(-22,5,blink),33,z),(29,mix(22,5,blink),21,mix(34,6,blink),0,mix(35,6,blink)),(-18,mix(35,6,blink),-31,mix(25,6,blink),-31,7+danger*2)]
        if op>.04:
            with g():
                path(lid(None),close=True);clip()
                paint(grad(0,-37,0,35,'7b462c','ffa72f','ffeb77'))
                X=gaze[0]*side*(15-6*pupil)
                Y=gaze[1]*(12-6*pupil)
                with g(X,Y):
                    dot(0,0,36,rad(0,2,36,'cc6328','feb33f','fff488','b88033'),ink,1)
                    pts=random.Random(19)
                    for i in range(56):
                        a=i*T/56
                        seg(vec(a,pts.uniform(21,31)),vec(a,33),fade('f19a29' if i%2 else 'fffecd',.56),pts.uniform(.28,1.2))
                    r=4+23*pupil
                    el(0,0,r+1,30+pupil*1.4,'77382a')
                    el(0,0,r,29+pupil*2.4,grad(0,-25,0,34,'100e22','190e24','372134'))
                    path([(r*.9,12),(r*.94,23,r*.35,30,0,30),(-r*.5,30,-r*.86,21,-r*.92,17),(-r*.58,23,r*.44,27,r*.9,12)],fade('9e4b43',.55))
                box(-40,-40,80,80,grad(0,-32,0,25,fade('28152c',.87),(.6,fade('26132b',.25)),fade('390e22',0)))
                el(0,-18,41,19,fade('a1b7de',.13))
                q=side*(-13+gaze[0]*4)
                el(q,-15+gaze[1]*4,7.8,8.7,'fffce2')
                dot(q+side*11,-20+gaze[1]*4,2.4,'fff8d6')
                el(-q*.98,18,3.2,2,'ffca6a',a=-side*.42)
                if red:
                    box(-60,-60,120,120,grad(-side*20,0,side*19,0,fade('ff211b',.34*red),fade('ff211b',0)))
                    dot(side*12,1,6,fade('ff3d1c',red))
                    dot(side*12,1,2,fade('ffede5',red))
                    el(side*12,1,30,.66,fade('ff4325',red))
            path(lid(None),None,'130e1c',3.1)
        z=mix(-1,11,blink)-19*danger
        tube([(-32,8),(-23,mix(-23,5,blink)+danger*20),(3,mix(-37,5,blink)+danger*6),(24,mix(-30,6,blink)),(35,z-11),(37,z-20)],[1,2.7,4.2,4,1,0],ink)
        if blink>.84:
            line([(-31,7),(-3,3,25,7,34,3)],ink,3)
def head(x=0,y=0,yaw=0,pitch=0,tilt=0,gaze=(0,0),pupil=.58,blink=0,flat=0,twitch=(0,0),danger=0,mouth=0,hiss=False,sniff=0,t=0,red=0,scale=1):
    flip=1 if yaw>=0 else -1
    u=abs(yaw)
    U=S(u,.12,1)
    py=56*pitch*(1-u*.91)
    with g(x,y,tilt+pitch*yaw,scale*flip,scale):
        for i in [1,-1]:
            ear(i*60-(23 if i>0 else -4)*U,-45+py*.45+(i*3)*U,i,u,flat,twitch[int((i*flip+1)/2)],i>0)
        # contour
        nose=(u*119+7*bump(u,.57,.83,1),36+py-6*U+sniff)
        X,Y=nose
        b=106-7*U
        r=S(u,.52,.95)
        P=[(-108,5),(-114,-62+py*.35,-66,-91+py*.24,-4,-92+py*.27),
           (55,-95+py*.2,103,-66+py*.34,b,-12+py*.6),
           (b+1,10+py*.4,108+17*r,17+py*.68,108+15*r,25+py*.75),
           (116+6*r,35+py*.6),(107+13*r,34+py*.6),
           (116+r,45+py*.4),(106+r*9,43+py*.6),
           (110+3*r,52+py*.5),(100+8*r,50+py*.57),
           (85+9*r,69+py*.52,57+21*r,77+py*.64,40+16*r,81+py*.62),
           (19,93+py*.54,-48,84+py*.54,-69,69+py*.49),
           (-86,64+py*.4,-95,54+py*.37,-103,48+py*.35),
           (-112,48+py*.3),(-107,40+py*.25),(-120,40+py*.25),(-111,30+py*.21),(-120,31+py*.21),(-109,19),(-117,17)]
        profile=S(u,.54,.87)
        if profile:
            target=max(107,X+4)
            P[3]=mix(P[3],(b,4+py*.67,target-7,Y-11,target,Y-5),profile)
            for n in range(6):P[4+n]=mix(P[4+n],(target+1-8*(n/5)**2,Y+n*5),profile)
        path(P,fur(-107,188),ink,4)
        with g():
            path(P,close=True);clip()
            # painted azur planes
            path([(-134,-50),(-91,-69,-62,-70,-35,-58),(-68,-60,-89,-28,-81,3),(-97,-5),(-90,18),(-126,33)],'473d58')
            path([(-115,29),(-86,36),(-96,31),(-80,34),(-45,62,9,64,78,52),(93,41,129,31),(143,96),(-124,102)],'211b30')
            path([(-113,64),(-73,60,-46,87,46,73),(96,49,129,48),(137,95),(-106,114)],'181428')
            # forelock
            with g(52*u,-83+py*.23,0,1-.5*u,1):
                for i in [-1,0,1]:
                    path([(i*22-10,-10),(i*22-4,10,i*25,15+(i==0)*12),(i*22+10,-10)],'3b324c')
            # white bib emerging into blazed face
            with g(X,Y,0,1-.15*u,1):
                path([(-77-35*u,80),(-45-32*u,45,-51-15*u,24,-59-10*u,20),(-48,22),(-52,17),(-34,16,-16,2,-11,-23),
                      (-9,-32,-5,-42,-5,-55),(2,-46,6,-27,9,-15),(14,1,24,14,51,16),(45,21),(56,19),(38,40,41,49,69,54)],
                     grad(0,-28,0,60,'ffe6b9','fff5d2','d68471'))
                path([(-57-14*u,29),(-41,45,-20,51,0,45),(28,46,45,30,59,23),(72,73),(-54-30*u,73),(-36-23*u,49)],'d18a73')
            # rim
            flick([(-117,-14),(-100,-97),(-36,-102),(38,-89)],rim,14)
            flick([(-115,-2),(-104,-32),(-76,-71),(-43,-83)],'ffdf94',7)
            flick([(109,-37),(99,-56),(87,-64),(59,-81)],'e9916b',5)
            if red:
                box(-150,-110,300,240,grad(127,0,28,0,fade('ff301b',.78*red),fade('ff3434',0)))
        # ear join, fur flicks
        path([(-84,-64+py*.31),(-72,-79+py*.26),(-69,-89+py*.27),(-63,-82+py*.26),(-46,-85+py*.27),(-33,-72+py*.21)],'4b425c')
        flick([(-96,43),(-78,50),(-71,64),(-48,67)],'855563',2)
        if u<.76:
            path([(78,44),(90,36),(84,45)],'815160')
        # cheeks and eye brows
        for i in [1,-1]:
            z=48*i+65*u-47*u*u*(i==1)+45*u*u*(i==-1)
            if i==1:z=48+87*u-8*u*u
            ry=34.2-4*u
            rx=31.4*(1-S(u,.22,.79)*.98 if i>0 else 1-.34*u**3)
            if i>0 and z+rx>100:rx=max(0,100-z)
            if rx<2:continue
            d=-6+py-(5 if i>0 else 0)*u
            with g(z,d,0,i*rx/32,ry/35):
                flick([(-23,-47+14*danger),(0,-57-3*blink),(25,-46),(32,-31)],'67516a',5)
                flick([(0,-45),(18,-46),(20,-41),(25,-35)],'957078',2.5)
            eye(z,d,rx,ry,i,(gaze[0]*flip,gaze[1]),pupil,blink,danger,u,red)
        # chin, lip, mouth
        with g(X,Y,0,1-.33*u,1):
            h=mouth*29
            left=-50-25*u
            right=49-41*u-2*profile
            path([(left*.74,18),(-24-27*u,37-u*10,-27-27*u,49+h*.52-6*u,-9-34*u,49+h*.5-4*u),(12-24*u,52+h*.54-2*u,23-22*u,39+h*.6,right*.8,14)],
                 grad(0,14,0,54+h*.5,cream,'ffc990','e79776'),ink,2.4)
            if mouth>.01:
                path([(-35-15*u,14),(1,23,right*.7,14),(right*.4,20+h,-13*u,26+h,-18*u,26+h),(-19-12*u,26+h,-27-11*u,24,-35-15*u,14)],'521a34',ink,2.3)
                if hiss:
                    path([(-32-10*u,19),(-24-8*u,32),(-20-8*u,20)],cream)
                    path([(19-15*u,17),(16-15*u,33),(10-15*u,21)],cream)
                el(-16*u,20+h,11*mouth,3.7*mouth,'ee6870')
            path([(left,20),(-38-26*u,15,-35,3,-11,-10),(-2,-18,7,-10,right,9),(right,19,right*.67,26,right*.4,26),(5,25,0,19,0,19),(-8,24,-10,28,-23-9*u,27),(-41-18*u,25,left,20,left,20)],cream)
            line([(-31-8*u,24),(-18,32,-5,23,0,18),(6,27,right*.53,27,right*.7,22)],'552435',2.1)
            if profile>.5:
                line([(right*.69,22),(right*1.43,17,right*1.55,6,right*1.19,3)],ink,2.4*profile)
            seg((0,18),(0,6),'552435',1.9)
            with g(0,0,-.12*u):
                path([(-14,-3),(-15,-9,14,-10,14,-4),(15,-1,6,6,2,9),(0,10,-5,7,-7,4),(-13,2,-14,-1,-14,-3)],'e96468','512237',2.2)
                el(-3,-4,6,1.5,'ffb99a')
                path([(-11,0),(-9,-3,-5,3,-4,5)],'882e44')
        for side in [-1,1]:
            if side>0 and u>.67:continue
            with g(X,Y,0,side*(1-u*.72 if side==1 else 1+.19*u),1):
                for i,j in [(20,11),(29,9),(25,16),(36,14)]:dot(i,j,1.28,'a85c58')
                for i in range(3):
                    ty=sin(t*4+side+i*.3)*3+sniff*2+i*27-4+flat*31
                    end=161-i*i*6-20*u*side
                    if side==-1:end+=20*u
                    p=[(34,6+i*5),(67,-3+i*7),(130,ty-18),(end,ty)]
                    flick(p,fade('3b1c31',.55),2.4,.4)
                    flick([off(j,0,-1)for j in p],cream,1.7,.15)
if __name__=='__main__':
    start();paint(grad(0,0,0,900,'fabd76','599f90'))
    for i,(u,p) in enumerate([(0,0),(.5,-.2),(1,.25),(-.95,0),(-.3,.1),(.01,-.45)]):
        with g(275+530*(i%3),251+440*(i//3),s=1.59):
            head(yaw=u,pitch=p,pupil=[.58,.34,.72,.82,.4,.93][i],flat=[0,.3,0,0,.86,.1][i],gaze=(.67,.34),mouth=[0,.12,0,0,1,.25][i],danger=(i==4)*1,hiss=True,red=(i==4)*1)
    save('test/head.png')
def joint(a,b,l,r,side):
    v=sub(b,a)
    d=max(.1,length(v))
    x=sat((d*d+l*l-r*r)/(2*d),0,d)
    h=sqrt(max(0,l*l-x*x)) if d<l+r else 0
    return add(a,mul(add(mul(v,x),mul(norm(v),side*h)),1/d))
def paw(x,y,a=0,far=False,pads=False,spread=0,scale=1):
    # origin at ankle, ground +17
    with g(x,y,a,scale):
        white='e59874' if far else cream
        path([(-22,-17),(-21,-38,17,-36,21,-18),(28,-17,37,-11,38,1),(43,6,38,17,31,17),(10,18,-13,18,-18,13),(-25,9,-22,-7,-22,-17)],grad(-4,3,2,16,white,'bd7464' if far else 'ffd59e'),ink,3)
        if pads:
            el(6,0,13,10,'df6871')
            for j in [-1,0,1]:el(23-2*abs(j),j*9,5,4,'fa8581')
        else:
            for j in (20,31):flick([(j,16),(j-3,10),(j-2,6),(j+3,3)],'6c3d43',2.6)
        if spread:
            for j in [0,1]:
                path([(31-j*4,10-j*12),(38+11*spread,6-j*14,40+17*spread,17-j*12),(36+5*spread,12-j*10,30,16-j*11)],cream,ink,1.8)
def limb(points,radii,far=False,sock=1):
    tint='1e192e' if far else grad(*points[0],*points[-1],'37344f','202039','37273d')
    for u in [-1,1]:
        ns=[norm(direction(points[max(0,i-1)],points[min(i+1,len(points)-1)])) for i in range(len(points))]
        edge=[add(p,mul(n,u*r))for n,r,p in zip(ns,radii,points)]
        line(spline(edge,False,.86),ink,5)
    tube(points,radii,tint,tension=.86)
    if sock:
        p,q=points[-2:]
        a=mix(p,q,.62)
        tube([a,mix(a,q,.45),q],[radii[-1]*.98,radii[-1],radii[-1]-.1],'e59874' if far else cream)
    if not far:
        pts=[add(p,mul(norm(direction(points[max(0,i-1)],points[min(i+1,len(points)-1)])),r*.85))for i,(p,r) in enumerate(zip(points,radii))]
        tube(pts,[3]+[4]*(len(pts)-2)+[0],'624356')
def front(a,f,far=False,reach=0,claw=0):
    x,y,z=f
    w=add((x,y),rot((-2,-13),z))
    d=length(sub(a,w))
    b=joint(a,w,min(86,d*.465),min(111,d*.557),1)
    b=off(b,-5,0)
    pts=[a,mix(a,b,.54),b,mix(b,w,.48),w]
    limb(pts,[43,34,28,23,19],far)
    paw(x,y,z,far,spread=claw)
    tube([mix(b,w,.74),w,(x,y)],[19.8,19,15],'e59874' if far else cream)
    if not far:el(*a,47,38,grad(0,a[1]-38,0,a[1]+38,fade('37344f',0),'37344f','34314c'))
def hind(a,f,far=False):
    x,y,z=f
    ankle=add((x,y),rot((-3,-12),z))
    v=direction(a,ankle)
    d=length(sub(a,ankle))
    u=atan2(v[1],v[0])
    heel=polar(ankle,u+pi-sat(1.02-d/264,.13,1.35),min(74,d*.54))
    # stifle
    knee=joint(a,heel,min(90,d*.445),min(84,d*.415),-1)
    thigh=mix(a,knee,.53)
    pts=[a,thigh,knee,mix(knee,heel,.53),heel,mix(heel,ankle,.48),ankle]
    limb(pts,[65,55,39,28,22,20,19],far)
    paw(x,y,z,far)
    tube([mix(heel,ankle,.69),ankle,(x,y)],[19,19,15],'e59874' if far else cream)
    if not far:
        el(*a,66,54,grad(0,a[1]-55,0,a[1]+55,fade('38344f',.08),'393551','302e49'))
        flick([off(a,29,-11),off(thigh,35,-33),off(knee,62,-22),off(knee,40,13)],'57465e',5)
def tail(start,t,lift=1,puff=0,far=False,custom=None):
    if custom is None:
        pts=[start]
        for i in range(15):
            u=i/14
            a=pi+mix(.05+.21*sin(4*t-5*u),.49+1.21*smooth(3*u)+sin(3.6*t-4*u)*.14,lift)+S(u,.62,1)*lift*1.9+sin(t*4-7*u)*.14
            pts.append(polar(pts[-1],a,25))
    else:pts=[sample(custom,i/15)for i in range(16)]
    r=[(25+6*sin(i*pi/15)-12*(i/15)**4)*(1+puff*.55)for i in range(16)]
    col=grad(*pts[0],*pts[-1],'302b46','494059','25233b')
    dot(*pts[-1],r[-1],cream,ink,3)
    tube(pts,r,col,ink,3.6)
    for i in (4,6,8,10):
        tube(pts[i:i+2],[r[i],r[i+1]],'2b263f')
    tube(pts[12:],r[12:],grad(*pts[12],*pts[-1],buff,cream))
    dot(*pts[-1],r[-1]-.5,cream)
    if puff:
        for i in range(2,12):
            with g(*pts[i],ang(pts[i-1],pts[i])):
                for side in [-1,1]:
                    with g(0,0,0,1,side):
                        path([(-5,r[i]-6),(23,r[i]+10*puff),(11,r[i]-12)],'302c44')
def collar(p,a,t,swing=0):
    with g(*p,a):
        path([(-70,-14),(-38,-2,51,-4,71,-19),(72,3),(38,20,-42,25,-72,6)],grad(-52,0,36,0,'ab1833','f13830','ff6337'),ink,3)
        line([(-64,-8),(0,8,65,-10)],'ff8851',2)
        with g(41,10,swing-a+.09*sin(5*t)):
            box(-6,-4,13,17,'efad4f',ink,2,r=4)
            dot(0,24,15,'ffae21',ink,3)
            el(-3,20,10,8,'ffda4c')
            dot(2,29,4,ink)
            seg((2,31),(1,38),ink,2)
            el(-7,18,4,2,'fff7ab',a=-.6)
def body(t,hip,sh,h,hfeet,ffeet,arch=0,lift=1,puff=0,tailcurve=None,swing=0,claw=0,near=False,hide=False,**face):
    # feet: far,near
    A=hip;B=sh;D=h
    tail(off(A,-51,-29),t,lift,puff,custom=tailcurve)
    hind(A,hfeet[0],True)
    front(B,ffeet[0],True)
    m=mix(A,B,.46)
    backH=off(m,0,-79-arch*.92)
    jaw=off(D,18,31)
    n=direction(B,D)
    v=norm(n)
    neckback=add(mix(B,D,.76),mul(v,-71))
    throat=add(mix(B,D,.76),mul(v,69))
    P=[off(A,-77,37),off(A,-80,-19),off(A,-59,-61-arch*.16),off(A,-22,-80-arch*.49),backH,off(mix(m,B,.76),0,-79-arch*.6),neckback,off(D,0,-33),throat,off(B,69,4),off(B,35,69),off(m,23,82-arch*.48),off(A,0,81)]
    p=spline(P,True,.93)
    path(p,fur(min(backH[1],A[1]-78),200),ink,4)
    with g():
        path(p,close=True);clip()
        q=spline([off(A,-111,16),off(A,16,25),off(m,12,45-arch*.45),off(B,4,17)])
        path(q+[off(B,87,85),off(m,25,181),off(A,-109,132)],'1b192f')
        path(spline([off(m,11,81-arch*.44),off(B,26,-1),add(neckback,mul(v,90)),D,off(D,150,100),off(B,98,130)],False),grad(*B,*D,cream,'cf826c','87515a'))
        # spine stripes
        for i in [0,1,2]:
            pt=mix(off(A,-30,-80-arch*.38),backH,.25+i*.31)
            path([off(pt,-17,-18),off(pt,0,32+8*i),off(pt,16,-18)],'332d48')
        tube(P[1:6],[3.2,6,5,2,0],rim)
        if arch<36:flick([off(A,-78,-39),off(A,-62,-88),off(A,9,-104),off(m,4,-74-arch)],'ffc375',10)
    hind(A,hfeet[1])
    if not near and not hide:front(B,ffeet[1],claw=claw)
    # overlay
    collar(mix(B,D,.305),(ang(B,D)+pi*.5)*.79,t,swing)
    head(*D,t=t,**face)
    if near and not hide:front(B,ffeet[1],claw=claw)
def floorpaws(ps):
    for x,y,a in ps:
        if y>-71:shade(x,y*.18+2,55,max(2,10-y*.24),'251629',sat(.85+y*.009))
def stand(t,phase=None,reach=0,nod=0,raiseP=None,farP=None,backfeet=None,crouch=0,arch=0,lift=1,puff=0,swing=0,offset=0,shadow=True,**look):
    def foot(x,b):
        if phase==None:return (x,-17,0)
        p=(phase+b)%1
        if p<.59:return (x+315*(.295-p),-17,0)
        p=(p-.59)/.41
        return (x+93*(p*2-1)-38*sin(p*pi*2),-17-52*sin(pi*p)**1.16,1.12*sin(pi*p)*(1-p)**1.45)
    walk=phase!=None
    ph=phase or 0
    bob=sin((ph+.07)*T*2)*walk
    sh=(offset+reach*20,-216+bob*8+reach*35+crouch*115-arch*.4)
    hip=(-253+offset*.48+reach*13+crouch*45,-222-bob*9+crouch*89-arch*.34)
    h=off(sh,74+reach*62+nod*12, -97+5*sin(t*4)+reach*117+nod*25+crouch*42)
    hf=backfeet or [foot(hip[0]-13-(i*83-41)*(1-walk)-offset*.48,.19+i*.5)for i in range(2)]
    ff=[farP or foot(12+(1-walk)*27,0),raiseP or foot(-13-(1-walk)*15,.5)]
    if shadow:ground(-110,0,306,38);floorpaws(hf+ff)
    body(t,hip,sh,h,hf,ff,arch,lift,puff,swing=swing+.23*bob,**look)
def cycle(p,keys):
    i=int((p%1)*len(keys))
    j=(p%1)*len(keys)-i
    a,b,d,e=[keys[q%len(keys)] for q in [i-1,i,i+1,i+2]]
    return bez(b,add(b,mul(sub(d,a),1/6)),sub(d,mul(sub(e,b),1/6)),d,j)
def run(t,p,dodge=0,shadow=True,**look):
    p=p%1
    # contact .91-.13 fore, .2-.43 aft
    F=[(29,-17),(-77,-17),(-161,-62),(-138,-97),(-83,-104),(2,-132),(107,-149),(207,-142),(239,-112),(239,-85),(210,-54),(134,-18)]
    R=[(-262,-94),(-152,-68),(-90,-40),(-99,-17),(-205,-17),(-312,-17),(-434,-70),(-527,-163),(-555,-216),(-532,-203),(-446,-175),(-369,-132)]
    sh=cycle(p,[(1,-174),(-29,-181),(-59,-199),(-74,-193),(-35,-196),(-2,-208),(25,-200),(49,-202),(53,-199),(44,-187),(37,-189),(30,-190)])
    h=off(sh,114+18*cos(p*T),-42+22*cos(p*T))
    hip=cycle(p,[(-260,-223),(-240,-222),(-212,-201),(-218,-180),(-239,-178),(-255,-177),(-268,-193),(-290,-205),(-309,-237),(-311,-240),(-299,-228),(-284,-232)])
    hf=[];ff=[]
    for i in [-1,1]:
        q=(p+.053*i)%1
        hf.append((*cycle(q,R),k(q,0,.75,.21,0,.41,0,.57,1.6,.86,1.33,1,.75)))
        ff.append((*cycle(q,F),k(q,0,0,.09,0,.24,1.42,.39,1.13,.58,-.46,.79,-.26,.93,0,1,0)))
    if shadow:ground(-106,0,390,39);floorpaws(hf+ff)
    style=dict(yaw=.94,pitch=.02+.1*sin(p*T),flat=.79,gaze=(.83,-.02),pupil=.67,danger=.29)
    style.update(look)
    body(t,hip,sh,h,hf,ff,arch=45*sin((p+.06)*T)+35,lift=.12+.08*sin(p*T),swing=1.05+.38*cos(p*T),**style)
