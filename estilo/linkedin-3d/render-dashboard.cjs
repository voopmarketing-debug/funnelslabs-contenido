// node render-dashboard.cjs -> img/dashboard.png (panel con KPIs en perspectiva, fondo transparente)
const path=require("path"),{execSync}=require("child_process");
const {chromium}=require(path.join(execSync("npm root -g").toString().trim(),"playwright"));
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1700,height:1300}});
await p.goto("file://"+path.resolve(__dirname,"dashboard.html"),{waitUntil:"networkidle"});
await p.evaluate(()=>Promise.all([...document.fonts].map(f=>f.load().catch(()=>{}))));await p.waitForTimeout(300);
await p.screenshot({path:path.resolve(__dirname,"img/dashboard-raw.png"),omitBackground:true});await b.close();})();
