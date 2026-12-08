---
name: Habitar Propiedad Raíz
description: Portal inmobiliario claro: fotos grandes con el precio encima, titulares enormes en negro, un azul marino y el plano en bloque negro como único bloque de color
colors:
  blanco: "#FFFFFF"
  gris-calido: "#F2F3F1"
  tinta: "#0E0F12"
  tinta-2: "#4E545E"
  linea: "rgba(14, 15, 18, 0.14)"
  azul marino: "#1D3F8C"
  azul marino-2: "#173478"
  cianotipo: "#1D3F8C"   # solo las teselas del plano
  plano: "#0E0F12"         # el bloque del plano es negro desde v2.3
  cianotipo-profundo: "#173478"
  tinta-plano: "#10265E"
  tinta-sobre-azul: "#F4F7FF"
  nota-sobre-azul: "#C3CEEE"
  negro: "#0E0F12"
typography:
  display:
    fontFamily: "Bricolage Grotesque, Segoe UI, Roboto, system-ui, sans-serif"
    fontSize: "clamp(3.4rem, 9.2vw, 9.5rem)"
    fontWeight: 800
    lineHeight: 0.88
    letterSpacing: "-0.05em"
  headline:
    fontFamily: "Bricolage Grotesque, Segoe UI, Roboto, system-ui, sans-serif"
    fontSize: "clamp(2.75rem, 6.4vw, 6.5rem)"
    fontWeight: 800
    lineHeight: 0.95
    letterSpacing: "-0.04em"
  title:
    fontFamily: "Bricolage Grotesque, Segoe UI, Roboto, system-ui, sans-serif"
    fontSize: "1.125rem"
    fontWeight: 700
    lineHeight: 1.2
    letterSpacing: "-0.02em"
  lead:
    fontFamily: "Bricolage Grotesque, Segoe UI, Roboto, system-ui, sans-serif"
    fontSize: "clamp(1.125rem, 1.5vw, 1.375rem)"
    fontWeight: 400
    lineHeight: 1.4
  body:
    fontFamily: "Bricolage Grotesque, Segoe UI, Roboto, system-ui, sans-serif"
    fontSize: "1.0625rem"
    fontWeight: 400
    lineHeight: 1.5
  cifra:
    fontFamily: "Bricolage Grotesque, Segoe UI, Roboto, system-ui, sans-serif"
    fontSize: "clamp(3.5rem, 8vw, 8rem)"
    fontWeight: 800
    lineHeight: 0.9
    letterSpacing: "-0.05em"
    fontVariation: "tabular-nums"
rounded:
  none: "0px"
  pill: "999px"
spacing:
  margin: "clamp(1rem, 2.4vw, 2.5rem)"
  gutter: "clamp(0.75rem, 1.4vw, 1.5rem)"
  section: "clamp(6rem, 11vw, 12rem)"
  section-phone: "clamp(4.5rem, 16vw, 7rem)"
components:
  button-primary:
    backgroundColor: "{colors.azul marino}"
    textColor: "{colors.blanco}"
    rounded: "{rounded.pill}"
    padding: "0 1.35rem"
    height: "52px"
  button-primary-hover:
    backgroundColor: "{colors.azul marino-2}"
    textColor: "{colors.blanco}"
  button-dark:
    backgroundColor: "{colors.tinta}"
    textColor: "{colors.blanco}"
    rounded: "{rounded.pill}"
    padding: "0 1.35rem"
    height: "52px"
  filter-chip:
    backgroundColor: "{colors.gris-calido}"
    textColor: "{colors.tinta}"
    rounded: "{rounded.pill}"
    padding: "0 1.1rem"
    height: "44px"
  filter-chip-pressed:
    backgroundColor: "{colors.tinta}"
    textColor: "{colors.blanco}"
  price-tag:
    backgroundColor: "{colors.blanco}"
    textColor: "{colors.tinta}"
    rounded: "{rounded.none}"
    padding: "0.55rem 0.85rem"
  type-tag:
    backgroundColor: "{colors.tinta}"
    textColor: "{colors.blanco}"
    rounded: "{rounded.pill}"
    padding: "0.35rem 0.65rem"
  panel:
    backgroundColor: "{colors.blanco}"
    textColor: "{colors.tinta}"
    rounded: "{rounded.none}"
    padding: "1.5rem 2.25rem 2.5rem"
    width: "min(560px, 100%)"
