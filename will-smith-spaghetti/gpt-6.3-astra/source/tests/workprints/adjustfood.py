s=open("cucina.cpp").read().replace('// Pick points','''// Long loose ribbons around the outside of the mound
 for(int i=0;i<23;i++){
  double phase=rn(0,tau),h=(i+.5)/23.;
  vector<Node> p;
  double skip=rn(-.7,.82);
  for(int j=0;j<=218;j++){
   double t=ler(-.98,4.6,j/218.)+skip;
   double r=290-204*h+22*sin(3*t+phase)+9*cos(6*t-2*phase);
   double y=3-145*h+27*sin(2*t-phase)+7*sin(5*t+phase);
   p.push_back({plate(xyz(r,t,y)),5.2+.36*cos(11*t),sat(.12+.35*h+.26*cos(6*t+phase)+.24*sin(3*t-phase))});
  }
  tube(p,14,true);
 }
 // Pick points''').replace("i<2700","i<1810").replace("i<1500","i<560").replace("rn(1.5,8.5)","rn(2.,10.)").replace("k<5;k++","k<10;k++").replace("rn(.32,.85)","rn(.45,.92)").replace("rn(-1,1)*r,rn(-.48,.48)*r,rn(-.2,.2)*r","rn(-1.2,1.2)*r,rn(-.78,.78)*r,rn(-.23,.26)*r").replace("s*1.72,s*.85,s*.81},2,10,rn(-.55,.55)","s*1.28,s*.81,s*.74},2,9,rn(-1.4,1.4)").replace("0xff7118","0xfe5012").replace("gleam*=.92;","gleam*=.76;").replace("occ*(ao?.061","occ*(ao?.051")
open('cucina.cpp','w').write(s)
