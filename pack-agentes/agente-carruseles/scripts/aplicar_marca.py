#!/usr/bin/env python3
"""Aplica tu marca (marca.json) a la plantilla de carrusel y deja un HTML listo para editar el contenido.

Uso:  python3 aplicar_marca.py --marca marca.json --plantilla ../assets/plantilla.html --salida mi-carrusel/carrusel.html
      (opcional) --fuentes-css ruta.css  usa una fuente local en vez de Google Fonts
"""
import argparse, json, os, re

def lum(h):
    h = h.lstrip("#"); r, g, b = (int(h[i:i+2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= .03928 else ((c + .055) / 1.055) ** 2.4
    return .2126 * f(r) + .7152 * f(g) + .0722 * f(b)

def sobre(h):  # texto legible sobre un color
    return "#0A0A0A" if lum(h) > .35 else "#FFFFFF"

ap = argparse.ArgumentParser()
ap.add_argument("--marca", required=True); ap.add_argument("--plantilla", required=True)
ap.add_argument("--salida", required=True); ap.add_argument("--fuentes-css")
a = ap.parse_args()
m = json.load(open(a.marca, encoding="utf-8")); c = m["colores"]
s = open(a.plantilla, encoding="utf-8").read()
oscuro = lum(c["fondo"]) < .35
block = c["fondo"] if not oscuro else c["texto"]
tokens = {
    "--bg": c["fondo"], "--ink": c["texto"], "--accent": c["acento"],
    "--on-accent": c.get("texto_sobre_acento") or sobre(c["acento"]),
    "--accent2": c["acento2"], "--on-accent2": sobre(c["acento2"]),
    # bloque destacado: en fondo claro, bloque oscuro; en fondo oscuro, un bloque un poco más claro
    "--block": c["texto"] if not oscuro else "color-mix(in srgb, %s 90%%, %s)" % (c["fondo"], c["texto"]),
    "--on-block": c["fondo"] if not oscuro else c["texto"],
}
for k, v in tokens.items():
    s = re.sub(r"(%s:\s*)[^;]+;" % re.escape(k), lambda mo: mo.group(1) + v + ";", s, count=1)
fam = m["fuente"]
if a.fuentes_css:
    s = re.sub(r'<link href="https://fonts.googleapis.com/css2[^>]*>', '<link rel="stylesheet" href="%s">' % os.path.abspath(a.fuentes_css), s)
else:
    s = re.sub(r'family=Montserrat', "family=" + fam.replace(" ", "+"), s)
s = s.replace('"Montserrat"', '"%s"' % fam)
s = s.replace("TU MARCA", m["nombre"]).replace("@tumarca", m["usuario"])
os.makedirs(os.path.dirname(os.path.abspath(a.salida)), exist_ok=True)
open(a.salida, "w", encoding="utf-8").write(s)
print("listo:", a.salida)
