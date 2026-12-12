// Uso: node render.cjs -> banner-personal.png (1584x396), banner-empresa.png (1128x191), logo-empresa.png (400x400) y versiones @2x
const path=require("path");const {execSync}=require("child_process");
const {chromium}=require(path.join(execSync("npm root -g").toString().trim(),"playwright"));
(async()=>{const b=await chromium.launch();for(const sc of [1,2]){const p=await b.newPage({viewport:{width:1700,height:1200},deviceScaleFactor:sc});
await p.goto("file://"+path.resolve(__dirname,"banners.html"),{waitUntil:"networkidle"});
await p.evaluate(()=>Promise.all([...document.fonts].map(f=>f.load().catch(()=>{}))));await p.waitForTimeout(300);
for(const [id,f] of [["personal","banner-personal"],["empresa","banner-empresa"],["logo","logo-empresa"]]) await (await p.$("#"+id)).screenshot({path:path.join(__dirname,f+(sc==2?"@2x":"")+".png")});await p.close();}
await b.close();})();
