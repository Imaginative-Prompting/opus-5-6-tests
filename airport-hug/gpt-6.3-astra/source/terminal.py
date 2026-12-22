import draw as d
from draw import *
def cloud(x,y,s,rng):
    with G(x,y,s):
        pts=[(-232,10)]
        px=-203
        for _ in range(12):
            w=rng.randrange(10,55)
            h=rng.randrange(4,29)
            if abs(px)<54:h*=2
            pts+=[(px-w*.52,11-h,px+w,2,px+w*1.1,10)]
            px+=w
        pts+=[(px+106,9),(px,20),(-220,12)]
        P(pts,L(0,-30,0,18,'fff0abde','ffdfada1','f0828574'))
        line([(-165,20),(-30,24,px+90,21)],'ffeabeac',2)
def aircraft(x,y,s,a=0,far=False):
    with G(x,y,s,a):
        shade='9e6b78' if far else '815875'
        # tail and far wing
        P('M-297 -4 L-413 -154 L-373 -152 L-198 -1 M-281 22 L-460 2 L-432 -2 L-212 -1 M6 5 L-135 -75 L-97 -73 L95 10',shade)
        P('M-305 -37 L-346 -88 L-294 -55 L-268 -32 Z','f6a069')
        P('M-387 -7 Q-352 -23 -176 -22 L207 -22 Q273 -22 296 6 Q327 13 329 25 Q322 45 251 48 L-144 49 Q-249 47 -381 8 Z',L(0,-21,0,47,'ffde9a','ffe9bc','e2a590','996679','6b5271'),shade,2)
        P('M265 -9 L289 -3 L299 6 L265 3 L257 -6 Z M253 -6 L260 2 L243 2 L240 -8 Z','694860')
        for q in range(-182,221,11):
            if q%100<15:continue
            B(q,0,5,9,shade,rad=2)
        for q in [-196,-9,215]:B(q,-6,13,38,None,shade,1.5,3)
        line('M-364 -12 Q-305 -21 -211 -20 L210 -20 Q259 -20 278 -9','fff3b5',5)
        P('M-72 19 L-281 68 L-341 72 L-359 53 L-348 78 L-280 82 L75 29 Z',L(-79,21,-78,66,'a76677','745675','865a72'),shade,2)
        P('M-73 19 L-294 69 L-282 70 L-56 23','ffc286')
        for xx in (-124,196):
            rod(xx,45,xx,80,shade,7)
            for e in (0,14):E(xx+e,81,11,11,shade)
        B(-64,42,86,46,L(0,42,0,89,'fac091',shade,'493e60'),rad=20)
        E(14,65,13,23,'553858',shade,4)
        E(15,65,3,5,'de8476')
        if far:B(-420,-165,801,287,'ffc0905a')
