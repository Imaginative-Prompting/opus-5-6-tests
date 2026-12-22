import { FSQ } from '../gl.js';
export { FSQ };
// bloom works on real radiance (the squeeze undone); 13-tap down, tent up
export const downFS = `in vec2 vUV;uniform sampler2D uT;uniform vec4 uP;uniform vec2 uSc;out vec4 o; // uP: texel size, first pass flag, knee; uSc: used part of the source
vec3 S(vec2 d){vec3 c=texture(uT,clamp(vUV*uSc+d*uP.xy,vec2(0),uSc-uP.xy)).rgb;if(uP.z>.5){float m=max(c.r,max(c.g,c.b));c/=max(1.-m,.012);c=min(c,vec3(24.));}return c;}
void main(){vec3 a=S(vec2(-2,2)),b=S(vec2(0,2)),c=S(vec2(2,2)),d=S(vec2(-2,0)),e=S(vec2(0)),f=S(vec2(2,0)),g=S(vec2(-2,-2)),h=S(vec2(0,-2)),i=S(vec2(2,-2)),j=S(vec2(-1,1)),k=S(vec2(1,1)),l=S(vec2(-1,-1)),m=S(vec2(1,-1));
 vec3 r=e*.125+(a+c+g+i)*.03125+(b+d+f+h)*.0625+(j+k+l+m)*.125;if(uP.z>.5){float L=max(r.r,max(r.g,r.b));r*=smoothstep(uP.w*.3,uP.w*1.6,L);}o=vec4(r,1.);}`;
export const upFS = `in vec2 vUV;uniform sampler2D uT;uniform vec4 uP;out vec4 o;void main(){vec2 t=uP.xy;vec3 c=texture(uT,vUV).rgb*4.;
 c+=(texture(uT,vUV+vec2(t.x,0)).rgb+texture(uT,vUV-vec2(t.x,0)).rgb+texture(uT,vUV+vec2(0,t.y)).rgb+texture(uT,vUV-vec2(0,t.y)).rgb)*2.;c+=texture(uT,vUV+t).rgb+texture(uT,vUV-t).rgb+texture(uT,vUV+vec2(t.x,-t.y)).rgb+texture(uT,vUV+vec2(-t.x,t.y)).rgb;o=vec4(c/16.*uP.z,1.);}`;
// brightness of the picture in 12 x 8 patches, for the eye
export const eyeFS = `in vec2 vUV;uniform sampler2D uT;uniform vec2 uS;out vec4 o;void main(){float a=0.;for(int y=0;y<5;y++)for(int x=0;x<5;x++){vec3 c=texture(uT,(vUV+(vec2(x,y)-2.)/vec2(60.,40.))*uS).rgb;a+=dot(c,vec3(.25,.6,.15));}o=vec4(sqrt(a/25.));}`;
export const finalFS = `
#include <frame>
in vec2 vUV;uniform sampler2D uT,uB,uDirt;uniform vec4 uG;uniform vec4 uG2;uniform vec4 uSrc;out vec4 o; // uG: bloom, saturation, contrast, vignette | uG2: warmth, sharpen, eye, fade
vec3 un(vec3 c){float m=max(c.r,max(c.g,c.b));return c/max(1.-m,.004);}
// filmic curve that keeps hue in bright signs: half per channel, half on the peak
float cv(float x){x=max(x,0.);const float A=.22,B=.30,C=.10,D=.20,E=.01,F=.30;return ((x*(A*x+C*B)+D*E)/(x*(A*x+B)+D*F))-E/F;}
vec3 tone(vec3 c){float W=cv(9.);vec3 a=vec3(cv(c.r*2.1),cv(c.g*2.1),cv(c.b*2.1))/W;float m=max(c.r,max(c.g,c.b))+1e-5;float t=cv(m*2.1)/W;vec3 b=c/m*t;b=mix(b,vec3(t),smoothstep(.85,1.,t)*.5);return mix(a,b,.55);}
void main(){vec2 uv=vUV;
 vec2 suv=uv*uSrc.xy;vec3 c=texture(uT,suv).rgb;
 if(uG2.y>0.){vec2 t=uSrc.zw;vec3 a=texture(uT,suv+vec2(t.x,0)).rgb,b=texture(uT,suv-vec2(t.x,0)).rgb,d=texture(uT,suv+vec2(0,t.y)).rgb,e=texture(uT,suv-vec2(0,t.y)).rgb;vec3 lo=min(c,min(min(a,b),min(d,e))),hi=max(c,max(max(a,b),max(d,e)));c=clamp(c+(c*4.-a-b-d-e)*uG2.y,lo,hi);}
 c=un(c);c+=texture(uB,uv).rgb*uG.x;c*=uG2.z;
 vec2 q=vUV-.5;c*=1.-uG.w*dot(q,q)*1.7;
 c*=mix(vec3(1),vec3(1.06,1.0,.92),uG2.x);
 c=tone(c);float l=dot(c,vec3(.2126,.7152,.0722));c=mix(vec3(l),c,uG.y);c=pow(max(c,0.),vec3(1./2.2));c=mix(c,c*c*(3.-2.*c),uG.z);
 c*=uG2.w;
 uint n=uint(gl_FragCoord.x)*1973u+uint(gl_FragCoord.y)*9277u+uint(uMisc.w)*26699u;n=(n^(n>>15u))*2246822519u;n^=n>>13u;c+=(float(n&255u)/255.-.5)/255.*1.5;
 o=vec4(c,1.);}`;
