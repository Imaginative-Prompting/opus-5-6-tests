import { chunks } from '../gl.js';
// Radiance unit: 1.0 is about 100 cd/m2. Everything is multiplied by the exposure before it is stored, and squeezed with a
// reversible curve so that multisampling resolves cleanly next to very bright signs.
chunks.frame = `
layout(std140) uniform Frame{
 mat4 uVP; mat4 uInvVP; mat4 uSunVP; mat4 uDynVP;
 vec4 uCam;      // xyz, time
 vec4 uSun;      // direction to the sun or moon, w = 1 when shadows are drawn
 vec4 uSunCol;   // radiance on a white surface facing it, w = cloud cover
 vec4 uZen;      // sky overhead rgb, w = sky light gain
 vec4 uHor;      // sky at the horizon rgb, w = glow of the city
 vec4 uFog;      // rgb, density per metre
 vec4 uWet;      // wetness 0..1, rain 0..1, snow cover 0..1, wind
 vec4 uRes;      // width height 1/width 1/height
 vec4 uNight;    // darkness 0..1, room light gain, sign gain, lamp gain
 vec4 uPass;     // 0 main 1 mirror 2 probe, exposure, lod bias, near fade
 vec4 uSunDir2;  // true sun direction (for the sky), w = star/moon
 vec4 uMisc;     // confetti, flash, spare, frame index
};
#define uTime uCam.w
#define uExposure uPass.y
`;
chunks.util = `
#define PI 3.14159265
float sat(float x){return clamp(x,0.,1.);} vec3 sat(vec3 x){return clamp(x,0.,1.);}
float lum(vec3 c){return dot(c,vec3(.2126,.7152,.0722));}
uint hu(uint x){x^=x>>16u;x*=0x7feb352du;x^=x>>15u;x*=0x846ca68bu;x^=x>>16u;return x;}
uint hu2(ivec2 p){return hu(uint(p.x)*1597334677u^hu(uint(p.y)*3812015801u));}
vec4 h4(ivec2 p,int s){uint a=hu(hu2(p)+uint(s)*2654435761u);uint b=hu(a+0x9e3779b9u);return vec4(a&0xffffu,a>>16u,b&0xffffu,b>>16u)/65535.;}
float h1(ivec2 p,int s){return float(hu(hu2(p)+uint(s)*2654435761u)>>8u)/16777215.;}
vec3 packC(vec3 c){c*=uExposure;return c/(1.+max(c.r,max(c.g,c.b)));}
vec3 toLin(vec3 c){return c*c;}
vec3 kelvin(float w){return mix(vec3(.86,.94,1.08),vec3(1.18,.86,.52),w);} // 0 cool office, 1 warm lamp
`;
chunks.sky = `
uniform sampler2D uNoise;
vec3 skyBase(vec3 d){ // smooth sky without clouds
 float y=max(d.y,0.);float h=exp(-y*3.6);vec3 c=mix(uZen.rgb,uHor.rgb,h);
 float s=max(dot(d,uSunDir2.xyz),0.);c+=uSunCol.rgb*(pow(s,8.)*.018+pow(s,90.)*.06)*(1.-uSunCol.w*.8);
 return c;}
`;
// reflections: one octahedral map per probe, blurrier per mip, box-corrected to the street canyon
chunks.env = `
uniform sampler2DArray uEnv; uniform vec4 uProbe[10]; uniform vec4 uProbeBox[10]; // xyz | x0,x1,z0,z1
vec2 octUV(vec3 d){d/=abs(d.x)+abs(d.y)+abs(d.z);vec2 p=d.xz;if(d.y<0.)p=(1.-abs(p.yx))*vec2(p.x>=0.?1.:-1.,p.y>=0.?1.:-1.);return p*.4961+.5;}
vec3 envOne(int i,vec3 P,vec3 R,float lod){vec4 b=uProbeBox[i];vec3 c=uProbe[i].xyz;
 vec3 lo=vec3(b.x,-1.,b.z),hi=vec3(b.y,150.,b.w);vec3 p=clamp(P,lo+.3,hi-.3);vec3 t=max((hi-p)/(R+step(abs(R),vec3(1e-4))*1e-3),(lo-p)/(R+step(abs(R),vec3(1e-4))*1e-3));
 float k=min(t.x,min(t.y,t.z));vec3 q=p+R*k-c;return textureLod(uEnv,vec3(octUV(normalize(mix(q,R*length(q),.15))),float(i)),lod).rgb;}
vec3 env(vec3 P,vec3 R,float rough){float lod=rough*5.;int a=0,b=0;float da=1e9,db=1e9;
 for(int i=0;i<10;i++){if(uProbe[i].w<.5)break;vec3 q=uProbe[i].xyz-P;q.y*=.3;float d=dot(q,q);if(d<da){db=da;b=a;da=d;a=i;}else if(d<db){db=d;b=i;}}
 vec3 c=envOne(a,P,R,lod);float w=sat((sqrt(da)/(sqrt(da)+sqrt(db)+1e-3)-.35)/.15);w*=.5;if(w>.01&&db<1e8)c=mix(c,envOne(b,P,R,lod),w);return c;}
`;
chunks.shadow = `
uniform sampler2DShadow uShS; uniform sampler2DShadow uShD;
float shadow(vec3 P,vec3 N){if(uSun.w<.5)return 1.;float nl=dot(N,uSun.xyz);if(nl<=0.)return 0.;
 vec3 p=P+N*(.12+.25*(1.-nl));vec4 s=uSunVP*vec4(p,1.);vec3 q=s.xyz*.5+.5;float r=0.;
 if(all(greaterThan(q,vec3(.001)))&&all(lessThan(q,vec3(.999)))){vec2 t=1./vec2(textureSize(uShS,0));q.z-=.00035;
  r+=texture(uShS,q+vec3(-.7,-.35,0)*t.xyx*1.2);r+=texture(uShS,q+vec3(.35,-.7,0)*t.xyx*1.2);r+=texture(uShS,q+vec3(.7,.35,0)*t.xyx*1.2);r+=texture(uShS,q+vec3(-.35,.7,0)*t.xyx*1.2);r*=.25;}else r=1.;
 #ifndef NO_DYN
 if(r>0.){vec4 d=uDynVP*vec4(P+N*.03,1.);vec3 e=d.xyz*.5+.5;if(all(greaterThan(e,vec3(.002)))&&all(lessThan(e,vec3(.998)))){vec2 t=1./vec2(textureSize(uShD,0));e.z-=.0009;
  float k=texture(uShD,e+vec3(-.7,-.35,0)*t.xyx*1.5)+texture(uShD,e+vec3(.35,-.7,0)*t.xyx*1.5)+texture(uShD,e+vec3(.7,.35,0)*t.xyx*1.5)+texture(uShD,e+vec3(-.35,.7,0)*t.xyx*1.5);r*=k*.25;}}
 #endif
 return r*sat(nl*8.);}
`;
// ambient light for things that move: six directional samples per cell of a coarse grid, stacked in y
chunks.probes = `
uniform sampler3D uPV; uniform vec4 uPV0; uniform vec4 uPV1; // origin, ny | 1/size
vec3 probeE(vec3 P,vec3 N){vec3 q=(P-uPV0.xyz)*uPV1.xyz;q.xz=clamp(q.xz,.002,.998);float ny=uPV0.w;float y=clamp(log2(max(P.y,.3)/.9)*.6732,0.,ny-1.)+.5; // levels at 0.9, 2.5, 7.1, 19.8 m
 vec3 w=N*N;vec3 c=w.x*texture(uPV,vec3(q.x,(y+(N.x>0.?0.:1.)*ny)/(ny*6.),q.z)).rgb;c+=w.y*texture(uPV,vec3(q.x,(y+(N.y>0.?2.:3.)*ny)/(ny*6.),q.z)).rgb;c+=w.z*texture(uPV,vec3(q.x,(y+(N.z>0.?4.:5.)*ny)/(ny*6.),q.z)).rgb;return c;}
`;
chunks.fog = `
vec3 fogged(vec3 c,vec3 P){vec3 d=P-uCam.xyz;float L=length(d);float f=1.-exp(-L*uFog.w*(.35+.65*exp(-max(P.y,0.)*.012)));return mix(c,uFog.rgb,f);}
`;
chunks.brdf = `
vec3 envBRDF(vec3 F0,float r,float nv){vec4 c0=vec4(-1.,-.0275,-.572,.022),c1=vec4(1.,.0425,1.04,-.04);vec4 q=r*c0+c1;float a=min(q.x*q.x,exp2(-9.28*nv))*q.x+q.y;vec2 AB=vec2(-1.04,1.04)*a+q.zw;return F0*AB.x+AB.y;}
float ggx(float nh,float r){float a=r*r;a*=a;float d=nh*nh*(a-1.)+1.;return a/(PI*d*d+1e-6);}
`;
export const VIN = `
layout(location=0) in vec3 aPos;layout(location=1) in vec4 aNrm;layout(location=2) in vec2 aUV;layout(location=3) in vec2 aLM;layout(location=4) in uvec4 aMat;layout(location=5) in vec4 aCol;
`;
// in the mirror pass the world is flipped about the pavement; `h` is the height of the ground the thing stands on
chunks.mirror = `
vec3 mir(vec3 P,float h){if(uPass.x==1.)P.y=2.*h-P.y;return P;}
`;
