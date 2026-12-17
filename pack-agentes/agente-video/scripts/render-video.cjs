// Uso: node render-video.cjs pagina.html salida.mp4 [fps]
// Exporta a MP4 todos los elementos .slide de la página, uno tras otro. Cada .slide dura su data-dur (segundos).
// Tamaño: atributos data-w / data-h del <body> (por defecto 1080x1920). No lleva audio.
const path = require("path"), fs = require("fs"), os = require("os"), { execSync } = require("child_process");
function pw() {
  try { return require("playwright"); } catch {}
  try { return require(path.join(execSync("npm root -g").toString().trim(), "playwright")); } catch {}
  console.error("Falta Playwright: npm i -g playwright && npx playwright install chromium");
  process.exit(1);
}
(async () => {
  const [html, out, fpsArg] = process.argv.slice(2);
  if (!html || !out) { console.error("Uso: node render-video.cjs pagina.html salida.mp4 [fps]"); process.exit(1); }
  const FPS = +(fpsArg || 25), { chromium } = pw(), b = await chromium.launch();
  const probe = await b.newPage();
  await probe.goto("file://" + path.resolve(html));
  const W = +(await probe.$eval("body", x => x.dataset.w)) || 1080;
  const H = +(await probe.$eval("body", x => x.dataset.h)) || 1920;
  await probe.close();
  const p = await b.newPage({ viewport: { width: W, height: H } });
  await p.goto("file://" + path.resolve(html), { waitUntil: "networkidle" });
  await p.evaluate(() => Promise.all([...document.fonts].map(f => f.load().catch(() => {}))));
  await p.waitForTimeout(300);
  await p.addStyleTag({ content: "body{padding:0!important;margin:0!important;display:block!important}" });
  const els = await p.$$(".slide");
  const durs = await p.$$eval(".slide", a => a.map(x => +x.dataset.dur || 4));
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), "vid-"));
  let k = 0;
  for (let s = 0; s < els.length; s++) {
    const N = Math.round(durs[s] * FPS);
    for (let i = 0; i < N; i++) {
      await p.evaluate(t => document.getAnimations().forEach(a => { a.pause(); a.currentTime = t; }), i * 1000 / FPS);
      await els[s].screenshot({ path: path.join(dir, `f${String(k++).padStart(5, "0")}.png`) });
    }
  }
  await b.close();
  execSync(`ffmpeg -y -loglevel error -framerate ${FPS} -i ${dir}/f%05d.png -c:v libx264 -pix_fmt yuv420p -crf 18 -movflags +faststart ${path.resolve(out)}`);
  console.log("listo:", out, k, "fotogramas");
})();
