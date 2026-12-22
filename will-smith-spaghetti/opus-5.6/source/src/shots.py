# Shot list and cameras.  Everything in world mm; T is story time.
import numpy as np, choreo as ch
Tr=ch.Tr
def S(name,T0,T1,cam,tgt,lens,foc,f=2.8,**k): return dict(name=name,T0=T0,T1=T1,n=int(round((T1-T0)*24)),cam=cam,tgt=tgt,lens=lens,foc=foc,f=f,**k)
def bundle(t): p,R,_=ch.fork(t); return p+R[:,2]*17
SHOTS=[
 S('window_in',-4.0,0.0,Tr((-4.,(-330,95,4450)),(0.,(-250,70,4250))),Tr((-4.,(30,-110,0)),(0.,(16,-130,0))),Tr((-4.,80),(0,84)),Tr((-4.,1762),(-2.6,1756),(-1.1,4150),(0.,4150)),f=1.3,ext=True),
 S('twirl',.15,4.55,Tr((0.,(-150,-318,668)),(4.6,(-62,-338,600))),Tr((0.,(-4,-440,326)),(1.4,(0,-447,324)),(4.6,(2,-441,322))),Tr((0.,86),(4.6,100)),lambda t: ('p',np.array([0,-440.,332.])),f=5.6),
 S('lift',4.5,7.4,Tr((4.5,(150,-322,800)),(5.6,(150,-290,806)),(6.9,(128,-214,800)),(7.5,(120,-200,795))),Tr((4.5,(2,-424,322)),(5.3,(4,-392,305)),(6.4,(2,-190,190)),(7.0,(0,-112,120)),(7.5,(0,-98,110))),Tr((4.5,66),(5.6,60),(7.0,56),(7.5,57)),lambda t: ('mix',bundle(t),ch.neck_xf(t)(np.array([[20,-6,18.]]),True)[0],ch.ease((t-6.55)/.6)),f=3.2),
 S('want',7.35,9.85,Tr((7.3,(268,-46,800)),(9.9,(240,-52,745))),Tr((7.3,(-14,-66,30)),(9.9,(-10,-68,40))),Tr((7.3,82),(9.9,84)),lambda t: ('p',ch.neck_xf(t)(np.array([[20,-6,18.]]),True)[0]),f=2.6),
 S('bite',9.8,11.75,Tr((9.8,(545,-78,470)),(11.8,(500,-84,452))),Tr((9.8,(-6,-80,96)),(10.7,(-4,-76,62)),(11.8,(-8,-79,64))),Tr((9.8,78),(11.8,82)),lambda t: ('p',ch.neck_xf(t)(np.array([[14,-68,24.]]),True)[0]),f=4.),
 S('slurp',11.72,14.15,Tr((11.7,(78,-118,742)),(13.4,(66,-108,700)),(14.2,(62,-104,690))),Tr((11.7,(2,-96,24)),(13.4,(2,-84,18)),(14.2,(1,-72,14))),Tr((11.7,62),(14.2,66)),lambda t: ('p',ch.neck_xf(t)(np.array([[8,-50,24.]]),True)[0]),f=3.2),
 S('chew',14.1,20.35,Tr((14.1,(-92,-40,985)),(20.4,(-58,-46,835))),Tr((14.1,(10,-58,0)),(20.4,(6,-44,0))),Tr((14.1,80),(20.4,90)),lambda t: ('p',ch.neck_xf(t)(np.array([[0,-8,20.]]),True)[0]),f=2.5),
 S('down',20.3,21.75,Tr((20.3,(-40,-70,1010)),(21.8,(-38,-74,1000))),Tr((20.3,(4,-86,0)),(21.8,(6,-92,0))),Tr((20.3,54),(21.8,54)),lambda t: ('p',ch.neck_xf(t)(np.array([[0,-8,20.]]),True)[0]),f=2.8),
 S('dot',21.7,23.4,None,None,None,None,f=4.),
 S('worth',23.35,28.0,Tr((23.3,(-40,-70,1010)),(28.,(-30,-78,965))),Tr((23.3,(4,-90,0)),(26.8,(2,-90,0)),(28.,(0,-96,0))),Tr((23.3,54),(28.,57)),lambda t: ('p',ch.neck_xf(t)(np.array([[0,-8,20.]]),True)[0]),f=2.8),
 S('window_out',28.0,33.0,Tr((28.,(230,60,4200)),(33.,(330,100,4620))),Tr((28.,(10,-135,0)),(33.,(20,-85,0))),Tr((28.,84),(33.,70)),Tr((28.,4180),(30.4,4300),(32.2,1880),(33.,1905)),f=1.3,ext=True)]
BY={s['name']:s for s in SHOTS}
TOTAL=sum(s['n'] for s in SHOTS)
def time_at(s,i): return s['T0']+i/24.
def cam_at(s,T):
    # gentle hand-held drift on everything but the macro
    c=np.array(s['cam'](T),float); g=np.array(s['tgt'](T),float); k=np.linalg.norm(c-g); a=(.0016 if s['name'] not in('twirl','lift') else .0009)*k; g=g+a*np.array([ch.wob(T,51,.33),ch.wob(T,52,.41),0]); c=c+a*.6*np.array([ch.wob(T,53,.21),ch.wob(T,54,.27),0]); f=s['foc']; r=f(T)
    if isinstance(r,tuple):
        d=(g-c)/np.linalg.norm(g-c); r=float((r[1]-c)@d) if r[0]=='p' else float((r[1]-c)@d)*(1-r[3])+float((r[2]-c)@d)*r[3]
    return c,g,float(s['lens'](T)),float(r)
if __name__=='__main__':
    t=0
    for s in SHOTS: print('%-10s %3d frames  %5.2f s  film %5.2f-%5.2f'%(s['name'],s['n'],s['n']/24,t/24,(t+s['n'])/24)); t+=s['n']
    print(TOTAL,'frames',TOTAL/24,'s')
