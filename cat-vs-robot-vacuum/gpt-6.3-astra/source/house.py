from ink import *
from cat import ink,cream,rim
m='4f333b'
wdark='62313a'
peach='ffc272'
light='ffe8a5'
wood='b9512e'
leafc=['195257','23716a','55834e','a3aa4d','406b47','23605b']
swatches=['d56544','e4973d','9b4742','24595d','699e96','ebba7d','9b4544','73405a','40334a','466580']
def setrnd(seed):return random.Random(seed)
def chip(x,y,w,h,color='fff8d2',a=0):
    with g(x,y,a):
        path([(0,1),(w*.3,0),(w,h*.5),(w*.24,h)],color)
def woodgrain(x,y,w,h,n=30,hue='682334',seed=513):
    rr=setrnd(seed)
    for i in range(n):
        sz=rr.uniform(.025,.32)*w
        X=x+rr.uniform(0,w-sz)
        Y=y+rr.uniform(0,h)
        chip(X,Y,sz,rr.uniform(.5,2.8),fade(hue if i%4 else 'ffdc8e',rr.uniform(.04,.2)))
        if i%5==1:el(X,Y,4,1,fade(hue,.27))
def stem(x,y,rotat=0,s=1,color=0):
    with g(x,y,rotat,s):
        path([(0,0),(4,-28,-44,-112,2,-161),(42,-91,33,-43,0,0)],leafc[color])
        path([(0,0),(8,-18,-16,-116,2,-161),(42,-91,33,-43,0,0)],fade('ffe564',.16))
        flick([(1,7),(8,-39),(-5,-83),(1,-137)],'bdb758',3)
        for j in [1,-1]:
            flick([(1,-62),(j*16,-86),(j*16,-94),(j*17,-99)],fade('002823',.34),1.3)
def plant(x=0,y=0,s=1,seed=287,pot='d45932'):
    rand=setrnd(seed)
    with g(x,y,0,s):
        ground(0,0,83,15)
        for i in range(19):
            a=rand.uniform(-1.53,1.5)
            stem(rand.uniform(-51,49),-108,a,rand.uniform(.6,1.74)*(1-abs(a)*.24),rand.randrange(6))
        path([(-84,-113),(84,-113),(58,-7),(43,8,-39,8,-58,-7)],grad(-74,-27,72,-29,blend(pot,cream,.37),pot,blend(pot,m,.72)),m,3)
        box(-87,-119,174,28,grad(-81,-90,77,-98,blend(pot,cream,.66),pot,blend(pot,m,.56)),m,3,4)
        seg((-73,-84),(69,-84),fade(m,.35),8)
        for j in range(3):seg((-61+j*2,-42+j*7),(60-j*2,-42+j*7),cream if j==1 else 'ffb850',3)
        for i in range(6):stem(rand.uniform(-50,48),-113,rand.uniform(-1.4,1.4),rand.uniform(.36,.7),rand.randrange(6))
def vine(x,y,a=0,s=1,seed=61):
    rand=setrnd(seed)
    with g(x,y,a,s):
        line([(0,0),(-39,85,16,258,-19,395)],'234850',4)
        for i in range(17):
            side=(-1)**i
            with g(-12,22*i,rand.uniform(-.9,.3)*side,side*(1-i/29),1-i/29):
                path([(0,0),(17,-10,70,-6,58,40),(49,49,27,26,3,18),(-8,13,-4,6,0,0)],leafc[rand.randrange(6)])
                flick([(1,5),(24,3),(44,22),(54,37)],fade(light,.56),2)
def fish(x=0,y=0,s=1,col='eb5530'):
    with g(x,y,0,s):
        path([(-38,0),(-8,-32,27,-26,37,-1),(-2,32,-23,17,-38,0)],col)
        path([(29,1),(51,-18),(49,17)],col)
        dot(-20,-4,4,ink)
        path([(14,0),(-2,-10),(1,10)],cream)