def sky(t):
    rng=random.Random(43267)
    B(-1200,-1200,4600,3400,L(-100,-660,20,625,'296791','69a8c1','f6c8b6','ffb481','ffe9a2'))
    wash(1101,403,1170,843,'ffefaeef')
    for i in range(62):
        x=rng.randint(-780,2830)
        y=rng.randint(-242,488)
        cloud(x+1.9*t,y,rng.uniform(.4,2.9),rng)
    for i in [0,5]:rod(-43,28+i,928,-236+i,'fffac287',2.3)
    for i in [0,3]:rod(2153,36+i,1345,319+i,'fffbbba0',2)
    # long slow landing
    with G(1730-70*t,165+10.4*t,-.34,-.048,.34):
        aircraft(0,0,1,far=True)
    E(1113,334,77,77,'fffde1')
    for j in range(2):
        x=-950
        while x<3000:
            w=rng.randint(11,52)
            h=rng.randint(9,106)
            y=565-h+41*j
            c='c784859b' if not j else 'b4767bad'
            B(x,y,w,h+36,c)
            if rng.random()<.53:B(x+w*.36,y-8,w*.31,10,c)
            if rng.random()<.34:rod(x+3,y-22,x+3,y,c,2)
            x+=w+1
    # tower, hangars, ramp
    B(-1200,575,4800,181,L(0,560,0,684,'f49978','ffcf86','af6b78'))
    for i in range(16):
        x=rng.randint(-1000,2700)
        B(x,571+rng.randint(1,67),rng.randint(17,275),3,'fffc9c')
    for x,y,s in [(444,574,1.23),(1980,564,.79)]:
        with G(x,y,s):
            B(-20,-173,40,187,L(-16,0,17,1,'996c7b','dc8a80','ffcf81'))
            P('M-17 -104 L-51 -154 L-56 -178 L57 -178 L50 -154 L16 -104',L(-52,0,56,0,'905675','c77775','ffcc73'))
            B(-43,-153,88,8,'875773')
            P('M-46 -155 L-61 -185 L61 -185 L46 -155 Z','6b5573')
            for p in range(9):rod(-55+p*14,-184,-41+p*10,-155,'dc8a72',2.5)
            B(-66,-193,132,8,'8b5567')
            B(-43,-205,86,12,'ad7471')
            for a,h in [(-32,23),(-4,64),(6,26),(22,40)]:
                rod(a,-199,a,-204-h,'785069',2.3)
            E(-4,-266,3.5,3.5,'ffd578')
    for x in range(-719,2600,330):
        rod(x,591,x,412,'885871',3)
        for j in (-1,1):
            rod(x,451,x+j*27,415,'885871',2)
            B(x+j*27-8,411,16,6,'8e5d69')
            E(x+j*27,414,6,3,'fffb9d')
    for x,y,s in ((778,556,.33),(2177,588,.4),(-336,557,.47)):
        aircraft(x,y,s)
    with G(0,0,-1,0,1):aircraft(-1741,546,.95)
    aircraft(50,543,.97)
    for x in [316,1301,2058,132,1173]:
        B(x,607,75,25,'9c6172',rad=5)
        B(x+7,612,13,11,'ffb871')
        for j in (13,63):E(x+j,632,6,6,'614661')
    wash(1100,385,925,655,'fffca4ea')
    wash(1107,323,519,501,'ffffdcff')
    E(1113,334,65,65,'fffff3')
def sign(x,y,s=1,label='Arrivals',extra='International',num='B'):
    with G(x,y,s):
        for q in (-360,364):
            rod(q,-950,q,5,'1b324b',8)
            rod(q+3,-950,q+3,5,'576478',2)
        B(-470,10,940,164,'2a1f38',rad=8)
        B(-470,0,940,164,L(-341,39,430,265,'12334b','202944','39334a'),'6d6974',3,6)
        B(-465,3,924,3,'899691')
        B(-465,157,931,3,'815868')
        B(-452,16,134,129,L(-384,144,-384,30,'ffa130','ffdf53'),rad=5)
        # airport pictograms
        with G(-381,75,.82,.29):
            P('M-69 -31 L-56 -31 L-38 -9 L-8 -9 L-42 -54 L-23 -54 L20 -9 L58 -9 Q82 1 58 9 L-46 9 Z','222744')
        rod(-431,120,-345,120,'222744',7)
        txt(label,-282,96,94,'fff8d8','Helvetica Neue',1)
        txt(extra,-277,135,29,'ffe8ab','Avenir Next',1)
        if num:
            rod(164,25,164,137,'cba179',2)
            txt(num,202,122,117,'ffd659','Helvetica Neue',1)
        P('M364 29 L422 86 L407 101 L375 67 L375 135 L353 135 L353 67 L319 101 L305 86 Z','ffd651')
def glazing():
    # reflected skylights
    for x in range(-968,2700,387):
        P([(x-420,-511),(x-67,-511),(x+580,696),(x+392,696)],'fff5d118')
        P([(x-122,-390),(x-109,-390),(x+424,696),(x+402,696)],'fff4cb29')
        rod(x+190,-450,x+190,697,'23395255',2.7)
    for y in [-337,23,396,634]:
        B(-830,y,3780,7,'403d55b1')
        B(-830,y+6,3780,3,'ffe798a5')
    # braced columns
    for x in range(-944,2791,545):
        for f in [1,-1]:
            P([(x,-321),(x+17*f,-307),(x+f*275,25),(x+f*272,28)],'334762')
            rod(x,575,x+f*161,-490,'483e595c',3)
            rod(x,632,x+f*220,-410,'5940559c',2)
        B(x-13,-532,26,1230,L(x-10,0,x+12,0,'242940','34455d','98646b'))
        B(x+11,-530,3,1220,'f59a68')
        for y in [-337,23,390,634]:
            B(x-16,y-6,32,26,'232d4a',rad=3)
            for i in [-9,9]:E(x+i,y+7,2.4,2.4,'ae7971')
        B(x-21,642,42,47,'363651')
    B(-900,667,3800,41,L(0,667,0,707,'a5656b','533d55','252c4f'))
    for y in (-310,-255,-87):
        B(-900,y,3910,13,'192740')
    P('M-620 -495 L2820 -495 L2820 -194 L-620 -107 Z',L(0,-406,0,-133,'242947','3a4c66'))
    for xx in range(-856,2875,153):
        rod(xx-180,-467,xx,-154,'131f3a',7)
        rod(xx-172,-467,xx+8,-154,'757479',2)
    B(-990,-179,3900,54,'192940')
    B(-990,-160,3900,3,'a88170')
    for i in range(-1000,2900,560):
        rod(i,-145,i+326,-145,'ffe8b2',12)
        wash(i+181,-145,275,36,'ffe2a44e')