---

# Design System: Habitar Propiedad Raíz

## Overview

**Creative North Star: "La revista de inmuebles"**

Un portal inmobiliario actual de fondo blanco donde mandan las fotos de los inmuebles y los titulares enormes en negro: cada foto lleva impreso su precio, las fotos se pegan a tamaños desiguales como en una revista, y cada una abre un panel con la ficha completa y el WhatsApp ya armado. El movimiento es parte del sistema: el titular sube palabra por palabra, la foto del inicio se revela y se desplaza con paralaje, una cinta recorre los veinte inmuebles, las cifras cuentan y las tarjetas se revelan al hacer scroll.

El mapa conserva el campo azul cianotipo de la primera versión como único bloque de color de la página, y el pie es negro con el nombre a todo lo ancho. Rechazado por decisión del cliente: el campo azul en toda la página, el buscador sobre foto desenfocada, el azul confianza con dorado, la serif de lujo, las tarjetas iguales con íconos.

**Key Characteristics:**
- Una familia variable (Bricolage Grotesque): 800 muy apretada en titulares y cifras, 400–700 en texto.
- Blanco y gris cálido como campos; tinta casi negra; un azul marino solo para la acción de WhatsApp y el punto activo del mapa.
- Controles en píldora (botones, filtros, etiqueta de tipo); fotos cuadradas y sin marco; etiqueta blanca de precio sobre la foto.
- Sin sombras en reposo (la única es la barra fija del celular, que flota), sin degradados, sin vidrio.
- Cuadrícula editorial de 12 columnas con tramos 7/5, 4/4/4, 5/7 y proporciones 16:10, 4:5, 4:3.

## Colors

Dos campos claros, una tinta, un acento, y un bloque azul heredado para el mapa.

