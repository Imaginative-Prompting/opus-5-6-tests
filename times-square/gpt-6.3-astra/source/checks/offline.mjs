// Permit the two runtime files only.
export default async function(page){
 const base=new URL(page.url()).origin,seen=[],errors=[]
 page.on('pageerror',e=>errors.push(e.message))
 page.on('console',m=>{if(m.type()==='error'||m.type()==='warning')errors.push(m.text())})
 await page.route('**/*',route=>{
   const u=new URL(route.request().url())
   seen.push(u.pathname)
   if(u.origin===base&&['/index.html','/square.js'].includes(u.pathname))return route.continue()
   return route.abort()
 })
 await page.reload()
 await page.waitForFunction(()=>window.stats && window.stats.frame>18)
 const details=await page.evaluate(()=>({
   size:[city.width,city.height], atlasPercent:window.fill,
   controls:document.querySelector('#keys').textContent, stats:window.stats
 }))
 console.log({seen,errors,details})
 if(errors.length||seen.length!==2||details.stats.triangles<1)throw new Error('Check browser log')
}
