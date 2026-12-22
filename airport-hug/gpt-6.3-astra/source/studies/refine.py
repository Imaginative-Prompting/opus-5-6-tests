p='faces.py'
s=open(p).read()
a=s.index('def tear(x')
b=s.index('def girl_back')
s=s[:a]+'''def tear(x,y,d,dx=-18):
    if d<=.0001:return
    # changing catchlights on a trail of moisture
    h=98*d
    with G(x,y):
        w=sm(d,.005,.19)
        a=sm(d,.4,.91)
        x1=dx*min(1,d*2.5)
        x2=dx*min(1,d*1.52)
        X=dx*(.26+.64*d)*sm(d,0,.23)
        sh=[(1,-1),(x1,h*.32,x2,h*.61,X,h)]
        with alpha(w*(1-.68*a)):
            line(sh,'a7354061',7)
            line(sh,'ffe2acc9',4.8)
            P([(2,0),(x1,h*.32,x2+1,h*.61,X+1,h),(x2+2,h*.61,x1+4,h*.32,1,0)],'ffffdcbd')
            line([(x1*.48+1,h*.19),(x1*.89+1,h*.36)],'fff8d6de',1.6)
        if d>.11 and dx<0:
            E(x1*.3-1,h*.13,1.7,2.6,'fff5ccce',r=.4)
            E(x2*.95,h*.65,1.3,4.8,'ffedc6de',r=-.12)
        with G(X,h,.35+.65*w):
            P("M0 -24 Q.3 -13 5 -6 Q10 5 1 8 Q-11 9 -5 -6 Q-.8 -13 0 -24",L(-2,-17,4,8,"ffe6a72e","b94744a4","ffe79fd3"))
            E(.1,0,5.2,6,"ffe2adc4")
            E(1.5,2.7,3.4,3.2,"fffdeb")
            E(-2,-3.5,1.2,1.3,"fffef4")
            with G(2,2.7,.16+.84*pulse(d,.66,.074)):
                P("M-10 0 Q0 0 0 -13 Q0 0 11 0 Q0 0 0 14 Q0 0 -10 0","ffffd8")
''' +s[b:]
s=s.replace('E(X+side*9,Y-5,5.3,4.6','E(X+side*7,Y-4,5.3,4.6')
s=s.replace('line([(-33,outer+6),(-21,bot+3,2,bot+4,18,bot*.91+2)],\'fff1cb\',3.4)','''P([(-33,outer+6),(-21,bot+3,2,bot+4,18,bot*.91+2),(-9,bot+7,-24,bot+9,-33,outer+6)],'fff1cb')''')
# bangs are swept away from the brow
s=s.replace('C88 -83 52 -48 12 -34 Q39 -55 44 -77 Q14 -31 -68 -19 Q-83 33','C88 -87 57 -63 18 -53 Q39 -66 44 -82 Q6 -46 -68 -27 Q-83 33').replace('M36 -89 Q9 -31 -51 -29','M36 -97 Q9 -49 -51 -38').replace("M77 -170 Q58 -81 -34 -45","M77 -170 Q58 -87 -34 -51")
s=s.replace('M87 -128 C113 -78 71 -61 66 -28 Q40 -45 -17 -17 L-59 0','M87 -128 C113 -78 71 -64 66 -42 Q40 -57 -17 -33 L-59 -17')
s=s.replace('if part>.21:', 'if part>.29:').replace('min(7,20*part)','min(7,24*(part-.28))').replace('min(6,20*part)','min(6,24*(part-.28))')
s=s.replace("P('M-20 -211 C50", "P('M-20 -211 C50")
open(p,'w').write(s)
p='close.py'
s=open(p).read().replace('    with G(1461,509,-2.12,-.07,2.12):frontal(dad)','    if not dad:\n        with G(1461,509,-2.12,-.07,2.12):frontal(dad)')
s=s.replace('xx=1257-99*q+11*sway','xx=1237-104*q+17*sway-20*dad').replace('yy=375+95*q','yy=368+88*q').replace('sm(t,-.5,1.94)*.89','(sm(t,-.48,1.94)*.71+sm(t,2.03,4.7)*.34)').replace('sm(t,.85,3.96)*.95','(sm(t,.94,2.46)*.77+sm(t,2.63,4.6)*.27)').replace('    with G(406+q*62','''    wash(1050,609-18*q,398,104,'81163769',.25)
    with G(464+q*33''').replace('    back_coat(not dad,q,g)','''    if dad:
        line("M786 39 C876 116 868 341 985 417","722b4299",4)
    back_coat(not dad,q,g)''').replace('y=792-66*g+19*cos(t*2.09)','y=764-67*g+16*cos(t*2.09)').replace('a=2.99-.32*g+.079*shake','a=3.04-.32*g+.033*shake').replace('x=705+43*g+61*sway','x=709+38*g+37*sway').replace('x-292,y+132','x-324,y+121')
s=s.replace("palm(x,y,a,6.55,-1,False,g,.5*(1-g))","""palm(x,y,a,6.47,-1,False,g,.54*(1-g))
        with G(x,y,6.47,a,-6.47):
            line("M11 -7 Q17 -9 24 -14 M13 -5 Q22 -7 26 -6 M12 3 Q20 2 24 3","bf58423c",.82)
            for xx,yy in [(31,-13),(33,-5),(31,4),(30,13)]:
                wash(xx,yy,6,4,'fa65414b')
                line([(xx-1,yy-2),(xx-2,yy,xx-1,yy+1)],'ae474988',.61)""")
s=s.replace('E(58,34,7,4,"fff7b7")','''E(58,34,7,4,"fff7b7")
            line("M128 119 Q312 52 577 133","7418336b",3)
            dash("M148 121 Q325 58 575 141","ff80634f",2.6,(11,12))''')
open(p,'w').write(s)
