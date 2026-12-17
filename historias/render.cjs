// Uso: node render.cjs [serie ...]  (sin args: todas) -> <serie>/historia.mp4 (1080x1920, 25 fps)
const path=require("path"),fs=require("fs"),os=require("os"),{execSync}=require("child_process");
const {chromium}=require(path.join(execSync("npm root -g").toString().trim(),"playwright"));
(async()=>{
 const root=__dirname;
 let dirs=process.argv.slice(2); if(!dirs.length) dirs=fs.readdirSync(root).filter(d=>fs.existsSync(path.join(root,d,"historia.html")));
 const b=await chromium.launch();const p=await b.newPage({viewport:{width:1080,height:1920}});
 for(const d of dirs){
  await p.goto("file://"+path.join(root,d,"historia.html"),{waitUntil:"networkidle"});
  await p.evaluate(()=>Promise.all([...document.fonts].map(f=>f.load().catch(()=>{}))));await p.waitForTimeout(300);
  await p.addStyleTag({content:"body{padding:0!important;margin:0!important;background:#000!important}"});
  const el=await p.$(".slide");const dur=await p.$eval(".slide",x=>+x.dataset.dur);const FPS=25;
  const dir=fs.mkdtempSync(path.join(os.tmpdir(),"st-"));const N=Math.round(dur*FPS);
  for(let i=0;i<N;i++){await p.evaluate(t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t}),i*1000/FPS);
   await el.screenshot({path:path.join(dir,`f${String(i).padStart(4,"0")}.png`)});}
  execSync(`ffmpeg -y -loglevel error -framerate ${FPS} -i ${dir}/f%04d.png -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart ${path.join(root,d,"historia.mp4")}`);
  console.log("ok",d);
 }
 await b.close();
})();
