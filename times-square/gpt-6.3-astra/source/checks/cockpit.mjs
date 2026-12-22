export default async function(page,{sleep}){
 await page.waitForFunction(()=>window.stats)
 await page.keyboard.press('e')
 await page.keyboard.press('c')
 await page.keyboard.down('w')
 await sleep(1800)
}
