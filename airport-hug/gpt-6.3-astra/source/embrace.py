from clothes import *

def profile(dad,sq=0,joy=.7,wind=0):
    if dad:
        # Dad's profile
        P('M-134 69 L-147 -32 Q-145 -183 4 -186 Q125 -191 131 -83 Q139 -60 150 -42 L134 -20 Q141 3 172 37 Q177 46 141 54 L135 74 Q145 92 130 98 Q135 109 129 116 Q137 145 114 167 Q51 208 -72 128 Z',L(-55,14,141,-79,'bb5450','ff9865','ffda96'),ink,4.6)
        wash(73,34,70,55,'f74a48a2')
        P('M-68 -27 L-43 7 Q-47 94 78 113 Q92 112 128 94 L130 120 Q146 143 114 174 Q92 191 26 181 Q-21 179 -95 113 Z',L(-31,63,71,169,'c98c71','a16762','744557'),ink,3)
        P('M-55 73 L-2 117 L-32 108 Q22 153 86 161 Q15 171 -55 130','5b314463')
        for i in range(30):
            x=random.Random(i).uniform(-46,114)
            y=130+.002*x*x+12*sin(i*17)
            rod(x,y,x+4,y+5,'fbd49886',2)
        P('M132 56 Q90 49 73 92 Q96 94 118 88 Q137 79 147 88 Q148 65 132 56',L(81,87,140,62,'854d50','462738'),ink,3)
        line('M115 89 Q125 98 136 94',ink,3)
        line('M144 46 Q137 42 132 46','712336',3)
        P('M60 -35 Q89 -58 126 -64 Q138 -50 121 -44 Q107 -44 60 -35','49263a')
        ear(-60,6,True)
        with G(0,-12,.98,.02,.91):his_hair()
        ex=103
    else:
        # silhouette opens up in profile, hair delayed behind the face
        P([(-71,-172),(-209,-136,-212,-45,-197,5),(-188,76,-227-24*wind,119-71*wind,-250-60*wind,122-95*wind),
           (-176,155-66*wind,-159,112-41*wind),(-166,155,-185-45*wind,182-69*wind),(-127,180,-98,95),
           (-83,161,-126-52*wind,181-36*wind),(-41,183,-26,131),(3,158,35,167),(17,132,23,100),(48,154,83,160),(45,110,64,14),(134,-104,5,-180,-71,-172)],
           L(-194,-92,-97,171,'643046','291d31','412037'),ink,3)
        line([(-62,-193),(-219,-141,-218,20,-190,42),(-176,119,-243-33*wind,128-68*wind)],ink,3.2)
        line([(-147,-22),(-184,57,-143,145,-224-45*wind,153-92*wind)],'994053',3)
        P('M-95 -68 C-70 -190 119 -146 133 -68 L132 -26 Q125 -7 148 27 Q159 38 130 43 L128 60 Q134 65 128 71 Q132 78 121 82 Q126 102 106 125 C81 146 -17 120 -63 61 L-112 27',L(-30,109,139,-38,'e5685b','ffac7d','ffcc92'),ink,4)
        wash(77,39,64,43,'f443509b')
        P("M130 -20 Q139 12 152 28 L132 38 L119 44 L124 40 L141 32 Q128 13 130 -20","ffed98")
        P("M87 63 Q104 74 125 65 L128 77 L118 82 L97 82 Z","d95851")
        P("M87 62 Q110 76 126 71 Q103 94 87 62","642037")
        P("M95 67 Q110 73 126 71 Q113 79 95 67","fffad7")
        E(135,27,6,3,"fff8c9",r=.5)
        line('M88 62 Q108 78 126 72','82313e',3.8)
        for i in range(6):E(58+i*9,34+9*sin(i*23),2.6,2.2,'aa453e')
        P('M37 -31 Q59 -53 102 -55 Q115 -63 116 -57 Q103 -39 82 -43 Q54 -41 37 -31','562534')
        ear(-65,6)
        with G(-55,-12,1.07,.04,1.04):girl_hair(wind)
        P('M-99 -87 Q10 -183 88 -150 Q104 -99 82 -62 Q86 -94 76 -115 Q44 -60 -29 -32 L-66 -6 L-93 -36','392035')
        line('M-86 -24 Q7 -42 50 -119 M69 -118 Q55 -69 16 -46','28192d',3)
        
        ex=92
    with G(ex,0,.67,0,.94):
        op=1-sq
        if op>.04:
            sh=[(-36,3),(1,12-63*op,30,6),(7,17+9*op,-36,3)]
            with clipped(sh):
                B(-48,-34,80,88,'ffebcf')
                E(9,1,18,24,L(0,-12,0,16,'311c31','672835','d98545'),ink,2)
                E(13,-1,12,16,ink)
                E(3,-5,6,5,'fffcec')
                E(17,10,2,2,'fffbb2')
                E(24,-6,5,5,'fff9bf')
        P([(-51,-8),(-31,5,2,3-64*op,31,6),(-4,15-57*op,-34,9),(-44,4),(-39,2)],ink)
        line([(-34,4),(0,21-53*op,30,7)],ink,4.6)
        if joy>.35 and not dad:
            line([(-32,6),(-23,13,-8,18-4*sq)],'ffedbb',2.8)
            E(-24,11,3.7,2.6,'fffbe7')
            line([(-26,-2),(-39,-8,-40,-13)],ink,2.4)
            line([(-24,-9-13*op),(1,-38-11*op,21,-18)],'963f41',2)
        if dad:line('M-42 7 L-64 15 M-39 15 Q-10 37 25 20','9f4041',2.6)

