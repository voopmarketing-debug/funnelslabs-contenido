#!/usr/bin/env python3
"""Genera una historia de Instagram en VIDEO (1080x1920, 8 s) del tipo «Responde esta historia con PALABRA».

Todo el mensaje se ve desde el primer fotograma: distintivo de oferta gratis + titular + portada del PDF +
3 beneficios + «Responde esta historia con PALABRA y te lo mando por DM». El campo de texto escribe la palabra solo.

Uso:
  python3 historia.py --marca marca.json --oferta oferta.json --salida historias/mi-oferta
  (opcional) --fuentes-css ruta.css   para usar una fuente local en vez de Google Fonts
  (opcional) --sin-video              solo crea el HTML

oferta.json:
  {
    "palabra": "KIT",
    "badge": "Kit gratis · 5 págs.",
    "titular": "Calcula cuánto *pierdes* por no responder a tiempo",
    "beneficios": ["Beneficio 1", "Beneficio 2", "Beneficio 3"],
    "portada": "ruta/al/pdf-o-imagen.pdf"      (PDF: usa su página 1; necesita pdftoppm)
  }
"""
import argparse, json, os, re, shutil, subprocess, sys, html as H

AQUI = os.path.dirname(os.path.abspath(__file__))

def cargar(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)

def resaltar(t):
    """*palabra* -> <b>palabra</b> (color de acento)."""
    return re.sub(r"\*(.+?)\*", r"<b>\1</b>", H.escape(t, quote=False))

