# The body is lofted through the shoulder, crown and sill stations.
def prof(y,vals):
    return spline(y,list(zip(stations,vals)))
stations=[-2.46,-2.13,-1.57,-1.08,-.82,-.1,.57,1.08,1.56,2.12,2.44]
def width(y):return prof(y,[.935,1.057,1.107,1.073,1.03,1.002,1.022,1.095,1.126,1.09,1.003])
def belt(y):return prof(y,[.45,.685,.873,.805,.744,.68,.718,.828,.91,.852,.766])
def crown(y):return prof(y,[.48,.571,.659,.697,.709,.74,.776,.787,.814,.785,.74])
def front(x):return -2.485+.275*x*x+.015*x**6
def shape(u,y):
    # u is the fraction of the half-beam
    v=clamp((u-.39)/.53)
    height=lerp(crown(y),belt(y),smooth(v))+.021*sin(pi*u)-.054*smooth((u-.92)/.08)
    return V((u*width(y),y,height))
def bodyside(y,z):
    return V((width(y)-.021*smooth((.48-z)/.27),y,z))
def patchside(y1,y2,lower,mat='red',n=16,rev=False):
    def surf(u,v):
        y=lerp(y1,y2,u)
        end=lower(y)
        a=shape(1,y)
        return a+V((.011*sin(v*pi)-.021*v*v,0,(end-a.z)*v))
    patch(surf,n,5,mat,.012,not rev)
def patchtop(y1,y2,l,r,mat='red',nu=10,nv=14):
    patch(lambda u,v:shape(lerp(l,r,u),lerp(y1,y2,v)),nu,nv,mat)
def gauge(pt,mat='void'):
    block(pt,(.085,.008,.031),mat,.002)
def wheel(s,back):
    y=1.49 if back else -1.49
    x=.953 if back else .94
    h=.396
    c=V((x,y,h))
    name='rear' if back else 'front'
    group(name+'rim',c,s)
    # Cast 5 split-spoke forged wheel
    def tire(profile,m,n=80):lathe(c,X,profile,m,n,0,True,True)
    tire([(-.153,.282),(-.167,.315),(-.166,.351),(-.151,.375),(-.125,.392),(-.102,.397),(.102,.397),(.126,.392),(.145,.381),(.158,.365),(.169,.335),(.168,.301),(.155,.286)],'rubber')
    for d,r,w1 in [(.165,.343,.002),(.169,.313,.002),(.166,.322,.003),(.152,.369,.002)]:
        ring(c+X*d,X,r,w1,.003,'tireprint',88,0)
    for i in range(-2,3):
        ring(c+X*(i*.049),X,.398,.004,.008,'void',80,0)
    for i in range(64):
        a=i*tau/64
        for sk in [-1,1]:
            n=c+V((sk*.121,sin(a)*.391,cos(a)*.391))
            block(n,(.08,.007,.009),'void',0,euler(-a*180/pi,sk*16,sk*27))
        if i%16 in [0,1,2,3,4,5]:
            block(c+V((.168,.341*sin(a),.341*cos(a))),(.002,.018,.01),'tireprint',0,euler(-a*180/pi))
    tire([(-.147,.287),(.16,.298),(.17,.285),(.127,.27),(-.152,.266)],'black')
    ring(c+X*.164,X,.294,.006,.013,'brushed',80)
    ring(c+X*.152,X,.278,.009,.008,'gun',80)
    cyl(c+X*.09,X,.237,.018,'gun',64)
    ring(c+X*.104,X,.234,.085,.008,'brushed',64)
    for j in range(32):
        a=j*tau/32
        for rr in (.171,.212):
            cyl(c+V((.109,rr*sin(a+rr*1.7),rr*cos(a+rr*1.7))),X,.006,.003,'void',8,0)
    for j in range(5):
        a=j*tau/5
        def spoke(pts,dx,m,bv=.003):
            poly([c+euler(a*180/pi)@V((px,py,pz)) for px,py,pz in pts],(-dx,0,0),m,bv)
        spoke([(.155,-.042,.04),(.155,.045,.04),(.184,.076,.255),(.166,.039,.28),(.176,.004,.158),(.18,-.062,.28),(.16,-.094,.276)],.047,'steel')
        for sk in [-1,1]:
            spoke([(.164,.009*sk,.069),(.164,.021*sk,.071),(.188,.085*sk,.265),(.18,.067*sk,.278)],.019,'brushed')
        bolt(c+V((.169,.057*sin(a),.057*cos(a))),X,.012)
    cyl(c+X*.143,X,.079,.048,'gun')
    cyl(c+X*.168,X,.042,.021,'brass',12)
    cyl(c+X*.183,X,.03,.013,'black',8)
    ring(c+X*.192,X,.02,.005,.005,'brushed',16)
    group(name+'axle',c,s)
    block(c+V((.111,.19,0)),(.057,.075,.237),'amber',.012,k=.02)
    for v in [-.075,-.045,.045,.075]:
        block(c+V((.141,.191,v)),(.01,.046,.007),'black',.002)
    cyl(c-X*.21,X,.146,.23,'gun')
    ring(c-X*.31,X,.173,.037,.05,'steel')
    group(name+'arch',(x,y,.62),s)
    # flared wheel arch and liner
    def fender(u,v):
        a=lerp(-1.54,1.54,u)
        yy=y+.438*sin(a)
        zz=h+.431*cos(a)
        p=shape(1,yy)
        return V((p.x+.022*v,yy,lerp(max(p.z,zz+.018),zz,v)))
    patch(fender,42,4,'red',.016,True)
    path(lambda u:fender(u,1),42,.012,'black')
    def liner(u,v):
        a=lerp(-2.1,2.1,u)
        return V((lerp(.721,width(y)-.009,v),y+.427*sin(a),h+.427*cos(a)))
    patch(liner,45,4,'void',.008,True)
    for j in range(16):
        u=j/16+.019
        path(lambda v:liner(u+.008*v,v),8,.004,'gun')
    patchtop(y-.444,y+.444,.652,1,nu=11)
    patch(lambda u,v: shape(lerp(.685,.709,u),lerp(y-.4,y+.398,v))+Z*.006,2,14,'black',.003)
    # extractor louvers
    for j in range(4):
        yy=y-.04+j*.069
        pp=shape(.817,yy)
        block(pp,(.194,.04,.019),'black',.005,euler(-4,-9,14),.016)
        block(pp+Z*.01,(.166,.018,.012),'gun',.003,euler(-4,-9,14))
