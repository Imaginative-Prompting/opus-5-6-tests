s=open('tests/v2/cucina.cpp').read()
start=s.index(" if(mode>.5&&mode<1.5")
end=s.index("   if(W<",start)
s=s[:start]+''' auto wrapped=[&](int j){ return sat((wind-.037*j)/(1.-.037*j)); };
 auto coil=[&](int j,double h){
   double phi[]={2.21,3.14,4.3,1.57,5.6};
   double W=wrapped(j);
   double turns=2.25-.056*j;
   double z=phi[j]-1.71+tau*(turns*(1.-h));
   double radius=(j<2?25:34)+j%2*3;
   double along=10+j*8+56*(W-h)+4.8*sin(z*1.63+j)+3*sin(3*z);
   double rad=radius+2.52*sin(z*3+j);
   V pos=point(along,rad*cos(z),rad*.91*sin(z));
   pos.y=ler(pos.y,my,(1.-.27*ramp(25,96,along))*squash);
   double sauce=sat(.3+.41*sin(z*1.3+1.91*j)+.28*cos(2*z));
   return Node{pos,5.38+.58*sauce,sauce};
 };
 if((mode==1||mode==3)&&wind>0&&squash<.998){
  for(int j=0;j<5;j++){
   vector<Node> strand;
   double W=wrapped(j);
'''+s[end:]
start=s.index("   double radius=(j<2?24")
end=s.index("   tube(strand,16,true);",start)
s=s[:start]+'''   int steps=ceil(200*W);
   for(int k=0;k<=steps;k++){
    double h=min(W,k/200.);
    auto q=coil(j,h);
    strand.push_back(q);
    V sunflower=(q.p-o-a*(q.p-o).dot(a)).unit();
    V pc=q.p+sunflower*4.7;
    if(k%7==2&&q.m>.59){
     ball(pc,{5.62,5.5*(1-squash),6},2,10);
     ball(pc+V(3,1,1),{5.1,4.3*(1-squash),4.5},2,10);
    }
    if(k%31==7)ball(pc,{2.9,1.66,2.2},k%2?3:4,8);
   }
'''+s[end:]
start=s.index("   double waiting=");end=s.index('   V mouth(',start)
s=s[:start]+'''   double W=wrapped(i);
   if(W<.006)continue;
   V orig=coil(i,W).p;
'''+s[end:]
s=s.replace("double floor=-69+9*i;","double floor=-51+8*i;").replace("8+q*25+wx*5.", "q*25+wx*4.*q")
s=s.replace('finish(dest);\n}', '''finish(dest);
}''',1)
idx=s.rfind(" finish(dest);")
s=s[:idx]+''' finish(dest);
 if(mode>0&&t>5.57){
  // The cast shadow under the lip darkens the disappearing end
  double entry=ramp(5.57,5.97,t);
  for(int i=0;i<w*h;i++){
   if(!dest[4*i+3])continue;
   double dist=hypot(x+(i%w)/scale-mx,y+(i/w)/scale-my+6);
   double q=ramp(2,16,dist);
   if(mode==1)q=min(q,ramp(51,-31,x+(i%w)/scale-mx));
   double k=1.-.94*(1.-q)*entry;
   dest[4*i+2]*=k;dest[4*i+1]*=k*k;dest[4*i]*=.29+.71*k;
  }
 }
}'''+s[idx+len(" finish(dest);\n}"):]
open('cucina.cpp','w').write(s)
p='pasta.py';s=open(p).read().replace("if 0<a.wind and t<6.12:part(1,fx-172,fy-164,268,294)","if a.wind>0 and t<5.48:part(3,fx-244,fy-181,474,615)\n if 0<a.wind and 5.48<=t<6.12:part(1,fx-172,fy-164,268,294)").replace("if a.wind>.02 and t<=7.96:","if a.wind>.02 and 5.48<=t<=7.96:").replace("if a.t<1.5:","if a.t<1.0:")
open(p,'w').write(s)
