p='movie.py'
s=open(p).read()
def chunk(a,b,repl,after=''):
    global s
    i=s.index(a,s.index(after))
    j=s.index(b,i)
    s=s[:i]+repl+s[j:]
chunk('            if t<1.159:', '            if 1.13<t<1.4:', '''            if t<1.026:
                with g(xx,yy):
                    C.stand(t,yaw=.86-.61*S(t,.965,1.17),pitch=-.42+.38*J,pupil=.88,lift=1-.25*arch,puff=arch,arch=91*arch-59*J,flat=arch*.92,mouth=.86*bump(t,.19,.56,.88),hiss=True,twitch=(.1,-.19),danger=.72*arch,shadow=False,raiseP=(-46,-17-86*J,.98*J),offset=-43*arch)
                ground(xx-126,1,294,21)
            elif t<1.436:
                r=t*24
                side=1 if r<29.5 else -1
                # the cat twists through an arcing hop, with the hind legs following the shoulders
                root=k(r,24,-209,27,-296,30,-426,33,-617,35,-818)
                up=-164*sat(1-((r-29.1)/5.36)**2)
                u=S(r,24,29.5)-S(r,29.5,35.2)
                H=k(r,24,-269,27,-272,29,-242,31,-235,35,-232)
                ground(root-side*91,0,263-u*98,29)
                with g(root,up,0,side,1):
                    rump=(-234+203*u,H-4+29*u)
                    tr=off(rump,-43,-24)
                    curl=[tr,off(tr,-159+132*u,-74),off(tr,-129+117*u,-223),off(tr,-87+55*u,-279+39*u)]
                    C.body(t,rump,(0,H+25),(84-79*u,H-67+31*u),
                           [(rump[0]+29,-23-69*u,.41*u),(rump[0]-42,-28-56*u,.71*u)],
                           [(31,-34-81*u,.41*u),(-24,-31-93*u,1.21*u)],
                           tailcurve=curl,arch=67-64*u,puff=.82-.41*u,swing=.73*u,yaw=.87*(1-u)+side*.09,pitch=-.16+.32*u,flat=.79,pupil=.88,gaze=(.9-.72*u,.16),danger=.45)
            else:
                with g(-773-2404*(t-1.436),0,0,-1,1):
                    C.run(t,t*2.44,yaw=.68+.26*S(t,1.415,1.55))
''')
chunk('            if t<.32:','            else:\n                u=t-.973', '''            if t<.22:
                with g(1536-2861*t,0,0,-1,1):
                    C.run(t,.459+t*2.48)
            elif t<.973:
                u=sat((t-.341)/.632)
                X=660-1007*u + 187*S(t,.341,.197)
                H=k(t,.215,-171,.289,-196,.341,-286)+(-611*u-201*sin(pi*u))
                ground(X,0,238,25)
                with g(X,0,0,-1,1):
                    a=S(t,.23,.441)
                    land=S(u,.62,1)
                    hip=(-197+19*a-121*land,H+17+135*a-182*land)
                    shoulder=(0,H)
                    neck=(111-42*a+43*land,H-29-76*a+63*land)
                    # flex, load, spring with the leading feet reaching the ledge
                    backlegs=[];hands=[]
                    for i in [0,1]:
                        foot=(-137-54*i-278*S(t,.31,.56)+112*land, min(-17,H+316-147*land+34*i),1.51*S(t,.36,.51)-.89*land)
                        fore=(12-47*i+162*S(t,.215,.425)-32*i-95*land,min(-17,H+158-226*S(t,.22,.415)-38*i+219*land),-.58*S(t,.22,.437)+.76*land)
                        backlegs.append(foot)
                        hands.append(fore)
                    C.body(t,hip,shoulder,neck,backlegs,hands,arch=41-19*a+11*land,lift=.19+.26*land,flat=.72,gaze=(.94,-.56+.89*land),yaw=.94,pitch=-.12-.25*a+.45*land,pupil=.81,swing=.61-.72*land)
''','def leap(')
chunk('            if t<hit:', '            else:\n                with g(X,-H-68', '''            if t<hit:
                u=t/hit
                with g(-418+997*u,-876+303*u,0):
                    # descending from the top of the sideboard
                    v=S(u,.46,1)
                    hip=(-231+88*v,-171+86*v)
                    fore=[(161+22*i-104*v,139+47*i-43*v,-.2+1.2*v)for i in [-1,1]]
                    backfeet=[(-376+73*i+307*v,-126+66*i+233*v,1.5-1.22*v)for i in [-1,1]]
                    C.body(t,hip,(0,0),(123,20+12*v),backfeet,fore,arch=19+17*v,lift=.71,pupil=.92,flat=.79,swing=.28,yaw=.83-.4*v,pitch=.389-.117*v,gaze=(.39,.92),red=.5,danger=.48)
''','def connect(')
s=s.replace('min(-17,H+316-147*land+34*i)','min(-17,H+316-147*land+34*i)')
open(p,'w').write(s)