def vase(x=0,y=0,s=1,crack=0):
    # blue and white school of fish
    with g(x,y,0,s):
        cobalt='15507d'
        P=[(-65,-6),(-69,-22,-56,-24,-59,-31),(-156,-107,-108,-175,-71,-198),(-43,-218,-40,-238,-40,-267),(-55,-268,-56,-279,-51,-285),(-33,-293,34,-293,51,-285),(55,-279,53,-267,40,-267),(40,-220,53,-214,72,-198),(115,-164,149,-101,59,-31),(57,-21,71,-23,64,-6),(35,5,-39,5,-65,-6)]
        path(P,grad(-100,-114,117,-127,'fff4be','fffce1','94cee0','447297'),m,3.8)
        with g():
            path(P,close=True);clip()
            for j,z in enumerate([-274,-245,-218,-202,-176,-165,-65,-55,-30,-14]):
                line([(-131,z-15),(3,z+12,131,z-15)],cobalt,10 if j%3==0 else 3)
            for j in range(6):
                with g((j-2.5)*43,-54):
                    path([(-18,-11),(2,-34,21,-3),(0,-20,-18,-11)],cobalt)
            for i in range(8):
                with g((i-3.5)*25,-183):
                    path([(-14,0),(0,-18,11,0)],cobalt)
                    dot(0,-1,2,cream)
            fish(-55,-122,.94,cobalt)
            fish(44,-106,.95)
            for i in [-1,1]:dot(i*93,-109,7,cobalt)
            el(81,-93,61,115,fade('263b75',.23),a=.46)
            el(-59,-159,21,11,fade('fffae4',.81),a=-1.03)
            el(-76,-129,5,8,sunlit)
            if crack:line([(-14,-286),(8,-236),(-8,-192),(-51,-150),(-28,-98),(-40,-75),(24,-16)],ink,2)
        el(0,-281,43,6,cobalt,m,1)
sunlit='fff8d7'
def book(x=0,y=0,w=44,h=206,col='a24a39',a=0):
    with g(x,y,a):
        box(-w/2,-h,w,h,grad(-w*.5,0,w*.5,0,blend(col,'28182d',.44),col,blend(col,'311d34',.26)),m,2,4)
        seg((-w*.43,-h+5),(-w*.43,-3),fade(light,.48),2)
        for v in [-12,-19,-h+21]:
            seg((-w*.47,v),(w*.47,v),fade(light,.72),3)
        box(-w*.23,-h*.76,w*.48,h*.28,fade('ffefd1',.64),r=1.4)
        for i in range(3):box(-w*.15+i*w*.11,-h*.72,2,h*(.2-.024*i),fade(m,.63))
def books(x,y,n,h=204,seed=99):
    R=setrnd(seed)
    for j in range(n):
        w=R.uniform(24,56)
        book(x+w/2,y,w,R.uniform(h*.75,h*1.11),R.choice(swatches))
        x+=w+1
def frame(x,y,w,h,a=0,theme=0):
    with g(x,y,a):
        box(-w*.47,12-h,w,h,fade('271830',.29),r=5)
        box(-w*.5,-h,w,h,grad(-w/2,-h,w/2,0,'9e5741',m),wdark,3,4)
        box(10-w*.5,10-h,w-20,h-20,'ffe6ba','d99256',4)
        with g(0,-h*.5,0,(w-50)/250,(h-50)/303):
            box(-125,-151,250,302);clip()
            paint(grad(-8,-177,6,47,'519198' if theme else 'e28b53','fff3ca'))
            dot(22,-58,54,'ffe58a' if not theme else 'ee6635')
            for i,col in enumerate(['ce6455','aa4351','66324a','2e3045']):
                path([(130,149),(130,1+i*31),(-88+i*24,-134+47*i),(i*55-90,-14+i*39),(-130,i*43-31),(-130,171)],col if not theme else ['548990','216272','273b53','1c283f'][i])
            for v in [0,1,2]:
                line([(-70+v*46,-102+v*31),(-65+v*46,-102+v*31,-60+v*46,-96+v*31),(-54+v*46,-104+v*31,-47+v*46,-103+v*31)],m,3)
            path([(-120,-169),(108,-169),(-118,145)],fade(sunlit,.147))
