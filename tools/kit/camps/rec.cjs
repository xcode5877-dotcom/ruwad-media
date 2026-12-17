const { chromium } = require("playwright");
const fs = require("fs");
const tok = fs.readFileSync("/var/tmp/tok.txt","utf8").trim();
const sleep = (ms) => new Promise(r => setTimeout(r, ms));
(async () => {
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 864, height: 1536 }, locale: "ar", recordVideo: { dir: "vid", size: { width: 864, height: 1536 } } });
  await ctx.addCookies([{ name: "ruwad_kid", value: tok, domain: "localhost", path: "/" }]);
  await ctx.addInitScript(() => { window.speechSynthesis && (window.speechSynthesis.speak = () => {}); document.addEventListener("DOMContentLoaded", () => { document.documentElement.style.zoom = "2"; const s=document.createElement("style"); s.textContent="nextjs-portal{display:none!important} html{scroll-behavior:smooth}"; document.head.appendChild(s); }); });
  const p = await ctx.newPage(); const t0 = Date.now(); const marks=[]; const mark=(n)=>marks.push(`${n} ${((Date.now()-t0)/1000).toFixed(2)}`);
  const scroll = async (y) => { await p.evaluate((y)=>window.scrollTo({top:y,behavior:"smooth"}), y); };
  await p.goto("http://localhost:3999/play/home", { waitUntil: "networkidle" }); mark("home");
  await scroll(330); await sleep(1600);
  await p.click(".course-cta"); await p.waitForURL(/course\/ep1$/); await p.waitForLoadState("networkidle"); mark("pass");
  await sleep(2200); await scroll(330); await sleep(2000); await scroll(760); await sleep(2000); await scroll(330); await sleep(900);
  await p.click("a.stamp >> nth=8"); await p.waitForURL(/s\/9/); await p.waitForLoadState("networkidle"); mark("s9");
  await sleep(1500); await scroll(520); await sleep(1200);
  await p.click("button:has-text('الترجمة') >> nth=0").catch(()=>{}); mark("card"); await sleep(1800);
  await scroll(0); await sleep(700);
  await p.click("a.act:has-text('Lost Bag')"); await p.waitForURL(/sim\/9/); await p.waitForLoadState("networkidle"); mark("sim");
  await sleep(1500);
  for (const t of ["Bag!","It's a big blue suitcase","Flight RW 120","Thank you so much","Great. Thank you"]) {
    await p.click(`button:has-text("${t}")`); mark("c:"+t); await sleep(t==="Bag!"?2600:1900);
    await p.evaluate(()=>window.scrollTo({top:document.body.scrollHeight,behavior:"smooth"}));
  }
  await sleep(2500); mark("end");
  fs.writeFileSync("marks.txt", marks.join("\n")); const v = p.video(); await ctx.close(); await v.saveAs("rec.webm"); await b.close();
})();
