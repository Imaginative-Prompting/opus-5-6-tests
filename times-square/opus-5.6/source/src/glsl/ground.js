import { VIN } from './common.js';
export const groundVS = `
#include <frame>
${VIN}
out vec3 vP;out vec2 vUV;out vec2 vLM;flat out ivec3 vK;out vec4 vC;out vec3 vN;
void main(){vP=aPos;vUV=aUV;vLM=aLM;vK=ivec3(aMat.x,aMat.z,aMat.w);vC=aCol;vN=aNrm.xyz;gl_Position=uVP*vec4(aPos,1.);}`;
export const groundFS = `
#include <frame>
#include <util>
#include <sky>
#include <env>
#include <shadow>
#include <fog>
#include <brdf>
in vec3 vP;in vec2 vUV;in vec2 vLM;flat in ivec3 vK;in vec4 vC;in vec3 vN;
uniform sampler2DArray uAlb,uNrm;uniform sampler2D uLM;uniform sampler2D uMir;uniform vec2 uMirS;uniform sampler2D uRip;uniform float uLayerScale[16];
out vec4 o;
float line(float d,float w,float a){return 1.-clamp((abs(d)-w)/a+.5,0.,1.);}
void main(){
 int k=vK.x;vec3 E=uCam.xyz-vP;float D=length(E);vec3 V=E/D;vec3 N=normalize(vN);vec2 uv=vUV;vec2 wp=vec2(vP.x,-vP.z);
 float a=max(length(vec2(dFdx(wp.x),dFdy(wp.x))),length(vec2(dFdx(wp.y),dFdy(wp.y))))+1e-4;
 vec4 n0=texture(uNoise,wp*.0071);vec4 n1=texture(uNoise,wp*.043);vec4 n2=texture(uNoise,wp*.31);
 float lay=k==1?12.:k==2||k==12?11.:k==8||k==11?6.:k==14||k==15?3.:10.;
 vec2 tu=wp*uLayerScale[int(lay)];if(k==8)tu=uv*uLayerScale[6];vec4 A=texture(uAlb,vec3(tu,lay));vec4 M=texture(uNrm,vec3(tu,lay));
 vec3 alb;float rough=M.z;float ao=1.,gloss=0.;vec2 nn=(M.xy*2.-1.);float wetK=1.;float pud=0.;float cover=1.;float metal=0.;
 vec3 tx=toLin(A.rgb)*2.;
 if(k==0||(k>=3&&k<=6)||k==13){ // asphalt, with everything painted on it
  alb=vec3(.071,.072,.076)*tx;alb*=.72+.62*n0.r;alb*=.86+.28*n1.g;
  float seam=smoothstep(.0,.05,abs(n1.b-.5))*.4+.6;alb*=mix(1.,seam,.5*step(.55,n0.g));
  float patch_=smoothstep(.60,.62,texture(uNoise,floor(wp/vec2(3.1,5.3))*.137).b);alb*=mix(1.,.72,patch_);
  if(k==13)alb*=vC.rgb;
  if(k>=3&&k<=6){vec3 pc=k==3?vec3(.78,.78,.75):k==4?vec3(.86,.56,.09):k==5?vec3(.42,.075,.055):vec3(.10,.33,.20);
   float wear=n2.r*.55+n1.r*.45+(A.a-.5)*.5;float lim=k==3||k==4?.30:.27;cover=smoothstep(lim,lim+.13,wear*(.85+.3*n0.b))*vC.a;alb=mix(alb,pc*(.7+.4*n2.g)*mix(.9,1.,A.a),cover*(k>=5?.82:.93));rough=mix(rough,.62,cover);nn*=1.-.6*cover;}
 }else if(k==1){alb=vec3(.235,.232,.226)*tx*(.7+.55*n0.r)*(.86+.28*n1.g);
  vec2 f=abs(fract(wp/1.524+.5)-.5)*1.524;float j=max(line(f.x,.006,a*1.2),line(f.y,.006,a*1.2));alb*=1.-.5*j*sat(.02/a+.25);
  ivec2 c=ivec2(floor(wp/1.524));alb*=.86+.28*h1(c,5);
  vec2 g=fract(wp*2.3)-.5;ivec2 gi=ivec2(floor(wp*2.3));vec4 h=h4(gi,9);float gum=step(.80,h.x)*smoothstep(.055+a*2.,.045-a*0.,length(g-(h.yz-.5)*.7));alb*=1.-.45*gum*sat(.06/a);
 }else if(k==2||k==12){ // Times Square pavers: long dark units, half-bond, a few pale strips, steel discs that catch the signs
  vec2 u=k==12?vec2(wp.x,wp.y):wp;vec2 sz=vec2(.61,1.22);float col=floor(u.x/sz.x);u.y+=mod(col,2.)*sz.y*.5;vec2 c=floor(u/sz);vec2 f=(u-c*sz);vec2 e=min(f,sz-f);float j=max(line(e.x,.0035,a*1.2),line(e.y,.0035,a*1.2));vec4 h=h4(ivec2(c),17);
  vec3 base=k==12?vec3(.36,.34,.31):vec3(.118,.121,.129);alb=base*tx*(.74+.5*h.x)*(.78+.42*n0.r)*(.9+.2*n1.g);alb*=1.-.55*j*sat(.012/a+.2);
  vec2 q=f-sz*(.2+.6*h.yz);float disc=step(.72,h.w)*smoothstep(.016+a,.014,length(q));alb=mix(alb,vec3(.55),disc*sat(.03/a));metal=disc*sat(.03/a);rough=mix(rough,.25,disc);
  rough*=.92;
 }else if(k==8){alb=vec3(.27,.265,.255)*tx*(.7+.5*n1.r);float s=smoothstep(.0,.02,uv.y);alb*=.55+.45*s;}
 else if(k==9){alb=vC.rgb*.8*tx;vec2 f=fract(uv/.0605)-.5;float d=smoothstep(.30,.22,length(f));alb*=mix(1.,.72+.5*d,sat(.02/a));rough=.7;}
 else if(k==7||k==10){ // cast iron and steel: uv in metres from the middle, param picks the pattern
  metal=.55;rough=.5;float r=length(uv);vec3 ir=vec3(.12,.115,.11)*(.7+.6*n1.r);float p=0.;cover=1.;
  if(vK.z==0){float ring=smoothstep(.02,.0,abs(r-.33))+smoothstep(.02,.0,abs(r-.42));vec2 f=abs(fract(uv/.066)-.5);p=step(max(f.x,f.y),.32)*step(r,.31);p=mix(p,.4,sat(a/.04));ir*=.55+.75*p+.3*ring;cover=smoothstep(.455+a,.455,r);}
  else if(vK.z==1){vec2 f=abs(fract(uv/.09)-.5);p=step(max(f.x,f.y),.33);ir*=.55+.7*mix(p,.45,sat(a/.05));}
  else{vec2 f=vec2(fract(uv.x/.036),fract(uv.y/.30));float bar=smoothstep(.0,.12,min(f.x,1.-f.x)-.18);float cr=smoothstep(.02,.05,min(f.y,1.-f.y));float hole=bar*cr;hole=mix(hole,.52,sat(a/.022));ir=mix(vec3(.20,.20,.205)*(.7+.5*n1.r),vec3(.006),hole);vec2 fr=abs(fract(uv/vec2(1.5,.92)+.5)-.5)*vec2(1.5,.92);float fm=1.-smoothstep(.02,.03,min(fr.x,fr.y));ir=mix(ir,vec3(.17),fm);wetK=1.-hole;}
  alb=mix(vec3(.07),ir,1.);nn=vec2(0);
 }else{alb=vC.rgb*tx*(.75+.4*n1.r);}
 // ---- weather on the ground
 float wet=uWet.x*wetK;float low=n0.a*.62+n1.a*.38;if(k==0||k==3||k==13)low+=.0;pud=smoothstep(.565,.50,low)*wet*step(.5,N.y);if(k==8)pud=0.;
 float w2=sat(wet*1.25-(1.-pud)*.12*n2.g);alb*=mix(1.,k==2?.58:.50,w2);float rw=mix(rough,.20+.16*n2.b+.10*(1.-A.a),w2);rw=mix(rw,.035,pud);nn*=mix(1.,.55,w2)*(1.-pud);
 float snow=0.;if(uWet.z>0.){snow=smoothstep(1.-uWet.z,1.-uWet.z+.35,n1.g*.45+n0.g*.35+n2.r*.2+(k==1||k==2?.22:-.05)-(k==0||k==3?.12:0.))*step(.5,N.y);alb=mix(alb,vec3(.80,.83,.88),snow);rw=mix(rw,.8,snow);pud*=1.-snow;w2*=1.-snow;metal*=1.-snow;}
 vec3 rip=vec3(0,0,1);if(uWet.y>0.&&D<45.){vec2 r=texture(uRip,wp*.9).xy*2.-1.;nn+=r*uWet.y*w2*(.35+.65*pud)*sat(1.4-D/40.);}
 if(uMisc.x>.01&&N.y>.5&&D<70.){vec2 cp=wp*9.;ivec2 ci=ivec2(floor(cp));vec4 ch=h4(ci,77);if(ch.x<uMisc.x*.55){vec2 q=fract(cp)-.5-(ch.yz-.5)*.5;float ca=ch.w*6.28;q=vec2(q.x*cos(ca)-q.y*sin(ca),q.x*sin(ca)+q.y*cos(ca));float cf=step(abs(q.x),.24)*step(abs(q.y),.13);int hk=int(ch.y*97.)%6;vec3 cc=hk==0?vec3(.8,.05,.1):hk==1?vec3(.95,.65,.05):hk==2?vec3(.06,.3,.85):hk==3?vec3(.85):hk==4?vec3(.85,.2,.55):vec3(.1,.65,.3);cf*=sat(.12/a);alb=mix(alb,cc*(.6+.5*ch.z),cf);rw=mix(rw,.7,cf);pud*=1.-cf;w2*=1.-cf*.8;metal*=1.-cf;}}
 float dn=sat(1.-D/60.);vec3 n=normalize(vec3(nn.x*.55*(.3+.7*dn),1.,-nn.y*.55*(.3+.7*dn)));if(N.y<.5)n=N;
 vec3 L=vLM.x>.9999?uZen.rgb*uZen.w*.6+uHor.rgb*.2:texture(uLM,vLM).rgb;L*=vC.a<1.&&k!=3&&k!=4?1.:1.;
 float sh=shadow(vP,N);vec3 sun=uSunCol.rgb*sh;vec3 col=alb*(1.-metal*.6)*(L+sun*max(dot(n,uSun.xyz),0.));
 float nv=max(dot(n,V),.02);
 vec3 F0=mix(vec3(mix(.035,.022,w2)),alb*3.,metal);
 #ifndef LITE
 vec3 rf;
 if(uWet.x>.02&&N.y>.5){ // mirror image of the square, smeared the way a rough wet road smears it
  vec2 sc=gl_FragCoord.xy*uRes.zw;float gl2=mix(rw,.0,.0);float dist=sat(D/70.);vec2 off=vec2(n.x,-n.z)*vec2(.10,.16)*(1.-.75*dist);float sp=mix(.010,.115,sat(rw*2.2))*(1.-.45*dist);float lod=mix(.0,4.2,sat(rw*2.6));vec3 s=vec3(0);float ws=0.;
  for(int i=0;i<7;i++){float t=(float(i)-3.)/3.;float w=exp(-t*t*1.6);vec2 q=sc+off+vec2(0.,t*sp*(t<0.?1.:1.7));s+=textureLod(uMir,clamp(q,vec2(.004),vec2(.994))*uMirS,lod).rgb*w;ws+=w;}
  rf=s/ws;vec3 dry=env(vP,reflect(-V,n),max(rough,.55))*.55;rf=mix(dry,rf,sat(w2*1.1));
 }else rf=env(vP,reflect(-V,n),max(rw,.35))*.6;
 vec3 F=envBRDF(F0,rw,nv);if(w2>0.)F=mix(F,F0+(1.-F0)*pow(1.-nv,5.)*(1.-rw*.75),w2);
 col=col*(1.-F.g*w2)+rf*F;
 if(sh>0.){vec3 H=normalize(V+uSun.xyz);col+=sun*ggx(max(dot(n,H),0.),max(rw,.12))*F0*.25*max(dot(n,uSun.xyz),0.)*4.;}
 #endif
 col=fogged(col,vP);
 #ifdef BLEND
 o=vec4(packC(col),k==3||k==4||k==5||k==6?cover:cover*vC.a);
 #else
 o=vec4(packC(col),1.);
 #endif
}`;
