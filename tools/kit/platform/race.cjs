const { chromium } = require("/home/claude/.npm-global/lib/node_modules/playwright");
const fs = require("fs"); const { execSync } = require("child_process");
const sql = (q) => execSync(`psql -h localhost -p 5433 -U postgres ruwad -q -c ${JSON.stringify(q)}`);
const tok = fs.readFileSync("tok.txt","utf8").trim();
const sleep = (ms) => new Promise(r => setTimeout(r, ms));
const day = new Date().toLocaleDateString("en-CA", { timeZone: "Asia/Jerusalem" });
(async () => {
  sql(`delete from "Attempt"; delete from "ActivityJoin"; update "Activity" set "startedAt"=null, status='OPEN' where id='race-1'`);
  const b = await chromium.launch();
  const ctx = await b.newContext({ viewport: { width: 864, height: 1536 }, deviceScaleFactor: 1, locale: "ar", });
  await ctx.addCookies([{ name: "ruwad_kid", value: tok, domain: "localhost", path: "/" }]);
  await ctx.addInitScript(() => { const s = document.createElement("style"); s.textContent = "nextjs-portal{display:none!important} .kid,.kid .player,.kid .race-lobby{min-height:768px!important} .race-on .player{min-height:0!important} @keyframes fall { to { top: 780px; transform: rotate(360deg); } }"; Element.prototype.scrollIntoView = function(){}; window.scrollTo = function(){}; document.addEventListener("DOMContentLoaded", () => { document.documentElement.style.zoom = "2"; document.head.appendChild(s); }); });
  const p = await ctx.newPage();
  const cdp = await ctx.newCDPSession(p); fs.rmSync("fr",{recursive:true,force:true}); fs.mkdirSync("fr"); let fi=0; const ft=[];
  cdp.on("Page.screencastFrame", async (f) => { const n = String(fi++).padStart(5,"0"); fs.writeFileSync(`fr/${n}.jpg`, Buffer.from(f.data,"base64")); ft.push(`${n} ${f.metadata.timestamp}`); cdp.send("Page.screencastFrameAck",{sessionId:f.sessionId}).catch(()=>{}); });
  await cdp.send("Page.startScreencast",{format:"jpeg",quality:92,maxWidth:864,maxHeight:1536,everyNthFrame:1});
  const t0 = Date.now(); const mark = (n) => fs.appendFileSync("marks.txt", `${n} ${((Date.now()-t0)/1000).toFixed(2)}\n`);
  fs.writeFileSync("marks.txt", "");
  await p.goto("http://localhost:3999/play/home", { waitUntil: "networkidle" });
  await sleep(500); mark("home"); await sleep(1800);
  await p.click("text=مقارنة الأعداد وترتيبها >> nth=0"); 
  await p.waitForURL(/race-1/); mark("lobby");
  await sleep(1500);
  for (const k of ["kid-1","kid-2","kid-3","kid-4"]) { sql(`insert into "ActivityJoin"(id,"activityId","studentId") values ('j-${k}','race-1','${k}')`); await sleep(900); }
  await sleep(800);
  sql(`update "Activity" set "startedAt"=(now() at time zone 'UTC')+interval '4 second' where id='race-1'`);
  mark("countdown");
  await sleep(5200);
  mark("go");
  // rivals: speed profile (seconds per question)
  const rivals = { "kid-1": 2.75, "kid-2": 2.95, "kid-3": 3.3, "kid-4": 3.8 };
  const rq = { "kid-1": 0, "kid-2": 0, "kid-3": 0, "kid-4": 0 }; const rnext = {}; for (const k in rivals) rnext[k] = Date.now() + 1200 + rivals[k]*1000*(0.8+Math.random()*0.3);
  let stop = false;
  (async () => { while (!stop) { const now = Date.now(); for (const k in rivals) { if (rq[k] < 8 && now >= rnext[k]) { const ok = !(k==="kid-3" && rq[k]===2) && !(k==="kid-2" && rq[k]===5); sql(`insert into "Attempt"(id,"studentId","activityId","skillId",level,"qIndex",correct,ms,day) values ('a-${k}-${rq[k]}','${k}','race-1','g7.compare',1,${rq[k]},${ok},${Math.round(rivals[k]*1000)},'${day}')`); rq[k]++; rnext[k] = now + rivals[k]*1000*(0.8+Math.random()*0.4);} } await sleep(150);} })();
  await p.click("text=هَيّا نُجيبُ", { timeout: 8000 }); mark("start");
  for (let q = 0; q < 8; q++) {
    try { await p.waitForSelector("button.choice", { timeout: 8000 }); } catch(e) { await p.screenshot({path:"stuck.png"}); fs.writeFileSync("stuck.txt", await p.evaluate(()=>document.body.innerText)); throw e; }
    await sleep(q === 0 ? 700 : 750);
    const txt = await p.evaluate(() => document.querySelector(".kid")?.innerText || document.body.innerText);
    const m = txt.replace(/−/g,"-").match(/(-?\d+)\s*☐\s*(-?\d+)/);
    let sym = "=";
    if (m) { const a = +m[1], c = +m[2]; sym = a < c ? "<" : a > c ? ">" : "="; }
    const btns = await p.$$("button.choice");
    let clicked = false;
    for (const bt of btns) { if ((await bt.innerText()).trim() === sym) { await bt.click(); clicked = true; break; } }
    if (!clicked) { console.log("no match", q, txt.slice(0,200)); await btns[0].click(); }
    mark("q"+q);
    await sleep(1300);
  }
  mark("done");
  await sleep(6000);
  stop = true;
  await p.screenshot({ path: "end.png" });
  await cdp.send("Page.stopScreencast"); fs.writeFileSync("ft.txt", ft.join("\n")); await ctx.close(); await b.close();
  console.log(fs.readFileSync("marks.txt","utf8"));
})();
