export const skyVS = `
#include <frame>
out vec3 vD;void main(){vec2 p=vec2(float((gl_VertexID<<1)&2),float(gl_VertexID&2))*2.-1.;gl_Position=vec4(p,1.,1.);vec4 a=uInvVP*vec4(p,1.,1.);vD=a.xyz/a.w-uCam.xyz;if(uPass.x==1.)vD.y=-vD.y;}`;
export const skyFS = `
#include <frame>
#include <util>
#include <sky>
in vec3 vD;out vec4 o;
void main(){vec3 d=normalize(vD);if(uPass.x==1.)d.y=abs(d.y);vec3 c=skyBase(d);float cov=uSunCol.w;
 if(d.y>.0){vec2 p=d.xz/(d.y+.12);vec2 dr=vec2(uTime*.0011,uTime*.0004);float n=texture(uNoise,p*.045+dr).r*.55+texture(uNoise,p*.13+dr*1.7).g*.28+texture(uNoise,p*.37+dr*2.3).b*.17;
  float k=smoothstep(.78-cov*.62,.98-cov*.42,n);float th=texture(uNoise,p*.045+dr+uSunDir2.xz*.012).r;float lit=sat(.55+(n-th)*1.6);
  vec3 s=uSunDir2.xyz;float toward=pow(max(dot(d,s),0.),5.);vec3 cl=mix(uHor.rgb*.75+uZen.rgb*.35,uSunCol.rgb*.26+uZen.rgb*.75+uHor.rgb*.3,lit*(1.-cov*.7))+uSunCol.rgb*toward*.22*(1.-k*.6);
  cl+=uHor.rgb*uHor.w*.6;c=mix(c,cl,k*smoothstep(0.,.12,d.y)*(.82+.18*cov));}
 float s=dot(d,uSunDir2.xyz);if(uSunDir2.w<.5){float disc=smoothstep(.99988,.99994,s);c+=uSunCol.rgb*disc*40.*(1.-cov);}
 else{float disc=smoothstep(.99990,.99995,s);c+=vec3(1.0,.97,.9)*disc*2.6*(1.-cov);if(d.y>.1){ivec2 q=ivec2(floor(d.xz/(1.+d.y)*420.));vec4 h=h4(q,3);c+=vec3(h.y*.10)*step(.9985,h.x)*(1.-cov);}}
 c+=uHor.rgb*uHor.w*exp(-max(d.y,0.)*5.);
 o=vec4(packC(c),1.);}`;
