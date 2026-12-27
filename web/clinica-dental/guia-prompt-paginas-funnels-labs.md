# Guía Funnels Labs: la página web profesional con Claude

Con esta guía cualquier negocio pide a Claude una página como la que hicimos para la clínica dental: la misma estructura, las mismas animaciones y lista para subir a Funnels Labs. Sirve para cualquier industria.

---

## 1. Antes de escribir el prompt, ten esto a mano

- Nombre del negocio, ciudad, a quién le vende y qué le preocupa a ese cliente.
- 5 problemas u objetivos de tus clientes y, para cada uno, 2 o 3 servicios con duración y precio «desde».
- Tu equipo: nombre, cargo y una foto de cada persona.
- Fotos reales de tu espacio, tus servicios y tus clientes (o pídelas a Gemini con la sección 5).
- El link de tu agenda de Funnels Labs y tu WhatsApp con indicativo.
- Colores de marca (o deja la paleta lavanda de la clínica).

## 2. Skills que usamos

Si las tienes instaladas en Claude (Configuración → Capacidades → Skills), nómbralas en el prompt. Si no, el prompt ya trae sus reglas.

- **design-taste-frontend:** evita que se vea como plantilla genérica.
- **impeccable:** jerarquía, tipografía, espaciado y accesibilidad.
- **emil-design-eng:** detalles finos de animación.
- **motionsites-web-builder:** secciones con movimiento de sitio premiado.

---

## 3. El prompt final (copia, completa los corchetes y pega en Claude)

```
Actúa como diseñador web senior y experto en conversión. Usa las skills design-taste-frontend, impeccable, emil-design-eng y motionsites-web-builder si las tienes.

Crea la página web completa de [NOMBRE DEL NEGOCIO], [tipo de negocio] en [CIUDAD].
Cliente ideal: [quién te compra y qué le preocupa].
Objetivo: que la persona reserve en mi agenda o me escriba por WhatsApp.
Agenda: [LINK DE TU AGENDA DE FUNNELS LABS]. WhatsApp: [NÚMERO CON INDICATIVO, SIN +].

ESTILO
- Editorial y premium, fondo claro lavanda (#F4F1FC), morado profundo (#2E2380) y acento violeta (#5B4BE0). [O usa mis colores: ...]
- Títulos en Poppins 500; una o dos palabras clave de cada título en Instrument Serif cursiva y color acento. Texto en Inter.
- Bordes muy redondeados, tarjetas blancas con sombra suave, tarjetas de vidrio (blur) sobre las fotos, botones en píldora.
- Nada genérico: sin iconos de relleno, sin cifras inventadas sin marcar.

SECCIONES (en este orden)
1. Menú flotante tipo píldora de vidrio: logo, 7 enlaces a las secciones, botón de WhatsApp y botón «Reservar». Se esconde al bajar, vuelve al subir y subraya la sección activa.
2. Portada a pantalla completa: 3 fotos que se cambian solas cada 6 segundos con fundido y zoom lento, con barras de progreso que se pueden tocar. Velo de color de marca a la izquierda. Titular que entra palabra por palabra y una última línea en cursiva que rota entre 3 frases ([frase 1], [frase 2], [frase 3]) con subrayado que se dibuja. Dos botones. Abajo: tarjeta de vidrio con avatares, calificación de Google con estrellas que aparecen una por una y un sello de confianza; buscador central cuyo texto de ejemplo se escribe solo con los problemas de mis clientes y que, al buscar, lleva al servicio correcto; tarjeta de WhatsApp con ícono que late. Dos manchas de luz que se mueven y movimiento leve con el mouse.
3. «Primero entendemos qué te preocupa»: texto a un lado, foto al otro, y una fila con 3 diferenciales y 2 cifras que cuentan desde 0 cuando aparecen ([cifra 1], [cifra 2]).
4. «¿Qué te gustaría mejorar?»: a la izquierda, 5 tarjetas con foto en abanico (la del centro grande y las demás giradas detrás) que se deslizan con flechas, con el dedo o el mouse, avanzan solas cada 4,5 s y tienen puntos indicadores. A la derecha, un panel blanco que cambia con animación y muestra el objetivo, su descripción y sus servicios con duración, etiquetas y precio «desde», más el botón «Pedir valoración para [objetivo]». Objetivos y servicios: [lista].
5. Barra flotante abajo (aparece después de la portada): avatares, «Primera cita con un profesional de verdad», botón de WhatsApp y botón «Reservar».
6. Foto grande a todo el ancho y el equipo: tarjetas con foto, cargo, nombre, número de registro o credencial y «Agendar con…», que se arrastran de lado. Equipo: [nombres y cargos].
7. Galería del espacio en mosaico (4 fotos con nombre).
8. Tecnología o métodos: lista de garantías a la izquierda, al centro una foto circular con anillos que giran y dos etiquetas flotantes, a la derecha una lista que al tocar cada elemento cambia las cifras de las etiquetas. [equipos, herramientas o métodos].
9. Antes / Después: deslizador que se arrastra y se mueve solo una vez al aparecer, con pestañas por tipo de caso y los datos del caso. Aviso de que los resultados varían.
10. Selector interactivo propio de mi industria (en la clínica fue el tono de dientes): el cliente elige una opción y aparece una recomendación. [qué debe elegir el cliente].
11. Reseñas en sección oscura: tarjeta con la calificación de Google y dos filas de reseñas que se mueven en sentidos contrarios y se pausan al pasar el mouse. [pega reseñas reales].
12. Packs o combos: una tarjeta grande con descuento y dos pequeñas con precio tachado.
13. «Tu primera visita, paso a paso»: 5 círculos superpuestos que al pasar el mouse se agrandan, muestran una foto y cambian el texto de abajo.
14. Guías o artículos (3 tarjetas con foto), preguntas frecuentes desplegables con foto, y bloque final de reserva: beneficios, botón grande «Ver horarios disponibles» a mi agenda, WhatsApp y llamada, y tarjetas con dirección, horario, transporte y parqueadero.

ANIMACIONES GENERALES
- Los bloques aparecen al hacer scroll (suben y se desvanecen); las fotos se abren con una máscara y un zoom que se asienta; los grupos de tarjetas entran en cascada.
- Botones con micro movimiento al pasar el mouse. Todo debe respetar «reducir movimiento».

REGLAS TÉCNICAS (para Funnels Labs)
- Un solo archivo HTML con CSS y JavaScript dentro, sin librerías, solo Google Fonts. Máximo 90.000 caracteres.
- Todas las fotos en un bloque al inicio (window.FOTOS) con enlaces https; si una falta, se ve un fondo diseñado.
- El link de la agenda en window.AGENDA y el WhatsApp en window.WHATSAPP; todos los botones de reservar usan esos datos.
- Textos visibles escritos en el HTML (no generados con JavaScript) siempre que se pueda, para editarlos después en Funnels Labs.
- Responsive: revisa que se vea bien en un celular de 390 px.
- Español latino, tuteo, frases cortas que vendan. No inventes cifras, premios ni registros: deja [corchetes] donde falte un dato real.

Entrégame el archivo HTML completo, listo para copiar.
```

