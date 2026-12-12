// Uso: node render-ref.cjs -> opcion-1.png, opcion-2.png (1584x396) y @2x
const path=require("path");const {execSync}=require("child_process");
const {chromium}=require(path.join(execSync("npm root -g").toString().trim(),"playwright"));
(async()=>{const b=await chromium.launch();for(const sc of [1,2]){const p=await b.newPage({viewport:{width:1700,height:900},deviceScaleFactor:sc});
await p.goto("file://"+path.resolve(__dirname,"banners-ref.html"),{waitUntil:"networkidle"});
await p.evaluate(()=>Promise.all([...document.fonts].map(f=>f.load().catch(()=>{}))));await p.waitForTimeout(300);
for(const [id,f] of [["o1","opcion-1"],["o2","opcion-2"]]) await (await p.$("#"+id)).screenshot({path:path.join(__dirname,f+(sc==2?"@2x":"")+".png")});await p.close();}
await b.close();})();
