import {build} from 'esbuild'
import {writeFile} from 'node:fs/promises'
const t=await build({entryPoints:['cars.js'],bundle:true,format:'esm',minify:true,write:false,plugins:[{name:'sim',setup({onResolve,onLoad}){
 onResolve({filter:/^\.\/(stage|art|city)$/},args=>({path:args.path,namespace:'none'}))
 onLoad({filter:/.*/,namespace:'none'},()=>({contents:'export const economy=false, U={car:{value:{set(){}}}},posters={},paint=()=>[],sign=paint,instances=paint,text=paint,fill=paint,lights=[],shadow=[],bake=paint,windows=paint,label=paint,panel=paint,shop=paint,band=paint,screen=paint,flush=paint,start=paint'}))
}}]})
let {vehicles,advanceTraffic,traffic}=await import("data:text/javascript;base64,"+Buffer.from(t.outputFiles[0].contents).toString("base64"))
vehicles()
let set=new Set(),hits=new Set(),total=0,turns=0,all=0
let details=[]
for(let j=0;j<60*30;j++){
 let time=j/30
 advanceTraffic(1/30,(8.4+time)%36,null)
 for(let c of traffic){
   if(Math.abs(c.x)>80||Math.abs(c.z)>250)continue
   if(c.turning&&!set.has(c)){turns++;set.add(c)}
   all++
   if(j%3===0)for(let b of traffic){
    if(b===c||Math.abs(c.x-b.x)>9||Math.abs(c.z-b.z)>9)continue
    let d=Math.abs(Math.cos(c.a-b.a))
    let X=(c.x-b.x)*Math.cos(b.a)-(c.z-b.z)*Math.sin(b.a),Z=(c.x-b.x)*Math.sin(b.a)+(c.z-b.z)*Math.cos(b.a)
    if(Math.abs(X)<1.76+(c.len-1)*(1-d)&&Math.abs(Z)<b.len+.84+(c.len-1)*d){
      total++
      if(!hits.has(c)&&!hits.has(b)){
        details.push([time.toFixed(2), c.x.toFixed(2),c.z.toFixed(2),b.x.toFixed(2),b.z.toFixed(2),c.speed.toFixed(2),b.speed.toFixed(2)])
      }
      hits.add(c);hits.add(b)
    }
   }
 }
}
console.log({turns,hits:hits.size,all,total,details:details.slice(0,15)})
