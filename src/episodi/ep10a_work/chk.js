const { chromium } = require('playwright');const fs=require('fs');const FONTS=fs.readFileSync(__dirname+'/fonts/fonts.css','utf8');
const out=process.argv[2];const c=JSON.parse(fs.readFileSync(process.argv[3]));
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1000,height:400},deviceScaleFactor:1});
const res={};
for(const n of Object.keys(c)){await p.setContent('<html><head><style>'+FONTS+'</style></head><body style="margin:8px">'+c[n]+'</body></html>');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(250);
 res[n]=await p.evaluate(()=>{const d=document.body.firstElementChild.lastElementChild;return [d.scrollHeight,d.clientHeight,document.fonts.check("12px 'Comic Neue'")];});
 await p.screenshot({path:out+'/card'+n+'.png',clip:{x:8,y:8,width:238,height:333}});}
console.log(JSON.stringify(res));await b.close();})();
