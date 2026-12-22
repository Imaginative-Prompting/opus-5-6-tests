export default async function(page,{sleep}){
 page.on('console',m=>console.log(m.text()))
 await page.waitForFunction(()=>window.stats)
 let key=page.keyboard
 await key.press('3')
 await sleep(1300)
 await key.down('w')
 await key.down('Shift')
 await sleep(2600)
 await key.up('w')
 await key.up('Shift')
 await key.press('e')
 await key.down('w')
 await sleep(3500)
 await key.up('w')
 await key.press('c')
 await sleep(700)
 await key.press('e')
}