def prow(s):
    group('prow',(.52,-2.065,.468),s)
    # carbon lip, separate returns and deep diffuser
    deck([(.003,-2.519),(.49,-2.473),(.985,-2.324),(1.07,-2.21),(1.087,-1.934),(.004,-1.928)],.099,.046,'black',.012)
    deck([(.006,-2.478),(.455,-2.444),(1.013,-2.286),(1.045,-2.13),(.009,-2.016)],.15,.029,'maroon')
    def frontp(x,z,dy=0):return V((x,front(x)+dy,z))
    def sheet(pts,dy,mat,d=.066,b=.007):
        poly([frontp(x,z,dy) for x,z in pts],(0,d,0),mat,b)
    def strip(seq,dy,r,mat):
        tube([frontp(x,z,dy) for x,z in seq],r,mat)
    sheet([(.004,.168),(.963,.16),(1.009,.38),(.928,.535),(.002,.464)],.091,'void',.168)
    for j in range(8):
        z=.197+j*.029
        strip([(.01,z),(.184,z),(.339,z),(.401,z+.018)],.069,.006,'gun')
        if j<6:strip([(.564,z),(.766,z),(.922,z+.022)],.075,.007,'carbon')
    for j in range(9):
        x=.038+j*.041
        strip([(x,.195),(x+.025,.37)],.072,.004,'carbon')
    # continuous sculpted outer snout
    def fascia(u,v):
        x=.004+1.043*u
        pt=shape(min(.999,x/width(front(x))),front(x))
        low=spline(x,[(0,.352),(.28,.373),(.475,.412),(.67,.408),(.93,.425),(1.055,.36)])
        return frontp(x,lerp(low,pt.z,v),.015*(1-v)**2-.012*sin(pi*v))
    patch(fascia,38,5,'red',.014)
    sheet([(.013,.358),(.335,.36),(.405,.332),(.514,.399),(.475,.441),(.28,.406),(.013,.39)],-.001,'red',.07)
    sheet([(.346,.374),(.454,.397),(.639,.166),(.525,.151),(.446,.203)],-.012,'red',.122,.011)
    sheet([(.415,.371),(.468,.379),(.6,.189),(.558,.192)],-.024,'scarlet',.013)
    sheet([(.863,.161),(.964,.156),(1.041,.23),(1.05,.421),(.973,.489),(.92,.283)],.001,'red',.133)
    sheet([(.012,.157),(.527,.162),(.643,.205),(.84,.188),(.96,.209),(.943,.17),(.367,.136),(.01,.134)],-.013,'red',.092)
    strip([(.02,.365),(.21,.37),(.331,.38),(.45,.4)],-.01,.009,'black')
    strip([(.55,.39),(.706,.384),(.898,.407),(.954,.449)],.002,.015,'carbon')
    for i in range(3):
        z=.235+.042*i
        sheet([(.601+i*-.024,z),(.868,z+.033),(.883,z+.013),(.67,z-.014)],.015,'steel',.071,.004)
    # swept lens
    def lens(u,v):
        x=.418+.565*u+.032*v
        return frontp(x,.429+.05*u+.052*u*u+v*(.068+.072*u),-.037-.024*sin(u*pi)+v*(.017+.018*u))
    patch(lens,20,5,'black',.02)
    path(lambda u:lens(u,0)-Y*.002,18,.011,'steel')
    path(lambda u:lens(u,1)-Y*.003,18,.009,'maroon')
    path(lambda u:lens(.045+.9*u,.19)-Y*.012,22,.011,'led')
    path(lambda u:lens(.94,.19+.69*u)-Y*.012,8,.01,'led')
    for i in range(4):
        u=.148+.193*i
        path(lambda t:lens(u+t*.052,.39+.408*t)-Y*.015,5,.023,'steel')
        path(lambda t:lens(u+t*.052,.41+.4*t)-Y*.033,5,.014,'led')
    path(lambda t:lens(.99,t*.63+.2)-Y*.011,6,.009,'yellow')
    patch(lambda u,v:shape(.004+.996*u,lerp(front(1.044*u),-1.94,v)),28,13,'red')
    patchside(-2.165,-1.936,lambda y:.186,n=8)
    for j in range(2):
        sideface([(-2.21,.173+j*.083),(-2.004,.192+j*.091),(-1.955,.245+j*.107),(-2.08,.207+j*.083)],1.057,.038,'carbon')
    for j in range(9):
        x=.078+j*.096
        block((x,-2.111,.094),(.061,.313,.009),'carbon',.002,euler(z=x*18))
    # pinstripe down nose
    for u1,u2,m in [(.025,.118,'black'),(.131,.144,'ivory')]:
        patch(lambda u,v:shape(lerp(u1,u2,u),lerp(front(u1),-1.942,v))+Z*.007,4,10,m,.003)
    group('bonnet',(.35,-1.393,.678),s)
    patchtop(-1.933,-1.038,.005,.646,'red',18)
    for u1,u2,m in [(.026,.117,'black'),(.13,.143,'ivory')]:
        patch(lambda u,v:shape(lerp(u1,u2,u),lerp(-1.932,-1.04,v))+Z*.007,3,14,m,.003)
    def scoop(u,v):return shape(.303+.105*v+u*(.211-.056*v),-1.867+.622*v+.091*u)+Z*.008
    patch(scoop,8,17,'black',.008)
    path(lambda v:scoop(0,v),14,.012,'maroon')
    path(lambda v:scoop(1,v),14,.009,'scarlet')
    for j in range(6):
        path(lambda u:scoop(u*.84+.08,.22+.118*j)+Z*.008,6,.013,'gun')
