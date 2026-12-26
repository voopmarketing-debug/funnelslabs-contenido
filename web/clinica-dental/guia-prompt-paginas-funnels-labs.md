# Guía Funnels Labs: cómo pedirle a Claude una página web profesional

Sirve para la página de cualquier negocio (clínica, odontólogo, inmobiliaria, coach, tienda) y como base para cualquier contenido que hagamos.

---

## 1. Antes de escribir el prompt, ten esto a mano

- Nombre del negocio, ciudad y a quién le vende.
- Servicios con precio "desde" y duración.
- Horario, dirección, WhatsApp y link de agenda de Funnels Labs.
- Colores y logo (o di "propón tú").
- Una referencia visual: captura o link de una página que te guste. Claude toma el estilo, no la copia.
- Fotos reales del negocio, si las tienes, con su enlace https.

## 2. Skills que usamos (opcional, mejora mucho el resultado)

Si las tienes instaladas en Claude (Configuración → Capacidades → Skills), nómbralas en el prompt:

- **design-taste-frontend:** evita que la página se vea como una plantilla genérica.
- **impeccable:** jerarquía visual, tipografía, espaciado y accesibilidad.
- **emil-design-eng:** detalles finos de animación y botones.
- **motionsites-web-builder:** secciones con movimiento y estilo de sitio premiado.

Si no las tienes, el prompt de abajo ya incluye sus reglas principales.

---

## 3. El prompt maestro (copia, completa los corchetes y pega en Claude)

```
Actúa como diseñador web senior y experto en conversión. Usa las skills design-taste-frontend, impeccable, emil-design-eng y motionsites-web-builder si las tienes disponibles.

Crea la página web completa de [NOMBRE DEL NEGOCIO], [tipo de negocio] en [CIUDAD].
Mi cliente ideal: [quién te compra y qué le preocupa].
Objetivo de la página: que la persona agende una cita o escriba por WhatsApp.

ESTILO
- Referencia visual: [adjunta capturas o el video de la página que te gusta]. Replica su estructura, orden de secciones y estilo (tipografía fina y elegante, bloques oscuros y claros alternados, mucho aire), pero con textos y fotos propios: no copies su código, imágenes ni textos.
- Los textos deben vender y sonar a un negocio real: beneficios concretos, quitar el miedo o la duda principal, precios y llamados a agendar en cada sección.
- Colores: [tus colores o "propón una paleta elegante y tranquila"].
- Tipografía: un título fino tipo Jost 200 y texto en Inter, desde Google Fonts.
- Nada de diseño genérico: sin degradados morados, sin iconos de relleno, sin tarjetas iguales en fila sin intención.

SECCIONES (en este orden, igual que la referencia)
1. Barra superior con una oferta con fecha límite y botón "Agendar".
2. Menú fijo con botón "Agendar cita".
3. Portada a sangre: foto grande a un lado y el texto sobre un velo claro al otro, frase corta en dos líneas, dos botones, estrellas de Google, sello giratorio con el año de fundación y la etiqueta "Abierto hoy hasta…".
4. "Lo que podemos hacer por ti": columna clara con el título y tres fotos altas numeradas 01, 02, 03.
5. Tratamientos: fila de 5 fotos que funcionan como pestañas; al elegir una se ve el detalle con número grande, título vertical, precio, qué revisamos, qué incluye, qué pasa después, "ideal si" y botón de reservar. Servicios: [lista con precios y duración].
6. Tecnología: tres fotos; la tercera con texto encima y tres cifras.
7. Tu visita minuto a minuto, con una cifra destacada y botón.
8. Producto para casa: foto a un lado y al otro el producto con 3 ingredientes y 3 variantes que se eligen, precio y botón.
9. Calculadora tipo membresía con barra: [ej. visitas al año → precio sin plan vs. con plan y ahorro].
10. Reseñas en tarjetas tipo papel con la calificación promedio. [Pega reseñas reales].
11. Bono regalo con vista previa en vivo de la tarjeta mientras escriben.
12. Cómo llegar: foto, dirección con "copiar dirección", horario, WhatsApp y preguntas frecuentes desplegables.
13. Bloque final de agenda: beneficios cortos y un botón grande «Ver horarios disponibles» que abre [link de tu agenda de Funnels Labs]. Pie de página y botón flotante de WhatsApp a [número con indicativo, sin +].

REGLAS TÉCNICAS (para subirla a Funnels Labs)
- Un solo archivo HTML con el CSS y el JavaScript dentro. Sin frameworks ni librerías externas, salvo Google Fonts.
- Máximo 90.000 caracteres.
- Las fotos van en un bloque de configuración al inicio (window.FOTOS) con espacios vacíos; si una foto falta, se ve un fondo diseñado en su lugar. Fotos solo con enlaces https.
- Todos los botones de agendar llevan al link de la agenda de Funnels Labs (guárdalo en window.AGENDA al inicio). Si agregas un formulario, sin action: Funnels Labs guarda los datos en el CRM; debe tener teléfono o correo.
- Todos los textos visibles escritos en el HTML (no generados con JavaScript), para poder editarlos después en el constructor.
- 100 % responsive: revisa que se vea bien en celular de 390 px.
- Animaciones suaves al aparecer y al pasar el mouse, que respeten "reducir movimiento".
- Textos en español, tuteando, cortos y claros. No inventes cifras ni premios: deja [corchetes] donde falte un dato real.

Entrégame el archivo HTML completo, listo para copiar.
```

