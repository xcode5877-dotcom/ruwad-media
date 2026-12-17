const { chromium } = require("playwright"); const path=require("path"); const jobs=JSON.parse(process.argv[2]);
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
for(const [url,out] of jobs){await p.goto("file://"+path.resolve(url.split("?")[0])+(url.includes("?")?"?"+url.split("?")[1]:""));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);await p.screenshot({path:out,omitBackground:true});}
await b.close();})();
