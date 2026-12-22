import * as T from 'three';
export {T}
export const pi=Math.PI, Q=pi/2, TAU=pi*2, {sqrt,sin,cos,floor,round,atan2,abs,max,min,hypot}=Math;
let seed=738283
export const rnd=(a=1,b)=>b===undefined?((seed=Math.imul(1664525,seed)+1013904223>>>0)/4294967296)*a:a+rnd()*(b-a);
export const pick=a=>a[floor(rnd(a.length))], clamp=(v,a=0,b=1)=>max(a,min(v,b))
export function rgb(c){
 if(Array.isArray(c))return c
 if(typeof c==='string')c=parseInt(c.replace('#',''),16)
 return [(c>>16)/255,(c>>8&255)/255,(c&255)/255]
}
export const tint=(c,g)=>rgb(c).map(k=>k*g)
export const lit=(c,g=1.35)=>({c,m:1,g}),metal=(c=0x8897a6,g=1)=>({c,m:2,g})
export const glass=(c=0x152131,g=1)=>({c,m:3,g})
export const decal=(t,g=1.3,a=0,b=0)=>({t,m:5,g,a,b})
export const paving=(c,m=0,g=1)=>({c,m:6,g,a:m})
export class Batch{
 constructor(){this.v=[];this.i=[];this.joint=0;this.tag=0}
 geom(instance=false){
  let g=instance?new T.InstancedBufferGeometry:new T.BufferGeometry,d=new T.InterleavedBuffer(new Float32Array(this.v),20)
  for(let [key,n,o] of [['position',3,0],['normal',3,3],['col',3,6],['uv',2,9],['spec',4,11],['rect',4,15],['bone',1,19]])g.setAttribute(key,new T.InterleavedBufferAttribute(d,n,o))
  g.setIndex(this.i)
  this.v=[];this.i=[]
  return g
 }
 face(pts,mat,uv,ns){
  let i=this.v.length/20,n=pts.length
  if(!ns){
   let a=pts[0],b=pts[1],c=pts[2],u=b[0]-a[0],v=b[1]-a[1],w=b[2]-a[2],x=c[0]-a[0],y=c[1]-a[1],z=c[2]-a[2]
   let nx=v*z-w*y,ny=w*x-u*z,nz=u*y-v*x,l=hypot(nx,ny,nz)||1
   ns=[nx/l,ny/l,nz/l]
  }
  let c=rgb(mat.c??mat),m=mat.m||0,g=mat.g??1,r=mat.t||[0,0,0,0],a=mat.a||0,b=mat.b||this.tag
  for(let k=0;k<n;k++){
   let p=pts[k],normal=Array.isArray(ns[0])?ns[k]:ns
   let s=uv?uv[k*2]:(k===1||k===2?1:0),t=uv?uv[k*2+1]:(k<2?0:1)
   this.v.push(p[0],p[1],p[2],normal[0],normal[1],normal[2],c[0],c[1],c[2],s,t,m,g,a,b,r[0],r[1],r[2],r[3],this.joint)
   if(k>=2)this.i.push(i,i+k-1,i+k)
  }
 }
}
export let batch=new Batch
export function use(b){batch=b}
let tx=0,ty=0,tz=0,cc=1,ss=0,angle=0
export function at(x,z,r,fn,y=0){
 let a=angle,b=tx,c=tz,d=ty
 tx+=cc*x+ss*z;tz+=cc*z-ss*x;ty+=y;angle+=r;cc=cos(angle);ss=sin(angle)
 fn()
 angle=a;tx=b;tz=c;ty=d;cc=cos(a);ss=sin(a)
}
export function pos(x,y,z){return [tx+x*cc+z*ss,y+ty,tz+z*cc-x*ss]}
export function vec(x,y,z){return [x*cc+z*ss,y,z*cc-x*ss]}
export const face=(pts,m,uv,ns)=>batch.face(pts.map(p=>pos(...p)),m,uv,ns&&ns.map(n=>vec(...n)))
export function wall(x,y,z,w,h,m,u=0,v=0,uw=1,vh=1){
 let l=x-w/2,r=x+w/2,t=y+h/2,b=y-h/2
 batch.face([pos(l,b,z),pos(r,b,z),pos(r,t,z),pos(l,t,z)],m,[u,v,u+uw,v,u+uw,v+vh,u,v+vh],[ss,0,cc])
}
export function flat(x,y,z,w,d,m){
 let l=x-w/2,r=x+w/2,f=z+d/2,b=z-d/2
 batch.face([pos(l,y,f),pos(r,y,f),pos(r,y,b),pos(l,y,b)],m,null,[0,1,0])
}
export function box(x,y,z,w,h,d,m,open=0){
 let l=x-w/2,r=x+w/2,t=y+h/2,b=y-h/2,f=z+d/2,s=z-d/2
 let a=pos(l,b,f),e=pos(r,b,f),i=pos(r,t,f),o=pos(l,t,f),j=pos(l,b,s),k=pos(r,b,s),u=pos(r,t,s),v=pos(l,t,s)
 if(!(open&1))batch.face([a,e,i,o],m,null,[ss,0,cc])
 batch.face([e,k,u,i],m,null,[cc,0,-ss])
 if(!(open&2))batch.face([k,j,v,u],m,null,[-ss,0,-cc])
 batch.face([j,a,o,v],m,null,[-cc,0,ss])
 if(!(open&4))batch.face([o,i,u,v],m,null,[0,1,0])
 if(!(open&8))batch.face([j,k,e,a],m,null,[0,-1,0])
}
export function tube(x,y,z,X,Y,Z,r,m,n=8,r2=r,cap=true){
 let a=new T.Vector3(X-x,Y-y,Z-z).normalize()
 let b=new T.Vector3().crossVectors(a,abs(a.y)>.99?new T.Vector3(0,0,1):new T.Vector3(0,1,0)).normalize(),c=new T.Vector3().crossVectors(a,b)
 let u=[],v=[],q=[]
 for(let i=0;i<n;i++){
  let k=TAU*i/n,s=cos(k),t=sin(k),dx=b.x*s+c.x*t,dy=b.y*s+c.y*t,dz=b.z*s+c.z*t
  u.push(pos(x+dx*r,y+dy*r,z+dz*r));v.push(pos(X+dx*r2,Y+dy*r2,Z+dz*r2));q.push(vec(dx,dy,dz))
 }
 for(let i=0;i<n;i++){let j=(i+1)%n;batch.face([u[i],u[j],v[j],v[i]],m,null,[q[i],q[j],q[j],q[i]])}
 if(cap){batch.face(v,m,null,vec(a.x,a.y,a.z));batch.face(u.reverse(),m,null,vec(-a.x,-a.y,-a.z))}
}
export const cyl=(x,y,z,r,h,m,n=10,r2=r,cap=true)=>tube(x,y-h/2,z,x,y+h/2,z,r,m,n,r2,cap)
export function ball(x,y,z,w,h,d,m,n=10,l=7){
 let p=[],q=[]
 for(let i=0;i<=l;i++){
  let a=pi*(i/l-.5),s=sin(a),c=cos(a),P=[],N=[]
  for(let j=0;j<n;j++){
   let dx=sin(j*TAU/n)*c,dz=cos(j*TAU/n)*c
   P.push(pos(x+w*dx,y+h*s,z+d*dz));N.push(vec(dx,s,dz))
  }
  if(i)for(let j=0;j<n;j++){
   let k=(j+1)%n
   batch.face([p[j],p[k],P[k],P[j]],m,null,[q[j],q[k],N[k],N[j]])
  }
  p=P;q=N
 }
}
export function edge(x,z,X,Z,fn){let dx=X-x,dz=Z-z;at((x+X)/2,(z+Z)/2,atan2(-dz,dx),()=>fn(hypot(dx,dz)))}
export function poly(pts,y,m){let p=pts.map(v=>new T.Vector2(...v));for(let t of T.ShapeUtils.triangulateShape(p,[]))batch.face(t.reverse().map(i=>pos(p[i].x,y,p[i].y)),m,null,[0,1,0])}
export const solids=[], halos=[],shades=[]
export function solid(x,z,w,d,r=0,h=20){let p=pos(x,0,z);solids.push({x:p[0],z:p[2],w:w*.5,d:d*.5,c:cos(angle+r),s:sin(angle+r),h})}
export function glow(x,y,z,c,size,k=1,tag=0){halos.push([...pos(x,y,z),...tint(c,k),size,tag])}
export function shade(x,z,w,d,opacity=.65,y=.146){shades.push([...pos(x,y,z),w,d,angle,opacity])}
