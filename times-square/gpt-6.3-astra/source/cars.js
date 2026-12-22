import {T,Batch,use,at,face,wall,flat,box,cyl,tube,ball,edge,lit,metal,glass,decal,solids,tint,rgb,pi,TAU,Q,cos,sin,atan2,clamp,pick,rnd,abs,max,min,hypot,floor} from './mesh'
import {instances,lights,shadow,U,economy} from './stage'
import {sign,text,paint,fill,posters as A} from './art'
import {ave,flow,rows,floorY,phaseAt} from './street'
const body={c:0xffffff,m:2,g:.96,b:1},rubber=0x16151c,trim=metal(0x111621,.68),chrome=metal(0x858694,1.07),windowMat=glass(0x091426,1.13),white=lit(0xfffded,1.89),red={c:0xff0b05,m:1,g:1.52,b:2},rear=lit(0xffbe34,1.5)
const wheelY=.345
function wheel(b,s,axle,far){
 const n=far?8:16
 b.joint=axle
 let z=axle*1.46
 tube(.73*s,wheelY,z,.968*s,wheelY,z,.339,rubber,n)
 tube(.964*s,wheelY,z,.98*s,wheelY,z,.236,far?metal(0x525366,.62):trim,n)
 if(!far){
  tube(.98*s,wheelY,z,.99*s,wheelY,z,.077,chrome,8)
  for(let i=0;i<8;i++){
   let a=i*TAU/8,c=cos(a),d=sin(a)
   face([[.984*s,.345+.06*c-.025*d,z+.06*d+.025*c],[.984*s,.345+.06*c+.025*d,z+.06*d-.025*c],[.984*s,.345+.23*c+.019*d,z+.23*d-.019*c],[.982*s,.345+.23*c-.019*d,z+.23*d+.019*c]],chrome)
  }
 }
 b.joint=0
}
function outer(suv,taxi,far){
 let b=new Batch;use(b)
 let r=suv?1.685:1.475,back=suv?-2.29:-2.327
 // Loft the coachwork through sections at bumper, wheel centres and beltline.
 let stations=far?[[back,.8,.84],[-2.09,.943,1.025],[1.82,.947,.94],[2.326,.788,.72]]:[[back,.76,.87],[-2.173,.913,1.028],[-1.75,.968,1.04],[-.62,.967,1.03],[.65,.967,.99],[1.59,.953,.963],[2.09,.93,.871],[2.29,.847,.798],[2.335,.754,.709]]
 let last,N
 for(let [z,x,y] of stations){
  let p=[[-x*.89,.18,z],[-x,.378,z],[-x,y-.142,z],[-x*.923,y-.016,z],[0,y+.027,z],[x*.923,y-.016,z],[x,y-.142,z],[x,.378,z],[x*.89,.18,z]]
  let q=z<-2.17?-.455:z>2.28?.423:z>1.7?.17:0
  let normals=[[-.9,-.346,q],[-1,-.066,q],[-1,.071,q],[-.588,.823,q],[0,1,q],[.588,.823,q],[1,.071,q],[1,-.066,q],[.9,-.346,q]]
  if(last)for(let k=0;k<p.length-1;k++)face([last[k],p[k],p[k+1],last[k+1]],body,null,[N[k],normals[k],normals[k+1],N[k+1]])
  N=normals
  if(!last||z===2.335||z===2.326)face(p,body)
  last=p
 }
 box(0,.227,0,1.685,.09,4.44,rubber)
 if(!far){
   box(0,.29,-2.29,1.62,.13,.113,trim)
   box(0,.554,-2.332,.517,.254,.057,trim)
   box(0,.348,-2.31,1.545,.08,.076,body)
   for(let s of [-1,1]){
    tube(s*.818,.272,-2.237,s*.896,.281,-2.127,.023,chrome,5)
    tube(s*.727,.855,-2.291,s*.731,.5,-2.323,.009,0x311525,4)
   }
   box(0,.681,-2.361,.657,.018,.026,chrome)
   box(0,.895,-2.325,1.521,.023,.041,chrome)
   for(let s of [-1,1]){
     tube(s*.59,.201,-2.24,s*.59,.201,-2.378,.07,chrome,10)
     tube(s*.59,.201,-2.382,s*.59,.201,-2.395,.056,0x06060a,10)
     box(s*.681,.43,-2.333,.21,.036,.044,red)
     box(s*.578,.776,-2.34,.319,.031,.02,red)
     tube(s*.741,.836,-2.315,s*.412,.844,-2.363,.009,chrome,5)
   }
   for(let i=0;i<6;i++){
    let z=(suv?-2.11:-1.703)+(suv?.287:.772)*i/7,y=1.015+(r-1.094)*i/7
    tube(-.721,y,z,.721,y,z,.0022,0x3c3335,3)
   }
 }
 let roof=suv?-1.82:-.918,tail=suv?-2.107:-1.69
 let nodes=[[tail,.883,1.015],[roof,.723,r-.079],[roof+.246,.737,r],[.043,.72,r+.018],[.322,.725,r-.058],[1.194,.858,.951]]
 for(let i=1;i<nodes.length;i++){
  let [z0,w0,y0]=nodes[i-1],[z1,w1,y1]=nodes[i]
  if(i===1||i===5){
   let n0=y0-y1,n1=z1-z0
   let n=[[ -.089,n1,n0],[.089,n1,n0],[.121,n1,n0],[-.121,n1,n0]]
   face([[-w0,y0,z0],[w0,y0,z0],[w1,y1,z1],[-w1,y1,z1]],{...windowMat,g:.88},null,n)
  }else face([[-w0,y0,z0],[w0,y0,z0],[w1,y1,z1],[-w1,y1,z1]],body,null,[[-.244,1,-.11],[.244,1,-.11],[.244,1,.03],[-.244,1,.03]])
 }
 for(let s of [-1,1]){
  let pts=nodes.map(([z,w,y])=>[s*w,y,z])
  face(pts,{...windowMat,g:.81},null,pts.map(([x,y,z])=>[s,.291+.2*(y-1),z*.073]))
  let base=[s*.905,.932,1.21],end=[s*.924,1.006,tail]
  face([base,pts[5],pts[0],end],windowMat)
  if(far){
    tube(s*.899,.985,-.22,s*.748,r,-.28,.056,trim,4,.046,false)
    tube(...pts[1],...pts[0],.052,body,4,.058,false)
    tube(...pts[4],...pts[5],.036,body,4,.039,false)
    box(s*.955,.33,0,.031,.04,2.46,trim,12)
    box(s*1.041,1.054,.854,.186,.102,.127,body)
    box(s*.651,.284,-2.267,.437,.11,.091,trim)
  }
  if(!far){
   for(let i=1;i<pts.length;i++)tube(...pts[i-1],...pts[i],i===1?.062:.034,body,5)
   tube(...base,...end,.018,chrome,4)
   let line=-.237
   tube(s*.895,.979,line,s*.746,r-.012,line-.037,.053,trim,5)
   tube(s*.903,.997,roof+.12,s*.745,r-.048,roof,.058,body,5)
   for(let z of [line,-1.169,.94]){
    tube(.973*s,.339,z,.968*s,.948,z-.05,.008,0x1c1413,3)
    if(z<.9)box(.978*s,.806,z+.124,.044,.036,.181,chrome)
   }
   box(.964*s,.28,.05,.057,.052,2.187,trim)
   box(.977*s,1.036,.805,.204,.057,.086,trim)
   ball(1.091*s,1.092,.798,.139,.079,.117,body,7,4)
   box(s*1.103,1.092,.702,.182,.095,.042,windowMat)
   for(let z of [-1.46,1.46]){
    for(let k=0;k<9;k++){
     let a=k*pi/9,j=(k+1)*pi/9
     let x=s*(z<0?.969:.967)
     tube(x,.334+.377*sin(a),z+.377*cos(a),x,.334+.377*sin(j),z+.377*cos(j),.019,suv?trim:body,4,.019,false)
     face([[x,.334+.389*sin(a),z+.389*cos(a)],[x,.334+.389*sin(j),z+.389*cos(j)],[x,.21,z+.389*cos(j)],[x,.21,z+.389*cos(a)]],rubber)
    }
   }
  }
  for(let z of [-1,1])wheel(b,s,z,far)
  // head and tail clusters
  at(s*.658,2.267,s*.405,()=>{
   box(0,.659,0,.492,.172,.093,trim)
   if(!far)tube(-s*.126,.655,.031,-s*.126,.655,.112,.071,white,9)
   box(0,.68,.067,.436,.069,.04,white)
   box(s*.182,.613,.067,.061,.074,.031,rear)
   if(!far)box(0,.369,.05,.225,.045,.094,white)
  })
  at(s*.644,-2.28,pi-s*.416,()=>{
   box(0,.757,0,.483,.192,.063,0x7b0612)
   box(0,.783,.052,.46,.074,.02,red)
   box(-s*.19,.713,.053,.062,.112,.031,red)
  })
  if(taxi){
   at(s*.981,.306,s*Q,()=>wall(0,.607,0,.394,.394,decal(A.cab,.96)))
   at(s*.983,-.67,s*Q,()=>wall(0,.61,0,.46,.15,decal(A.nyc,.91)))
  }
 }
 for(let j of [-1,1])at(0,j<0?back-.014:2.333,j<0?pi:0,()=>{
  box(0,.38,.015,1.48,.112,.034,trim)
  if(j===1){
   box(0,.609,.022,.87,.214,.033,trim)
   if(!far)for(let h=0;h<4;h++)box(0,.528+h*.046,.046,.84,.009,.013,chrome)
  }
  ball(0,j===1?.695:.779,.059,.068,.041,.015,chrome,6,3)
  box(0,j<0?.59:.402,.049,.39,.204,.021,rubber)
  wall(0,j<0?.59:.402,.062,.362,.183,decal(A.plate,.89,8))
  if(j<0)box(0,1.081,-.761,.33,.043,.03,red)
 })
 if(taxi){
  box(0,r+.075,-.31,.52,.121,1.072,trim)
  box(0,r+.278,-.31,.403,.345,1.051,0x26232c)
  for(let s of [-1,1]){
   at(s*.211,-.31,s*Q,()=>wall(0,r+.28,0,1.012,.299,decal(A.nytaxi,1.3)))
   at(0,-.31+s*.532,s>0?0:pi,()=>wall(0,r+.279,0,.38,.249,decal(A.tnum,1.34,8)))
  }
 }else if(!far){
  tube(0,r-.025,-.718,0,r+.143,-.84,.035,trim,6,.007)
  if(suv)for(let s of [-1,1])tube(s*.639,r+.062,0,s*.657,r+.029,-1.61,.033,chrome,6)
 }
 return instances(b,320,'car')
}
function bus(far){
 let b=new Batch;use(b)
 let blue=0x124a96
 box(0,1.73,0,2.42,2.85,10.4,body)
 box(0,.428,0,2.447,.16,10.48,blue)
 box(0,3.24,-.6,2.02,.23,6,0x707381)
 for(let s of [-1,1]){
  at(s*1.226,0,s*Q,()=>{
    wall(0,2.19,0,10.35,1.42,windowMat)
    for(let j=-4.6;j<=4.6;j+=1.3){box(j,2.19,.01,.087,1.44,.042,trim);wall(j+.54,2.68,.014,.83,.06,lit(0xffe8bb,1.2))}
    wall(0,1.34,.011,10.34,.38,blue)
    wall(.08,1.22,.036,4.47,.82,decal(A.marq,1))
    wall(-3.1,1.25,.022,1.08,.3,decal(A.mta))
    if(s<0)for(let k of [4.36,-1.66]){
      box(k,1.672,.035,1.15,2.64,.069,trim)
      for(let j of [-1,1])wall(k+.277*j,1.54,.076,.465,2,windowMat)
    }
  })
  for(let z of [-3.64,3.1]){
   tube(s*1.16,.511,z,s*1.26,.511,z,.505,rubber,far?8:16)
   tube(s*1.26,.511,z,s*1.28,.511,z,.291,chrome,9)
  }
  box(.923*s,.78,5.24,.42,.186,.145,white);box(1.023*s,1.03,-5.24,.246,.52,.13,red)
 }
 box(0,2.02,5.222,2.39,1.77,.07,windowMat)
 box(0,2.06,5.27,.057,1.37,.065,trim)
 wall(0,2.759,5.27,2,.318,decal(A.route,1.63))
 at(0,-5.214,pi,()=>{wall(0,1.97,0,2.1,1.76,decal(A.lion));wall(0,.73,0,.41,.2,decal(A.plate,1,8))})
 return instances(b,40,'car')
}
const colors=[0x131827,0x2f343d,0x999894,0xb4b4bc,0xe1dcd1,0x16171a,0x353b47,0x742130,0x122443,0x0a0e15,0x425467]
const models=[]
export const traffic=[],avenues=[-284,ave,265]
const lanes=[]
let player=null,dashboard,parked=null
function closestRow(z){
 let n=0
 for(let i=1;i<rows.length;i++)if(abs(z-rows[i])<abs(z-rows[n]))n=i
 return n
}
function lane(center,dir,axis,count,length,speed,city){
 let list=[]
 for(let k=0;k<count;k++){
  let type=city&&axis&&k%15===10&&center<-12?4:(rnd()<.46?2:0)+(rnd()<(city?.42:.19)?1:0)
  let t=((k+rnd(.15,.55))/count-.5)*length
  if(type===4&&t*dir>310)type=2
  let car={type,c:rgb(type===4?0xebe8da:type%2?0xffae03:pick(colors)),a:axis?(dir<0?pi:0):dir*Q,x:axis?center:t*dir,z:axis?t*dir:center,t,speed:rnd(.67,1)*speed,desired:speed*rnd(.83,1.11),rot:rnd(5),brake:0,shift:rnd(-.24,.24),len:type===4?5.28:2.4,backup:0}
  car.code=(traffic.length+lanes.length*5)%12;list.push(car);traffic.push(car)
 }
 lanes.push({center,dir,axis,list,length,index:closestRow(center)})
}
// At selected intersections a right turn connects two actual lane queues. A taxi
// commits only on a clear destination lane toward the end of the walk interval.
const turning=[], radius=6.2
function connectors(){
 const south=lanes.find(l=>l.center===-14.53)
 for(let j=1;j<=6;j++){
  let d=flow(j)
  const cross=lanes.find(l=>l.center===rows[j]+d*1.63)
  let src=d<0?south:cross,to=d<0?cross:south
  const A=src.axis?0:Q,x=south.center,z=cross.center
  let link={src,to,k:j,angle:A,ox:x-radius,oz:z-radius,start:(src.axis?z:x)-radius,finish:to.axis?z-radius:-(x-radius)}
  // The eastbound car turns toward increasing z. Both corner arcs share a tangent.
  if(!src.axis){link.oz=z+radius;link.finish=z+radius}
  ;(src.routes??=[]).push(link)
 }
}
function requestTurn(c,lane,phase){
 if(!lane.routes||c.type===4||lane.list.length<(lane.axis?26:14))return
 for(let r of lane.routes){
  let dist=r.start-c.t
  if(dist>12||dist<11.6||c.passed===r)continue
  c.passed=r
  let p=phaseAt(r.k,phase)
  if(lane.axis?(p<8.4||p>14.7):(p<25||p>29.6))continue
  if(r.to.list.length>(lane.axis?25:46)||rnd()>.64)continue
  if(r.to.list.some(q=>abs(q.t-r.finish)<11))continue
  if(turning.some(q=>q.intent===r))continue
  c.intent=r
 }
}
function turnStep(dt){
 for(let i=turning.length-1;i>=0;i--){
  let c=turning[i],r=c.intent
  let t=min(Q,c.arc+dt*4.28/radius),a=r.angle-t
  let X=r.ox+radius*cos(a),Z=r.oz-radius*sin(a)
  if(player&&hypot(player.x-X,player.z-Z)<4)continue
  c.arc=t;c.x=X;c.z=Z;c.a=a;c.rot+=dt*4.28/.345;c.speed=4.28
  c.t=r.start+radius*sin(t)
  if(t>=Q){
    turning.splice(i,1)
    r.src.list.splice(r.src.list.indexOf(c),1)
    c.t=r.finish;c.arc=-1;c.passed=c.intent=null;c.shift=0;c.turning=false
    r.to.list.push(c);r.to.list.sort((a,b)=>a.t-b.t)
  }
 }
}

