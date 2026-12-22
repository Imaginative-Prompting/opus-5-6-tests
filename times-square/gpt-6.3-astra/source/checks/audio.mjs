// Substitute a memory-only rendering graph for the game sound. No speaker output.
export default async function(page){
 page.on('pageerror',e=>console.log(e.stack))
 page.on('console',m=>console.log(m.text()))
 await page.waitForFunction(()=>window.stats)
 console.log(await page.evaluate(async()=>{
   window.AudioContext=class extends OfflineAudioContext{
     constructor(){super(2,48000*5,48000);window.testGraph=this}
     resume(){return Promise.resolve()}
   }
   for(let code of ["KeyM","KeyE","KeyH","KeyC","KeyB"])
     window.dispatchEvent(new KeyboardEvent("keydown",{code}))
   await new Promise(resolve=>requestAnimationFrame(()=>resolve()))
   const mix=await window.testGraph.startRendering()
   const levels=[0,1].map(i=>{
      const samples=mix.getChannelData(i)
      let peak=0,power=0
      for(const s of samples){peak=Math.max(peak,Math.abs(s));power+=s*s}
      return {peak,rms:Math.sqrt(power/samples.length)}
   })
   return {levels,resources:performance.getEntriesByType('resource').map(x=>x.name),counts:window.stats}
 }))
}
