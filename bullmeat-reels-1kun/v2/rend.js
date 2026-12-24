const {chromium}=require('playwright');const fs=require('fs');
const [,,layer,outdir,fromS,toS,step]=process.argv;
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:720,height:1280},deviceScaleFactor:2});
await p.goto('file://'+process.cwd()+'/overlay.html#'+layer);await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
fs.mkdirSync(outdir,{recursive:true});const st=Number(step||1/30);let i=0;
for(let t=Number(fromS);t<Number(toS)-1e-6;t+=st,i++){await p.evaluate(t=>window.VERA_DRAW_T(t),t);
 await p.screenshot({path:`${outdir}/${String(i).padStart(5,'0')}.png`,omitBackground:true});}
await b.close();console.log(layer,i)})();
