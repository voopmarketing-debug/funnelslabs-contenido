#!/usr/bin/env python3
"""Crea un REEL / short en video (1080x1920, MP4 sin audio) de texto animado a partir de un guion en JSON.

Cada escena entra con animación (las palabras suben una por una), hay barra de progreso arriba y la última
escena puede cerrar con «Responde la historia con PALABRA».

Uso:
  python3 reel.py --marca marca.json --guion guion.json --salida reels/mi-reel
  (opcional) --fuentes-css ruta.css   fuente local en vez de Google Fonts
  (opcional) --sin-video              solo crea el HTML

guion.json:
  {
    "escenas": [
      {"tipo": "gancho", "texto": "Tu competencia ya probó lo que tú *aún no*"},
      {"tipo": "punto",  "numero": 1, "texto": "Entra a la *Biblioteca de anuncios* de Meta"},
      {"tipo": "dato",   "dato": "7 de 10", "texto": "mensajes se responden tarde"},
      {"tipo": "cta",    "texto": "Responde la historia que acabo de subir con", "palabra": "KIT"}
    ]
  }
  Marca una palabra con *asteriscos* para pintarla con el color de acento.
  Opcional por escena: "duracion" (segundos) y "fondo" (ruta a una imagen que va detrás, oscurecida).
"""
import argparse, json, os, re, shutil, subprocess, html as H

AQUI = os.path.dirname(os.path.abspath(__file__))

def cargar(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)

