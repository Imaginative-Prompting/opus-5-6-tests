export default async page=>{page.on('pageerror',err=>console.log(err.stack)); page.on('console',msg=>console.log(msg.text()));await page.reload()}