def portada_a_png(ruta, destino):
    if ruta.lower().endswith(".pdf"):
        if not shutil.which("pdftoppm"):
            sys.exit("Para usar un PDF como portada instala poppler (pdftoppm), o pasa una imagen PNG/JPG.")
        base = destino[:-4]
        subprocess.run(["pdftoppm", "-f", "1", "-l", "1", "-r", "130", "-png", "-singlefile", ruta, base], check=True)
    else:
        shutil.copy(ruta, destino)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--marca", required=True)
    ap.add_argument("--oferta", required=True)
    ap.add_argument("--salida", required=True)
    ap.add_argument("--fuentes-css")
    ap.add_argument("--sin-video", action="store_true")
    a = ap.parse_args()

    m, o = cargar(a.marca), cargar(a.oferta)
    c = m["colores"]
    os.makedirs(os.path.join(a.salida, "img"), exist_ok=True)
    portada_a_png(o["portada"], os.path.join(a.salida, "img", "portada.png"))
    logo_html = '<div class="lg">%s</div>' % H.escape(m["nombre"][:1].upper())
    if m.get("logo") and os.path.exists(m["logo"]):
        shutil.copy(m["logo"], os.path.join(a.salida, "img", "logo.png"))
        logo_html = '<img src="img/logo.png">'
    if a.fuentes_css:
        fuente = '<link rel="stylesheet" href="%s">' % os.path.abspath(a.fuentes_css)
    else:
        fuente = '<link href="https://fonts.googleapis.com/css2?family=%s:wght@500;600;700;800&display=swap" rel="stylesheet">' % m["fuente"].replace(" ", "+")

    palabra = o["palabra"].upper()
    letras = "".join('<i style="--d:%.2fs">%s</i>' % (1.2 + k * .42, H.escape(ch)) for k, ch in enumerate(palabra))
    items = "".join(
        '<div class="it" style="--d:%.2fs"><svg viewBox="0 0 54 54"><circle cx="27" cy="27" r="27" fill="var(--acento)"/>'
        '<path d="M15 28l8 8 17-18" fill="none" stroke="var(--sobre)" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
        '<span>%s</span></div>' % (.4 + k * .45, resaltar(t)) for k, t in enumerate(o["beneficios"][:3]))
    fs = 132 if len(palabra) <= 5 else 108 if len(palabra) <= 7 else 92

    css = """
:root{--fondo:%(fondo)s;--texto:%(texto)s;--acento:%(acento)s;--sobre:%(sobre)s}
*{box-sizing:border-box;margin:0;padding:0}
body{background:#222;font-family:'%(fuente)s',Arial,sans-serif}
.slide{position:relative;width:1080px;height:1920px;background:var(--fondo);overflow:hidden;color:var(--texto)}
.slide:before{content:"";position:absolute;inset:0;background:radial-gradient(900px 900px at 80%% 38%%,color-mix(in srgb,var(--acento) 20%%,transparent),transparent 70%%),radial-gradient(800px 800px at 8%% 96%%,color-mix(in srgb,var(--acento) 10%%,transparent),transparent 70%%)}
.slide:after{content:"";position:absolute;inset:0;background-image:linear-gradient(color-mix(in srgb,var(--texto) 4%%,transparent) 1px,transparent 1px),linear-gradient(90deg,color-mix(in srgb,var(--texto) 4%%,transparent) 1px,transparent 1px);background-size:90px 90px;-webkit-mask-image:linear-gradient(180deg,transparent,#000 30%%,#000 70%%,transparent);mask-image:linear-gradient(180deg,transparent,#000 30%%,#000 70%%,transparent)}
.hd{position:absolute;left:84px;right:84px;top:262px;display:flex;align-items:center;justify-content:space-between;z-index:3}
.hd .l{display:flex;align-items:center;gap:20px;font-weight:700;font-size:34px}
.hd .l img,.hd .l .lg{width:68px;height:68px;border-radius:50%%;object-fit:cover}
.lg{background:var(--acento);color:var(--sobre);display:flex;align-items:center;justify-content:center;font-weight:800;font-size:36px}
.bdg{background:var(--acento);color:var(--sobre);font-weight:800;font-size:27px;letter-spacing:3px;border-radius:40px;padding:12px 30px;text-transform:uppercase}
.bd{position:absolute;left:84px;right:84px;top:392px;bottom:300px;z-index:3;display:flex;flex-direction:column;justify-content:space-between}
h1{font-weight:800;font-size:82px;line-height:1.04;letter-spacing:-2.5px}
h1 b,.it b{color:var(--acento);font-weight:800}
.mid{display:flex;align-items:center;gap:44px}
.cv{position:relative;flex:none;width:330px;height:467px;border-radius:12px;overflow:hidden;border:2px solid color-mix(in srgb,var(--texto) 18%%,transparent);box-shadow:0 40px 80px rgba(0,0,0,.55),0 0 110px color-mix(in srgb,var(--acento) 30%%,transparent);transform:rotate(-4deg);animation:flo 4s ease-in-out infinite}
.cv img{width:100%%;height:100%%;display:block;object-fit:cover}
.cv:after{content:"";position:absolute;top:-20%%;bottom:-20%%;width:45%%;left:-60%%;background:linear-gradient(100deg,transparent,rgba(255,255,255,.28),transparent);transform:skewX(-18deg);animation:sheen 4s ease-in-out infinite}
.its{display:flex;flex-direction:column;gap:34px}
.it{display:flex;gap:24px;align-items:flex-start}
.it svg{flex:none;width:54px;height:54px;margin-top:2px;animation:pop 4s ease-out infinite;animation-delay:var(--d)}
.it span{font-weight:700;font-size:40px;line-height:1.14;letter-spacing:-.6px}
.cta{display:flex;flex-direction:column}
.q{font-weight:800;font-size:46px;letter-spacing:-1px}
.row{display:flex;align-items:center;gap:30px;margin:14px 0 26px}
.pill{background:var(--acento);color:var(--sobre);font-weight:800;border-radius:30px;padding:6px 40px 12px;letter-spacing:-3px;line-height:1.1;animation:pul 1.6s ease-in-out infinite}
.row .t{font-weight:700;font-size:42px;line-height:1.12;letter-spacing:-.8px}
.lbl{font-weight:600;font-size:26px;letter-spacing:6px;opacity:.6;margin-bottom:16px}
.inp{height:112px;border:3px solid color-mix(in srgb,var(--texto) 55%%,transparent);border-radius:60px;display:flex;align-items:center;padding:0 48px;font-weight:800;font-size:56px;color:var(--acento);letter-spacing:1px}
.inp i{font-style:normal;display:inline-block;max-width:0;overflow:hidden;white-space:nowrap;animation:sh 0s forwards;animation-delay:var(--d)}
.cur{display:inline-block;width:28px;height:60px;background:var(--acento);margin-left:6px;border-radius:4px;animation:bl .9s steps(1) infinite}
@keyframes flo{0%%,100%%{transform:rotate(-4deg) translateY(0)}50%%{transform:rotate(-2deg) translateY(-14px)}}
@keyframes sheen{0%%,35%%{left:-60%%}75%%,100%%{left:130%%}}
@keyframes pop{0%%,100%%{transform:scale(1)}8%%{transform:scale(1.28)}18%%{transform:scale(1)}}
@keyframes pul{0%%,100%%{transform:scale(1)}50%%{transform:scale(1.045)}}
@keyframes sh{to{max-width:1.2em}}
@keyframes bl{0%%,49%%{opacity:1}50%%,100%%{opacity:0}}
""" % dict(fondo=c["fondo"], texto=c["texto"], acento=c["acento"], sobre=c["texto_sobre_acento"], fuente=m["fuente"])

    pagina = """<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Historia %(p)s</title>%(f)s<style>%(css)s</style></head><body data-w="1080" data-h="1920">
<section class="slide" data-dur="%(dur)s">
<div class="hd"><div class="l">%(logo)s<span>%(u)s</span></div><div class="bdg">%(badge)s</div></div>
<div class="bd">
<h1>%(h)s</h1>
<div class="mid"><div class="cv"><img src="img/portada.png"></div><div class="its">%(items)s</div></div>
<div class="cta"><div class="q">Responde esta historia con</div>
<div class="row"><div class="pill" style="font-size:%(fs)spx">%(p)s</div><div class="t">y te lo mando<br>por DM.</div></div>
<div class="lbl">↓ ESCRÍBELA AQUÍ ABAJO</div><div class="inp">%(letras)s<span class="cur"></span></div></div>
</div></section></body></html>""" % dict(p=H.escape(palabra), f=fuente, css=css, dur=o.get("duracion", 8), logo=logo_html,
        u=H.escape(m["usuario"]), badge=H.escape(o["badge"]), h=resaltar(o["titular"]), items=items.replace("<span>", "<span>"),
        fs=fs, letras=letras)
    ruta_html = os.path.join(a.salida, "historia.html")
    with open(ruta_html, "w", encoding="utf-8") as f:
        f.write(pagina)
    print("HTML:", ruta_html)
    if not a.sin_video:
        subprocess.run(["node", os.path.join(AQUI, "render-video.cjs"), ruta_html, os.path.join(a.salida, "historia.mp4")], check=True)

if __name__ == "__main__":
    main()