def palabras(t, d0=0.15, paso=0.16):
    """Devuelve HTML con cada palabra animada; *x* = acento."""
    out, k = [], 0
    for tok in re.split(r"(\*[^*]+\*)", t):
        if not tok:
            continue
        acento = tok.startswith("*") and tok.endswith("*")
        for w in (tok[1:-1] if acento else tok).split():
            out.append('<span class="w%s" style="--d:%.2fs">%s</span>' % (" a" if acento else "", d0 + k * paso, H.escape(w)))
            k += 1
    return " ".join(out), k

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--marca", required=True)
    ap.add_argument("--guion", required=True)
    ap.add_argument("--salida", required=True)
    ap.add_argument("--fuentes-css")
    ap.add_argument("--sin-video", action="store_true")
    a = ap.parse_args()
    m, g = cargar(a.marca), cargar(a.guion)
    c = m["colores"]
    os.makedirs(os.path.join(a.salida, "img"), exist_ok=True)
    if a.fuentes_css:
        fuente = '<link rel="stylesheet" href="%s">' % os.path.abspath(a.fuentes_css)
    else:
        fuente = '<link href="https://fonts.googleapis.com/css2?family=%s:wght@500;600;700;800&display=swap" rel="stylesheet">' % m["fuente"].replace(" ", "+")

    esc = g["escenas"]
    # duración automática: 1.6 s + 0.34 s por palabra (mín. 3 s, máx. 7 s)
    durs = []
    for e in esc:
        _, n = palabras(e.get("texto", ""))
        d = e.get("duracion") or min(7, max(3, 1.6 + .34 * n + (1.8 if e["tipo"] == "cta" else 0)))
        durs.append(d)

    escenas_html = []
    for i, e in enumerate(esc):
        t, n = palabras(e.get("texto", ""))
        segs = "".join('<i class="%s"%s></i>' % (("on" if j < i else ""), (' style="--dur:%.2fs"' % durs[i]) if j == i else "") for j in range(len(esc)))
        segs = segs.replace('<i class=""', '<i class="cur"', 1) if False else segs
        fondo = ""
        if e.get("fondo") and os.path.exists(e["fondo"]):
            nombre = "fondo-%d%s" % (i, os.path.splitext(e["fondo"])[1])
            shutil.copy(e["fondo"], os.path.join(a.salida, "img", nombre))
            fondo = '<div class="bg" style="background-image:url(img/%s)"></div>' % nombre
        tipo = e["tipo"]
        if tipo == "gancho":
            cuerpo = '<h1 class="g">%s</h1>' % t
        elif tipo == "punto":
            cuerpo = '<div class="num">%s</div><h2>%s</h2>' % (H.escape(str(e.get("numero", i))), t)
        elif tipo == "dato":
            cuerpo = '<div class="dato">%s</div><h2>%s</h2>' % (H.escape(e["dato"]), t)
        elif tipo == "cta":
            pal = H.escape(e.get("palabra", "").upper())
            letras = "".join('<i style="--d:%.2fs">%s</i>' % (1.6 + k * .42, ch) for k, ch in enumerate(pal))
            cuerpo = ('<h2>%s</h2><div class="pill">%s</div><div class="sub">y te lo mando por DM.</div>'
                      '<div class="inp">%s<span class="cur"></span></div>') % (t, pal, letras)
        else:
            raise SystemExit("Tipo de escena desconocido: %s (usa gancho, punto, dato o cta)" % tipo)
        escenas_html.append('<section class="slide t-%s" data-dur="%.2f">%s<div class="hd"><div class="l">%s</div><div class="prog">%s</div></div><div class="bd">%s</div></section>'
                            % (tipo, durs[i], fondo, H.escape(m["usuario"]), segs, cuerpo))

    css = """
:root{--fondo:%(fondo)s;--texto:%(texto)s;--acento:%(acento)s;--sobre:%(sobre)s}
*{box-sizing:border-box;margin:0;padding:0}
body{background:#222;font-family:'%(fuente)s',Arial,sans-serif}
.slide{position:relative;width:1080px;height:1920px;background:var(--fondo);overflow:hidden;color:var(--texto);margin-bottom:40px}
.slide:before{content:"";position:absolute;inset:-20%%;background:radial-gradient(800px 800px at 75%% 30%%,color-mix(in srgb,var(--acento) 22%%,transparent),transparent 70%%),radial-gradient(700px 700px at 10%% 90%%,color-mix(in srgb,var(--acento) 12%%,transparent),transparent 70%%);animation:drift 8s ease-in-out infinite alternate}
.bg{position:absolute;inset:0;background-size:cover;background-position:center;filter:brightness(.35)}
.hd{position:absolute;left:84px;right:84px;top:240px;z-index:3}
.hd .l{font-weight:700;font-size:32px;opacity:.8;margin-bottom:22px}
.prog{display:flex;gap:10px}.prog i{flex:1;height:8px;border-radius:6px;background:color-mix(in srgb,var(--texto) 22%%,transparent);position:relative;overflow:hidden}
.prog i.on{background:var(--acento)}
.prog i[style]:after{content:"";position:absolute;inset:0;background:var(--acento);transform-origin:left;animation:fill var(--dur) linear forwards}
.bd{position:absolute;left:84px;right:84px;top:420px;bottom:420px;z-index:3;display:flex;flex-direction:column;justify-content:center}
.w{display:inline-block;opacity:0;transform:translateY(40px);animation:up .55s cubic-bezier(.2,.7,.2,1) forwards;animation-delay:var(--d)}
.w.a{color:var(--acento)}
h1.g{font-weight:800;font-size:128px;line-height:1.04;letter-spacing:-4px}
h2{font-weight:800;font-size:84px;line-height:1.08;letter-spacing:-2.5px}
.num{width:170px;height:170px;border-radius:50%%;background:var(--acento);color:var(--sobre);font-weight:800;font-size:100px;display:flex;align-items:center;justify-content:center;margin-bottom:56px;animation:pop .6s ease-out both}
.dato{font-weight:800;font-size:260px;line-height:1;letter-spacing:-8px;color:var(--acento);margin-bottom:36px;animation:pop .6s ease-out both}
.pill{align-self:flex-start;background:var(--acento);color:var(--sobre);font-weight:800;font-size:150px;border-radius:36px;padding:8px 56px 16px;letter-spacing:-4px;margin:44px 0 28px;animation:pop .6s ease-out .8s both,pul 1.6s ease-in-out 1.5s infinite}
.sub{font-weight:700;font-size:50px;opacity:0;animation:fade .5s 1s forwards}
.inp{margin-top:50px;height:118px;border:3px solid color-mix(in srgb,var(--texto) 55%%,transparent);border-radius:64px;display:flex;align-items:center;padding:0 52px;font-weight:800;font-size:60px;color:var(--acento);letter-spacing:1px;opacity:0;animation:fade .4s 1.2s forwards}
.inp i{font-style:normal;display:inline-block;max-width:0;overflow:hidden;white-space:nowrap;animation:sh 0s forwards;animation-delay:var(--d)}
.cur{display:inline-block;width:28px;height:62px;background:var(--acento);margin-left:6px;border-radius:4px;animation:bl .9s steps(1) infinite}
@keyframes up{to{opacity:1;transform:none}}
@keyframes fade{to{opacity:1}}
@keyframes pop{0%%{transform:scale(.7);opacity:0}60%%{transform:scale(1.06);opacity:1}100%%{transform:scale(1);opacity:1}}
@keyframes pul{0%%,100%%{transform:scale(1)}50%%{transform:scale(1.045)}}
@keyframes fill{from{transform:scaleX(0)}to{transform:scaleX(1)}}
@keyframes drift{from{transform:translate(0,0)}to{transform:translate(-60px,40px)}}
@keyframes sh{to{max-width:1.2em}}
@keyframes bl{0%%,49%%{opacity:1}50%%,100%%{opacity:0}}
""" % dict(fondo=c["fondo"], texto=c["texto"], acento=c["acento"], sobre=c["texto_sobre_acento"], fuente=m["fuente"])
    pagina = '<!doctype html><html lang="es"><head><meta charset="utf-8"><title>Reel</title>%s<style>%s</style></head><body data-w="1080" data-h="1920">%s</body></html>' % (fuente, css, "\n".join(escenas_html))
    ruta = os.path.join(a.salida, "reel.html")
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(pagina)
    print("HTML:", ruta, "· duración total: %.1f s" % sum(durs))
    if not a.sin_video:
        subprocess.run(["node", os.path.join(AQUI, "render-video.cjs"), ruta, os.path.join(a.salida, "reel.mp4")], check=True)

if __name__ == "__main__":
    main()