def lamp(x,y,s=1,angle=0):
    with g(x,y,angle,s):
        el(0,-7,124,18,'463443',ink,3)
        el(0,-15,117,17,'bc7450',ink,2)
        el(0,-19,103,14,'edaa5c',m,2)
        box(-9,-947,18,930,grad(-8,0,8,0,'e38d56','ffc262','5b403c'),m,2)
        for j in [-922,-830,-53]:box(-17,j,34,29,'b96949',m,3,7)
        seg((81,-984),(81,-718),m,2)
        dot(81,-714,11,'cc5b38',m,2)
        path([(-228,-826),(-153,-1120),(153,-1120),(228,-826)],grad(-220,-902,197,-930,'fd994b','ffe688','ffc55d','bd5031'),wdark,4)
        for j in range(19):
            seg(((j-9)*16,-1117),((j-9)*24,-827),fade(m,.22),4)
        el(0,-826,228,14,light,m,3)
        shade(-42,-832,389,291,'ffe762',.24)
def cushion(x,y,a,col='e8a246',s=1):
    with g(x,y,a,s):
        P=[(-152,-277),(-108,-255,85,-255,132,-289),(108,-195,122,-28,149,12),(-4,-11,-69,10,-147,17),(-117,-51,-137,-201,-152,-277)]
        path(P,grad(-41,-282,48,-14,blend(col,cream,.23),col,blend(col,m,.43)),m,3)
        with g():
            path(P,close=True);clip()
            for j in range(4):
                for i in range(4):
                    with g(-115+i*75,-240+j*75):
                        path([(0,-28),(34,0),(0,28),(-31,0)],fade('fff8b7',.44))
                        dot(0,0,8,col)
            path([(-141,-258),(-85,-214,-101,-191),(-124,-240,-113,-20,-23,-14),(98,-20,148,-55),(180,83),(-160,56)],fade(m,.22))
def couch(x,y,broken=False):
    with g(x,y):
        ground(0,0,886,71)
        for i in [-1,1]:
            path([(596*i,-127),(635*i,-121),(657*i,0),(631*i,1)],'563036',m,3)
        box(-641,-694,1282,563,grad(-470,-741,311,-155,'ea7441','cc4532','85283d'),m,6,107)
        for i in [-1,1]:
            with g(310*i,-489):
                box(-307,-208,614,413,grad(-156,-181,41,204,'ff9751','de5833','a93538'),m,4,60)
                box(-291,-193,582,381,None,fade('ffdf92',.55),3,57)
                for j in [-1,0,1]:
                    shade(j*142,0,49,55,'823039',.6)
                    dot(j*142,0,9,'a83837',m,2)
        box(-680,-244,1360,146,'8f3037',m,4,32)
        for i in [-1,1]:
            box(295*i-295,-324,586,159,grad(0,-322,0,-161,'ffa34d','d4512c','b53a34'),m,4,41)
            line([(295*i-273,-282),(295*i+273,-282)],'ffce70',4)
        if not broken:
            cushion(390,-312,.39,'2c8276',1.18);cushion(315,-298,-.3,'efb63f',.86)
            cushion(-386,-298,-.29,'edb453',1.05)
        else:
            for v in (-450,-322,-217,225,291,385):
                path([(v,-601),(v+68,-501),(v+41,-500),(v+129,-351),(v+15,-498),(v+29,-496)],wdark)
                for j in range(4):el(v+25-6*j,-480-j*5,21,15,cream)
        for i in [-1,1]:
            box(624*i-88,-465,176,348,grad(i*603,-496,i*710,-201,'f38647','da4f32','932437'),m,4,63)
            el(624*i,-415,71,26,fade('ffa352',.46))
def console(x,y,w=1420,damage=False):
    with g(x,y):
        ground(w/2,-7,w*.67,55)
        for X in [56,w-63]:
            path([(X,-136),(X+48,-121),(X+4,-6),(X-27,-3)],wdark,m,3)
        box(17,-617,w-34,495,'793334','532733',5,13)
        for X in [28,w-417]:
            with g(X,-604,.08 if damage and X==28 else 0):
                box(0,0,391,464,grad(0,0,315,488,'c36632','a54729','793436'),m,4,5)
                box(11,12,367,437,None,'dc793c',3,4)
                for i in range(24):
                    box(18+15*i,20,8,420,'883633',r=4)
                    box(23+15*i,23,4,411,'e69045',r=2)
                M=353 if X<100 else 35
                box(M-19,162,38,82,m,r=19)
                box(M-13,168,21,72,'ffaa4d',m,2,11)
        box(427,-606,w-851,473,'4a222c',m,2)
        books(448,-394,9,171)
        if not damage:books(445,-146,12,178,143)
        for j in range(3):book(475+182,-164-j*36,35,209,swatches[j+6],pi*.5)
        box(416,-390,w-834,21,wood,m,3)
        box(0,-653,w,45,grad(0,-658,0,-604,'ed9149','a74126','6d2d34'),m,3,8)
        woodgrain(2,-651,w-4,32)
        box(-8,-670,w+16,26,grad(0,-672,0,-636,'ffdc89','e5873c','c3552a'),m,3,4)
        seg((0,-666),(w,-666),light,3)
