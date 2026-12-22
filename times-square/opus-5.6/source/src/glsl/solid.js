import { VIN } from './common.js';
// Everything that is neither a window wall nor the ground: mouldings, frames, street furniture (instanced), roofs.
// style = texture layer; kind 0 plain, 1 lamp (colour x param), 2 glass, 3 printed picture and 5 glowing picture (style = atlas page, uv = place in it), 4 signal lens (param = which; lit when its bit is set for the instance); param = roughness; normal.w = metalness
export const solidVS = `
#include <frame>
#include <mirror>
${VIN}
#ifdef INST
layout(location=6) in vec4 iPos;layout(location=7) in vec4 iRot;layout(location=8) in vec4 iCol;
#include <probes>
out vec3 vE;flat out int vBits;
#endif
out vec3 vP;out vec3 vN;out vec2 vUV;out vec2 vLM;flat out ivec3 vK;out vec4 vC;out float vMe;
void main(){vec3 P=aPos,N=normalize(aNrm.xyz);vC=aCol;float gh=.15;
#ifdef INST
 float c=cos(iPos.w),s=sin(iPos.w);P*=iRot.xyz;N/=iRot.xyz;P=vec3(c*P.x+s*P.z,P.y,-s*P.x+c*P.z)+iPos.xyz;N=normalize(vec3(c*N.x+s*N.z,N.y,-s*N.x+c*N.z));vC.rgb*=iCol.rgb;gh=.15;vBits=int(iRot.w);
#endif
 vP=P;vN=N;vUV=aUV;vLM=aLM;vK=ivec3(aMat.x,aMat.y,aMat.w);vMe=max(aNrm.w,0.);
#ifdef INST
 vE=probeE(P+N*.3,N);
#endif
 gl_Position=uVP*vec4(mir(P,gh),1.);}`;
export const solidFS = `
#include <frame>
#include <util>
#include <sky>
#include <env>
#include <shadow>
#include <fog>
#include <brdf>
in vec3 vP;in vec3 vN;in vec2 vUV;in vec2 vLM;flat in ivec3 vK;in vec4 vC;in float vMe;
#ifdef INST
in vec3 vE;flat in int vBits;
#endif
uniform sampler2DArray uAlb,uNrm,uArt;uniform sampler2D uLM;uniform float uLayerScale[16];uniform float uBlink;
out vec4 o;
void main(){vec3 Ev=uCam.xyz-vP;if(uPass.x==1.)Ev.y=(.3-uCam.y)-vP.y;float D=length(Ev);vec3 V=Ev/D;vec3 N=normalize(vN);if(!gl_FrontFacing&&uPass.x!=1.)N=-N;
 vec3 tint=vC.rgb*vC.rgb;
 if(vK.y==1){vec3 c=tint*float(vK.z)*.12*uNight.w;o=vec4(packC(fogged(c+tint*.25*uZen.rgb,vP)),1.);return;}
 vec4 A,M;if(vK.y==3||vK.y==5){A=texture(uArt,vec3(vUV,float(vK.x)));if(A.a<.5)discard;if(vK.y==5){vec3 c=toLin(A.rgb)*tint*float(vK.z)*.01*mix(3.,1.,uNight.x)*max(uNight.z*.22,1.);o=vec4(packC(fogged(c,vP)),1.);return;}A.rgb*=.86;A.rgb*=.8;M=vec4(.5,.5,.55,0.);}
 else{vec2 tu=vUV*uLayerScale[vK.x&15];float l=float(vK.x&15);A=texture(uAlb,vec3(tu,l));M=texture(uNrm,vec3(tu,l));}
#ifdef INST
 if(vK.y==4){bool on=((vBits>>vK.z)&1)==1;vec2 q=fract(vUV/.02)-.5;float led=vK.z>2?1.:.62+.6*smoothstep(.5,.1,length(q))*smoothstep(.03,.004,fwidth(vUV.x));vec3 c=on?tint*led*(5.5+9.*(1.-uNight.x)*4.):tint*.02*(vE+.1);o=vec4(packC(fogged(c,vP)),1.);return;}
#endif
 vec3 alb=tint*toLin(A.rgb)*2.;float rough=clamp(float(vK.z)/255.*(.6+.8*M.z),.04,1.);float me=vMe;
 vec3 up=abs(N.y)>.9?vec3(1,0,0):vec3(0,1,0);vec3 T=normalize(cross(up,N)),B=cross(N,T);vec3 n=normalize(N+(T*(M.x*2.-1.)+B*(M.y*2.-1.))*.6*(1.-me*.6));
 float top=sat(N.y*1.5-.3);if(uWet.x>0.){alb*=mix(1.,.72,uWet.x*(.4+.6*top));rough=mix(rough,min(rough,.25),uWet.x*(.35+.5*top));}
 if(uWet.z>0.){float s=smoothstep(.35,.8,top*(.6+.8*texture(uNoise,vP.xz*.21).g))*sat(uWet.z*1.6);alb=mix(alb,vec3(.82,.85,.9),s);rough=mix(rough,.85,s);me*=1.-s;}
#ifdef INST
 vec3 L=vE;
#else
 vec3 L=vLM.x>.9999?(uZen.rgb*uZen.w*(.55+.45*N.y)+uHor.rgb*.35)*(.45+.55*sat(vP.y/80.)):texture(uLM,vLM).rgb;
#endif
 L*=vC.a;float sh=shadow(vP,N);vec3 sun=uSunCol.rgb*sh;vec3 col=alb*(1.-me)*(L+sun*max(dot(n,uSun.xyz),0.));
 float nv=max(dot(n,V),.03);vec3 F0=mix(vec3(.04),alb,me);
#ifndef LITE
 vec3 rf=env(vP,reflect(-V,n),rough);col+=rf*envBRDF(F0,rough,nv)*mix(.4+.6*vC.a,1.,.3);
 if(vK.y==2){float F=.05+.95*pow(1.-nv,5.);col=mix(alb*L*.4,rf,F);}
#else
 col+=skyBase(reflect(-V,n))*envBRDF(F0,rough,nv)*.4;
#endif
 if(sh>0.){vec3 H=normalize(V+uSun.xyz);float nl=max(dot(n,uSun.xyz),0.);col+=sun*F0*ggx(max(dot(n,H),0.),max(rough,.15))*nl*.8;}
 o=vec4(packC(fogged(col,vP)),1.);}`;
