// Uso: node captura.cjs ruta/index.html
// Guarda captura-escritorio.png (1440 px, página completa) y captura-movil.png (390 px) junto al HTML.
const path = require("path"), { execSync } = require("child_process");
function pw() {
  try { return require("playwright"); } catch {}
  try { return require(path.join(execSync("npm root -g").toString().trim(), "playwright")); } catch {}
  console.error("Falta Playwright: npm i -g playwright && npx playwright install chromium");
  process.exit(1);
}
(async () => {
  const html = path.resolve(process.argv[2]), dir = path.dirname(html);
  const { chromium } = pw(), b = await chromium.launch();
  for (const [nombre, w, h, f] of [["escritorio", 1440, 900, 1], ["movil", 390, 844, 2]]) {
    const p = await b.newPage({ viewport: { width: w, height: h }, deviceScaleFactor: f });
    await p.goto("file://" + html, { waitUntil: "networkidle" });
    await p.evaluate(() => Promise.all([...document.fonts].map(x => x.load().catch(() => {}))));
    await p.addStyleTag({ content: ".wa{display:none!important}" });
    await p.waitForTimeout(300);
    await p.screenshot({ path: path.join(dir, `captura-${nombre}.png`), fullPage: true });
    await p.close();
  }
  await b.close();
  console.log("capturas listas en", dir);
})();
