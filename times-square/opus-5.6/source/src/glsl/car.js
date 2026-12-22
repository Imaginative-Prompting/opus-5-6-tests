import { VIN } from './common.js';
// Vehicles. The body reads its drawn elevations (uCar: colour, and a code for paint / trim / glass / lamp); wheels roll and steer in the vertex stage.
// per instance: iPos x y z yaw | iRot steer pitch roll lights | iCol paint rgb, wheel angle. light bits: 5 brake 6 left 7 right 8 night 9 roof sign 10/11 flashers
export const carVS = `
#include <frame>
#include <mirror>
${VIN}
layout(location=6) in vec4 iPos;layout(location=7) in vec4 iRot;layout(location=8) in vec4 iCol;
#include <probes>
out vec3 vP;out vec3 vN;out vec2 vUV;flat out ivec3 vK;out vec4 vC;out float vMe;out vec3 vE;flat out int vBits;out vec3 vL;flat out vec3 vPaint;
void main(){vec3 P=aPos,N=normalize(aNrm.xyz);int kind=int(aMat.y);vUV=aUV;
 if(kind==8||kind==9){float r=aUV.y,tx=float(aMat.w)*.01*sign(aPos.x);vec3 q=P-vec3(0.,r,aUV.x);vUV=q.zy/(r*.67);float c=cos(iCol.w),s=sin(iCol.w);q=vec3(q.x,c*q.y-s*q.z,s*q.y+c*q.z);N=vec3(N.x,c*N.y-s*N.z,s*N.y+c*N.z);
  if(aMat.z==1u){c=cos(iRot.x);s=sin(iRot.x);float hx=q.x-tx;q=vec3(c*hx+s*q.z+tx,q.y,-s*hx+c*q.z);N=vec3(c*N.x+s*N.z,N.y,-s*N.x+c*N.z);}P=q+vec3(0.,r,aUV.x);}
 else P.y+=iRot.y*P.z+iRot.z*P.x;
 vL=P;float c=cos(iPos.w),s=sin(iPos.w);P=vec3(c*P.x+s*P.z,P.y,-s*P.x+c*P.z)+iPos.xyz;N=normalize(vec3(c*N.x+s*N.z,N.y,-s*N.x+c*N.z));
 vP=P;vN=N;vK=ivec3(aMat.x,kind,aMat.w);vMe=max(aNrm.w,0.);vC=aCol;vPaint=iCol.rgb*iCol.rgb;vBits=int(iRot.w);vE=probeE(P+N*.4,N)*aCol.a;gl_Position=uVP*vec4(mir(P,0.),1.);}`;
