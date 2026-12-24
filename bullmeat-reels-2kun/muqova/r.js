const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920},deviceScaleFactor:1});
for(const n of ['a2','b2','c2']){await p.goto('file://'+process.cwd()+'/'+n+'.html');await p.waitForTimeout(500);await p.screenshot({path:'muqova-'+n+'.jpg',type:'jpeg',quality:93});}
await b.close()})();
