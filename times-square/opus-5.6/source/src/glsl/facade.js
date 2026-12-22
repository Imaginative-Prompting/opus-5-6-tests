import { VIN } from './common.js';
export const facadeVS = `
#include <frame>
#include <mirror>
${VIN}
uniform sampler2D uStyle;
out vec3 vP;out vec2 vUV;out vec2 vLM;flat out vec3 vN;flat out vec4 S0,S1,S2,S3,S4,S5,S6,S7;flat out vec3 vSeed;
void main(){vP=aPos;vUV=aUV;vLM=aLM;vN=normalize(aNrm.xyz);int s=int(aMat.x);
 S0=texelFetch(uStyle,ivec2(0,s),0);S1=texelFetch(uStyle,ivec2(1,s),0);S2=texelFetch(uStyle,ivec2(2,s),0);S3=texelFetch(uStyle,ivec2(3,s),0);
 S4=texelFetch(uStyle,ivec2(4,s),0);S5=texelFetch(uStyle,ivec2(5,s),0);S6=texelFetch(uStyle,ivec2(6,s),0);S7=texelFetch(uStyle,ivec2(7,s),0);
 vSeed=vec3(aMat.z,aMat.w,aMat.y);gl_Position=uVP*vec4(mir(aPos,.15),1.);}`;
