// Procedural ambience and vehicles. This module does not create an audio context on load.
let ac,master,filter,engine,engineGain,bed,stepTone,on=false,last=0,alarm=3,honk=5,swish,stepData
let seed=8673173
const random=()=>((seed=Math.imul(seed,1664525)+1013904223>>>0)/4294967296)
const TAU=2*Math.PI,{sin,cos,min,max,floor,abs}=Math
const rate=24000
export function ambience(duration=15){
 const n=duration*rate
 let buffer=[new Float32Array(n),new Float32Array(n)]
 for(let side=0;side<2;side++){
  let a=0,b=0,c=0,e=0,arr=buffer[side]
  for(let i=0;i<n;i++){
    let r=random()*2-1,t=i*TAU/n
    a+=.018*(r-a);b+=.28*(r-b);c+=.002*(a-c);e+=.06*(a-e)
    let wave=.68+.21*sin(t*3+side*.4)+.13*cos(t*8)
    arr[i]=(1.07*a-.93*c+.081*b+.077*e)*wave
    arr[i]+=.016*sin(i*TAU/rate*72+sin(t*3+side))+.009*sin(i*TAU/rate*105+cos(t*8+side))
  }
  // Varying fundamental and formants suggest many conversations at different distances.
  for(let j=0;j<123;j++){
    let start=floor(random()*n),f0=102+random()*133,amp=.009+random()*.013
    for(let s=0;s<4+random()*6;s++){
      let len=floor(rate*(.078+random()*.182)),slope=random()*68-34,f=f0+random()*19
      let lo=335+random()*334,hi=938+random()*914,phi=0
      let freq1=Math.round(lo/f),freq2=Math.round(hi/f)
      for(let k=0;k<len;k++){
        let u=k/len
        phi+=TAU*(f+u*slope+6*sin(6*u))/rate
        arr[(start+k)%n]+=amp*sin(Math.PI*u)**2*(.69*sin(phi)+.42*sin(2*phi)+.64*sin(phi*freq1)+.21*sin(phi*freq2))
      }
      start+=floor(len*(1+random()*.62))
    }
  }
  for(let i=0;i<n;i++){
   let w=min(1,i/160,(n-i)/160)
   arr[i]=Math.tanh(arr[i]*1.95)*w
  }
 }
 return buffer
}
function makeBuffer(channels){
 const b=ac.createBuffer(channels.length,channels[0].length,rate)
 channels.forEach((a,i)=>b.copyToChannel(a,i))
 return b
}
function gain(value,parent){
 let g=ac.createGain();g.gain.value=value;g.connect(parent);return g
}
function tone(f,t,g){
 let o=ac.createOscillator()
 o.type=t;o.frequency.value=f;o.connect(g);return o
}
function create(){
 ac=new AudioContext()
 let limiter=ac.createDynamicsCompressor();limiter.threshold.value=-12;limiter.ratio.value=4;limiter.connect(ac.destination)
 master=gain(0,limiter)
 filter=ac.createBiquadFilter();filter.type='lowpass';filter.frequency.value=7000;filter.connect(master)
 bed=ac.createBufferSource();bed.buffer=makeBuffer(ambience());bed.loop=true;bed.connect(gain(.76,filter));bed.start()
 engineGain=gain(0,master)
 engine=[1,2,3,4,6,8].map((k,i)=>{
    let o=tone(36*k,'sine',gain(.5/(1+i*.7),engineGain));o.start();return o
 })
 let d=new Float32Array(4100),r=0
 for(let i=0;i<d.length;i++){r+=.12*(random()*2-1-r);d[i]=(sin(i*.021)*.36+r*(i<350?3:1.6))*Math.exp(-i/950)}
 stepData=makeBuffer([d])
 let noise=new Float32Array(rate*3)
 r=0;let low=0
 for(let i=0;i<noise.length;i++){r+=.4*(random()*2-1-r);low+=.08*(r-low);noise[i]=(r-low)*.65}
 swish=makeBuffer([noise])
}
export function toggleAudio(){
 if(!ac)create()
 on=!on;ac.resume()
 master.gain.setTargetAtTime(on?.74:0,ac.currentTime,.08)
 return on
}
function spatial(pan){
 let p=ac.createStereoPanner();p.pan.value=pan;p.connect(filter);return p
}
export function horn(local=false){
 if(!on)return
 let t=ac.currentTime,d=local?.46:.14+random()*.31,p=local?master:spatial(random()*2-1)
 let f=local?373:[319,353,370,415][floor(random()*4)]
 for(let k of [1,1.251,2.025,2.52,3.0,4]){
  let g=gain(0,p),o=tone(f*k,'triangle',g)
  g.gain.linearRampToValueAtTime((local?.146:.051)/(k*.87),t+.025)
  o.frequency.linearRampToValueAtTime(f*k*.98,t+d)
  g.gain.setTargetAtTime(0,t+d,.068)
  o.start(t);o.stop(t+d+.38)
 }
}
function siren(){
 let t=ac.currentTime,p=spatial(-.8),g=gain(0,p),o=tone(715,'triangle',g)
 p.pan.linearRampToValueAtTime(.8,t+7.5)
 g.gain.linearRampToValueAtTime(.022,t+3.1)
 g.gain.linearRampToValueAtTime(0,t+8.4)
 for(let i=0;i<8;i++)o.frequency.exponentialRampToValueAtTime(i%2===0?1160:664,t+1+i)
 o.start();o.stop(t+9)
}
let previous=-1
function bells(t,toneNumber){
 if(!on)return
 for(let n of [1,1.5,2,2.76,3.1]){
  let g=gain(0,master),o=tone(n*(toneNumber===10?587.33:392),'sine',g)
  g.gain.linearRampToValueAtTime(.071/n,t+.017)
  g.gain.setTargetAtTime(0,t+.03,.23/n)
  o.start(t);o.stop(t+1.3)
 }
}
function fireworks(t){
 let p=spatial(random()*1.68-.84),g=gain(0,p)
 let o=tone(127,'sine',g),hiss=ac.createBufferSource()
 hiss.buffer=swish;hiss.playbackRate.value=.256;hiss.connect(g)
 g.gain.linearRampToValueAtTime(.23,t+.046);g.gain.setTargetAtTime(0,t+.055,.224)
 o.frequency.exponentialRampToValueAtTime(34,t+.13);o.start(t);o.stop(t+1.6)
 hiss.start(t);hiss.stop(t+1.8)
}
export function audioTick(dt,car,hood,stride,bob,gala){
 if(!on)return
 let t=ac.currentTime,v=car?abs(car.speed):0
 if(gala>=0&&floor(gala)>previous&&gala<=10.4)bells(t,floor(gala))
 if(gala>=10&&gala<17&&floor(gala)>previous){fireworks(t);fireworks(t+.24+random()*.33)}
 previous=floor(gala)
 filter.frequency.setTargetAtTime(hood&&car?1230:6800,t,.18)
 engineGain.gain.setTargetAtTime(car?.073+.005*v:0,t,.114)
 if(car){
  let h=28+v*4.96-18*floor(v/7)
  for(let [i,k] of [1,2,3,4,6,8].entries())engine[i].frequency.setTargetAtTime(h*k,t,.096)
 }else if(bob>.48&&last!==floor(stride/Math.PI)){
  last=floor(stride/Math.PI)
  let src=ac.createBufferSource()
  src.buffer=stepData;src.playbackRate.value=.93+random()*.25;src.connect(gain(.146,master));src.start(t)
 }
 alarm-=dt;honk-=dt
 if(alarm<0){siren();alarm=40+random()*45}
 if(honk<0){horn();honk=6+random()*11}
 if(random()<dt/2){
   let s=ac.createBufferSource(),p=spatial(-.72),g=gain(0,p)
   s.buffer=swish;s.connect(g)
   p.pan.linearRampToValueAtTime(.76,t+2.72)
   g.gain.linearRampToValueAtTime(.18,t+1.2);g.gain.linearRampToValueAtTime(0,t+2.7);s.start()
 }
}
