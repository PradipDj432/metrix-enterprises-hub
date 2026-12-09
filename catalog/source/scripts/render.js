const {chromium}=require('playwright');const path=require('path');const fs=require('fs');
(async()=>{const [,,htmlDir,outDir,...names]=process.argv;fs.mkdirSync(outDir,{recursive:true});
const b=await chromium.launch();const p=await b.newPage({viewport:{width:794,height:1123},deviceScaleFactor:2});
for(const n of names){await p.goto('file://'+path.resolve(htmlDir,n+'.html'));await p.evaluate(()=>document.fonts.ready);
 const el=await p.$('.pg');await el.screenshot({path:path.join(outDir,n+'.png')});}
await b.close();})();