def objects(x,y,show=True):
    plant(x+95,y,.88,99,'358177')
    frame(x+324,y,254,330,-.08)
    books(x+480,y,5,215)
    if show:
        vase(x+929,y)
        frame(x+1190,y,143,177,.05,1)
        plant(x+1334,y,.605)
def window(x,y,w=1110,h=1595):
    rand=setrnd(1104)
    with g(x,y):
        box(-w*.5-50,-h-22,w+114,h+113,fade('173343',.39))
        box(-w*.5-41,-h-34,w+82,h+77,'ffda9c',m,3)
        with g():
            box(-w*.5,-h,w,h);clip()
            paint(grad(0,-1232,0,-184,'5fc7df','ffffd5','ffeda7'))
            for i in range(26):
                X=rand.uniform(-720,680);Y=rand.uniform(-1422,-628)
                el(X,Y,rand.uniform(100,341),rand.uniform(9,33),fade('ffffdf',.56))
            for i in range(12):
                X=-635+i*118
                Y=rand.uniform(-634,-202)
                box(X,Y,196,890,'e6bd91' if i%2 else 'bbbbb2')
                box(X+147,Y,49,783,'93a7ac')
                box(X-4,Y,202,17,'fff1ab')
                for j in range(5):
                    for l in range(4):
                        box(X+17+29*l,Y+39+j*61,15,34,'a59fa1')
            for j in range(3):
                for i in range(24):
                    X=rand.uniform(-756,703);Y=rand.uniform(-441,91)+j*102
                    color=rand.choice(['ffdb59','ffb146','dc9848','c59741','ed9a4b'] if j==0 else ['b4a54e','ffb041','d07840','bb7a3c'])
                    r=rand.uniform(53,182)
                    el(X,Y,r,r*.85,color)
                    for n in range(22):
                        R=rand.uniform(5,26);a=n*2.39
                        el(X+cos(a)*r,Y+sin(a)*r*.82,R,R*.97,color)
            for i in range(8):
                path([(-w*.5+95*i,-h),(222+i*95,-h),(-w*.5+i*95-502,0),(-w*.5+i*95-623,0)],fade('fffbea',.081))
            box(-666,-h,1332,h,grad(0,-1060,0,0,fade('ffffbf',.06),fade('fff9bf',.53)))
            for j in range(3):
                for i in [-1,0,1]:
                    X=(w/3)*i
                    Y=-h/3*(j+1)
                    box(X-w/6+3,Y+3,w/3-6,h/3-5,None,'c88c60',10)
                    box(X-w/6,Y,w/3,h/3,None,'fffbd0',17)
        box(-w*.5-75,1,w+150,44,grad(0,-1,0,46,'fffbc9','e8a967','bd7056'),m,2,4)
        seg((-w*.5-67,4),(w*.5+67,4),'fffada',5)
        for i in [-1,1]:
            with g(i*(w/2+25),-h,0,i,1):
                path([(-247,0),(-155,487,-90,950,-34,h-277),(-114,h+311),(183,h+370),(125,400),(166,0)],grad(-141,60,145,43,'ffd793','fff3b5','f3aa6e','ba6756'))
                for j in range(5):
                    x=-235+j*69
                    path([(x,0),(-58+j*36,h-235),(23*j-82,h+314),(j*35-81,h-246)],fade('b64941',.26))
                path([(-54,h-315),(13,h-251,151,h-262),(151,h-222),(28,h-230,-52,h-277)],'bf753b')
                seg((-51,h-307),(151,h-253),light,6)
        shade(0,-767,1180,1266,'ffec96',.4)
