// Surface textures, made on the graphics card at load: 16 tileable materials (colour + height, normal + roughness).
import { gl, program, texture, fbo, fullscreen, mipmap, FSQ } from './gl.js';
export const LAYERS = ['smooth', 'brick', 'limestone', 'concrete', 'panel', 'metal', 'granite', 'terracotta', 'stucco', 'corrugated', 'asphalt', 'paver', 'sidewalk', 'roof', 'wood', 'fabric'];
export const TILE = [2, 1.68, 2.4, 3, 3, 2, 1.6, 2, 2.5, 1.2, 2.2, 1.6, 2.4, 3, 1.6, 0.6];
export const LAYER_SCALE = new Float32Array(TILE.map((t) => 1 / t));
const NOISE = `
uint H(uint x){x^=x>>16u;x*=0x7feb352du;x^=x>>15u;x*=0x846ca68bu;x^=x>>16u;return x;}
float R(ivec2 p,int s){return float(H(uint(p.x)*1597334677u^H(uint(p.y)*3812015801u+uint(s)*2654435761u))>>8u)/16777215.;}
ivec2 md(ivec2 p,int m){return ((p%m)+m)%m;}
float vn(vec2 p,int m,int s){vec2 i=floor(p),f=p-i;f=f*f*f*(f*(f*6.-15.)+10.);ivec2 a=ivec2(i);return mix(mix(R(md(a,m),s),R(md(a+ivec2(1,0),m),s),f.x),mix(R(md(a+ivec2(0,1),m),s),R(md(a+ivec2(1,1),m),s),f.x),f.y);}
float fbm(vec2 u,int m,int s,int n){float a=.5,r=0.,w=0.;for(int i=0;i<n;i++){r+=a*vn(u*float(m),m,s+i);w+=a;a*=.52;m*=2;}return r/w;}
vec3 vor(vec2 p,int m,int s){vec2 i=floor(p),f=p-i;float a=9.,b=9.;vec2 id=vec2(0);for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){ivec2 c=md(ivec2(i)+ivec2(x,y),m);vec2 o=vec2(R(c,s),R(c,s+1));vec2 d=vec2(x,y)+o-f;float q=dot(d,d);if(q<a){b=a;a=q;id=vec2(c);}else if(q<b)b=q;}return vec3(sqrt(a),sqrt(b),R(ivec2(id),s+2));}
`;
const MAT = `
struct Ma{vec3 c;float h;float r;float m;};
Ma mat(int k,vec2 u){Ma o;o.c=vec3(.5);o.h=.5;o.r=.6;o.m=0.;float f1=fbm(u,4,11,5),f2=fbm(u,16,31,4),f3=fbm(u,64,51,3);
 if(k==0){o.c=vec3(.5+.05*(f1-.5)+.03*(f3-.5));o.r=.30+.12*(f2-.5);o.h=.5+.01*f1;}
 else if(k==1){vec2 g=u*vec2(8.,24.);float row=floor(g.y);g.x+=mod(row,2.)*.5;vec2 c=floor(g),f=g-c;c.x=mod(c.x,8.);vec2 e=min(f,1.-f)*vec2(.21,.07);float d=min(e.x,e.y)+(.0016*(f3-.5));float b=smoothstep(.0035,.0065,d);float t=R(ivec2(c),5),t2=R(ivec2(c),6);vec3 bc=vec3(.50)*(.78+.44*t);bc*=mix(vec3(1),vec3(1.12,.94,.84),t2*.7);bc*=.84+.32*f2;if(t>.93)bc*=.62;vec3 mo=vec3(.50,.49,.47)*(.80+.3*f3);o.c=mix(mo,bc,b);o.h=b*.8+.2*f3*b;o.r=mix(.95,.82,b);}
 else if(k==2){vec2 g=u*vec2(2.,4.);float row=floor(g.y);g.x+=mod(row,2.)*.5;vec2 c=floor(g),f=g-c;c.x=mod(c.x,2.);vec2 e=min(f,1.-f)*vec2(1.2,.6);float d=min(e.x,e.y);float b=smoothstep(.003,.008,d);float t=R(ivec2(c),8);o.c=vec3(.52,.505,.485)*(.93+.12*t)*(.86+.28*f1)*(.94+.12*f3);o.c*=mix(.66,1.,b);o.h=b*.9+.1*f2;o.r=.8;}
 else if(k==3){vec3 v=vor(u*40.,40,3);o.c=vec3(.5)*(.82+.36*f1)*(.93+.14*f3);float pit=smoothstep(.10,.03,v.x)*step(.8,v.z);o.c*=1.-.35*pit;o.h=.7-.4*pit+.1*f3;o.r=.88;}
 else if(k==4){vec2 g=u*2.;vec2 f=fract(g);vec2 e=min(f,1.-f)*1.5;float d=min(e.x,e.y);float b=smoothstep(.006,.014,d);float t=R(ivec2(mod(floor(g),2.)),4);o.c=vec3(.5)*(.95+.1*t)*(.9+.2*f1);o.c*=mix(.42,1.,b);o.h=b;o.r=.62+.1*f2;}
 else if(k==5){float br=vn(vec2(u.x*8.,u.y*256.),256,3);o.c=vec3(.5)*(.95+.1*f1);o.h=.5+.03*br;o.r=.36+.16*br+.1*(f2-.5);}
 else if(k==6){vec3 v=vor(u*90.,90,2),w=vor(u*150.,150,7);float s=v.z;vec3 c=mix(vec3(.36),vec3(.62),s);c=mix(c,vec3(.22),step(.8,w.z)*.7);c=mix(c,vec3(.86,.84,.80),step(.93,w.z)*.6);o.c=c*(.9+.2*f1);o.h=.5+.1*v.x;o.r=.42;}
 else if(k==7){vec2 g=u*vec2(4.,6.);vec2 c=floor(g),f=g-c;vec2 e=min(f,1.-f)*vec2(.5,.333);float d=min(e.x,e.y);float b=smoothstep(.002,.006,d);float t=R(ivec2(c),9);o.c=vec3(.52,.5,.47)*(.88+.22*t)*(.88+.24*f1);o.c*=mix(.6,1.,b);o.h=b*.8+.05*f3;o.r=.58;}
 else if(k==8){o.c=vec3(.5)*(.80+.4*f1)*(.92+.16*f2);float cr=smoothstep(.03,.0,abs(fbm(u+.13,6,71,4)-.5));o.c*=1.-.22*cr*f2;o.h=.5+.3*f3;o.r=.9;}
 else if(k==9){float w=sin(u.x*PI2*16.);o.c=vec3(.5)*(.90+.12*f1)*(.86+.14*w);o.h=.5+.5*w;o.r=.42;}
 else if(k==10){vec3 v=vor(u*110.,110,1),w=vor(u*61.,61,8);float st=smoothstep(.62,.18,v.x);float t=v.z;vec3 c=mix(vec3(.30),mix(vec3(.42),vec3(.74),t*t),st);c*=.80+.36*f1;c=mix(c,c*.72,smoothstep(.45,.75,fbm(u,8,91,4))*.7);
  float ck=abs(fbm(u,3,121,5)-.5);float cr=smoothstep(.011,.002,ck)*smoothstep(.42,.60,fbm(u,2,131,2));c*=1.-.68*cr;o.c=c;o.h=.35+.45*st*(.5+.5*t)-.5*cr;o.r=.86-.1*t;}
 else if(k==11){float ve=smoothstep(.02,.0,abs(fbm(u*vec2(1.,1.)+.31,5,41,5)-.5));float s=fbm(u,24,61,4);o.c=vec3(.5)*(.78+.44*f1)*(.88+.24*s);o.c+=ve*.09;o.h=.5+.25*s+.1*f3;o.r=.62+.2*(s-.5);}
 else if(k==12){vec3 v=vor(u*120.,120,4);o.c=vec3(.50,.495,.48)*(.80+.40*f1)*(.94+.12*v.z);o.c*=1.-.3*smoothstep(.60,.78,fbm(u,5,77,4));float ck=abs(fbm(u,2,151,5)-.5);o.c*=1.-.45*smoothstep(.006,.001,ck)*step(.52,f1);o.h=.5+.15*f3;o.r=.88;}
 else if(k==13){vec3 v=vor(u*70.,70,6);o.c=vec3(.5)*(.72+.5*f1)*(.82+.36*v.z);o.h=v.z*.4;o.r=.95;}
 else if(k==14){float b=floor(u.x*8.);float t=R(ivec2(int(b),3),7);float gr=vn(vec2(u.x*64.,u.y*4.+t*9.),64,5);float f=fract(u.x*8.);float e=smoothstep(.0,.04,min(f,1.-f));o.c=vec3(.56,.48,.38)*(.72+.4*t)*(.8+.4*gr)*mix(.4,1.,e);o.h=e*.8+gr*.1;o.r=.7;}
 else {float a=sin(u.x*PI2*120.)*.5+.5,b=sin(u.y*PI2*120.)*.5+.5;o.c=vec3(.5)*(.90+.10*max(a,b))*(.93+.14*f1);o.h=max(a,b)*.25;o.r=.92;}
 return o;}
`;
export function makeMaterials() {
  const N = 512, d = LAYERS.length, mk = () => texture({ target: gl.TEXTURE_2D_ARRAY, format: gl.RGBA8, w: N, h: N, d, mips: true, wrap: 'repeat', aniso: 8 });
  const alb = mk(), nrm = mk();
  const p = program('materials', FSQ, `#define PI2 6.2831853\nin vec2 vUV;uniform int uK;uniform float uTile;layout(location=0) out vec4 oA;layout(location=1) out vec4 oN;${NOISE}${MAT}
void main(){vec2 e=vec2(1./512.,0.);Ma m=mat(uK,vUV);float hx=mat(uK,fract(vUV+e.xy)).h,hy=mat(uK,fract(vUV+e.yx)).h;float px=uTile/512.;float amp=uK==1?.006:uK==2?.008:uK==3?.004:uK==4?.012:uK==7?.006:uK==9?.02:uK==10?.0045:uK==11?.0035:uK==12?.002:uK==13?.006:uK==14?.004:uK==15?.002:.0012;
 vec3 n=normalize(vec3((m.h-hx)*amp/px,(m.h-hy)*amp/px,1.));oA=vec4(sqrt(clamp(m.c,0.,1.)),m.h);oN=vec4(n.xy*.5+.5,m.r,m.m);}`).use();
  gl.disable(gl.DEPTH_TEST); gl.disable(gl.BLEND); gl.viewport(0, 0, N, N);
  for (let i = 0; i < d; i++) { const f = fbo([alb, nrm], null, { layer: i }); p.set('uK', i).set('uTile', TILE[i]); fullscreen(); gl.deleteFramebuffer(f); }
  mipmap(alb); mipmap(nrm);
  const noise = texture({ format: gl.RGBA8, w: 512, h: 512, mips: true, wrap: 'repeat', aniso: 4 });
  const q = program('noise', FSQ, `in vec2 vUV;out vec4 o;${NOISE}
float st(float x){return clamp((x-.5)*2.1+.5,0.,1.);}void main(){float a=st(fbm(vUV,4,3,7)),b=st(fbm(vUV,8,23,6)),c=st(fbm(vUV,6,43,3)),d=st(fbm(vUV+.05*vec2(fbm(vUV,4,63,3),fbm(vUV,4,73,3)),5,83,6));o=vec4(a,b,c,d);}`).use();
  const f = fbo([noise], null); gl.viewport(0, 0, 512, 512); fullscreen(); gl.deleteFramebuffer(f); mipmap(noise);
  return { alb, nrm, noise };
}
/** falling-rain ripples: a small tiling normal map redrawn while it rains */
export function makeRipples() {
  const t = texture({ format: gl.RGBA8, w: 256, h: 256, mips: true, wrap: 'repeat' }), f = fbo([t], null);
  const p = program('ripples', FSQ, `in vec2 vUV;out vec4 o;uniform float uT;${NOISE}
void main(){vec2 n=vec2(0);for(int l=0;l<3;l++){float s=l==0?6.:l==1?8.:11.;vec2 g=vUV*s;ivec2 c=ivec2(floor(g));for(int y=-1;y<=1;y++)for(int x=-1;x<=1;x++){ivec2 q=md(c+ivec2(x,y),int(s));float ph=R(q,l*9+1);float t=fract(uT*(.75+.4*R(q,l*9+2))+ph);int k=int(floor(uT*(.75+.4*R(q,l*9+2))+ph));vec2 o2=vec2(R(q,l*9+3+k%64),R(q,l*9+4+k%61));vec2 d=vec2(c+ivec2(x,y))+o2-g;float L=length(d);float r=t*.9;float w=sin((L-r)*34.)*smoothstep(.12,.0,abs(L-r))*(1.-t)*(1.-t);n+=normalize(d+1e-4)*w;}}
o=vec4(clamp(n*.5+.5,0.,1.),0.,1.);}`);
  return { t, draw(time) { gl.disable(gl.DEPTH_TEST); gl.disable(gl.BLEND); gl.bindFramebuffer(gl.FRAMEBUFFER, f); gl.viewport(0, 0, 256, 256); p.use().set('uT', time); fullscreen(); mipmap(t); } };
}
