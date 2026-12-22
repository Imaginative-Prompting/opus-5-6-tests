export default async function(page,{sleep}){
 page.on('pageerror',err=>console.log(err.stack))
 page.on('console',msg=>console.log(msg.text()))
 await page.evaluate(()=>{
  window.dispatchEvent(new KeyboardEvent('keydown',{code:'KeyB',key:'b'}))
 })
 await sleep(2200)
 await page.screenshot({path:'checks/count.png'})
 await sleep(8300)
 await page.screenshot({path:'checks/party.png'})
 await sleep(1400)
}
