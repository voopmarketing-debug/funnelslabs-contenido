# Pack de 4 agentes con Claude para vender más

Cuatro skills (agentes) para Claude Code que crean contenido y demos con **tu marca**:

| Skill | Qué crea |
|---|---|
| `agente-carruseles` | Carruseles de Instagram y LinkedIn (PNG 1080×1350) con copy, caption y primer comentario. |
| `agente-historias` | Historias en video «Responde esta historia con PALABRA» que entregan tu recurso gratis por DM. |
| `agente-video` | Guiones de reels y un reel de texto animado en MP4. |
| `agente-demos-web` | Una página web demo para el negocio de un prospecto, con capturas y el mensaje para venderla. |

## Qué necesitas
- **Claude Code** (terminal o app de escritorio) con acceso a una carpeta de trabajo.
- **Node.js** y **Playwright**: `npm i -g playwright && npx playwright install chromium`
- **Python 3** y **ffmpeg** (para los videos).
- **poppler** (`pdftoppm`) si usarás un PDF como portada de la historia. En Mac: `brew install poppler`.

## Instalación (2 minutos)
1. Descomprime el pack.
2. Copia las 4 carpetas `agente-*` a la carpeta de skills de Claude Code:
   - Para todos tus proyectos: `~/.claude/skills/`
   - Solo para un proyecto: `.claude/skills/` dentro de esa carpeta.
3. Copia `marca.ejemplo.json` a tu carpeta de trabajo como `marca.json` y pon **tus** datos (nombre, usuario, colores, fuente).
4. Abre Claude Code en esa carpeta. Las skills se activan solas cuando pides algo parecido.

## Cómo usarlas (ejemplos de lo que le dices a Claude)
- «Hazme un carrusel de 6 slides sobre por qué los clientes no vuelven.»
- «Crea una historia con la palabra GUIA para regalar mi PDF `guia.pdf`.»
- «Escríbeme el guion de un reel y hazlo en video sobre 3 errores al responder WhatsApp.»
- «Hazme una demo de página web para una clínica dental en Medellín.»

## Tu marca (`marca.json`)
```json
{
  "nombre": "Tu Marca",
  "usuario": "@tumarca",
  "fuente": "Montserrat",
  "colores": {
    "fondo": "#0A0A0A",
    "texto": "#FFFFFF",
    "acento": "#B5FF2B",
    "texto_sobre_acento": "#0A0A0A",
    "acento2": "#C9A9FF"
  },
  "logo": ""
}
```
`texto_sobre_acento` es el color del texto que va encima del acento: oscuro si el acento es claro, y claro si el acento es oscuro. `logo` es opcional (ruta a un PNG).

## Límites que conviene conocer
- Los videos salen **sin audio**. Añade música o voz en tu app de edición (con audio que puedas usar).
- Las respuestas a historias y comentarios llegan como mensajes: se contestan a mano o con tu herramienta de automatización.
- Las demos web son **bocetos para vender**, no sitios publicados. No inventes testimonios ni cifras en ellas.
- La fuente se descarga de Google Fonts, así que hace falta conexión a internet al generar.

Hecho por Funnels Labs · @funnelslabs