def body(A,H,dad,fatigue=0):
    c0,c1,c2,c3,c4,c5=pal(dad)
    x,y=A
    X,Y=H
    with G(x,y,1 if dad else -1,atan2(x-X,Y-y),hypot(X-x,Y-y)/260):
        sx=1 if dad else .91
        sy=1
        with G(0,0,sx,0,sy):
            sh='M-48 -26 Q-12 -51 54 -36 Q92 -11 97 58 Q106 123 94 187 Q90 208 98 224 L101 311 Q-13 338 -101 313 L-97 198 Q-113 183 -101 171 Q-110 116 -87 27 Q-78 -16 -48 -26'
            if not dad:sh='M-64 -24 Q-3 -62 51 -33 Q92 -7 86 30 Q115 102 88 133 Q77 171 92 222 L127 344 Q-9 368 -147 332 L-115 249 Q-93 191 -98 169 L-105 162 L-97 148 Q-113 87 -91 12 Q-79 -17 -64 -24'
            P(sh,L(-110,105,88,146,c3,c2,c2,c1),c0,3.4)
            with clipped(sh):
                P('M-131 -20 L-23 -54 Q-78 -19 -81 96 L-91 85 Q-64 194 -89 235 L-119 353 L-168 329',c4+'83')
                P('M73 17 Q76 119 28 119 L18 131 L76 142 L31 137 L80 161 L71 163 L102 294 L126 56',c0+'84')
                P('M-87 172 Q-68 116 -3 80 L-68 135 Q-44 126 15 136 L-71 146 L-52 152 L-105 167 M-109 213 Q-57 170 -5 167 Q-71 189 -109 213',c1+'db')
                with G(0,15*fatigue,1,-.12*fatigue):
                    P('M-98 180 L-37 154 L-68 175 L2 161 Q-52 182 -98 191',c4+'97')
                    line('M-99 167 L-30 151 M-94 194 L-32 170',c0,1.8)
                line('M54 34 Q46 219 62 341',c0,2)
                dash('M60 34 Q52 219 68 341 M-112 299 Q-30 325 119 301',c4+'9a',1.7)
                for y in (178,226,278):
                    E(70,y,5.3,6.5,c0)
                    E(70,y-1,3,3.5,'f6b35d')
                P('M-63 238 L-55 250 L22 201 L16 191 Z',c2,c0,2.2)
                line('M-59 241 L17 195',c4,1.6)
                P('M-36 260 L-52 300 L-8 246 L-16 255 L15 222',c1+'aa')
                line('M-76 269 Q-32 241 8 203',c0,1.4)
                P('M-109 325 L-49 247 L-79 356 M125 346 L58 225 L94 340',c1+'75')
                P('M-3 271 L-15 380 L-82 365 Z',c3+'63')
            P('M-1 -95 L-29 -30 L32 23 L79 -19 L71 -80 Z',L(-12,-37,59,-38,'b44944','f9915e'),ink,2.8)
            P('M-57 -67 Q-82 -43 -75 0 L-38 10 L-44 36 L76 102 L55 -24 Z',L(-58,-64,21,27,c4,c3,c2),c0,3)
            dash('M-40 4 L-2 20 L-21 34 L55 84',c4,1.8)
            if not dad:scarf(18,-35,.62,.09)
            else:
                P('M19 -37 Q78 -4 81 -36 L89 26 L71 57 Z','fdc67d',c0,2.4)
                line('M-58 -62 Q-54 -36 40 -20',c5,3)
