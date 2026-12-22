import { VIN } from './common.js';
// Shop windows: a lit room behind the glass, walked through with one ray per pixel. Far wall and side walls carry a drawn shop interior, two cut-out layers
// of goods and people stand in front of it, so the view shifts properly as you walk past.
export const shopVS = `
#include <frame>
#include <mirror>
${VIN}
out vec3 vP;out vec2 vUV;out vec2 vLM;flat out vec3 vN;flat out vec4 vS;flat out vec2 vT;
void main(){vP=aPos;vUV=aUV;vLM=aLM;vN=normalize(aNrm.xyz);vS=vec4(float(aMat.x),float(aMat.w)*.1,max(aNrm.w,0.)*12.7,float(aMat.z)/255.);vT=vec2(float(aMat.y)/255.,aCol.a);gl_Position=uVP*vec4(mir(aPos,.15),1.);}`;
export const shopFS = `
#include <frame>
#include <util>
#include <sky>
#include <env>
#include <shadow>
#include <fog>
in vec3 vP;in vec2 vUV;in vec2 vLM;flat in vec3 vN;flat in vec4 vS;flat in vec2 vT;
uniform sampler2DArray uArt;uniform sampler2D uLM;uniform vec4 uBk[16];uniform vec4 uCd[16];uniform float uBL[16];uniform float uCL[16];
out vec4 o;
vec4 pic(vec4 r,float l,vec2 q,float lod){q=clamp(q,.003,.997);return textureLod(uArt,vec3(r.xy+vec2(q.x,1.-q.y)*r.zw,l),lod);}
float tri(float x){x=mod(x,2.);return x>1.?2.-x:x;}
void main(){
 vec3 N=vN,T=normalize(vec3(N.z,0.,-N.x));vec3 E=uCam.xyz-vP;if(uPass.x==1.)E.y=(.3-uCam.y)-vP.y;float D=length(E);vec3 V=E/D;vec3 rd=vec3(-dot(V,T),-V.y,max(dot(V,N),.03));
 int t=int(vS.x+.5);float W=vS.y,H=max(vS.z,2.6),sd=vS.w;vec2 p=vUV;float a=max(fwidth(p.x),fwidth(p.y));float gain=uNight.y;
 vec3 L=vLM.x>.9999?uZen.rgb*.5:texture(uLM,vLM).rgb;float sh=shadow(vP,N);L+=uSunCol.rgb*sh*max(dot(N,uSun.xyz),0.);
 vec3 c;
 if(t==11){vec4 k=pic(uBk[11],uBL[11],vec2(tri(p.x/7.+sd*3.),p.y/3.6),clamp(log2(a*85.),0.,4.));c=toLin(k.rgb)*L*.75;o=vec4(packC(fogged(c,vP)),1.);return;}
 float deep=t==9||t==3?6.:t==4?5.2:7.5;float RD=deep*(.85+.4*vT.x);
 vec3 t3=vec3(rd.x>0.?(W-p.x)/max(rd.x,1e-4):p.x/max(-rd.x,1e-4),rd.y>0.?(H-p.y)/max(rd.y,1e-4):p.y/max(-rd.y,1e-4),RD/rd.z);float k=max(min(t3.x,min(t3.y,t3.z)),0.);vec3 h=vec3(p,0.)+rd*k;
 float f=a*(1.+k/max(D,.5));float lod=clamp(log2(f*80.),0.,4.5);vec4 br=uBk[t];float bl=uBL[t];float fl=vT.x>.5?1.:0.;
 vec3 warm=t==4||t==10?vec3(1.15,.86,.56):t==9?vec3(1.1,.95,.78):vec3(1.02,1.,.95);
 if(k==t3.y&&rd.y>0.){ // ceiling: lights in rows
  vec2 q=t==4||t==10?vec2(2.6,2.6):vec2(2.2,1.7);vec2 cf=abs(fract(h.xz/q+.5)-.5)*q;float lf=f*1.4;float on=t==4||t==10?smoothstep(.16+lf,.1-lf*.5,length(cf)):smoothstep(.62+lf,.56-lf,cf.x)*smoothstep(.14+lf,.1-lf,cf.y);float av=t==4||t==10?.02:.16;on=mix(on,av,smoothstep(.25,.9,lf));c=(vec3(t==4?.05:t==0||t==1?.28:.42)+on*(t==4?9.:6.5))*warm;}
 else if(k==t3.y){vec3 fc=t==4||t==10?vec3(.1,.05,.03):t==0||t==5?vec3(.42,.4,.37):t==9?vec3(.36,.31,.25):vec3(.34,.34,.33);vec2 g=abs(fract(h.xz/.6)-.5);fc*=mix(1.,.82,smoothstep(.47,.5,max(g.x,g.y))*(1.-smoothstep(.02,.2,f)));vec3 up=toLin(pic(br,bl,vec2(fract(h.x/8.+sd*5.),clamp((RD-h.z)/3.6*.5,0.,.9)),3.).rgb);c=(fc*1.05+up*.22)*warm;}
 else{bool side=k==t3.x;float u=side?(rd.x>0.?-h.z:h.z)/8.+sd*2.:h.x/8.+sd*5.;vec4 q=pic(br,bl,vec2(fract(u),h.y/3.6),lod);if(h.y>3.6)q.rgb=mix(q.rgb,vec3(.8,.78,.74),.7);c=toLin(q.rgb)*(side?.95:1.25)*warm;c*=.62+.5*smoothstep(0.,3.,h.y);}
 c*=mix(1.,.6,sat(k*rd.z/12.));
 // the nearer layers
 vec4 cr=uCd[t];float cl=uCL[t];if(t!=11){
  for(int i=0;i<2;i++){float z=i==0?RD*.46:.55;if(z/rd.z>k)continue;vec2 q=p+rd.xy/rd.z*z;if(q.x<0.||q.x>W||q.y<0.||q.y>3.)continue;float u=q.x/6.+(i==0?sd*7.+.37:sd*3.);float e=mod(floor(u),2.);float x=fract(u);if((e>.5)==(i==0))if(t!=2&&t!=13&&t!=5&&t!=8&&t!=3&&t!=10&&t!=14&&t!=0&&t!=12&&t!=7)x=1.-x;
   vec4 m=pic(cr,cl,vec2(x,q.y/3.),clamp(log2(a*(1.+z/rd.z/max(D,.5))*90.),0.,3.));c=mix(c,toLin(m.rgb)/max(m.a,.3)*m.a*(i==0?.85:1.25)*mix(vec3(1),warm,.6),m.a*(i==0?.94:1.));}}
 float open=t==15?.75:1.;c*=gain*2.3*open*(.8+.5*vT.x)*vT.y;
 c+=L*.03;
 // glass
 float nv=max(dot(N,V),0.);float F=.045+.955*pow(1.-nv,5.);
#ifdef LITE
 vec3 rf=skyBase(reflect(-V,N))*.7;
#else
 vec3 rf=env(vP,reflect(-V,normalize(N+T*(sd-.5)*.006)),.03);
#endif
 c=c*(1.-F)*.92+rf*F;
 o=vec4(packC(fogged(c,vP)),1.);}`;
