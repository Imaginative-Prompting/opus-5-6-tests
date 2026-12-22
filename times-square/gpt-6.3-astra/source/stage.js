import {T,Batch,pi,TAU,cos,sin,min,max,clamp,halos,shades,rgb} from './mesh'
import {textures} from './art'
export const world=new T.Scene(),street=new T.Scene(),camera=new T.PerspectiveCamera(66,16/9,.126,1090),mirror=camera.clone()
const renderer=new T.WebGLRenderer({canvas:document.querySelector('canvas'),antialias:false,alpha:false,powerPreference:'high-performance',stencil:false})
renderer.autoClear=false;renderer.info.autoReset=false
const rt=(s=1,depth=false)=>new T.WebGLRenderTarget(1,1,{depthBuffer:depth,samples:s>1?s:0})
let main=rt(1,true),water=rt(1,true),bright=rt(),wide=rt(),soft=rt(),blur=rt()
const rearTarget=rt(1,true),rearView=new T.PerspectiveCamera(24,3.88,.14,172)
rearTarget.setSize(420,108)
let lastRear=-1
export const U={rear:{value:null},gala:{value:-1},count:{value:new T.Vector4()},greet:{value:new T.Vector4()},time:{value:0},phase:{value:0},tex:{value:water.texture},size:{value:new T.Vector2(1,1)},car:{value:new T.Vector4(0,-999,0,0)},...Object.fromEntries(['grain','towers','sheets'].map(k=>[k,{value:null}]))}
const pre=`precision highp float;
precision highp sampler2DArray;
uniform vec3 cameraPosition;
uniform float time,phase,gala;
uniform vec4 count,greet;
uniform vec2 size;
uniform vec4 car;
uniform mat4 viewMatrix,projectionMatrix;
uniform sampler2D sheets,grain,tex;
#ifdef CABIN
uniform sampler2D rear;
#endif
uniform sampler2DArray towers;
mat2 rot(float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c);}
float sat(float x){return clamp(x,0.,1.);}
float hash(vec2 p){vec3 a=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973));a+=dot(a,a.yzx+33.33);return fract((a.x+a.y)*a.z);}
float litSignal(float type){
 float p=mod(phase-(floor(type/20.)-2.)*5.7,36.);
 float a=mod(type,10.);
 bool east=mod(type,20.)>=10.;
 bool green=east?p>=23.&&p<33.:p<19.;
 bool amber=east?p>=33.&&p<35.:p>=19.&&p<21.;
 bool walk=east?p<14.:p>=23.&&p<29.;
 bool end=east?p>=14.&&p<20.:p>=29.&&p<34.;
 bool yes=a<.5?green:a<1.5?amber:a<2.5?(!green&&!amber):a<3.5?walk:(!walk&&(!end||fract(time*1.6)<.6));
 return yes?1.:0.;
}
`
const attributes=`in vec3 position,normal,col;
in vec2 uv;
in vec4 spec,rect;
in float bone;
#ifdef MOVING
in vec4 motion,details,paint,extra;
#endif
`
const vary=`varying vec3 P,N,C;
varying vec2 V;
flat varying vec4 S,R;
`
const vert=pre+attributes+vary.replaceAll('varying','out')+`
void main(){
 P=position;N=normal;C=col;V=uv;S=spec;R=rect;
 #ifdef MOVING
 float b=bone;
 #ifdef PERSON
 float walk=details.x,stepSize=details.y,idle=details.z,body=details.w;
 bool cycling=stepSize< -1.5;bool seated=stepSize<0.&&!cycling;stepSize=max(0.,stepSize);
 if(S.w==1.)C=paint.rgb;
 if(S.w==2.)C=extra.rgb;
 if(S.w==3.)C*=paint.a;
 if(S.w==4.)C*=max(.23,extra.a);
 P.x*=mod(body,4.);
 float sway=sin(walk)*stepSize;
 float breath=sin(time*1.66+idle);
 if(b>=1.&&b<5.){
   float t=walk+(b>2.?3.14159:0.);
   float swing=sin(t);
   float knee=(.096+.96*pow(max(0.,cos(t)),1.5))*stepSize;
   if(seated)knee=1.64;
   float hip=seated?-1.913:-swing*.378*stepSize-.483*knee;
   if(cycling){
     vec2 foot=vec2(.535-.17*cos(t),.056+.17*sin(t));
     float length2=dot(foot,foot);
     knee=acos(clamp((length2-.43*.43-.37*.37)/(.86*.37),-.999,.999));
     hip=-atan(foot.y,foot.x)-atan(.37*sin(knee),.43+.37*cos(knee));
   }
   if(b==2.||b==4.){
    if(!seated){
     float ankle=-(hip+knee)*(1.-smoothstep(.14,.195,P.y))*(.94-.48*max(0.,cos(t)));
     P.yz=rot(-ankle)*(P.yz-vec2(.12,0.))+vec2(.12,0.);
     N.yz=rot(-ankle)*N.yz;
    }
    P.yz=rot(-knee)*(P.yz-vec2(.49,0.))+vec2(.49,0.);
    N.yz=rot(-knee)*N.yz;
   }
   P.yz=rot(-hip)*(P.yz-vec2(.92,0.))+vec2(.92,0.);
   N.yz=rot(-hip)*N.yz;
 }else{
   if(b==5.||b==6.){
     float arm=(b==5.?1.:-1.)*sway*.304+breath*.034;
     if(seated)arm=-.667+.05*breath;
     if(cycling)arm=-.742;
     if(!cycling&&gala>0.&&mod(idle,3.)<1.64){
      float wave=smoothstep(5.,9.7,gala)*(1.-smoothstep(14.,17.,gala));
      arm-=wave*(2.59+.44*sin(4.*time+idle));
    }
    P.yz=rot(-arm)*(P.yz-vec2(1.39,0.))+vec2(1.39,0.);
     N.yz=rot(-arm)*N.yz;
   }
   float twist=.084*sway+.047*breath;
   if(b==7.)twist+=sin(idle+time*.88)*.33;
   P.xz=rot(twist)*P.xz;N.xz=rot(twist)*N.xz;
   P.y+=.006*breath;
 }
 P.x+=.036*sway*smoothstep(.05,.95,P.y);
 P.y-=(.028*(1.-cos(2.*walk))+.004)*stepSize*stepSize;
 P.z+=.06*stepSize*smoothstep(1.,1.82,P.y);
 if(cycling){
    if(b<1.||b>=5.){
      P.yz=rot(-.245)*(P.yz-vec2(.92,0.))+vec2(.92,0.);
      N.yz=rot(-.245)*N.yz;
    }
    P.y+=.048;
 }
 if(seated){
   if(b<1.||b>=5.)P.z+=(P.y-1.2)*.134;
   P.y-=.767;
 }
 P*=motion.w;
 P.y+=floor(body*.25)*.01;
 if(gala>8.5&&stepSize<.1&&!seated&&!cycling&&idle>31.)
   P.y+=.226*pow(max(0.,sin(9.*gala+idle)),.8)*smoothstep(8.5,10.,gala)*(1.-smoothstep(12.,14.,gala));
 #else
 #ifdef CABIN
 if(S.w==1.)C=paint.rgb;
 if(b>0.){
   vec2 center=vec2(.36,.89);
   float a=details.x;
   if(b>2.){
     center=vec2(b>3.?.446:.274,.938);
     a=2.19-(b>3.?details.y:details.z);
   }
   P.xy=rot(a)*(P.xy-center)+center;N.xy=rot(a)*N.xy;
 }
 #else
 if(S.w==1.)C=paint.rgb;
 if(S.w==2.)S.y*=.45+details.y;
 if(S.z==8.)S.w=details.z;
 if(b!=0.){
   float axle=sign(b);
   P.yz=rot(-details.x)*(P.yz-vec2(.345,axle*1.46))+vec2(.345,axle*1.46);
   N.yz=rot(-details.x)*N.yz;
 }
 #endif
 #endif
 P.xz=rot(motion.z)*P.xz+motion.xy;
 N.xz=rot(motion.z)*N.xz;
 P.y+=details.w<0.?-details.w:0.;
 #endif
 if(gala>=0.&&S.x==1.&&S.w==9.){
   P.y-=11.*min(1.,gala*.1);
   S.y+=.46+.4*sin(time*9.+P.x);
 }
 if(S.x==7.){S.y*=.055+.945*litSignal(S.z);}
 if(S.x==8.){P.y+=sin(P.x*3.+time*2.+P.z)*.14*uv.x;P.z+=sin(P.x*2.+P.y+time*2.)*.38*uv.x;}
 gl_Position=projectionMatrix*viewMatrix*vec4(P,1.);
}`
const frag=pre+vary.replaceAll('varying','in')+`
out vec4 pixel;
vec3 env(vec3 r,vec3 p){
 float a=atan(r.z,r.x)*.63662+p.z*.004;
 vec2 tc=vec2(a,r.y*.65);
 float w=texture(grain,tc*.43).g;
 vec3 e=texture(towers,vec3(tc.x*1.7,-r.y*2.,2.)).rgb;
 vec3 l=vec3(.55,.24,.23)*(.6+.55*sin(a*14.+.6*time));
 l+=vec3(.18,.35,.67)*(.6+.55*cos(a*8.7-.35*time));
 e+=l*(.35+.78*w)*smoothstep(.0,.07,r.y)*(1.-smoothstep(.34,.9,r.y));
 return mix(vec3(.095,.082,.11),mix(e,vec3(.28,.41,.66),smoothstep(.36,.92,r.y)),smoothstep(-.16,.0,r.y));
}
vec3 studio(vec3 n,vec3 p){
 float t=sin(p.z*.105+sin(time*.45)+n.x*1.41+p.x*.04);
 float i=smoothstep(-.65,.83,n.y);
 vec3 k=mix(vec3(.205,.16,.24),vec3(.68,.75,.92),i);
 k+=vec3(.43,.20,.18)*(.6+.4*t)*max(.0,.92*n.x+.32*n.y);
 k+=vec3(.22,.23,.39)*(.6-.4*t)*max(.0,-.94*n.x+.27*n.y);
 k+=vec3(.29,.15,.105)*sat(sin(.207*p.z+p.x*.04)+.35)*(.4+.6*n.y);
 return k;
}
vec3 video(vec2 uv){
 vec2 q=uv;
 float a=S.z,t=time*.52+fract(S.w)*41.;
 float progress=0.,light=0.;
 if(a==8.){q.x=(.03+q.x*.94+S.w)/12.;a=0.;}
 vec4 sheet=R;
 if(gala>=0.&&gala<18.&&((a>.5&&a<3.9)||(a>9.&&a<11.))){
   float aspect=R.z/R.w;
   vec2 q=uv;
   bool finalCard=gala>=10.;
   if(finalCard){
    q.y=fract(uv.y*max(1.,floor(.65/aspect)));
    q.x=fract(uv.x*max(1.,floor(aspect*.75)));
   }else{
    q.x=fract(uv.x*max(1.,floor(aspect*1.36)));
   }
   q=(q-.5)*(.883+.08*fract(gala))+.5;
   vec4 loc=finalCard?greet:count;
   if(!finalCard)q.x=(q.x+floor(gala))*.1;
   vec3 ad=texture(sheets,loc.xy+q*loc.zw).rgb;
   float fade=smoothstep(.0,.36,gala)*(1.-smoothstep(17.2,18.,gala));
   vec3 band=.5+.5*cos(vec3(4.9,1.8,3.9)+uv.y*5.+gala*4.+S.w);
   ad+=band*.31*(.5+.5*cos((uv.x+uv.y)*5.+time));
   ad*=1.165+.36*pow(1.-fract(gala),7.);
   return mix(texture(sheets,R.xy+uv*R.zw).rgb*S.y,ad,fade);
 }
 if(a>9.){
    float seed=fract(S.w);
    float clock=mod(time*(.93+.25*seed)+6.*seed,20.);
    float line=uv.x*.57+uv.y*.48;
    progress=smoothstep(9.0,9.74,clock-.6*line)-smoothstep(18.67,19.29,clock-.6*line);
    light=pow(4.*progress*(1.-progress),3.);
    if(progress>.5)sheet=vec4(C,floor(S.w)/4096.);
    if(a>10.5)q.y+=.014*sin(14.*q.x+t);
    a=1.;
 }
 float flick=0.;
 if(a>0.){
   if(a<1.5){
    float s=.944+.055*cos(.71*t)-.09*light;
    q=(q-.5)*s+.5;
    q.x+=.35*(1.-s)*sin(t);
   }else if(a<2.5){
    q.x=fract(q.x+t*.107);
   }else if(a<3.5){
    float prog=smoothstep(.0,.18,fract(t*.121));
    q.x+=.08*(1.-prog);
    q=clamp(q,vec2(0.),vec2(1.));
   }else if(a<4.5){
    q.y=fract(q.y-.133*t);
   }else if(a<5.5){
    q=vec2(1.-q.y,q.x);
   }
   flick=pow(max(0.,cos(3.14159*(q.x+q.y*.26)-t*1.6)),34.)*.15;
 }
 vec3 c=textureGrad(sheets,sheet.xy+clamp(q,vec2(.0001),vec2(.9999))*sheet.zw,dFdx(uv)*sheet.zw*vec2(S.z==8.?.0833:1.,1.),dFdy(uv)*sheet.zw*vec2(S.z==8.?.0833:1.,1.)).rgb;
 c=mix(c,vec3(.94,.93,1.),light);
 if(a>0.){
   vec2 uv2=vec2(R.z*1870.,R.w*1840.)*uv;
   float amp=1.-smoothstep(.17,.65,max(fwidth(uv2.x),fwidth(uv2.y)));
   vec2 dotgrid=cos(uv2*6.283);
   c*=1.+amp*(dotgrid.x+dotgrid.y)*.083;
   c+=flick*vec3(.77,.84,1.);
   c*=vec3(.995,.984,1.)*(.97+.03*sin(t));
   c*=.963+.037*smoothstep(.0,.013,min(min(uv.x,uv.y),1.-max(uv.x,uv.y)));
   c+=.016*vec3(.5,.6,1.);
 }
 return c*S.y;
}
vec3 ground(vec3 p,vec3 view,float dist){
 bool road=S.z<.5;
 vec4 a=texture(grain,p.xz*.067);
 vec4 b=texture(grain,p.zx*.245);
 vec4 d=texture(grain,p.xz*.41);
 float grainy=d.r+b.r-1.;
 float f=road?.0:.6;
 vec2 tile=road?p.xz*.12:vec2(dot(p.xz,vec2(.993,-.118)),dot(p.xz,vec2(.118,.993)))*vec2(.78,1.67);
 vec2 u=abs(fract(tile)-.5);
 vec2 seam=1.-smoothstep(vec2(.0),max(fwidth(tile)*.9,vec2(.006,.012)),.5-u);
 float join=max(seam.x,seam.y)*sat(1.-dist*.008);
 float stone=hash(floor(tile));
 float spots=smoothstep(.26,.78,.65*a.g+.26*b.b+.09*d.g);
 vec3 c=C*(.79+.21*stone+grainy*.165+(a.b-.5)*.25+(b.g-.5)*.24);
 c*=road?vec3(.79,.845,.98):mix(vec3(.81,.78,.91),vec3(1.,.78,.71),sin(p.z*.11)*.5+.5);
 if(!road)c*=1.-.49*join;
 else{
   float tracks=abs(fract((p.x+9.55)/3.56)-.5);
   c*=1.-.19*(1.-smoothstep(.044,.112,abs(tracks-.229)))*step(abs(p.x+9.6),8.);
 }
 vec2 r=gl_FragCoord.xy/size;r.y=1.-r.y;
 float roughness=(road?.069:.048)*(.32+.68*spots)/(1.+dist*.022);
 r+=vec2((b.g-.5)*.35+(a.g-.5)*.25+.22*grainy,(b.g-.5)*1.27+(d.r-.5)*.35+.59*grainy+(a.g-.5)*.67)*roughness;
 if(!road)r.y+=(stone-.5)*.008;
 vec2 jitter=vec2(.065,1.)*roughness*(.04+.18*spots);
 vec3 ref=texture(tex,r).rgb*.4;
 ref+=(texture(tex,r+jitter).rgb+texture(tex,r-jitter).rgb)*.3;
 float fresnel=.31+.66*pow(1.-max(.0,view.y),2.);
 float power=(road?.736:.64)*fresnel*(.45+.55*(1.-spots));
 power*=1.+.45*grainy;
 if(!road)power*=1.-.52*join;
 if(S.z>1.5)power*=.56;
 vec2 rel=rot(-car.z)*(p.xz-car.xy);
 float lamp=1.-smoothstep(.8,max(1.,2.6+rel.y*.28),abs(rel.x));
 c+=vec3(.43,.43,.37)*max(0.,lamp)*smoothstep(2.,4.,rel.y)*(1.-smoothstep(4.,16.,rel.y));
 float curbside=abs(abs(p.x+9.55)-7.5);
 float patches=texture(grain,p.xz*.025).b;
 c*=.864+.24*patches;
 c*=.81+.19*smoothstep(.0,.35,curbside);
 if(!road){
    float line=step(.4,fract(p.x*4.))*step(.74,fract(p.z*9.));
    c*=1.-line*.11;
 }
 return c*(1.-power*.58)+ref*(2.*power);
}
void main(){
 vec3 eye=cameraPosition-P;
 float dist=length(eye);vec3 view=eye/dist,n=normalize(N);
 if(dot(view,n)<0.)n=-n;
 float fres=1.-max(0.,dot(view,n));
 vec3 c=C;
 float m=S.x;
 if(m==4.){
   vec3 tc=vec3(V.x,-V.y,S.z);
   if(S.z==6.){
     float side=dot(vec2(n.z,-n.x),view.xz);
     tc.x+=side*.158;
     tc.y+=view.y*.071;
   }
   vec3 layer=texture(towers,tc).rgb;
   float l=P.y*.017;
   c=layer*C*S.y;
   float ao=.56+.44*smoothstep(0.,13.,P.y);
   c*=ao;
   if(S.z==6.){
    float b=hash(vec2(floor(P.x*.149),floor(P.z*.149)));
    float mx=fract(V.x*6.);
    float glint=1.-smoothstep(.49,.499,abs(mx-.5));
    c*=vec3(1.11,.948,.861);
    c+=env(reflect(-view,n),P)*(.134+fres*.54);
    c+=vec3(.043,.03,.06)*(1.-mx)*glint;
    c*=.54+.46*smoothstep(.0,1.48,P.y);
   }else{
    float h=texture(grain,vec2(P.x*.007+P.z*.005,.01*P.y)).b;
    c*=vec3(.87,.94,1.)*(.86+.22*h);
    c+=vec3(.075,.128,.18)*smoothstep(30.,190.,P.y)*(.31+fres*.66);
    c+=vec3(.145,.061,.053)*exp(-abs(P.y-21.)*.032)*(.6+.39*sin(.133*P.z+P.x*.07+time*.26))*(.18+h);
   }
 }else if(m==5.||m==8.){
    if(!gl_FrontFacing&&m!=8.)c=vec3(.068,.077,.107);
    else c=video(V);
 }
 else if(m==6.)c=ground(P,view,dist);
 #ifdef CABIN
 else if(m==10.){
   vec2 uv=vec2(1.-V.x,V.y);
   c=texture(rear,uv).rgb*vec3(1.18,1.28,1.36)+vec3(.047,.043,.058);
   c*=1.-.61*dot(uv-.5,uv-.5);
 }
 #endif
 else if(m==1.||m==7.)c=C*S.y;
 else{
    if(m==9.)c*=texture(sheets,R.xy+clamp(V,.005,.995)*R.zw).rgb;
    c*=studio(n,P);
    #ifdef PERSON
    float rim=pow(fres,3.4);
    vec3 glow=mix(vec3(1.,.27,.19),vec3(.31,.6,1.),.5+.5*sin(.13*P.z+time*.67));
    c+=glow*rim*(.155+.23*max(n.y,0.));
    c+=vec3(.093,.062,.038)*max(.0,dot(n,normalize(vec3(.56,.73,-.25))));
    c+=vec3(.044,.034,.068)*max(.0,dot(n,normalize(vec3(-.62,.4,.21))));
    if(S.w==3.||S.x==9.)c*=vec3(1.04,1.08,1.);
    if(S.w==4.)c*=.96+.04*sin(P.y*93.+19.*n.x);
    if(S.w==1.)c*=.97+.03*sin(P.y*71.+9.*n.x);
    #endif
    if(m>1.5){
      vec3 r=reflect(-view,n);
      vec3 e=env(r,P);
      #if defined(MOVING) && !defined(PERSON) && !defined(CABIN)
      float facing=dot(normalize(r.xz+.0001),vec2(.926,.381));
      float lines=abs(fract(P.z*.037+r.z*.295+P.x*.05)-.5);
      float strip=smoothstep(.33,.45,lines)*smoothstep(.02,.14,r.y)*(1.-smoothstep(.45,.7,r.y));
      e+=mix(vec3(.51,.156,.082),vec3(.075,.274,.52),.5+.5*facing)*strip;
      if(m==2.&&S.w==1.)c+=vec3(.091,.087,.1)*smoothstep(.72,.85,P.y);
      #endif
      if(m==2.) c+=e*vec3(.8,.82,.9)*(.29+.65*fres)*S.y;
      if(m==3.) c=c*.5+e*(.375+.65*fres)*S.y;
      c+=vec3(1.,.86,.73)*pow(max(0.,dot(r,normalize(vec3(.57,.6,.42)))),55.)*.44;
    }else{
      c+=vec3(.19,.216,.32)*fres*fres*max(0.,n.y+.28);
      c*=.91+.09*texture(grain,P.xy*.2+P.z*.11).r;
    }
    c*=.67+.33*smoothstep(.05,1.17,P.y);
 }
 vec3 air=mix(vec3(.305,.30,.408),vec3(.146,.225,.404),smoothstep(.07,.64,-view.y));
 float fog=1.-exp(-dist*.00245);
 air+=vec3(.069,.051,.032)*exp(-abs(P.y-3.)*.088);
 c=mix(c,air,fog*(m==5.||m==1.?.74:1.));
 pixel=vec4(c*.5,1.);
}`
const mat=(vs,fs,extra={})=>new T.RawShaderMaterial({glslVersion:T.GLSL3,vertexShader:vs,fragmentShader:fs,uniforms:U,side:T.DoubleSide,...extra})
const solidMat=mat(vert,frag)
let def={cabin:mat(vert,frag,{defines:{MOVING:1,CABIN:1}}),body:mat(vert,frag,{defines:{MOVING:1,PERSON:1}}),car:mat(vert,frag,{defines:{MOVING:1}})}
function add(g,m,s=world,order=0){
 let a=new T.Mesh(g,m);a.matrixAutoUpdate=false;a.renderOrder=order;s.add(a);return a
}
// Bucket by projected surface area. The first ranges contain the large structural faces.
const fixed=[],dynamic=[]
export let economy=false
let frameTotal=0,slowFrames=0,fastFrames=0,settle=0
// Use hysteresis so that passing a busy intersection will not make detail flicker.
// The main scene and UI always retain native resolution at 1920 x 1080.
export function workload(dt,active){
 if(!active||document.hidden||dt<=0||dt>.12)return
 if(settle>0){settle-=dt;return}
 frameTotal++
 if(dt>.0202)slowFrames++
 if(dt<.0185)fastFrames++
 if(frameTotal===150){
   const low=economy?fastFrames<144:slowFrames>42
   if(low!==economy){
     economy=low;settle=7
     const f=economy?.35:.5
     water.setSize(round2(main.width*f),round2(main.height*f))
   }
   slowFrames=frameTotal=fastFrames=0
 }
}
export function bake(b,ground=false){
 let g=b.geom(),a=add(g,solidMat,ground?street:world)
 if(ground)return a
 let ix=g.index.array,p=g.attributes.position.data.array
 let bins=[[],[],[],[],[]]
 for(let j=0;j<ix.length;j+=3){
  let u=ix[j]*20,v=ix[j+1]*20,w=ix[j+2]*20
  let ax=p[v]-p[u],ay=p[v+1]-p[u+1],az=p[v+2]-p[u+2],bx=p[w]-p[u],by=p[w+1]-p[u+1],bz=p[w+2]-p[u+2]
  let a2=(ay*bz-az*by)**2+(az*bx-ax*bz)**2+(ax*by-ay*bx)**2
  let bucket=a2>1.7?0:a2>.025?1:a2>.001?2:a2>.000024?3:4
  if(p[u+11]===7||p[u+11]===1)bucket=Math.min(2,bucket)
  bins[bucket].push(ix[j],ix[j+1],ix[j+2])
 }
 let len=0,ranges=bins.map(list=>{ix.set(list,len);return len+=list.length})
 g.computeBoundingBox();let {min:lo,max:hi}=g.boundingBox
 fixed.push({g,lo,hi,ranges})
 return a
}
function detail(x,z,reflection){
 for(let {g,lo,hi,ranges} of fixed){
  let d=max(lo.x-x,x-hi.x,lo.z-z,z-hi.z,0)
  if(economy)d*=1.43
  let k=reflection?(d>94?0:d>20?1:economy?1:2):(d>246?0:d>125?1:d>61?2:d>26?3:4)
  g.setDrawRange(0,ranges[k])
 }
 for(let {mesh,key} of dynamic)mesh.visible=mesh.geometry.instanceCount>0&&(!reflection||key!=='far'&&key!=='cabin'&&(!economy||key!=='middle'))
}
export function instances(b,count,key){
 let geo=b.geom(true),mesh=add(geo,def[key==='far'||key==='middle'?'body':key],world,1)
 dynamic.push({mesh,key})
 mesh.frustumCulled=false
 let data=new T.InstancedInterleavedBuffer(new Float32Array(count*16),16)
 data.setUsage(T.DynamicDrawUsage)
 for(let [i,k] of ['motion','details','paint','extra'].entries())geo.setAttribute(k,new T.InterleavedBufferAttribute(data,4,4*i))
 return {start(){geo.instanceCount=0},push(a,b,c,d,e,f,g,h,i,j,k,l,m,n,o,p){
   let t=geo.instanceCount++*16,v=data.array
   v[t++]=a;v[t++]=b;v[t++]=c;v[t++]=d;v[t++]=e;v[t++]=f;v[t++]=g;v[t++]=h;v[t++]=i;v[t++]=j;v[t++]=k;v[t++]=l;v[t++]=m;v[t++]=n;v[t++]=o;v[t++]=p
  },end(){data.needsUpdate=true;mesh.visible=geo.instanceCount>0}}
}
function spots(light){
 let g=new T.InstancedBufferGeometry(),q=new T.PlaneGeometry(2,2)
 g.setIndex(q.index);g.setAttribute('position',q.attributes.position)
 let data=new T.InstancedInterleavedBuffer(new Float32Array(4096*8),8)
 data.setUsage(T.DynamicDrawUsage)
 for(let i=0;i<2;i++)g.setAttribute('p'+i,new T.InterleavedBufferAttribute(data,4,i*4))
 let m=mat(pre+`
 in vec3 position;
 in vec4 p0,p1;
 out vec2 coord;
 out vec3 color;
 void main(){
  coord=position.xy;vec4 p=viewMatrix*vec4(p0.xyz,1.);
  #ifdef LIGHT
   p.xy+=position.xy*p1.z;p.z+=min(.45,-p.z*.1);
   color=vec3(p0.w,p1.xy)*.5;
   if(p1.w>0.)color*=litSignal(p1.w-1.);
   color*=smoothstep(.25,1.75,-p.z);
  #else
   p=viewMatrix*vec4(p0.xyz+vec3(1.,0.,0.)*0.,1.);
   vec2 d=rot(p1.y)*(position.xy*vec2(p0.w,p1.x));
   p+=viewMatrix*vec4(d.x,0.,d.y,0.);
   color=vec3(p1.z);
  #endif
  gl_Position=projectionMatrix*p;
 }`,pre+`
 in vec2 coord;in vec3 color;out vec4 pixel;
 void main(){float r=dot(coord,coord);
 #ifdef LIGHT
 pixel=vec4(color*(.21*exp(-r*4.4)+.49*exp(-r*37.)+.74*exp(-r*217.)),1.);
 #else
 pixel=vec4(0.,0.,0.,color.x*pow(max(0.,1.-r),2.));
 #endif
 }`,{defines:light?{LIGHT:1}:{},transparent:true,depthWrite:false,blending:light?T.AdditiveBlending:T.NormalBlending})
 let mesh=add(g,m,street,light?4:2);mesh.frustumCulled=false
 g.instanceCount=0
 return {push(x,y,z,r,g1,b,s,q=0){let a=data.array,i=g.instanceCount++*8;a[i++]=x;a[i++]=y;a[i++]=z;a[i++]=r;a[i++]=g1;a[i++]=b;a[i++]=s;a[i]=q},end(){data.needsUpdate=true},reset(){g.instanceCount=0}}
}
export const lights=spots(true),shadow=spots(false)
export function effects(x,z){
 lights.reset();shadow.reset()
 for(let a of halos)if((a[0]-x)**2+(a[2]-z)**2<235**2)lights.push(...a)
 for(let a of shades)if((a[0]-x)**2+(a[2]-z)**2<100**2)shadow.push(...a)
}
const sky=add(new T.BoxGeometry(2,2,2),mat(pre+`
 in vec3 position;out vec3 dir;
 void main(){dir=position;gl_Position=(projectionMatrix*vec4(mat3(viewMatrix)*position,1.)).xyww;}
`,pre+`
 in vec3 dir;out vec4 pixel;
 void main(){
  vec3 v=normalize(dir);
  vec2 q=v.xz/(.15+max(.0,v.y));
  vec4 sky=texture(grain,.19*q+time*.00069);
  float cloud=smoothstep(.22,.95,sky.g*.38+sky.b*.7);
  vec3 c=mix(vec3(.54,.565,.718),vec3(.065,.124,.311),pow(sat(v.y+.01),.38));
  c+=vec3(.12,.105,.15)*cloud;
  c+=vec3(.20,.07,.032)*pow(max(0.,v.z),4.);
  pixel=vec4(c*.5,1.);
 }
`,{depthWrite:false,side:T.BackSide}),world,9)
sky.frustumCulled=false
const screen=new T.Scene(),ortho=new T.OrthographicCamera(-1,1,1,-1,0,1),plane=new T.Mesh(new T.PlaneGeometry(2,2))
plane.frustumCulled=false;screen.add(plane)
function pass(code){
 return mat(`precision highp float;in vec3 position;in vec2 uv;out vec2 u;void main(){u=uv;gl_Position=vec4(position,1.);}`,pre+`
  in vec2 u;uniform sampler2D frame,bloom,shine;
  uniform vec2 delta;out vec4 pixel;
  `+code,{uniforms:{...U,frame:{value:null},bloom:{value:bright.texture},shine:{value:wide.texture},delta:{value:new T.Vector2()}},depthTest:false,depthWrite:false})
}
const filter=pass(`
void main(){
 vec3 c=vec3(0.);
 for(int i=0;i<4;i++){
  vec2 offset=vec2(i%2,i/2)-.5;
  vec3 a=texture(frame,u+offset*2./size).rgb*2.;
  c+=a*smoothstep(.72,1.42,max(max(a.r,a.b),a.g));
 }
 pixel=vec4(c*.19,1.);
}`)
const blurPass=pass(`void main(){
 vec3 v=texture(frame,u).rgb*.227;
 v+=.3162*(texture(frame,u+delta*1.3846).rgb+texture(frame,u-delta*1.3846).rgb);
 v+=.0703*(texture(frame,u+delta*3.2308).rgb+texture(frame,u-delta*3.2308).rgb);
 pixel=vec4(v,1.);
}`)
const finish=pass(`
float lum(vec3 c){return dot(c,vec3(.29,.55,.16));}
void main(){
 vec2 t=1./size;
 vec3 c=texture(frame,u).rgb;
 float n=lum(texture(frame,u+vec2(0.,t.y)).rgb),s=lum(texture(frame,u-vec2(0.,t.y)).rgb);
 float e=lum(texture(frame,u+vec2(t.x,0.)).rgb),w=lum(texture(frame,u-vec2(t.x,0.)).rgb);
 float range=max(max(n,s),max(e,w))-min(min(n,s),min(e,w));
 if(range>.056){
    vec2 v=vec2(n-s,w-e);v=clamp(v/(max(abs(v.x),abs(v.y))+.001),-1.,1.)*t;
    vec3 b=.5*(texture(frame,u+.60*v).rgb+texture(frame,u-.60*v).rgb);
    c=mix(c,b,.56);
 }
 c=c*2.0+texture(bloom,u).rgb*.34+texture(shine,u).rgb*.45;
 c+=vec3(.29,.22,.14)*max(.0,1.-abs(gala-10.18)*3.4);
 c=c*vec3(1.074,1.05,1.065)-vec3(.047,.043,.04);
 c=mix(c,1.-.26*exp(-max(c-.74,vec3(0.))*3.84),step(.74,c));
 c*=1.038-.43*dot(u-.5,u-.5);
 c+=(hash(gl_FragCoord.xy+fract(time)*5.)-.5)*.020;
 pixel=vec4(c,1.);
}`)
function render(target,scene,cam,clear=true){
 renderer.setRenderTarget(target);if(clear)renderer.clear()
 renderer.render(scene,cam)
}
function post(m,out,source,x=0,y=0){
 m.uniforms.frame.value=source.texture;m.uniforms.delta.value.set(x/source.width,y/source.height)
 plane.material=m;render(out,screen,ortho,false)
}
let W,H
function resize(){
 W=innerWidth;H=innerHeight
 let ratio=min(1.25,devicePixelRatio,2160/W,1296/H),w=round2(W*ratio),h=round2(H*ratio)
 renderer.setSize(w,h,false);main.setSize(w,h);water.setSize(round2(w*(economy?.35:.5)),round2(h*(economy?.35:.5)))
 for(let r of [bright,soft])r.setSize(round2(w/4),round2(h/4))
 for(let r of [wide,blur])r.setSize(round2(w/12),round2(h/12))
 U.size.value.set(w,h)
}
function round2(n){return max(2,Math.round(n/2)*2)}
export function init(){
 for(let [k,v] of Object.entries(textures()))U[k].value=v
 resize()
}
export function draw(x,y,z,yaw,pitch,time,fov=65,driver=null){
 if(W!==innerWidth||H!==innerHeight)resize()
 renderer.info.reset()
 U.time.value=time
 lights.end();shadow.end()
 for(let cam of [camera,mirror]){
   let f=cam===camera?1:-1
   cam.fov=fov;cam.aspect=W/H;cam.updateProjectionMatrix()
   cam.position.set(x,y*f,z);cam.rotation.set(pitch*f,yaw+pi,0,'YXZ')
 }
 // The street is an independent layer, excluded from its mirror.
 detail(x,z,true);U.tex.value=null
 // The underside of the horizon does not appear on the street.
 let clip=clamp(.56-Math.tan(pitch)/Math.tan(fov*pi/360)*.5,0,1)
 if(clip>0){
   water.scissorTest=true
   let bottom=Math.floor((1-clip)*water.height)
   water.scissor.set(0,bottom,water.width,water.height-bottom)
   render(water,world,mirror)
 }
 U.tex.value=water.texture
 // Narrow rear view. Reuse the mesh buffers and render a short depth range.
 if(driver&&time-lastRear>1/(economy?20:35)){
   rearView.position.set(driver.x-1.76*sin(driver.a),1.297,driver.z-1.76*cos(driver.a))
   rearView.rotation.set(.022,driver.a,0,'YXZ')
   U.size.value.set(420,108)
   render(rearTarget,world,rearView)
   render(rearTarget,street,rearView,false)
   U.size.value.set(main.width,main.height)
   lastRear=time
 }
 if(!driver)lastRear=-1
 U.rear.value=rearTarget.texture
 detail(x,z,false)
 render(main,world,camera);render(main,street,camera,false)
 post(filter,bright,main)
 post(blurPass,soft,bright,1.35,0);post(blurPass,bright,soft,0,1.35)
 post(blurPass,blur,bright,5.8,0);post(blurPass,wide,blur,0,1.93)
 post(finish,null,main)
 window.stats={...renderer.info.render,x,y,z,yaw,pitch,economy}
}
