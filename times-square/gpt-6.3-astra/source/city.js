import map from './data/b.json'
import {T,Batch,use,at,pos,wall,flat,box,face,poly,tube,ball,cyl,edge,lit,metal,glass,decal,solid,shade,glow,tint,rnd,pick,abs,round,min,max,cos,sin,hypot,pi,Q,TAU} from './mesh'
import {bake} from './stage'
import {sign,posters as A,paint,text,fill} from './art'
let b
export function start(){b=new Batch();use(b)}
export function flush(road=false){if(b.v.length)bake(b,road);start()}
const black=0x111118,beam=metal(0x34313e,.52),steel=metal(0x676472,.58),white=lit(0xffdfa9,1.58)
export function label(x,y,z,w,h,str,bg='#10111a',fg='#fff',g=1.3,font='bold Arial',size=68){
 wall(x,y,z,w,h,decal(sign(str,bg,fg,font,max(1,w/h),size),g))
}
const slot={AE:'beauty',beauty:'no5',no5:'watch',palm:'shoe',ny:'palm',phone:'eye',wings:'palm',shoe:'tunes',lg:'beats',marq:'piano',u:'nas',sony:'visa',tm:'spotify',lg2:'dk',blue:'tunes',b:'abc',eye:'phone',dk:'eps',mac:'dk',piano:'marq',tunes:'ny',samsung:'lg2',beats:'spotify',watch:'no5',abc:'ny',coke:'coke'}
function program(key,g,anim,s){
 let m=decal(A[key],g,anim,s),alt=A[slot[key]]
 if(alt&&anim===1&&key!=='AE'){
   m.c=alt.slice(0,3)
   m.b+=Math.round(alt[3]*4096)
   m.a=key==='coke'?11:10
 }
 return m
}
export function screen(x,y,z,w,h,key,g=1.42,anim=1,frame=.22){
 if(frame){
  box(x,y,z-.26,w+frame*2,h+frame*2,.48,beam)
  box(x,y,z-.1,w+.11,h+.11,.17,black,2)
 }
 wall(x,y,z+.127,w,h,program(key,g,anim,rnd()))
}
export function panel(x,z,a,y,w,h,key,g=1.42,anim=1,frame=.22){
 at(x,z,a,()=>screen(0,y,0,w,h,key,g,anim,frame))
}
export function band(points,y,h,key,g=1.32,anim=1){
 let l=0,s=rnd(),d=[]
 for(let i=1;i<points.length;i++){
  let [x,z]=points[i-1],[u,v]=points[i]
  l+=hypot(u-x,v-z);d.push(l)
 }
 for(let i=1;i<points.length;i++){
  let u=(d[i-2]||0)/l
  edge(...points[i-1],...points[i],w=>{
    box(0,y,-.31,w+.014,h+.31,.58,beam,2)
    wall(0,y,0,w+.012,h,program(key,g,anim,s),u,0,d[i-1]/l-u,1)
  })
 }
}
function arc(x,z,r,a,b,n=10){return Array.from({length:n+1},(_,i)=>{let t=a+(b-a)*i/n;return [x+r*sin(t),z+r*cos(t)]})}
export function windows(x,y,z,w,h,type=0,g=1,offset=0,t=0xffffff){
 let dx=[22,26,23,21,21,26,15,24][type],dy=type===6?19:30
 wall(x,y,z,w,h,{c:t,m:4,g,a:type},offset,0,w/dx,h/dy)
}
export function shop(w,str,bg='#0d0e17',fg='#fff',height=6,font='bold Arial',g=1.35){
 solid(0,-.19,w,.47)
 box(0,height/2,-.53,w,height,1,black,11)
 windows(0,height*.4,.01,w,height*.78,6,g,rnd())
 for(let i=-w/2;i<w/2+.25;i+=w/Math.ceil(w/2.6)){
  box(i,height*.405,.07,.11,height*.81,.2,steel,10)
 }
 for(let k of [-1,1]){
  box(k*1.13,1.59,.16,.083,3.18,.17,steel)
  box(k*.135,1.51,.235,.055,.85,.14,steel)
 }
 box(0,3.17,.12,2.39,.11,.17,steel)
 box(0,.18,.07,w,.36,.17,black)
 box(0,height*.9,.32,w,height*.23,.86,beam)
 box(0,height*.746,.32,w,.09,.94,beam)
 box(0,height*.765,.795,w,.059,.025,lit(0xffd593,1.08))
 label(0,height*.9,.757,w-.08,height*.22,str,bg,fg,1.45,font,91)
  // Recesses, transoms and illuminated window displays along the main block faces
 const main=height>5.18
 let seed=[...str].reduce((a,v)=>a+v.charCodeAt(0),0)
 if(main){
  let keys=['beauty','coke','AE','no5','shoe','tm','watch','phone','cabaret','ny','palm','eye','burger','blue','ham','lion','beats']
  let logo=/DONALD|Donald/.test(str)?'burger':/EAGLE|E W/.test(str)?'AE':/GIFTS|GRAND|Souvenir|SOUVENIR/.test(str)?'ny':/BROADWAY|PALACE/.test(str)?'ham':/SEPHORA/.test(str)?'beauty':str==='STORE'?'wings':keys[seed%keys.length]
  let trim=seed%3===0?0xdfb483:seed%3===1?0x374251:0x25242c
  let h=height*.75
  box(0,1.71,.11,2.27,3.35,.116,glass(0x160d18,.88))
  box(0,1.72,.234,.054,3.3,.072,steel)
  for(let s of [-1,1]){
   let e=w*.5-.229
   box(s*e,h*.5,.128,.466,h,.483,trim)
   box(s*e,h*.57,.382,.066,h*.762,.043,lit(0xffd393,1.089))
   let x=s*w*.302
   if(w>6){
    box(x,1.66,.142,1.48,2.37,.157,beam)
    wall(x,1.668,.224,1.389,2.26,decal(A[s===1?logo:keys[(seed+9)%keys.length]],1.116,0))
   }
  }
  box(0,3.51,.157,w,.145,.169,beam)
  box(0,3.371,.54,3.28,.239,1.21,beam)
  flat(0,3.246,.552,3.11,.66,white)
  label(0,3.369,1.157,3.1,.212,str.length>4?str:'NEW YORK CITY',bg,fg,1.34,'bold Arial',42)
  for(let x=-w*.42;x<w*.43;x+=1.43){
   box(x,h-.346,.251,.37,.107,.071,lit(0xffe6b7,1.328))
  }
  for(let x of [-w*.32,w*.32])shade(x,.09,w*.35,1.321,.48)
 }else{
  if(w>8&&seed%3){
    let color=[0x211e28,0x390f18,0x10392f,0x152746][seed%4]
    face([[-w*.484,3.32,1.38],[w*.484,3.32,1.38],[w*.484,4.05,.12],[-w*.484,4.05,.12]],color)
    box(0,3.218,1.33,w*.97,.239,.092,color)
    box(0,3.109,1.39,w*.968,.016,.024,0xeac894)
   }
 }
 for(let x=-w/2+.8;x<w/2;x+=2.3)flat(x,height*.78,.59,.32,.23,white)
}
const trims=[0x323543,0x826f67,0x263848,0x18232f,0x453237,0x534b4a,0,0x9b9286]
function shape(pts,h,type,x0,y0=0,detail=0,c=0xffffff,g=1){
 if(pts.reduce((s,p,i)=>{let v=pts[(i+1)%pts.length];return s+p[0]*v[1]-p[1]*v[0]},0)>0)pts=pts.slice().reverse()
 poly(pts,h,trims[type])
 let offset=0
 for(let i=0;i<pts.length;i++){
  let a=pts[i],p=pts[(i+1)%pts.length]
  edge(...a,...p,w=>{
   if(w<.02)return
   let above=y0?y0:detail>0&&h>9?5.1:0
   windows(0,(h+above)*.5,0,w,h-above,type,g,offset,c)
   offset+=w/[22,26,23,21,21,26,15,24][type]
   if(y0===0&&Math.abs(pos(0,0,0)[0])<310&&Math.abs(pos(0,0,0)[2])<360)solid(0,-.17,w,.4)
   if(above>0&&y0===0){
    windows(0,2.55,0,w,5.1,6,.83,offset)
    if(w>2){
     box(0,4.68,.11,w,1.02,.33,0x262632)
     box(0,.27,.09,w,.54,.22,black)
    }
   }
   if(!detail||w<2)return
   let mat=trims[type]
   box(0,h-.41,.03,w,.91,.31,mat,10)
   if(detail===1||w<4||h-y0<8)return
   let red=type===1||type===4||type===5||type===7
   let wd=red?.37:.14,steps=max(1,round(w/(red?4.6:4)))
   for(let j=0;j<=steps;j++){
    let x=w*(j/steps-.5)
    box(x,(above+h)/2,.07,wd,h-above,.24,mat,14)
    if(red){box(x,h-2,.15,wd*1.8,1,.41,mat,10);box(x,above+1,.18,.71,2,.44,mat,10)}
   }
   for(let k=above+1;k<h;k+=red?14.92:30.04)box(0,k,.18,w,.33,.44,mat,2)
   box(0,h,.05,w,.21,.87,mat)
  })
 }
}
function tower(x,z,w,d,lo,h,t,detail=2,c=0xffffff,g=1){
 shape([[x-w/2,z-d/2],[x-w/2,z+d/2],[x+w/2,z+d/2],[x+w/2,z-d/2]],h,t,0,lo,detail,c,g)
}
const remap={0:[26,3],1:[36,2],2:[35,5],3:[16,3],5:[19,3],8:[47,3],10:[56,1],21:[21,4],28:[30,7],29:[121,2],38:[54,1],45:[24,4],62:[39,4],63:[101,3],64:[62,5],72:[76,3],84:[65,2],90:[63,0],103:[41,5],119:[210,2],146:[163,3]}
const skip=new Set([14,25,30,46])
function skeleton(){
 let chunks=new Map()
 map.forEach(([x,z,H,pts],i)=>{
  if(skip.has(i)||abs(x)>490||abs(z)>621||H<3)return
  if(abs(x)>177&&abs(z)>360&&H<50)return
  let dist=hypot(x*1.4,z*.76),detail=abs(x)<155&&abs(z)<330?dist<163?2:1:0
  let id=(Math.floor(x/116)*16+Math.floor(z/144))
  if(!chunks.has(id))chunks.set(id,[])
  chunks.get(id).push({i,x,z,H,pts,detail})
 })
 for(let blocks of chunks.values()){
  for(let {i,x,z,H,pts,detail} of blocks){
   let [h,t]=remap[i]||[min(H,370),pick(H>80?[0,2,3,5,1]:[1,1,4,5,7])]
   shape(pts,h,t,x,0,detail,tint([.96,.96,1.],rnd(.7,1)),rnd(.81,1.06))
   if(detail&&h>16){
    box(x,h+1,z,6,2,6,0x333138)
    if(rnd()<.37){cyl(x,h+5,z,.105,11,steel,6);ball(x,h+10.5,z,.15,.19,.15,lit(0xff2106),5,4)}
   }
  }
  flush()
 }
}
function roof(x,z,y,w,d){
 box(x,y+.9,z,w+1,1.8,d+1,0x232536)
 box(x,y+3,z,w*.5,6,d*.69,0x292735)
 for(let i=0;i<6;i++){
  let X=x+rnd(-.43,.43)*w,Z=z+rnd(-.42,.42)*d,h=rnd(5,16)
  cyl(X,y+h*.5,Z,.13,h,steel,5,.052)
  if(i%2){box(X,y+h,Z,.24,.23,.24,lit(0xff1223,1.8));glow(X,y+h,Z,0xff2424,2.6,.5)}
 }
}
function skyline(){
 // Marriott Marquis, its eastern cylindrical atrium and projecting wings
 tower(-83,-39.5,56,59.5,34,172,5,2,0xc7bbc2,.86)
 tower(-58.7,-39.3,18,34,34,163,5,2,0xd7ced6)
 for(let z of [-61.6,-17.6]){
   box(-52,100,z,16,132,10,0x706570)
   box(-47,98,z-4.7,8,133,2,0x847883)
   for(let j=0;j<34;j++)box(-43.94,35+j*3.8,z,.17,.13,10,0x3a333d)
 }
 cyl(-50,91,-39,10.9,112,metal(0x524d59,.25),32)
 for(let y of [36,48,51,138,144]){
  cyl(-50,y,-39,11.2,2.47,glass(0x15253c,.52),32)
  cyl(-50,y+1.36,-39,11.31,.25,steel,32)
 }
 for(let j=0;j<32;j++){
  let a=j*TAU/32
  cyl(-50+11*sin(a),41,-39+11*cos(a),.11,12,steel,5)
 }
 roof(-83,-39,172,51,50)
 // 1568 Broadway and the tower above the Palace
 tower(39,-38,49,57,35,172,3,2,0xd3cad1)
 tower(16.6,-32.3,8.6,39,36,160,2,2,0x95a6ba)
 for(let z of [-56,-9.6])box(14.1,104,z,6,137,2.6,0x524c53)
 roof(37,-37,172,44,52)
 tower(42,-135,51,27,29,145,5,2)
 roof(42,-135,145,45,27)
 tower(-89,-140,27,18,61,159,5,2)
 tower(-116,-196,53,56,40,200,3,2)
 // 1515 and 1540 Broadway
 tower(-72,39.6,56,55,46,210,0,2,0xb5b9c4)
 tower(-44.9,40,16,45,46,201,3)
 for(let x of [-51,-37])for(let z of [17.5,62.5])box(x,125,z,1.16,156,2,steel)
 roof(-71,39,210,54,48)
 tower(42,38,48,41,25,178,2,2,0xa7bccf)
 box(17.6,110,18,2,168,4,0x243548)
 for(let i=0;i<7;i++)box(17.3,166+i*3,37,.53,.19,42,steel)
 // Paramount and clock
 for(let j=0;j<5;j++){
  let size=49-j*7.5,low=53+j*11
  tower(-56,119,size,size,low,low+12,1,2,tint(0xffc393,.91))
  box(-56,low+12,119,size+.8,.67,size+.8,lit(0xff9c45,.79))
 }
 tower(-56,119,12.6,12.6,108,128,1,2,0xf4ad6b,1.25)
 for(let i=0;i<4;i++)at(-56,119,i*Q,()=>{
  tube(0,119,6.4,0,119,6.6,4.3,black,28)
  for(let j=0;j<12;j++){let a=TAU*j/12;ball(3.6*sin(a),119+3.6*cos(a),6.72,.24,.24,.1,lit(0xffb64c,1.76),6,3)}
  tube(0,119,6.8,2.4,120.4,6.8,.095,white)
  tube(0,119,6.8,-1.7,119.9,6.8,.115,white)
 })
 cyl(-56,130,119,7.6,5,metal(0x99532a),12,4.5)
 ball(-56,134,119,3.36,3.36,3.36,lit(0xffa83a,1.1),16,10)
 glow(-56,133,119,0xff9a3d,15,.65)
 tower(-51,198,41,53,64,149,2)
 tower(82,202,60,48,62,220,0)
 tower(74,206,42,28,219,235,2)
 for(let j=0;j<2;j++)at(73,204,pi+j*Q,()=>wall(0,226,15.4,22,10,decal(A.hm,1.65)))
 cyl(81,254,199,.66,62,steel,10,.12)
 // tips behind One Times Square
 roof(19,289,210,24,48)
 face([[4,210,263],[31,210,262],[31,222,264]],glass(0x5179a0,.31))
 for(let i=0;i<2;i++)tube(5+i,172,260,31,210+i,260,.34,steel)
 flush()
}
function sideShops(){
 for(let [x,z,a,dir] of [[-24,9.4,pi,1],[-34,70.7,0,-1],[11,9,pi,-1],[13,-9,0,1],[6,-70.9,pi,-1],[-36,-9.94,0,-1],[-46,-68.7,pi,1],[-54,-87.2,0,-1],[10,-88.2,0,1],[-26,88.4,pi,1],[-26,150,0,-1],[30,88.3,pi,-1],[-24,170,pi,1],[-75,229.5,0,-1],[47,168.3,pi,-1]]){
   at(x,z,a,()=>{
    let i=0
    while(i<76){
     let w=rnd(8,18)
     at(dir*(i+w*.5),0,0,()=>shop(w,pick(['DELI  &  GRILL','PIZZA   •   $3.99','GIFTS  NYC','SUBWAY','FedEx Office','PRET  ★  A  MANGER','CHASE','BROADWAY  TICKETS','THE IRISH PUB','COFFEE','Duane Reade','STARBUCKS COFFEE','NEW YORK SOUVENIRS','RESTAURANT','NY   •   GIFT','ATM    MONEY EXCHANGE']),pick(['#10241e','#231820','#320a12','#0e1019','#092048']),pick(['#fcf2ac','#ffeede','#e8fdff','#ef3945']),5.15,'bold Arial',rnd(.72,1.32)))
     i+=w
    }
   })
 }
 flush()
}
function framework(x,z,w,h,y,a=0){
 at(x,z,a,()=>{
  for(let k of [-1,1]){
   for(let i of [0,.84])cyl(k*w/2,y+h/2,-i,.129,h,beam,6)
   for(let j=0;j<h;j+=2.7)tube(k*w/2,y+j,0,k*w/2,y+j+2.7,-1,.084,steel,4)
  }
  for(let i=0;i<h;i+=3.6){
   box(0,y+i,-.33,w,.24,.84,beam)
   for(let k=-w/2;k+.5<w/2;k+=3.6)tube(k,y+i,-.35,k+3.6,y+i+3.6,-.35,.075,beam,5)
  }
 })
}
function north(){
 // Two Times Square on the wedge at 47th
 framework(-31.4,-168.4,15,88,4,-.115)
 at(-31.4,-165.9,-.115,()=>{
  for(let [k,y,w,h,g] of [['b',9,15.9,7.7,1.32],['ny',17.2,16.3,8,1.32],['coke',34,15.5,24,1.53],['watch',58.5,15.25,23,1.44],['sky',82,15.2,22,1.52],['samsung',96,16,4.2,1.6],['eye',105,12.5,12.3,1.35]])screen(0,y,0,w,h,k,g)
  box(0,2.94,-1,14,5.7,3.7,0x0d1323)
  label(0,4.67,.9,13.5,1.47,'OLIVE GARDEN','#132518','#fcf6d1',1.4,'Georgia')
 })
 at(-24,-193,-Q+pi,()=>{screen(0,17,.35,43,16,'ny');shop(27,'L E V I ’ S','#ba0015')})
 panel(-69,-170,1.06,24,22,32,'green')
 panel(-76,-192,1.79,26,27,38,'ham')
 panel(-66,-164,1.25,12,18,9,'bb')
 panel(-94,-166,.14,21,32,26,'marq')
 panel(4,-184,-Q,16,31,21,'watch')
 panel(3,-207,-Q,14,19,18,'phone')
 panel(5,-182,-.86,40,13,16,'deli',1.25)
 panel(15,-167,0,48,22,13,'u')
 panel(15,-167,0,36,16,10,'tm')
 panel(16,-164,0,61,22,10,'visa')
 // W Times Square and the run of theatre posters
 edge(-50,-88.1,-64.85,-149,w=>{
  for(let i=0;i<6;i++)at(-w/2+5.2+i*10.4,0,0,()=>{
   shop(10.32,['GIFTS  &  LUGGAGE','BROADWAY','GRAND SLAM','I ♥ NY','THEATRE GIFTS','W  HOTEL'][i],'#0b121a',i%2?'#fff':'#ff4440',5.38)
   screen(0,14.38,1,10.18,17.23,['c','ham','lion','deli','cabaret','bb'][i],1.22,i?1:5)
   box(0,23.2,1.2,10.22,.2,2.2,steel)
   for(let k=-4;k<5;k+=2.67){box(k,23.3,2.54,.64,.31,.53,beam);wall(k,23.3,2.83,.5,.15,white)}
  })
  screen(15,28,.9,26,9,'tm')
  screen(-14,29,.8,29,11,'marq')
 })
 panel(-58,-87,.26,17,15,19,'c',1.17,5)
 wall(-86,68,-130,14,16,decal(sign('W','#0b101b','#fffcf9','Times New Roman',1,156),1.85))
 // east side, 46th to 47th
 at(5.05,-119.64,-Q,()=>{
  at(-19.9,0,0,()=>shop(20,'EXPRESS','#101217','white',9))
  at(-3.45,0,0,()=>shop(13,'SOUVENIRS','#181514','#ffefac'))
  at(15.9,0,0,()=>shop(25,'McDonald’s','#251411','#fff3d8',7.26))
  screen(-.35,22,.84,14.3,29.3,'burger',1.32)
  screen(18,22.3,.71,21,27.1,'no5',1.45)
  screen(17,40,.71,22,7,'dk')
  screen(5.8,14,1.78,6.6,6.02,'arches',1.19,0)
  for(let x of [7.47,22.7])wall(x,4.36,1.2,2.53,2.53,decal(A.arches,1.39))
  box(15,5.94,.91,10.9,4.92,.5,glass(0x1f161a,.26))
  // yellow arches sculpted canopy
  box(15.016,2.038,1.372,10.436,.323,1.771,0x6b2420)
  for(let x of [10.3,15.008,19.697])box(x,1.052,1.658,.46,1.793,.48,metal(0xbc4221))
  for(let s of [-1,1])for(let k=0;k<14;k++){
   let x=15+s*2.35,t=k*pi/14,T=(k+1)*pi/14
   tube(x+2.35*cos(t),2+7*sin(t),1.72,x+2.35*cos(T),2+7*sin(T),1.72,.44,metal(0x9f4012,.54),8)
   tube(x+2.35*cos(t),2+7*sin(t),1.91,x+2.35*cos(T),2+7*sin(T),1.91,.385,lit(0xf9b900,1.237),8)
   for(let norm of [-1,1])for(let i=0;i<4;i++){
    let a=t+(T-t)*i/4
    box(x+(2.35+.189*norm)*cos(a),2+(7+.193*norm)*sin(a),2.249,.064,.068,.067,white)
   }
  }
 })
 let wrap=[[3,-101],[2.84,-94.6],...arc(10,-96,7.28,-1.36,.03),[18,-88.72]]
 band(wrap,17,13,'eps',1.37)
 band(wrap,37.2,26.7,'express',1.28)
 framework(10,-96,11,51,0)
 panel(25.7,-87.8,.04,20,15,23,'green')
 band([[4.8,-128],...arc(14,-141,10,-Q,-pi),[24,-151]],20,24,'watch')
 panel(3,-139,-1.52,41,16,12,'nas')
 flush()
}
function heart(){
 // Eagle facade
 at(-46.12,-70.7,pi-.12,()=>{
   at(-4,.2,0,()=>shop(21,'','#10111a','white',5.74,'Times New Roman'))
   screen(-3,15.9,1,19.4,17.4,'AE',1.42)
   screen(3,31.4,.62,18,13.8,'shoe',1.28)
   screen(-14.8,15,.9,3.5,17.7,'ae',1.56,5)
   label(-2.88,6.52,1.26,20,1.16,'AMERICAN EAGLE OUTFITTERS','#0a1732','#fff',1.53,'bold Times New Roman')
   framework(3.2,-.47,18.3,36.7,6)
   wall(1,41.3,0,14,3,decal(A.ae,1.52))
 })
 edge(-40.9,-58.8,-43.45,-69.8,w=>{screen(0,14,.6,w,16,'beauty');shop(w,'A E','#080918')})
 // giant continuous high-resolution wrap
 let p=[[-54,-70.17],[-42,-70.17],...arc(-40.85,-63.6,6.7,pi,Q,9),[-31.43,-17],...arc(-36.76,-14.9,5.7,Q,0,8),[-55.1,-9.2]]
 // upper paths point outward
 p=p.reverse()
 band(p,30.23,13.42,'wings',1.44,1)
 let r=p.slice(6,-6)
 band(r.slice(0,5),15.96,13.94,'tm')
 band(r.slice(4,6),15.96,13.94,'tunes')
 band(r.slice(5),15.96,13.94,'beauty')
 edge(-31.75,-17.5,-34.55,-62.8,w=>{
   for(let j=0;j<3;j++)at(-15+j*15,0,0,()=>shop(15,['SEPHORA','T-Mobile','RESTAURANTS'][j],['#05070a','#d20062','#151819'][j],'white',8.25))
   box(0,8.4,0,w,1,2.4,black)
   for(let j=-21;j<22;j+=3){
    box(j,4,.31,.39,8,1.02,steel)
    flat(j,7.88,1,.35,.4,white)
   }
   wall(0,37.64,.3,32,1.26,decal(A.mar,1.43))
 })
 panel(-40,-8.39,.09,16,17,14,'spotify')
 panel(-49,-8.32,.07,39,21,4,'mar')
 // TSX / Palace
 at(5.19,-37.7,-Q,()=>{
   for(let i=0;i<4;i++)at(-22.8+i*15,0,0,()=>shop(15,['I ♥ NY','PALACE  THEATRE','SKECHERS','OLIVE GARDEN'][i],'#101320','#fff7cd',5.65))
   screen(-14,22,.75,28.8,31,'phone',1.43)
   screen(-14,42,.69,28.9,8,'lg2',1.35)
   screen(14,16,.9,26.5,19.5,'ny',1.4)
   screen(14,33,.66,26.9,13.5,'piano',1.46)
   screen(12,49,.68,18.4,17.8,'eye',1.39)
   for(let j=-27;j<27;j+=5)box(j,25,.22,.17,37,1,steel)
   box(-6,5.02,2,18.1,1.41,4.1,black)
   label(-6,5.02,4.08,17.9,1.22,'★   P A L A C E    T H E A T R E   ★','#1b0b08','#ffec91',1.72)
   for(let j=-15;j<3;j+=.55)box(j,4.32,4.068,.22,.13,.13,white)
   screen(-14,14,2.74,2.67,16,'bb',1.35,5)
 })
 framework(14,-8.57,15,51,0)
 band([[4.25,-20],...arc(14.2,-18,10,-Q,0),[27,-8]],22,26,'beauty')
 panel(33,-7.96,.05,22,14,24,'lion')
 // 1540 Broadway
 edge(10.17,11.43,18.27,60.25,w=>{
  for(let i=0;i<3;i++)at((i-1)*16.49,.22,0,()=>shop(16.48,['M·A·C','STORE','FOREVER 21'][i],'#080813',i===1?'#ff131b':'white',10.2,i===1?'Brush Script MT':'bold Arial'))
  screen(-19,18,1.22,9.5,16.1,'green')
  screen(-2,19.7,1.21,23.8,18.95,'wings')
  screen(17.3,19.7,1.22,14.7,18.95,'AE')
  screen(6,35.5,1.12,36.8,11.82,'lg')
  screen(-17.4,35.5,1.15,10.26,12.2,'watch')
  for(let j=-20;j<24;j+=3.6)cyl(j,39.7,.6,.092,8,steel,5)
  label(0,42.45,.71,30,1.97,'★    1 5 4 0     B R O A D W A Y    ★','#16131b','#f42536',1.61)
  screen(-3,47,.46,21,6,'tm')
  label(-2,10.45,1.92,14,3.43,'Disney','#101127','#ff1009',1.77,'bold Brush Script MT',162)
 })
 panel(10,9,-2.5,22,9,29,'cabaret')
 panel(11.64,7.87,pi,13,12,10,'mac')
 band([[35,70.6],[23,70.6],[17,60.56],[16.2,56]],17,19,'f')
 // 1515 Broadway, the theatre district
 at(-24,39.5,Q,()=>{
  for(let i=0;i<3;i++)at((i-1)*16.7,0,0,()=>shop(16.68,['OAKLEY','SKECHERS','LINE FRIENDS'][i],'#121318','#fffdde',7.1))
  screen(0,18,.75,48,21,'palm',1.33)
  screen(12,35,.78,23,11.5,'tm')
  screen(-12,35,.78,24,11.5,'ny')
  screen(-16.2,53,.67,15,22,'watch')
  screen(16.2,54,.74,15,24,'lion')
  for(let i=-24;i<=24;i+=3.42)box(i,23.9,1.04,.132,32.2,.26,steel)
  wall(0,6.96,1,47,1.08,decal(A.NEWS,1.54,2))
 })
 panel(-26,13.35,pi-.34,17,13,21,'c')
 panel(-36,8.76,pi,16,18,20,'lion')
 panel(-33,70.66,0,19,20,25,'shoe')
 panel(-32,70.72,0,36,20,9,'beats')
 flush()
}
function south(){
 // One Times Square, New Year's Eve ball and its steel scaffold
 framework(9,186,15.4,107,1,pi-.112)
 at(9,183.7,pi-.112,()=>{
  box(0,49,-3,13.8,96,5.7,beam)
  for(let [key,y,w,h,g] of [['u',11.4,14,7.88,1.44],['ny',23.3,13,12.66,1.4],['blue',42,13.4,22.2,1.64],['phone',65.2,13.6,22,1.52],['sony',81.4,13.7,8.6,1.3],['lg',92.3,14.44,11.4,1.73],['ton',106.6,17,4.1,1.53]])screen(0,y,.73,w,h,key,g)
  for(let x of [-6.95,6.95]){
   box(x,51,1,.17,93,.17,steel)
   for(let j=0;j<48;j++)box(x,5+j*2,1.26,.24,.54,.24,lit(0xffd09b,1.76))
  }
  for(let j=0;j<6;j++)box(0,11+j*17,-2.3,17,.44,3,0x121424)
  label(0,111,.75,10.2,3.77,'2 0 2 5','#181422','#ffcc46',1.96,'Arial Black',126)
  cyl(0,120,-1,.24,18,steel,9)
  ball(0,125,-1,2.49,2.49,2.49,{...lit(0xffcca3,1.67),b:9},18,11)
  for(let k=0;k<9;k++){let p=k*pi/9;for(let j=0;j<19;j++){let t=j*TAU/19;ball(2.52*sin(p)*sin(t),125+2.52*cos(p),2.52*sin(p)*cos(t)-1,.19,.19,.19,{...lit(pick([0x59d2ff,0xff1963,0xffee43]),1.95),b:9},4,3)}}
  
 })
 // marquee under the great arch
 at(-24.53,119,Q,()=>{
  for(let j=0;j<4;j++)at(-22.8+15.3*j,.03,0,()=>shop(15.27,['Hard Rock','ROCK SHOP','BUBBA GUMP','LIDS'][j],'#1e100e','#ffce7e',5.46))
  box(0,12,0,15,19,.5,0x292128)
  for(let i=0;i<6;i++){
   let r=8+i*.38
   for(let j=0;j<20;j++){
    let t=j*pi/20,v=(j+1)*pi/20
    tube(r*cos(t),15.6+r*sin(t),.5,r*cos(v),15.6+r*sin(v),.5,.19,i%2?0x856f69:0xae8772,5)
   }
  }
  for(let i of [-1,1])box(i*8.62,10,.48,1.73,12,1.11,0x947c73)
  for(let x=-6;x<7;x+=1.2)box(x,13,.7,.12,15,.14,steel)
  label(0,27,.77,18,3,'Paramount','#201823','#ffdd82',1.41,'Brush Script MT',116)
  for(let [w,d,z] of [[14,4,2],[9,3,5]]){
    box(0,6,z,w,3.32,d,0x3a1420)
    label(0,6,z+d/2+.02,w,3,'★   LIVE MUSIC   ★','#250e26','#ffdfa7',1.5)
    for(let i=-w/2;i<w/2;i+=.36)for(let y of [4.44,7.56])box(i,y,z+d/2+.14,.12,.15,.13,lit(0xff296b,1.9))
  }
  label(0,8.65,6.42,9,2,'Hard Rock','#1f131c','#ff721c',1.94,'bold Brush Script MT')
  for(let s of [-1,1]){
   screen(s*24.4,14,1.29,8,16,s>0?'b':'bb')
   screen(s*21,29,1.36,12,10,s>0?'ham':'c')
  }
 })
 at(-24,147,-.12,()=>{
  box(0,15,0,6,19,2,black);wall(0,14,1.2,5.6,18,decal(A.beats))
  cyl(0,17,1.4,.24,13,lit(0xff723d),8)
  ball(0,10.3,1.54,2.3,2.42,.45,lit(0xff4814),8,5)
  label(0,10,2.04,5.24,1.8,'Hard Rock','#581221','#ffb91b',1.7,'Brush Script MT')
 })
 // Times Square Studios and news ribbon
 edge(23,88.79,31,133,w=>{
   for(let j=0;j<3;j++)at(-15+j*15,.96,0,()=>shop(15,['OLD NAVY','GAP','STARBUCKS COFFEE'][j],'#101727','white',6))
   screen(3,23,1.5,35,17,'piano')
   screen(-7,42,1.42,16,18,'abc')
   screen(11,40,1.42,18,15,'tm')
 })
 let track=[[27.7,112],[32,139],...arc(43,137,11,-1.39,.07),[62,148]]
 band(track,11.49,8,'abc',1.29)
 band(track,6.58,1.48,'NEWS',1.62,2)
 for(let i=0;i<4;i++)label(28.3,27-i*2.98,132.9,2.47,2.7,'1500'[i])
 panel(30,88,pi,18,17,18,'beauty')
 // Nasdaq cylinder on 4 Times Square
 band([[75,168],...arc(51,178,10,pi,4.97,20),[52.5,220]],22,34,'ny')
 panel(41,179,-1.96,23,14,25,'watch')
 panel(56,167,-2.81,42,26,10,'nas')
 panel(43,192,-1.27,53,15,25,'beauty')
 panel(48,208,-1.26,29,18,28,'ham')
 band([[-69,230],...arc(-38,217,13,0,1.73,16),[-26,187]],22,31,'wings')
 panel(-24.2,183,Q,18,23,28,'lion')
 panel(-34,169,pi,19,20,24,'levi')
 panel(-25,272,Q,27,27,41,'phone')
 panel(-33,259,pi,19,18,28,'ham')
 panel(17,260,pi,17,22,20,'dunk')
 flush()
}
export function architecture(){start();skeleton();skyline();sideShops();north();heart();south()}