## 4. Cómo adaptar la página a cada industria

| Sección | Clínica dental | Inmobiliaria | Coach o consultor | Estética o spa |
|---|---|---|---|---|
| Objetivos (sección 4) | Dientes amarillos, torcidos… | Comprar, arrendar, invertir… | Más clientes, más tiempo, mejores precios… | Manchas, arrugas, relajación… |
| Tecnología (8) | Escáner 3D, rayos X | Tour 360°, avalúo, crédito | Método en 4 fases | Equipos certificados |
| Antes / Después (9) | Sonrisas | Remodelaciones | Resultados de clientes | Tratamientos |
| Selector (10) | Tono de dientes | Presupuesto y zona | Etapa del negocio | Tipo de piel |

## 5. Fotos con Gemini

Pega primero este estilo y luego pide cada foto:

```
Fotos para la página web de [negocio] en [ciudad]. Todas de la misma sesión: estilo editorial, luz natural cálida, paleta beige, crema, madera clara y verde salvia, poca profundidad de campo. Personas latinoamericanas reales. Sin texto, sin logos. Formato vertical 4:5 (la portada en horizontal 16:9).
```

Necesitas: 3 de portada, 1 del equipo explicando, 5 de los objetivos, 1 grande del espacio, 1 retrato por persona del equipo, 4 del espacio, 1 de tecnología, 1 para antes y después, 3 de los packs y 3 de las guías.

## 6. Cómo subirla a Funnels Labs

1. **Página web → Crear → Subir mi HTML**: pega el código y ponle nombre.
2. Cambia los textos haciendo clic sobre ellos en el constructor.
3. Para cambiar fotos, link de agenda o WhatsApp: **Editar el código de mi página** y cambia `window.FOTOS`, `window.AGENDA` y `window.WHATSAPP`.
4. **Ajustes → Guardar como plantilla**: así la reutilizas para el próximo cliente de la misma industria.
5. Abre la página en Chrome y prueba los botones de reservar.

## 7. La misma fórmula para cualquier contenido

Todo prompt de Funnels Labs tiene 5 partes: **rol**, **contexto** (negocio, cliente, oferta, objetivo), **estilo** (referencia, tono, lo que no quieres), **entregable exacto** (qué, cuántos, formato, largo) y **reglas** (no inventar cifras, corchetes donde falten datos, español latino).

- **Piezas de anuncios:** «Actúa como trafficker experto en Meta Ads. Mi negocio es [negocio], vendo [oferta] a [cliente] en [ciudad] y quiero que me escriban por WhatsApp. Dame 10 ganchos, 3 textos de menos de 125 caracteres, 3 titulares de 40 caracteres, 2 guiones de video de 15 segundos y 3 prompts para que Gemini cree las imágenes en formato 4:5 y 9:16.»
- **Asistente de WhatsApp:** «Escribe las instrucciones del asistente de [negocio]: tono, servicios con precios, horarios, cómo agendar con [link de agenda], qué preguntas hacer para calificar y cuándo pasar la conversación a una persona.»
- **Automatización:** «Escribe los mensajes de una automatización para [negocio]: confirmación al agendar, recordatorio el día anterior y seguimiento a quien pidió información y no agendó en 24 horas.»
