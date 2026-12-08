const { chromium } = require('playwright');const fs=require('fs');
const out=process.argv[2];const c=JSON.parse(fs.readFileSync(process.argv[3]));
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1000,height:400},deviceScaleFactor:1});
const res={};
for(const n of Object.keys(c)){await p.setContent('<html><head><link href="https://fonts.googleapis.com/css2?family=Bangers&family=Comic+Neue:wght@400;700&display=swap" rel="stylesheet"></head><body style="margin:8px">'+c[n]+'</body></html>');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);
 res[n]=await p.evaluate(()=>{const ds=[...document.querySelectorAll('div')].filter(d=>d.style.flex&&d.style.flex.startsWith('1'));const d=ds[ds.length-1];return [d.scrollHeight,d.clientHeight];});
 await p.screenshot({path:out+'/card'+n+'.png',clip:{x:8,y:8,width:238,height:333}});}
console.log(JSON.stringify(res));await b.close();})();
