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
 await snap('start',4)
 await k.down('w')
 await k.down('Shift')
 await snap('down',28,45)
 await snap('base',40,45)
 await k.up('Shift')
 await k.up('w')
 await k.press('2')
 await snap('intersection',13)
 for(let j=0;j<8;j++)await snap('walk'+j,1)
 await k.press('e')
 await k.down('w')
 await snap('ride',14,40)
 await k.press('c')
 await snap('in',29,40)
 await k.up('w')
 await k.down('Space')
 await snap('brake',33,47)
 await k.press('c')
 for(let j=0;j<5;j++)await snap('chase'+j,1)
 await k.up('Space')
 await k.press('e')
 await k.press('1')
 await snap('later',50,47)
 console.log(await page.evaluate(()=>window.stats))
}
