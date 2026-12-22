import {T,Batch,use,at,pos,wall,flat,box,face,poly,tube,ball,cyl,edge,lit,metal,glass,decal,paving,solid,shade,glow,tint,rnd,pick,abs,round,min,max,cos,sin,hypot,pi,Q,TAU,clamp} from './mesh'
import {bake} from './stage'
import {sign,posters as A,paint,text,fill} from './art'
import {start,flush,shop,label,screen,panel,band,windows} from './city'
const beam=metal(0x333942,.64),steel=metal(0x878897,.72),black=0x101423,white=lit(0xffefcf,1.78)
export const rows=[-317.4,-238.4,-159,-79.5,0,79.6,159,245,329.3],ave=-9.55
export const phaseAt=(i,p)=>(p+72-(i-2)*5.7)%36
let crossing=2
export const flow=i=>i===7?0:i%2?1:-1
export const west=z=>min(-24.8,-32.5+.229*(z-9)),east=z=>max(5.8,9.9+.192*(z-12))
let curb=0x878384,asphalt=paving(0x383844),stone=paving(0x666271,1),plaza=paving(0x645e69,1),dark=paving(0x413e4a,1),paintW=paving(0xb1aca6,2),yellow=paving(0xe3a235,2)
function sidewalk(pts,m=stone){
 poly(pts,.14,m)
 for(let i=0;i<pts.length;i++)edge(...pts[i],...pts[(i+1)%pts.length],w=>{
   wall(0,.067,0,w,.142,curb);flat(0,.143,0,w,.13,paving(0x96969d,1))
 })
}
let curbX=7.5
export function boulevard(){
 start();flat(0,0,0,1600,1500,asphalt)
 for(let i=0;i<rows.length-1;i++){
   let z=rows[i],Z=rows[i+1],e=z+(i===7?9:5.6),f=Z-(i===6?9:5.6)
   let l=ave-curbX,r=ave+curbX
   sidewalk([[r,e+1.7],[r+1.8,e],[256,e],[256,f],[r+1.8,f],[r,f-1.7]],i===4||i===5?plaza:stone)
   if(i===2){
    sidewalk([[-275,e],[-55,e],[-37,f],[-275,f]])
    sidewalk([[-42,e+1],[-40,e],[l-2,e],[l,e+2],[l,f-1.2],[l-1,f],[-26,f],[-29,f-1.1]],plaza)
    poly([[-56,e],[-41,e],[-28,f],[-39,f]],.008,paving(0x494959))
   }else if(i<2){
    let a=-53+(e+159)*.216,b=-53+(f+159)*.216
    sidewalk([[-275,e],[a-5,e],[b-5,f],[-275,f]])
    sidewalk([[a+5,e],[l,e],[l,f],[b+5,f]])
   }else sidewalk([[-275,e],[l-1.7,e],[l,e+1.7],[l,f-1.7],[l-1.7,f],[-275,f]],i===3?plaza:stone)
   if(i===3||i===2){
    let xl=i===3?-21.9:-21.2
    flat(xl,.144,(e+f)/2,1.83,f-e-.4,dark)
    flat(xl-1.13,.144,(e+f)/2,.11,f-e-.4,dark)
   }
   if(i===5||i===4)at(4+(i-4)*12,(e+f)/2,.167,()=>flat(0,.144,0,1.46,f-e-2,dark))
   for(let x of [l+.28,r-.3])flat(x,.009,(e+f)*.5,.11,f-e,yellow)
   for(let j=1;j<=2;j++)for(let k=e+2;k<f-2;k+=8.1)flat(l+.37+j*4.34,.01,k,.128,3.2,paintW)
   for(let X of [-284,265]){
    let s=X<0?-1:1
    sidewalk([[X+s*9,e],[X+s*140,e],[X+s*140,f],[X+s*9,f]])
    for(let x of [-5.1,-1.7,1.7,5.1])for(let j=e+2;j<f-2;j+=9.1)flat(X+x,.011,j,.13,3.3,paintW)
    for(let x of [-8.8,8.8])flat(X+x,.011,(e+f)/2,.13,f-e,yellow)
    for(let k=-8;k<9;k+=1.06)for(let j of [-1,1])flat(X+k,.012,z+j*4,.58,3.4,paintW)
   }
   if(i>=4&&i<7){
     flat(r-.9,.005,(e+f)/2,1.52,f-e,paving(0x296b61))
     flat(r-1.69,.011,(e+f)/2,.12,f-e,paintW)
   }
   if(i>0){
    let zebra=i===7?4.8:3.45,width=i===7?18:11.2
    for(let x=l+.48;x<r;x+=1.03)for(let j of [-1,1])flat(x,.018,z+j*(width*.5-1.57),.57,zebra,paintW)
    for(let j of [-1,1]){
     let x=ave+j*(curbX+1.59)
     for(let k=-width/2+.4;k<width/2;k+=.975)flat(x,.018,z+k,zebra,.48,paintW)
     flat(ave+j*(curbX+4.25),.012,z,.41,width-.4,paintW)
     for(let k=ave+j*15;abs(k)<295;k+=j*7.7){
      for(let dz of (i===7?[-3.2,3.2]:[-1.72,1.72]))flat(k,.008,z+dz,3.3,.112,paintW)
     }
    }
    if(i===7)for(let j of [-1,1])flat(0,.011,z+j*.15,532,.081,yellow)
    flat(ave,.012,z-width*.5-1.59,14,.49,paintW)
    if(i===2||i===3)for(let x=-46;x<-20;x+=1.06)flat(x,.018,z+(i===2?3.97:-3.97),.6,3.38,paintW)
   }
 }
 flush(true)
}
export function stepsY(x,z){
 let v=clamp((-z-131.6)/16),l=-31.6-v*4.35,r=-21.17
 if(z<-131.5&&z>=-148.81&&x>l&&x<r)return .14+min(4.75,(-131.5-z)*.279)
 return .14
}
export function floorY(x,z){
 if(abs(x-ave)<7.5||rows.some((v,i)=>abs(z-v)<(i===7?9:5.6)))return 0
 if(z<-85&&z>-154&&x<-28+.207*(z+85)&&x>-37+.24*(z+85))return 0
 return stepsY(x,z)
}
export function steps(){
 start()
 const N=27
 for(let j=0;j<N;j++){
  let d=.633,x=-31.62-j*.162,y=.14+(j+1)*.176,z=-131.5-d*(j+.5),w=-21.17-x
  box(x+w*.5,y*.5,z,w,y,d,0x441824,9)
  wall(x+w*.5,y-.09,z+d*.501,w,.153,lit(0xff0632,1.68))
  flat(x+w*.5,y+.002,z,w,d,lit(0xf3052a,1.22))
  box(x+w*.5,y-.004,z+d*.42,w,.018,.053,metal(0x503342,.52))
  for(let k=1;k<8;k++)flat(x+w*k/8,y+.008,z,.025,d,0x441022)
 }
 for(let k of [-1,1]){
  let x=k<0?-31.59:-21.17,X=k<0?-35.99:-21.17
  for(let j=0;j<9;j++){
   let u=j/9,v=(j+1)/9,y=.14+4.75*u,Y=.14+4.75*v,z=-131.5-u*17.1,Z=-131.5-v*17.1
   let a=x+(X-x)*u+.044*k,b=x+(X-x)*v+.044*k
   tube(a,.19,z,a,y+1.16,z,.048,steel)
   tube(a,y+1.16,z,b,Y+1.16,Z,.055,steel)
   tube(a,y+.84,z,b,Y+.84,Z,.04,lit(0xffe0bd,1.56))
   face([[a,.16,z],[a,y,z],[b,Y,Z],[b,.16,Z]],glass(0x950016,.76))
   tube(a,y+.112,z,b,Y+.112,Z,.065,metal(0xd3bcbc,.82),7)
   tube(a,.17,z,b,.17,Z,.055,steel,7)
   shade(a,z,1.22,2,.51)
  }
  tube(X,.17,-148.66,X,6.15,-148.66,.088,steel)
  solid((x+X)/2,-140,.11,17.21,k<0?.25:0)
 }
 box(-28.5,2.414,-148.72,14.2,4.825,.766,glass(0x233645))
 at(-28.54,-149.15,pi,()=>{
   wall(0,3.66,.05,14.2,2.41,lit(0xe00b26,1.35))
   label(0,3.7,.066,5.12,2.35,'tkts','#d40b21','#fff',1.42,'Arial',178)
   for(let s of [-1,1]){
    label(s*4.7,3.63,.07,3.89,.51,'BROADWAY  •  TODAY','#d40b21','#fff',1.34)
    label(s*4.7,3.023,.07,3.9,.267,'A SERVICE OF THEATRE DEVELOPMENT FUND','#d40b21','#fff',1.26)
   }
   windows(0,1.3,0,14.2,2.3,6)
   for(let k=-6;k<6;k+=2.1){box(k,1.4,.15,.15,2.5,.35,beam);box(k+1,2.21,.27,1.88,.32,.28,lit(0xe70516))}
 })
 solid(-28.5,-148.54,14.24,.34)
 // Father Duffy
 at(-26.26,-119.93,.112,()=>{
  solid(0,0,3.72,3.19)
  shade(0,0,3.6,3)
  for(let j=0;j<4;j++)box(0,.24+.23*j,0,4.5-j*.61,.24,3.75-j*.69,0x746e68)
  box(0,2.26,-.3,1.32,2.7,1.1,0x675f60)
  box(0,4.5,-.35,1.12,4.53,.72,0x847d75)
  box(0,5.6,-.35,3.55,.91,.71,0x847d75)
  tube(0,5.6,-.78,0,5.6,.04,1.188,0x7e756f,24)
  at(0,-.795,pi,()=>{
    tube(0,5.6,.01,0,5.6,.033,1.057,0x6d6261,24)
    tube(0,5.6,.035,0,5.6,.044,.974,0x796f69,24)
    box(0,5.6,.065,.384,2.11,.106,0x8a7e73)
    box(0,5.6,.065,2.092,.385,.101,0x8a7e73)
    label(0,5.63,.126,.97,.147,'FATHER  DUFFY','#554f48','#bea67a',.67,'Georgia')
    for(let i=0;i<16;i++)box(0,4.077-.047*i,.033,.784-rnd(.124),.012,.01,0x3a3437)
    box(0,2.222,.079,.947,1.363,.193,metal(0x514238,.21))
    for(let i=0;i<18;i++)box(0,2.66-.047*i,.183,.686-rnd(.156),.015,.016,0x2a292b)
   })
  box(0,1.73,.45,2.28,1.68,1.39,0x7b756c)
  label(0,1.82,1.16,1.58,.51,'FATHER DUFFY','#473f38','#c3af83',.78,'Georgia')
  let br=metal(0x353d36,.22)
  box(0,2.52,.62,1.71,.21,1,br)
  for(let s of [-1,1]){cyl(s*.25,3.26,.68,.16,1.44,br);ball(s*.26,2.7,.72,.18,.16,.38,br)}
  cyl(0,4.27,.66,.64,1.55,br,10,.435)
  ball(0,5.31,.71,.29,.36,.33,br)
  for(let s of [-1,1])tube(s*.46,4.86,.67,s*.62,3.92,.96,.146,br)
 })
 flush()
}
const saffron=0xfa9f1e,iron=metal(0x44474a,.38),yellowCase=metal(0xe09316,.32)
function streetname(x,y,z,w,t,bg='#07503d',fg='#ffffff',h=.466){
 box(x,y,z,w+.042,h+.044,.062,0xc1c5ca)
 for(let s of [-1,1])at(x,z,s<0?pi:0,()=>label(0,y,.036,w,h,s<0&&t.includes('ONE WAY')?(t.startsWith('ONE')?'⬅  ONE WAY':'ONE WAY  ➜'):t,bg,fg,.945,'bold Arial',76))
}
function signal(x,z,y,rot=0,side=false){
 at(x,z,rot,()=>{
   box(0,y,0,.423,1.208,.396,yellowCase)
   for(let i=0;i<3;i++){
    let m=i+(side?10:0)+20*crossing,col=[0x16ffcd,0xffb400,0xff2716][i],h=y-.39+i*.39
    box(0,h,.204,.399,.38,.052,black)
    tube(0,h,.222,0,h,.239,.152,{c:col,m:7,a:m,g:1.92},12)
    box(0,h+.162,.309,.35,.043,.308,yellowCase)
    for(let s of [-1,1])box(s*.169,h+.052,.293,.035,.221,.19,yellowCase)
    glow(0,h,.39,col,1.88,1.21,m+1)
   }
   cyl(0,y+.73,0,.064,.34,iron,6)
 })
}
function walkSignal(x,z,a,ew){
 at(x,z,a,()=>{
   let y=2.57
   box(0,y,0,.598,.632,.372,yellowCase)
   box(0,y,.185,.56,.568,.046,black)
   box(0,y+.311,.241,.642,.043,.271,iron)
   let m={c:0xff531a,m:7,g:1.75,a:(ew?4:14)+20*crossing},n={c:0xfffcdf,m:7,g:1.69,a:(ew?3:13)+20*crossing}
   // Hand and walking figure
   for(let j=-1;j<=2;j++)wall(.061*j,y+.054,.211,.047,j===2?.173:.244,m)
   wall(.026,y-.067,.211,.208,.174,m)
   tube(-.12,y-.01,.221,-.039,y-.128,.221,.028,m,5)
   tube(0,y+.167,.214,0,y+.167,.225,.053,n,8)
   for(let [x,h,u,v] of [[0,.101,0,-.061],[0,.109,-.144,.014],[0,.109,.127,-.018],[0,-.046,-.112,-.214],[0,-.046,.116,-.205]])tube(x,y+h,.221,u,y+v,.221,.027,n,5)
 })
}
function post(x,z,h=10.2){
 solid(x,z,.34,.34);shade(x,z,.86,.86)
 cyl(x,h/2,z,.136,h,iron,9,.075)
 cyl(x,.48,z,.228,.7,iron,9,.169)
 cyl(x,.214,z,.294,.142,iron,8)
 for(let y of [.719,.83,1.75,h*.618])cyl(x,y,z,.153,.08,steel,9)
}
function corner(idx,x,z,s,side){
 let n=49-idx,d=flow(idx)||1
 at(x,z,0,()=>{
  post(0,0,7.56)
  let y=6.85,t=side*.48
  if(side>0){
   tube(0,y,0,-s*6.25,y+.06,t,.083,steel,7,.058)
   tube(0,y+.623,0,-s*4.335,y,t*.689,.053,steel,6)
   for(let j=1;j<=3;j++)cyl(-s*j,y+.299-j*.067,t*j/6.25,.028,.57-j*.134,iron,5)
   signal(-s*5.83,t,5.98,pi)
   if(s<0){
    at(-s*2.68,t*.5,pi,()=>streetname(0,6.41,.16,2.39,'W '+n+' St'))
   }
  }
  if(d===s||idx===7){
   tube(0,6.36,0,0,6.37,-side*3.9,.071,steel,7)
   tube(0,7.09,0,0,6.38,-side*2.97,.048,steel,6)
   signal(0,-side*3.46,5.526,-s*Q,true)
  }
  at(-s*.361,0,s>0?pi:0,()=>streetname(0,4.11,0,1.76,'W '+n+' St'))
  at(0,-side*.65,Q,()=>streetname(0,4.591,0,1.91,abs(x-ave)>12?'Broadway':'7 Av'))
  at(0,0,0,()=>streetname(-s*.72,3.576,0,1.31,d===1?'ONE WAY  ➜':'⬅  ONE WAY','#f1ede4','#14151a',.324))
  walkSignal(-s*.412,0,side>0?pi:0,false)
  walkSignal(0,-side*.462,-s*Q,true)
  if(side<0){
    box(0,1.476,-.146,.51,.65,.33,iron)
    label(0,1.41,.025,.28,.14,'NYC','#121f3e','#fbfaf1',1.16)
  }
 })
}
function lamp(x,z,dir,both=false){
 let h=10.6
 post(x,z,h+.42)
 at(x,z,dir,()=>{
   for(let s of (both?[-1,1]:[1])){
    tube(0,h,0,2.94*s,h+.452,0,.071,steel,7,.054)
    tube(0,h-.66,0,2.08*s,h+.288,0,.042,steel,6)
    tube(s*.8,h+.11,0,s*.8,h-.296,0,.028,steel,5)
    box(s*3.24,h+.441,0,1.16,.141,.39,iron)
    box(s*3.22,h+.372,0,1.1,.061,.32,white)
    glow(s*3.22,h+.301,0,0xffe9a9,4.11,.49)
   }
   box(0,8.24,0,.22,1.1,.224,steel)
   tube(0,9.129,0,-.682,9.129,0,.044,steel,5)
   ball(-.681,8.865,0,.187,.223,.16,iron,7,4)
   if(!both){
    box(0,4.362,0,.442,.682,.192,0xa7a9b2)
    label(0,4.431,.106,.427,.339,'NO STANDING','#b50010','#fff',1.13,'bold Arial',48)
    label(0,4.135,.106,.427,.2,'ANYTIME','#e7e3da','#b60007',.94)
   }
 })
}
function flag(x,z,h,a){
 at(x,z,a,()=>{
   post(0,0,h)
   ball(0,h,0,.139,.146,.139,lit(0xf9d282,.93),7,4)
   let mat={t:A.flag,m:8,g:1.23}
   for(let j=0;j<14;j++){
    let u=j/14,v=(j+1)/14
    const p=t=>[t*4.44,h-.28-t*t*.76,.22*sin(t*6)]
    let l=p(u),r=p(v)
    face([[l[0],l[1]-2.34,l[2]],[r[0],r[1]-2.34,r[2]],r,l],mat,[u,0,v,0,v,1,u,1])
   }
 })
}
function bollard(x,z,k=true){
 let h=rnd(.904,.952)
 cyl(x,.14+.5*h,z,.122,h,steel,8,.104)
 cyl(x,h+.102,z,.112,.053,iron,8)
 cyl(x,h+.143,z,.106,.036,steel,8)
 if(k)shade(x,z,.41,.47)
}
function hydrant(x,z){
 at(x,z,0,()=>{
   shade(0,0,.61,.62);solid(0,0,.31,.31)
   cyl(0,.512,0,.156,.74,black)
   for(let y of [.193,.617,.819,.904])cyl(0,y,0,.178,.063,iron,9)
   tube(-.244,.661,0,.244,.661,0,.079,steel,8)
   ball(0,.937,0,.176,.113,.176,steel,8,4)
   cyl(0,1.06,0,.061,.077,iron,5)
 })
}
function trash(x,z,a){
 at(x,z,a,()=>{
  shade(0,0,.88,.82);solid(0,0,.741,.626)
  box(0,.754,0,.739,1.21,.683,0x252132)
  box(0,1.332,0,.765,.084,.703,iron)
  for(let s of [-1,1])at(0,0,s<0?pi:0,()=>{
   wall(0,.61,.351,.56,.634,decal(A.ny,.71))
   label(0,1.22,.352,.568,.169,'TRASH','#191d29','#e0eee3',.88)
   box(0,1.049,.364,.54,.164,.05,0x060812)
   box(0,1.112,.401,.513,.027,.083,steel)
  })
 })
}
function planter(x,z){
 at(x,z,0,()=>{
  shade(0,0,1.46,1.46);solid(0,0,1.3,1.3)
  cyl(0,.585,0,.461,.862,iron,10,.766)
  cyl(0,1.019,0,.802,.057,steel,12)
  for(let j=0;j<52;j++){
   let u=rnd(-.71,.71),v=rnd(-.62,.62),h=rnd(1.19,1.68)
   face([[u*.552,.94,v*.72],[u-.15,h-.11,v*.93],[u,h,v],[u+.09,h-.142,v*.94]],pick([0x435338,0x44523b,0x694641,0x516538,0x1d392f]))
   if(j%3===2)ball(u,h,v,.074,.067,.078,pick([0xc68039,0x9b4035,0x9f7139]),4,2)
  }
 })
}
function bench(x,z,w=4.8,a=.139){
 at(x,z,a,()=>{
   box(0,.413,0,1.169,.546,w,metal(0x49404a,.31))
   box(0,.693,0,1.19,.057,w+.026,metal(0x746875,.26))
   box(.531,.261,0,.122,.078,w,lit(0xffb245,1.22))
   solid(0,0,1.14,w);shade(0,0,1.414,w*.965)
   for(let y of [-1,1])box(0,.425,y*w*.51,.786,.342,.084,0x242533)
 })
}
function cafe(x,z,a,open){
 at(x,z,a,()=>{
  shade(0,0,1.332,1.34,.47)
  solid(0,0,1.36,1.39)
  let red=metal(0xbe1326,.219)
  cyl(0,.898,0,.491,.056,red,12)
  cyl(0,.563,0,.058,.74,beam,6)
  cyl(0,.174,0,.282,.136,iron,8)
  cyl(.18,.997,0,.046,.151,0xe1dad6,7,.064)
  if(open){
    cyl(0,1.48,0,.026,2.48,iron,6)
    cyl(0,2.427,0,1.231,.449,0xbd1429,10,.093)
    cyl(0,2.174,0,1.231,.124,red,10)
    cyl(0,2.69,0,.045,.117,steel,6)
  }
  for(let s of [-1,1])at(.81*s,rnd(-.2,.2),-s*Q+rnd(-.42,.42),()=>{
    box(0,.583,0,.42,.042,.441,red)
    for(let y of [.952,1.046])box(0,y,-.285,.416,.068,.033,red)
    for(let k of [-1,1]){
     tube(.173*k,.174,.186,.173*k,1.104,-.291,.014,red,4)
     tube(.173*k,.174,-.193,.173*k,.596,.192,.015,red,4)
    }
  })
 })
}
function kiosk(x,z,a,front,back){
 at(x,z,a,()=>{
  shade(0,0,1.87,1.27);solid(0,0,1.595,.483)
  box(0,1.79,0,1.54,3.3,.417,iron)
  box(0,.322,0,1.584,.33,.466,black)
  for(let s of [-1,1])at(0,0,s<0?pi:0,()=>{
   screen(0,1.85,.387,1.33,2.501,s>0?front:back,1.29,1,.061)
   label(0,3.277,.374,1.461,.29,'Times Square','#0e0e14','#fff',1.29)
  })
 })
}
function cart(x,z,a){
 at(x,z,a,()=>{
  solid(0,0,2.88,1.45);shade(0,0,2.61,1.52)
  box(0,.846,0,2.433,1.214,1.163,steel)
  for(let s of [-1,1]){
   tube(.736*s,.454,-.726,.736*s,.454,.723,.298,black,12)
   tube(.736*s,.454,-.731,.736*s,.454,.734,.201,steel,10)
   box(s*1.167,1.723,.55,.071,1.738,.078,steel)
   box(s*1.167,1.723,-.55,.071,1.738,.078,steel)
  }
  box(0,1.41,0,2.786,.095,1.52,chromeMat)
  box(0,2.467,0,2.68,.267,1.521,iron)
  label(0,2.468,.775,2.63,.231,'HOT DOGS   ★   PRETZELS   ★   GYRO','#d31910','#ffe256',1.5)
  box(0,2.314,0,2.46,.043,1.48,white)
  for(let k=0;k<12;k++)cyl(-1+k*.139,1.582,.516,.054,.249,lit(pick([0xf92c19,0xfad619,0xcefdff,0x2266e9]),.94),6,.043)
  for(let j=-2;j<3;j++){
   wall(j*.461,.952,.596,.444,.742,decal([A.coke,A.arches,A.coke,A.arches,A.coke][j+2],1.33))
   box(j*.5,2.146,.602,.467,.22,.024,0xf3a51a)
   label(j*.5,2.144,.629,.453,.192,['$4.00','$6.00','$9.00','$6.00','$3.00'][j+2],'#ffbd14','#14101a',1.16)
  }
  glow(0,2.227,.461,0xffd09b,2.76,.58)
  for(let i of [-1,1])at(i*.813,0,0,()=>{
   cyl(0,2.818,0,.027,1.05,iron,6)
   for(let j=0;j<8;j++)at(0,0,j*pi/4,()=>{
     let m=j%2?lit(0xffbb00,1.16):lit(0x00369c,1.25)
     face([[-.38,2.714,.91],[.38,2.714,.91],[0,3.29,0]],m)
     box(0,2.632,.914,.752,.168,.01,m)
     if(j%2===0)label(0,2.626,.929,.728,.155,'SABRETT','#083fa2','#fde201',1.39,'italic bold Arial')
   })
  })
 })
}
const chromeMat=metal(0xbcbcc7,.78)
function subway(x,z,a){
 at(x,z,a,()=>{
  solid(0,0,3.66,7.56);shade(0,0,3.36,6)
  let green=metal(0x122921,.38)
  box(0,.177,0,3.6,.064,7.66,0x0a0e14)
  for(let j=0;j<15;j++)flat(0,.218,3.36-j*.293,3.5,.058,0x716b68)
  for(let s of [-1,1]){
   for(let j=0;j<=23;j++)cyl(1.786*s,.657,-3.74+.325*j,.024,1.1,green,4)
   box(1.78*s,1.2,0,.112,.111,7.91,green)
   cyl(1.78*s,1.37,3.455,.116,2.64,green,7)
   ball(1.78*s,2.82,3.455,.232,.251,.232,lit(0x45d683,1.49),10,6)
   glow(1.78*s,2.84,3.455,0x41ffbb,1.492,.39)
  }
  box(0,2.467,3.461,3.634,.673,.166,green)
  label(0,2.589,3.562,3.445,.32,'Times Sq – 42 St Station','#0a1017','#fff',1.3)
  for(let j=0;j<9;j++){
   let bg=j<3?'#d51731':j===3?'#852699':j===4?'#67707a':'#ffb932'
   label(-1.428+j*.355,2.284,3.563,.274,.232,'1237SNQRW'[j],bg,j>4?'black':'white',1.44)
  }
  at(0,-3.748,pi,()=>{
    box(0,.786,0,3.613,1.27,.119,green)
    label(0,.923,.085,3.27,.417,'Subway   ●  42 Street','#080a0f','#fff',1.23)
  })
 })
}
function police(){
 at(7.11,175.39,pi-.106,()=>{
  solid(0,0,8.652,12.6)
  box(0,2.106,0,8.664,4.152,12.532,steel)
  for(let s of [-1,1])at(4.34*s,0,Q*s,()=>{
   windows(0,2.4,.035,12.515,2.204,3)
   label(0,3.923,.181,12.5,1.154,'N Y P D     ★     POLICE','#0c1c6b','#d4f7ff',1.27)
   wall(0,5.715,.026,12.5,2.5,decal(A.flag,1.45))
  })
  windows(0,2.19,6.282,8.6,2.363,6)
  box(0,4,6.605,9.005,1.486,1.182,black)
  label(0,4,7.226,8.82,1.39,'N.Y.P.D.   POLICE','#0c1f4f','#70dfff',1.78)
  for(let s of [-1,1])cyl(s*4.191,2.4,6.455,.142,4.8,iron)
  box(0,5.574,0,8.661,2.94,12.47,0x262c32)
  wall(0,5.857,6.312,8.58,2.3,decal(A.flag,1.49))
  for(let j=0;j<9;j++)box(-4+j,7.187,5.89,.331,.088,.351,white)
  cyl(3.52,10,-.03,.05,11,steel,7)
 })
 // US Armed Forces recruiting station
 at(3.62,138.95,pi-.111,()=>{
   solid(0,0,4.31,10.616)
   box(0,2.67,0,4.361,5.25,10.611,metal(0x777581))
   label(0,4.255,5.337,4.34,1.311,'U.S. ARMED FORCES','#0c1524','#fff8de',1.38)
   windows(0,1.865,5.334,4.345,2.997,2)
   for(let s of [-1,1])at(2.186*s,0,s*Q,()=>{
    wall(0,3.212,0,10.552,3.87,decal(A.flag,1.38))
    for(let y=0;y<11;y++)box(0,1.26+y*.352,.017,10.576,.058,.069,steel)
   })
 })
}
function barrier(x,z,n,a=0){
 at(x,z,a,()=>{
  for(let k=0;k<n;k++){
   let X=k*2.37
   box(X,.593,0,2.337,.869,.377,0x77767b)
   box(X,.368,0,2.375,.442,.628,0x878389)
   shade(X,0,1.8,.98)
  }
  solid((n-1)*1.18,0,n*2.37,.457)
 })
}
export function furniture(){
 start()
 for(let i=1;i<rows.length-1;i++){
  crossing=i;let Z=rows[i],h=i===7?9.76:6.44
  for(let s of [-1,1]){
   for(let j of [-1,1]){
    let x=ave+s*8.55,z=Z+j*h
    corner(i,x,z,s,j)
    if(j===s)trash(x+.883*s,z+1.26*j,s<0?Q:-Q)
    if(j>0)hydrant(x+.1*s,z+4.751)
   }
   for(let j=0;j<3;j++){
    let x=ave+s*8.48,z=Z+h+10+j*20.72
    lamp(x,z,s>0?pi:0)
    if(j===1)trash(x,z+2.21,s>0?Q:-Q)
    if(i>1&&i<7)for(let k=0;k<9;k++)bollard(ave+s*8.11,z-9.82+k*2.365,k%3===0)
   }
   for(let j=0;j<4;j++){
    let x=ave+s*(26+j*23.32)
    lamp(x,Z+h,(i+j)%2?Q:-Q)
    lamp(x+6,Z-h,-Q)
    if(j===0&&s<0||i>3&&s>0)for(let k=-3;k<4;k++)bollard(x+k*1.681,Z+h)
   }
  }
  flush()
 }
 for(let x of [-284,265]){
  for(let i=1;i<8;i++){
   for(let s of [-1,1]){
    crossing=i;let z=rows[i]+s*(i===7?9.9:6.51)
    post(x+s*9.777,z,7.8);signal(x+s*9.31,z,5.732,0)
    lamp(x+s*9.78,rows[i]+32,s>0?pi:0)
   }
  }
  flush()
 }
 flag(-19.07,-118.4,15.51,.27);flag(-37.81,-122.2,15.61,pi+.36)
 flag(1.78,132,13.62,.28);flag(12.51,168,14.25,.23)
 for(let j of [0,1,3])lamp(-38.01+.21*j*15.37,-150.02+j*15.37,0,true)
 for(let j=0;j<3;j++)lamp(-31.36+.17*j*23,-57.41+j*23,0,true)
 for(let j=0;j<4;j++)lamp(10.04+.173*j*26,48.26+j*26,.18,true)
 flush()
 for(let [x,z] of [[-32,-102],[-35,-114],[-32.9,-97],[-29.2,-66],[-27.46,-53],[-25,-39],[-24,-25],[6.2,34],[9,51],[13,99],[17,116],[18.9,137],[21.43,162],[26.2,189],[28.64,207],[33,222]])bench(x,z)
 for(let [x,z] of [[-34.37,-102.33],[-32.5,-107.44],[-29.92,-91.76],[-24,-67],[-26.4,-49],[-22.35,-32],[-22.48,-24],[5.71,18],[4.39,53.5],[8.8,61],[8.68,92],[18.43,115],[24,162],[28,177],[29.1,206]])planter(x,z)
 for(let i=0;i<12;i++)bollard(-38.82+i*1.78,-85.33)
 for(let i=0;i<9;i++)bollard(-33.14+i*1.78,-73.43)
 for(let j=0;j<9;j++)bollard(-30.08+j*1.48,-6.14)
 for(let j=0;j<9;j++)bollard(-.18+j*1.64,85.7)
 for(let j=0;j<12;j++)bollard(-.18+j*1.72,152.72)
 for(let j=0;j<12;j++)bollard(-.18+j*1.72,165.19)
 flush()
 cart(-35.6,-93.7,1.36)
 cart(-42,-130,1.19)
 cart(1.59,-52.61,-2.23)
 cart(-28,-11.98,2.67)
 cart(10.82,68.65,-2.48)
 cart(-21.17,95.2,1.19)
 cart(9.3,192,-1.63)
 kiosk(-19.62,-96.91,pi,'phone','beauty')
 kiosk(-29.54,-65.82,pi-.19,'ny','coke')
 kiosk(-22.18,-22.28,.09,'AE','watch')
 kiosk(6.44,29,.16,'ham','phone')
 kiosk(20.07,146,.16,'marq','watch')
 kiosk(24.34,179,.17,'beauty','lion')
 flush()
 for(let [x,z,a] of [[-30.5,-102.92,0],[-31.22,-111.22,.69],[-34.9,-106.28,1.75],[-25,-61.21,0],[-26.33,-57.02,1.22],[-22.39,-46,.37],[-26.59,-45.58,.06],[-26.53,-37.3,1.89],[4.76,47,1.43],[6.9,43,.783],[10.22,52.56,.19],[14.75,109,1.14],[15.91,104,1.86],[20.37,125,.17],[17.77,122,1.96],[25.27,197,1.3],[23.74,194,2.45],[29.7,212,2.38]])cafe(x,z,a,rnd()<.56)
 barrier(-.956,21.15,6,Q)
 barrier(-.956,61.17,6,Q)
 barrier(-18.31,120.3,6,Q)
 subway(37.5,219,pi-.22)
 subway(-20.378,212,.01)
 police()
 flush()
}
export const steam=[]
function steamStack(x,z,short=false){
 at(x,z,0,()=>{
  if(short){
    cyl(0,.052,0,.451,.107,iron,18)
    for(let j=-4;j<5;j++)flat(0,.109,.069*j,.525,.03,0x030611)
    steam.push([x,.16,z,1.15])
  }else{
    solid(0,0,1.292,1.294)
    box(0,.25,0,1.17,.203,1.22,iron)
    for(let j=0;j<7;j++)cyl(0,.56+.41*j,0,.347,.413,j%2?0xeae6e3:0xdd3d18,14)
    cyl(0,3.257,0,.37,.104,iron,14)
    cyl(0,3.312,0,.344,.01,0x141522,14)
    for(let s of [-1,1])at(0,s*.864,s>0?0:pi,()=>{
     box(0,.833,0,1.15,.32,.322,0xd8541f)
     box(0,.511,0,1.16,.33,.71,0xdd421e)
     for(let j=-2;j<3;j++)wall(j*.226,.811,.166,.091,.228,lit(0xffcba2,.79))
     ball(.467,1.087,0,.086,.101,.071,lit(0xff820e,1.81),7,4)
     glow(.467,1.103,0,0xff6216,.91,.67)
    })
    shade(0,0,1.649,1.927)
    steam.push([x,3.31,z,1.417])
  }
 })
}
function wayfinding(x,z,a){
 at(x,z,a,()=>{
  solid(0,0,.38,.38)
  shade(0,0,.818,.818,.49)
  cyl(0,2.33,0,.087,4.43,iron,9)
  for(let s of [-1,1])at(0,0,s>0?0:pi,()=>{
    box(0,3.142,.114,1.662,1.33,.09,0x10131a)
    label(0,3.559,.171,1.54,.332,'Times Square','#11141b','#fff',1.265)
    label(0,3.12,.171,1.525,.206,'42 St   ●   Subway   ↑','#11141b','#ffcc34',1.15)
    label(0,2.789,.171,1.525,.194,'↓   TKTS    •    W 47 St','#11141b','#eaede8',1.15)
    box(0,4.255,.081,.619,.791,.122,0xe15a23)
    label(0,4.255,.154,.599,.773,'i','#e85814','#fff',1.43,'bold Georgia')
  })
 })
}
function manhole(x,z,r){
 cyl(x,.017,z,r,.02,metal(0x282635,.41),20)
 cyl(x,.031,z,r*.9,.009,0x303039,18)
 for(let j=-3;j<4;j++)flat(x,.037,z+j*r*.22,r*(1.6-abs(j)*.18),.023,0x191819)
}
export function detailStreets(){
 start()
 for(let j=1;j<8;j++){
  let v=rows[j]
  for(let k=0;k<3;k++)manhole(ave+rnd(-5,5),v-21*k+.1,.313+rnd(.17))
  for(let s of [-1,1]){
    for(let k=0;k<2;k++){
     let z=v-13.81-41.9*k
     let x=ave+s*7.16
     box(x,.034,z,.66,.038,1.112,0x181925)
     for(let i=-5;i<6;i++)box(x,.065,z+.088*i,.639,.026,.031,iron,12)
    }
  }
 }
 flush()
 for(let i of [1,2,3,4,5,6,7]){
  let z=rows[i]
  for(let p=0;p<3;p++)at(-14.43+4.31*p,z-16,0,()=>{
   flat(0,.024,0,.182,3.016,paintW)
   face([[-.618,.024,.69],[0,.024,2.288],[.618,.024,.69],[0,.024,.938]],paintW)
  })
 }
 flush(true)
 steamStack(-1.17,-104.52);steamStack(-18.42,38.9)
 steamStack(-4.714,-70.61,true);steamStack(-15.72,94.96,true)
 steamStack(-1.15,152.372);steamStack(-14.37,-184.26,true)
 wayfinding(-19.29,-64.39,-.176)
 wayfinding(2.3,32.26,.195)
 wayfinding(8.59,91.7,pi-.22)
 wayfinding(18.74,165.774,.164)
 flush()
}
