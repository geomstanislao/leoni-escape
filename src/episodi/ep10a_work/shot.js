const {chromium}=require('playwright');const fs=require('fs');const FONTS=fs.readFileSync(__dirname+'/fonts/fonts.css','utf8');
// usage: node shot.js json out.png [key,key,...]
(async()=>{const [,,f,out,keys]=process.argv;const d=JSON.parse(fs.readFileSync(f));const ks=keys?keys.split(','):Object.keys(d);
const b=await chromium.launch();const pg=await b.newPage({viewport:{width:1000,height:400},deviceScaleFactor:2});
await pg.setContent('<html><head><style>'+FONTS+'</style></head><body style="margin:8px;display:flex;flex-wrap:wrap;gap:8px;background:#ccc;align-items:flex-start">'+ks.map(k=>d[k]).join('')+'</body></html>');
await pg.evaluate(()=>document.fonts.ready);await pg.waitForTimeout(400);await pg.screenshot({path:out,fullPage:true});await b.close()})()
