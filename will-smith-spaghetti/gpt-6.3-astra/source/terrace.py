from paint import *
import paint as P
def lamp(x,y,r,col='ffae52',b=.42):
 e(rad(x,y,r*5,rgba(col,b),'ff631500'),x,y,r*5,mode=sk.BlendMode.kPlus)
 e(col,x,y,r)
 e('fff0bf',x,y,r*.67)
def campanile(X,Y,sc):
 go(X,Y,sc)
 c='1b2046';D='101731';L='8a5460'
 f(c,-54,600,-54,0,54,0,54,600)
 rect(D,14,17,54,600)
 for j in range(6):
  x=-46+j*16
  c1=L if j<4 else '423359'
  rect(c1,x,8,x+2,312)
  f('e08247' if j in [0,1,3] else '4f3554',x+4,69,x+4,24,'Q',x+9,11,x+14,24,'L',x+14,69)
 rect(D,-61,0,61,8)
 rect(L,-58,0,3,4)
 rect(D,-58,75,58,91)
 rect(L,-60,75,13,79)
 e('f7a155',-12,139,27)
 e(c,-12,139,23)
 e('ffbb5b',-12,139,19)
 l(D,5,-12,125,-12,139,-22,142)
 f(D,-66,0,-24,-34,0,-140,24,-34,66,0)
 f('45305a',-65,-2,-25,-37,0,-140,-2,-33,14,-4)
 l(D,4,0,-173,0,-112)
 e('fda05b',0,-159,6)
 back()
def dome(x,y,k):
 go(x,y,k)
 rect('171d3c',-123,-20,123,234)
 e('212042',0,-17,116,131)
 f('3f3157',-116,-13,'Q',-98,-130,-9,-150,'Q',-70,-125,-73,-10)
 f('131935',2,-151,'Q',118,-119,116,-20,'L',115,-7,60,-9,'Q',73,-108,2,-151)
 for i in range(-3,4):
  l('62405d',3,i*6,-146,'Q',i*34,-110,i*36,-10)
  lamp(i*32,18,5,'db7748')
 rect('101533',-134,-14,134,-5)
 rect('101530',-18,-189,18,-136)
 rect('ffa454',-13,-184,-6,-164)
 f('131630',-27,-191,0,-224,27,-191)
 l('161837',4,0,-253,0,-208,'M',-12,-237,12,-237)
 back()
@lru_cache(None)
def skyline():
 old=P.cv
 sf=sk.Surface(2600,1450)
 P.cv=sf.getCanvas()
 P.cv.translate(1300,1210)
 R=Random(680)
 rect(linear(0,-1160,0,-243,'111534','142e5a','42548a','c55b74','ff9b62'),-1300,-1210,1400,300)
 for _ in range(160):
  x=R.uniform(-1220,1130);y=R.uniform(-1160,-570)
  e('ffefb37b',x,y,R.uniform(.6,1.9))
 # A crescent in the blue hour
 e(rad(-492,-740,172,'ffeac35b','b3d7ff1b','83dbff00'),-492,-740,172)
 f('fff1bc',-477,-799,'C',-558,-791,-565,-655,-458,-674,'Q',-426,-683,-417,-714,'C',-477,-662,-542,-755,-477,-799)
 for i in range(39):
  x=R.uniform(-1200,1200);y=R.uniform(-748,-372)
  e('f5ccdc0b',x,y,R.uniform(96,376),R.uniform(1,12))
 for j in range(3):
  x=-1300
  while x<1310:
   w=R.randint(38,121)
   y=R.randint(-526,-302)+j*70
   c=['554071','392857','242045'][j]
   f(c,x,y,x+w*.5,y-R.uniform(1,41),x+w,y,x+w,170,x,170)
   rect(['443668','302a51','1a1c3f'][j],x+3*w/5,y,x+w,180)
   for n in range(3):
    for k in range(1,int(w/17)):
     if R.random()<.56:continue
     rect(R.choice(['ffad63','ff9066','fc5f4c','8f546e']),x+k*17,y+11+n*27,x+k*17+7,y+24+n*27)
   if R.random()<.42:rect(c,x+5,y-34,x+16,y-5)
   x+=w-2
 campanile(-847,-636,.93)
 dome(-622,-393,.77)
 dome(689,-476,1)
 campanile(902,-605,.68)
 for _ in range(110):
  x=R.uniform(-1230,1200);y=R.uniform(-346,-165)
  lamp(x,y,R.uniform(2,7),R.choice(['fa7440','ffb858','fe8358','fb9975']))
 # rooftop parapet
 rect('101827',-1300,-186,1300,200)
 rect('955061',-1300,-183,1300,-177)
 rect('28213b',-1300,-175,1300,-162)
 P.cv=old
 return sf.makeImageSnapshot()
def foliage(x,y,r,sc):
 go(x,y,sc,sc,r)
 R=Random(47)
 for n in range(28):
  t=R.uniform(-85,53);b=R.uniform(.55,1.4)
  go(R.gauss(0,50),R.gauss(0,18),b,b,t)
  f(linear(0,0,0,-242,'0a1227','0a2334','16515c'),0,0,-12,-85,'Q',-68,-141,1,-267,'Q',36,-117,13,-95,'L',34,-130,8,-71)
  f('07152a9f',0,0,0,-218,-19,-106)
  back()
 back()
