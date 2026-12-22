import {T,pi,TAU,sin,cos,pick,rnd,round,floor,min,max,clamp} from './mesh'
const canvas=(w,h)=>{let c=document.createElement('canvas');c.width=w;c.height=h;return c.getContext('2d',{willReadFrequently:true})}
const A=4096, atlas=canvas(A,A),skyline=new Int32Array(A/4)
export const posters={}
let c
export function paint(name,w,h,f){
 if(posters[name])return posters[name]
 let scale=w===464&&h===168?.68:1, W=round(w*scale),H=round(h*scale);let width=Math.ceil(W/4)+2,low=1e5,left=0
 for(let i=0;i<=skyline.length-width;i++){
  let y=0
  for(let j=i;j<i+width;j++)y=max(y,skyline[j])
  if(y<low){low=y;left=i}
 }
 if(low+H+8>A){console.warn('atlas full',name);return posters['NEWS']}
 skyline.fill(low+H+8,left,left+width)
 let X=left*4+4,Y=low+4
 c=canvas(w,h)
 f(c,w,h)
 if(scale<1){let tmp=canvas(W,H);tmp.drawImage(c.canvas,0,0,W,H);c=tmp;w=W;h=H}
 for(let j=-1;j<2;j++)for(let i=-1;i<2;i++){
   let a=i?4:w,b=j?4:h
   atlas.drawImage(c.canvas,i>0?w-a:0,j>0?h-b:0,a,b,X+(i>0?w:i*4),Y+(j>0?h:j*4),a,b)
 }
 c=null
 return posters[name]=[(X+.5)/A,1-(Y+h-.5)/A,(w-1)/A,(h-1)/A]
}
export function sign(str,bg='#11141d',fg='#fff',font='bold Arial',aspect=5,h=80){
 h=min(h,str.length>5?51:79);let id=str+bg+fg+font
 return paint(id,min(422,round(h*aspect)),h,(ctx,w,h)=>{
   fill(bg);text(str,w/2,h*.52,h*.71,fg,w*.93,font)
 })
}
export function fill(s,x=0,y=0,w=c.canvas.width,h=c.canvas.height){c.fillStyle=s;c.fillRect(x,y,w,h)}
function dot(x,y,r,col,b=r,a=0){c.fillStyle=col;c.beginPath();c.ellipse(x,y,r,b,a,0,TAU);c.fill()}
function path(p,col,line=0){let shape=new Path2D(p);if(line){c.lineWidth=line;c.strokeStyle=col;c.stroke(shape)}else{c.fillStyle=col;c.fill(shape)}}
function stops(g,list){list.forEach((color,i)=>g.addColorStop(i/(list.length-1),color));return g}
function grad(x,y,u,v,...colors){return stops(c.createLinearGradient(x,y,u,v),colors)}
function rad(x,y,r,...colors){return stops(c.createRadialGradient(x,y,0,x,y,r),colors)}
function fog(x,y,r,col){fill(rad(x,y,r,col,'transparent'),x-r,y-r,r*2,r*2)}
export function text(t,x,y,h,col,w,font='bold Arial',stretch=true){
 if(!t)return
 c.save();c.translate(x,y)
 let f=font.split(' '),weight=''
 while(['bold','italic','900','600','100'].includes(f[0]))weight+=f.shift()+' '
 c.font=weight+'100px "'+f.join(' ')+'",sans-serif'
 let met=c.measureText(t)
 let k=h/72
 c.scale(w?(stretch?w/met.width:min(k,w/met.width)):k,k)
 c.textBaseline='alphabetic';c.textAlign='center';c.fillStyle=col
 c.fillText(t,0,(met.actualBoundingBoxAscent-met.actualBoundingBoxDescent)*.5)
 c.restore()
}
function noise(s=15){
 let im=c.getImageData(0,0,c.canvas.width,c.canvas.height),d=im.data
 for(let i=0;i<d.length;i+=4){let r=rnd(-s,s);d[i]+=r;d[i+1]+=r;d[i+2]+=r}
 c.putImageData(im,0,0)
}
function facade(type){
 let sz=1024
 c=canvas(sz,sz)
 const brick=type===1||type===4||type===5||type===7,store=type===6,office=type===0||type===2||type===3
 let nx=[12,8,16,12,8,10,8,9][type],ny=store?4:8,dx=sz/nx,dy=sz/ny
 let colors=['#162331','#937e79','#1b3043','#152538','#564448','#655859','#21232d','#b1a392']
 fill(colors[type])
 if(brick){
  for(let y=0;y<sz;y+=8){
   for(let x=-y%16;x<sz;x+=16)fill(pick(['#10091c0b','#00000610','#ffddbb09']),x,y,15,7)
  }
 }
 for(let j=0;j<ny;j++){
  let y=dy*j,bright=rnd()<.18,band=type===1||type===5
  if(brick){
   fill('#15122488',0,y-3,sz,4);fill('#fceede66',0,y+1,sz,3)
   fill('#14101d55',0,y+4,sz,band?7:2)
  }
  let on=store||bright,temp=0
  for(let i=0;i<nx;i++){
   let x=dx*i,a=brick?dx*.19:3,b=brick?19:store?4:10,w=dx-a*2,h=dy-b-(office?24:brick?27:7)
   if(rnd()<.45||brick){on=store||rnd()<(brick?.2:bright?.68:.26);temp=rnd()}
   if(brick){
    fill('#efdfce40',x+a-6,y+b-5,w+12,h+12)
    fill('#221b24',x+a-3,y+b-2,w+6,h+6)
    fill('#e5d4bd77',x+a-7,y+b+h+3,w+14,5)
    fill('#17131e66',x+a-5,y+b+h+8,w+11,5)
    fill('#120c1f33',x,y,5,dy)
   }else{
    fill(grad(x,y,x+dx,y,'#070b15','#344450','#182135','#0c101c'),x,y,dx,dy)
    fill('#62809a77',x,y,2,dy);fill('#0a121a',x,y+1,dx,3)
    fill('#ffffff17',x,y+dy-6,dx,2)
   }
   c.save();c.translate(x+a,y+b);c.beginPath();c.rect(0,0,w,h);c.clip()
   let warm=temp<.48, glow=warm?'#ffe1a5':'#d9f6ff'
   let color=on?warm?pick(['#bd8b62','#edc695','#af7757','#ae825d']):pick(['#819cae','#bac8cd','#637389','#b6bcc0']):pick(['#253348','#172233','#34445b','#121827','#1c293a'])
   fill(grad(0,0,0,h,color,'#070e1a'),0,0,w,h)
   if(on){
     fill('#080c2133',0,h*.4,w,h*.6)
     for(let l=0;l<4;l++)fill('#0d111c66',rnd(w),h*.4,rnd(2,13),h*.6)
     for(let l=0;l<6;l++)fill(pick(['#2c2024aa','#151e2a77','#43323477']),rnd(w),rnd(.61,.88)*h,rnd(8,30),h)
     let hh=rnd(.09,.38)*h
     fill(grad(0,0,0,h*.5,'#24253155',glow+'aa'),0,0,w,h*.37)
     fill(glow,rnd(-10,w*.2),hh,w*rnd(.42,.93),rnd(3,6))
     fill('#fffadd77',rnd(w),hh+12,w*.5,2)
     if(store){
       let storey=rnd()
       fill(grad(0,0,0,h,'#fff4ed39','#3c2331dd'),0,0,w,h)
       for(let k=0;k<4;k++){
        let Y=h*(.39+k*.15)
        if(storey<.4&&k<2)continue
        for(let l=0;l<10;l++)fill(pick(['#aa3541','#edbd7e','#77485b','#c6cec6','#425168','#332534']),l*12,Y-rnd(7,26),11,24)
        fill('#312b39',0,Y,w,7);fill('#ffedd8',0,Y+6,w,2)
       }
       if(storey<.4){
        for(let k=0;k<3;k++){
         let x=14+39*k
         dot(x,h*.44,8,'#c7ae8d',12)
         fill(pick(['#362c38','#7a3936','#ecd8ba','#b3c0d3']),x-13,h*.498,26,53)
         fill('#312733',x-11,h*.73,8,42);fill('#292232',x+2,h*.73,9,42)
        }
       }
       for(let k=0;k<7;k++){let x=rnd(w),y=rnd(.07,.28)*h;dot(x,y,3,'#fffdcd');fog(x,y,18,'#ffda8366')}
       fill(grad(0,0,w,h,'#b9dfdf41','#08153244','#0b011199'))
     }
   }
   if(!store&&rnd()<.35){
    let ht=rnd(.14,.95)*h
    fill(on?'#c8bfabc9':'#52607066',0,0,w,ht)
    for(let s=0;s<ht;s+=5)fill('#100c1944',0,s,w,1.5)
   }
   fill('#020915aa',0,0,w,4);fill('#050d19aa',0,0,4,h)
   if(type!==2){
    fill('#0e1521cc',w/2,0,3,h)
    if(brick||store||type===0)fill('#0e1521ee',0,h*.35,w,4)
   }
   if(type===2)fill('#8daac922',0,0,w,h)
   if(rnd()<.5&&!store)fill('#01061477',0,0,w,h)
   c.restore()
  }
 }
 noise(brick?10:6)
 return c.getImageData(0,0,sz,sz).data
}
export function textures(){
 window.fill=Math.round(100*skyline.reduce((a,b)=>a+b,0)/(skyline.length*A));let sheets=new T.CanvasTexture(atlas.canvas);sheets.anisotropy=4
 let data=new Uint8Array(1024*1024*4*8)
 for(let i=0;i<8;i++)data.set(facade(i),i*1024*1024*4)
 let towers=new T.DataArrayTexture(data,1024,1024,8)
 towers.wrapS=towers.wrapT=T.RepeatWrapping;towers.generateMipmaps=true;towers.magFilter=T.LinearFilter;towers.minFilter=T.LinearMipMapLinearFilter;towers.anisotropy=4;towers.needsUpdate=true
 const S=512,nt=new Uint8Array(S*S*4)
 for(let k=0;k<4;k++){
  let a=new Float32Array(S*S),n=0
  for(let st=1;st<=128;st*=2){
   let level=new Float32Array(S*S),d=S/st,g=Math.pow(st,[-3,.25,.61,-.42][k]);n+=g
   for(let i=0;i<d*d;i++)level[i]=rnd(-1,1)
   for(let j=0;j<S;j++)for(let i=0;i<S;i++){
     let u=floor(i/st),v=floor(j/st),x=i/st-u,y=j/st-v,I=(u+1)%d,J=(v+1)%d
     x=x*x*(3-2*x);y=y*y*(3-2*y)
     a[j*S+i]+=g*((level[u+d*v]*(1-x)+level[I+d*v]*x)*(1-y)+(level[u+d*J]*(1-x)+level[I+d*J]*x)*y)
   }
  }
  for(let i=0;i<a.length;i++)nt[i*4+k]=clamp(128+a[i]*[120,280,211,220][k]/n,0,255)
 }
 let grain=new T.DataTexture(nt,S,S);grain.wrapS=grain.wrapT=T.RepeatWrapping;grain.generateMipmaps=true;grain.magFilter=T.LinearFilter;grain.minFilter=T.LinearMipmapLinearFilter;grain.needsUpdate=true
 return {sheets,towers,grain}
}
// Fashion campaign artwork in a 500 x 680 portrait space.
function muse(cool){
 const skin=grad(58,240,447,255,...(cool?['#220e49','#aa3973','#ff7099','#ff9d96','#dc5897','#5a1044']:['#341c24','#8d3e2e','#dc8461','#ffd2a2','#c0785e','#6f2924']))
 const dark='#1b1022',lip=cool?'#d3055c':'#b0282f'
 path('M8 690Q-80 40 220 -50Q556 -50 471 501L540 670Z',dark)
 path('M-50 685L109 569Q200 491 133 316L379 345Q339 541 510 581L520 710Z',skin)
 path('M133 372Q221 657 383 478L365 329Z','#430e31a8')
 path('M89 137C63 224 101 371 152 433Q252 528 302 492Q409 431 421 292L440 164Q421 0 291 -25Q108 -29 89 137',skin)
 fog(234,131,189,'#ffdcba8c');fog(323,349,93,'#ffbb8988')
 fog(161,336,69,'#d416434c');fog(349,313,73,'#dc1c4255')
 for(let i of [-1,1]){
  c.save();c.translate(265+i*88,216-i*6);c.scale(i,1)
  path('M-64 -30Q-1 -96 80 -51Q18 -68 -32 -26Z',dark)
  path('M-58 4Q6 -57 68 -3Q3 27 -58 4',grad(0,-33,0,24,'#49212e','#e9d1b6','#986969'))
  dot(-4,-4,21,dark);dot(-4,-4,17,'#81624c');dot(-4,-5,12,'#1c0d16');dot(-11,-10,4,'#ffefe0')
  path('M-62 4Q-17 -59 57 -17L87 -30L58 1Q12 -39 -62 4',dark)
  for(let j=0;j<22;j++)path('M'+(j*2)+' -17q8 -3 15 -16','#2c1721',1.3)
  path('M-38 19Q-4 29 35 8Q4 30 -38 19','#552538')
  c.restore()
 }
 path('M265 213Q261 285 233 312Q232 344 291 329Q268 323 265 213',grad(242,282,281,280,'#73193175','#ffdfb688'))
 path('M222 316Q239 309 251 326Q224 324 222 316M283 324Q293 308 309 313Q303 325 283 324','#501127')
 path('M189 380Q227 365 249 362L265 368Q296 347 345 366Q303 458 189 380',grad(0,359,3,411,'#750020',lip,'#fe6156','#740d2e'))
 path('M191 379Q256 384 342 367Q273 411 191 379','#390817')
 path('M225 381L321 374Q278 392 225 381','#ffe4d4')
 path('M240 402Q268 408 302 396','#ffb291',3)
 for(let k=0;k<180;k++){
  let t=rnd(-180,105)
  path('M'+(420+t)+' -85Q'+(40+t)+' 21 '+(66+t)+' 285T'+(97+t)+' 710',grad(0,-100,0,570,dark,cool?'#39134d':'#814126',dark,'#472238',dark),rnd(.3,10))
 }
 for(let k=0;k<50;k++){
  let t=rnd(-3,110)
  path('M'+(315+t)+' -50Q'+(454+t)+' 68 '+(422+t)+' 285T'+(510+t)+' 620',cool?'#3f194c77':'#58202255',rnd(.5,6))
 }
 dot(419,329,9,'#fffcdf');dot(419,360,4,'#ffcd99',27)
 if(cool){fill(grad(0,0,470,250,'#310357aa','#de00561d','#00abff55'));fog(430,133,198,'#36efff99')}
}
function watch(){
 const m=grad(0,-185,60,200,'#fff','#8a8171','#ffeaca','#614c35','#ebcd8e','#594838','#fff3cb')
 for(let j=-9;j<=9;j++){
  fill(grad(-110,0,115,0,'#5e5e58','#e4dfc6','#3a3320','#f4f4e1','#aaa293','#3a3320','#d6cfb9','#555'),-118,j*43,236,40)
  fill(m,-57,j*43-4,114,40)
 }
 dot(0,4,214,'#000c');dot(0,0,210,m);dot(0,0,198,'#140d08');dot(0,0,193,m)
 for(let i=0;i<180;i++){c.rotate(TAU/180);fill(i%2?'#fffae4':'#735032',0,-192,3,19)}
 dot(0,0,175,'#12100b');dot(0,0,168,rad(-20,-100,248,'#40808b','#003536','#001318'))
 for(let j=1;j<=60;j++){c.rotate(TAU/60);fill(m,-1,-159,3,10);if(j%5===0){fill(m,-10,-145,20,37);fill('#ffffe6',-6,-141,12,29)}}
 text('ROLEX',0,-71,18,'#ffe1b2',85,'bold Times New Roman')
 text('OYSTER PERPETUAL',0,-50,6,'white',89)
 text('OFFICIALLY CERTIFIED',0,69,6,'white',86)
 c.save();c.rotate(-.9);fill(m,-9,-99,18,125);fill('white',-4,-92,8,95)
 c.rotate(1.92);fill(m,-7,-134,14,165);fill('white',-3,-128,6,97);c.restore()
 c.rotate(.25);fill('#c7a369',-1,-151,2,186);dot(0,0,11,m)
}
function cola(x,y,k){
 c.save();c.translate(x,y);c.scale(k,k)
 let p='M-40 -260 Q-50 -182 -63 -129 C-121 -19 -65 20 -79 126 Q-118 265 -67 265 L66 265 Q118 265 79 126 C65 20 121 -19 63 -129 Q50 -182 40 -260Z'
 path(p,grad(-102,0,106,0,'#b98268','#fff4d7','#4b1302','#23100d','#3e0e03','#07020b','#0e0505','#cc6b32','#ffe8cb'))
 c.save();c.clip(new Path2D(p))
 fill(grad(-90,0,92,0,'#7e0021','#fd231d','#ef0012','#82010f'),-95,-60,190,136)
 text('Coca-Cola',0,6,42,'white',164,'bold Brush Script MT')
 fill(grad(-89,0,71,0,'#ffffffaa','#ffe9ca11','#fff0','#fff4'))
 for(let i=0;i<330;i++){let x=rnd(-92,92),y=rnd(-270,248),r=rnd(.4,4);dot(x,y,r,'#190e0c66');dot(x-r*.3,y-r*.6,r*.5,'#fff9')}
 c.restore()
 fill(grad(-46,0,46,0,'#490814','#f52932','#ff9087','#e20518','#64000b'),-46,-272,92,19)
 for(let i=-45;i<46;i+=6)fill('#27000d55',i,-269,3,16)
 c.restore()
}
const serif='Times New Roman',fat='Arial Black',impact='Impact'
export function campaigns(){
 paint('AE',562,656,()=>{
  fill('#e16d5c');c.save();c.translate(10,-30);c.scale(1.16,1.16);c.rotate(.08);muse(true);c.restore()
  fill(grad(0,470,0,660,'#0000','#29062da8'))
  text('AMERICAN EAGLE',281,557,49,'#fff',503,'bold '+serif)
  text('L I V E   Y O U R   L I F E',281,617,18,'#fff',264)
  noise(8)
 })
 paint('beauty',500,640,()=>{
  fill('#090b16');c.save();c.translate(28,-23);c.rotate(.06);muse(false);c.restore()
  fill(grad(0,420,0,631,'#21030000','#1b0503dd'))
  text('Dior',250,518,120,'white',281,serif);text('J  ’ A  D  O  R  E',250,608,15,'#fff',167)
  noise(10)
 })
 paint('express',480,680,()=>{
  fill('#eff6fa');c.save();c.translate(54,135);c.scale(.8,.8);muse(false);c.restore()
  fill('#fff',0,0,480,127);text('E X P R E S S',240,65,59,'#0b0c12',420);noise(6)
 })
 paint('watch',472,690,()=>{
  fill(grad(0,0,390,648,'#1a6553','#001d1c','#020907'));fog(60,389,428,'#a1fdcb63')
  c.save();c.translate(232,398);c.rotate(-.44);c.scale(.87,.87);watch();c.restore()
  fill(grad(0,50,0,226,'#00170f','#03141100'))
  path('M206 35L219 12L231 32L242 12L255 34L269 16L261 57L211 57L195 16Z','#d1b278')
  text('ROLEX',236,98,49,'#fff4da',248,'bold '+serif);noise(6)
 })
 paint('coke',498,645,()=>{
  fill(grad(0,0,430,599,'#a10006','#ff1016','#ce0010'))
  for(let i=0;i<140;i++)dot(rnd(498),rnd(645),rnd(1,6),'#ffddac88')
  path('M-10 383 Q152 536 340 352 Q429 278 520 285L520 381Q445 355 335 406Q122 514 -10 415','white')
  fog(254,310,287,'#ff966a88')
  c.save();c.translate(255,387);c.rotate(.19);cola(0,0,.87);c.restore()
  text('Coca-Cola',252,83,103,'white',418,'bold Brush Script MT');noise(6)
 })
 paint('phone',465,648,()=>{
  fill(grad(30,0,300,608,'#22165e','#04031f','#0464ec'))
  c.save();c.translate(247,425);c.rotate(.31)
  for(let i=0;i<2;i++){
   let x=i?-65:-191,y=i?-214:-168
   c.fillStyle=grad(x,y,x+125,y+330,'#d2dfec','#35356c','#9e99ea','#6566bd');c.beginPath();c.roundRect(x,y,231,473,34);c.fill()
   if(i){
    c.strokeStyle='#080918';c.lineWidth=9;c.stroke();c.clip()
    fill('#080419',x,y,231,473)
    for(let j=0;j<6;j++)dot(x+81+j*23,y+155+j*36,164-j*10,rad(x+80+j*23,y+155+j*36,161-j*10,'#0a093d',j%2?'#2f68fc':'#9f24f3','#edd3ff'))
    dot(x+120,y+27,37,'#01030b',11)
   }else for(let j=0;j<3;j++){dot(x+40,y+44+67*j,32,'#c0c8fb');dot(x+40,y+44+67*j,28,'#101328');dot(x+40,y+44+67*j,16,'#1d2850');dot(x+34,y+38,6,'#8093d7')}
  }
  c.restore();text('SAMSUNG',232,60,42,'#fff',285,fat);text('Galaxy S24 Ultra',232,128,39,'white',345)
 })
 paint('shoe',720,396,()=>{
  fill(grad(0,0,525,340,'#ed2c1b','#f86717','#ffdf3e'))
  text('JUST DO IT.',360,133,179,'#fff',680,impact)
  c.save();c.translate(72,60);c.rotate(.07)
  path('M15 173L53 19Q108 90 170 2Q249 93 387 118Q572 121 546 183Q445 264 31 216Z',grad(0,5,0,216,'#1f1820','#644043','#0b1520'))
  path('M14 169Q421 243 547 159L550 190Q510 254 276 245L8 232Z',grad(0,170,2,235,'#97979f','#f1ede6','#ab8973'))
  for(let i=0;i<54;i++)fill('#1d17204d',22+i*7,203,2,29)
  for(let j=0;j<7;j++)path('M'+(175+j*24)+' '+(25+j*14)+'l-37 33','#ddd1c3',7)
  path('M132 84Q75 177 161 170L449 85L175 139Q125 143 132 84','#ff391f');c.restore();noise(12)
 })
 paint('lion',422,604,()=>{
  fill(rad(212,219,428,'#ffe236','#ffa400','#ff4011'))
  let ink='#1c110f'
  for(let j=0;j<2;j++){
    c.save();c.translate(211,0);if(j)c.scale(-1,1)
    path('M0 30Q89 32 134 109L163 104L142 138L183 147L153 177L190 241L147 224L150 300L115 262L92 330L66 292L0 367L0 328Q73 296 70 233Q129 142 0 90Z',ink)
    path('M11 147L91 122L66 163L29 174L34 219L4 180Z',ink)
    path('M27 155L61 143Q50 164 27 155','#ffd522')
    path('M0 218L51 228L10 247L0 270Z M0 264Q39 290 64 247Q40 322 0 279Z',ink)
    c.restore()
  }
  text('THE',210,389,26,ink,91,impact);text('LION KING',211,456,104,ink,387,impact);text('THE BROADWAY MUSICAL',211,550,20,ink,350);noise(21)
 })
 paint('ham',406,586,()=>{
  fill(rad(112,259,463,'#ffcc52','#af6224','#642709'));noise(43)
  let star='M202 112 L251 235L389 235L277 316L319 458L202 374L80 458L126 316L14 235L155 235Z'
  path(star,'#0b0910');dot(206,99,17,'#080810')
  path('M173 184L170 116L217 107L247 27L259 0L252 84L234 124L228 157L267 237L228 225L216 178L193 246L164 234L199 152L184 141L177 175','#080810')
  text('HAMILTON',203,274,41,'#f7c385',252,'bold Times New Roman')
  text('AN AMERICAN MUSICAL',203,314,10,'#f7c385',172)
  text('B R O A D W A Y',203,535,21,'#130b13',266)
 })
 paint('wings',848,300,()=>{
   fill(grad(0,0,875,222,'#10084e','#481ae6','#039efa','#9212dc'))
   for(let j=0;j<54;j++){
    let col=grad(0,0,830,230,'#ee7fff','#e3027d','#3dfdff','#fff')
    path('M-20 '+(42+j*6)+'Q245 '+(512-j*3)+' 468 '+(237-j*5)+' T869 '+(170+j*2),col,2.4)
   }
   text('Paramount+',426,140,116,'#fff',536,'bold Brush Script MT')
   text('A  M O U N T A I N  O F  E N T E R T A I N M E N T',429,249,16,'#fff',529)
 })
 paint('ny',688,364,()=>{
   fill(grad(0,0,0,377,'#241154','#fa3666','#ffb91c'))
   dot(348,196,145,'#ffdf5e')
   for(let i=0;i<178;i++){
    let x=rnd(688),w=rnd(8,44),y=rnd(147,380)
    fill(pick(['#4c1452','#190f40','#891242']),x,y,w,360-y)
    for(let j=0;j<80;j++)fill('#ffb05c66',x+rnd(w),rnd(y,360),1,3)
   }
   text('NEW YORK',345,179,105,'white',614,impact);text('T H E   C I T Y   T H A T   N E V E R   S L E E P S',345,302,13,'white',381)
 })
 paint('beats',420,456,()=>{
  fill('#fa163c')
  dot(201,209,135,'#fff');dot(212,216,85,'#f20b3c');fill('#f20b3c',128,77,37,136);dot(212,215,47,'#fff');text('beats',210,396,46,'#fff',182,fat)
 })
 paint('sky',420,520,()=>{
  fill(grad(0,0,86,496,'#03091c','#1423aa','#53bfff'))
  for(let i=0;i<150;i++)fog(rnd(420),rnd(520),rnd(1,16),'#42eaff')
  dot(210,253,142,'white');dot(210,253,133,'#0055c3')
  text('新 华 社',210,60,40,'white',332,'bold Arial')
  text('X',210,247,194,'white',178,serif)
  text('XINHUA',210,453,46,'white',320)
  text('NEWS AGENCY',210,494,21,'white',271)
 })
 paint('lg',640,310,()=>{
   fill(grad(0,0,610,130,'#640027','#ff145a','#b80736'))
   dot(151,154,107,'#faf1e7');dot(151,154,100,'#be0a3a')
   text('G',153,154,118,'#fff',138,'Arial')
   text('LG',444,149,138,'white',269,fat)
 })
 paint('marq',908,285,()=>{
   fill(grad(0,0,710,188,'#170830','#2b0c54','#81167b'))
   for(let j=0;j<100;j++){let x=rnd(908),y=rnd(285);fog(x,y,rnd(2,37),'#ff499a88');dot(x,y,2,'#fff7c5')}
   text('BROADWAY',454,141,121,'#ffecb1',800,'bold '+serif);text('T H E   W A I T   I S   O V E R',454,239,20,'#fff',385)
 })
 paint('NEWS',1280,64,()=>{
  fill('#101424');text('●    ABC NEWS    +++    LIVE FROM TIMES SQUARE    ●    NEW YORK     64°     +++    GOOD MORNING AMERICA     ',640,32,39,'#64caff',1277)
 })
 paint('arches',256,232,()=>{
  fill('#e20b12')
  path('M32 208 C32 -9 127 -12 128 179 C129 -12 224 -9 224 208','#ffd000',27)
 })
 paint('flag',314,174,()=>{
  fill('white')
  for(let j=0;j<13;j+=2)fill('#e11026',0,j*13.4,314,13.4)
  fill('#132a60',0,0,132,94)
  for(let i=0;i<50;i++)dot(i%10*13+7,10+floor(i/10)*18,3,'white')
 })
 for(let [key,s,bg,fg,font] of [
  ['tm','T·Mobile·','#e20066','#fff','bold '+serif],['spotify','Spotify','#1ed76a','#051917',fat],
  ['visa','VISA','#1238de','white','italic 900 Arial'],['samsung','SAMSUNG','#0d1631','#ffffff',fat],
  ['love','I  ♥  NY','#fff','#e30424',fat],['nas','Nasdaq','#018eca','white'],['u','UNITED','#0051d5','#fff'],
  ['hm','H&M','#120d19','#ff122b','italic Impact'],['levi','Levi’s','#de0022','white',fat],['dunk','DUNKIN’','#ff7906','white',fat],
  ['ae','AMERICAN EAGLE','#101827','white',serif],['abc','abc NEWS','#08267a','white'],['f','FOREVER 21','#f1e200','black','Impact'],
  ['lg2','Life’s Good','#c00942','white','bold '+serif],['b','BUD LIGHT','#004ad3','white','Impact'],['mar','MARRIOTT  MARQUIS','#15121c','white'],
  ['seph','S E P H O R A','#141019','white'],['c','CHICAGO','#080712','#e71d17','Impact'],['bb','BROADWAY','#ffd033','black','Impact'],
  ['tok','♪ TikTok','#071224','white',fat],['ton','TOSHIBA','#ee0612','white',fat],['sony','SONY','#10111c','white','bold Palatino'],
  ['eps','EXPRESS','#fff','#10131a'],['mac','M·A·C','#030205','white','Arial'],['dk','DKNY','#fff','#0c0c12',fat]
 ])paint(key,464,168,()=>{fill(bg);text(s,232,86,86,fg,416,font)})
}
export function faceTexture(id){
 const femme=id%2,beard=id===0||id===4
 return paint('face'+id,192,192,()=>{
   fill(grad(0,0,0,192,'#8e675b','#ffeabf','#ffdec4','#eba889'))
   fog(98,48,86,'#ffeacf')
   if(beard){
    path('M0 51 Q42 42 38 116 Q49 167 71 134 Q96 127 125 135 Q147 164 151 117 Q154 44 197 39 L197 196 L0 196Z',grad(9,59,14,189,'#332323a2','#261f21d9'))
    path('M72 146 Q95 134 119 146 Q96 162 72 146','#c88872')
   }
   for(let i of [-1,1]){
    c.save();c.translate(96+27*i,89);c.scale(i,1);c.rotate(rnd(-.09,.09))
    fog(7,18,27,'#df625e66');fog(0,2,19,'#6026288a')
    path('M-22 -11 Q-4 -25 22 -10 Q6 -15 -17 -5Z','#3d2321')
    path('M-15 1 Q-2 -9 15 -1 Q2 8 -15 1','#ffefe3')
    dot(-1,.6,5.6,'#392020');dot(0,.4,3.5,'#110e12');dot(-3,-1,1.55,'#fff')
    path('M-16 1 Q-2 -10 19 -3 L15 0 Q0 -5 -16 1','#382426')
    path('M-15 8 Q-5 14 13 5 Q-3 10 -15 8','#b67864')
    path('M-17 27 Q-22 33 -27 30 Q-18 34 -15 30Z','#653433')
    c.restore()
   }
   path('M93 92L89 111Q95 118 104 113L99 92','#ffecd4')
   let col=femme?pick(['#b04243','#ca6e65','#a62a41']):'#b17265'
   path('M73 140Q85 137 90 136L96 138L104 136Q110 136 119 140Q99 157 73 140',col)
   path('M73 140Q96 143 118 140Q96 148 73 140','#642f2b')
   if(id===1||id===3||id===6)path('M78 140Q96 144 116 140Q95 150 78 140','#ffeddf')
   if(id===2||id===7){
    for(let i of [-1,1]){
     c.strokeStyle='#24161a';c.lineWidth=3
     c.beginPath();c.roundRect(96+i*27-21,76,42,27,10);c.stroke()
    }
    fill('#2c2320',90,83,11,3)
   }
   noise(10)
 })
}
export function specials(){
 paint('no5',460,595,()=>{
  fill(grad(0,0,387,557,'#120d13','#6e4541','#211629'))
  for(let j=0;j<145;j++)fog(rnd(460),rnd(595),rnd(1,11),'#ffffce99')
  fog(239,311,275,'#ff9e2377')
  c.save();c.translate(234,374);c.rotate(-.21)
  for(let k=0;k<5;k++){
   let x=142-k*6,y=159-k*8
   let f=grad(-x,-y,x,y,'#fffbf6','#653914','#ffd385','#fffaf7','#d47e17','#6a2d05','#fff9d6')
   fill(f,-x,-y,x*2,y*2)
  }
  fill(grad(-109,0,109,0,'#602408','#ec8610','#ffe254','#e57205','#723905'),-111,-124,222,243)
  fill(grad(-25,-129,7,117,'#fff7','#fff0','#f9a51a23','#70310b55'),-111,-124,222,243)
  fill(grad(-38,0,38,0,'#301618','#ffe9b4','#fff','#744930','#fdf0b2'),-39,-199,78,42)
  fill(grad(-71,-260,88,-181,'#fff','#4b3227','#ffed9e','#663d21','#fff','#ab6f20'),-59,-238,118,47)
  fill('#fff2c9',-87,-83,174,164)
  text('N°5',0,-41,40,'#0e0d11',97)
  text('CHANEL',0,3,23,'#131115',137)
  text('P A R I S',0,41,12,'#131115',72)
  c.restore();text('C H A N E L',230,65,47,'white',363);noise(8)
 })
 paint('green',368,547,()=>{
  fill(grad(0,0,370,526,'#fffce1','#abe988','#448f00'))
  path('M-10 268Q76 175 158 16L227 -12Q192 118 205 140Q268 176 376 173L348 218Q247 267 120 208Z','#14251a')
  path('M36 226Q201 212 202 240Q235 261 282 273L245 284L247 315L217 342L231 439L29 435Z','#101b19')
  path('M107 221Q202 205 198 252L264 272L210 277Q153 258 139 297Z','#7dcd40')
  path('M155 250Q174 270 187 250Z','#0b3416');path('M207 299L250 292L224 309Z','#df071f')
  path('M269 269Q326 149 420 103L372 535L-20 551L-5 371Q143 430 276 337Z','#08190d')
  text('WICKED',184,421,91,'#f3fbd1',335,'bold Times New Roman')
  text('T H E   M U S I C A L',183,509,14,'#bded73',223)
  noise(15)
 })
 paint('burger',456,526,()=>{
  fill(grad(0,0,432,506,'#fb4635','#d80e19','#870015'))
  for(let j=0;j<33;j++)fog(rnd(456),rnd(526),rnd(2,33),'#ffb34544')
  c.save();c.translate(226,321);c.rotate(-.09)
  for(let j=0;j<9;j++){let y=89-j*23
   let type=j%5,k=type===0?'#ff9a2b':type===1?'#612816':type===2?'#f3a128':type===3?'#8cb625':'#bd3513'
   dot(0,y,179,grad(0,y-26,0,y+25,'#2a0e05',k,k,'#4e1e0b'),34)
   for(let i=0;i<230;i++){let x=rnd(-176,176);dot(x,y+Math.sqrt(1-(x/180)**2)*28-rnd(1,24),rnd(1,8),pick(['#ffe9ac33','#2e0c0955',k]),rnd(1,5))}
   if(type===2)path('M-83 '+(y+3)+'l99 42 122 -42Z','#ffb50b')
  }
  dot(0,-103,183,rad(-33,-186,205,'#ffe0a3','#ed8d21','#763319'),73)
  for(let i=0;i<93;i++){let a=rnd(TAU),r=rnd();dot(sin(a)*170*r,-101+cos(a)*65*r,4,'#ffe7be',1.54,rnd(pi))}
  c.restore()
  text('Big Mac®',228,67,70,'#ffe054',346,fat);text('i’m lovin’ it',227,501,24,'#fff',178)
  noise(13)
 })
 paint('palm',724,367,()=>{
  fill(grad(0,0,0,365,'#0075bb','#a8e6fa','#fffad1','#006983','#00b2a6','#eeffff','#f3cb99'))
  dot(473,132,56,'#fffadf');fog(488,123,188,'#ffdab8')
  for(let j=0;j<620;j++)fill(pick(['#ffffff77','#fff9bd44','#0984a22a']),rnd(724),rnd(193,299),rnd(3,21),rnd(1,2))
  for(let j=0;j<2;j++){
   c.save();if(j){c.translate(723,1);c.scale(-1,1)}
   path('M-16 393Q46 221 120 66Q77 206 36 392Z','#05242a')
   c.translate(113,67);c.rotate(.45)
   for(let k=0;k<8;k++){
    c.rotate(TAU/8);path('M-3 2Q63 -58 174 20Q67 -8 88 10Q61 1 58 14Q43 23 -3 2','#073039')
    for(let j=0;j<16;j++)path('M'+(15+7*j)+' -9l19 34 -21 -31','#002f31')
   }
   c.restore()
  }
  text('Aloha.',363,155,118,'#fff',291,'bold Brush Script MT')
  text('H A W A I I A N   A I R L I N E S',362,272,20,'#fff',329)
  noise(9)
 })
 paint('eye',380,512,()=>{
  fill(grad(0,0,168,420,'#03122f','#270a65','#031327'))
  for(let i=0;i<66;i++){let r=rnd()*174,a=rnd(TAU);fog(190+r*cos(a),186+r*sin(a),rnd(1,19),'#0235ff')}
  for(let i=0;i<133;i++){
   c.save();c.translate(190,197);c.rotate(.61*sin(i*.048)+i*.012)
   c.strokeStyle=grad(-161,-181,152,179,'#ef0d6b','#ad40ff','#496aff','#34ecff')
   c.lineWidth=1.79;c.beginPath();c.ellipse(0,0,145+15*sin(i*.081),47+28*cos(i*.14),0,0,TAU);c.stroke();c.restore()
  }
  text('intel.',188,406,81,'#fff',206,'bold Arial')
  text('C O R E   U L T R A',190,477,16,'white',188)
 })
 paint('deli',377,496,()=>{
  fill('#090b1a')
  for(let j=0;j<212;j++)dot(rnd(377),rnd(496),rnd(1,8),pick(['#e5bd67','#fffcab60','#d47e5a','#0009']))
  fill(grad(0,51,0,430,'#06001600','#10071aff','#13070d','#08001522'))
  for(let j of [-1,1])for(let k=0;k<3;k++)fill('#f8a33a',188+j*(165+k*7),8,2,482)
  text('THE',188,122,37,'#fff0da',95,'bold '+serif)
  text('GREAT',188,189,73,'#ffbc4a',316,'bold '+serif)
  text('GATSBY',188,274,73,'#fff1ab',316,'bold '+serif)
  text('A   N E W   M U S I C A L',188,351,18,'#fefede',263)
 })
 paint('tunes',637,264,()=>{
  fill(grad(0,0,500,242,'#ec1561','#6802cf','#100049'))
  for(let j=0;j<138;j++){
    let h=rnd(2,66)*(.67+.45*sin(j*.18))
    fill(grad(0,0,630,20,'#ffdc8e','#fa778a','#5bffff'),j*5,145-h,3,h*2)
  }
  dot(307,135,92,'#120922c9',108)
  text('♫',310,128,137,'#fff',137,'Arial')
 })
 paint('cabaret',320,476,()=>{
  fill('#061622')
  for(let i=0;i<80;i++){let a=i*TAU/80;dot(156+144*sin(a),243+209*cos(a),6,'#fbc968');fog(156+144*sin(a),243+209*cos(a),16,'#ffa12588')}
  text('CABARET',160,230,66,'#fa273c',260,impact);text('AT THE KIT KAT CLUB',160,291,14,'#f1cd8b',206)
  text('★',161,137,57,'#f72d38',68,'Arial')
 })
 paint('piano',724,288,()=>{
  fill(grad(0,0,740,164,'#100722','#561249','#d80c34'))
  for(let j=0;j<36;j++){c.save();c.translate(j*21,118+43*cos(j*.21));c.rotate(.19);fill('#ffe1af',0,0,20,98);if(j%7!==2&&j%7!==6)fill('#080916',0,0,9,58);c.restore()}
  text('MUSIC  IS  IN  THE  AIR',363,65,52,'white',658,impact)
 })
 paint('blue',356,500,()=>{
  fill(grad(0,0,111,463,'#00062f','#1725cb','#168eea'))
  for(let j=0;j<37;j++){c.save();c.translate(rnd(320),rnd(500));c.rotate(.61);fill('#3aeeff38',0,0,rnd(6,67),rnd(151));c.restore()}
  text('BUD',180,174,107,'#fff',272,impact)
  text('LIGHT',177,293,103,'white',276,impact)
  text('EASY TO DRINK.',178,410,28,'#fff',277,impact)
 })
}
export function countdownArtwork(){
 paint('countdown',1880,248,()=>{
  for(let i=0;i<10;i++){
   let X=i*188
   fill('#0e101c',X,0,188,248)
   text(''+(10-i),X+94,122,148,'white',i===0?156:123,'Arial Black')
   text('T I M E S   S Q U A R E',X+94,226,10,'#ffda67',153)
  }
 })
 paint('greeting',624,335,()=>{
  fill(grad(0,1,550,397,'#141127','#722452','#271651'))
  for(let j=0;j<160;j++)fog(rnd(624),rnd(335),rnd(1,19),'#ffbf41ca')
  text('HAPPY NEW YEAR',312,63,53,'white',536,impact)
  text('2025',312,195,161,grad(0,136,0,250,'#ffdd78','#fbe9bc','#efa635'),521,'Arial Black')
  text('N E W    Y O R K    C I T Y',312,300,15,'#ffeaba',294)
 })
}