def swing(t,a,far=False):
    # heel strikes and opposite hand pass each other every 405ms
    q=cos(2*pi*(t+.093)/.81)
    d=sm(t,-2.54,-1.41)
    up=sm(t,-1.67,-.65)
    enter=sm(t,-.56,-.04)
    if far:
        e,w,ang=(-5-108*q,151-13*q),(-112-102*q,66-32*q),pi+.57+.18*q
        e=mix(e,(-126-16*up,92-89*up),d)
        w=mix(w,(-262-8*up,22-91*up),d)
        e=mix(e,(-91,-14),enter)
        w=mix(w,(-115,-16),enter)
        ang=lerp(ang,pi+.27,d)
    else:
        e,w,ang=(10+116*q,168+12*q),(-121+131*q,83+23*q),pi+.52-.14*q
        e=mix(e,(-78-54*up,137-92*up),d)
        w=mix(w,(-180-81*up,99-131*up),d)
        ang=lerp(ang,pi+.14+.11*up,d)
    return vadd(a,e),vadd(a,w),ang
def hug(t):
    # real-time in seconds, t=0 first contact
    hit=sm(t,-.37,.106)
    lock=sm(t,-.04,.39)
    grasp=sm(t,.22,.73)
    hold=sm(t,.5,1)
    squeeze=sm(t,.44,.83)*sm(t,1.55,1)+.61*sm(t,1.7,2.2)+.32*sin(3.5*t)*hold
    rock=keys(t,-.32,0,.32,-51,.99,9,1.75,-12,2.95,20,4,-2)+hold*(11*sin(2.8*t)-9*sin(1.53*t))
    bob=pulse(t,.16,.18)*26-10*pulse(t,.63,.26)+hold*(4*sin(t*3.6)+2*sin(t*6))
    pace=u(t,-1.55,-.07)
    step=cos(2*pi*(t+.04)/.405)
    walk=sm(t,-.04,-.28)
    run=walk*step
    # Hip and shoulder motions
    h1=(keys(t,-1.6,649,-.93,753,-.34,826,.07,853)+rock*.38,541+bob*.71+10*sm(t,-1.52,-.6)+6*pulse(t,-.97,.18))
    h2=(1065+590*max(0,-t)+rock*.34-32*hit,580+run*15+bob*.72-10*hold)
    a1=(h1[0]+27+23*hit+rock*.56,282+bob+13*hit+8*pulse(t,-.9,.18))
    a2=(h2[0]-58+49*hit+rock*.63,330+run*20+bob-10*hold-9*squeeze)
    # weight on the balls of the feet
    af=(keys(t,-1.51,711,-1.08,900),943-46*pulse(t,-1.29,.13))
    an=(keys(t,-1.08,570,-.52,753),943-35*pulse(t,-.76,.18))
    leg((h1[0]+17,h1[1]),af,0,True,True)
    def runleg(side):
        phase=(t+.112+(.405 if side else 0))/.81
        n=floor(phase)
        f=phase-n
        plant=(1040 if not side else 1267)-n*478
        if side and t>-.517:
            z=sm(t,-.31,.46)
            plant=1267
            angle=.84*sm(t,-.36,.22)-.79*sm(t,.56,1.45)+.023*hold*sin(t*2.55)
            lift=111*pulse(t,.22,.27)
            toe=lerp(plant-69,1101,z)
            X=toe+69*cos(angle)+27*sin(angle)
            Y=975-max(71*sin(angle)+27*cos(angle),32)-lift
        elif not side and t>=-.112:
            angle=.54*sm(t,-.08,.57)-.31*sm(t,.73,1.66)+.086*hold*sin(2.55*t)
            X=1040+69*(cos(angle)-1)+27*sin(angle)
            Y=975-max(71*sin(angle)+27*cos(angle),32)
        else:
            X=plant-478*sm(f,.42,.97)+18*pulse(f,.41,.14)
            angle=.95*sm(f,.19,.54)*sm(f,.9,.54)
            Y=975-max(71*sin(angle)+27*cos(angle),32)-91*sm(f,.383,.6)*sm(f,1,.61)
        leg((h2[0]+(16 if side else -16),h2[1]),(X,Y),angle,False,side)
    runleg(True)
    leg((h1[0]-28,h1[1]),an,0,True)
    runleg(False)
    # open reach on the far side
    d=sm(t,-1.52,-.35)
    arrive=sm(t,-.54,.04)
    arm(a1,vadd(a1,(146+14*d-51*arrive,110-64*d)),vadd(a1,(271+21*d-176*arrive,125-75*d)),.06-.24*d,True,lock,.78-hit*.51,1,True)
    arm(a2,*swing(t,a2,True),False,lock,.67-hit*.5,-1,True)
    body(a1,h1,True,squeeze)
    body(a2,h2,False,squeeze)
    # Heads tuck past one another on opposite sides
    with G(a1[0]+37+63*hit,a1[1]-96+20*hit+10*grasp,.33,.06+.37*hit+.16*squeeze):
        profile(True,sm(t,-.19,.08),.73)
    # arm in indigo wraps low, elbow follows
    z=sm(t,-.415,.38)
    reach=sm(t,-1.64,-.39)
    A=vadd(a1,(-16,17))
    E1=mix(vadd(A,(56+34*reach,167-38*reach)),vadd(a2,(-47,124-17*squeeze)),z)
    rub=26*pulse(t,1.34,.43)+24*pulse(t,11.43,.73)+21*pulse(t,13.18,.55)
    W=mix(vadd(A,(166+66*reach,162-59*reach)),vadd(a2,(30-12*squeeze-.43*rub,86-16*squeeze-rub)),sm(t,-.28,.29))
    if z>.01:
        with alpha(z):
            wash(*vadd(W,(9,-8)),60,49,"2a1231bd",-.56)
            with G(W[0]+40,W[1]-13,.2+.7*grasp,-.13):
                P("M-4 0 L-71 77 L-42 54 L-35 43 L-41 79 L-17 24 L-9 39 L0 26","791f3ba5")
                P("M-47 71 Q-31 41 -12 22 L-34 68 L-30 56","ff985c96")
                P("M0 -14 Q1 -48 -110 -59 L-62 -56 L-112 -73 L-24 -55","8c263caa")
                line("M-4 -11 Q-17 -44 -45 -45 M-11 18 L-49 58",red[0],1.7)
            wash(*vadd(E1,(0,41)),121,70,"1c1834a9",-.16)
    arm(A,E1,W,-.09-.32*reach-.60*lock-.005*rub,True,grasp,.69*(1-grasp))
    with G(a2[0]-18,a2[1]-31,-.57,-.09,.53):scarf(0,0)
    # The lift of her cheek carries through into the close shot.
    inhale=sm(t,1.4,1.96)*sm(t,2.83,2.06)
    dx,dy=40+58*hit+6*squeeze-4*inhale,93-29*hit-8*squeeze+10*inhale
    with G(a2[0]-dx,a2[1]-dy,-.335,-.04-.32*hit-.08*squeeze+.038*run+.135*inhale,.335):
        profile(False,sm(t,-.19,-.02)-.45*inhale,.79,.89*walk+.46*pulse(t,.24,.24)+.08*sin(t*12))
    # her arm curls over his shoulder
    z=sm(t,-.33,.32)
    A=vadd(a2,(3,16-30*hit-6*squeeze))
    e,w,ang=swing(t,A)
    E1=mix(e,vadd(a1,(11,56-7*squeeze)),z)
    W=mix(w,vadd(a1,(-49+8*squeeze+17*inhale,6-3*squeeze+3*inhale)),sm(t,-.26,.23))
    if z>.01:
        with alpha(z):
            wash(*vadd(W,(-6,25)),40,58,"110e216a")
            wash(*vadd(E1,(4,37)),105,62,"19102b8e")
    arm(A,E1,W,lerp(ang,pi-.83+.46*inhale,z),False,grasp-.69*inhale,.69*(1-grasp)+.36*inhale,-1)
