const { chromium } = require("/home/claude/.npm-global/lib/node_modules/playwright");
const path=require("path");
const jobs=JSON.parse(process.argv[2]);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [url,out] of jobs){await p.goto("file://"+path.resolve(url));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:out,omitBackground:true});}
await b.close();})();
