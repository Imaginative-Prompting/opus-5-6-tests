export default async function(page,{sleep}){
 page.on('console',msg=>console.log(msg.text()))
 page.on('pageerror',e=>console.log(e.stack))
 await page.reload()
 await page.keyboard.press('e')
 await page.keyboard.down('w')
 await sleep(1350)
 await page.keyboard.up('w')
}
