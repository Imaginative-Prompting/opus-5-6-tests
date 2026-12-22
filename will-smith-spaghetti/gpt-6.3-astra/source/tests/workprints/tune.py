s=open('portrait.py').read()
s=s.replace('a.open*.81','a.open*.76-a.grin*30').replace('a.teeth*12+min(1,a.open/46)*5+a.grin*4','a.teeth*8+min(1,a.open/46)*5+a.grin*1').replace('fac=clamp((x-66+ch*34)/67)*clamp((510-x)/165)','fac=clamp((x-64+ch*34)/65)*clamp((510-x)/165)').replace('yaw=(4+fac*(83-12*near))*(h*.8+.2)+ch*13','yaw=(5+fac*(86-12*near))*(h*.77+.23)+ch*16+max(0,1-abs(y-421)/75)*10*fac').replace('pitch=(h*.84+.16)*(fac*.95+.05)','pitch=(h*.84+.16)*(.4+clamp((470-x)/135)*.6)').replace('(-53+101*pitch+21*ch+10*clamp((y-30)/92))','(-36+61*pitch+11*ch+14*clamp((y-30)/92))').replace('j*.14','j*.04').replace('jaw*j','jaw*j-12*q*jaw').replace('return xx,yy','return xx,yy')
s=s.replace("if far:\n", """if far:
  P.warp=lambda x,y: (x+28-45*a.turn,y-20*a.nod-14*a.turn)
""").replace("  return\n p=f(linear(481","""  if a.turn>.67:
   e('b8bcdc',80,462,10,11);glint(77,462,9)
  P.warp=rig(a)
  return
 p=f(linear(481""").replace('if a.turn>.32:ear(a,True)','if a.turn>-.05:ear(a,True)')
s=s.replace("304 if near else 119","304 if near else 122").replace("ht=lid*(1-a.smile*.08)","ht=lid*(.89-a.smile*.18)").replace("x=-6+side*a.lookx*20;y=-3+16*a.looky","x=(-6 if near else 2)+side*a.lookx*21;y=-6+16*a.looky-4*a.grin").replace("16.7,18.5","17.2,18.9").replace("-.086+.065*q","-.045+.050*q").replace("(.07-.05*q)","(.034-.02*q)").replace("else .82+.17*q","else .79+.21*q")
s=s.replace("P.warp=lambda x,y:(ax+sx*x,ay+y+tilt*x)","P.warp=lambda x,y:(ax+sx*x*(1 if near or x<=40 else 1-(1-q)*.0056*(x-40)),ay+y+tilt*x)")
s=s.replace("34,bot+19","34,bot+19").replace(" # brow ridge",""" if a.grin>.01:
  f(rgba('4e1926',a.grin),-26,bot+21,'Q',10,bot+29,45,bot+15,'Q',12,bot+35,-26,bot+21)
  f(rgba('f89d58',a.grin),-42,bot+10,'Q',-7,bot+28,27,bot+17,'Q',-1,bot+29,-42,bot+10)
 # brow ridge""")
s=s.replace("f('62202a',135,422-h,'L',263,418-h,252,453-h,227,463,202,482,166,477,143,493,126,451)","f('62202a',135,422-h,'L',263,418-h,252,449-h,227,455-h,202,466-h,166,465-h,139,468-h,126,451)")
s=s.replace("93,455-4*g,'Q',112,442,142,421,'Q',115,454,98,484","95,465-5*g,'Q',125,437,146,419,'Q',120,449,101,475").replace(" if g+h>.02:",""" if g>.05:
  f(rgba('6d2432',g*.8),101,474,'Q',127,472,151,441,'L',123,490)
  f(rgba('fe854b',g*.9),81,444,'Q',125,428,135,406,'L',125,432,93,449)
  f(rgba('711e24',g),271,427,'Q',302,444,363,433,'Q',310,457,300,467)
 if g+h>.02:""")
s=s.replace("a.jaw*.42","a.jaw*.21").replace("h=-(13*g+2)+op*.29","h=-(12*g+2)+op*.29").replace('b=op\n','b=op\n').replace('if op>2:','if op>2:').replace('  e(rad(8','  if op>22:e(rad(8').replace('  f(\'d96267\'','  if op>22:f(\'d96267\'')
s=s.replace('edge=tooth*30','edge=tooth*28').replace('(-67,10,-11),(-57,11,-6),(-46,11,-3),(-35,14,-1),(-21,21,0),(.5,21,0),(22,15,-2),(37,13,-4),(50,12,-7),(62,11,-13)','(-59,10,-10),(-49,10,-6),(-39,10,-3),(-29,13,-2),(-16,19,0),(3.5,19,0),(23,13,-2),(36,11,-4),(47,9,-7),(56,9,-13)').replace("X-2,-15,X+.3,Y-6,'Q',X+.6,Y-.6,X+4,Y,'L',X+W-4,Y,'Q',X+W,Y,X+W,Y-6,'L',X+W+2,-14","X+2,-8,'Q',X-.7,3,X+.6,Y-6,'Q',X+.6,Y-.6,X+5,Y,'L',X+W-4,Y,'Q',X+W,Y,X+W,Y-6,'Q',X+W+1,2,X+W-2,-8").replace("*bottom[::-1] if False else ","*")
s=s.replace("'ffb967','ec8547','d8683800'","'fba35d','cb623c','b4493400'").replace("'d46336','bd5534','98402f','733044','472239'","'a8462e','a9442f','903932','6d2b3f','472239'").replace('ffbb6128','ffbb611a')
s=s.replace('lip(a);nose(a)','nose(a);lip(a)')
s=s.replace('256,','256,')
open('portrait.py','w').write(s)
