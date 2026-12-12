// Uso: node _video.cjs carrusel.html salida.mp4 [fps]
// Exporta el carrusel animado (cada slide dura su data-dur) a MP4 1080x1350. Los fotogramas van a una carpeta temporal del sistema.
const path=require("path"),fs=require("fs"),os=require("os"),{execSync}=require("child_process");
const {chromium}=require(path.join(execSync("npm root -g").toString().trim(),"playwright"));
(async()=>{const FPS=+(process.argv[4]||25);const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1350}});
await p.goto("file://"+path.resolve(process.argv[2]),{waitUntil:"networkidle"});
await p.evaluate(()=>Promise.all([...document.fonts].map(f=>f.load().catch(()=>{}))));await p.waitForTimeout(300);
await p.evaluate(()=>{document.body.classList.add("anim");document.body.style.cssText="padding:0;gap:0;display:block;background:#000"});
const els=await p.$$(".slide");const durs=await p.$$eval(".slide",a=>a.map(x=>+x.dataset.dur));
const dir=fs.mkdtempSync(path.join(os.tmpdir(),"vf-"));let k=0;
for(let s=0;s<els.length;s++){const N=Math.round(durs[s]*FPS);
 for(let i=0;i<N;i++){await p.evaluate(t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t}),i*1000/FPS);
  await els[s].screenshot({path:path.join(dir,`f${String(k++).padStart(5,"0")}.png`)});}}
await b.close();
execSync(`ffmpeg -y -loglevel error -framerate ${FPS} -i ${dir}/f%05d.png -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart ${path.resolve(process.argv[3])}`);
console.log("ok",k,"frames",dir);})();
