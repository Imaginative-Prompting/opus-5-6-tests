import {makeShow,celebration,steamPlumes} from './celebration'
import {toggleAudio,audioTick,horn} from './sound'
import {pi,Q,cos,sin,abs,min,max,hypot,clamp,solids} from './mesh'
import {init,draw,effects,U,world,workload} from './stage'
import {campaigns,specials,countdownArtwork} from './art'
import {architecture} from './city'
import {detailStreets,steam,boulevard,steps,furniture,floorY,rows,ave} from './street'
import {crowd,crowds,avoidProps} from './people'
import {vehicles,enter,leave,drive,advanceTraffic,showTraffic,traffic} from './cars'
const $=id=>document.getElementById(id)
campaigns()
specials()
countdownArtwork()
architecture()
boulevard()
let propIndex=solids.length
steps()
furniture()
detailStreets()
vehicles()
crowd()
avoidProps(propIndex)
init()
makeShow(world)
steamPlumes(world,steam)
const query=new URLSearchParams(location.search)
let x=-25.51,z=-147.38,yaw=.101,pitch=.098,fov=64,y=6.25
let newYear=-90,sound=false,keys={},drag=false,car=null,hood=false,viewA=0,viewP=0,lookAt=-10,bob=0,stride=0,timer
const views=[[-25.51,-147.38,.101,.098],[-20.41,-68,pi+.127,.244],[-22.91,-100,.114,.215],[8.82,102,.085,.244],[1.5,59,pi+.14,.207]]
function show(str){$('note').textContent=str;$('note').style.opacity=1;clearTimeout(timer);timer=setTimeout(()=>$('note').style.opacity=0,2460)}
function place(p){if(car){leave();car=null;hud()}[x,z,yaw,pitch]=p;y=floorY(x,z)+1.65}
if(query.has('v'))place(views[Number(query.get('v'))-1])
if(query.has('p'))place(query.get('p').split(',').map(Number))
$('load').remove()
function hud(){
 let list=car?[['W S','Gas / brake'],['A D','Steer'],['Space','Handbrake'],['C',hood?'Chase':'Cockpit'],['E','Exit'],['Mouse','Look']]:[['W A S D','Walk'],['Shift','Run'],['Click','Look'],['E','Drive nearest car'],['1 – 5','Locations'],['B','Ball drop']]
 if(car)list.push(['H','Horn'])
 list.push(['M',sound?'Mute':'Sound'],['U','Hide UI'])
 $('keys').innerHTML=list.map(([k,n])=>'<span><kbd>'+k+'</kbd>'+n+'</span>').join('')
}
hud()
const locked=()=>document.pointerLockElement===$('city')
$('city').onmousedown=e=>{drag=true;if(!locked()&&e.button===0)$('city').requestPointerLock()?.catch(()=>{})}
onmouseup=()=>drag=false
onmousemove=e=>{if(locked()||drag){
 if(car){viewA-=e.movementX*.003;viewP=clamp(viewP-e.movementY*.0024,-.69,.64);lookAt=time}
 else{yaw-=e.movementX*.00225;pitch=clamp(pitch-e.movementY*.00225,-1.43,1.47)}
}}
onkeydown=e=>{
 keys[e.code]=true
 if(e.repeat)return
 if(e.code==='KeyB'){newYear=time-newYear<20?-90:time}
 if(e.code==='KeyM'){sound=toggleAudio();hud();show(sound?'City sound on':'City sound off')}
 if(e.code==='KeyH'&&car){if(!sound)sound=toggleAudio();hud();horn(true)}
 if(e.code==='KeyU')$('ui').style.display=$('ui').style.display==='none'?'':'none'
 if(e.code==='KeyC'&&car){hood=!hood;viewA=viewP=0;if(!hood)chase=clearance();hud()}
 if(e.code==='KeyE'){
  if(car){let p=leave();x=p.x;z=p.z;y=1.79;pitch=.08;car=null}
  else{car=enter(x,z);viewA=viewP=0;chase=8.18;hood=false;show('Use W and S to accelerate, brake or reverse')}
  hud()
 }
 if(views[e.key-1])place(views[e.key-1])
}
onkeyup=e=>keys[e.code]=false
onblur=()=>{keys={};drag=false}
function avoid(cx,cz,w,d,c,s,r){
 let dx=x-cx,dz=z-cz,X=dx*c-dz*s,Z=dx*s+dz*c
 let a=w+r-abs(X),b=d+r-abs(Z)
 if(a>0&&b>0){
   if(a<b){x+=Math.sign(X)*a*c;z-=Math.sign(X)*a*s}
   else{x+=Math.sign(Z)*b*s;z+=Math.sign(Z)*b*c}
 }
}
function walk(dt,w,a){
 let speed=keys.ShiftLeft||keys.ShiftRight?6.05:2.46,d=dt*speed/max(1,hypot(w,a))
 yaw+=dt*1.6*(+!!keys.ArrowLeft-!!keys.ArrowRight)
 pitch=clamp(pitch+dt*(+!!keys.ArrowUp-!!keys.ArrowDown),-1.43,1.46)
 x+=sin(yaw)*w*d+cos(yaw)*a*d;z+=cos(yaw)*w*d-sin(yaw)*a*d
 for(let b of solids){
   if(abs(b.x-x)>b.w+b.d+1||abs(b.z-z)>b.w+b.d+1)continue
   avoid(b.x,b.z,b.w,b.d,b.c,b.s,.249)
 }
 for(let c of traffic)if(abs(x-c.x)<7&&abs(z-c.z)<7)avoid(c.x,c.z,c.type===4?1.23:.99,c.len,cos(c.a),sin(c.a),.26)
 x=clamp(x,-293.9,275);z=clamp(z,-323.8,336)
 stride+=hypot(a,w)*d*3.96
 bob+=(+!!(w||a)-bob)*min(1,dt*9)
 y+=(floorY(x,z)+1.65+.036*bob*sin(stride)-y)*min(1,dt*16)
 fov+=((y>3?63:66)-fov)*min(1,dt*6)
}
let chase=8.18
function clearance(){
 let back=8.18,dx=-sin(yaw),dz=-cos(yaw)
 for(let v of traffic){
  if(v===car||v.type!==4)continue
  let u=v.x-car.x,w=v.z-car.z
  if(abs(u)>16||abs(w)>16)continue
  let s=abs(dx*cos(v.a)-dz*sin(v.a)),c=abs(dx*sin(v.a)+dz*cos(v.a))
  if(abs(u*dz-w*dx)<1.6*c+s*5.4){
   let t=u*dx+w*dz
   if(t>0)back=min(back,t-5.5*c-1.58*s)
  }
 }
 for(let q of solids){
   let u=q.x-car.x,w=q.z-car.z
   if(abs(u)>10+q.w+q.d||abs(w)>10+q.w+q.d||q.w+q.d<.42)continue
   let a=dx*q.c-dz*q.s,b=dx*q.s+dz*q.c
   let X=u*q.c-w*q.s,Z=u*q.s+w*q.c
   if(abs(a)<.0001&&abs(X)>q.w+.34||abs(b)<.0001&&abs(Z)>q.d+.34)continue
   let p=max((X*Math.sign(a)-q.w-.34)/max(.0001,abs(a)),(Z*Math.sign(b)-q.d-.34)/max(.0001,abs(b)))
   let r=min((X*Math.sign(a)+q.w+.34)/max(.0001,abs(a)),(Z*Math.sign(b)+q.d+.34)/max(.0001,abs(b)))
   if(p<r&&r>0)back=min(back,p)
 }
 return clamp(back,4.54,8.18)
}
function follow(dt){
 let rotate=+!!keys.ArrowLeft-!!keys.ArrowRight
 if(rotate){viewA+=dt*rotate*2;lookAt=time}
 if(time-lookAt>1.2){viewA*=Math.exp(-dt*4);viewP*=Math.exp(-dt*4)}
 yaw=car.a+viewA
 if(!hood){
  let want=clearance()
  chase+=min(1,dt*(want>chase?4.5:22))*(want-chase)
 }
 let back=hood?.234:chase*cos(viewP)
 let axis=hood?car.a:yaw
 x=car.x-sin(axis)*back+(hood?.36*cos(car.a):0);z=car.z-cos(axis)*back-(hood?.36*sin(car.a):0)
 y=hood?1.279:max(.55,3.34-sin(min(.39,viewP))*7)
 pitch=hood?-.065+viewP:-.09+viewP-.078*(8.18-chase)
 fov+=((hood?73:64)+abs(car.speed)*.31-fov)*min(1,dt*5)
}
let time=0,last=performance.now()
function loop(now){
 workload((now-last)*.001,time>1.35)
 let dt=clamp((now-last)*.001,0,.075);last=now;time+=dt
 U.phase.value=(time+8.4)%36
 let w=+!!keys.KeyW-!!keys.KeyS,a=+!!keys.KeyA-!!keys.KeyD
 let n=Math.ceil(dt/.024)
 for(let j=0;j<n;j++){
  if(!car)walk(dt/n,w,a)
  else drive(dt/n,w,a,keys.Space)
  advanceTraffic(dt/n,U.phase.value,car?null:{x,z})
 }
 if(car)follow(dt)
 let dx=car?.x??x,dz=car?.z??z
 let label=dx<-224?'Eighth Avenue':dx>210?'Sixth Avenue':dz<-84&&dz>-156&&dx<-18?dz<-131?'TKTS Red Steps':'Duffy Square':'Times Square'
 const area=car?Math.round(abs(car.speed)*2.237)+' mph'+(car.speed<-.2?'   R':''):label
 let street=49-rows.indexOf(rows.reduce((a,v)=>abs(dz-v)<abs(dz-a)?v:a))
 const corner='W '+street+' St   /   '+(dx<-224?'8th Ave':dx>210?'6th Ave':abs(dx-ave)<9?'7th Ave':'Broadway')
 if($('area').textContent!==area)$('area').textContent=area
 if($('corner').textContent!==corner)$('corner').textContent=corner
 effects(x,z)
 showTraffic(x,z,yaw,car&&hood)
 crowds(dt,time,x,z,yaw,car)
 let gala=time-newYear<31?time-newYear:-1
 celebration(gala)
 audioTick(dt,car,hood,stride,bob,gala)
 draw(x,y,z,yaw,pitch,time,fov,hood&&car)
 requestAnimationFrame(loop)
}
loop(last)
