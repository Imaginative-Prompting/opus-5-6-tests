p='clothes.py'
s=open(p).read().replace('M-12 -11 Q5 -12','M-24 -12 Q5 -12').replace('L9 16 L-10 14','L9 16 L-23 14 Z')
s=s.replace('(-3,-4),(kn*.5,-5.6','(-4,-4),(kn*.5,-5.6').replace('(tip+5,dep-4,tip+4,dep+2,tip,dep+4)','(tip+5,dep-4,tip+5,dep+3,tip,dep+4)').replace("if cuff:\n            with G(d-9","if cuff and r2<122:\n            with G(d-9")
s=s.replace('if hand:palm','''if hand:
        rod(*W1,*W, "a54d48",29)
        rod(*W1,*W, "e78b63" if dad else "ffb282",26)
        palm''').replace('8,1.11 if dad','8,1.11 if dad')
s=s.replace("P('M-99 35 Q-80 131 -126 196 Q-21 310 90 213 L86 62 Z'", "P('M-96 42 Q-82 153 -126 187 Q-20 218 90 214 L86 62 Z'").replace('M-91 162 Q-24 211 95 195 L107 231 Q11 263 -72 208 Z','M-91 165 Q-14 215 91 190 L107 230 Q8 274 -77 212 Z')
s=s.replace('M-102 184 L135 201','M-102 168 L135 196')
open(p,'w').write(s)
p='embrace.py'
s=open(p).read().replace('(-143-121*q,45-46*q)','(-112-102*q,66-32*q)').replace('(-272-11*up,22-128*up)','(-262-8*up,22-91*up)').replace('(-179-85*up,99-178*up)','(-180-81*up,99-131*up)').replace("ang=lerp(ang,pi+.14+.26*up,d)","ang=lerp(ang,pi+.14+.11*up,d)").replace('(-137-17*up,82-93*up)','(-126-16*up,92-89*up)').replace('(-78-63*up,137-105*up)','(-78-54*up,137-92*up)')
s=s.replace('    W=mix(vadd(A,(166+68*reach,162-63*reach)),vadd(a2,(36-11*squeeze,86-11*squeeze)),sm(t,-.28,.29))','''    rub=26*pulse(t,1.34,.43)+24*pulse(t,11.43,.73)+21*pulse(t,13.18,.55)
    W=mix(vadd(A,(166+66*reach,162-59*reach)),vadd(a2,(30-12*squeeze-.43*rub,86-16*squeeze-rub)),sm(t,-.28,.29))''')
s=s.replace('wash(*vadd(W,(21,-9)),84,58,"2a1231bd",-.56)','''wash(*vadd(W,(9,-8)),60,49,"2a1231bd",-.56)
            with G(W[0]+40,W[1]-13,.2+.7*grasp,-.13):
                P("M-4 0 L-71 77 L-42 54 L-35 43 L-41 79 L-17 24 L-9 39 L0 26","791f3ba5")
                P("M-47 71 Q-31 41 -12 22 L-34 68 L-30 56","ff985c96")
                P("M0 -14 Q1 -48 -110 -59 L-62 -56 L-112 -73 L-24 -55","8c263caa")
                line("M-4 -11 Q-17 -44 -45 -45 M-11 18 L-49 58",red[0],1.7)''').replace('arm(A,E1,W,-.09-.32*reach-.56*lock','arm(A,E1,W,-.09-.32*reach-.60*lock-.005*rub')
s=s.replace('16-35*hit-6*squeeze','16-30*hit-6*squeeze').replace('(10,53-7*squeeze)','(11,56-7*squeeze)').replace('(-43+8*squeeze,-3-3*squeeze)','(-49+8*squeeze,6-3*squeeze)').replace('wash(*vadd(W,(-13,24)),57,70','wash(*vadd(W,(-6,25)),40,58').replace('lerp(ang,pi-.91,z)','lerp(ang,pi-.83,z)')
s=s.replace('squeeze=sm(t,.52,.86)','squeeze=sm(t,.44,.83)')
open(p,'w').write(s)
