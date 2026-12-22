import {T,pi,TAU,sin,cos,rnd,pick,max,abs} from './mesh'
import {posters} from './art'
import {U,lights} from './stage'
const colors=[[1,.49,.087],[1,.87,.42],[.86,.165,.43],[.26,.64,1],[1,.89,.84],[.74,.42,1],[.14,1,.74]]
const common=`precision highp float;
uniform float gala;
uniform mat4 projectionMatrix,viewMatrix;
uniform vec3 cameraPosition;
`
function layer(scene,data,vertex,fragment,additive=false){
 let quad=new T.PlaneGeometry(2,2),g=new T.InstancedBufferGeometry()
 g.index=quad.index;g.setAttribute('position',quad.attributes.position)
 let packed=new T.InstancedInterleavedBuffer(new Float32Array(data),12)
 for(let i=0;i<3;i++)g.setAttribute('a'+i,new T.InterleavedBufferAttribute(packed,4,i*4))
 g.instanceCount=data.length/12
 let mat=new T.RawShaderMaterial({glslVersion:T.GLSL3,uniforms:U,
  vertexShader:common+`
   in vec3 position;
   in vec4 a0,a1,a2;
   out vec3 tint;
   out vec2 coord;
   void main(){coord=position.xy;
   `+vertex+'}',
  fragmentShader:common+`in vec3 tint;in vec2 coord;out vec4 pixel;void main(){`+fragment+'}',
  blending:additive?T.AdditiveBlending:T.NoBlending,transparent:additive,side:T.DoubleSide,depthWrite:!additive})
 let o=new T.Mesh(g,mat)
 o.frustumCulled=false;o.renderOrder=5;o.visible=false;scene.add(o)
 return o
}
let stars,paper,bursts=[]
export function makeShow(scene){
 U.count.value.fromArray(posters.countdown)
 U.greet.value.fromArray(posters.greeting)
 let spray=[],conf=[]
 for(let j=0;j<25;j++){
  let t=(j<2?0:j*.29+rnd(.12)),x=j%2?-23:3,z=j%2?-169:176
  x+=rnd(-10,10)
  let p=[x,rnd(119,158),z],color=pick(colors),size=rnd(29,57)
  bursts.push({p,t,color})
  for(let k=0;k<460;k++){
   let a=rnd(TAU),y=rnd(-1,1),r=Math.sqrt(1-y*y),v=size*rnd(.8,1.15)
   spray.push(...p,t+rnd(.079),v*r*sin(a),v*y,v*r*cos(a),rnd(.61,1.45),...(k%3?color:colors[1]),rnd(3))
  }
 }
 stars=layer(scene,spray,`
 float t=gala-10.-a0.w;
 if(t<0.||t>2.75*a1.w){gl_Position=vec4(2.,2.,2.,1.);return;}
 float u=1.-exp(-1.1*t);
 vec3 x=a0.xyz+u*a1.xyz-vec3(0.,t*t*3.86,0.);
 vec3 v=(1.-u)*a1.xyz-vec3(0.,t*7.72,0.);
 vec4 p=viewMatrix*vec4(x,1.);
 vec2 d=(viewMatrix*vec4(v,0.)).xy;
 vec2 b=normalize(d+vec2(.0001));
 p.xy+=coord.x*vec2(-b.y,b.x)*(.124+.063*a1.w)+b*(coord.y-1.)*(.094+length(d)*.059);
 gl_Position=projectionMatrix*p;
 tint=a2.rgb*(1.14-.75*smoothstep(.34,1.84*a1.w,t))*(.91+.19*cos(18.*t+a2.w*32.))*(1.-smoothstep(1.7,2.75,t/a1.w));`,
 'pixel=vec4(tint*(1.-abs(coord.x))*pow(.5+.5*coord.y,.72),1.);',true)
 for(let i=0;i<25920;i++){
  let z=rnd(-154,211),x=rnd(-21,21)+z*.115-11
  conf.push(x,rnd(13,39),z,rnd(3.5),rnd(-1.44,1.44),rnd(2.3,3.94),rnd(-1.2,1.34),rnd(TAU),...pick(colors),rnd(.72,1.44))
 }
 paper=layer(scene,conf,`
 float t=gala-9.7-a0.w;
 vec3 p=a0.xyz;
 float a=a1.w+t*(1.8+a2.w);
 p.x+=a1.x*t+sin(a)*1.1+.44*sin(.6*p.z+t);
 p.z+=a1.z*t+cos(a*.84);
 p.y+=sin(a*1.7)*.36-a1.y*t;
 if(t<0.||p.y<.12||distance(p,cameraPosition)>82.){gl_Position=vec4(2.,2.,2.,1.);return;}
 float f=t*5.+a1.w;
 vec3 tangent=vec3(cos(f),sin(f),0.);
 vec3 normal=vec3(sin(f)*sin(a),-cos(f)*sin(a),cos(a));
 p+=a2.w*(.068*coord.x*tangent+.031*coord.y*normal);
 gl_Position=projectionMatrix*viewMatrix*vec4(p,1.);
 tint=a2.rgb*(.32+.51*abs(cos(a*2.))+.31*pow(abs(sin(a*2.4)),7.));`,
 'pixel=vec4(tint,1.);')
}
export function celebration(t){
 U.gala.value=t
 stars.visible=t>9.9&&t<22
 paper.visible=t>9&&t<31
 if(t<0)return
 for(let b of bursts){
  let f=t-10-b.t
  if(f>=0&&f<1.06){
   let v=(1.-f)**3
   lights.push(...b.p,b.color[0]*v,b.color[1]*v,b.color[2]*v,70)
  }
 }
 let h=125-11*Math.min(1,t/10)
 lights.push(9,h,184,2,1.21,.34,12+.9*sin(7*t))
}
export function steamPlumes(scene,sources){
 const geometry=new T.PlaneGeometry(1,1)
 const vertexShader=`
  precision highp float;
  uniform float time;
  uniform mat4 projectionMatrix,viewMatrix;
  uniform vec4 vent;
  uniform float delay;
  in vec3 position;
  out vec2 xy;
  out float age;
  void main(){
   xy=position.xy*2.;
   float u=fract(time*.186+delay);
   age=u;
   float r=(.65+u*4.76)*vent.w;
   vec3 p=vent.xyz+vec3(.69*u*sin(vent.x+2.12*time+u),4.55*u*vent.w,1.9*u*u);
   vec4 eye=viewMatrix*vec4(p,1.);
   eye.xy+=position.xy*r;
   gl_Position=projectionMatrix*eye;
  }`
 const fragmentShader=`
  precision highp float;uniform sampler2D grain;uniform float time,delay;
  in vec2 xy;in float age;out vec4 pixel;
  void main(){
   vec4 a=texture(grain,xy*.18+vec2(delay,-.03*time));
   vec4 b=texture(grain,xy*.43+vec2(.013*time,-delay));
   float m=max(0.,1.-length(xy)+(a.g-.5)*.39);
   float op=smoothstep(.0,.19,age)*(1.-smoothstep(.23,1.,age));
   float alpha=smoothstep(.22,.82,a.b*.56+a.g*.37+b.g*.33)*m*op*.224;
   pixel=vec4(.43,.391,.425,alpha);
  }`
 // Six overlapping billows per vent. Pack the offsets as instance attributes.
 let data=[]
 for(let s of sources)for(let i=0;i<6;i++)data.push(...s,i/6)
 let m=new T.RawShaderMaterial({glslVersion:T.GLSL3,uniforms:U,vertexShader:vertexShader.replace('uniform vec4 vent','in vec4 vent').replace('uniform float delay','in float dt;out float delay').replace('xy=position.xy','delay=dt;xy=position.xy'),fragmentShader:fragmentShader.replace('uniform float time,delay','uniform float time;in float delay'),transparent:true,depthWrite:false})
 let q=new T.InstancedBufferGeometry(),buf=new T.InstancedInterleavedBuffer(new Float32Array(data),5)
 q.index=geometry.index;q.setAttribute('position',geometry.attributes.position)
 q.setAttribute('vent',new T.InterleavedBufferAttribute(buf,4,0));q.setAttribute('dt',new T.InterleavedBufferAttribute(buf,1,4))
 q.instanceCount=data.length/5
 let o=new T.Mesh(q,m);o.frustumCulled=false;o.renderOrder=3;scene.add(o)
}
