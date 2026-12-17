# Historias de Instagram · «Responde esta historia con PALABRA»

Formato: **un solo video por oferta** (1080×1920, 8 s, sin audio). Todo se ve desde el primer fotograma:
oferta gratis + portada real del PDF + 3 cosas que incluye + «Responde esta historia con PALABRA y te lo mando por DM».
Con el movimiento: la portada flota y brilla, los checks laten y el campo de texto escribe la palabra solo.

Entrega: `<serie>/historia.mp4`. Fuente: `generar.py` (crea `historia.html`) y `render.cjs`.
Regenerar: `python3 generar.py && node render.cjs` (o `node render.cjs 01-kit`). Requiere Playwright global y ffmpeg.
Las portadas salen de la página 1 de cada PDF de `guias/` (`pdftoppm`), guardadas en `img/cov-*.png`.

| Serie | Palabra | Qué se envía por DM |
|---|---|---|
| 01-kit | KIT | `guias/Kit-Agente-WhatsApp-FunnelsLabs.pdf` (5 págs.) |
| 02-anuncios | ANUNCIOS | `guias/Guia-Espiar-Anuncios-FunnelsLabs.pdf` (7) |
| 03-carrusel | CARRUSEL | `guias/Guia-Crear-Carruseles-con-IA-FunnelsLabs.pdf` (9) |
| 04-skills | SKILLS | `guias/Guia-Instalar-find-skills-FunnelsLabs.pdf` (7) |
| 05-instagram | INSTAGRAM | `guias/Guia-Conectar-Claude-a-Instagram-FunnelsLabs.pdf` (7) |
| 06-agentes | AGENTES | **Pack de 4 agentes con Claude:** `guias/Pack-Agentes-Claude-FunnelsLabs.zip` + `guias/Guia-Pack-Agentes-Claude-FunnelsLabs.pdf` (7 págs.). Es la oferta principal. |

## Mensaje de respuesta por DM (cambia la guía y el enlace)
Hola, [nombre]. Gracias por responder 🙌
Aquí tienes [nombre de la guía]: [enlace al PDF]
Cuéntame algo para orientarte mejor: ¿qué negocio tienes y qué quieres lograr con esto?

## Reglas
- Las respuestas a historias llegan como mensajes: hay que contestarlas a mano o con la herramienta de automatización.
- Una sola palabra en mayúsculas, corta y fácil de escribir.
- Zona segura: el contenido queda entre ~260 px y ~1620 px, para no chocar con la barra de Instagram.
- Diseño: negro #0A0A0A, verde lima #B5FF2B, Montserrat. Sin imágenes 3D (no afecta `IMAGENES-USADAS.md`).
- El número de páginas del distintivo sale de `pdfinfo` de cada guía: si cambias el PDF, actualiza `generar.py`.

## Oferta principal: Pack de 4 agentes
La serie `06-agentes` regala el pack de skills de `pack-agentes/` (carruseles, historias, video y demos web). Se generó con la skill `agente-historias` del propio pack (`pack-agentes/agente-historias/scripts/historia.py`).
