// Uso: node render-motion.cjs  -> frames temporales + banner-animado.mp4 / .gif y banner-funnels-labs.png (estático para LinkedIn)
const path=require("path");const fs=require("fs");const {execSync}=require("child_process");
const {chromium}=require(path.join(execSync("npm root -g").toString().trim(),"playwright"));
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1700,height:500},deviceScaleFactor:1});
await p.goto("file://"+path.resolve(__dirname,"banner-motion.html"),{waitUntil:"networkidle"});
await p.evaluate(()=>Promise.all([...document.fonts].map(f=>f.load().catch(()=>{}))));await p.waitForTimeout(300);
const el=await p.$("#bn");const dir=path.join(__dirname,"_frames");fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir);
const FPS=30,DUR=6000,N=FPS*DUR/1000;
for(let i=0;i<N;i++){await p.evaluate(t=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=t}),i*1000/FPS);
 await el.screenshot({path:path.join(dir,`f${String(i).padStart(4,"0")}.png`)});}
// estático: instante con el flujo completo
await p.evaluate(()=>document.getAnimations().forEach(a=>{a.pause();a.currentTime=5200}));
await el.screenshot({path:path.join(__dirname,"banner-funnels-labs.png")});
await b.close();
execSync(`ffmpeg -y -loglevel error -framerate ${FPS} -i ${dir}/f%04d.png -c:v libx264 -pix_fmt yuv420p -crf 17 -movflags +faststart ${path.join(__dirname,"banner-animado.mp4")}`);
execSync(`ffmpeg -y -loglevel error -framerate ${FPS} -i ${dir}/f%04d.png -vf "fps=20,scale=1056:-1:flags=lanczos,split[a][b];[a]palettegen=max_colors=128[p];[b][p]paletteuse=dither=bayer:bayer_scale=4" -loop 0 ${path.join(__dirname,"banner-animado.gif")}`);
fs.rmSync(dir,{recursive:true,force:true});console.log("ok");})();
