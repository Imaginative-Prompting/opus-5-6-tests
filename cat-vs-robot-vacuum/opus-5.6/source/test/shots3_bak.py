from film import *
import acts3 as a
SH=[]
def S(*x,**k): SH.append(Shot(*x,**{**dict(mood='dark',bars=1),**k})); return SH[-1]
def hz(L,k):
    """thin a flour cloud"""
    return [(x,y,z,r,q*k) for x,y,z,r,q in L]
S('s200',a.slam,.02,1.25,lambda u,t,s: dict(eye=np.array([.10,-2.35,.17])+hit(t,.54,.035),at=lerp((.34,-.76,.36),(.10,-.78,.28),ease(u,.5,.95)),lens=33,f=5.6,focus=(.2,-.79,.2)),wild='south',note='slam; straight up')
S('s210',a.slam,1.16,1.5,lambda u,t,s: dict(eye=np.array([.30,-1.55,.15])+sum(hit(t,q,.0035,17,.05) for q in (1.36,1.52,1.68,1.86,2.02,2.18))+shake(u,.002,4,2),at=(.15,-.79,.215),lens=30,f=4,focus=(.10,-.82,.25)),red=.42,lights=[dict(type='area',loc=(.10,-1.95,.95),at=(.05,-.8,.25),power=5.5,size=.7,color=(.62,.82,1.0),glossy=False)],note='bap bap bap bap bap bap')
S('s220',a.scrabble,.0,1.32,lambda u,t,s: dict(eye=np.array([-.72,-1.42,.085])+hit(t,.36,.014)+hit(t,.82,.014),at=lerp((.12,-.82,.15),(-.10,-.84,.15),ease(u,.9,1.5)),lens=30,f=4,focus=s.bone(t,'spine3')),note='running on the spot')
S('s230',a.chase,.30,1.55,lambda u,t,s: dict(eye=np.array([s.bone(t,'spine3')[0]+.18-.10*u,-2.05,.24])+shake(u,.007,6,4),at=np.array([s.bone(t,'spine3')[0]+.36,-1.02,.25])+shake(u,.004,5,8),lens=23,f=5.6,focus=s.bone(t,'spine3')),wild=('credenza','south'),note='chase')
S('s240',a.table,.12,1.75,lambda u,t,s: dict(eye=np.array([.92,.22,.085])+hit(t,.505,.022),at=lerp((-.8,.36,.25),(-.8,.36,.42),ease(u,.25,.6)),lens=24,f=5.6,focus=s.bone(t,'spine3') if t<.62 else (-.7,.36,.3)),tmap=[(0,.12),(.40,.50),(1.0,.74),(1.75,1.25)],note='table')
S('s260',a.cred,.0,2.0,lambda u,t,s: dict(eye=np.array([s.bone(t,'spine3')[0]+.30,-1.12,1.00])+shake(u,.006,6,3),at=np.array([s.bone(t,'spine3')[0]+.02,-2.35,.80]),lens=25,f=5.6,focus=s.bone(t,'spine3')),tmap=[(0,.10),(.3,.25),(2.0,.99)],note='everything goes')
S('s265',a.cred,.0,1.1,lambda u,t,s: dict(eye=np.array([.80,-2.02,.90])+shake(u,.006,6,3),at=(-.6,-2.33,.80),lens=30,f=4.5,focus=s.bone(t,'head')),tmap=[(0,.40),(1.1,.93)],wild=('bookcase','top','shelf'),note='head on')
S('s270',a.cred,.0,1.55,lambda u,t,s: dict(eye=np.array([-.22,-.18,.075])+hit(t,.94,.010)+hit(t,1.14,.007),at=lerp((.36,-1.45,.52),(.60,-1.40,.46),u/1.5),lens=22,f=5.6,focus=(.42,-.85,.12)),tmap=[(0,.80),(.55,1.02),(1.55,1.40)],note='smash')
import acts4 as d
S('s280',d.shelf,.10,1.95,lambda u,t,s: dict(eye=(.62,-2.16,.44),at=lerp((1.05,-1.45,.52),(1.14,-1.55,.60),ease(u,1.2,1.8)),lens=24,f=4.5,focus=s.rob(t)),note='where did it go')
S('s290',d.shelf,2.05,1.5,lambda u,t,s: dict(eye=(1.00,-1.34,1.48),at=(1.27,-2.42,2.115),lens=lerp(50,55,u/1.5),f=4.5,focus=s.head(t)),tmap=[(0,1.62),(1.5,3.05)],note='eye contact')
S('s300',d.shelf,3.05,1.15,lambda u,t,s: dict(eye=(1.27,-2.33,2.36),at=(1.50,-1.91,.80),lens=25,f=6.3,focus=s.rob(t)),nocat=True,note='no no no')
S('s305',d.shelf,4.05,.85,lambda u,t,s: dict(eye=(1.12,-1.52,1.66),at=(1.285,-2.42,2.15),lens=47,f=4,focus=s.head(t)),tmap=[(0,4.00),(.85,4.80)],note='push')
S('s310',d.shelf,0,1.75,lambda u,t,s: dict(eye=np.array([2.40,-1.22,.98])+hit(t,5.285,.02,14,.10),at=(1.55,-1.95,.62),lens=29,f=4.5,focus=s.rob(t)),tmap=[(0,4.98),(.28,5.20),(1.15,5.38),(1.75,5.80)],note='smash')
S('s320',d.shelf,0,1.45,lambda u,t,s: dict(eye=np.array([2.55,-1.02,.70])+hit(t,6.26,.012,14,.1)+hit(t,6.42,.012,14,.1)+hit(t,6.84,.012,14,.1),at=(1.52,-1.94,.70),lens=28,f=5.6,focus=s.rob(t)),tmap=[(0,5.86),(1.45,7.16)],note='bonk bonk bonk')
S('s330',d.topple,0,2.5,lambda u,t,s: dict(eye=np.array([-1.02,-.62,.80])+shake(u,.004,5,3)+hit(t,1.39,.03),at=lerp((1.35,-1.75,1.66),(1.38,-1.30,.76),ease(u,1.30,2.10)),lens=20,f=5.6,focus=s.bone(t,'spine3')),tmap=[(0,.24),(.45,.60),(1.75,1.10),(2.5,1.55)],note='timber')
S('s340',d.rodeo,.1,1.9,lambda u,t,s: dict(eye=np.array([s.rob(t)[0]*.6+.15,-2.95,.62])+shake(u,.012,4,6),at=s.rob(t)*np.array([.8,.9,.25])+np.array([.04,0,.44]),lens=31,f=5.6,focus=s.rob(t)),wild='south',note='rodeo')
S('s345',d.rodeo,1.75,1.15,lambda u,t,s: dict(eye=s.rob(t)+np.array([.62*np.cos(2.2+u*.8),.62*np.sin(-2.2+u*.8)*1.0,.42])+shake(u,.012,6,9),at=s.rob(t,(.08,0,.15)),lens=30,f=4.5,focus=s.bone(t,'head')),wild='south',note='bite, kick')
S('s350',d.island,0,1.9,lambda u,t,s: dict(eye=np.array([2.50,1.62,1.52])+hit(t,.24,.01),at=(2.93,-.32,1.00),lens=lerp(30,34,u/1.9),f=5.6,focus=s.head(t)),tmap=[(0,.03),(.45,.42),(1.9,1.10)],fog=lambda t,u: hz(d.puff(t,d.island().tf),.32),fogcol=(.42,.44,.44),note='plates, flour')
S('s360',d.fogact,.3,2.1,lambda u,t,s: dict(eye=lerp((2.10,1.22,.50),(2.04,1.12,.50),u/2),at=s.rob(t)+np.array([.05,0,.02]),lens=40,f=4,focus=s.rob(t)),fog=lambda t,u: hz(d.HAZE(t,u),0.3),fogcol=(.10,.14,.16),nocat=True,note='red eyes in the fog')
S('s370',d.fogact,1.55,2.2,lambda u,t,s: dict(eye=lerp((1.80,-.33,1.13),(1.95,-.31,1.13),u/2.2),at=(2.86,-.14,1.005),lens=60,f=3.2,focus=s.head(t)),fog=lambda t,u: hz(d.HAZE(t,u),0.28),fogcol=(.10,.14,.16),nobot=True,note='wiggle')
S('s400',d.duel,0,2.3,lambda u,t,s: dict(eye=lerp((1.62,-2.45,.66),(1.42,-2.45,.74),smooth(u/2.3)),at=lerp((1.62,.12,.92),(1.36,.12,1.02),smooth(u/2.3)),lens=36,f=5.6,focus=(1.4,.12,1.0)),tmap=[(0,.02),(.42,.36),(2.3,.485)],wild='south',fog=lambda t,u: hz(d.HAZE(t,u),.115),fogcol=(.10,.14,.16),note='mid air')
S('s420',d.duel,0,1.5,lambda u,t,s: dict(eye=lerp((.10,-1.25,1.04),(.16,-1.18,1.04),u/1.5),at=(1.10,.15,1.035+.095*(1-float(ease(u,.05,1.0)))),lens=50,f=5.6,focus=s.head(t)),tmap=[(0,.490),(1.5,.585)],wild='south',fog=lambda t,u: hz(d.HAZE(t,u),.115),fogcol=(.10,.14,.16),note='both look at the door')