def cabin(s):
    group('door',(.909,-.012,.622),s)
    patchside(-1.038,1.034,lambda y:.311+.196*smooth((y+.323)/1.19))
    patchtop(-1.034,1.034,.724,1,'red',9,22)
    # brake intake rising behind door
    def side(u,v):
        y=-1.009+2.041*u
        return bodyside(y,.293+.174*u+v*(.014+.122*smooth(u)))+V((.009,-.072*v*u,.004))
    patch(side,25,5,'maroon')
    path(lambda t: side(t,1),22,.011,'scarlet')
    path(lambda u:bodyside(.349+.196*u,.644+.016*u)+X*.005,8,.017,'black')
    path(lambda u:bodyside(.365+.165*u,.65+.016*u)+X*.014,8,.009,'brushed')
    # side glass
    def win(u,v):
        lo=V((.86+.041*sin(u*pi),lerp(-.881,1.253,u),.717+.111*u*u))
        hi=V((.64+.031*sin(u*pi),lerp(-.115,.782,u),1.193+.031*sin(pi*u)-.068*u*u))
        return lerp(lo,hi,v)+X*(.035*sin(pi*v))
    patch(win,18,9,'glass',.014)
    for v in (0,1):
        path(lambda t:win(t,v),20,.023,'black')
    path(lambda t:win(0,t)+V((0,-.016,.017))*sin(t*pi),14,.036,'red')
    path(lambda t:win(0,t)+V((0,-.018,.026))*sin(t*pi)-X*.018,14,.038,'black')
    path(lambda t:win(1,t),14,.036,'red')
    path(lambda t:win(.896,t),14,.013,'black')
    beam((.962,-.687,.709),(1.157,-.73,.811),.046,.042,'black')
    block((1.175,-.734,.82),(.241,.141,.095),'red',.017,euler(-8,1,-11),.054,.78)
    block((1.198,-.67,.822),(.172,.018,.057),'steel',.005,euler(-8,1,-11))
    path(lambda u:(1.164+.114*u,-.81-.004*u,.81),5,.006,'led')
    group('sill',(1,0,.209),s)
    # rocker blade
    sideface([(-1.05,.139),(-1.022,.395),(-.727,.341),(.718,.52),(1.039,.62),(1.066,.188),(.654,.122)],.863,.132,'void',.014)
    sideface([(-1.05,.135),(-1.05,.235),(-.819,.207),(.358,.263),(.987,.536),(.934,.245),(.65,.149)],.947,.092,'red',.009)
    sideface([(-1.036,.114),(-1.013,.16),(.64,.206),(1.02,.391),(.974,.171),(.682,.112)],.912,.168,'black')
    sideface([(-.832,.16),(.615,.213),(.561,.234),(-.382,.201)],1.077,.008,'brushed',.003)
    for j in range(4):
        block((1.008,.777+j*.05,.433+j*.017),(.038,.017,.173),'carbon',.004,euler(-22))
    for j in range(3):
        sideface([(-.96+j*.043,.298),(-.927+j*.043,.299),(-.958+j*.043,.369),(-.989+j*.043,.368)],1.022,.006,'black',.002)
    group('tail',(.472,1.489,.782),s)
    patchtop(1.041,1.931,.006,.646)
    for j in range(8):
        yy=1.135+j*.101
        block((.33,yy,crown(yy)+.053),(.595,.108,.028),'black',.006,euler(-19,-5,3),.012)
        block((.33,yy-.051,crown(yy)+.07),(.55,.014,.013),'steel',.002,euler(-19,-5,3))
    group('boot',(.534,2.146,.428),s)
    patchtop(1.94,2.4,.006,1)
    patchside(1.938,2.394,lambda y:.2+.04*(y-2))
    block((.501,2.28,.446),(.995,.288,.489),'black',.024,k=.097)
    block((.484,2.366,.663),(.958,.138,.154),'red',.017,k=.044)
    block((.489,2.436,.669),(.935,.018,.071),'void')
    block((.508,2.454,.688),(.898,.012,.02),'tail')
    cyl((.773,2.38,.341),Y,.112,.177,'steel')
    cyl((.773,2.424,.341),Y,.091,.112,'void')
    deck([(.009,1.962),(.934,1.964),(1.068,2.24),(.957,2.421),(.004,2.441)],.167,.069,'black',.008)
    sideface([(1.985,.173),(2.417,.228),(2.397,.357),(2.12,.232)],1.064,.016,'red',.003)
    group('spoiler',(.513,2.191,.944),s)
    sideface([(2.05,.783),(2.224,.78),(2.339,.958),(2.215,.965)],.655,.044,'carbon')
    block((.528,2.237,.969),(1.047,.24,.043),'black',.009,euler(7),.02)
    sideface([(2.049,.941),(2.398,.969),(2.396,1.079),(2.215,1.063)],1.045,.019,'red',.003)
