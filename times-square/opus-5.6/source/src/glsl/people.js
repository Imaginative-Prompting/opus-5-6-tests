// People: skinned from a table of computed poses; clothes take their colours and patterns from the instance.
export const peopleVS = `
#include <frame>
#include <mirror>
layout(location=0) in vec4 aPos;layout(location=1) in vec4 aNrm;layout(location=2) in uvec4 aBone;
layout(location=6) in vec4 iPos;layout(location=7) in vec4 iPose;layout(location=8) in vec4 iC0;layout(location=9) in vec4 iC1;layout(location=10) in vec4 iC2;layout(location=11) in vec4 iC3;layout(location=12) in vec4 iC4;
uniform sampler2D uAnim;
#ifndef DEPTH
#include <probes>
out vec3 vP;out vec3 vN;out vec3 vB;out float vBz;out float vAO;out vec3 vE;flat out int vS;flat out vec4 c0,c1,c2,c3,c4;
#endif
vec4 R0,R1,R2;
void bone(int b,float row,float w){int r=int(row);float f=row-float(r);if(b>16)b=16;for(int k=0;k<2;k++){float q=(k==0?1.-f:f)*w;if(q<=0.)continue;R0+=q*texelFetch(uAnim,ivec2(b*3,r+k),0);R1+=q*texelFetch(uAnim,ivec2(b*3+1,r+k),0);R2+=q*texelFetch(uAnim,ivec2(b*3+2,r+k),0);}}
void main(){vec3 P=aPos.xyz*2.;float w1=float(aBone.z)/255.;R0=R1=R2=vec4(0);float m=iPose.z;
 bone(int(aBone.x),iPose.x,(1.-w1)*m);if(w1>.02)bone(int(aBone.y),iPose.x,w1*m);if(m<.99){bone(int(aBone.x),iPose.y,(1.-w1)*(1.-m));if(w1>.02)bone(int(aBone.y),iPose.y,w1*(1.-m));}
 vec4 h=vec4(P,1.);vec3 q=vec3(dot(R0,h),dot(R1,h),dot(R2,h))*iPose.w;vec3 n=vec3(dot(R0.xyz,aNrm.xyz),dot(R1.xyz,aNrm.xyz),dot(R2.xyz,aNrm.xyz));
 float c=cos(iPos.w),s=sin(iPos.w);q=vec3(c*q.x+s*q.z,q.y,-s*q.x+c*q.z)+iPos.xyz;n=normalize(vec3(c*n.x+s*n.z,n.y,-s*n.x+c*n.z));
#ifdef DEPTH
 gl_Position=uDynVP*vec4(q,1.);
#else
 vP=q;vN=n;vB=P;vBz=aNrm.z;vAO=aNrm.w*.5+.5;vAO=aNrm.w;vS=int(aPos.w*32767.+.5);c0=iC0;c1=iC1;c2=iC2;c3=iC3;c4=iC4;vE=probeE(q+n*.35,n);gl_Position=uVP*vec4(mir(q,iPos.y),1.);
#endif
}`;
export const peopleFS = `
#include <frame>
#include <util>
#include <sky>
#include <env>
#include <shadow>
#include <fog>
in vec3 vP;in vec3 vN;in vec3 vB;in float vBz;in float vAO;in vec3 vE;flat in int vS;flat in vec4 c0,c1,c2,c3,c4;uniform sampler2D uFace;
out vec4 o;
void main(){vec3 N=normalize(vN);vec3 Ev=uCam.xyz-vP;float D=length(Ev);vec3 V=Ev/D;vec3 a;float sheen=.35,skin=0.;vec3 b=vB;int s=vS;float glow=0.;
 if(s==0||s==6){a=c2.rgb;skin=1.;if(s==6){vec2 uv=vec2(b.x/.253+.5,(1.7807-b.y)/.253);float w=smoothstep(.15,.45,vBz);if(w>0.&&uv.y>0.&&uv.y<1.){float fi=floor(c2.a*8.);vec4 f=textureLod(uFace,(vec2(mod(fi,4.),floor(fi/4.))+clamp(uv,.01,.99))*vec2(.25,.5),clamp(D*.35-.6,0.,5.));a=mix(a,f.rgb,f.a*w);}}}
 else if(s==1){a=c0.rgb;int p=int(c0.a*255.+.5);if(p==1){a=mix(a,c1.rgb*.5+.45,step(.5,fract(b.y*13.)));}else if(p==2){vec2 q=abs(fract(b.xy*vec2(9.,9.))-.5);a*=1.-.45*step(.30,q.x)*.8-.45*step(.30,q.y)*.8;}
  else if(p==3){vec2 q=(b.xy-vec2(0.,1.27))/vec2(.085,.075);if(vBz>.2&&max(abs(q.x),abs(q.y))<1.){float k=step(.5,fract(sin(floor(q.x*2.6)*12.9+floor(q.y*3.)*78.2+c1.r*99.)*437.5));a=mix(a,vec3(1.)-a*.7,k);}}
  else if(p==4){float z=step(abs(b.x),.006)*step(.2,vBz);a=mix(a,vec3(.55),z);a*=1.-.35*step(1.50,b.y);}
  else if(p==5){float l=step(abs(b.x),.055*(1.-smoothstep(1.12,1.46,b.y)*-.2)*smoothstep(1.10,1.44,b.y))*step(.3,vBz);a=mix(a,c3.rgb*0.+vec3(.82,.83,.85),l);float ck=step(length(b.xz+vec2(0.,.025)),.090)*step(1.428,b.y);a=mix(a,vec3(.82,.83,.85)*(.86+.14*smoothstep(1.43,1.47,b.y)),ck);float t=step(abs(b.x),.016+.008*step(1.398,b.y))*step(1.10,b.y)*step(b.y,1.446)*step(.3,vBz);a=mix(a,vec3(.35,.05,.07),t);}
  else if(p==6){float f=sin(b.x*70.)*sin(b.y*64.)*sin(b.z*70.);a=mix(a,vec3(.92,.88,.84),smoothstep(.25,.4,f));}sheen=.6;}
 else if(s==2){a=c1.rgb;a*=1.-.10*(.5-.5*sin(b.y*900.))*smoothstep(2.2,.7,fwidth(b.y)*900.);float sm=smoothstep(.006,.0,abs(abs(b.x)-.17));a*=1.-.2*sm;sheen=.4;}
 else if(s==3){a=c1.a>.5?vec3(.85):vec3(.05,.045,.045);if(b.y<.022)a=c1.a>.5?vec3(.75):vec3(.35);sheen=.2;}
 else if(s==4){a=c3.rgb;a*=.75+.5*abs(sin(atan(b.x,-b.z)*38.+b.y*60.));sheen=1.2;}
 else{a=c4.rgb;if(c4.a>.5&&b.x<-.26&&b.y<.92){a=vec3(.02);if(vBz<-.2||true)glow=step(vBz,-.2);}}
 a*=a;float sh=shadow(vP,N);vec3 sun=uSunCol.rgb*sh;float nl=dot(N,uSun.xyz);vec3 L=vE*vAO;
 vec3 col=a*(L+sun*max(nl,0.));if(skin>0.)col+=a*vec3(.5,.14,.08)*(sun*smoothstep(-.4,.3,nl)*(1.-max(nl,0.))*.35+L*.12);
 float nv=max(dot(N,V),0.),fr=pow(1.-nv,4.);col+=a*L*fr*sheen*1.2;
#ifndef LITE
 if(D<30.){vec3 R=reflect(-V,N);col+=env(vP,R,.55)*(.02+.10*fr)*vAO*(skin>0.?1.4:.8+uWet.y*2.);}
#endif
 if(uWet.z>0.)col=mix(col,vec3(.8)*(L+sun),smoothstep(.75,1.,N.y)*sat(uWet.z)*.45);
 if(glow>0.)col+=vec3(.75,.85,1.)*(uSun.w>.5?.10:.62);
 o=vec4(packC(fogged(col,vP)),1.);}`;
