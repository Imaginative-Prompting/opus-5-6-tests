p='embrace.py'
s=open(p).read()
s=s.replace('        girl_back(wind)','''        # silhouette opens up in profile, hair delayed behind the face
        P([(-71,-172),(-209,-136,-212,-45,-197,5),(-188,76,-227-24*wind,119-71*wind,-250-60*wind,122-95*wind),
           (-176,155-66*wind,-159,112-41*wind),(-166,155,-185-45*wind,182-69*wind),(-127,180,-98,95),
           (-83,161,-126-52*wind,181-36*wind),(-41,183,-26,131),(3,158,35,167),(17,132,23,100),(48,154,83,160),(45,110,64,14),(134,-104,5,-180,-71,-172)],
           L(-194,-92,-97,171,'643046','291d31','412037'),ink,3)
        line([(-62,-193),(-219,-141,-218,20,-190,42),(-176,119,-243-33*wind,128-68*wind)],ink,3.2)
        line([(-147,-22),(-184,57,-143,145,-224-45*wind,153-92*wind)],'994053',3)''')
s=s.replace('L132 -26 Q121 -6 149 29 Q155 36 131 43 L126 65 Q135 78 121 82','L132 -26 Q125 -7 148 27 Q159 38 130 43 L128 60 Q134 65 128 71 Q132 78 121 82').replace("P('M81 65 Q104 74 125 65 L128 77 L118 82 L97 82 Z','dc675b')",'''P("M130 -20 Q139 12 152 28 L132 38 L119 44 L124 40 L141 32 Q128 13 130 -20","ffed98")
        P("M87 63 Q104 74 125 65 L128 77 L118 82 L97 82 Z","d95851")
        P("M87 62 Q110 76 126 71 Q103 94 87 62","642037")
        P("M95 67 Q110 73 126 71 Q113 79 95 67","fffad7")
        E(135,27,6,3,"fff8c9",r=.5)''')
s=s.replace("E(19,1,20,24,'351c30')","""E(9,1,18,24,L(0,-12,0,16,'311c31','672835','d98545'),ink,2)
                E(13,-1,12,16,ink)
                E(3,-5,6,5,'fffcec')
                E(17,10,2,2,'fffbb2')""").replace("if sq>.4:line('M-33 11 Q-18 20 -5 20','fff5bf',3.6)","""if joy>.35 and not dad:
            line([(-32,6),(-23,13,-8,18-4*sq)],'ffedbb',2.8)
            E(-24,11,3.7,2.6,'fffbe7')
            line([(-26,-2),(-39,-8,-40,-13)],ink,2.4)
            line([(-24,-9-13*op),(1,-38-11*op,21,-18)],'963f41',2)""")
s=s.replace('def hug(t):','''def swing(t,a,far=False):
    # heel strikes and opposite hand pass each other every 405ms
    q=cos(2*pi*(t+.093)/.81)
    d=sm(t,-2.54,-1.41)
    up=sm(t,-1.67,-.65)
    enter=sm(t,-.56,-.04)
    if far:
        e,w,ang=(-5-108*q,151-13*q),(-143-121*q,45-46*q),pi+.57+.18*q
        e=mix(e,(-137-17*up,82-93*up),d)
        w=mix(w,(-272-11*up,22-128*up),d)
        e=mix(e,(-91,-14),enter)
        w=mix(w,(-115,-16),enter)
        ang=lerp(ang,pi+.27,d)
    else:
        e,w,ang=(10+116*q,168+12*q),(-121+131*q,83+23*q),pi+.52-.14*q
        e=mix(e,(-78-63*up,137-105*up),d)
        w=mix(w,(-179-85*up,99-178*up),d)
        ang=lerp(ang,pi+.14+.26*up,d)
    return vadd(a,e),vadd(a,w),ang
def hug(t):''')
s=s.replace('step=-cos(2*pi*(t+.04)/.405)','step=cos(2*pi*(t+.04)/.405)').replace('584+run*11','580+run*15').replace('333+run*16','330+run*20').replace('h2[0]-40+35*hit','h2[0]-58+49*hit').replace('angle=.58*sm(t,-.36,.17)-.48*sm(t,.73,1.61)+.12*hold*sin(t*2.55)','angle=.84*sm(t,-.36,.22)-.79*sm(t,.56,1.45)+.023*hold*sin(t*2.55)').replace('lift=79*pulse(t,.195,.29)','lift=111*pulse(t,.22,.27)').replace('Y=943-69*sin(angle)+27*(1-cos(angle))-lift','Y=975-max(71*sin(angle)+27*cos(angle),32)-lift').replace('angle=.49*sm(t,-.08,.64)-.28*sm(t,.77,1.8)+.1*hold*sin(2.55*t)','angle=.54*sm(t,-.08,.57)-.31*sm(t,.73,1.66)+.086*hold*sin(2.55*t)').replace('Y=943-69*sin(angle)+27*(1-cos(angle))','Y=975-max(71*sin(angle)+27*cos(angle),32)').replace('X=plant-478*sm(f,.41,.99)+27*pulse(f,.43,.14)','X=plant-478*sm(f,.42,.97)+18*pulse(f,.41,.14)').replace('Y=943-130*pulse(f,.61,.18)\n            angle=-.04+.82*pulse(f,.52,.18)','''angle=.95*sm(f,.19,.54)*sm(f,.9,.54)
            Y=975-max(71*sin(angle)+27*cos(angle),32)-91*sm(f,.383,.6)*sm(f,1,.61)''')
