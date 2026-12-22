def sub(path,edits):
 s=open(path).read()
 for a,b in edits:
  assert a in s,a
  s=s.replace(a,b)
 open(path,'w').write(s)
sub('cucina.cpp',[
 ('extern "C" void forkful','''double ends[8]={};
extern "C" double threadEnd(int i){return ends[i];}
extern "C" void forkful'''),
 ('342,259,177,123','323,253,202,152'),
 ('double phase=i*1.92;', 'double phase=i*1.92;'),
 ('V mouth(mx-5-4*i,my+4+3*i,24);','V mouth(mx-2-4*i,my-6+i*1.2,24);'),
 ('double length=lengths[i]*(1.-ramp(5.97+i*.026,endtime[i],t))+stretch;', '''double life=sat((t-5.96)/(endtime[i]-5.96));
   double travel=life*.68+life*life*.32;
   if(i==0)travel=.26*ramp(5.98,6.74,t)+.36*ramp(6.56,7.49,t)+.38*pow(sat((t-7.32)/.64),1.84);
   double length=lengths[i]*(1.-travel)+stretch;'''),
 ('double floor=-95+13*i;', 'double floor=-100+13*i;'),
 ('double easeout=sat(mlen/123);','double easeout=sat(mlen/79);'),
 ('whip*q*q*q;', '''whip*q*q*q;
    if(i==0)dx+=128*pow(q,3.)*ramp(7.64,7.94,t);'''),
 ('mlen*q-abs(swing)*.115*q*q*dangling', 'mlen*q-abs(swing)*.105*q*q*dangling-(i==0?mlen*.89*q*q*ramp(7.74,7.937,t):0.)'),
 ('p.x+=13*lay*sin(pi*q);','''p.x+=13*lay*sin(pi*q);
    if(j==95){ends[i*2]=p.x;ends[i*2+1]=p.y;}'''),
 ('double sauce=sat(.04+.25*sin(phase+q*8)+.38*cos(.054*mlen*q+phase+t)-.15*q);','''double sauce=sat(.07+.28*sin(phase+q*8)+.41*cos(.054*mlen*q+phase+t)-.08*q+.7*(i==0)*ramp(.92,.99,q)+.75*attach*ramp(.11,0.,q));'''),
 ('if(i==0&&j==93&&t<5.1)','if(i==0&&j==94&&t<7.956)'),
 ('double dr=ramp(3.1,4.72,t)*(1-ramp(4.72,4.8,t));','double dr=.90*ramp(6.2,7.08,t);'),
 ('double width=ler(30.,7.1','double width=ler(30.,8.7'),
 ('double z=phase+tau*h*(2.26-j*.076);','double z=phase+tau*h*(2.26-j*.076);'),
 ('double radius=(j<2?22:31)+j%2*3;', 'double radius=(j<2?24:33)+j%2*3;'),
 ('5.07+.58*sauce','5.38+.58*sauce'),
 ('double along=start+57*h','double along=start+60*h'),
 ('1.1+2.1*ramp','1.1+2.68*ramp'),
 ('rad*.84*sin(z)','rad*.91*sin(z)'),
 ('5.5*(1-squash)','5.5*(1-squash)'),
 ('tube(curve,14,true);','tube(curve,14,true);'),
 ('tube(fil,8);tube(edge,10);','tube(fil,8);tube(edge,10);'),
 ('double d=98+479*f;','double d=98+479*f;'),
])
sub('acting.py',[
 ('(.68+.32*chew-.18','(.62+.50*chew-.18'),
 ('chewopen=chew*11.4-4*grind','chewopen=chew*22-5*grind'),
 ('(5.8,.72),(6.078,0)','(5.83,.82),(6.03,0)'),
 ('(5.94,70),(6.13,25),(6.3,22),(6.55,20),(6.74,17),(7.05,21),(7.32,13),(7.56,18),(7.79,11),(7.91,20)','(5.91,72),(6.081,21),(6.29,13),(6.52,11),(6.79,16),(7.05,12),(7.32,9),(7.56,17),(7.79,13),(7.93,21)'),
 ('(6.39,.66),(6.78,.87),(7.21,.74),(7.45,.9),(7.96,1.02)','(6.39,.79),(6.78,1.02),(7.21,.87),(7.45,1),(7.96,1.06)'),
 ('slide=7*grind','slide=9*grind'),
 ('a.jaw+=chewopen','''a.jaw+=chewopen
 a.munch=chew
 a.molar=grind
 a.width-=.18*chew+.062*eat
 a.lift-=chew*8+grind*1.7'''),
 ('a.squash=E(5.76,6.06)','a.squash=E(5.86,6.12)'),
 ('(6.33,-.06),(7.52,.41),(10.92,-.47),(13.5,-.08)','(6.28,-.115),(6.69,-1.36),(7.52,-1.12),(10.92,-1.65),(12.15,-1.24),(13.5,-.97)'),
 ('(2.28,-66)','(2.28,-66)'),
 ('(1.52,-84),(1.66,-80),(2.25,-100),(2.48,-116)','(1.52,-116),(1.66,-101),(2.25,-137),(2.48,-147)'),
 ('(5.91,72)','(5.906,69)'),
 ('(5.07,0)','(5.07,0)'),
 ('(2.87,-407)','(2.87,-412)'),
 ('(6.55,-521)','(6.55,-521)'),
 ('(2.39,928),(3,961)','(2.41,806),(3,887)'),
 ('(1.61,-62),(2.33,-88),(3.08,-173)','(1.61,-97),(2.33,-123),(3.08,-187)'),
])
sub('portrait.py',[
 ('spark=0,sauce=0','spark=0,munch=0,molar=0,sauce=0'),
 ('side*a.puff*clamp(1-abs(y-492)/115)*13','side*(a.puff+side*.24*a.molar)*clamp(1-abs(y-497)/116)*19'),
 ('-12*q*jaw','-12*q*jaw+clamp(1-abs(y-454)/86)*a.munch*9'),
 ('y-a.lift-a.jaw*.21','y-a.lift-(a.open*.76-a.grin*30)*.21'),
 ('a.width=1+.15*a.smile-.43*a.purse','a.width=1+.118*a.smile-.485*a.purse'),
 (" # beard\n",''' if h>.02:
  f(rad(348,473,96,rgba("f87c47",.48*h),rgba("ae422d",.18*h),"6f2a2d00"),282,418,422,400,437,490,375,579,325,560)
  f(rgba('ed854e',h*.49),334,459-6*a.molar,'Q',354,433,387,442,'Q',359,448,334,459-6*a.molar)
  f(rgba('451938',h*.76),335,560,'Q',407,551,424,492,'Q',416,558,347,573)
  f(rgba('e4663e',h*.72),78,430,'Q',111,422,130,459,'L',94,515,77,514)
 # beard
'''),
 ('if a.turn>-.05:ear(a,True)','if a.turn>-.12:ear(a,True)'),
 ("P.warp=lambda x,y: (x+28-45*a.turn,y-20*a.nod-14*a.turn)","P.warp=lambda x,y: (x+39-56*a.turn,y-20*a.nod-14*a.turn)"),
 ("  if a.turn>.67:", """  f('722132',55,398,'Q',58,338,84,362,'L',92,415,77,443,67,426)
  f('e26e37',54,376,'Q',65,387,63,419,'L',80,438,65,435,52,410)
  if a.turn>.46:"""),
 ('y=-6+16*a.looky-4*a.grin','y=-5+16*a.looky-3*a.grin'),
 (' x=(-6 if near else 2)',' x=(-6 if near else 1)'),
 ('cy=332 if near else 346','cy=332 if near else 346-4.4*q'),
 ('f(\'fffbe5\',-38,13',"""f(rgba('fffbe5',tooth),-38,13"""),
 ('P.warp=lambda i,j:(x+i*wide*(1+a.turn*.095),y+j-i*.055*(1-a.turn))','P.warp=lambda i,j:(x+i*wide*(1+a.turn*.076),y+j*(1-.12*a.munch)-i*(.055*(1-a.turn)+a.molar*.102))'),
 ('a.teeth*8+min','a.teeth*7+min'),
 ('g=a.smile;z=a.purse;op=a.gap','g=a.smile;z=a.purse;op=a.gap'),
 ('-48,h-17,-42,-24,-17,-22','-50,h-17,-42,-24,-17,-22'),
 ('-26,bot+21,','-26,bot+21,')
])