export const facadeFS = `
#include <frame>
#include <util>
#include <sky>
#include <env>
#include <shadow>
#include <fog>
#include <brdf>
in vec3 vP;in vec2 vUV;in vec2 vLM;flat in vec3 vN;flat in vec4 S0,S1,S2,S3,S4,S5,S6,S7;flat in vec3 vSeed;
uniform sampler2DArray uAlb,uNrm;uniform sampler2D uLM;uniform float uLayerScale[16];
out vec4 o;
// exact box filter of repeating openings: n openings of width w, gap g, centred in a bay b
float openI(float x,float b,float n,float w,float g){float c=floor(x/b);float t=x-c*b-(b-(n*w+(n-1.)*g))*.5;float k=floor(t/(w+g));float j=clamp(k,0.,n)*w+((k>=0.&&k<n)?min(t-k*(w+g),w):0.);return c*n*w+j;}
float boxI(float x,float b,float s,float w){float c=floor(x/b);return c*w+clamp(x-c*b-s,0.,w);}
float edge(float d,float a){return clamp(d/a+.5,0.,1.);}
void main(){
 vec3 N=gl_FrontFacing?vN:-vN;vec3 T=normalize(vec3(N.z,0.,-N.x)+vec3(1e-5,0,0));vec3 B=cross(N,T);vec3 E=uCam.xyz-vP;if(uPass.x==1.)E.y=(.3-uCam.y)-vP.y;float D=length(E);vec3 V=E/D;vec3 Vt=vec3(dot(V,T),dot(V,B),max(dot(V,N),.02));
 vec2 uv=vUV;vec2 a=max(fwidth(uv),vec2(1e-4));int sd=int(vSeed.x);
 float bw=S0.x,fh=S0.y,nw=S0.z,ww=S0.w,wh=S1.x,sill=S1.y,rec=S1.z,gap=S1.w,frm=S2.x;vec2 pn=S2.yz;
 float cx=sat((openI(uv.x+a.x*.5,bw,nw,ww,gap)-openI(uv.x-a.x*.5,bw,nw,ww,gap))/a.x);
 float cy=sat((boxI(uv.y+a.y*.5,fh,sill,wh)-boxI(uv.y-a.y*.5,fh,sill,wh))/a.y);
 // ---- wall
 float g=texture(uNoise,uv*vec2(.013,.006)+vSeed.x*.17).r;float g2=texture(uNoise,uv*vec2(.09,.017)+vSeed.y*.31).g;
 float lay=S3.w,sl=S4.w;vec3 tv=vec3(uv*uLayerScale[int(lay)],lay);vec4 A=texture(uAlb,tv);vec4 M=texture(uNrm,tv);
 vec3 wall=S3.rgb*toLin(A.rgb)*2.;vec3 ts=vec3(uv*uLayerScale[int(sl)],sl);vec4 A2=texture(uAlb,ts);vec4 M2=texture(uNrm,ts);vec3 span=S4.rgb*toLin(A2.rgb)*2.;
 float sp=cx;vec3 alb=mix(wall,span,sp);vec4 mm=mix(M,M2,sp);
 if(vSeed.y>0.){float t=vSeed.y/255.;alb*=mix(vec3(.72,.74,.78),vec3(1.22,1.13,1.02),t);}
 alb*=.74+.4*g+.16*(g2-.5);alb*=mix(.72,1.,smoothstep(0.,3.,vP.y));
 float rough=mm.z,metal=mm.w>.5?1.:0.;metal=(lay==4.||lay==5.)?.35:0.;
 vec3 n=normalize(T*(mm.x*2.-1.)*.8+B*(mm.y*2.-1.)*.8+N);
 // ---- light
 vec3 L=vLM.x>.9999&&vLM.y>.9999?(uZen.rgb*.6+uHor.rgb*.5)*uZen.w*(.35+.65*sat(vP.y/90.)):texture(uLM,vLM).rgb;
 float sh=shadow(vP,N);vec3 sun=uSunCol.rgb*sh;
 vec3 dif=L+sun*max(dot(n,uSun.xyz),0.);
 float nv=Vt.z;vec3 F0=mix(vec3(.04),alb,metal);
 vec3 R=reflect(-V,n);vec3 col=alb*(1.-metal*.7)*dif;
 float win=cx*cy;
 #ifndef LITE
 if(win<.98)col+=env(vP,R,rough)*envBRDF(F0,rough,nv)*(.35+.65*M.w*0.+.3);
 #endif
 // ---- window
 if(win>.003){
  float bay=floor(uv.x/bw),fl=floor(uv.y/fh);vec2 p=uv-vec2(bay*bw,fl*fh);float x0=(bw-(nw*ww+(nw-1.)*gap))*.5;float k=clamp(floor((p.x-x0+gap*.5)/(ww+gap)),0.,nw-1.);
  vec2 w=vec2(p.x-x0-k*(ww+gap),p.y-sill);ivec2 id=ivec2(int(bay)*int(nw)+int(k),int(fl));vec4 h=h4(id,sd+7);
  float far=smoothstep(.25,.8,max(a.x/ww,a.y/wh));
  // recess: walk the view ray to the glass plane; if it leaves the opening we see the reveal
  vec2 sft=-Vt.xy/Vt.z*rec;vec2 q=w+sft*(1.-far);vec2 aq=a*1.2;
  float inside=edge(q.x,aq.x)*edge(ww-q.x,aq.x)*edge(q.y,aq.y)*edge(wh-q.y,aq.y);inside=mix(inside,1.,far);
  vec3 rv=wall*.8;float tx=sft.x>0.?(ww-w.x)/max(sft.x,1e-4):(w.x)/max(-sft.x,1e-4),ty=sft.y>0.?(wh-w.y)/max(sft.y,1e-4):(w.y)/max(-sft.y,1e-4);float dep=sat(min(tx,ty));
  vec3 rn=tx<ty?T*-sign(sft.x):B*-sign(sft.y);vec3 rev=rv*(L*(.75-.45*dep)*(rn.y<-.5?.45:rn.y>.5?1.1:.8)+sun*max(dot(rn,uSun.xyz),0.)*step(dep,.35)*.6);
  // frame and glazing bars on the glass plane
  vec2 qe=min(q,vec2(ww,wh)-q);float fr=1.-edge(qe.x-frm,aq.x)*edge(qe.y-frm,aq.y);
  vec2 pc=vec2(ww,wh)/pn;vec2 pm=abs(fract(q/pc+.5)-.5)*pc;float inn=step(pc.x*.5,q.x)*step(q.x,ww-pc.x*.5);if(pn.x>1.5)fr=max(fr,(1.-edge(pm.x-frm*.4,aq.x))*inn);
  float iny=step(pc.y*.5,q.y)*step(q.y,wh-pc.y*.5);if(pn.y>1.5)fr=max(fr,(1.-edge(pm.y-frm*.45,aq.y))*iny);
  fr=mix(fr,sat(2.*frm/ww+2.*frm/wh+(pn.y-1.)*frm*.8/wh),far);
  vec3 fcol=S5.rgb*(L*.9+sun*max(dot(N,uSun.xyz),0.))+S5.rgb*.15*L;
  // room behind the glass
  float blind=fract(S7.w*.1)*10.;blind=mod(S7.w,10.);float room=floor(S7.w/10.);float lp=S7.x*uNight.y;
  float rb=floor(bay/room);vec4 hr=h4(ivec2(int(rb),int(fl)),sd+31);float on=step(hr.x,S7.x)*step(.02,uNight.y);float br=(.55+.9*hr.y)*S7.y;vec3 tint=kelvin(sat(S7.z+(hr.z-.5)*.5));
  vec3 inn3=vec3(0);vec3 amb=S6.rgb*L*.35+L*.012;
  if(far<.99){
   float RW=room*bw,RD=5.+3.*hr.w;vec3 ro=vec3(p.x+sft.x+(bay-rb*room)*bw,clamp(p.y+sft.y,.02,fh-.02),0.);vec3 rd=vec3(-Vt.x,-Vt.y,Vt.z);float cl=fh-.35;ro.y=min(ro.y,cl-.02);
   vec3 t3=vec3(rd.x>0.?(RW-ro.x)/max(rd.x,1e-4):ro.x/max(-rd.x,1e-4),rd.y>0.?(cl-ro.y)/max(rd.y,1e-4):ro.y/max(-rd.y,1e-4),RD/rd.z);float t=min(t3.x,min(t3.y,t3.z));vec3 hp=ro+rd*t;float lf=max(a.x,a.y)*(1.+t/max(D,1.))*2.;
   vec3 wc=mix(vec3(.55,.5,.43),vec3(.42,.46,.5),hr.w);vec3 rc;
   if(t==t3.y&&rd.y>0.){vec2 cp=hp.xz/vec2(2.4,1.8);vec2 cf=abs(fract(cp)-.5);float pan=smoothstep(.27+lf*.2,.25-lf*.2,cf.x)*smoothstep(.12+lf*.2,.1-lf*.2,cf.y);pan=mix(pan,.13,smoothstep(.15,.7,lf));rc=vec3(.62)+pan*7.5;}
   else if(t==t3.y){rc=wc*.35;}
   else{float deskH=step(hp.y,1.1)*step(.3,fract(hp.x*.37+hr.y*7.));rc=wc*(.55+.35*smoothstep(0.,cl,hp.y))*(1.-.6*deskH*step(t3.z,min(t3.x,t3.y)+.001));vec4 pic=h4(ivec2(floor(hp.x*1.1),int(fl)*3+int(rb)),sd+3);if(t==t3.z&&hp.y>1.3&&hp.y<2.2&&pic.x>.72)rc*=.5+pic.yzw*.9;}
   rc*=mix(1.,.55,sat(t/12.));inn3=rc*tint*br*on*uNight.y*1.05;
   // shades: each window pulled down by its own amount
   float bd=h.y<blind?.18+.75*h.z*h.z+.0:0.;float bl=edge(q.y-wh*(1.-bd),aq.y)*step(.001,bd);vec3 bc=mix(vec3(.62,.58,.5),vec3(.5,.52,.53),h.w);
   inn3=mix(inn3,bc*(tint*br*on*uNight.y*.42+L*.25),bl*.94);amb=mix(amb,bc*L*.2,bl);
  }
  vec3 av=tint*(.55*S7.x*S7.y)*uNight.y*mix(.75,.42,sat(blind));float mb=smoothstep(.75,1.,far);inn3=mix(inn3,av*mix(vec3(1),vec3(on/max(S7.x,.05)),1.-smoothstep(1.,3.,max(a.x/(bw*room),a.y/fh))),far);
  // glass: every pane sits a hair off true, which breaks reflections up the way real curtain walls do
  vec2 pid=floor(q/pc);vec4 ht=h4(id*ivec2(3,2)+ivec2(pid),sd+11);vec3 gn=normalize(N+(T*(ht.x-.5)+B*(ht.y-.5))*S6.w*2.*(1.-far*.6));
  float gnv=max(dot(gn,V),.0);float Fr=S5.w+(1.-S5.w)*pow(1.-gnv,5.);vec3 gR=reflect(-V,gn);
  #ifdef LITE
  vec3 rf=skyBase(gR)*.8;
  #else
  vec3 rf=env(vP,gR,.03+far*.12);
  #endif
  vec3 gl=(inn3+amb)*(1.-Fr)*mix(vec3(1),normalize(S6.rgb+.02)*1.5,.25)+rf*Fr;
  if(sh>0.){float sp2=pow(max(dot(gR,uSun.xyz),0.),900.);gl+=uSunCol.rgb*sp2*60.*Fr*sh;}
  vec3 wc2=mix(gl,fcol,fr);wc2=mix(rev,wc2,inside);col=mix(col,wc2,win);
 }
 col=fogged(col,vP);o=vec4(packC(col),1.);}`;