s=s[:s.index('    for a,dad,f in')]+'''    d=sm(t,-1.52,-.35)
    arrive=sm(t,-.54,.04)
    arm(a1,vadd(a1,(146+14*d-51*arrive,110-64*d)),vadd(a1,(271+21*d-176*arrive,125-75*d)),.06-.24*d,True,lock,.78-hit*.51,1,True)
    arm(a2,*swing(t,a2,True),False,lock,.67-hit*.5,-1,True)
    body(a1,h1,True,squeeze)
    body(a2,h2,False,squeeze)
    # Heads tuck past one another on opposite sides
    with G(a1[0]+37+63*hit,a1[1]-106+30*hit+10*grasp,.33,.06+.37*hit+.16*squeeze):
        profile(True,sm(t,-.19,.08),.73)
    # arm in indigo wraps low, elbow follows
    z=sm(t,-.415,.38)
    reach=sm(t,-1.64,-.39)
    A=vadd(a1,(-16,17))
    E1=mix(vadd(A,(56+34*reach,167-38*reach)),vadd(a2,(-47,124-17*squeeze)),z)
    W=mix(vadd(A,(166+68*reach,162-63*reach)),vadd(a2,(36-11*squeeze,86-11*squeeze)),sm(t,-.28,.29))
    if z>.01:
        with alpha(z):
            wash(*vadd(W,(21,-9)),84,58,"2a1231bd",-.56)
            wash(*vadd(E1,(0,41)),121,70,"1c1834a9",-.16)
    arm(A,E1,W,-.09-.32*reach-.56*lock,True,grasp,.69*(1-grasp))
    with G(a2[0]-18,a2[1]-31,-.57,-.09,.53):scarf(0,0)
    dx,dy=40+58*hit+6*squeeze,93-29*hit-8*squeeze
    with G(a2[0]-dx,a2[1]-dy,-.335,-.04-.32*hit-.08*squeeze+.038*run,.335):
        profile(False,sm(t,-.19,-.02),.79,.89*walk+.46*pulse(t,.24,.24)+.08*sin(t*12))
    # her arm curls over his shoulder
    z=sm(t,-.33,.32)
    A=vadd(a2,(3,16-35*hit-6*squeeze))
    e,w,ang=swing(t,A)
    E1=mix(e,vadd(a1,(10,53-7*squeeze)),z)
    W=mix(w,vadd(a1,(-43+8*squeeze,-3-3*squeeze)),sm(t,-.26,.23))
    if z>.01:
        with alpha(z):
            wash(*vadd(W,(-13,24)),57,70,"110e216a")
            wash(*vadd(E1,(4,37)),105,62,"19102b8e")
    arm(A,E1,W,lerp(ang,pi-.91,z),False,grasp,.69*(1-grasp),-1)
'''
open(p,'w').write(s)
p='film.py'
s=open(p).read()
a=s.index('    p=(t-3.083')
b=s.index('    def wipe():',a)
s=s[:a]+'''    tau=t+17.5-impact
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
''' +s[b:]
s=s.replace('extra(3160*t-2222','extra(3880*t-2533').replace('else: traffic(t-.41)','else: traffic(t+.47)').replace('sun(1084+106*sin(t*2.27),246,.29+.53*pulse(T,-.38,.46))','sun(1160+77*sin(t*2.27),157,.27+.54*pulse(T,-.44,.38))')
s=s.replace('traffic(t+12)','traffic(t+16)').replace('extra(-449+566*t,1645,2.16,t*.93','extra(-644+861*t,1530,1.87,t*1.58')
open(p,'w').write(s)
