p='film.py'
s=open(p).read().replace('with G(491-1304*sm(t,.41,1.37),414-161*v,2.26,.06-.15*sm(t,0,1.25)):', 'with G(171-1681*sm(t,.41,1.37),-132-168*v,4.87,.06-.15*sm(t,0,1.25)):')
a=s.index('    # her suitcase')
b=s.index('        sleeve(-122',a)
s=s[:a]+'''    x=1031+163*t-1763*take
    y=480+44*t-224*v-140*take
    with G(x,y,7.29,-.01-.17*v):
        # the thumb hooks under the grip, behind the handle
        P([(-7,-12),(17,-15,30,-9),(33,-6,43,9-v*6),(53,13-9*v,46,21-13*v),(42,24-14*v,27,18-10*v),(-14,13)],L(0,18,46,3,"ba554d","ee805e"),ink,1.35)
    with G(1236+163*t,514+44*t,4.51,.014+t*.012):
        with G(0,429,1,0):roller(0,0,1,'327c86',True)
        with alpha(1-v):
            wash(3,.6,69,13,'0c0b21f2')
    # fingers unwind successively
    with G(x,y,7.29,-.01-.17*v):
        P("M-23 -13 C-7 -13 8 -21 22 -18 Q36 -20 43 -12 L40 10 Q25 18 14 14 L-15 12",L(3,-17,2,13,"ffd999","ffb583","e87860"),"82313a",1.25)
        for i in range(4):
            k=sm(t,.116+i*.041,.502+i*.053)
            tx=lerp(21+10*i,[46,58,66,69][i],k)
            ty=lerp([21,24,25,19][i],[19,14,6,-4][i],k)
            kx=lerp(tx-2,tx-12,k)
            ky=lerp(5-i*5,[14,9,3,-7][i],k)
            with G():
                # knuckle and nail
                sh=[(6+5*i,8-7.3*i),(kx-13,ky-7,kx-4,ky-7,kx,ky-5.6),
                   (kx+6,ky-5,tx+5,ty-6,tx+4.5,ty-.3),
                   (tx+4.5,ty+6,tx-4.2,ty+6,tx-4.7,ty-.4),(kx-5,ky+5),
                   (kx-7,ky+3,12+5*i,15-i*7)]
                P(sh,L(kx-3,ky-4,tx,ty+6,"ffd899","ffaf77","df725d"))
                line(sh[1:] if i==3 else sh[2:],"79293b",1.28)
                if i==3:line(sh[:2],"79293b",1.34)
                E(tx-.24,ty-.81,2.7,3.59,"ffdb9e","cf6655",.54,r=-.91*k)
                line([(kx-3,ky-4),(kx-.4,ky-4,kx-.1,ky-2)],"d76753",.9)
                wash(kx,ky,5,4,"ee645634")
        line("M-2 -7 Q10 -10 19 -12 M-1 0 Q6 0 12 -4","c4554646",.73)
''' +s[b:]
# stroke starts at each cubic knot
s=s.replace('line(sh[1:] if i==3 else sh[2:],"79293b",1.28)','line([sh[1][-2:]]+sh[2:],"79293b",1.28)')
open(p,'w').write(s)