export const carFS = `
#include <frame>
#include <util>
#include <sky>
#include <env>
#include <shadow>
#include <fog>
#include <brdf>
in vec3 vP;in vec3 vN;in vec2 vUV;flat in ivec3 vK;in vec4 vC;in float vMe;in vec3 vE;flat in int vBits;in vec3 vL;flat in vec3 vPaint;
uniform sampler2DArray uCar,uArt;uniform vec4 uWheel[16];
out vec4 o;
void glow(vec3 c){o=vec4(packC(fogged(c,vP)),1.);}
void main(){vec3 Ev=uCam.xyz-vP;if(uPass.x==1.)Ev.y=(0.-uCam.y)-vP.y;float D=length(Ev);vec3 V=Ev/D;vec3 N=normalize(vN);int k=vK.y;
 float day=1.-uNight.x;bool night=((vBits>>8)&1)==1;vec3 alb;float rough=.5,me=0.,coat=0.;vec3 em=vec3(0);float gl=0.;
 if(k==6){vec4 c=texture(uCar,vec3(vUV,float(vK.x)));float ky=c.g-max(c.r,c.b);if(ky>.42)discard;c.g-=max(ky-.04,0.);c.rgb*=1.-smoothstep(.05,.24,ky);if(!gl_FrontFacing){if(N.y<-.35)discard;o=vec4(packC(vec3(.004)),1.);return;}
  if(N.y<-.7){o=vec4(packC(vec3(.003)),1.);return;}vec3 a=toLin(c.rgb);float p=c.a>.5?smoothstep(.55,.66,c.a):smoothstep(.08,.16,c.a)*smoothstep(.45,.38,c.a);gl=smoothstep(.36,.12,c.a);alb=mix(a,a*vPaint,p);coat=p;rough=mix(.62,.30,p);
  if(gl>.3){float mn=min(c.r,min(c.g,c.b));float on=0.;vec3 lc=vec3(0);
   if(mn>.88){if(vL.z>0.){lc=vec3(1.,.96,.88);on=night?26.:7.+30.*day;}}
   else if(c.r>.42&&c.g<.30&&c.b<.22){float br=step(.8,c.r);if(vL.z<0.){lc=vec3(1.,.012,.006);bool b=((vBits>>5)&1)==1;on=b?mix(1.6,5.,br):night?mix(.35,1.8,br):0.;on*=1.+14.*day;}}
   else if(c.r>.9&&c.g>.6&&c.b<.4){lc=vec3(1.,.48,.06);on=2.4*(1.+4.*day);}
   else if(c.r>.55&&c.g<.5&&c.b<.2){bool b=((vBits>>(vL.x>0.?6:7))&1)==1;lc=vec3(1.,.36,.02);on=b?11.*(1.+3.*day):0.;}
   em=lc*on*gl;}
 }else if(k==7){alb=vPaint;coat=1.;rough=.3;}
 else if(k==9){vec4 w=uWheel[vK.x];float r=length(vUV);vec4 c=texture(uCar,vec3(w.xy+(vUV*vec2(.5,-.5)+.5)*w.z,float(vK.x)));alb=toLin(c.rgb);me=.75;rough=.32;alb*=smoothstep(1.02,.94,r);}
 else if(k==8){alb=vC.rgb*vC.rgb;rough=.85;}
 else if(k==4){bool b=((vBits>>vK.z)&1)==1;vec3 t=vC.rgb*vC.rgb;float f=vK.z>9?16.:7.;if(b){glow(t*f*(1.+3.*day));return;}if(vK.z==5&&night){glow(t*.9);return;}alb=t*.25;rough=.2;coat=.6;}
 else if(k==1){glow(vC.rgb*vC.rgb*float(vK.z)*.10*(1.+3.*day));return;}
 else if(k==3||k==5){vec4 c=texture(uArt,vec3(vUV,float(vK.x)));if(c.a<.5)discard;alb=toLin(c.rgb)*vC.rgb;if(k==5){glow(alb*float(vK.z)*.012*(1.+4.*day));return;}rough=.4;coat=.7;}
 else{alb=vC.rgb*vC.rgb;rough=float(vK.z)/255.;me=vMe;if(k==2){gl=1.;alb=vec3(.01);}}
 if(!gl_FrontFacing)N=-N;
 float wet=uWet.x*(uWet.y>0.?1.:.35);float sn=0.;if(uWet.z>0.){sn=smoothstep(.45,.95,N.y*(.7+.6*texture(uNoise,vP.xz*.3).g))*sat(uWet.z*1.3)*(1.-.92*gl);}
 float sh=shadow(vP,N);vec3 sun=uSunCol.rgb*sh;float nl=max(dot(N,uSun.xyz),0.);vec3 L=vE;float nv=max(dot(N,V),.02);vec3 R=reflect(-V,N);
 alb=mix(alb,vec3(.8,.83,.88),sn);coat*=1.-sn;gl*=1.-sn;
 vec3 col=alb*(1.-me)*(L+sun*nl)*(1.-gl);vec3 F0=mix(vec3(.04),alb,me);float oc=mix(.30,1.,smoothstep(-.55,.25,R.y))*mix(.55,1.,vC.a);
#ifndef LITE
 vec3 rf=env(vP,R,.02);float F=.04+.96*pow(1.-nv,5.);
 vec3 rr=me>0.||coat<.5?env(vP,R,rough)*envBRDF(F0,rough,nv):vec3(0);
 float fl=coat*smoothstep(.05,.45,lum(alb))*.22;rr+=env(vP,R,.42)*alb*fl;
 col+=rr*oc*(1.-gl);col=col*(1.-F*coat)+rf*F*coat*oc*1.35;
 if(gl>0.){float G=.07+.93*pow(1.-nv,4.5);vec3 inn=vec3(.012,.014,.016)*(L+sun*.3)+alb*(L*.5);col=mix(col,inn*(1.-G)+rf*G*oc*1.25,gl);}
#else
 float F=.04+.96*pow(1.-nv,5.);col+=skyBase(R)*F*(coat+gl)*.6;
#endif
 if(sh>0.){vec3 H=normalize(V+uSun.xyz);float nh=max(dot(N,H),0.);col+=sun*(ggx(nh,.09)*.05*max(coat,gl)+F0*ggx(nh,max(rough,.2))*.6)*nl;}
 o=vec4(packC(fogged(col+em,vP)),1.);}`;
export const depthCarVS = `layout(location=0) in vec3 aPos;layout(location=6) in vec4 iPos;uniform mat4 uM;void main(){float c=cos(iPos.w),s=sin(iPos.w);vec3 P=vec3(c*aPos.x+s*aPos.z,aPos.y,-s*aPos.x+c*aPos.z)+iPos.xyz;gl_Position=uM*vec4(P,1.);}`;
// soft shapes on the ground: contact shadows (multiplied) and pools of light (added)
export const blobVS = `
#include <frame>
layout(location=0) in vec4 iA;layout(location=1) in vec4 iB;layout(location=2) in vec4 iC; // x y z yaw | half width, half length, kind, strength | colour, -
out vec2 vQ;flat out vec4 vB;flat out vec3 vC;out vec3 vP;
void main(){vec2 q=vec2(gl_VertexID&1,gl_VertexID>>1)*2.-1.;vQ=q;vB=iB;vC=iC.rgb;vec2 p=q*iB.xy;float c=cos(iA.w),s=sin(iA.w);vP=vec3(c*p.x+s*p.y,0.,-s*p.x+c*p.y)+iA.xyz;gl_Position=uVP*vec4(vP,1.);gl_Position.z-=.00018*gl_Position.w;}`;
export const blobFS = `
#include <frame>
#include <util>
in vec2 vQ;flat in vec4 vB;flat in vec3 vC;in vec3 vP;out vec4 o;
void main(){int k=int(vB.z);
#ifdef ADD
 float a;if(k==2){float z=vQ.y*.5+.5;float w=mix(.16,1.,z);a=exp(-pow(vQ.x/w,2.)*3.2)*smoothstep(0.,.10,z)*pow(max(1.-z,0.),1.25);}else a=pow(max(1.-dot(vQ,vQ),0.),1.7);
 float D=length(uCam.xyz-vP);o=vec4(vC*a*vB.w*uExposure*exp(-D*.006),1.);
#else
 float a;if(k==0){vec2 q=abs(vQ);vec2 e=smoothstep(vec2(1.),vec2(1.)-min(vec2(.62)/vB.xy,vec2(.95)),q);a=e.x*e.y;}else a=pow(max(1.-dot(vQ,vQ),0.),1.35);
 o=vec4(vec3(1.-a*vB.w),1.);
#endif
}`;
