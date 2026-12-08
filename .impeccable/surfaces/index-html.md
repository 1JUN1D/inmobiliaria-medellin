---
version: 2
slug: "index-html"
primary_target: "index.html"
related_targets: []
---

## Scope

Home page (index.html) de Habitar Propiedad Raíz, inmobiliaria en Medellín. Modo: Persuade. Público: compradores de vivienda en el Valle de Aburrá y familias que buscan finca, desde el celular; secundario: propietarios que quieren vender. Acción: escribir por WhatsApp (+57 300 385 2496) con el inmueble ya nombrado. Prueba: los 20 inmuebles reales con todos sus datos y fotos propias, y el mapa del valle con sus 20 puntos. No existen reseñas, cifras de trayectoria ni nombres de asesores.

## Direction contract (v2, mundo de reemplazo pedido por el usuario tras rechazar el «plano a escala»: «claro, fotos grandes, muy actual, con mucho movimiento»)

THESIS: Un portal inmobiliario actual de fondo blanco donde mandan las fotos de los inmuebles y los titulares enormes en negro: la página es una revista de inmuebles con el precio escrito encima de cada foto. Rechaza el buscador sobre foto desenfocada, el azul confianza, la serif de lujo y las tarjetas iguales con íconos; también rechaza el campo azul de la v1 salvo en el mapa.

OWN-WORLD: Blanco (#FFFFFF) y gris cálido-neutro (#F2F3F1) como campos, tinta casi negra (#0E0F12), un acento azul marino (#1D3F8C) para la acción de WhatsApp; el mapa conserva el campo cianotipo (#1D3F8C) como el único bloque de color de la página, y el pie es negro con el nombre a todo lo ancho. Una familia: Bricolage Grotesque variable (800 muy apretada en titulares, 400–600 en texto). Controles en píldora (botones y filtros), fotos cuadradas y sin marco, precio en una etiqueta blanca sobre la foto. Sin sombras en reposo, sin degradados, sin vidrio.

STORY: El visitante lee «Habitar el Valle de Aburrá», ve la vista desde un balcón y un inmueble con su precio, recorre la cinta y la cuadrícula de veinte fotos, filtra por zona o tipo, abre el panel de uno (fotos, datos, nota) y escribe por WhatsApp con la ficha ya armada; en el mapa azul toca un punto y llega al mismo panel.

FIRST VIEWPORT: Barra blanca fija (nombre, seis enlaces, botón azul marino). Titular h1 a 9,2vw en dos líneas, 800, muy apretado, columnas 1–12, con la primera palabra «Habitar» rellena (desde 1024 px) de un recorte uniforme del ladrillo del balcón de Aves María que se desplaza con el scroll, y en tinta sólida en el celular; a su derecha, en la segunda línea, la frase de apoyo y el botón azul marino. Debajo, la foto del balcón de Aves María a todo el ancho y 66svh con paralaje, y sobre ella abajo a la izquierda una etiqueta blanca con precio, nombre y datos del inmueble. Bajo la foto, cuatro cifras grandes (20, 9, $285 mill., 11.100) y la cinta en movimiento con los veinte inmuebles.

FORM: cuadrícula uniforme de tres columnas en 4:3 (dos en tablet, una en celular) bajo un hero propio de titular + foto a sangre; el usuario fijó el look con sus palabras: «Claro, fotos grandes, muy actual» (fondo blanco, las fotos de los inmuebles a pantalla completa y en cuadrícula con el precio encima, tipografía grande y negra, un acento de color vivo), «Mucho movimiento: que impresione», y después «la forma de mosaico no me gusta, prefiero que esa parte sea uniforme» y «añadirle más detalles, algo más deslumbrante, animaciones muy optimizadas, un toque diferente». Interacción firma: el panel lateral del inmueble (cuadrícula, cinta, etiqueta del hero y mapa abren el mismo panel). Detalles añadidos a su pedido: deslizador de presupuesto que filtra en vivo con las píldoras y muestra el conteo, paso de fotos al pasar el ratón por una tarjeta, cursor «Ver» que sigue al ratón sobre la cuadrícula (solo puntero fino), y la palabra «Habitar» con foto. seed: none (pinned): «Claro, fotos grandes, muy actual» + «Mucho movimiento: que impresione» + «prefiero que esa parte sea uniforme».

FINISH: unreviewed and undocumented is unfinished; this build ends with the finish review, the verdict, DESIGN.md, and every shipping raster carrying its provenance

## Taste lines

IDEA: En esta página, las fotos que el asesor toma de cada inmueble y el precio que escribe en su ficha de WhatsApp se convierten en la portada de una revista: el precio impreso sobre la foto, a tamaños desiguales, y el panel que abre cada una es la ficha completa.
LIVE THING: el panel del inmueble, abierto desde la cuadrícula, la cinta, el hero o el mapa; respaldo sin JS: cada tarjeta enlaza a la ficha en Wasi.
MOTION (optimizado: transform, opacity y clip-path; sin librerías): titular que sube palabra por palabra y «Habitar» cuya foto se desplaza con el scroll; foto del hero que se revela y se desplaza con paralaje; cinta continua (no tabulable; con reduced-motion se detiene y oculta su copia); contadores; tarjetas que se revelan por recorte con escalonado y pasan sus fotos al pasar el ratón; cursor «Ver»; marcas del mapa que aparecen en secuencia; panel que entra desde la derecha (hoja inferior en el celular); nombre del pie que sube. Las entradas «rise» quedan solo en los títulos y las cifras, no en párrafos ni controles.

## Superficie hermana: `inmuebles/*.html` (detalle)
Modo Persuade. Hereda tokens, nav y pie del índice. La tarjeta del índice ya no abre panel: navega a la página. Contrato: h1 ≤ 2 líneas, precio junto a la acción, galería completa, datos como fichas, listas depuradas, mapa de un punto, 3 relacionados. Sin estado nuevo en JS salvo `window.ONE` para el mapa.
