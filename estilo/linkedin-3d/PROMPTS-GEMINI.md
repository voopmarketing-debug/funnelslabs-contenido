# Prompts para Gemini — hojas de objetos 3D (varios por imagen)

Cómo usarlos: pega UN prompt por conversación, pide la imagen en 4:5 o la más grande posible, y descarga el original sin recortar ni capturar pantalla. Pídele a Gemini "regenera" si salen letras, logos o objetos pegados. Pásame el archivo y yo recorto cada objeto y lo registro en `IMAGENES-USADAS.md`.

Bloque de estilo (ya incluido en cada prompt): render 3D premium, plástico y metal negro mate, acentos en verde lima neón #B5FF2B, luz de estudio suave, sombra corta, fondo gris claro liso #EDEDE8.

---

## Hoja A — Ventas y conversión

```
Create one single image: a clean product-sheet of 8 separate 3D objects arranged in a 4x2 grid on a plain light gray background (#EDEDE8), each object fully visible, centered in its own cell, with generous empty space between objects, no overlap, no text, no letters, no logos, no numbers on any object.

Objects: 1) a funnel (sales funnel) in glossy black with neon lime glow inside; 2) a rocket launching, matte black body with lime flame; 3) a trophy cup, black with lime base; 4) a bullseye target with an arrow in the center, black and lime; 5) a stack of coins with an upward arrow, black and lime; 6) a shopping cart, matte black with lime handle; 7) a gift box with a lime ribbon; 8) a handshake of two abstract 3D hands, black and lime.

Style: premium 3D render, black matte plastic and brushed metal with neon lime green (#B5FF2B) accents, soft studio lighting from the upper left, short soft shadow under each object, high detail, sharp edges, consistent style and scale across all eight objects, modern tech-brand look.
```

## Hoja B — Chat, agenda y atención

```
Create one single image: a clean product-sheet of 8 separate 3D objects arranged in a 4x2 grid on a plain light gray background (#EDEDE8), each object fully visible and centered in its own cell, with generous empty space between objects, no overlap, no text, no letters, no logos, no numbers on any object.

Objects: 1) a chat bubble with three typing dots, glossy black with lime dots; 2) a smartphone showing an abstract lime chat interface with no readable text; 3) a calendar page with a lime check mark (no numbers); 4) a clock, black with lime hands; 5) a robot assistant head, friendly, matte black with lime eyes; 6) a headset with microphone, black and lime; 7) a bell notification icon, black with a lime dot; 8) a paper airplane (message sent), black and lime.

Style: premium 3D render, black matte plastic and brushed metal with neon lime green (#B5FF2B) accents, soft studio lighting from the upper left, short soft shadow under each object, high detail, sharp edges, consistent style and scale across all eight objects, modern tech-brand look.
```

## Hoja C — Datos, sistema y confianza

```
Match the exact style, materials and colors of the 3 attached reference images (matte black 3D objects with neon lime green accents, soft studio lighting).

Create ONE single image: a clean product-sheet of 8 separate 3D objects arranged in a 4x2 grid on a plain flat light gray background (#EDEDE8). Each object is fully visible, centered in its own cell, with generous empty space between objects, no overlap. Aspect ratio 16:9, as large and sharp as possible.

The 8 objects: 1) a 3D bar chart with rising bars, black with the tallest bar in lime and no numbers or labels; 2) a gear cog with a smaller lime cog meshed to it; 3) a key (turnkey), black with a lime head; 4) a shield with a check mark, black and lime; 5) a magnifying glass, black frame with a lime glow in the lens; 6) a stack of three rounded layers (platform layers), black with the middle layer in lime; 7) a lightbulb, dark glass with a lime filament; 8) a database cylinder (server stack), black with lime rings.

Style: premium realistic 3D render, black matte plastic and brushed metal with neon lime green (#B5FF2B) accents, soft studio lighting from the upper left, short soft shadow under each object, high detail, sharp edges, same style and scale across all eight objects.

Use ONLY black, charcoal gray, white highlights and neon lime #B5FF2B. No orange, red, blue, gold or any other color. Realistic matte 3D render, NOT cartoon, NOT clip-art, NOT glossy toy. No title, no caption, no text, no letters, no numbers, no logos of any kind. No gradient, no grid, no sparkles, no confetti, no arrows or trend lines, no people icons, no decorative elements around the objects.
```

---

Nota: en `IMAGENES-USADAS.md` ya está retirado el puzzle y el ajedrez; si Gemini repite un objeto parecido (puzzle, megáfono, ajedrez), lo descarto para no repetir.

---

## Corrección tras la primera prueba (Hoja A)
Gemini devolvió un estilo caricatura a todo color, con degradado azul y un título. No sirve: recolorearlo queda manchado. Para la próxima:
1. Adjunta como referencia de estilo 2 o 3 de nuestras imágenes (`img/altavoz.png`, `img/puzzle.png`, `img/ajedrez.png`) y escribe: "Match the exact style, materials and colors of the attached reference images."
2. Añade al final de cada prompt: `Use ONLY black, charcoal gray, white highlights and neon lime #B5FF2B. No orange, red, blue, gold or any other color. Realistic matte 3D render, NOT cartoon, NOT clip-art, NOT glossy toy. No title, no caption, no text of any kind. Plain flat light gray background #EDEDE8, no gradient, no grid, no sparkles, no confetti, no arrows or trend lines, no people icons, no decorative elements around the objects.`
