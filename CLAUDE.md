Repo de contenido de Funnels Labs (no es la app). Para carruseles usa el agente
`carruseles-funnels-labs` y su skill. Cada carrusel va en `carruseles/<slug>/`
con `carrusel.html`, los PNG, `caption.md` e `img/`.
Antes de crear contenido, lee `POSICIONAMIENTO.md` (Funnels Labs = sistema de ventas llave en mano; el tono de la plataforma sale de la landing de funnelslabs.app).
Para carruseles de LinkedIn usa el estilo guardado en `estilo/linkedin-3d/ESTILO.md` (motor: `carruseles/_motor_linkedin_3d.py`).

Carruseles LinkedIn 3D: nunca repetir imágenes entre posts; mira y actualiza `estilo/linkedin-3d/IMAGENES-USADAS.md`.

Biblioteca interna de iconos 3D: `estilo/linkedin-3d/BIBLIOTECA.md` (vista previa `biblioteca.png`). Úsala siempre que crees contenido nuevo y respeta `IMAGENES-USADAS.md`.

Historias de Instagram (formato «Responde esta historia con PALABRA»): `historias/README.md` (motor: `historias/generar.py`, render: `historias/render.cjs`).

Pack de 4 agentes (lead magnet principal): `pack-agentes/` (LEEME.md). Se entrega como `guias/Pack-Agentes-Claude-FunnelsLabs.zip` y su guía PDF. Si cambias algo en `pack-agentes/`, vuelve a generar el zip y el PDF.
