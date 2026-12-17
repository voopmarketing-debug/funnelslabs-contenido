#!/usr/bin/env python3
"""Genera una página web DEMO de una sola página para un negocio (para mostrársela a un prospecto) y sus capturas.

Uso:
  python3 demo.py --datos demo.json --salida demos/clinica-aurora
  (opcional) --fuentes-css ruta.css   fuente local en vez de Google Fonts
  (opcional) --sin-capturas           solo crea index.html

demo.json (ver assets/demo.ejemplo.json):
  negocio, nicho, ciudad, titular, subtitulo, boton, whatsapp (solo dígitos con indicativo), servicios [{titulo, texto}],
  diferenciales [str], pasos [str], testimonios [{texto, nombre}] (OPCIONAL: si no los das, la sección no aparece),
  horario, direccion, agencia (quien hace la demo), fuente, colores {fondo, texto, acento, texto_sobre_acento, acento2}
"""
import argparse, json, os, subprocess, html as H

AQUI = os.path.dirname(os.path.abspath(__file__))

def e(t):
    return H.escape(t or "", quote=True)

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--datos", required=True); ap.add_argument("--salida", required=True)
    ap.add_argument("--fuentes-css"); ap.add_argument("--sin-capturas", action="store_true")
    a = ap.parse_args()
    d = json.load(open(a.datos, encoding="utf-8"))
    c = d["colores"]; fam = d.get("fuente", "Montserrat")
    os.makedirs(a.salida, exist_ok=True)
    fuente = ('<link rel="stylesheet" href="%s">' % os.path.abspath(a.fuentes_css)) if a.fuentes_css else \
        '<link href="https://fonts.googleapis.com/css2?family=%s:wght@400;500;600;700;800&display=swap" rel="stylesheet">' % fam.replace(" ", "+")
    wa = "https://wa.me/%s?text=%s" % (d.get("whatsapp", ""), "Hola%2C%20vi%20su%20p%C3%A1gina%20y%20quiero%20m%C3%A1s%20informaci%C3%B3n")
    servicios = "".join('<article class="card"><span class="n">%02d</span><h3>%s</h3><p>%s</p></article>' % (i + 1, e(s["titulo"]), e(s["texto"])) for i, s in enumerate(d["servicios"]))
    difs = "".join('<li><i></i><span>%s</span></li>' % e(x) for x in d.get("diferenciales", []))
    pasos = "".join('<li><b>%d</b><span>%s</span></li>' % (i + 1, e(x)) for i, x in enumerate(d.get("pasos", [])))
    testi = ""
    if d.get("testimonios"):
        testi = '<section class="sec"><div class="w"><p class="kick">Lo que dicen</p><h2>Personas que ya confiaron</h2><div class="grid2">%s</div></div></section>' % "".join(
            '<blockquote class="card q"><p>“%s”</p><cite>%s</cite></blockquote>' % (e(t["texto"]), e(t["nombre"])) for t in d["testimonios"])
    css = """
:root{--bg:%(fondo)s;--ink:%(texto)s;--ac:%(acento)s;--on:%(sobre)s;--ac2:%(acento2)s;
--surf:color-mix(in srgb,var(--ink) 5%%,var(--bg));--line:color-mix(in srgb,var(--ink) 13%%,var(--bg));--mut:color-mix(in srgb,var(--ink) 70%%,var(--bg))}
*{box-sizing:border-box;margin:0;padding:0}html{scroll-behavior:smooth}
body{font-family:'%(fam)s',system-ui,Arial,sans-serif;background:var(--bg);color:var(--ink);line-height:1.55;-webkit-font-smoothing:antialiased}
.w{max-width:1120px;margin:0 auto;padding:0 24px}
a{color:inherit;text-decoration:none}
.demo{background:var(--ink);color:var(--bg);text-align:center;font-size:13px;font-weight:600;padding:9px 12px;letter-spacing:.3px}
.nav{position:sticky;top:0;z-index:5;background:color-mix(in srgb,var(--bg) 88%%,transparent);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.nav .w{display:flex;align-items:center;justify-content:space-between;height:72px}
.logo{font-weight:800;font-size:20px;letter-spacing:-.5px;display:flex;align-items:center;gap:10px;white-space:nowrap}
.logo i{width:14px;height:14px;border-radius:5px;background:var(--ac)}
.btn{display:inline-flex;align-items:center;gap:10px;background:var(--ac);color:var(--on);font-weight:700;padding:14px 26px;border-radius:999px;font-size:16px;transition:transform .15s}
.btn:hover{transform:translateY(-2px)}
.btn.ghost{background:transparent;color:var(--ink);border:2px solid var(--line)}
.hero{padding:88px 0 72px;position:relative;overflow:hidden}
.hero:before{content:"";position:absolute;width:640px;height:640px;right:-160px;top:-120px;border-radius:50%%;background:radial-gradient(circle,color-mix(in srgb,var(--ac) 28%%,transparent),transparent 68%%)}
.hero .w{position:relative}
.tag{display:inline-block;background:var(--ac2);color:var(--ink);font-weight:700;font-size:13px;letter-spacing:1.4px;text-transform:uppercase;padding:8px 16px;border-radius:999px;margin-bottom:24px}
h1{font-size:clamp(36px,6.2vw,68px);line-height:1.05;letter-spacing:-2px;font-weight:800;max-width:800px}
.hero p.s{font-size:clamp(17px,2.1vw,21px);color:var(--mut);max-width:620px;margin:22px 0 34px}
.row{display:flex;gap:14px;flex-wrap:wrap}
.sec{padding:76px 0}.alt{background:var(--surf)}
.kick{font-weight:700;font-size:13px;letter-spacing:1.6px;text-transform:uppercase;color:color-mix(in srgb,var(--ac) 55%%,var(--ink));margin-bottom:12px}
h2{font-size:clamp(28px,4vw,44px);letter-spacing:-1.2px;line-height:1.1;font-weight:800;margin-bottom:36px;max-width:680px}
.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:20px}
.grid2{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:20px}
.card{background:var(--bg);border:1px solid var(--line);border-radius:22px;padding:28px}
.alt .card{background:var(--bg)}
.card .n{display:inline-block;font-weight:800;font-size:13px;background:var(--ac);color:var(--on);border-radius:999px;padding:4px 12px;margin-bottom:16px}
.card h3{font-size:21px;letter-spacing:-.4px;margin-bottom:8px}.card p{color:var(--mut);font-size:16px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:48px;align-items:start}
.ul{list-style:none;display:flex;flex-direction:column;gap:16px}
.ul li{display:flex;gap:14px;align-items:flex-start;font-weight:600;font-size:18px}
.ul i{flex:none;width:26px;height:26px;border-radius:50%%;background:var(--ac);margin-top:2px;position:relative}
.ul i:after{content:"";position:absolute;left:8px;top:5px;width:6px;height:11px;border:solid var(--on);border-width:0 3px 3px 0;transform:rotate(45deg)}
.steps{list-style:none;display:flex;flex-direction:column;gap:18px}
.steps li{display:flex;gap:18px;align-items:center;background:var(--bg);border:1px solid var(--line);border-radius:18px;padding:18px 22px;font-weight:600}
.steps b{flex:none;width:42px;height:42px;border-radius:50%%;background:var(--ink);color:var(--bg);display:flex;align-items:center;justify-content:center}
.q p{color:var(--ink);font-size:18px;font-weight:500}.q cite{display:block;margin-top:14px;font-style:normal;font-weight:700;color:var(--mut);font-size:14px}
.cta{background:var(--ink);color:var(--bg);border-radius:32px;padding:56px 40px;text-align:center;margin:76px auto}
.cta h2{margin:0 auto 14px;color:var(--bg)}.cta p{color:color-mix(in srgb,var(--bg) 75%%,transparent);margin-bottom:28px}
.info{display:flex;gap:40px;flex-wrap:wrap;color:var(--mut);font-size:15px}.info b{display:block;color:var(--ink);font-size:13px;letter-spacing:1.2px;text-transform:uppercase;margin-bottom:4px}
footer{border-top:1px solid var(--line);padding:28px 0;color:var(--mut);font-size:13px}
.wa{position:fixed;right:20px;bottom:20px;z-index:9;background:#25D366;color:#fff;font-weight:700;border-radius:999px;padding:14px 22px;box-shadow:0 10px 30px rgba(0,0,0,.25);font-size:15px}
@media(max-width:760px){.logo{font-size:17px}.nav .w{gap:10px}.two{grid-template-columns:1fr;gap:32px}.hero{padding:56px 0 48px}.nav .btn{padding:11px 18px;font-size:14px}.sec{padding:54px 0}.cta{padding:40px 24px;margin:54px 16px}}
""" % dict(fondo=c["fondo"], texto=c["texto"], acento=c["acento"], sobre=c["texto_sobre_acento"], acento2=c["acento2"], fam=fam)
    info = "".join('<div><b>%s</b>%s</div>' % (k, e(v)) for k, v in (("Horario", d.get("horario")), ("Dónde", d.get("direccion") or d.get("ciudad"))) if v)
    agencia = e(d.get("agencia", ""))
    pagina = """<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>%(n)s · %(c)s</title><meta name="description" content="%(s)s">%(f)s<style>%(css)s</style></head><body>
<div class="demo">DEMO de diseño%(ag)s · no es el sitio oficial de %(n)s</div>
<header class="nav"><div class="w"><a class="logo" href="#"><i></i>%(n)s</a><a class="btn" href="%(wa)s">%(b)s</a></div></header>
<section class="hero"><div class="w"><span class="tag">%(nicho)s · %(c)s</span><h1>%(t)s</h1><p class="s">%(s)s</p>
<div class="row"><a class="btn" href="%(wa)s">%(b)s →</a><a class="btn ghost" href="#servicios">Ver servicios</a></div></div></section>
<section class="sec alt" id="servicios"><div class="w"><p class="kick">Servicios</p><h2>Lo que podemos hacer por ti</h2><div class="grid">%(serv)s</div></div></section>
<section class="sec"><div class="w two"><div><p class="kick">Por qué elegirnos</p><h2>Una experiencia clara de principio a fin</h2><ul class="ul">%(difs)s</ul></div>
<div><p class="kick">Cómo funciona</p><h2>Empezar es fácil</h2><ol class="steps">%(pasos)s</ol></div></div></section>
%(testi)s
<div class="w"><div class="cta"><h2>%(ctat)s</h2><p>%(ctas)s</p><a class="btn" href="%(wa)s">%(b)s →</a></div></div>
<footer><div class="w"><div class="info">%(info)s</div><p style="margin-top:18px">Demo de diseño creada%(ag2)s con fines de presentación. Textos y datos de ejemplo.</p></div></footer>
<a class="wa" href="%(wa)s">Escríbenos por WhatsApp</a></body></html>""" % dict(
        n=e(d["negocio"]), c=e(d.get("ciudad", "")), s=e(d["subtitulo"]), f=fuente, css=css, ag=(" de " + agencia) if agencia else "",
        ag2=(" por " + agencia) if agencia else "", wa=wa, b=e(d.get("boton", "Escríbenos")), nicho=e(d.get("nicho", "")),
        t=e(d["titular"]), serv=servicios, difs=difs, pasos=pasos, testi=testi, info=info,
        ctat=e(d.get("cta_titulo", "¿Listo para dar el primer paso?")), ctas=e(d.get("cta_texto", "Escríbenos por WhatsApp y te respondemos hoy.")))
    ruta = os.path.join(a.salida, "index.html")
    open(ruta, "w", encoding="utf-8").write(pagina)
    print("HTML:", ruta)
    if not a.sin_capturas:
        subprocess.run(["node", os.path.join(AQUI, "captura.cjs"), ruta], check=True)

if __name__ == "__main__":
    main()