def ground():
    B(-1200,687,4700,1300,L(-25,1200,30,631,'3b486b','936179','e99174','ffb37f'))
    wash(1072,817,1021,551,'ffe992fb')
    wash(1083,733,376,420,'fffbc8ed')
    for q in range(-14,15):
        x=942+q*226
        rod(x,687,942+(x-942)*4.6,1820,'3d305888',2)
        rod(x,689,945+(x-942)*4.6,1820,'ffdf9879',1)
    for y in [704,729,765,819,898,1016,1192,1457]:
        B(-1000,y,4400,2,'45294f91')
        B(-1000,y+2,4400,1.5,'fffcb37d')
    for x in range(-944,2791,545):
        B(x-12,689,24,899,L(0,685,0,1478,'261d499e','45205100'))
        for f in [1,-1]:
            P([(x,688),(x+280*f,1540),(x+384*f,1540),(x+23*f,688)],'231f5526')
    for y in [693,736,748,837,874,1020]:
        wash(1090+sin(y)*60,y,310+120*sin(y*16),7,'fffeb595')
def benches(x,y,s):
    with G(x,y,s):
        for i in range(5):
            x=i*116
            B(x-6,-72,114,9,'222643')
            P([(x,-184),(x+100,-184),(x+94,-87),(x+109,-70),(x+12,-70),(x+4,-89),()],L(x,-181,x+61,-70,'484360','292e4e','3f3b54'),'1b233e',4)
            rod(x+3,-182,x+97,-182,'ef9c74',3)
            line([(x,-68),(x-7,-117),(x+5,-117)],'2b2a45',6)
            if i in [0,2,4]:
                line([(x+44,-63),(x+42,-12),(x+20,-4)],'232440',11)
        B(-7,-65,595,7,'563958')
def rail(x,y,s,count=4):
    with G(x,y,s):
        for j in range(count):
            X=j*261
            rod(X,-169,X,-10,L(X-6,0,X+6,0,'232743','686478','2c2946','a96a66'),13)
            B(X-10,-178,20,35,'1b223b',rad=2)
            E(X,-6,36,7,'1f233c')
            if j:line([(X-260,-159),(X-131,-137,X,-159)],'342741',12)
def windows(t,furniture=1):
    sky(t)
    glazing()
    ground()
    wash(1106,346,538,590,'ffcc66a6')
    wash(1107,330,284,315,'fffbadc2')
    if furniture:
        for x in (-330,1677):
            benches(x,735,.72)
        rail(-685,768,.8,6)
        rail(1569,766,.8,6)
def schedule(x,y,s=1):
    with G(x,y,s):
        for v in (35,327):
            B(v,-694,13,691,'202c45')
            B(v+11,-694,3,686,'896675')
        B(-8,-10,418,532,'1e2137','676575',4)
        B(0,0,400,65,'ffbf51')
        txt('Arrivals',17,47,43,'18223b','Helvetica Neue',1)
        for i,c in enumerate(['ROME','TOKYO','PARIS','SEOUL','LIMA','MADRID','LONDON','DENVER','HONG KONG','OSLO','TAIPEI','CAIRO','BOSTON','MANILA']):
            y=69+i*32
            B(0,y,400,28,'243552' if i%2 else '27304c')
            for t,q in [('17:%02d'%(i*3+4),15),(c,116),('LANDED' if i<7 else 'ON TIME',288)]:
                txt(t,q,y+22,18,'97ffce' if q==288 and i<7 else 'fff2c5','Menlo',1)
