import {writeFile} from 'node:fs/promises'
export default async function(page,{sleep}){
 page.on('pageerror',e=>console.log(e.stack))
 page.on('console',m=>console.log(m.text()))
 await page.addInitScript(()=>{
  window.requestAnimationFrame=f=>{
   window.next=f
   if(!window.stamp)window.stamp=performance.now()
  }
  window.advance=(n,dt,capture=true)=>{
    for(let j=0;j<n;j++)window.next(window.stamp+=dt)
    return capture?document.querySelector('canvas').toDataURL('image/jpeg',.943).split(',')[1]:window.stats
  }
 })
 await page.reload()
 async function snap(name,steps=1,dt=1000/60){
  let data=await page.evaluate(([n,d])=>advance(n,d),[steps,dt])
  await writeFile('checks/f'+name+'.jpg',Buffer.from(data,'base64'))
 }
 const k=page.keyboard

 await snap('ny0',2)
 await k.press("b")
 await snap('ny1',51,60)
 await snap('ny2',113,60)
 for(let j=0;j<8;j++)await snap('pop'+j,2)
 await snap('ny3',7,61)
 await snap('ny4',47,65)
 await snap('ny5',55,64)
 console.log(await page.evaluate(()=>window.stats))
}
