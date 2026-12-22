// Small orthographic renderer for the moving cutlery and plated food.
// All curves, surfaces and shaders are evaluated here in the shot's coordinates.
#include <algorithm>
#include <cmath>
#include <vector>
#include <random>
#include <cstdint>
using namespace std;
constexpr double pi=M_PI,tau=pi*2;
double sat(double x){return max(0.,min(1.,x));}
double ramp(double a,double b,double v){double x=sat((v-a)/(b-a));return x*x*(3.-2*x);}
template<class T>T ler(T a,T b,double x){return a+(b-a)*x;}
struct V {
 double x,y,z;
 V(double X=0,double Y=0,double Z=0):x(X),y(Y),z(Z){}
 V operator+(V b)const{return {x+b.x,y+b.y,z+b.z};}
 V operator-(V b)const{return {x-b.x,y-b.y,z-b.z};}
 V operator*(double b)const{return {x*b,y*b,z*b};}
 V cross(V b)const{return {y*b.z-z*b.y,z*b.x-x*b.z,x*b.y-y*b.x};}
 double dot(V b)const{return x*b.x+y*b.y+z*b.z;}
 double len()const{return sqrt(dot(*this));}
 V unit()const{return *this*(1./max(len(),1e-12));}
};
V xyz(double r,double t,double h=0){return {r*cos(t),h,r*sin(t)};}
double sq(double a){return a*a;}
V rgb(int c){return {double((c>>16)&255),double((c>>8)&255),double(c&255)};}
mt19937 rg;
double rn(double a=0,double b=1){return ler(a,b,rg()/4294967296.);}
int W,H;
double sc,x0,oy0;
struct pixel{float z,nx,ny,nz,u;};
vector<pixel> zb;
void clear(int w,int h,double x,double y,double scale){
 W=w;H=h;sc=scale;x0=x;oy0=y;
 zb.assign(w*h,pixel{-10000,0,0,0,0});
}
struct Vertex{
 V p,n;double u;
 Vertex(V v={},V a={},double c=0):p((v-V(x0,oy0,0))*sc),n(a),u(c){}
};
void tri(Vertex a,Vertex b,Vertex c){
 V ab=b.p-a.p,ac=c.p-a.p;
 double d=ab.x*ac.y-ab.y*ac.x;
 if(abs(d)<1e-7)return;
 int l=max(0,(int)ceil(min({a.p.x,b.p.x,c.p.x}))),r=min(W-1,(int)max({a.p.x,b.p.x,c.p.x}));
 int t=max(0,(int)ceil(min({a.p.y,b.p.y,c.p.y}))),bot=min(H-1,(int)max({a.p.y,b.p.y,c.p.y}));
 V nb=b.n-a.n,nc=c.n-a.n;
 ab=ab*(1./d);ac=ac*(1./d);
 for(int y=t;y<=bot;y++){
  pixel *row=&zb[y*W];
  double u=(l-a.p.x)*ac.y-(y-a.p.y)*ac.x,v=(y-a.p.y)*ab.x-(l-a.p.x)*ab.y;
  for(int x=l;x<=r;x++,u+=ac.y,v-=ab.y){
   if(u<-.000001||v<-.000001||u+v>1.000001)continue;
   float z=a.p.z+d*(ab.z*u+ac.z*v);
   if(z<=row[x].z)continue;
   V n=a.n+nb*u+nc*v;
   row[x]={z,(float)n.x,(float)n.y,(float)n.z,float(a.u+u*(b.u-a.u)+v*(c.u-a.u))};
  }
 }
}
void quad(Vertex a,Vertex b,Vertex c,Vertex d){
 tri(a,b,c);tri(c,d,a);
}
template<class F>void param(int n,int m,F fn){
 vector<Vertex> A(m+1),B(m+1);
 for(int i=0;i<=n;i++){
  for(int j=0;j<=m;j++){
   B[j]=fn(i*1./n,j*1./m);
   if(i&&j)quad(A[j-1],A[j],B[j],B[j-1]);
  }
  swap(A,B);
 }
}
void ball(V c,V r,double u,int n=12,double ag=0){
 if(c.x+r.x<x0||c.y+r.y<oy0||c.x-r.x>x0+W/sc||c.y-r.y>oy0+H/sc)return;
 auto rot=[&](V v){return V(v.x*cos(ag)-v.y*sin(ag),v.x*sin(ag)+v.y*cos(ag),v.z);};
 param(n/2,n,[&](double f,double t){
  V k=xyz(sin(pi*f),tau*t,-cos(pi*f));
  return Vertex(c+rot({r.x*k.x,r.y*k.y,r.z*k.z}),rot(V(k.x/r.x,k.y/r.y,k.z/r.z).unit()),u);
 });
}
struct Node{V p;double r,m;};
void tube(const vector<Node>& v,int seg=14,bool caps=false){
 if(v.size()<2)return;
 V up={0,0,1},tan,side;
 vector<Vertex>A(seg+1),B(seg+1);
 for(int i=0;i<int(v.size());i++){
  auto p=v[i];
  tan=(v[min(int(v.size())-1,i+1)].p-v[max(0,i-1)].p).unit();
  if(abs(tan.dot(up))>.999)up=V(.8,.6,0);
  side=tan.cross(up).unit();up=side.cross(tan);
  bool skip=(p.p.x+p.r+6<x0||p.p.x-p.r-6>x0+W/sc||p.p.y+p.r+6<oy0||p.p.y-p.r-6>oy0+H/sc);
  for(int j=0;j<=seg;j++){
   double t=tau*j/seg;
   V k=side*sin(t)+up*cos(t);
   B[j]=Vertex(p.p+k*p.r,k,p.m);
   if(!skip&&i&&j)quad(A[j-1],A[j],B[j],B[j-1]);
  }
  swap(A,B);
 }
 if(caps)for(auto p:{v.front(),v.back()})ball(p.p,{p.r,p.r,p.r},p.m);
}
// materials 0-1 pasta with sugo; 2 tomato; 3 basil; 4 cheese; 5 silver; 6 gilt
V shade(V n,double m,double occ,double edge,double x,double y,double z){
 n=n.unit();
 double k=n.dot({-.53,-.72,.44});
 double a=sat(k*.58+.55);
 double spec=n.dot({-.39,-.48,.786});
 double fill=n.dot({.81,-.41,.42});
 double rim=ramp(.5,.94,fill);
 double gleam=ramp(.85,.95,spec)*.38+.82*ramp(.958,.985,spec);
 V c,shad;
 if(m<1.5){
  double sauce=sat(m);
  V base=ler(rgb(0xffbb35),rgb(0xe53a0d),sauce);
  V sun=ler(rgb(0xffe678),rgb(0xff8530),sauce);
  shad=ler(rgb(0x982518),rgb(0x630e19),sauce);
  c=ler(shad,base,ramp(.06,.66,a)*.9+.1*ramp(.46,.51,a));
  c=ler(c,sun,.19*a+.6*ramp(.64,.79,a));
  c=c+V(54,55,37)*rim;
  gleam*=.66+.28*sauce;
 }else if(m<2.9){
  shad=rgb(0x640d19);
  c=ler(shad,rgb(0xd6250b),ramp(.08,.6,a));c=ler(c,rgb(0xfe5012),.89*ramp(.62,.83,a));
  gleam*=.76;
 }else if(m<3.8){
  shad=rgb(0x0c2521);
  c=ler(shad,rgb(0x49811c),ramp(.07,.68,a));c=ler(c,rgb(0xb8d332),.69*ramp(.64,.75,a));
  gleam*=.32;
 }else if(m<4.5){
  shad=rgb(0xd35b1a);
  c=ler(shad,rgb(0xffefbb),ramp(.1,.73,a));
 }else{
  double f=-n.y*.76-n.x*.35+n.z*.15*sin(.054*x+y*.06);
  c=ler(rgb(0x242135),rgb(0x958497),ramp(-.75,.23,f));
  c=ler(c,rgb(0xf5e0b8),ramp(.19,.245,f));
  c=ler(c,rgb(0x913f36),ramp(-.75,-.91,f));
  c=ler(c,rgb(0xbde8fd),.96*ramp(.24,.9,fill));
  c=ler(c,rgb(0x535473),ramp(.69,.73,f));
  c=ler(c,rgb(0xffeed1),ramp(.76,.92,f));
  gleam+=.72*ramp(.036,.002,abs(f-.3))+.81*rim*rim;
  shad=rgb(0x1c1429);
  if(m>5.5)c={c.x*1.3+15,c.y*.81+4,c.z*.37};
 }
 c=ler(c,shad,sat(occ*.92));
 c=ler(c,rgb(0x300e22),.29*occ+.22*edge);
 c=ler(c,rgb(0xfffdce),sat(gleam*(1.-.94*occ)));
 return c;
}
void finish(uint8_t* data,int ao=1){
 int off[32],cnt=0;
 for(double r:{1.,3.1,7.,13.})for(int j=0;j<8;j++){
  double al=(j+.16*r)*tau/8;
  off[cnt++]=round(cos(al)*sc*r)+round(sin(al)*sc*r)*W;
 }
 int N=W*H;
 for(int i=0;i<N;i++){
  pixel p=zb[i];
  if(p.z<-9000)continue;
  double occ=0,edge=0;
  for(int k=0;k<(ao?32:8);k++){
   int j=i+off[k];if(j<0||j>=N)continue;
   double diff=(zb[j].z-p.z)/sc;
   if(k<8&&abs(diff)>2)edge+=.33;
   occ+=(diff>(k/8+1)*1.6);
  }
  occ=sat(occ*(ao?.051:.14));
  double shadecast=0;
  for(int j=1;j<=7;j++){
   int f=i-int(3.2*sc*j)*W-int(2.6*sc*j);if(f<0)break;
   if((zb[f].z-p.z)>3.2*sc*j){shadecast=.24;break;}
  }
  V c=shade({p.nx,p.ny,p.nz},p.u,sat(occ+shadecast),sat(edge),double(i%W)/sc+x0,double(i/W)/sc+oy0,p.z/sc);
  data[i*4+2]=min(255.,c.x);data[i*4+1]=min(255.,c.y);data[i*4]=min(255.,c.z);data[i*4+3]=255;
 }
}
V plate(V p){return {p.x,p.y*.972+p.z*.235,p.z*.972-p.y*.235};}
void basil(V c,V guide,double length,double wid){
 V d=guide.unit();V w=d.cross({.13,-.56,.91}).unit();V n=w.cross(d).unit();
 auto leaf=[&](double t,double v){
  double s=sin(pi*t),a=wid*pow(max(0.,s),.8)*v;
  return c+d*(t*length)+w*(a+sin(4*t)*wid*.17)+n*(length*(.21*s-.046*sin(6*t))-a*v*.52+v*sin(t*18)*2.1);
 };
 param(36,12,[&](double t,double f){
  double v=f*2-1;
  return Vertex(leaf(t,v),(n+w*(v*.97)-d*(.7*cos(pi*t)-.25*cos(6*t)+v*.12*sin(t*23))).unit(),3);
 });
 for(int i=-3;i<=3;i++){
  vector<Node> vein;
  for(int j=0;j<=9;j++){
   double f=j/9.,t=i?(.03+.17*abs(i)+f*.22):f,v=i==0?0:(i>0?1:-1)*f*.88;
   vein.push_back({leaf(t,v)+n*.4,(1-.75*f)*(i?.62:1.2),3.25});
  }
  tube(vein,6);
 }
}
extern "C" void banquet(uint8_t* dest,int w,int h,double x,double y,double scale){
 clear(w,h,x,y,scale);rg.seed(19);
 for(int i=0;i<115;i++){
  // Nest the noodles in alternating loops, raised above the plate at the centre
  double ht=i/115.,phi=rn(-pi,pi),ang=rn(0,tau),ax=rn(74,157)*(1-.45*ht),az=rn(36,112)*(1-.4*ht);
  double rr=(318-215*ht-ax)*sqrt(rn())*1.2;
  V start=xyz(rr,phi,25-ht*150);
  double len=rn(1,2.2);
  vector<Node> path;
  for(int k=0;k<=236;k++){
   double u=k/236.,t=ang+u*tau*len;
   V p=start+V((ax+21*sin(t*2.1+ang))*cos(t),16*sin(t*2-phi)+rn(0,.32)+7*cos(5*t+phi),az*sin(t)+15*cos(4*t+ang));
   double r=hypot(p.x,p.z);
   p.y+=max(0.,r+ht*190-285)*.58;
   double sauce=.23+.25*sin(t*2+phi)+.16*sin(t*6+ang)+.64*ramp(250,104,r)+.14*cos(i*15.);
   path.push_back({plate(p),5+.3*sin(5*t)+ramp(.6,.92,sauce)*.7,sat(sauce)});
  }
  tube(path,12,true);
 }
 // Long loose ribbons around the outside of the mound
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
 // Pick points on the top surface to scatter bits of braised tomato and cheese
 for(int i=0;i<1810;i++){
  int X=rn(.045,.95)*W,Y=rn(.075,.95)*H;
  auto p=zb[Y*W+X];if(p.z<-9000||p.ny>.15)continue;
  V pos={X/sc+x0,Y/sc+oy0,p.z/sc};
  if(i<560){
   if(rn()<ramp(30,350,hypot(pos.x,pos.y))*.8)continue;
   double r=rn(2.,10.);
   for(int k=0;k<10;k++){
    double s=k?rn(.45,.92)*r:r;
    ball(pos+V(rn(-1.2,1.2)*r,rn(-.78,.78)*r,rn(-.23,.26)*r),{s*1.28,s*.81,s*.74},2,9,rn(-1.4,1.4));
   }
  }else{
   double r=rn(.78,2.85);
   ball(pos+V(0,-1,0),{r*rn(1.1,3.1),r,r},rn()<.3?3:4,8,rn(-pi,pi));
  }
 }
 V v(70,-115,255);
 basil(v,{-1,-.39,.25},89,26);basil(v,{.33,-1,-.07},63,22);basil(v,{.98,-.3,.15},83,27);
 basil({-136,3,333},{-.82,-.2,.45},61,19);basil({-133,1,350},{.84,-.43,0},46,12);
 finish(dest);
}
double ends[8]={};
extern "C" double threadEnd(int i){return ends[i];}
extern "C" void forkful(uint8_t *dest,int w,int h,double x,double y,double scale,double fx,double fy,double th,double depth,double roll,double wind,double mode,double t,double mx,double my,double attach,double stretch,double squash,double lift){
 clear(w,h,x,y,scale);rg.seed(402);
 V o(fx,fy,0);
 double foresh=sqrt(1.-depth*depth);
 V a(-cos(th)*foresh,-sin(th)*foresh,depth);
 V b=V(sin(th),-cos(th),0);
 V c=a.cross(b);
 V u=b*cos(roll)+c*sin(roll),v=a.cross(u);
 auto point=[&](double f,double g=0,double k=0){
  return o+a*f+u*g+v*(k+(.5-.5*cos(clamp((f/150),0.,1.)*tau))*-8);
 };
 if(mode<.5){
  for(int j=-3;j<=3;j+=2){
   double i=j/3.;
   vector<Node> curve;
   for(int k=0;k<=36;k++){
    double l=3*i*i+102.*k/36.;
    curve.push_back({point(l,i*(24-2.3*cos(l*.041))),1.1+2.68*ramp(0,52,l)+1.6*ramp(78,102,l),5});
   }
   tube(curve,14,true);
  }
  auto handle=[&](double d){
   double width=ler(30.,8.7,ramp(106.,175.,d))+10*ramp(292.,552.,d)+4*ramp(497.,538.,d);
   return width*sqrt(max(.002,1.-sq(ramp(538.,577.,d))));
  };
  param(165,36,[&](double f,double t){
   double d=98+300*f;
   double width=handle(d);
   double r=(4.45+1.6*ramp(135,185,d))*min(1.,width/14);
   double an=t*tau;
   V normal=(u*(cos(an)/width)+v*(sin(an)/r)).unit();
   return Vertex(point(d,width*cos(an),r*sin(an)),normal,5);
  });
  for(double side:{-1,1}){
   vector<Node> fil,edge;
   for(double d=100;d<=397;d+=2){
    edge.push_back({point(d,side*(handle(d)-1)),1.72,5});
    if(d>232&&d<554)fil.push_back({point(d,side*handle(d)*.71,4.3),1.26,6});
   }
   tube(fil,8);tube(edge,10);
  }
  for(int i=0;i<3;i++)ball(point(183+i*7),{8.15,8.45,7.65},6);
 }
 auto wrapped=[&](int j){ return sat((wind-.037*j)/(1.-.037*j)); };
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
   if(W<.004)continue;
   int steps=ceil(200*W);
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
   tube(strand,16,true);
  }
 }
 if(mode>1.5&&wind>.02){
  // Hanging portions. The last strand pulls out of the nest then swings free.
  for(int i=0;i<4;i++){
   double endtime[]={7.96,7.54,6.87,6.33};
   double lengths[]={323,253,202,152};
   if(t>endtime[i])continue;
   double phase=i*1.92;
   double W=wrapped(i);
   if(W<.006)continue;
   V orig=coil(i,W).p;
   V mouth(mx-2-4*i,my-6+i*1.2,24);
   orig=ler(orig,mouth,attach);
   double life=sat((t-5.96)/(endtime[i]-5.96));
   double travel=life*.68+life*life*.32;
   if(i==0)travel=.26*ramp(5.98,6.74,t)+.36*ramp(6.56,7.49,t)+.38*pow(sat((t-7.32)/.64),1.84);
   double length=lengths[i]*(1.-travel)+stretch;
   if(length<=.8)continue;
   double floor=-51+8*i;
   double available=max(4.,floor-orig.y);
   double dangling=ramp(length-17,length+19,available);
   double swing=(26*sin((t-3.24)*7+phase*.2)*exp(-max(0.,t-3.24)*1.9)+14*sin(t*5+phase*.41))*lift;
   swing+=(-56*sin((t-5.1)*4.8))*ramp(4.86,5.83,t)*(1-ramp(5.95,7.2,t));
   double whip=(i==0?49:23)*ramp(6.31,7.6,t)*sin(t*12-1);
   vector<Node> path;
   double mlen=min(available,length);
   double spool=ramp(0,.65,lift);
   for(int j=0;j<=95;j++){
    double q=j/95.;
    double curl=sin(q*7+phase+t*3.6);
    double wx=sin(phase*4+t*6.4+q*8.);
    double easeout=sat(mlen/79);
    double dx=(i%2?1:-1)*(10+3*i)*sin(q*2.15)+7*sin(q*5+i+t*3.5)*sin(q*pi)+11*curl*q+swing*q*q+whip*q*q*q;
    if(i==0)dx+=128*pow(q,3.)*ramp(7.64,7.94,t);
    dx-=attach*(32+5*i)*(1-exp(-q*9));
    double tail=pow(q,2.8)*(1.-dangling);
    double lay=(1.-spool)*cos(phase+roll*.47);
    V p=orig+V(easeout*dx+tail*(63*lay+(i%2?-23:25)-swing),mlen*q-abs(swing)*.105*q*q*dangling-(i==0?mlen*.89*q*q*ramp(7.74,7.937,t):0.),q*25+wx*4.*q);
    p.x+=13*lay*sin(pi*q);
    p.x+=((i%2==0?-41:43)+21*sin(phase+t*6))*(1-dangling)*ramp(.63,1.,q);
    p.y+=tail*10.*sin(8*q+phase+t*5.);
    p.y-=tail*4.;
    if(j==95){ends[i*2]=p.x;ends[i*2+1]=p.y;}
    p.y+=5*sin(phase+q*7)*q*(1.-dangling);
    double sauce=sat(.07+.28*sin(phase+q*8)+.41*cos(.054*mlen*q+phase+t)-.08*q+.7*(i==0)*ramp(.92,.99,q)+.75*attach*ramp(.11,0.,q));
    double fall=ramp(.73,1.,q)*(1.-dangling);
    path.push_back({p,(4.85+.64*sauce)*(.99-.09*q)*(1-fall*.92),sat(sauce+.87*fall)});
    if(i==0&&j==94&&t<7.956){
     double dr=.90*ramp(6.2,7.08,t);
     if(dr>.01)ball(p+V(0,3.2,3),{dr*7,dr*10,dr*6},2);
    }
   }
   tube(path,14,true);
  }
 }
 finish(dest);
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
}
