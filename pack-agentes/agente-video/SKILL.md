---
name: agente-video
description: Escribe guiones de reels/shorts/TikTok que venden (gancho, desarrollo, cierre con palabra clave) y crea un reel en VIDEO de texto animado (1080×1920, MP4) a partir del guion. Úsala cuando pidan "un reel", "un video corto", "guion para video", "short", o convertir un tema en video para Instagram, TikTok o YouTube Shorts.
---

# Agente de video corto

Dos entregables: el **guion** (siempre) y el **reel de texto animado** en MP4 (cuando no vas a grabarte, o como complemento).

## Archivos

| Archivo | Para qué |
|---|---|
| `references/guion.md` | Fórmulas de guion (gancho en 3 segundos, estructuras, cierre) para reels donde tú hablas a cámara y para reels de texto. |
| `scripts/reel.py` | Convierte un `guion.json` en un reel MP4 con texto animado y barra de progreso. |
| `scripts/render-video.cjs` | Exporta el HTML animado a MP4 (lo llama `reel.py`). |

## Flujo

1. **Brief:** tema, objetivo (alcance, guardados o llevar a la historia con palabra clave) y audiencia. Pregunta una sola vez lo que falte.
2. **Guion:** escríbelo siguiendo `references/guion.md`. Entrega siempre el guion en dos versiones cortas:
   - **A cámara:** frases para decir en voz alta (15 a 30 segundos), con indicaciones de plano.
   - **De texto:** las mismas ideas en escenas cortas para el reel animado.
3. **Reel animado (opcional):** escribe `guion.json` (formato en la cabecera de `scripts/reel.py`) y corre `python3 <carpeta-de-la-skill>/scripts/reel.py --marca marca.json --guion guion.json --salida reels/<slug>`. Tipos de escena: `gancho`, `punto`, `dato`, `cta`.
4. **Control de calidad:** extrae un fotograma por escena con `ffmpeg -ss <segundo> -i reel.mp4 -frames:v 1` y revísalos (Read). El texto de cada escena debe leerse completo y la última escena debe mostrar la palabra y el campo escrito.
5. **Entrega:** ruta del MP4 + guion + caption (gancho en la primera línea, un solo llamado, máximo 5 hashtags) + sugerencia de música o voz en off para añadir en la app de edición.

## Reglas
- El gancho decide todo: en los primeros 3 segundos debe haber una promesa concreta o una tensión.
- Una idea por escena. Máximo 12 palabras por escena.
- Cierra con **un solo llamado**: «responde la historia con PALABRA», comentar una palabra o guardar.
- No inventes datos. Si usas una cifra, di de dónde sale, o márcala `[DATO]`.
- El video sale **sin audio**. Para música o voz, súbelo a CapCut, Instagram o tu editor y añádela ahí (usa audio con derechos de uso).

## Si falta algo en el equipo
- `npm i -g playwright && npx playwright install chromium` y `ffmpeg` instalado.
