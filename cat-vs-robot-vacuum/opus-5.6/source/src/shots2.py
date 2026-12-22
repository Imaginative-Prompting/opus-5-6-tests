from film import *
import acts2 as a
SH=[]
def S(*x,**k): SH.append(Shot(*x,**k)); return SH[-1]
RB=(1.2,-.72)
S('s100',a.groom,.1,5.9,lambda u,t,s: dict(eye=lerp((-.06,-1.70,.225),(.02,-1.63,.225),u/6),at=lerp((.79,-.86,.215),(.81,-.86,.205),u/6),lens=42,f=2.4,focus=lerp(s.head(t),(1.2,-.72,.06),ease(u,1.55,1.95)*(1-ease(u,4.3,4.8)))),note='victory lick; it turns behind the cat')
PU=np.array([.1685,.030,-.018])      # along the cat's own line of sight
S('s110',a.groom,5.75,1.35,lambda u,t,s: dict(eye=s.eyeball(5.9)+PU*(.82-.12*u),at=s.eyeball(t)+np.array([.004,-.006,.002]),lens=92,f=6.3,focus=s.eyeball(t)),mood='day',lights=[dict(type='area',disk=True,loc=(1.005,-.905,.215),at=(.703,-1.109,.293),power=.35,size=.055,color=(1,.04,.015),anim=lambda t,u: float(ease(u,.05,.40)))],note='pupil blows wide')
S('s120',a.turn,.0,1.7,lambda u,t,s: dict(eye=np.array([2.12,-2.36,1.22])+hit(u,.40,.010)+hit(u,.80,.010)+hit(u,1.13,.014),at=(.62,.25,.50),lens=23,f=5.6),mood='mix',mix=lambda u: [smooth((u-q)/.13) for q in (.32,.72,1.06)],blinds=lambda u,w: a.shut(u,w),bars=lambda u: float(smooth((u-1.02)/.30)),note='blinds slam: bang bang bang')
S('s130',a.turn,1.85,.95,lambda u,t,s: dict(eye=(.84,-1.08,.17),at=(1.17,-.74,.072),lens=50,f=3.2,focus=(1.12,-.78,.08)),mood='dark',bars=1,note='hood cracks open')
S('s140',a.turn,2.70,.95,lambda u,t,s: dict(eye=np.array([.78,-1.30,.045])+hit(t,3.10,.008)+hit(t,3.40,.006),at=(1.08,-.86,.085),lens=32,f=3.5,focus=(1.0,-.98,.03)),mood='dark',bars=1,note='legs slam down')
S('s150',a.turn,4.20,1.15,lambda u,t,s: dict(eye=(.56,-.60,.30),at=(1.02,-.72,.20),lens=30,f=3.0,focus=(.85,-.62,.24)),mood='dark',bars=1,note='arms, claws')
S('s160',a.turn,5.15,1.40,lambda u,t,s: dict(eye=lerp((.52,-.74,.10),(.44,-.75,.18),smooth(u/1.4)),at=s.rob(t,(.03,0,-.02))+np.array([0,0,.01]),lens=38,f=4.0,focus=s.rob(t,(.05,0,-.03))),mood='dark',bars=1,nocat=True,note='eyes light one by one')
S('s170',a.turn,6.45,2.75,lambda u,t,s: dict(eye=np.array([-.34,-.98,.13])+np.array([0,.03*u,0])+shake(u,.0025,5,3)*ease(u,.6,.8)*(1-ease(u,2.2,2.5)),at=lerp((.86,-.72,.36),(.92,-.72,.42),smooth(u/2)),lens=25,f=5.6,focus=(1.1,-.72,.5)),mood='dark',bars=1,note='it towers, it roars')
S('s180',a.turn,9.40,1.65,lambda u,t,s: dict(eye=np.array([.80,-1.22,.24])+shake(u,.0012,3,1),at=lerp((.24,-.78,.23),(.26,-.78,.245),ease(u,.1,.5)),lens=44,f=3.5,focus=s.head(t)),mood='dark',bars=1,note='hiss')
S('s190',a.turn,11.1,2.8,lambda u,t,s: dict(eye=lerp((.62,-3.35,.26),(.62,-3.15,.25),u/2.8),at=(.66,-.6,.31),lens=46,f=5.6,focus=(.7,-.75,.3)),wild='south',mood='dark',bars=1,note='stand-off')