def walls():
    box(-8500,-3556,17000,3580,grad(0,-2032,0,0,'204959','386568','508482','346364'))
    for i in range(-26,25):
        box(i*226,-574,210,487,None,fade('194058',.53),7,3)
        box(i*226+4,-567,209,484,None,fade('78ae91',.39),5)
    for sy,h,col in [(-625,38,'619581'),(-601,16,'30635d'),(-580,9,'244a53'),(-99,112,'635052'),(-82,88,'995343'),(-91,11,'f89651'),(-11,26,'442838')]:
        box(-5600,sy,11200,h,col)
    for i in range(-24,26):
        box(i*225,-2728,3,2080,fade('153046',.09))
def floorboards(z=0,vanish=0,horizon=-376):
    # convergence
    with g(0,z):
        box(-7000,0,14000,4840,grad(-220,-48,68,734,'94504a','da7940','eca357','a44537'))
        r=setrnd(128)
        # planks extending across
        y=0
        while y<2500:
            h=32+y*.167
            x=-5160+r.uniform(-35,251)
            while x<4720:
                w=r.uniform(520,1060)*(1+y/694)
                d=(x-vanish)*h/(y-horizon)
                D=(x+w-vanish)*h/(y-horizon)
                path([(x,y),(x+w,y),(x+w+D,y+h),(x+d,y+h)],fade(r.choice(['f2953d','a4372c','ffdd89','f7b54a','8b3443']),.19),fade('763037',.64),2)
                seg((x+5,y+2),(x+w,y+2),fade('ffdc89',.52),2)
                woodgrain(x+max(d,0),y+3,w-abs(d),h-6,13,seed=r.randrange(7777))
                x+=w
            y+=h
        box(-6098,-2,12196,181,grad(0,-2,0,180,fade('321c31',.66),fade('632236',.03)))
        for i in range(3):
            for j in range(5):
                x=-853+304*i-1700*j*.246;y=j*167
                path([(x,y),(x+260,y),(x-107,y+149),(x-376,y+149)],fade('ffea83',.32))
        shade(-984,143,1547,605,'ffd674',.48)
def radiator(x,y):
    with g(x,y):
        box(-430,-282,860,173,'7e493d')
        for i in range(16):
            X=-436+55*i
            box(X,-365,46,322,grad(X,-93,X+46,-101,'ad6c50','ffd68a','975142'),m,2,19)
            box(X+7,-353,14,271,fade('fff4b6',.43),r=7)
        for x in [-376,366]:box(x,-56,31,52,'763f39',m,2)
def room(x=0,y=0,broken=False,detail=1,props=True):
    # back wall baseline at -156
    with g(x,y):
        with g(0,-153):
            walls()
            window(-399,-510)
            window(-3657,-487,1101)
            frame(-1740,-943,740,968,.112 if broken else 0,1)
            frame(-2514,-712,374,498,-.36 if broken else .02)
            if not broken:frame(995,-904,641,873)
            frame(1495,-1098,242,249,.416 if broken else 0,1)
            radiator(-390,-11)
        floorboards(-151)
        plant(-2952,-85,2.35,355)
        lamp(2195,-96,1.3)
        console(-2570,-68,damage=broken)
        if props:objects(-2570,-738,not broken)
        couch(1191,-99,broken)
        if not broken:
            lamp(394,-107,1.12)
            plant(223,-52,1.05)
        shade(-277,-963,1870,1571,'ffdf7d',.29)
def mote(t,x=0,y=0,sz=1):
    r=setrnd(223)
    for i in range(65):
        X=(r.random()*1800+32*t+54*sin(i+t*.8)-x)%1800-100
        Y=(r.random()*1150-23*t+26*sin(i*7+t*1.2)-y)%1150-125
        u=r.uniform(.5,3.45)*sz
        dot(X,Y,u,fade('fffede',(.6+.38*sin(i*6+t*1.33))*(1-u*.12)))
if __name__=='__main__':
    import machine,cat
    start();paint(ink)
    with g(650,721,s=.98):
        room()
        blur(2.8)
        cat.stand(1.44,yaw=.73,pitch=.31,gaze=(.98,.62))
        machine.bot(1,546,28,turn=pi,p=.21)
    mote(1)
    save('test/home.png')
