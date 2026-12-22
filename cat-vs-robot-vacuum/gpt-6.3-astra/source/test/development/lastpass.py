p='movie.py'
s=open(p).read()
def ch(a,b):
    global s
    assert a in s, a
    s=s.replace(a,b)
ch('def ruin():','''def hole(px,py,w=1,seed=55):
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
def ruin():''')
ch('    # uprooted lamp','''    # the strip of torn curtain
    with g(-1172,-2091,.19,1.41):
        path([(-107,0),(89,-10),(44,461),(121,791),(169,1023),(105,966),(84,1107),(24,1037),(-21,1081),(-34,1022),(-73,1048),(-54,681)],grad(-112,911,131,831,'a44639','ffe394','e8864e','aa4343'),m,3)
        for a in range(4):
            path([(24*a,0),(41*a-51,983),(19*a,753)],fade('a43f3a',.43))
        for a in range(3):path([(-23+32*a,896),(6+23*a,955),(-4+33*a,928)],'6a3d46')
    # uprooted lamp''')
ch('    # scratched wallpaper and flying stuffing','''    hole(463,-561,1.35)
    hole(1473,-337,1.03,321)
    hole(657,-269,.9,91)
    # place where the framed print was
    path([(651,-1954),(1281,-1954),(1281,-1054),(647,-1054)],fade('b6e2a5',.27))
    line([(731,-1531),(886,-1396),(876,-1358),(949,-1326),(972,-1155)],'30364a',7)
    line([(1000,-1357),(957,-1468),(969,-1478),(804,-1729),(907,-1657),(899,-1715)],'2c4551',7)
    for j in range(5):
        with g(-1692+4*j,0,j*.428):book(0,-28,77,312,swatches[j])
    # scratched wallpaper and flying stuffing''')
ch('    frame(1537,16,382,424,.46,1)','''    frame(1768,16,382,424,.46,1)
    for j in range(3):
        with g(430+j*18,-21):
            path([(-119,129),(224,119),(419,131),(619,119),(1183,178),(674,168),(212,147)],fade('642632',.79))
        with g(-1214,-84+j*42,-.27):
            path([(-58,49),(509,7),(597,18),(610,0),(782,-2),(642,16),(614,37),(440,27)],'833831','ffb65b',3)''')
ch('    for j in range(5):\n        x=R.uniform(-1601,1193)','''    for i in range(139):
        x=R.gauss(-665,189)
        if x<-244:
            el(x,R.gauss(25,41),R.uniform(4,21),R.uniform(2,9),R.choice([m,'512335','813b35']))
    for j in range(5):
        x=R.uniform(-1601,1193)''')
ch('    for j in range(112):','''    for i in range(21):
        with g(R.uniform(-1999,1980),R.uniform(59,413),R.uniform(-.57,.6),R.uniform(.45,1.07)):
            if i%6==0:
                book(0,38,83,271,swatches[i%9],pi/2)
                continue
            path([(-101,0),(-66,-43),(16,-29),(53,-34),(114,-11),(81,16),(-46,1)],'f9e4b6',m,2)
            for j in range(4):seg((j*4-51,4*j-24),(54,j*5-17),'b58b70',2)
    for j in range(158):''')
ch('        with g(-245*S(t,.714,.93),0):','        with g(0,0):')
ch('    el(0,y*.55,101,abs(y)*.491,C.fur(y,-y),ink,4)','''    el(0,y*.55,103,abs(y)*.52,C.fur(y,-y),ink,4)''')
ch('            C.limb([(62,y+74),(67,-96),(51,-22)],[32,25,19])\n            C.paw(51,-16,0,scale=.97)\n            path([(29,y+56),(59,y+70),(95,y+102),(95,y+56)],\'282640\')','''            path([(30,y+80),(81,y+50,97,y+95,87,-88),(79,-65,72,-32,69,-19),(37,-14),(20,-69,36,-124,30,y+80)],grad(68,y+98,22,-29,'25213b','31304c','1c1a30'))
            flick([(81,y+94),(108,-163),(84,-112),(71,-27)],'19152b',4)
            flick([(30,-29),(31,-85),(44,-119),(29,y+83)],ink,5)
            path([(26,-46),(36,-49),(42,-57),(58,-49),(76,-54),(71,-14),(29,-17)],cream)
            C.paw(51,-16,0,scale=.97)
            path([(30,-41),(71,-37),(69,-18),(65,-13),(33,-17)],cream)''')
