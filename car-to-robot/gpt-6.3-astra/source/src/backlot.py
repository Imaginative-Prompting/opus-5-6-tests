# test runway above an inlet
nt,b=shader('cement',(.153,.159,.154),.12,.6)
t=surface(nt,b,1.07,.008,.36,.8,5)
nt,b=shader('basalt',(.039,.051,.072),.2,.55)
surface(nt,b,7,.002,.44,.66)
shader('stripe',(.766,.28,.025),.19,.4)
shader('ash',(.324,.354,.393),.21,.561)
shader('misty',(.091,.143,.199),.21,.48,0,(.124,.184,.246,.45))
luminous('beacon',(1,.045,.003),16)
luminous('sodium',(1,.287,.061),11)
luminous('flood',(.636,.845,1),13)
# far ridgelines. tint and lift simulate atmospheric extinction
for level in range(3):
    group('ridge'+str(level))
    c=[(.178,.24,.309),(.336,.39,.448),(.46,.478,.525)][level]
    nt,bs=shader('haze'+str(level),(.068+.035*level,.078+.038*level,.103+.037*level),0,.723,0,(*c,.72+level*.14))
    steps=520
    loops=[]
    def heights(a):
        return (.099+.026*level+.04*sin(a*6+level*2)+.025*cos(11*a+level)+.011*sin(32*a)+.005*cos(81*a+level))*clamp(.8+.36*cos(a*2-2.8+level),.55,1.2)
    for j in range(12):
        loop=[]
        q=j/11
        for i in range(steps):
            a=i*tau/steps
            d=315+222*level
            r=d*(1+noise(.018)+.27*q+.05*sin(a*9))
            loop.append((sin(a)*r,cos(a)*r,d*(heights(a)*q+noise(.005)-.021)))
        loops.append(loop)
    loft(loops,'haze'+str(level),0,False,False,True)
def building(x,y,w,d,h,small=False):
    m=random.choice(['misty','basalt','cement']) if not small else 'misty'
    block((x,y,h*.5),(w,d,h),m,0,k=min(2,h*.06))
    block((x,y,h),(w*1.02,d*1.046,.46),'gun' if not small else 'misty',0)
    if small:
        if random.random()<.32:
            rod((x,y,h),(x,y,h+5),.176,'misty',6)
            block((x,y,h+5),(.215,.214,.334),'yellow',0)
        return
    for i in range(-2,3):
        block((x+w*.19*i,y-d*.503,h*.49),(w*.168,.153,h*.86),'basalt',0)
        for j in range(4):
            block((x+w*.19*i,y-d*.508,h*(.19+.196*j)),(w*.163,.176,h*.06),'glass',0)
            if random.random()<.39:
                block((x+w*.19*i,y-d*.519,h*(.19+.196*j)),(w*.135,.078,.101),'white',0)
    for i in range(5):
        block((x+noise(w*.33),y+noise(d*.31),h+.53),(w*.127,d*.143,1.27),'misty',0)
    if random.random()<.55:
        rod((x,y,h),(x,y,h+6),.107,'gun',8)
        block((x,y,h+6),(.241,.211,.211),'beacon',0)
group('city')
for j in range(165):
    a=j*2.4
    r=random.uniform(162,257)
    h=random.uniform(4,13)+random.uniform(0,29)*max(0,cos(a*4+1.6))**6
    building(r*sin(a),r*cos(a),random.uniform(7,17),random.uniform(9,18),h,True)
for j in range(18):
    a=j*.416
    building(sin(a)*106,cos(a)*118,random.uniform(14,28),random.uniform(13,27),random.uniform(4,13))
# gantry lights
def pole(x,y,h,big=True):
    block((x,y,.6),(.52,.52,1.2),'cement',0)
    block((x,y,h/2),(.212,.212,h),'steel',0,taper=.56)
    block((x,y,h*.947),(.351,.124,.081),'black',0)
    block((x,y,h+.025),(.778,.341,.074),'steel',0)
    if big:
        block((x,y,h+.163),(1.897,.295,1.012),'gun',0)
        for i in range(-2,3):
            for j in [-1,1]:
                block((x+.365*i,y-.151,h+.21*j+.16),(.32,.057,.311),'flood',0)
                block((x-.924,y+.185*j,h+.15*i+.134),(.074,.295,.142),'white',0)
        block((x,y,h+.753),(.103,.103,.155),'beacon',0)
    else:
        block((x,y-.101,h),(.688,.11,.126),'sodium',0)
