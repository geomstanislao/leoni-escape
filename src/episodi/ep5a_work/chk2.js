const { chromium } = require('playwright');const fs=require('fs');
const c=JSON.parse(fs.readFileSync(process.argv[2]));
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1000,height:400}});
const res={};
for(const n of Object.keys(c)){await p.setContent('<html><head><link href="https://fonts.googleapis.com/css2?family=Bangers&family=Comic+Neue:wght@400;700&display=swap" rel="stylesheet"></head><body style="margin:8px">'+c[n]+'</body></html>');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
 res[n]=await p.evaluate(()=>{const card=document.body.firstElementChild;const d=card.lastElementChild;const r=document.createRange();r.selectNodeContents(d);const rr=r.getBoundingClientRect();const dr=d.getBoundingClientRect();return {sh:d.scrollHeight,ch:d.clientHeight,over:Math.round(rr.bottom-dr.bottom),fonts:[...document.fonts].map(f=>f.family+':'+f.status).join(',')};});}
console.log(JSON.stringify(res));await b.close();})();
