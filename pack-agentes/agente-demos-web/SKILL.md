---
name: agente-demos-web
description: Crea una página web DEMO de una sola página para el negocio de un prospecto (clínica, restaurante, tienda, servicios…), con capturas de escritorio y móvil, y escribe el mensaje para presentársela y vender. Úsala cuando pidan "una demo de página web", "una landing para este negocio", "algo para mostrarle a un cliente" o "página para prospectar".
---

# Agente de demos web

Una demo bien hecha vende sola: el cliente ve **su** negocio con una página profesional antes de pagar. Esta skill la crea en minutos, con capturas y el mensaje para enviarla.

## Archivos

| Archivo | Para qué |
|---|---|
| `assets/demo.ejemplo.json` | Ejemplo de datos del negocio (clínica). Cópialo y cámbialo. |
| `scripts/demo.py` | Genera `index.html` (responsive, con botón de WhatsApp) y las capturas. |
| `scripts/captura.cjs` | Saca `captura-escritorio.png` y `captura-movil.png` (lo llama `demo.py`). |
| `references/venta.md` | Cómo presentar la demo: mensaje, qué decir y cómo cerrar. |

## Flujo

1. **Datos del negocio:** nombre, nicho, ciudad, qué ofrece (3 a 6 servicios), horario, dirección, número de WhatsApp (solo dígitos con indicativo) y colores. Si el negocio tiene sitio o redes, tómalos de ahí. Pregunta lo que falte en un solo mensaje.
2. **Copy:** escribe un titular con el beneficio principal, un subtítulo de una frase, 3 diferenciales y 3 pasos. Frases cortas, sin promesas médicas, legales ni de resultados garantizados.
3. **`demo.json`:** parte de `assets/demo.ejemplo.json`. Los **testimonios** solo van si son reales y el negocio los autorizó; si no, **omite la clave `testimonios`** (la sección no aparece). Nunca inventes reseñas ni cifras.
4. **Genera:** `python3 <carpeta-de-la-skill>/scripts/demo.py --datos demo.json --salida demos/<slug>`. Crea `index.html` + las dos capturas.
5. **Control de calidad:** abre las capturas (Read). Revisa que el titular se lea, que los colores contrasten, que el móvil no se rompa y que los datos de contacto sean correctos.
6. **Ajusta el diseño** editando `index.html` si el usuario lo pide (colores, textos, orden de secciones).
7. **Entrega:** la carpeta de la demo + el mensaje de presentación de `references/venta.md` adaptado al negocio.

## Reglas
- La franja superior «DEMO de diseño… no es el sitio oficial» siempre queda visible. Es una demo, no un sitio publicado.
- No uses el logo ni las fotos de un negocio sin permiso. La demo usa solo texto y color.
- Cuando el cliente acepte, la página real se publica con **su** dominio y **sus** datos verificados; esta demo es el boceto.

## Si falta algo en el equipo
- `npm i -g playwright && npx playwright install chromium`