group('infrastructure')
for si in [-1,1]:
    for i in range(-2,8):
        x=si*(32+random.random()*5)
        y=i*16+5
        h=random.uniform(4.7,8.5)
        if si==1 and i<4:continue
        block((x,y,h*.5),(11,15.84,h),'basalt',.042)
        block((x-si*.42,y,h),(11.9,16.2,.452),'cement',.041)
        block((x-si*5.54,y,h-.66),(.21,15.57,.66),'glass',0)
        block((x-si*5.61,y,h-1.51),(.333,15.64,.156),'stripe',0)
        for j in range(-4,5):
            block((x-si*5.51,y+j*1.66,(h-1.66)*.5),(.214,.079,h-1.661),'cement',0)
            if j%2==0:block((x-si*5.66,y+j*1.66,h-1.095),(.155,1.14,.076),'white',0)
        block((x-si*5.76,y-7.45,h*.51),(.94,1.21,h*1.04),'cement',.035)
        for j in range(5):
            block((x-si*6.25,y-7.36,j*.39+.56),(.055,.91,.206),'stripe' if j%2 else 'black',0)
        if not i%3:
            pole(x-si*6.3,y-7.14,h+3.6)
    for i in range(-2,8):
        y=i*17.32+2.39
        if si>0 and i<2:continue
        pole(17.35*si,y,7.92+i%3*.48,i%2==0)
    for i in range(-6,20):
        # shock barriers
        x=si*9.52
        y=i*6.34+.423
        block((x,y,.195),(.829,6.306,.39),'cement',.014,taper=.711)
        block((x+.064*si,y,.655),(.45,6.314,.573),'basalt',.012)
        block((x+.079*si,y,.967),(.556,6.307,.09),'ash',.007)
        block((x-.173*si,y,.49),(.086,6.304,.096),'stripe',0)
        block((x-.196*si,y,.746),(.031,5.764,.085),'black',0)
        block((x-.217*si,y-2.136,.743),(.082,1.165,.054),'sodium',0)
        block((x-si*.241,y-2.97,.764),(.097,.216,.344),'ash',.007)
        for j in range(3):
            block((x-.198*si,y+1.535+j*.32,.76),(.058,.147,.286),'stripe',0,euler(33))
        if i%3!=0:
            for j in range(3):
                rod((x,y-3.17,1.13+j*.111),(x,y+3.174,1.13+j*.111),.022,'steel',8)
            for j in [-1,0,1]:block((x,y+j*3.011,1.186),(.078,.067,.394),'steel',0)
        else:
            block((x,y-2.853,1.12),(.244,.231,.257),'gun',.009)
            block((x,y-2.855,1.268),(.159,.149,.147),'yellow',0)
        block((si*4.889,y-1.831,.027),(.238,.377,.053),'gun',.012)
        block((si*4.889,y-1.916,.052),(.138,.163,.047),'flood',.006)
    # additional long runway edge strobes
    for i in range(8):
        y=124+i*6.313
        block((si*5,y,.369),(.321,.371,.719),'carbon',0)
        block((si*5,y,.77),(.325,.379,.136),'yellow',0)
# service bays, cableways and roof details
for x,y,w in [(0,97,18),(-41,91,53),(62,86,22)]:
    block((x,y+6.8,4.263),(w,12,8.29),'misty',0)
    block((x,y-.084,8.69),(w*1.04,3.6,.529),'gun',0)
    block((x,y+.216,3.751),(w*.92,1.,7.32),'carbon',0)
    for j in range(int(w*.87)):
        xx=x-w*.439+j
        block((xx,y-.317,6.858),(.861,.15,.57),'glass',0)
        if j%4<2:block((xx,y-.396,6.932),(.763,.043,.22),'white',0)
        block((xx,y-.314,3.106),(.053,.05,6.297),'steel',0)
    for j in range(0,int(w),6):
        xx=x-w*.461+j
        block((xx,y-.302,4.071),(.52,1.36,8.181),'cement',0)
        block((xx,y-.998,2.851),(.223,.082,2.02),'stripe',0)
        block((xx,y-1.926,8.48),(2.883,.117,.112),'sodium',0)
    for j in range(23):
        block((x,y-.302,.21+j*.258),(w*.907,.168,.036),'steel',0)
for s in [-1,1]:
    for j in range(-12,60):
        y=j*1.844
        x=16.783*s
        if s==1 and y<39:continue
        block((x,y,.833),(.061,.073,1.676),'gun',0)
        for k in range(6):
            rod((x,y,.459+k*.209),(x,y+1.844,.459+k*.209),.022,'steel',6)
        if not j%10:
            block((x+.624*s,y,1.173),(1.16,1.57,2.31),'basalt',0)
            block((x,y,2.47),(.084,.131,.171),'beacon',0)
    for i in range(9):
        x=s*random.uniform(50,78);y=random.uniform(6,115)
        h=random.uniform(12,23)
        if s==1 and y<83:continue
        # thin instrumentation masts
        for dx in [-.21,.21]:
            rod((x+dx,y,0),(x+dx*.22,y,h),.061,'misty',6)
        for j in range(11):
            block((x,y,h*(.6+.037*j)),(.444,.362,.079),'misty',0)
        for j in range(3):
            rod((x,y,h-j*2),(x-1.6-j*.3,y,h-j*2),.062,'misty',6)
        block((x,y,h),(.172,.169,.213),'beacon',0)
# little joint seams, drain slots, slabs and rubber streaks
for s in [-1,1]:
    paint(7.31*s,26,.22,173,'basalt',.004)
    for j in range(-80,351):
        paint(7.31*s,j*.334,.185,.037,'carbon',.005)
    for j in range(-14,41,3):
        paint(5.649*s,j,.924,.053,'lane',.003)
    for j in range(10):
        x=s*random.uniform(1.06,1.51)
        paint(x,random.uniform(-6,39),random.uniform(.007,.033),random.uniform(2,14),'asphalt',.001)
