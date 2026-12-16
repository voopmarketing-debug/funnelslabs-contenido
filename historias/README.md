# Historias de Instagram · «Responde esta historia con PALABRA»

Formato: 3 historias por serie (gancho → valor → CTA), 1080×1920. En la tercera, un campo de texto
se escribe solo («KIT▌») y pide que respondan la historia con la palabra clave; la guía se envía por DM.

Cada carpeta trae `slide-0N.png` (estático) y `historia-0N.mp4` (animado, 4 a 7 s). Para regenerar:
`python3 generar.py && node render.cjs` (o `node render.cjs 01-kit` para una sola).

| Serie | Palabra | Qué se envía por DM |
|---|---|---|
| 01-kit | KIT | `guias/Kit-Agente-WhatsApp-FunnelsLabs.pdf` |
| 02-anuncios | ANUNCIOS | `guias/Guia-Espiar-Anuncios-FunnelsLabs.pdf` |
| 03-carrusel | CARRUSEL | `guias/Guia-Crear-Carruseles-con-IA-FunnelsLabs.pdf` |
| 04-skills | SKILLS | `guias/Guia-Instalar-find-skills-FunnelsLabs.pdf` |
| 05-instagram | INSTAGRAM | `guias/Guia-Conectar-Claude-a-Instagram-FunnelsLabs.pdf` |

## Mensaje de respuesta por DM (cambia la guía y el enlace)
Hola, [nombre]. Gracias por responder 🙌
Aquí tienes [nombre de la guía]: [enlace al PDF]
Cuéntame algo para orientarte mejor: ¿qué negocio tienes y qué quieres lograr con esto?

## Reglas
- Las respuestas a historias llegan como mensajes: hay que contestarlas a mano o con la herramienta de automatización que uses.
- La palabra va en mayúsculas y corta (una sola), para que sea fácil de escribir.
- Zona segura: el contenido queda entre ~250 px y ~1560 px, para no chocar con la barra de Instagram.
- Diseño: negro #0A0A0A, verde lima #B5FF2B, Montserrat. Sin imágenes 3D, por lo que no afecta el registro `IMAGENES-USADAS.md`.
