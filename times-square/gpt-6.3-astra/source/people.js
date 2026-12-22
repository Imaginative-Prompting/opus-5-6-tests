import {faceTexture} from './art'
import {T,Batch,use,at,face,wall,flat,box,cyl,tube,ball,lit,metal,glass,decal,solids,tint,rgb,pi,TAU,Q,cos,sin,atan2,clamp,pick,rnd,abs,max,min,hypot,floor} from './mesh'
import {instances,lights,shadow,U,economy} from './stage'
import {ave,flow,rows,floorY,east,west,phaseAt} from './street'
const skin={c:0xfac19e,b:3},hair={c:0x986342,b:4},shirt={c:0xffffff,b:1},jeans={c:0xffffff,b:2},shoe=0x20202b,sole=0xa79f9a
const over=[0x111623,0x303342,0x141723,0x484651,0x262b37,0x192739,0x612335,0x273b45,0x866148,0x444453,0xbb967e,0x294056,0x9d3140,0xac2d1d,0x9a203a,0xb27d42,0x96535a,0x233337,0x65626b,0x33313d,0xca9a39,0x1b1e29,0x242231,0xe0cec2,0x146572,0x4f6473,0x121725,0x908c83,0x415476,0x0f1221]
const under=[0x181a21,0x222738,0x2f3848,0x182537,0x1a1822,0x1f2736,0x455477,0x806f63,0x434354,0x363943]
const models=[],people=[]
// Sections in the transverse plane, with smoothly interpolated normals.
function loft(x,z,rings,m,n,cap=true){
 let P=[],N=[]
 for(let i=0;i<rings.length;i++){
  let [y,w,d,v=0,h=0]=rings[i],p=[],ns=[],p0=rings[max(0,i-1)],p1=rings[min(i+1,rings.length-1)]
  let dy=(p0[1]-p1[1])/(p1[0]-p0[0]+.001)
  for(let j=0;j<n;j++){
   let s=sin(j*TAU/n),c=cos(j*TAU/n)
   p.push([x+h+w*s,y,z+v+d*c]);ns.push([s,clamp(dy,-1,1),c])
  }
  if(i)for(let j=0;j<n;j++){let k=(j+1)%n
   face([P[j],P[k],p[k],p[j]],m,null,[N[j],N[k],ns[k],ns[j]])
  }
  if(cap&&i===0)face(p.slice().reverse(),m)
  P=p;N=ns
 }
 if(cap)face(P,m)
}
function human(id,lod){
 let b=new Batch;use(b)
 let femme=id%2,hood=id===2||id===5,coat=id===4||id===3||id===7,cap=id===6||id===5,bag=id===2||id===1,phone=id===7||id===0
 let near=lod===0,mid=lod<2,n=near?10:mid?6:4
 let width=femme?.187:coat?.241:.219
 let sneaker=id===0||id===1||id===5?0xbab9b4:shoe
 for(let s of [-1,1]){
   let x=s*(femme?.095:.107)
   b.joint=s<0?1:3
   let r=femme?.089:.104
   if(near){
    loft(x,0,[[.431,r*.77,.078,.013],[.543,r*.79,.083,.013],[.716,r,.11,-.002],[.88,r*.99,.113,-.017],[.976,r*.875,.087,-.023]],jeans,8)
   }else tube(x,.455,.014,x,.944,-.015,r*.78,jeans,n,r*.997,false)
   b.joint++
   if(near){
    loft(x,0,[[.114,r*.667,.071,-.014],[.14,r*.76,.075,-.024],[.196,r*.679,.067,-.021],[.36,r*.813,.085,-.015],[.47,r*.75,.076,.015],[.521,r*.733,.078,.012]],jeans,8)
    loft(x,0,[[.012,.07,.143,.028],[.043,.075,.147,.028],[.095,.071,.139,.031],[.156,.071,.086,-.027],[.211,.058,.064,-.024]],sneaker,8)
    loft(x,0,[[.013,.071,.15,.03],[.036,.075,.147,.03]],sole,8,false)
   }else{
    tube(x,.092,-.013,x,.53,.012,r*.655,jeans,n,r*.821,false)
    box(x,.067,.034,.14,.11,.25,sneaker,12)
   }
 }
 b.joint=0
 let w=width
 if(near){
  let trim=coat?.799:.856
  loft(0,0,[[trim,w*1.169,.18,-.012],[trim+.033,w*1.149,.179,-.012],[1.023,w*1.036,.163,-.016],[1.113,w*(femme?.832:.945),.129,-.017],[1.253,w*.966,.148,.007],[1.372,w*1.053,.138,.004],[1.428,w*.971,.118,0],[1.476,w*.49,.095,0]],shirt,n)
  if(id===6||id===2){
    for(let j=0;j<2;j++)loft(0,0,[[1.216+j*.072,.225,.157],[1.24+j*.072,.229,.156]],id===2?0x17151a:0x979793,10,false)
  }
  if(!hood){
   for(let s of [-1,1]){
    face([[0,1.26,.157],[.124*s,1.437,.076],[.068*s,1.494,.089]],id===3?0xe8dfdb:0x202336)
    tube(.169*s,1.027,.093,.124*s,.965,.13,.009,0x302a34,4)
   }
   tube(0,1.23,.15,0,.936,.137,.0045,0x211e27,3)
  }
  if(bag){
    loft(0,-.168,[[.941,.125,.083],[.994,.182,.122],[1.176,.19,.129],[1.329,.17,.119],[1.381,.125,.091]],0x242330,8)
    box(0,1.104,-.271,.28,.156,.064,0x313541)
    for(let s of [-1,1]){
     tube(s*.131,1.438,.005,s*.168,1.133,.114,.026,0x17191d,5)
     tube(s*.131,1.438,.005,s*.125,1.291,-.19,.028,0x17191d,5)
    }
  }
  cyl(0,1.486,.021,.078,.213,skin,8)
  if(hood){
    loft(0,-.075,[[1.302,.114,.126],[1.421,.198,.175],[1.526,.146,.168]],shirt,9)
    for(let s of [-1,1])tube(s*.049,1.457,.122,s*.074,1.236,.167,.005,0x9e9ba6,3)
  }
  if(coat){
    let scarf=id===4?0x84273c:id===7?0xd0af95:0x392637
    loft(0,.015,[[1.405,.113,.108],[1.425,.14,.119],[1.483,.146,.123],[1.508,.108,.089]],scarf,10)
    loft(0,.14,[[1.176,.048,.031,.015,-.082],[1.291,.058,.038,.023,-.039],[1.45,.062,.028,0,.084]],scarf,7)
  }
 }else{
  loft(0,0,[[coat?.81:.867,w*1.103,.162],[1.37,w*1.09,.148],[1.506,w*.44,.083]],shirt,n,false)
  if(bag&&mid)box(0,1.17,-.184,.322,.409,.228,0x242330)
  if(mid&&coat)cyl(0,1.452,.02,.133,.104,id===4?0x84273c:id===7?0xd0af95:0x392637,6)
  if(mid&&hood)cyl(0,1.42,-.071,.148,.141,shirt,6,.175)
 }
 for(let s of [-1,1]){
  let x=w*s+.009*s,arm=phone&&s===1
  b.joint=arm?0:s<0?5:6
  let z=arm?.091:-.028
  if(near){
   loft(x,0,[[1.061,.071,.075,z,.038*s],[1.142,.079,.084,z*.77,.039*s],[1.339,.088,.098,.002,.012*s],[1.398,.082,.086,0,-.001*s],[1.431,.052,.066,-.011,-.055*s]],shirt,7)
  }else tube(x+.04*s,1.1,z,x-.01*s,1.4,0,.071,shirt,n,.089,false)
  if(arm){
   tube(x+.04*s,1.091,.084,.162,1.25,.311,.079,shirt,n,.058)
   if(mid){
    ball(.148,1.26,.302,.049,.069,.04,skin,6,3)
    box(.144,1.323,.316,.086,.151,.015,0x13121c)
    box(.144,1.323,.308,.073,.134,.004,lit(0x909ebb,.96))
   }
  }else{
   if(near){
    loft(x,0,[[.837,.058,.065,.057,.031*s],[.913,.072,.077,.033,.037*s],[1.084,.083,.083,z,.038*s],[1.14,.075,.074,z,.037*s]],shirt,7)
    loft(x+.029*s,.067,[[.727,.026,.038,.032],[.763,.041,.056,.024],[.843,.041,.044],[.898,.035,.04,-.019]],skin,6)
    cyl(x+.031*s,.846,.056,.067,.036,id===5?jeans:shirt,8)
    if(s===-1&&(id===7||id===3||id===4)){
      tube(x,.776,.112,x,.62,.17,.009,0x4f3134,4)
      tube(x,.776,.07,x,.62,.007,.009,0x4f3134,4)
      box(x,.434,.095,.156,.384,.36,id===4?0x782837:0xad8c67)
    }
   }else{
    tube(x+.03*s,.804,.074,x+.04*s,1.15,z,.058,shirt,n,.078,false)
    if(mid)cyl(x+.03*s,.79,.072,.047,.118,skin,5)
   }
  }
 }
 b.joint=7
 if(near){
  let skinmap={m:9,c:0xffeee1,t:faceTexture(id),b:3}
  // The front half of the cranium curves around the original portrait texture.
  let list=[[1.504,.036,.041,.082],[1.529,.071,.073,.062],[1.581,.095,.106,.034],[1.628,.098,.107,.031],[1.654,.099,.111,.033],[1.718,.094,.107,.03],[1.764,.066,.083,.018],[1.784,.016,.028,.014]]
  let last,ln
  let J=16
  for(let i=0;i<list.length;i++){
    let [y,w,d,z]=list[i],p=[],ns=[],t=(y-1.504)/.25
    for(let j=0;j<=J;j++){
      let a=(j/J-.5)*TAU,c=cos(a),s=sin(a)
      p.push([w*s,y,z+c*d+(c>.93&&i===2?.009:0)])
      ns.push([s,[ -.82,-.48,-.09,-.11,.17,.33,.72,1][i],c])
    }
    if(last)for(let j=0;j<J;j++){
      let u=(j-4)/8,v=(list[i-1][0]-1.504)/.25
      face([last[j],last[j+1],p[j+1],p[j]],skinmap,[u,v,u+.125,v,u+.125,t,u,t],[ln[j],ln[j+1],ns[j+1],ns[j]])
    }
    last=p;ln=ns
  }
  for(let s of [-1,1]){
    ball(s*.098,1.61,.017,.017,.033,.019,skin,6,4)
    if(femme)ball(s*.112,1.581,.022,.008,.011,.008,metal(0xfcbe68),5,3)
    if(id===3||id===6){
     ball(s*.045,1.635,.139,.045,.028,.011,glass(0x090c14,.5),9,4)
     tube(s*.075,1.639,.138,s*.102,1.649,.013,.004,0x2e2121,4)
     tube(0,1.637,.144,.015*s,1.638,.143,.004,0x080917,4)
    }
  }
  loft(0,.143,[[1.589,.012,.008],[1.601,.016,.023],[1.64,.009,.001]],skin,6)
  if(femme&&!hood&&id!==1){
   loft(0,-.05,[[1.293,.08,.059,-.072],[1.391,.149,.097,-.057],[1.588,.127,.118],[1.72,.109,.116,.034]],hair,10)
   for(let s of [-1,1])loft(.093*s,.033,[[1.38,.023,.034,-.066,s*.036],[1.48,.035,.054,-.015,s*.024],[1.606,.022,.046,.004,s*.016],[1.714,.029,.052]],hair,6)
  }else{
   loft(0,-.035,[[1.54,.071,.07],[1.623,.103,.088],[1.7,.105,.087,.026]],hair,10,false)
  }
  if(id===4){
    for(let j=0;j<11;j++)ball(.082*cos(TAU*j/11),1.733+rnd(.045),.012+.095*sin(TAU*j/11),.051,.055,.058,hair,6,3)
  }
  loft(0,.017,[[1.656,.106,.112],[1.708,.122,.132],[1.76,.108,.114],[1.791,.071,.08],[1.8,.028,.041]],hair,10,false)
  if(id===1)ball(0,1.765,-.075,.085,.083,.082,hair,9,5)
  if(!cap){
   ball(.048,1.718,.079,.069,.064,.066,hair,7,4)
   ball(-.063,1.711,.06,.048,.054,.064,hair,7,4)
  }
  if(cap){
   loft(0,.023,[[1.662,.124,.133],[1.704,.135,.149],[1.786,.109,.127],[1.829,.055,.06]],id===6?0x192232:shirt,10)
   if(id===6)ball(0,1.682,.154,.127,.017,.113,0x192232,9,3)
  }
 }else{
  loft(0,.027,[[1.465,.073,.085],[1.638,.108,.122],[1.741,.097,.107]],skin,n,false)
  loft(0,.019,[[1.638,.107,.123],[1.715,.12,.137],[1.803,.046,.071]],cap?id===6?0x192232:shirt:hair,n,false)
  if(mid)tube(0,femme&&!hood&&id!==1?1.34:1.57,-.084,0,1.722,-.04,.109,hair,6,.098)
  if(mid&&id===6)box(0,1.682,.157,.211,.02,.16,0x192232)
 }
 return instances(b,550,lod===2?'far':lod===1?'middle':'body')
}
function addPerson(x,z,yaw,kind,route=null,seed=-1){
 let jacket=pick(over),pants=pick(under),height=rnd(.91,1.081),shape=rnd(.87,1.17)
 people.push({x,z,yaw,kind,route,speed:rnd(1.02,1.68),id:seed<0?floor(rnd(8)):seed,height,shape,phase:rnd(TAU),idle:rnd(67),stride:route?1:0,skin:pick([.43,.56,.71,.81,.94,.94,1,.89,1.02]),hair:pick([.24,.25,.27,.33,.46,.64,.73,.9,1.52]),jacket:rgb(jacket),pants:rgb(pants),lastX:x,lastZ:z,pass:rnd(.58,1.45),vx:0,vz:0})
}
function route(x,z,X,Z,kind,ratio=rnd()){
 let k=0
 for(let i=1;i<rows.length;i++)if(abs((Z+z)/2-rows[i])<abs((Z+z)/2-rows[k]))k=i
 let line={x,z,X,Z,k,d:hypot(X-x,Z-z),t:ratio,dir:pick([-1,1])}
 addPerson(x+(X-x)*ratio,z+(Z-z)*ratio,atan2((X-x)*line.dir,(Z-z)*line.dir),kind,line)
}
export function crowd(){
 bicycles()
 for(let j=0;j<3;j++){
  let a=[]
  for(let k=0;k<8;k++)a.push(human(k,j))
  models.push(a)
 }
 for(let i=0;i<rows.length-1;i++){
  let lo=rows[i]+(i===7?10.27:6.36),hi=rows[i+1]-(i===6?10.27:6.36)
  // Pedestrian flows on both sides of Seventh.
  for(let s of [-1,1]){
   let h=s>0?(i===5?17:i===4?11:4):(i===3?11:i===2?6:4)
   let n=(i<1||i>6)?20:Math.round(h*7.75)
   for(let j=0;j<n;j++){
    let u=rnd(.7,h)
    let x=ave+s*(7.74+u),a=x,b=x
    if(i===2&&s===-1){a-=1;b-=.36;lo=max(lo,-130.4)}
    if(i===6&&s===1){a=b=1.1-u*.45}
    route(a,lo,b,hi,'side')
   }
   if(i===2)lo=rows[i]+6.36
  }
  if(i>0)for(let s of [-1,1]){
   let z=rows[i]+s*(i===7?10.33:6.63)
   for(let j=0;j<(i<7?21:10);j++)route(-58,z+rnd(-.55,.78),15,z+rnd(-.52,.68),'crossEW')
   for(let j=0;j<14;j++)route(ave+s*rnd(8.68,9.69),rows[i]-22,ave+s*rnd(8.67,9.58),rows[i]+23,'crossNS')
   for(let j=0;j<18;j++)route(ave+s*18,z,ave+s*155,z+rnd(-.48,.72),'side')
  }
 }
 for(let j=0;j<97;j++)route(rnd(-35.9,-19),-72.28,rnd(-28,-18.75),-6.22,'side')
 for(let j=0;j<71;j++)route(rnd(3.91,16.29),64,rnd(9,25.63),151,'crossNS')
 for(let j=0;j<48;j++)route(rnd(16,28),170,rnd(26,39),234,'side')
 for(let j=0;j<86;j++)route(-59.8+rnd(3),-149.68,-47+rnd(-2,4),-86.23,'side')
 for(let j=0;j<70;j++)route(rnd(-35,-29),-132,rnd(-26,-22),-86,'side')
 const seats=[]
 for(let i=0;i<110;i++){
   let group=i%3,j=floor(rnd(2,26))
   let z=-131.5-.633*j-.235,x=rnd(-30.98-.146*j,-21.83)
   if(abs(x+25.51+.114*(z+147))<1.16||hypot(x+25.51,z+147)<2.73)continue
   if(seats.some(p=>hypot(p.x-x,p.z-z)<1.17))continue
   seats.push({x,z})
   let sit=rnd()<.6
   addPerson(x,z,sit?rnd(-.35,.38):rnd(-2.77,2.49),sit?'seat':'steps',null,sit?pick([0,1,2,5,6]):floor(rnd(8)))
   if(seats.length>=39)break
 }
 // sightseeing groups
 for(let [cx,cz,rx,rz,count] of [[-27,-111,5.84,17.8,18],[-28,-41,6.1,27,19],[6,42,5.9,26,10],[16,118,9,27,14],[28,202,8,27,10],[-48,-115,4,21,6]]){
  for(let j=0;j<count;j++){
   let X=cx+rnd(-rx,rx),Z=cz+rnd(-rz,rz),a=rnd(TAU)
   for(let k=0;k<3;k++){
    let q=a+k*2.09,x=X+sin(q)*.81,z=Z+cos(q)*.81
    if(hypot(x+25.33,z+106)<3.32)continue
    addPerson(x,z,q+pi,'tourist',null,k===1?7:-1)
   }
  }
 }
 for(let p of people){
  if(p.kind==='crossEW'){
    let r=p.route
    if(abs(p.x-ave)<9.54){
      p.x=ave-(10+rnd(12))*r.dir
      r.t=(p.x-r.x)/(r.X-r.x)
    }
    p.speed=rnd(1.48,1.8)
  }
  if(hypot(p.x+25.33,p.z+106)<3.8&&p.route){p.route.t=.05;p.x=p.route.x;p.z=p.route.z+2}
 }
}
function tick(p,dt,phase){
 let {route:r}=p
 if(!r)return
 phase=phaseAt(r.k,phase)
 let step=dt*p.speed/r.d*r.dir
 let x=r.x+(r.X-r.x)*(r.t+step),z=r.z+(r.Z-r.z)*(r.t+step)
 if(r.t>1||r.t<0){r.dir*=-1;r.t=clamp(r.t);step*=-1}
 if(p.kind==='crossEW'){
  let stop=ave-r.dir*(7.73+p.pass)
  if((r.x+(r.X-r.x)*r.t-stop)*r.dir<=.22&&(x-stop)*r.dir>-.05&&(phase<21.3||phase>23.5)){
   step=0;x=stop;p.vx=0
  }
 }
 if(p.kind==='crossNS'){
  for(let row of [rows[r.k]]){
   let stop=row-r.dir*((row===245?9:5.6)+p.pass)
   if((r.z+(r.Z-r.z)*r.t-stop)*r.dir<=.2&&(z-stop)*r.dir>-.02&&phase>10.5){step=0;z=stop;p.vz=0}
  }
 }
 let rate=1/max(.06,hypot(x-p.x,z-p.z))
 let vx=(x-p.x)*rate*p.speed,vz=(z-p.z)*rate*p.speed
 if(step===0){vx*=.12;vz*=.12}
 p.vx+=(vx-p.vx)*min(1,dt*9);p.vz+=(vz-p.vz)*min(1,dt*9)
 p.x+=p.vx*dt;p.z+=p.vz*dt
 if(hypot(p.x-x,p.z-z)<1.45||!step)r.t+=step
 else{
   let f=clamp(((p.x-r.x)*(r.X-r.x)+(p.z-r.z)*(r.Z-r.z))/(r.d*r.d))
   if((f-r.t)*r.dir>0)r.t=f
 }
 let a=atan2((r.X-r.x)*r.dir,(r.Z-r.z)*r.dir)-p.yaw
 p.yaw+=atan2(sin(a),cos(a))*min(1,dt*8)
}
const grid=new Map(),key=(x,z)=>floor(x)*4096+floor(z)
export function crowds(dt,time,X,Z,yaw,car){
 let sx=sin(yaw),cz=cos(yaw),phase=U.phase.value
 for(let ar of models)for(let m of ar)m.start()
 grid.clear()
 for(let p of people){
   let d=abs(X-p.x)+abs(Z-p.z)
   tick(p,dt,phase)
   if(d>95)continue
   let k=key(p.x,p.z)
   p.next=grid.get(k);grid.set(k,p)
 }
 for(let p of people){
   let dx=p.x-X,dz=p.z-Z,d2=dx*dx+dz*dz
   if(d2>(economy?121**2:146**2))continue
   let t=p.route
   if(d2<66**2){
    let k=key(p.x,p.z)
    for(let i=-1;i<2;i++)for(let j=-1;j<2;j++){
     let q=grid.get(k+i*4096+j)
     while(q){
      if(q!==p){
       let x=p.x-q.x,z=p.z-q.z,d=x*x+z*z
       if(d<.38&&d>.0001){
        let w=(.60/Math.sqrt(d)-1)*min(.42,dt*5)
        p.x+=w*x;p.z+=w*z
       }
      }
      q=q.next
     }
    }
    let d=hypot(dx,dz)
    if(!car&&d<1.65&&d>.003&&p.kind!=="seat"){
     p.x+=dx/d*(1.65-d)*min(1,dt*5);p.z+=dz/d*(1.65-d)*min(1,dt*5)
    }
    if(car&&d<11){
     let x=p.x-car.x,z=p.z-car.z,c=cos(car.a),s=sin(car.a),l=x*c-z*s,f=x*s+z*c
     if(abs(l)<2.26&&f<6.9&&f>-2.7){
      let push=Math.sign(l)*(2.32-abs(l))*dt*5;p.x+=c*push;p.z-=s*push
     }
    }
    if(p.kind!=='steps'&&p.kind!=='seat'){
     for(let q of obstacles){
      let x=p.x-q.x,z=p.z-q.z
      if(abs(x)>q.w+q.d+1||abs(z)>q.w+q.d+1)continue
      let u=x*q.c-z*q.s,v=x*q.s+z*q.c
      let du=q.w+.48-abs(u),dv=q.d+.48-abs(v)
      if(du>0&&dv>0){
       if(du<dv){
        p.x+=Math.sign(u)*du*q.c;p.z-=Math.sign(u)*du*q.s
        if(t){let k=dt*(sin(p.yaw)*q.s+cos(p.yaw)*q.c>=0?1:-1);p.x+=k*q.s;p.z+=k*q.c}
       }else{
        p.z+=Math.sign(v)*dv*q.c;p.x+=Math.sign(v)*dv*q.s
        if(t){let k=dt*(sin(p.yaw)*q.c-cos(p.yaw)*q.s>=0?1:-1);p.x+=k*q.c;p.z-=k*q.s}
       }
      }
     }
    }
   }
   if(p.kind==='side'){
    if(p.route.x<ave-7.5)p.x=min(ave-7.78,p.x)
    if(p.route.x>ave+7.5)p.x=max(ave+7.78,p.x)
   }
   if(p.kind==='crossEW'&&abs(p.x-ave)<9.2&&phaseAt(t.k,phase)<19){
     let target=ave+Math.sign(p.x-ave)*9.25
     p.x+=(target-p.x)*min(1,dt*2.4)
   }
   let stride=t?min(1,hypot(p.vx,p.vz)/1.18):0
   p.stride+=(stride-p.stride)*min(1,dt*9)
   p.phase+=dt*4.54*p.speed*p.stride/p.height
   if(dx*sx+dz*cz<-1.4||abs(dx*cz-dz*sx)>1.68*(dx*sx+dz*cz)+3.1)continue
   let lod=d2<(economy?8:11.5)**2?0:d2<(economy?26:35)**2?1:2
   let sit=p.kind==='seat'
   let y=floorY(p.x,p.z)
   if(sit)y=.14+min(27,Math.ceil((-131.5-p.z)/.633))*.176
   models[lod][p.id].push(p.x,p.z,p.yaw,p.height,p.phase,sit?-1:p.stride,p.idle,p.shape+floor(y*100+.5)*4.,...p.jacket,p.skin,...p.pants,p.hair)
   if(d2<77**2)shadow.push(p.x,y+.028,p.z,.694,.99,p.yaw,.83)
   if(d2<24**2)shadow.push(p.x,y+.03,p.z,.4,.58,p.yaw,.9)
 }
 ride(dt,X,Z,sx,cz,car)
 for(let ar of models)for(let m of ar)m.end()
}
let obstacles=[]
export function avoidProps(index){obstacles=solids.slice(index)}
let bikeMesh
const riders=[]
function bicycles(){
 let b=new Batch;use(b)
 let alloy=metal(0x81858c,.54),tire=0x171923,blue=metal(0x045aab,.41)
 for(let z of [-.49,.56]){
  for(let j=0;j<16;j++){
    let a=j*TAU/16,c=(j+1)*TAU/16
    tube(0,.355+.322*sin(a),z+.322*cos(a),0,.355+.322*sin(c),z+.322*cos(c),.034,tire,5,.034,false)
    tube(0,.355+.285*sin(a),z+.285*cos(a),0,.355+.285*sin(c),z+.285*cos(c),.011,alloy,4,.011,false)
    if(j%2===0)tube(.024,.346,z,.023,.355+.319*sin(a),z+.319*cos(a),.006,tire,3)
  }
  tube(-.067,.355,z,.067,.355,z,.039,alloy,6)
 }
 for(let s of [-1,1]){
  tube(.057*s,.355,-.49,.012*s,.295,.109,.027,blue,5)
  tube(.065*s,.355,-.49,.017*s,.852,0,.023,blue,5)
  tube(.069*s,.356,.56,.027*s,.847,.422,.022,blue,5)
 }
 tube(0,.305,.098,0,.856,.411,.054,blue,7)
 tube(0,.296,.098,0,.888,-.044,.036,alloy,7)
 tube(0,.612,.03,0,.741,.419,.061,blue,6)
 tube(0,.845,.418,0,1.154,.423,.021,alloy,6)
 tube(-.332,1.147,.461,.334,1.147,.461,.024,tire,7)
 box(0,.874,-.038,.205,.072,.297,tire)
 box(0,.838,.548,.339,.16,.24,0x232333)
 box(0,.853,.686,.092,.058,.042,lit(0xfff4db,1.62))
 box(0,.71,-.579,.076,.046,.035,lit(0xff2114,1.7))
 bikeMesh=instances(b,22,'car')
 for(let j=0;j<16;j++)riders.push({z:-327+j*41.74,s:rnd(4.1,5.32),a:j,x:-2.918+rnd(-.11,.199),id:pick([1,2,6,5]),color:rgb(pick(over))})
}
function ride(dt,X,Z,sx,cz,car){
 bikeMesh.start()
 for(let p of riders){
  let speed=p.s
  for(let i=0;i<rows.length;i++){
   let d=rows[i]-p.z-(i===7?11:7.3)
   if(d>=0&&d<7&&phaseAt(i,U.phase.value)>18.8)speed=min(speed,d*1.4)
  }
  let leader=riders[(p.a+1)%riders.length]
  if(leader.z>p.z)speed=min(speed,max(0,leader.z-p.z-2.3))
  let x=car?car.x:X,z=car?car.z:Z
  if(abs(x-p.x)<1.24&&z>p.z&&z-p.z<10)speed=min(speed,max(0,z-p.z-(car?3.82:1.63)))
  p.z+=dt*speed
  p.phase=(p.phase||0)+dt*speed*1.5
  if(p.z>368)p.z-=720
  let dx=p.x-X,dz=p.z-Z,d=dx*dx+dz*dz
  if(d>121**2||dx*sx+dz*cz<-2)continue
  bikeMesh.push(p.x,p.z,0,1,p.phase,0,0,0,1,1,1,1,1,1,1,1)
  models[d<21**2?0:1][p.id].push(p.x,p.z,0,1,p.phase,-2,p.a,.94,...p.color,.94,.05,.075,.121,.42)
  shadow.push(p.x,.022,p.z,.511,1.39,0,.84)
 }
 bikeMesh.end()
}
