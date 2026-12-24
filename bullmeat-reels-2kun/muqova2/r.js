const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1122,height:1402},deviceScaleFactor:2});
await p.goto('file://'+process.cwd()+'/p.html');await p.waitForTimeout(600);await p.screenshot({path:'muqova-3d.png'});await b.close()})();