def door_base(t):
    B(-700,-410,3600,2000,L(0,0,0,980,'182f50','6e8a9e','faad82'))
    for i in range(19):
        x=40+i*108
        B(x,105,9,816,'253451')
        B(x+7,123,2,829,'ebb898')
    for q in [230,451,663,773]:B(-290,q,2430,10,'384963')
    wash(751,730,700,580,'ffdb81')
    for i in range(6):
        a=1-i*.147
        y=841-641*a
        B(883-946*a,y,1920*a,36*a,'1d304d')
        for j in range(6):
            x=898+(j-2.6)*313*a
            rod(x,y+38*a,x+96*a,y+38*a,'fffad2',16*a)
            wash(x+44*a,y+38*a,169*a,55*a,'ffcd837a')
    B(-300,883,2580,331,L(0,888,0,1093,'b88478','e3b596','9a8c90'))
    for i in range(-1,3):
        x=240+i*1344
        B(x,0,245,1086,L(x,663,x+245,663,'182940','33516b','253850','774f59'))
        B(x,56,234,16,'23344c')
        B(x+236,24,8,924,'bd8e72')
        B(x,1018,248,67,'212740')
        if not i:schedule(-100,228,1.06)
    sign(1042,-45,1.07,'Arrivals','Baggage claim    /    Customs','B')
    for x in [452,1598]:
        B(x,130,14,907,'24304a')
        B(x,134,6,902,'f1a77a')
    rail(82,1077,1,2)
def doors(t):
    opening=sm(t,.12,1.97)
    for f in [-1,1]:
        x=1028+f*730*opening
        with G(x,0,f,0,1):
            B(0,142,582,1142,L(10,208,390,1062,'183c6090','7ebccc82','36588595'))
            P('M20 143 L202 143 L569 723 L569 922 Z','c3fafa33')
            B(0,143,17,1131,L(0,134,17,134,'a37166','2b344f','1e2340'))
            B(7,1249,581,51,'212c45')
            B(0,541,578,83,'e5fffab9')
            for k in range(13):B(k*46,637,22,10,'e7fffac4')
            with G(115,581,.8):
                P('M-36 -10 L10 -10 L-9 -31 L12 -31 L48 0 L12 31 L-9 31 L10 10 L-36 10','314762')
def roller(x,y,s,c='41647a',detail=False,angle=0):
    with G(x,y,s,angle):
        for X in (-71,64):
            B(X-10,-33,20,23,'14192f',rad=3)
            E(X,-11,12,12,'17182a')
            E(X,-11,6,6,'715167')
        for X in (-49,49):
            B(X-5,-424,11,239,L(X-5,-424,X+5,-424,'304264','9ea7ac','222842'))
            B(X-7,-365,14,105,'242e49')
        B(-61,-435,122,22,'18243a',rad=10)
        B(-25,-435,50,4,'d2855a',rad=2)
        B(-43,-291,86,37,None,'161d34',13,12)
        B(-104,-280,208,253,L(-102,-166,83,-170,'282740',c,c,'23334e'),'1f1b32',4,22)
        B(-58,-266,145,226,None,'161e36',3,15)
        for X in range(-41,82,23):
            rod(X,-239,X,-68,'2820376f',9)
            rod(X+3,-235,X+3,-72,'ffcf9271',3)
        B(-92,-273,6,240,'1d1f35')
        if detail:
            with G(-35,-293,.86,.31):
                line([(0,0),(-7,46),(21,69)],'f6a556',4)
                B(-17,43,50,89,'ffc569','952c3d',4,8)
                B(-11,58,38,56,'ffefc8')
                for X in range(-9,26,4):rod(X,72,X,99,'402444',1.55)
            with G(35,-97,1,-.27):
                B(-36,-20,72,39,'ffcf6b','ffe5ab',4,4)
                P('M-29 11 L-3 -13 L4 -2 L13 -10 L31 11','b33541')
            B(-21,-274,87,4,'edada0')