def backdrop(a):
 x,y,L=a.cam
 if a.shot==0:
  img(skyline(),-1050,-921,.8,flt=sk.ImageFilters.Blur(12,12))
  rect('131429b3',-1700,-1500,1400,0)
  for i in range(21):
   X=551*sin(11*i+5);Y=-455+127*cos(i*9)
   e('ff9c673c',X,Y,19+6*cos(i))
  return
 go(x*.55,(y+472)*.55)
 img(skyline(),-1300,-1210,1,flt=sk.ImageFilters.Blur(3,3))
 foliage(-997,-182,24,1.04);foliage(920,-85,-18,1.27)
 # Small changes of light down in the piazza
 for i in range(26):
  X=997*sin(29*i+.39);Y=-201-177*(.5+.5*sin(i*7))
  d=.5+.5*cos(a.t*1.4+X*.03)
  e(rad(X,Y,18,rgba('ffd184',.32*d),'ff985400'),X,Y,18,mode=sk.BlendMode.kPlus)
 # cables and bulbs
 for j in range(2):
  go(0,-69 if j else 0,1 if j==0 else -1,1)
  l('10172b',6,-1200,-926,'Q',-542,-616,365,-1261)
  for k in range(10):
   t=.055+.089*k;X=-1200+1316*t+249*t*t;Y=-926+620*t-955*t*t
   rect('261d31',X-8,Y-5,X+8,Y+23)
   lamp(X,Y+31,14,'ffd078',.51+.052*cos(a.t*2.+X))
   e(rad(X,Y+31,97,'ffb84a24','ffb65700'),X,Y+31,97,mode=sk.BlendMode.kPlus)
  back()
 back()
def candle(a):
 t=a.t
 go(-536,-14,.98)
 e('3f1d3390',0,96,115,21,blur=6)
 e('2a2033',0,83,91,21)
 e('ffa051',0,76,87,17)
 f(linear(-55,0,73,0,'7f3236','eb8537','ffb04b','8c2f30'),-74,-61,74,-61,68,70,'Q',5,102,-68,70)
 e('ffeba0',0,-61,74,14)
 l('ffe293',3,-74,-58,-67,65)
 rect('31212a',-3,-99,3,-54)
 k=sin(t*8)*3.5+cos(t*19)*1.3
 e(rad(k,-133,236,'ffed94de','ff742343','fc582100'),k,-133,234,mode=sk.BlendMode.kPlus)
 f('fffed4',k*4,-196+k,'C',-58,-48,57,-52,7,-155,'Q',1,-171,k*4,-196+k)
 back()
def wine():
 go(679,0)
 e('21122680',23,69,172,28,blur=8)
 e('ff9c7866',0,48,114,18)
 e('ffe9b386',0,46,115,18,w=4)
 f('fbc8918e',-34,-165,-3,-171,19,-174,7,-91,10,23,51,49,-58,49,-9,25,-8,-98)
 l('fffed6',3,-9,-155,-9,15,-24,31)
 f('ee97aa47',-128,-459,'C',-145,-321,-192,-182,0,-153,'C',191,-195,151,-317,128,-459,'Q',-18,-432,-128,-459)
 e('fffdd6ae',0,-459,128,19,w=3.1)
 p=f(linear(-130,-260,130,-336,'c22129','5c0f2b','290d28','750f2e'),-135,-304,'C',-135,-120,146,-119,135,-304)
 e('a52133',0,-304,135,16)
 e('5d1128',0,-301,128,13)
 f('ffc07992',-119,-442,-98,-429,-121,-296,-136,-304)
 f('fffde9ab',103,-436,122,-442,140,-318,127,-271)
 l('fff0b4',3,-125,-455,-142,-332)
 l('ff8149',5,-113,-246,'Q',-76,-176,4,-176)
 glint(-116,-414,15)
 back()
def table(a):
 rect(linear(0,-20,0,197,'922837','c43832','832435'),-2300,-20,2300,780)
 for i in range(-13,14):
  x=i*150
  f('ffddac55',x,-20,x+75,-20,(x+75)*1.54,430,x*1.54,430)
 for y in [1,65,137,222,325]:
  rect('ffe7b050',-2300,y,2300,y+31+y*.06)
 rect(rad(-265,54,1162,'ff873144','42133382'),-1400,-20,1400,470)
 wine()
 candle(a)
def air(a):
 # Motions close to lens. Fine, drifting backlit dust
 t=a.t
 R=Random(22)
 for i in range(48):
  c=R.uniform(0,6)
  x=R.uniform(-1020,1020)+22*cos(t*.84+c)+13*t
  y=R.uniform(-973,120)-22*t+31*sin(.8*t+i)
  k=R.uniform(1.,2.85)
  m=R.uniform(.09,.39)*(.5+.5*cos(t*1.8+c))
  if a.shot==2: m*=.44
  e(rgba('ffe6a2',m),x,y,k,blur=.81,mode=sk.BlendMode.kPlus)
 # Warm bounce of the candle, mirrored in the glass
 e(rad(-563,-152,340,'ffac573c','ff833c16','ff8c4800'),-563,-152,340,mode=sk.BlendMode.kPlus)
 e(rad(610,-293,266,'ff9c5212','ff894500'),610,-293,266,mode=sk.BlendMode.kPlus)