## 4. Cómo subirla a Funnels Labs

1. En Funnels Labs: **Página web → Crear → Subir mi HTML**.
2. Pega el código (o sube el archivo .html) y ponle nombre.
3. Cambia los textos haciendo clic sobre ellos en el constructor.
4. Para las fotos, toca **Editar el código de mi página** y pega cada enlace en el bloque `window.FOTOS`. Cambia también el número en `window.WHATSAPP`.
5. Cambia el link en `window.AGENDA` por el de tu agenda y prueba que cada botón de agendar la abra.

## 5. Para pedir cambios después

Habla con Claude como con un diseñador. Ejemplos:

- "Haz la portada más grande y cambia la frase por [nueva frase]."
- "Agrega una sección de antes y después con 3 casos."
- "Cambia los colores a [colores] sin tocar nada más."
- "Revísala en celular y arregla lo que se vea apretado."

---

## 6. La misma fórmula para cualquier contenido

Todo prompt que usemos en Funnels Labs tiene estas 5 partes:

1. **Rol:** "Actúa como [diseñador / copywriter / trafficker] experto en [tema]."
2. **Contexto:** negocio, ciudad, cliente ideal, oferta y objetivo (agendar, escribir, comprar).
3. **Estilo:** referencia, tono (cercano, tuteo, corto) y lo que NO quieres.
4. **Entregable exacto:** qué piezas, cuántas, en qué formato y de qué largo.
5. **Reglas:** no inventar cifras, dejar [corchetes] donde falten datos, español latino.

Ejemplos rápidos:

- **Carrusel:** "Actúa como estratega de contenido. Para [negocio] en [ciudad], crea un carrusel de 6 slides con estructura historia → problema → error → solución → cambio → CTA, máximo 25 palabras por slide, y el copy del post con CTA 'Comenta [PALABRA]'."
- **Anuncios:** "Actúa como trafficker experto en Meta y Google. Mi negocio es [negocio], vendo [oferta] a [cliente] en [ciudad]. Quiero que me escriban por WhatsApp. Dame 10 ganchos, 3 textos de menos de 125 caracteres, 2 guiones de video de 15 segundos y 10 palabras clave para Google."
- **Asistente de WhatsApp:** "Escribe las instrucciones del asistente de [negocio]: tono, servicios con precios, horarios, cómo agendar, qué preguntas hacer para calificar y cuándo pasar la conversación a una persona."
