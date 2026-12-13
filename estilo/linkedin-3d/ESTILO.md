# Estilo "LinkedIn 3D" de Funnels Labs (guardado el 12-dic-2026)

Referencias originales del usuario: `ref/nexora.jpg` (3D lima/negro/blanco con tipografía condensada) y `ref/luizpaulo.jpg` (bloques lima + esculturas).
Las imágenes 3D recortadas de esas referencias (sin el texto de la marca original, ampliadas x4) están en `img/` y se regeneran con `python3 extraer.py`.

## Reglas
- Formato 1080×1350. PDF por carrusel (LinkedIn lo sube como documento) y PNG por slide.
- Titulares: **Barlow Condensed 800, MAYÚSCULAS**, interlineado .9, mezcla blanco/negro + **lima** (#B5FF2B sobre oscuro, #9BD40F sobre claro). Texto de apoyo: Inter 500.
- Fondos que se alternan: oscuro (#0b0d0c), claro (#f2f1ec) y lima (#B5FF2B, titular negro + acento blanco). El fondo de cada slide empata con el de su imagen.
- Arriba: logo + FUNNELS LABS a la izquierda y «Sistema de ventas llave en mano.» a la derecha. Abajo: número de slide y botón circular con flecha lima (no en el CTA). CTA: botón píldora lima con flecha.
- Una imagen 3D por slide (ajedrez, laptop, altavoz, puzzle, laptop+móvil, astronauta, arco neón, busto), pegada a una esquina y difuminada hacia el texto. Máximo 25 palabras por slide.
- Sin caras ni fotos del dueño en estos carruseles.

## Cómo crear un carrusel nuevo
1. Carpeta `carruseles/<slug>/` con `generar.py` (copiar uno de `linkedin-1…4`) y definir la lista de slides con `_motor_linkedin_3d.py` (tipos: hero, text, step, piece, chat, cta).
2. `python3 generar.py` → `carrusel.html`; `node ../../.claude/skills/carruseles-funnels-labs/scripts/render.cjs carrusel.html` → PNG; `node ../_pdf.cjs carrusel.html <slug>.pdf` → PDF.
3. Si se necesitan más imágenes 3D, agregar el recorte en `extraer.py`.

## Animación (video)
`build(..., motion='float'|'chat'|'push')` añade la clase `mo-<motion>` al `<body>`; el PNG/PDF no cambia. `node carruseles/_video.cjs carrusel.html salida.mp4 25` exporta un MP4 1080x1350.
- **float:** la imagen entra desde abajo y flota; el titular sube línea por línea.
- **chat:** burbujas que aparecen con «escribiendo…» (para carruseles con conversación).
- **push:** cortina de color, imagen que se revela y titular que entra por la izquierda.
Cada carrusel usa un movimiento distinto. Cada slide dura su `data-dur` (3,6 s; 4,2 s la de CTA; los chats, según sus burbujas).

## Imágenes: no repetir
Nunca repetir imágenes 3D entre posts. Revisa y actualiza `IMAGENES-USADAS.md` en cada carrusel. Si no hay imágenes libres, pide nuevas; no reutilices.