def cockpit():
    group('canopy',(0,.117,.989))
    def wind(u,v):
        u=u*2-1
        p=lerp(V((.875*u,-1.039+.155*u*u,.717+.016*(1-u*u))),V((.64*u,-.177+.062*u*u,1.195+.056*(1-u*u))),v)
        return p+V((0,-.041,.046))*sin(v*pi)
    patch(wind,28,16,'glass')
    path(lambda t:wind(t,.014),28,.021,'black')
    def roof(u,v):
        u=2*u-1
        return V((u*(.64+.028*sin(pi*v)),lerp(-.17+.05*u*u,.78-.015*u*u,v),1.25-.058*u*u+.052*sin(pi*v)-.066*v*v))
    patch(roof,24,14,'black',.022)
    for side in (0,1):
        path(lambda t:roof(side,t),16,.026,'red')
        path(lambda t:roof(lerp(.49,.51,side),t)+Z*.014,16,.008,'red')
    patch(lambda u,v:lerp(roof(u,1),V((1.74*u-.87,1.353,.826)),v),24,8,'glass')
    for j in range(5):
        path(lambda u:lerp(roof(.06+.88*u,1),V((1.53*u-.765,1.36,.861)),.17+.16*j)+Z*.02,16,.027,'carbon')
    group('pan',(0,0,.244))
    block((0,0,.242),(1.296,3.714,.197),'void',.025,k=.127)
    for s in [-1,1]:
        for j in range(3):
            piston((s*(.37+.083*j),-1.871,.152),(s*(.37+.083*j),1.764,.152),.051)
        for j in range(11):
            block((s*.31,j*.238-1.266,.136),(.67,.153,.064),'gun',.009,euler(-12,0,-s*15),.05)
        for j in range(7):
            block((s*.667,j*.462-1.41,.239),(.194,.384,.126),'steel',.012,euler(-21),.034)
    block((0,0,.265),(1.89,2.055,.24),'carbon',.021,k=.105)
    block((0,0,.491),(1.702,2.054,.412),'black',.024,k=.148,taper=.94)
cockpit()
for s in [-1,1]:
    wheel(s,False);wheel(s,True);prow(s);cabin(s)
