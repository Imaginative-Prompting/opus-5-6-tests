from film import *
import acts1 as a
SH=[]
def S(*x,**k): SH.append(Shot(*x,**k)); return SH[-1]
S('s010',a.nap,1.0,6.2,lambda u,t,s: dict(eye=lerp((2.30,-1.75,1.22),(1.62,-1.02,.98),smoother(u/6.2)*.98+.02*u/6.2),at=lerp((-.62,1.35,.62),(-.62,1.45,.60),u/6.2),lens=27,f=5.6,focus=None),note='wide, asleep in the sun; owner leaves')
S('s020',a.nap,8.4,4.0,lambda u,t,s: dict(eye=lerp((.10,1.03,.645),(.05,1.06,.66),u/4),at=lerp((-.445,1.50,.525),(-.455,1.50,.575),ease(u,2.3,3.3)),lens=78,f=6.3,focus=np.array(s.eyeball(t,-1))*.5+np.array(s.eyeball(t,1))*.5),note='ear, eye')
S('s030',a.dock,.25,4.4,lambda u,t,s: dict(eye=(2.80,-1.42,.07),at=lerp((2.40,-2.32,.085),(2.50,-1.70,.07),ease(u,2.6,4.4)),lens=38,f=3.2,focus=s.rob(t,(.17,0,0))),note='dock wakes, rolls out')
S('s040',a.nap,13.4,3.0,lambda u,t,s: dict(eye=lerp((.34,.80,.70),(.28,.84,.70),u/3),at=(-.475,1.535,.565),lens=70,f=5.6,focus=np.array(s.eyeball(t,-1))*.5+np.array(s.eyeball(t,1))*.5),note='head tracks')
S('s050',a.nap,15.6,3.7,lambda u,t,s: dict(eye=lerp((.34,-.98,.12),(.26,-.92,.125),smooth(u/3.7)),at=(-.33,.55,.29),lens=37,f=4.0,focus=lerp(s.rob(t),(-.45,1.5,.6),ease(u,1.6,2.0))),note='bonk; head tilt')
S('s060',a.descend,.25,3.0,lambda u,t,s: dict(eye=(1.22,.62,.30),at=lerp((-.22,1.22,.42),(.0,.85,.20),ease(u,.5,1.7)),lens=36,f=4,focus=s.bone(t,'spine4')),note='hops down')
S('s070',a.stalk,.35,6.2,lambda u,t,s: dict(eye=lerp((-.26,-2.10,.16),(.50,-2.10,.16),smooth(u/6.2)),at=lerp((-.32,-.55,.20),(.42,-.55,.19),smooth(u/6.2)),lens=34,f=4.0,focus=lerp((-.4,-.72,.15),(.35,-.72,.15),u/6.2)),note='red light, green light')
S('s080',a.contact,.7,3.4,lambda u,t,s: dict(eye=(.72,-.86,.150),at=lerp((1.15,-.55,.125),(1.14,-.50,.145),ease(u,2.2,2.6)),lens=62,f=5.6,focus=s.eyeball(t,-1)*.6+np.array(s.bone(t,'head',(3.5,0,-1)))*.4),note='sniff, beep, flinch')
S('s090',a.contact,4.65,7.2,lambda u,t,s: dict(eye=lerp((1.27,-1.62,.25),(1.24,-1.50,.25),u/7.2),at=lerp((1.205,-.60,.135),(1.205,-.58,.150),ease(u,5.5,7)),lens=54,f=5.6,focus=s.eyeball(t,-1)),note='tap, tap tap tap, off')
