---
name: agente-carruseles
description: Crea carruseles de Instagram o LinkedIn (1080×1350) con TU marca: escribe el copy slide por slide, aplica tus colores y tu tipografía, exporta un PNG por slide y entrega el caption con primer comentario. Úsala cuando pidan "un carrusel", "slides para Instagram o LinkedIn", "convierte este tema en carrusel" o "haz un post deslizable".
---

# Agente de carruseles

Produce carruseles listos para publicar: **copy + PNG por slide + caption**. Funciona con cualquier marca: lee `marca.json`.

## Archivos de esta skill

| Archivo | Para qué |
|---|---|
| `assets/plantilla.html` | 6 tipos de slide: portada, texto, lista, dato, cita y CTA. Se adapta a tu marca con tokens de color. |
| `scripts/aplicar_marca.py` | Copia la plantilla aplicando tu `marca.json` (colores, fuente, nombre y usuario). |
| `scripts/render.cjs` | Exporta cada `.slide` del HTML a PNG 1080×1350. |
| `references/copy.md` | Estructuras de carrusel, fórmulas de gancho y de llamado a la acción (CTA), y cómo escribir el caption. |

## Antes de empezar (una sola vez)

1. Busca `marca.json` en la carpeta de trabajo. Si no existe, pide al usuario estos datos (todo en un solo mensaje) y créalo con el formato de `marca.ejemplo.json` del pack: nombre de la marca, usuario (@), color de fondo, color de texto, color de acento, color de acento secundario y fuente (Google Fonts). Si dan un color de acento claro, el texto sobre él debe ser oscuro, y viceversa.
2. Pregunta también, una sola vez: ¿a quién le hablas y qué quieres que hagan al final (guardar, comentar una palabra, escribirte)?

## Flujo

1. **Brief:** tema, objetivo, audiencia y CTA. Si falta algo, asume lo más razonable y dilo en una línea.
2. **Estructura y copy:** elige una estructura de `references/copy.md` (6 a 10 slides; **máximo 6 si es storytelling**). Portada con 10 palabras o menos y el resto con 30 o menos. Marca con `<mark>` 1 a 3 palabras clave por slide.
3. **HTML:** corre `python3 <carpeta-de-la-skill>/scripts/aplicar_marca.py --marca marca.json --plantilla <carpeta-de-la-skill>/assets/plantilla.html --salida carruseles/<slug>/carrusel.html`. Luego edita ese archivo: borra los slides de ejemplo que no uses, duplica los que necesites y reemplaza el texto. **No toques los tokens de `:root`.** Actualiza el contador (`01 / 06`) de cada slide.
4. **Render:** `node <carpeta-de-la-skill>/scripts/render.cjs carruseles/<slug>/carrusel.html` crea `slide-01.png`, `slide-02.png`…
5. **Control de calidad:** abre (Read) la portada, un slide intermedio y el CTA. Comprueba que nada se corte, que el texto no desborde y que el contraste se lea. Corrige y vuelve a renderizar.
6. **Entrega:** las rutas de los PNG + `caption.md` (gancho en la primera línea, 2 a 4 líneas de valor, CTA, máximo 5 hashtags) + un **primer comentario** en forma de pregunta.

## Reglas

- Una idea por slide. Frases cortas. Sin relleno.
- No inventes cifras ni resultados. Si necesitas un dato y no lo tienes, deja `[DATO]` y avísalo.
- Los personajes o casos que inventes para una historia deben presentarse como ejemplo en el caption.
- No uses imágenes con derechos de terceros ni logos ajenos.

## Si falta algo en el equipo

- Playwright: `npm i -g playwright && npx playwright install chromium`
- Python 3 para `aplicar_marca.py`. Sin Python, copia la plantilla y cambia a mano los colores del bloque `:root`.
