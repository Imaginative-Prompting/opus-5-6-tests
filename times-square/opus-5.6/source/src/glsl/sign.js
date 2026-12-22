import { VIN } from './common.js';
// Every screen and billboard. A sign shows one or two "ads" (crossfade); an ad is a drawn background plus up to four picture layers,
// each with its own moving transform, composed right here so that no screen ever needs a video.
export const signVS = `
#include <frame>
#include <mirror>
${VIN}
out vec3 vP;out vec3 vN;out vec2 vUV;flat out int vId;flat out ivec2 vF;out vec2 vLM;
void main(){vP=aPos;vN=aNrm.xyz;vUV=aUV;vLM=aLM;vId=int(aMat.x)+int(aMat.y)*256;vF=ivec2(aMat.z,aMat.w);gl_Position=uVP*vec4(mir(aPos,.15),1.);}`;
// uSg: 24 texels per row, two rows per sign. row 2i: [0] w,h,pitch,gain [1] mix,transition,kind,falloff [2] seam,flood,-,- ; both rows: [4..7] background, [8..23] layers
export const adComp = `
uniform sampler2D uSg;uniform sampler2DArray uArt;
#define SG(x,r) texelFetch(uSg,ivec2(x,r),0)
vec3 adBack(int r,vec2 p,float asp){vec4 b0=SG(4,r);vec3 a=SG(5,r).rgb,b=SG(6,r).rgb;vec4 q=SG(7,r);int t=int(b0.x);float tm=b0.y;vec2 c=(p-.5)*vec2(asp,1.);
 if(t==0)return a;
 if(t==1)return mix(a,b,smoothstep(q.x,q.y,dot(p-.5,vec2(cos(q.z),sin(q.z)))+.5));
 if(t==2){float d=length(c-q.xy);return mix(a,b,smoothstep(q.z,q.w,d));}
 if(t==3){float an=atan(c.y-q.y,c.x-q.x);float s=.5+.5*sin(an*q.z+tm);s=smoothstep(.45,.55,s);return mix(a,b,s*q.w);}
 if(t==4){float n=texture(uNoise,p*vec2(asp,1.)*q.x+vec2(tm*.013,tm*.007)).r;float m=texture(uNoise,p*vec2(asp,1.)*q.x*.6+vec2(-tm*.009,tm*.011)+n*.12).g;return mix(a,b,smoothstep(q.y,q.z,m));}
 if(t==5){float s=fract((c.x*cos(q.z)+c.y*sin(q.z))*q.x+tm);s=smoothstep(0.,.02,s)*smoothstep(.52,.5,s);return mix(a,b,s);}
 if(t==6){vec3 k=mix(a,b,p.y);for(int i=0;i<3;i++){float s=q.x*(1.+float(i)*.7);vec2 g=vec2(p.x*asp,p.y)*s+vec2(float(i)*3.7,-tm*(.12+.05*float(i)));vec4 h=h4(ivec2(floor(g)),i+3);vec2 f=fract(g)-.2-.6*h.xy;float r=.08+.14*h.z;k+=mix(a,vec3(1),.6)*smoothstep(r,r*.55,length(f))*q.y*h.w;}return k;}
 float w=sin(c.x*q.x+tm)+sin(c.y*q.x*1.3-tm*.8)+sin((c.x+c.y)*q.x*.7+tm*.6);return mix(a,b,.5+.5*sin(w*q.y+tm*.3));}
vec3 ad(int r,vec2 p,vec2 dx,vec2 dy,float asp){
 vec3 c=adBack(r,p,asp);
 for(int i=0;i<4;i++){vec4 m=SG(8+i*4,r),t=SG(9+i*4,r),u=SG(10+i*4,r),k=SG(11+i*4,r);if(k.a<=.001)continue;int fl=int(t.w);
  vec2 q=vec2(dot(m.xy,p),dot(m.zw,p))+t.xy;vec2 e=vec2(1);vec2 gx=vec2(dot(m.xy,dx),dot(m.zw,dx)),gy=vec2(dot(m.xy,dy),dot(m.zw,dy));
  if((fl&1)==0){vec2 aa=max(abs(gx)+abs(gy),vec2(1e-5));vec2 d=min(q,1.-q)/aa+.5;e.x=sat(d.x)*sat(d.y);if(e.x<=0.)continue;}else{q.x=fract(q.x);if(q.y<0.||q.y>1.)continue;}
  vec4 s=textureGrad(uArt,vec3(u.xy+vec2(q.x,1.-q.y)*u.zw,t.z),gx*u.zw,gy*u.zw);s.rgb=s.rgb*s.rgb;
  vec3 col=(fl&4)!=0?k.rgb:s.rgb*k.rgb;float al=s.a*k.a*e.x;c=(fl&2)!=0?c+col*al:mix(c,col,al);}
 return c;}
vec3 signAt(int id,vec2 p,vec2 dx,vec2 dy,float asp){vec4 s1=SG(1,id*2);vec3 c;
 if(s1.x<=0.)return ad(id*2,p,dx,dy,asp);if(s1.x>=1.)return ad(id*2+1,p,dx,dy,asp);
 float m=s1.x;if(s1.y>.5)m=smoothstep(-.02,.02,m*1.04-.02-(s1.y<1.5?p.x:1.-p.y));return mix(ad(id*2,p,dx,dy,asp),ad(id*2+1,p,dx,dy,asp),m);}
`;
export const signFS = `
#include <frame>
#include <util>
#include <sky>
#include <fog>
${adComp}
uniform sampler2D uLM;
in vec3 vP;in vec3 vN;in vec2 vUV;flat in int vId;flat in ivec2 vF;in vec2 vLM;out vec4 o;
void main(){vec4 s0=SG(0,vId*2),s1=SG(1,vId*2),s2=SG(2,vId*2);vec2 sz=s0.xy;vec3 E=uCam.xyz-vP;if(uPass.x==1.)E.y=(.3-uCam.y)-vP.y;float D=length(E);vec3 V=E/D;vec3 N=normalize(vN);float nv=max(dot(N,V),0.);
 vec2 m=vUV;vec2 p=m/sz;vec2 dx=dFdx(p),dy=dFdy(p);vec2 fw=abs(dFdx(m))+abs(dFdy(m));float a=max(fw.x,fw.y)+1e-5;float pit=s0.z;float asp=sz.x/sz.y;vec3 c;
 int kind=int(s1.z);
 if(kind==1){ // printed vinyl under flood lights
  c=signAt(vId,p,dx,dy,asp)*.85;vec3 L=vLM.x>.9999?uZen.rgb*uZen.w*.6+uHor.rgb*.4:texture(uLM,vLM).rgb;float fl=.55+.45*sin(p.x*sz.x*1.05);fl*=mix(1.25,.45,p.y);
  c=c*(L+uSunCol.rgb*max(dot(N,uSun.xyz),0.)*uSun.w*.0+vec3(1.,.93,.82)*fl*s2.y*uNight.w);
 }else{
  float dot_=smoothstep(.55,.22,a/pit);vec2 q=p;if(dot_>0.){vec2 g=(floor(m/pit)+.5)*pit/sz;q=mix(p,g,step(.02,dot_));}
  c=signAt(vId,q,dx,dy,asp);
  if(dot_>0.){vec2 f=abs(fract(m/pit)-.5);float r=length(f);float k=smoothstep(.44,.26,r)*2.6+.06;c*=mix(1.,k,dot_);}
  // cabinets: faint seams and tiny brightness steps between modules, only close up
  float sm=s2.x;if(sm>0.){vec2 g=m/sm;vec4 h=h4(ivec2(floor(g)),vId+3);float nr=smoothstep(.016,.003,a);c*=1.+(h.x-.5)*.035;vec2 f=abs(fract(g)-.5)*sm;float ln=smoothstep(sm*.5-.006-a,sm*.5-.002,max(f.x,f.y));c*=1.-.22*ln*nr;}
  c*=s0.w*uNight.z*mix(1.,.35+.65*smoothstep(0.,.75,nv),s1.w);if(uPass.x>0.)c*=1.+1.8*uNight.x;
  c+=vec3(.012,.013,.016)*(uZen.rgb*uZen.w+uHor.rgb)*.6;
 }
 o=vec4(packC(fogged(c,vP)),1.);}`;
// one 8x8 tile per sign, reduced by mipmaps to its average colour
export const signAvgVS = `uniform ivec2 uGrid;flat out int vId;out vec2 vQ;void main(){int i=gl_InstanceID;vec2 q=vec2(gl_VertexID&1,gl_VertexID>>1);vQ=q;vId=i;vec2 c=(vec2(i%uGrid.x,i/uGrid.x)+q)/vec2(uGrid);gl_Position=vec4(c*2.-1.,0,1);}`;
export const signAvgFS = `
#include <frame>
#include <util>
uniform sampler2D uNoise;
${adComp}
flat in int vId;in vec2 vQ;out vec4 o;void main(){vec4 s0=SG(0,vId*2);vec4 s1=SG(1,vId*2);vec3 c=signAt(vId,vQ,vec2(.125,0),vec2(0,.125),s0.x/s0.y);o=vec4(s1.z==1.?vec3(0):c*s0.w,1.);}`;
