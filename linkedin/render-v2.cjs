// Uso: node render-v2.cjs -> v2-A.png / v2-B.png (1584x396), v2-empresa.png (1128x191) y @2x
const path=require("path");const {execSync}=require("child_process");
const {chromium}=require(path.join(execSync("npm root -g").toString().trim(),"playwright"));
(async()=>{const b=await chromium.launch();for(const sc of [1,2]){const p=await b.newPage({viewport:{width:1700,height:1400},deviceScaleFactor:sc});
await p.goto("file://"+path.resolve(__dirname,"banners-v2.html"),{waitUntil:"networkidle"});
await p.evaluate(()=>Promise.all([...document.fonts].map(f=>f.load().catch(()=>{}))));await p.waitForTimeout(300);
for(const [id,f] of [["A","v2-A"],["B","v2-B"],["C","v2-empresa"]]) await (await p.$("#"+id)).screenshot({path:path.join(__dirname,f+(sc==2?"@2x":"")+".png")});await p.close();}
await b.close();})();