ch('    with g(0,y+91):\n        C.collar((0,0),0,t,.23*sin(t*4))','''    with g(0,y+82,0,1.25,1.09):
        C.collar((0,0),0,t,.21*sin(t*4))''')
ch('pitch=-.24*up-.11*over','pitch=-.372*up-.13*over')
ch('            if f<2:duel(1.25)','            if f<2:duel(1.25+f/48)')
ch('                with g(-226+37*S(t,.07,.28),-86*bump(t,.04,.208,.376)):\n                    sitting(t,up=.83*S(t,.32,.61),squash=bump(t,.224,.396,.54),yaw=.66-.641*S(t,.14,.39),flat=.76-.61*S(t,.19,.47),eyes=(.77-1.03*S(t,.19,.39),-.68),blink=spot(t,.29),twitch=(.27*spot(t,1.09),.16*spot(t,1.08)))','''                if f<6:
                    u=S(t,.052,.25)
                    ground(-344+113*u,0,235,28)
                    C.body(t,(-466+126*u,-152-16*u),(-299+86*u,-214-47*u),(-212+12*u,-294-66*u),[(-398+174*u,-17,0),(-485+202*u,-17,0)],[(-97-68*u,-199+29*u,.27),(-75-104*u,-247+94*u,.66)],yaw=.88-.59*u,pitch=.15-.18*u,danger=.67*(1-u),flat=.8,lift=.42-.26*u,arch=16,gaze=(.63,-.54))
                else:
                    with g(-189,-86*bump(t,.05,.219,.376)):
                        sitting(t,up=.97*S(t,.32,.61),squash=.88*bump(t,.224,.396,.54),yaw=.545-.53*S(t,.159,.392),flat=.76-.61*S(t,.19,.47),eyes=(.77-1.03*S(t,.19,.39),-.73),blink=spot(t,.29),twitch=(.27*spot(t,1.09),.16*spot(t,1.08)))''')
ch('with focus(-116,-291-99*u,.848-.429*u):','with focus(-116,-291-175*u,.848-.506*u):')
ch('            sitting(t+1.88,up=.74,yaw=k(t,0,-.06,.8,.046,1.22,-.18,1.66,.035,4.2,-.033),eyes=(k(t,0,.31,.637,.2,1.009,-.46,1.32,-.56,1.42,.09),-.73),twitch=(.335*spot(t,2.07),0),blink=spot(t,2.08))','''            shock=bump(t,3.22,3.35,3.61)
            sitting(t+1.88,up=1-.42*shock,squash=.56*shock,yaw=k(t,0,-.06,.8,.046,1.22,-.18,1.66,.035,3.195,.04,3.45,.38,4.2,-.033),eyes=(k(t,0,.31,.637,.2,1.009,-.46,1.32,-.56,1.42,.09,3.14,.09,3.28,.86,3.61,.92,3.89,.023),-.86+.51*shock),twitch=(.335*spot(t,2.07),.31*shock),blink=spot(t,2.08)+shock,flat=.17+.59*shock)''')
ch('        if t<3.46:\n            frame(817,-1076+1619*max(t-2.48,0)**2,641,873,-.19-1.06*max(t-2.43,0))','''        fall=sat(t-2.48,0,.81)
        settle=max(0,t-3.29)
        angle=-.19-1.23*(fall/.81)**2-.21*S(t,3.294,3.53)+.063*sin(settle*18)*exp(-4*settle)
        with g(763+131*fall*fall,-1509+1748*fall**2-81*abs(sin(12*settle))*exp(-4*settle),angle):
            frame(0,436,641,873)
        if t>3.28:
            n=t-3.28
            R=setrnd(7)
            for i in range(20):
                feather(602+R.uniform(-601,967)*n,28-R.uniform(74,843)*n+991*n*n,6*n+i,.85)''')
ch('pants(-498+731*v,1124,-1,2.48','pants(-536+621*v,1060,-1,2.19')
ch('pants(2162-773*v,1072,1,2.66','pants(2187-668*v,1026,1,2.28')
ch('with focus(0,-189-29*d,1.93+.41*d):','with focus(0,-198-31*d,1.85+.29*d):')
ch('-.24),blink=bump(t,1.013','-.41),blink=bump(t,1.013')
open(p,'w').write(s)
