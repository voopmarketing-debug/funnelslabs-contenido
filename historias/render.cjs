// Uso: node render.cjs [carpeta-historia ...]  (sin args: todas)
// Exporta slide-0N.png (1080x1920, estático) y historia-0N.mp4 (animado, 25 fps) por cada slide.
const path=require("path"),fs=require("fs"),os=require("os"),{execSync}=require("child_process");
const {chromium}=require(path.join(execSync("npm root -g").toString().trim(),"playwright"));
(async()=>{
 const root=__dirname;
 let dirs=process.argv.slice(2); if(!dirs.length) dirs=fs.readdirSync(root).filter(d=>fs.existsSync(path.join(root,d,"carrusel.html")));
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 for(const d of dirs){
  await p.goto("file://"+path.join(root,d,"carrusel.html"),{waitUntil:"networkidle"});
  await p.evaluate(()=>Promise.all([...document.fonts].map(f=>f.load().catch(()=>{}))));await p.waitForTimeout(300);
  await p.addStyleTag({content:"body{padding:0!important;gap:0!important;display:block!important;background:#000!important}"});
  let els=await p.$$(".slide");
  for(let i=0;i<els.length;i++) await els[i].screenshot({path:path.join(root,d,`slide-0${i+1}.png`)});
  await p.evaluate(()=>document.body.classList.add("anim"));
  const durs=await p.$$eval(".slide",a=>a.map(x=>+x.dataset.dur));
  const FPS=25;
  for(let s=0;s<els.length;s++){
   const dir=fs.mkdtempSync(path.join(os.tmpdir(),"st-"));const N=Math.round(durs[s]*FPS);
   for(let i=0;i<N;i++){await p.evaluate(t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t}),i*1000/FPS);
    await els[s].screenshot({path:path.join(dir,`f${String(i).padStart(4,"0")}.png`)});}
   execSync(`ffmpeg -y -loglevel error -framerate ${FPS} -i ${dir}/f%04d.png -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart ${path.join(root,d,`historia-0${s+1}.mp4`)}`);
  }
  await p.evaluate(()=>document.body.classList.remove("anim"));
  console.log("ok",d);
 }
 await b.close();
})();
