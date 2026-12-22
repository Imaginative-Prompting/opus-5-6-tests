export default async function(page){page.on('console',m=>console.log(m.text()));await page.reload()}
