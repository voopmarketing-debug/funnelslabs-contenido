---
name: agente-historias
description: Crea historias de Instagram en VIDEO (1080×1920) del tipo "Responde esta historia con PALABRA y te lo mando por DM": muestra tu oferta gratis con la portada de tu PDF, 3 beneficios y un campo de texto que escribe la palabra solo. Úsala cuando pidan una historia, un lead magnet en historia, "historia con palabra clave", o llevar gente al DM.
---

# Agente de historias con palabra clave

Genera **un video de 8 segundos** por oferta. Todo el mensaje se ve desde el primer fotograma: distintivo «gratis», titular, portada del PDF, 3 beneficios y «Responde esta historia con PALABRA».

## Archivos

| Archivo | Para qué |
|---|---|
| `scripts/historia.py` | Crea el HTML y el MP4 a partir de `marca.json` y `oferta.json`. |
| `scripts/render-video.cjs` | Convierte el HTML animado en MP4 (lo llama `historia.py`). |

## Flujo

1. **Marca:** busca `marca.json` (formato de `marca.ejemplo.json` del pack). Si no existe, pide nombre, usuario, colores y fuente.
2. **Oferta (lo que regalas):** necesitas un **recurso real** que se pueda enviar por DM: un PDF, una plantilla, una lista o un video. Si el usuario aún no lo tiene, ayúdalo a crearlo primero. Sin recurso, no hay historia.
3. **Escribe `oferta.json`:**
   ```json
   {
     "palabra": "KIT",
     "badge": "Kit gratis · 5 págs.",
     "titular": "Calcula cuánto *pierdes* por no responder a tiempo",
     "beneficios": ["Tu calculadora de ventas perdidas", "Las 7 piezas de un agente que vende", "Qué medir tu primer mes"],
     "portada": "ruta/al/recurso.pdf"
   }
   ```
   - **Titular:** el beneficio que consigue la persona, no el nombre del archivo. Rodea con `*asteriscos*` la palabra clave que se pinta de acento.
   - **Palabra:** una sola, en mayúsculas, corta y fácil de escribir (KIT, GUIA, PLANTILLA). Evita palabras que ya uses para otra oferta.
   - **Beneficios:** 3, en forma de resultado («Tu calculadora…», «Cómo…»). Deben salir del contenido real del recurso. No inventes.
   - **Badge:** «Gratis» + tamaño real (páginas) del recurso.
   - **Portada:** un PDF (usa su página 1; necesita `pdftoppm`) o una imagen PNG/JPG.
4. **Genera:** `python3 <carpeta-de-la-skill>/scripts/historia.py --marca marca.json --oferta oferta.json --salida historias/<slug>`. Crea `historia.html` y `historia.mp4`.
5. **Control de calidad:** extrae dos fotogramas con `ffmpeg -ss 0.3` y `-ss 6` y ábrelos (Read). Comprueba que el titular, los 3 beneficios y la palabra se lean, y que el campo escriba la palabra completa al final.
6. **Entrega:** la ruta del MP4 + el **mensaje de respuesta por DM** (abajo) con el enlace del recurso.

## Mensaje de respuesta por DM
```
Hola, [nombre]. Gracias por responder 🙌
Aquí tienes [nombre del recurso]: [enlace]
Cuéntame algo para orientarte mejor: ¿qué negocio tienes y qué quieres lograr con esto?
```

## Cómo publicarla
- Sube el MP4 como historia. La zona segura ya está respetada (nada tapado por la barra de Instagram).
- Las respuestas a historias llegan como mensajes. Hay que contestarlas a mano o con una herramienta de automatización. No prometas «automático» si no lo tienes configurado.
- Combínala con un reel (ver `agente-video`) que termine diciendo «responde la historia que acabo de subir con PALABRA».

## Reglas
- Nada de promesas de resultados garantizados en el titular.
- El número de páginas y los beneficios del distintivo salen del recurso real.
- Si cambias el PDF, vuelve a generar el video.
