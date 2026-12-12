// Uso: node _pdf.cjs carrusel.html salida.pdf  -> PDF 1080x1350 por página (LinkedIn lo sube como documento)
const path=require("path");const {execSync}=require("child_process");
const {chromium}=require(path.join(execSync("npm root -g").toString().trim(),"playwright"));
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto("file://"+path.resolve(process.argv[2]),{waitUntil:"networkidle"});
await p.evaluate(()=>Promise.all([...document.fonts].map(f=>f.load().catch(()=>{}))));await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
await p.pdf({path:process.argv[3],width:"1080px",height:"1350px",printBackground:true,margin:{top:0,right:0,bottom:0,left:0}});await b.close();})();