### Primary
- **Azul marino** (#1D3F8C): el botón «Escribir por WhatsApp» en toda la página, el «Ver inmueble →» de la etiqueta del hero y el punto activo del mapa; hover #173478. Blanco encima (4,2:1 a 17px 600).

### Neutral
- **Blanco** (#FFFFFF): el campo principal (hero, catálogo, vender, panel, barra).
- **Gris cálido** (#F2F3F1): el campo de fincas y preguntas, y el fondo de los filtros en reposo.
- **Tinta** (#0E0F12): todo el texto principal, los filtros activos, el botón oscuro de «Vender», la etiqueta de tipo y el pie.
- **Tinta 2** (#4E545E): texto secundario (7,2:1 sobre blanco). Nunca gris claro.
- **Línea** (tinta al 14 %): solo el separador de los filtros; las preguntas usan líneas de 1,5 px en tinta plena como regla de lista.

### Secondary (el mapa)
- **Cianotipo** (#1D3F8C) con **cianotipo profundo** (#173478), **tinta de plano** (#10265E), **tinta sobre azul** (#F4F7FF) y **nota sobre azul** (#C3CEEE): el bloque del mapa, sus filtros y su ficha. Las teselas de OpenStreetMap pasan por `grayscale → invert → feColorMatrix` para quedar en cianotipo con líneas blancas.

### Named Rules
**La regla del azul marino.** El azul marino (#1D3F8C) aparece en la acción de WhatsApp, en el cursor del presupuesto y en los iconos de características; el punto activo del plano es blanco con borde negro porque las teselas ya son azules.
**La regla del bloque.** La página es blanca; el mapa es el único bloque de color y el pie el único negro.

## Typography

**Display Font:** Bricolage Grotesque (variable 200–800, autoalojada, `font-display: swap`)
**Body Font:** Bricolage Grotesque
**Label/Mono Font:** ninguna; las cifras usan la misma familia con `tabular-nums`.

**Character:** una grotesca con carácter, muy apretada en los pesos altos (-0,05em), que a tamaño enorme se vuelve cartel y a 17px se lee cómoda.

### Hierarchy
- **Display** (800, clamp(3.4rem, 9.2vw, 9.5rem), 0.88): el h1 del inicio, dos líneas; en el celular 15vw en tres líneas autoradas.
- **Headline** (800, clamp(2.75rem, 6.4vw, 6.5rem), 0.95): títulos de sección (catálogo, fincas, preguntas); «¿Vendes o permutas tu inmueble?» sube a 8vw; el pie a 4,6vw.
- **Cifra** (800, clamp(3.5rem, 8vw, 8rem), 0.9, tabular): los m² de las fincas y las cuatro cifras del inicio (3,4vw).
- **Title** (700, 1.125rem): nombre del inmueble en la tarjeta; en el panel 1.75–2.25rem con el precio a 2–2.75rem.
- **Lead** (400, clamp(1.125rem, 1.5vw, 1.375rem), 1.4, tinta 2): la frase de apoyo de cada sección.
- **Body** (400, 1.0625rem, 1.5): texto corrido; notas a .9375rem.

### Named Rules
**La regla de las dos líneas.** Ningún título pasa de dos líneas en escritorio; en el celular el h1 es un apilado de tres líneas autoradas.
**La regla del precio.** El precio siempre va en 800 apretado, con puntos de miles, y sobre la foto en una etiqueta blanca.

## Layout

Retícula de 12 columnas con un par de márgenes iguales de clamp(1rem, 2.4vw, 2.5rem); lo grande llega al borde (la foto del hero, la cinta, el mapa, el nombre del pie). Secciones a clamp(6rem, 11vw, 12rem) en escritorio y clamp(4.5rem, 16vw, 7rem) en el celular. Cada sección tiene una composición distinta: titular a dos líneas con la frase y el botón a la derecha y la foto a sangre debajo (inicio); cuadrícula editorial con tramos 7/5, 4/4/4, 5/7 (catálogo); columna lateral de 3 y mapa de 9 (plano); pares alternos foto/cifra que cambian de lado (fincas); statement a 8vw (vender); título fijo a la izquierda y lista a la derecha (preguntas); frase grande con canales a la derecha y el nombre a todo lo ancho (pie). Barra de navegación fija y filtros fijos bajo ella. En el celular: una columna, las tarjetas 4/4/4 pasan a dos por fila en 3:4, el panel es una hoja inferior de 88svh, el mapa a ancho completo y una barra fija inferior con la acción.

## Elevation & Depth

Sin sombras en reposo. La profundidad es un paso de tono (blanco → gris cálido) y la etiqueta blanca sobre la foto. Lo que flota de verdad lleva su sombra suave: la barra fija del celular (`0 -8px 24px rgba(14,15,18,.08)`); el panel y el menú se separan por un velo oscuro (tinta al 55 %) sin desenfoque.

### Named Rules
**La regla del velo.** Un panel o menú que cubre la página se separa con un velo plano, nunca con desenfoque ni sombra de colores.

## Shapes

Dos formas, decididas una vez: píldora (999px) para todo lo que se pulsa (botones, filtros, etiqueta de tipo, cierre del panel) y cuadrado para toda imagen, etiqueta de precio, panel y mapa. Sin bordes alrededor de fotos. El marcador del mapa es una marca de topografía (círculo con cuatro trazos) de 22 px dentro de un área táctil de 44 px, discontinua cuando la ubicación es aproximada.

## Components

### Buttons
- **Shape:** píldora, 52 px de alto (44 px en la barra y los filtros).
- **Primary:** azul marino #1D3F8C con texto blanco 600 e ícono de WhatsApp SVG de 21 px; hover #173478; al pulsar escala .98.
- **Dark:** tinta con texto blanco (la acción de «Vender»). **Light:** blanco con tinta (reservado para fondos oscuros).
- **Focus:** anillo de 3 px azul marino con 3 px de separación.

### Chips (filtros)
- **Style:** píldora gris cálido con texto tinta 600; hover #E3E5E1.
- **State:** `aria-pressed="true"` invierte a tinta con texto blanco. En el bloque del mapa, los chips son transparentes con borde blanco al 35 % y se invierten a blanco.
- **Behaviour:** fijos bajo la barra (`position: sticky`) con el conteo a la derecha; en el celular se desplazan en horizontal.

### Cards (la tarjeta de inmueble)
- **Corner Style:** cuadrado.
- **Background:** la foto a sangre en el tramo que le toca (16:10, 4:5 o 4:3), con la etiqueta de tipo en píldora negra arriba a la izquierda y el precio en etiqueta blanca abajo a la izquierda.
- **Caption:** nombre a 700 y, debajo, «Ciudad · m² · alcobas · baños · garajes» en tinta 2.
- **States:** la foto escala 1,05 al pasar o al enfocar; entra con un recorte de abajo arriba escalonado 90 ms; la tarjeta es un enlace a la ficha en Wasi que el script convierte en apertura del panel.

### Panel (la ficha)
- Hoja lateral de 560 px (inferior en el celular) con velo: foto grande 4:3, hasta seis miniaturas 1:1, precio enorme, nombre, tipo y barrio, cotas en cuadrícula de dos columnas (valor grande, etiqueta pequeña), nota del asesor, botón de WhatsApp con el mensaje armado, «Ver en el plano» y «Ficha completa en Wasi». Cierre con botón, velo o Escape; el foco vuelve a la tarjeta.

### Inputs / Fields
No hay formularios: la acción es un enlace `wa.me` con el mensaje armado.

### Navigation
- Barra blanca fija: nombre a 800 con «Propiedad Raíz» en tinta 2, seis enlaces a 500 con subrayado que crece, botón azul marino. En el celular: nombre + «Menú» que abre una hoja negra a pantalla completa con enlaces a 8vw; la acción pasa a la barra fija inferior.

### La cinta (signature)
Franja entre dos líneas de 1,5 px con los veinte inmuebles (ciudad en tinta 2, nombre, precio en 800) que corre 60 s en bucle y se detiene con reduced-motion; cada ítem abre el panel.

### El mapa (signature heredada)
Leaflet autoalojado con teselas OSM teñidas a cianotipo, marcadores que aparecen en secuencia (70 ms), filtros por zona, ficha lateral con foto, precio y botón «Ver fotos y ficha» que abre el panel; en el celular la ficha solo aparece al tocar un punto.

## Do's and Don'ts

### Do:
- **Do** dejar que las fotos manden: a sangre en el inicio, a tamaños desiguales en la cuadrícula, con el precio impreso encima.
- **Do** usar el azul marino #1D3F8C solo en la acción de WhatsApp y el punto activo del mapa.
- **Do** separar secciones por cambio de campo (blanco ↔ gris cálido) o por espacio, nunca por líneas de página.
- **Do** mover la página con transform, opacity y clip-path: entradas de 800–1200 ms con `cubic-bezier(.16,1,.3,1)`, salidas de 180 ms, y todo apagado con `prefers-reduced-motion`.
- **Do** escribir cada dato como cifra 800 apretada con puntos de miles.

### Don't:
- **Don't** usar degradados, vidrio ni sombras en elementos en reposo.
- **Don't** redondear las fotos ni las etiquetas de precio; la píldora es solo para lo que se pulsa.
- **Don't** meter etiquetas pequeñas encima de los títulos, numeración 01/02/03 ni monoespaciada.
- **Don't** presentar los inmuebles como cuadrícula de tarjetas iguales con íconos.
- **Don't** volver al campo azul fuera del mapa.

## v2.2 — Páginas de detalle (`inmuebles/<slug>-<código>.html`)

- Una página por inmueble, generada por `build.py` desde `assets/data/inmuebles.json`; la URL se forma sola con `slug(nombre + ciudad) + código`. Toda tarjeta, cinta y ficha del mapa enlaza a su página.
- Estructura fija: miga de pan → h1 (nombre, ≤2 líneas) + precio y acción WhatsApp a la derecha → foto de portada 16:9 + rejilla 3×n de las demás fotos (la última huérfana ocupa dos columnas) → «Los datos» en fichas (valor grande, etiqueta pequeña; 4 col / 3 / 2 en móvil) → «Lo que tiene» en dos listas depuradas (sin duplicados ni basura del scrape; una columna en móvil) → «Dónde queda» en el bloque azul con un solo punto → «Otros en la zona» (3 tarjetas de la misma zona) → pie compartido.
- Mismos tokens y reglas que el índice; el WhatsApp de cada página lleva el nombre, ciudad, código y precio en el mensaje. JSON-LD `Offer` por inmueble, canonical y OG propios.
- Leaflet se carga con ruta relativa al `site.js` (`SCRIPT_BASE`), así funciona desde `/` y desde `/inmuebles/`.


## v2.3 — Paleta «Blanco y azul marino» (elegida por el cliente) e iconos

- Acento único: azul marino #1D3F8C (hover #173478) en todo botón de WhatsApp, cursor del presupuesto, foco, selección y los iconos de «Lo que tiene». El naranja desaparece.
- El bloque del plano pasa a negro #0E0F12 (ficha en #1A1C22, texto blanco, notas #B9BEC9); las teselas siguen tintadas al cianotipo #1D3F8C, así que el punto activo es blanco con borde negro.
- «Lo que tiene» lleva un icono de trazo de 22 px por característica (cocina, balcón, piscina, gimnasio, ascensor, garaje, vigilancia, mascotas, servicios, clósets, lavandería, vista, baño, zona infantil, salón, transporte, colegios, comercio, parques, acceso, basura, ventanas, citófono, accesibilidad, alquiler, acabados, alcobas); se asignan por palabra clave en `build.py` (`ICONOS`) y un genérico de verificación cubre lo demás. Las listas se depuran de restos del scrape.

## v2.4 — Galería de detalle sin recortes

- La galería del detalle ya no es un mosaico de celdas 4:3: es una **galería justificada** calculada en `build.py` con las medidas reales de cada foto (`fotos.json`). Las fotos se agrupan en filas cuya suma de proporciones ronda 2,4–3,6; dentro de cada fila todas comparten altura y cada una ocupa el ancho que le da su proporción (`--r`, `--f`), así que nada se recorta ni se amplía. Una panorámica (≥ 1,9) puede ir sola en la primera fila; una fila final demasiado estrecha toma prestada una foto de la anterior.
- En el celular las apaisadas van a todo el ancho y las verticales de a dos por fila.
- Las tarjetas del índice y de «Otros en la zona» siguen en 4:3 uniforme porque ahí la rejilla manda; la foto completa se ve en su página.
- **Visor de fotos (v2.4).** Cada foto de la galería es un enlace a su versión más grande; con JS se abre en un `<dialog>` a pantalla completa sobre negro, con la foto entera (`object-fit: contain`), contador y pie, flechas, teclado (← → Esc), clic fuera para cerrar y deslizamiento en el celular. Sin JS el enlace abre la imagen directamente.


## v2.5 — Carrusel en el detalle (pedido del cliente: nada de mosaico)

- La galería de cada inmueble es un **carrusel**: una foto a la vez, completa (`object-fit: contain`) sobre un escenario gris claro de 68 vh con la misma foto desenfocada detrás, pasa sola cada 4,5 s y se detiene mientras el cursor, el dedo o el foco están encima, cuando la pestaña no está visible, cuando el carrusel sale de pantalla o si el visitante prefiere menos movimiento (en ese caso arranca pausado). Botón de pausa/reanudar, flechas (ocultas en el celular, donde se desliza), contador «2 / 6», miniaturas abajo y teclado ← →. La pista es `scroll-snap` nativo, así que el deslizamiento es el del sistema.
- Tocar la foto abre el visor a pantalla completa en esa misma foto; al cerrarlo el carrusel queda en la foto que se estaba viendo.
- **Sin ampliar (v2.5.1).** Cada foto declara el tamaño real del archivo servido (`--nw/--nh`) y el carrusel y el visor nunca la muestran más grande que sus píxeles: en pantallas anchas queda centrada sobre el fondo desenfocado en lugar de estirarse. El carrusel se limita a 1000 px de ancho y `fotos.py` genera ahora la versión de 900 px para toda foto mayor de 480 px (antes solo para las de 900 o más).

## v2.6 — Video del recorrido

- `build.py` detecta `assets/video/<código>.mp4` y, si existe, añade a la página de detalle la sección «Recórrelo en video» (reproductor 16:9 de 1000 px máximo, con controles, póster `<código>.jpg`, `preload="metadata"`) y un `VideoObject` en el JSON-LD.
- En el índice el inmueble del hero (10315278) reproduce `<código>-loop.mp4` (720p, sin audio, 3,5 MB) en bucle y silencio **solo en escritorio** (≥ 1024 px), sin `prefers-reduced-motion` ni ahorro de datos, y solo mientras está a la vista (desde v2.6.1 también en el celular, a pantalla completa de ancho con recorte `cover`); el marco en escritorio es 16:9 de **1180 px máximo**, centrado, para que un video de 1080p nunca se estire a todo el ancho. En el celular y sin JS queda la foto del balcón.
- Codificación: H.264 (el HEVC original no se reproduce en Chrome/Firefox/Edge en Windows), `-crf 24` para la versión completa con música (11 MB) y `-crf 25` a 1280 px sin audio para el bucle. El original HEVC se guarda en `fotos/video/10315278/`.
