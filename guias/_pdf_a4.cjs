// Uso: node guias/_pdf_a4.cjs entrada.html salida.pdf
const path=require("path");const {execSync}=require("child_process");
const {chromium}=require(path.join(execSync("npm root -g").toString().trim(),"playwright"));
(async()=>{const b=await chromium.launch();const p=await b.newPage();
await p.goto("file://"+path.resolve(process.argv[2]),{waitUntil:"networkidle"});
await p.evaluate(()=>Promise.all([...document.fonts].map(f=>f.load().catch(()=>{}))));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.pdf({path:process.argv[3],format:"A4",printBackground:true});await b.close();})();