def extra(x,y,s,phase,kind=0,flip=False,bag=True,near=False):
    # Backlit travellers. stride length = 303
    p=phase*pi
    rng=random.Random(kind)
    dark='151b31' if near else '282240'
    mid=['353656','704453','394660','3d3650','976059','435470','55537a'][kind%7]
    light='ffb16e' if not near else '915968'
    hair='231c33' if not near else '13182d'
    face='96505a' if not near else '492d41'
    with G(x,y,-s if flip else s,0,s):
        h=-420-11*cos(2*p)
        for j in [-1,1]:
            foot=148*sin(p)*j
            yf=-28-50*max(0,-cos(p)*j)
            xx=foot*.56+48+31*cos(p)*j
            line([(0,h),(xx,h*.52),(foot,yf)],dark if j==-1 else '29263f' if not near else '191b30',74)
            B(foot-39,yf-18,113,45,dark,rad=17)
        with G(0,h):
            rod(-14,-252,102-104*sin(p),-17,dark,61)
            if kind%3==1:P('M-71 -79 L-116 148 L146 144 L74 -124 Z',mid)
            P('M-49 -284 Q-104 -269 -99 -177 L-113 63 Q-13 76 111 49 L90 -126 Q109 -242 41 -281 Z',L(0,-264,55,97,mid,dark),dark,5)
            P('M-58 -284 L-61 -212 L91 -32 L48 -178 L66 -248',dark+'86')
            if kind%2==0:B(-156,-238,110,221,hair,rad=32)
            P('M-25 -272 L-16 -331 L-46 -364 Q-47 -446 32 -432 Q89 -435 81 -382 L94 -360 L84 -357 L79 -320 L40 -312 L38 -279',face,dark,5)
            P('M-20 -292 Q-58 -317 -59 -367 Q-63 -435 -18 -448 Q55 -467 88 -410 Q63 -414 37 -392 L8 -339 L11 -316',hair)
            if kind%2:
                P('M-44 -412 Q-73 -311 -122 -275 L-13 -268 L5 -339 L42 -349 L53 -419',hair)
            if kind%4==2:
                E(-43,-435,40,35,hair)
            if kind%5==0:
                P('M-63 -391 Q-34 -480 64 -428 L86 -395 L149 -386 L74 -381',mid)
            line('M23 -443 Q85 -439 84 -381 M82 -378 L93 -361',light,5)
            P('M-59 -271 Q-28 -305 42 -295 L79 -248 L12 -262 L-37 -234',mid)
            if bag:
                wx=-135-12*cos(2*p)
                wy=-24
            else:wx=136*sin(p);wy=1-18*cos(p)
            rod(wx,wy,wx+9,wy+39,face,36)
            line([(-25,-221),(wx*.37-26,wy-73),(wx,wy)],mid if not near else '211e35',66)
            if bag:
                with G(wx+12,wy+23,1,.27):
                    roller(0,423,1,'493151' if not near else '171c32')
                E(wx+10,wy+25,26,23,face)
                rod(wx-6,wy-3,wx+4,wy+14,dark,59)
def airport_dust(t,gain=1,amount=79):
    rng=random.Random(463)
    for i in range(amount):
        f=rng.random()
        x=(rng.uniform(-90,2050)+t*(rng.random()-.54)*59+14*cos(t*.92+i*3))%2100-90
        y=(rng.uniform(-80,1390)-t*(f+.51)*16+13*sin(t*.76+i*3))%1250-60
        w=1.25+f*f*4.1
        k=gain*(.25+.25*sin(i*21+t*1.68))
        E(x,y,w,w*.88,(1,.87,.62,k))
        if f>.86:wash(x,y,w*4.1,w*4.1,'ffb75418')
def bokeh(t,x,y,sz=1):
    rng=random.Random(71)
    for i in range(28):
        w=rng.uniform(11,54)*sz
        E(x+sz*rng.uniform(-520,580)+21*sin(.8*t+i),y+sz*rng.uniform(-222,289)+11*sin(.51*t+i),w,w*1.05,rng.choice(['ffe29449','fffada59','fff7e849','ff844332']),'fff3ac27',2)
def glint(x,y,s=1,col='fffdc9'):
    if s<=.002:return
    with G(x,y,s):
        wash(0,0,115,113,'ffbe487c')
        P('M0 -50 Q3 -2 45 0 Q2 3 0 51 Q-2 3 -47 0 Q-2 -3 0 -50',col)