export function vehicles(){
 paint('cab',140,140,c=>{
  fill('#ffad00');c.beginPath();c.arc(70,70,65,0,TAU);c.fillStyle='#111119';c.fill()
  text('T',70,72,85,'#ffb900',87,'Arial Black')
 })
 A.nyc=sign('NYC TAXI','#ffb500','#101019','Arial Black',3.3,64)
 let serials=['8K47','5N11','7L51','3P68','1C57','9R46','4A88','2D81','8X42','5M99','7W12','6Y74']
 A.plate=paint('plate',1536,68,()=>{
  fill('#ffb21a')
  serials.forEach((s,i)=>{
   let x=i*128+64
   text('NEW YORK',x,9,9,'#252434',81)
   text(s,x,39,38,'#171321',91,'Impact')
  })
 })
 A.nytaxi=sign('BROADWAY  ★  NYC','#141e32','#ffb934','Impact',3.3,80)
 A.tnum=paint('taxiid',1248,68,()=>{fill('#fff7bf');serials.forEach((s,i)=>text(s,i*104+52,35,45,'#161421',88,'bold Arial'))})
 A.route=sign('M7    14 ST  VIA 7 AV','#0b0a0c','#fe8c1a','Menlo',6,72)
 A.mta=sign('MTA   Bus','#103687','#fff','bold Arial',4)
 dashboard=cockpit()
 for(let far of [false,true])models.push([outer(false,false,far),outer(false,true,far),outer(true,false,far),outer(true,true,far),bus(far)])
 for(let x of [-14.53,-10.25,-5.93])lane(x,1,true,36,796,10.3,true)
 for(let x of [-284,265])for(let off of [-5,0,5])lane(x+off,-1,true,16,805,11.6,false)
 for(let i=0;i<rows.length;i++){
  let d=flow(i)
  if(d)for(let k of [-1,1])lane(rows[i]+1.63*k,d,false,i===0||i===8?12:19,757,8.5,false)
  else for(let s of [-1,1])for(let k of [1.86,5.38])lane(rows[i]+k*s,s,false,21,768,10.15,false)
 }
 connectors()
 for(let i=0;i<165;i++)advanceTraffic(1/24,8.4+(i-165)/24,null,true)
}
export function advanceTraffic(dt,phase,walker,first=false){
 turnStep(dt)
 for(let lane of lanes){
  const {center,dir,axis,list,length}=lane
  let sig=phaseAt(lane.index,phase),go=!axis&&sig>=23&&sig<33
  const stop=axis?rows:avenues
  for(let i=0;i<list.length;i++){
   let c=list[i]
   if(c===player||c.parked||c.turning)continue
   if(!c.intent&&!first)requestTurn(c,lane,phase)
   if(c.intent&&c.t>=c.intent.start){
    let r=c.intent
    if(!r.to.list.some(q=>abs(q.t-r.finish)<9)&&(axis?phaseAt(r.k,phase)<18.1:phaseAt(r.k,phase)<32)){
      c.turning=true;c.arc=0;turning.push(c);continue
    }
    c.intent=null
   }
   let v=c.speed,dist=120,lead=20
   if(!go){
    for(let k=0;k<stop.length;k++){
     let line=stop[k]
     if(axis&&phaseAt(k,phase)<19)continue
     let width=axis?(line===245?11.4:8.03):11.79
     let space=line*dir-c.t-c.len-width
     if(space>-.22&&space<dist&&!(v>3.4&&space<v*.37)){dist=space;lead=0}
    }
   }
   let next=list[(i+1)%list.length]
   if(next===player||next.parked)next=list[(i+2)%list.length]
   let gap=next.t-c.t-c.len-next.len
   if(next.t+1<c.t||next===c)gap+=length
   if(gap<dist){dist=gap;lead=next.speed}
   if(player||parked){
    const other=player||parked
    let d=(axis?other.z:other.x)*dir-c.t
    if(d>0&&d<32&&abs((axis?other.x:other.z)-center)<2.21&&d-c.len-2.47<dist){dist=d-c.len-2.47;lead=0}
   }
   if(walker&&abs((axis?walker.x:walker.z)-center)<1.35){
    let d=(axis?walker.z:walker.x)*dir-c.t-c.len
    if(d>-.3&&d<dist){dist=d;lead=0}
   }
   let desired=min(c.desired,Math.sqrt(max(0,lead*lead+6.6*(dist-1.51))),max(0,(dist-1.27)*1.3+lead*.52))
   if(c.intent)desired=min(desired,4.3+max(0,(c.intent.start-c.t-3)*.46))
   c.brake=desired<v-.9||v<.8?1:max(0,c.brake-dt*2.5)
   c.speed=max(0,min(v+2.84*dt,max(v-6.9*dt,desired),(max(0,dist-.68)/dt)))
   c.rot+=c.speed*dt/.345;c.t+=c.speed*dt
   if(c.t>length*.5){c.t-=length;c.passed=c.intent=null}
   if(axis){c.z=c.t*dir;c.x=center+c.shift}else{c.x=c.t*dir;c.z=center+c.shift}
  }
 }
}
export function showTraffic(x,z,yaw,hood){
 dashboard.start()
 if(player&&hood){
  let c=player
  dashboard.push(c.x,c.z,c.a,1,-c.steer*1.693,abs(c.speed)*.1229,.549+(abs(c.speed)*.226)%2.39,0,...c.c,0,0,0,0,0)
 }
 dashboard.end()
 let sx=sin(yaw),cz=cos(yaw)
 for(let ar of models)for(let m of ar)m.start()
 for(let c of traffic){
   let dx=c.x-x,dz=c.z-z,d2=dx*dx+dz*dz
   if(d2>(economy?161:224)**2)continue
   let rear=dx*sx+dz*cz< -c.len-3||abs(dx*cz-dz*sx)>1.53*(dx*sx+dz*cz)+13
   if(rear){
     if(!hood||d2>109**2)continue
     let hl=sin(player.a),hk=cos(player.a)
     if(abs(dx*hk-dz*hl)>-1.1*(dx*hl+dz*hk)+7)continue
   }
   if(hood&&c===player)continue
   if(c.type===4&&player&&!hood&&d2<45&&dx*sx+dz*cz<2.2)continue
   let m=models[rear||d2>(economy?20:27)**2?1:0][c.type],h=sin(c.a),k=cos(c.a)
   m.push(c.x,c.z,c.a,1,c.rot,c.brake,c.code,0,...c.c,0,0,0,0,0)
   shadow.push(c.x,.023,c.z,1.89,c.len*1.61,c.a,.94)
   shadow.push(c.x,.026,c.z,1.32,c.len*1.29,c.a,.86)
   let bright=c.brake+.52
   if(c.intent&&U.time.value%1<.51)lights.push(c.x-k*.781-h*2.39,.75,c.z+h*.781-k*2.39,1.55,.467,.038,1.26)
   for(let s of [-1,1]){
    let t=(c.type===4?.944:.676)*s
    if(dx*h+dz*k<1)lights.push(c.x+k*t+h*c.len,.689,c.z-h*t+k*c.len,.96,1.14,1.3,1.84)
    else lights.push(c.x+k*t-h*c.len,.782,c.z-h*t-k*c.len,1.2*bright,.032,.01,1.64)
   }
 }
 for(let ar of models)for(let m of ar)m.end()
}
export function enter(x,z){
 let near=null,d=1e10
 for(let c of traffic){
   if(c.turning||c.type===4||c.x<-287||c.x>269||c.z<-317||c.z>329)continue
   let m=hypot(x-c.x,z-c.z)+(c.parked?-10:0)+(c.type%2?0:4.8)
   if(abs(x-ave)<35&&abs(c.x-ave)>8)m+=17.5
   if(c.speed>3)m-=3
   if(m<d+10&&!c.parked){
    let a=cos(c.a),b=sin(c.a)
    for(let q of traffic)if(c!==q){
     let dx=q.x-c.x,dz=q.z-c.z,l=dz*a+dx*b
     if(l>0&&l<13&&abs(dx*a-dz*b)<2){m+=10;break}
    }
   }
   if(m<d){near=c;d=m}
 }
 if(parked&&parked!==near){
  // Return the old parked car to the traffic pool at a free gap on its lane.
  let lane=lanes.find(l=>l.list.includes(parked)),p=parked,mid=0,gap=0
  for(let i=0;i<lane.list.length;i++){
   let t=lane.list[i].t,n=lane.list[(i+1)%lane.list.length].t
   let len=(n-t+lane.length)%lane.length
   if(len>gap){mid=t+len/2;gap=len}
  }
  p.t=mid>lane.length/2?mid-lane.length:mid
  p.a=lane.axis?(lane.dir>0?0:pi):lane.dir*Q;p.parked=false
  lane.list.sort((a,b)=>a.t-b.t)
 }
 parked=null;player=near;player.intent=null;player.parked=false;player.steer=0
 return near
}
export function leave(){
 let c=player;player=null
 if(!c)return null
 parked=c;c.parked=true;c.speed=0;U.car.value.set(0,-999,0,0)
 return {x:c.x+cos(c.a)*1.87,z:c.z-sin(c.a)*1.87}
}
function roadFit(x,z,r){
 if(x<-292+r||x>273-r||z<rows[0]-5+r||z>rows[8]+5-r)return false
 return avenues.some((a,i)=>abs(x-a)<(i===1?7.45:9)-r)||rows.some(a=>abs(z-a)<(a===245?9:5.6)-r)
}
export function drive(dt,pedal,turn,hand){
 let c=player
 if(!c)return
 let v=c.speed
 c.brake=hand||pedal*v<0||v<-.5?1:0
 let thrust=pedal*v<0?10.4:pedal<0?3.6:6.75
 v=clamp(v+pedal*dt*thrust,-7,22.4)
 v-=Math.sign(v)*min(abs(v),dt*((hand?14:1.36)+.0068*v*v))
 c.steer+=(turn-c.steer)*min(1,dt*6.65)
 let a=c.a+c.steer*clamp(v*.171,-1.26,1.57)*dt
 let dx=sin(a),dz=cos(a),x=c.x+dx*v*dt,z=c.z+dz*v*dt
 let can=true
 for(let s of [-1.41,0,1.41])if(!roadFit(x+dx*s,z+dz*s,.94))can=false
 if(!can){
  let A=avenues.find(b=>abs(x-b)<10)
  let L=rows.find(b=>abs(z-b)<10)
  if(A!==undefined&&z>-318&&z<330){
   x=clamp(x,A-6.25+1.38*abs(dx),A+6.25-1.38*abs(dx))
   v*=Math.exp(-dt*(.66+abs(dx)*8.6))
  }else if(L!==undefined&&x>-284&&x<265){
   z=clamp(z,L-4.35+abs(dz)*1.38,L+4.35-abs(dz)*1.38)
   v*=Math.exp(-dt*(.56+abs(dz)*8.4))
  }else{x=c.x;z=c.z;v=0}
 }
 for(let b of traffic){
  if(b===c||abs(b.x-x)>8||abs(b.z-z)>8)continue
  let X=(x-b.x)*cos(b.a)-(z-b.z)*sin(b.a),Z=(x-b.x)*sin(b.a)+(z-b.z)*cos(b.a)
  let t=a-b.a
  if(abs(X)<1.87+1.29*abs(sin(t))&&abs(Z)<b.len+.88+1.45*abs(cos(t))){
   if(hypot(x-b.x,z-b.z)<hypot(c.x-b.x,c.z-b.z)){
    x=c.x;z=c.z;v*=.12;break
   }
  }
 }
 c.x=x;c.z=z;c.a=a;c.speed=v;c.rot+=v*dt/.345
 U.car.value.set(x,z,a,1)
}
// Driver's seat with dashboard instruments driven by speed and steering inputs.
export function cockpit(){
 let b=new Batch;use(b)
 let leather=0x191822,matte=0x2d303a,dark=0x11131c
 let gauge=(k,num)=>paint(k,256,256,(ctx,w,h)=>{
  fill('#10101c')
  ctx.save();ctx.translate(128,128)
  for(let i=0;i<=40;i++){
   ctx.save();ctx.rotate(-2.19+i*4.4/40)
   fill(i>34?'#ff2834':'#efe7bf',-1.7,-113,3.4,i%5===0?15:7)
   ctx.restore()
  }
  for(let i=0;i<=8;i++){
   let a=-2.19+i*.55
   text(''+i*num,Math.sin(a)*82,-Math.cos(a)*82,18,'#b3efff',i*num<10?15:27,'bold Arial')
  }
  text(num===1?'RPM x1000':'MPH',0,47,13,'#d8ebff',76)
  ctx.restore()
 })
 let mph=gauge('mph',10),rpm=gauge('rpm',1)
 let cx=.36
 // Wrapping fascia, windscreen lip and hood
 box(0,.593,.692,1.907,.487,.534,leather)
 box(0,.756,.986,1.953,.351,.663,leather)
 box(0,.719,.587,1.86,.173,.392,dark)
 box(0,.28,.032,1.94,.14,2.91,dark)
 // The cowl meets the windshield wipers just below the reflected skyline.
 for(let i=-8;i<8;i++){
   let p=(j,z)=>[j*.1185,.957+(1-(j/8)**2)*.016,z]
   let n=j=>[j*.013,1,.008]
   face([p(i,1.174),p(i,1.835),p(i+1,1.835),p(i+1,1.174)],body,null,[n(i),n(i),n(i+1),n(i+1)])
 }
 box(0,.915,1.158,1.886,.081,.174,dark)
 box(0,.955,1.155,1.898,.015,.064,trim)
 face([[-.948,.971,1.831],[.948,.971,1.831],[.865,.857,2.252],[-.865,.857,2.252]],body)
 box(0,.939,1.267,1.86,.059,.087,dark)
 for(let k of [-1,1]){
    tube(.93*k,.942,1.25,.94*k,.955,1.837,.016,body,7)
    tube(.615*k,.959,1.211,.33*k,.976,1.207,.008,dark,6)
    tube(.696*k,.967,1.211,.056*k,.976,1.201,.007,matte,6)
 }
 box(0,1.681,-.642,1.936,.12,1.847,leather)
 box(0,1.631,.243,1.89,.05,.058,dark)
 box(0,1.641,.127,1.648,.05,.156,matte)
 box(0,1.584,.295,.043,.105,.055,dark)
 box(0,1.553,.277,.278,.083,.026,dark)
 at(0,.252,-.104,()=>{
    box(0,1.553,0,.29,.089,.026,leather)
    at(0,-.021,pi,()=>wall(0,1.554,0,.265,.068,{m:10,c:0x171721}))
    box(.111,1.518,-.016,.009,.003,.003,lit(0x31fd91))
 })
 box(0,.682,-1.369,1.894,.684,.246,leather)
 for(let j of [-1,1]){
   box(.443*j,.914,-1.285,.812,.723,.221,matte)
   ball(.435*j,1.311,-1.22,.202,.137,.111,leather)
   box(.966*j,.644,-.286,.144,.59,2.432,dark)
   box(.886*j,.623,-.085,.109,.124,.583,matte)
   box(.931*j,1.272,-.617,.104,.768,.089,leather)
   box(.908*j,1.252,-1.359,.176,.794,.413,matte)
 }
 box(0,.872,.789,1.91,.154,.53,matte)
 box(0,.846,.763,1.827,.008,.532,metal(0x4e5263,.62))
 box(0,.841,.402,1.811,.002,.012,lit(0x527dd4,1))
 box(0,.839,.696,1.79,.044,.386,matte)
 box(0,.884,.545,1.753,.063,.16,leather)
 box(0,.907,.878,2.07,.025,.658,leather)
 for(let i of [-1,1]){
   tube(.948*i,.761,.876,.902*i,1.639,-.083,.045,matte,10,.04)
   tube(.982*i,.777,.895,.946*i,1.618,-.104,.033,dark,9)
   box(i*.911,.831,.142,.16,.228,1.8,leather)
   box(i*.941,.916,.123,.102,.015,1.62,chrome)
   box(i*.813,.94,.586,.148,.087,.343,dark)
   box(i*.809,.966,.601,.105,.006,.262,trim)
   tube(i*.961,.912,.487,i*1.061,1.001,.413,.024,trim)
   // Rounded door mirrors sample the edges of the same rear view.
   at(i*1.109,.411,-i*.335,()=>{
     ball(0,1.012,.028,.154,.082,.074,body,18,8)
     let point=(t,g,z)=>[.136*g*Math.sign(cos(t))*abs(cos(t))**.56,1.013+.062*g*Math.sign(sin(t))*abs(sin(t))**.63,z]
     let uv=p=>[.5-.392*i-1.13*p[0],.49+(p[1]-1.013)*5.]
     for(let j=0;j<24;j++){
        let u=TAU*j/24,v=TAU*(j+1)/24
        let l=point(u,1,-.055),r=point(v,1,-.055)
        face([l,r,point(v,1.06,-.014),point(u,1.06,-.014)],trim)
        face([l,point(u,0,-.055),r],dark)
        let pts=[point(u,.936,-.056),point(u,0,-.056),point(v,.936,-.056)]
        face(pts,{m:10,c:dark},pts.flatMap(uv))
     }
   })
   box(i*.766,.917,.45,.165,.076,.054,trim)
   for(let j=0;j<4;j++)box(i*.766,.896+j*.013,.422,.138,.005,.015,dark)
   tube(i*.684,.966,.44,i*.699,.966,.736,.008,trim)
   
 }
 // Vents
 box(-.055,.89,.463,.391,.102,.126,trim)
 box(-.055,.889,.401,.368,.09,.012,leather)
 for(let i of [-1,1]){
    for(let j=0;j<5;j++)box(-.055+.106*i,.919-j*.015,.387,.136,.005,.024,matte)
    box(-.055+.106*i,.889,.377,.038,.008,.015,chrome)
 }
 box(-.055,.889,.395,.043,.043,.02,dark)
 face([[-.067,.883,.383],[-.043,.883,.383],[-.055,.901,.383]],lit(0xf03526,1.25))
 box(-.069,.744,.491,.434,.242,.176,leather)
 let radio=paint("radio",294,134,()=>{
   fill('#0b1927')
   fill('#17273d',0,0,294,27)
   text('FM   98.7   ·   MANHATTAN',101,14,13,'#bcd8ef',174,'bold Arial')
   text('11:59',263,14,14,'#fde7c4',48,'bold Arial')
   for(let j=0;j<9;j++)fill('#2a4254',20+j*35,27,3,107)
   for(let j=-1;j<7;j++)fill('#2a4254',0,j*18+36,294,2)
   for(let j=0;j<11;j++)fill('#f4ad20',169-6*j,27+10*j,7,11)
   fill('#45c1f6',123,70,20,16)
   text('7 AV',151,110,16,'#f0f1f3',51,'bold Arial')
 })
 at(-.074,.414,pi,()=>wall(0,.749,.024,.29,.139,decal(radio,1.15)))
 // Recessed instrument cluster
 box(cx,.932,.651,.49,.066,.294,dark)
 // Form the sculpted hood above the two gauges.
 for(let i=0;i<20;i++){
    let a=i*pi/20,v=(i+1)*pi/20
    const p=(k,z,s)=>[cx+.287*cos(k)*s,.927+.121*sin(k)*s,z]
    face([p(a,.461,1),p(a,.83,.91),p(v,.83,.91),p(v,.461,1)],matte)
    face([p(a,.461,1),p(a,.461,.928),p(v,.461,.928),p(v,.461,1)],trim)
    face([p(a,.468,.95),[cx,.927,.468],p(v,.468,.95)],dark)
 }
 tube(cx,.881,.488,cx,.865,.36,.069,dark,12)
 for(let s of [-1,1]){
    tube(cx,.878,.416,cx+s*.251,.9,.432,.014,dark)
    tube(cx+s*.19,.895,.432,cx+s*.253,.9,.432,.02,matte)
    for(let j=0;j<2;j++)box(cx+s*(.209+j*.015),.901,.411,.003,.009,.003,lit(0x8598bf))
 }
 box(cx,.91,.548,.492,.173,.144,leather)
 for(let j of [-1,1]){
   let X=cx+j*.086
   tube(X,.938,.471,X,.938,.453,.083,chrome,32)
   tube(X,.938,.452,X,.938,.45,.081,dark,32)
   at(X,.449,pi,()=>wall(0,.936,0,.155,.155,decal(j<0?rpm:mph,1.6)))
   b.joint=j<0?3:4
   box(X,.967,.443,.0036,.064,.006,lit(0xff2a0a,1.78))
   b.joint=0
   tube(X,.938,.443,X,.938,.432,.012,trim,9)
 }
 // Leather wheel with three spokes
 let Y=.89,Z=.365,R=.201
 b.joint=1
 for(let j=0;j<36;j++){
   let a=(j-.055)/36*TAU,v=(j+1.055)/36*TAU
   tube(cx+R*sin(a),Y+R*cos(a),Z,cx+R*sin(v),Y+R*cos(v),Z,.024,leather,8,.024,false)
 }
 for(let k of [-1,1]){
  tube(cx,Y,Z,cx+.208*k,Y-.007,Z,.032,matte,6,.022)
  box(cx+.135*k,Y+.017,Z-.014,.099,.006,.028,chrome)
  box(cx+.129*k,Y,Z-.023,.049,.024,.013,trim)
  for(let j of [0,1,2]){
    box(cx+(.114+.015*j)*k,Y,Z-.03,.012,.012,.005,dark)
    box(cx+(.114+.015*j)*k,Y,Z-.033,.005,.0013,.003,lit(0xc2def3))
  }
 }
 box(cx,Y-.117,Z,.045,.167,.035,matte)
 ball(cx,Y-.013,Z-.019,.094,.077,.049,leather,14,8)
 tube(cx,Y,Z-.065,cx,Y,Z-.069,.025,chrome,15)
 tube(cx,Y,Z-.069,cx,Y,Z-.071,.018,trim,15)
 return instances(b,1,'cabin')
}
