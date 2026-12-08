# Notas de trabajo (no se publican) · Habitar Propiedad Raíz

## Inventario del sujeto (taste paso 1)
1. El nombre: **Habitar**, un verbo (vivir un espacio), no un sustantivo. Logo en itálica azul marino, tres edificios (azul, gris, verde) y una franja naranja «PROPIEDAD RAIZ».
2. La geografía: los 20 inmuebles van de Barbosa y Girardota (norte) pasando por Copacabana, Bello, Medellín (Laureles, Calasanz, Santa Mónica, Cuarta Brigada), Itagüí, Envigado, Sabaneta hasta La Estrella (sur). Es el **Valle de Aburrá entero, de norte a sur**, el mismo recorrido del río Medellín y de la línea A del Metro (Niquía → La Estrella).
3. Las cifras: 20 inmuebles publicados en esta prueba (el cliente tiene ~400 en Wasi). Precios de $285.000.000 (Bello, Madera, 55 m²) a $1.600.000.000 (finca de 11.100 m² en Barbosa). Áreas de 55 m² a 11.100 m².
4. **El estrato**: cada ficha trae estrato 2, 3, 4, 5 o «Rural». Solo en Colombia una casa lleva impreso su número social.
5. **La administración**: cuota mensual de $100.000 a $1.100.000; una línea que el comprador paisa mira antes que la foto.
6. **La ficha de WhatsApp**: el asesor manda el brief tal cual (título, «- Precio de venta», «- 66 M2», «- 3 Alcobas», enlace). Ese es su ritual de venta real.
7. Los códigos Wasi de seis y siete cifras (9488635, 10532518): cada inmueble tiene su número.
8. Los barrios con nombre propio: El Chinguí, Pan de Azúcar, Aves María, El Dorado, Ditaires, La Azulita, Juan Cojo, Popalito, Las Acacias, Cuarta Brigada, Loma del Escobero, Fabricato (la fábrica de textiles de Bello vuelta barrio).
9. La «vista panorámica» que repiten las fichas: pisos 13, 15, 21, 24, 25; el valle visto desde una torre o desde la loma (Escobero, Pan de Azúcar).
10. Las fincas: Girardota y Barbosa, «de descanso y producción», árboles frutales, kiosko, 10 garajes, la montaña. El fin de semana antioqueño.
11. La nota humana del asesor: «este no tiene parqueadero, pero está muy bien ubicado, primer piso como para personas con movilidad reducida, no paga administración y es muy amplio».
12. Contacto: +57 300 385 2496, habitarpropiedadraiz@gmail.com, @habitar_propiedadr. Sin oficina publicada, sin horarios.
13. Materiales de Medellín: ladrillo a la vista, porcelanato, balcón, las torres de 25 pisos de Bello y Sabaneta, el verde de las laderas.

## Argumento (afirmación → prueba), orden = orden de la página
1. Hero: Habitar vende casas, apartamentos y fincas en todo el Valle de Aburrá, Medellín y municipios cercanos → el nombre, 20 inmuebles hoy, el rango de precios real, el botón de WhatsApp, la primera foto grande.
2. Están en todo el valle, de Barbosa a La Estrella → el mapa con los 20 puntos (la cosa viva: tocar un punto abre la ficha y el WhatsApp).
3. Cada inmueble con todo lo que un comprador pregunta: precio, m², alcobas, baños, garaje, estrato, piso, administración → los 20 inmuebles completos, con sus fotos, filtrables por municipio y tipo.
4. También fincas de descanso → las tres fincas/casa lote con sus terrenos (3.500, 1.000, 11.100 m²).
5. Se pregunta por WhatsApp con el inmueble ya escrito → el botón en cada ficha y la barra en el celular.
6. Si quiere vender o permutar, también → bloque corto «Vender mi inmueble» con WhatsApp.
7. Preguntas reales (¿cómo agendo visita?, ¿qué es el estrato?, ¿qué incluye la administración?, ¿compran con crédito?) → respuestas generales sin prometer.
8. Contacto → WhatsApp, correo, Instagram, Medellín. Footer con el nombre a todo lo ancho.
Fuera: «quiénes somos» (no hay datos), testimonios (no hay), agentes (no hay nombres), calculadora hipotecaria (no es su servicio).

## EL LUGAR COMÚN (ui-ux-pro-max, leído de products.csv / colors.csv / typography.csv / ui-reasoning.csv)
Patrón: Hero-Centric + Feature-Rich (buscador sobre foto desenfocada, «Encuentra tu hogar ideal», cards de inmuebles con íconos cama/baño/carro, perfiles de agentes, calculadora de hipoteca, tour virtual 3D, map hover). Estilo: Glassmorphism + Minimalism & Swiss. Color: Trust Blue #0077B6 + dorado + blanco, o teal #0F766E. Tipografía: Cinzel + Josefin Sans («Real Estate Luxury»), Playfair + Inter. Efectos: zoom 3D, hover en mapa.
Rescatado: «map-integration» es must_have; anti-patrón «fotos pobres» (usar las fotos grandes); checklist de accesibilidad y táctil.
Descartado: toda su estética.

## Mundo (impeccable new-work-world §1–3)
Mecanismo: un grupo de asesores de Medellín que vende en todo el Valle de Aburrá y el campo cercano, con ~400 inmuebles en Wasi y cierre personal por WhatsApp.
Escena: una pareja de 30–50 en Medellín, en el celular de noche en el sofá o en el Metro, con una lista que un asesor les mandó por WhatsApp. Luz de pantalla de noche y luz de día en interiores claros: la página puede ser oscura (el valle de noche) o clara (los interiores), lo decide el mundo.
Hogar cultural: el Valle de Aburrá: el Metro, el río, las laderas, el ladrillo, el estrato, la finca.
Rut: buscador sobre foto + azul confianza + dorado + serif de lujo + cards de vidrio. Opuesto predecible: lujo negro minimal con serif fina. Lectura literal de «Habitar»/«propiedad raíz»: casa, llave, raíz: máximo un candidato.

Siete candidatos (≥3 familias de material):
1. **El mapa de la línea del Metro** (gráfica de tránsito): el valle como una sola línea de Niquía a La Estrella; cada inmueble es una estación. Blanco, una línea gruesa de color, puntos, nombres de barrio en sans limpia. Carga el mecanismo: «vendemos en todo el valle».
2. **El valle de noche desde la loma** (paisaje/luz): la vista que todo paisa reconoce, un tapiz de luces. Fondo azul-negro profundo, tinta de luz cálida, las fotos como ventanas encendidas; los inmuebles son luces en el mapa.
3. **Ladrillo a la vista** (material/arquitectura): la firma de Medellín. Campo entero de rojo ladrillo con la junta como retícula; las fotos encajadas como ventanas; tipografía grotesca pesada. (No es crema + terracota: es ladrillo drenched.)
4. **La ficha de WhatsApp del asesor** (impreso/pantalla): la página como la lista que mandan: guiones, «Precio de venta», el enlace. Verde de chat y blanco. Riesgo: disfraz de app.
5. **El plano a escala** (dibujo técnico): cada inmueble dibujado como su área real, 55 m² junto a 11.100 m², a la misma escala; blanco, tinta azul de plano, cotas. «Habitar» = el espacio. Carga la verdad: el área es el dato.
6. **La finca de fin de semana** (paisaje/ritual): corredor, hamaca, naranjos, montaña. Verde profundo y barro; fotos grandes. Solo cubre un tercio del catálogo.
7. **La valla «SE VENDE» en el balcón** (señalética de calle, la lectura literal): letras rojas gordas, número de teléfono gigante, lona blanca. Fuerte y directa; riesgo: barata.

Orden por resonancia: 2, 1, 5, 3, 7, 4, 6. Mi candidato preferido: 2 (el valle de noche), y 1 como segundo.

## Crítica (taste critique.md), juzgando solo las capturas de .taste-skill/inspect/

ROUND 1 (tras la primera construcción y las correcciones mecánicas del mapa)
Seen in one second: un plano azul del valle con una foto de balcón pegada encima.
Idea (one sentence): la ficha que el asesor manda por WhatsApp se convierte en la cota de cada inmueble, dibujado a escala sobre el plano del valle.
Live thing: el plano del valle (tocar un punto → ficha con cotas → WhatsApp); las huellas a escala se encienden al abrir cada fila.
Layout words by section: hero=láminas sobre plano / plano=split mapa / inmuebles=tabla a la derecha + dibujo fijo / fincas=tira / dentro=pares escalonados / vender=frase / preguntas=lista indentada / contacto=banda / pie=nombre a lo ancho.
Scores: design 7 · usability 7 · creativity 8 · content 8 → overall 7.3
Caps applied: ninguno medible (inspect.mjs no corrió; mi inspector: 0 overflow, 0 gradientes, 0 sombras, titulares ≤ 2 líneas).
Top three problems:
1. El dibujo del plano quedaba escondido detrás de la foto grande y con los códigos amontonados (1440-first): se movió el plano entre las dos láminas, se quitaron los códigos y se añadieron las curvas del valle.
2. La tabla de 20 filas dejaba 1.900 px de papel vacío a la izquierda con una sola foto abajo (c1440-1): se reemplazó la foto por las huellas a escala, fijas mientras pasan las filas.
3. La tira de fincas solo mostraba el marco levantado y escondía los demás sin barra (c1440-1): marco levantado a 30vw, fila con barra visible, y en el celular el levantado arriba y la fila debajo.

ROUND 2
Seen in one second: el plano del valle con dos láminas; el botón naranja arriba a la derecha.
Scores: design 7.5 · usability 8 · creativity 8 · content 8 → overall 7.7
Top three problems:
1. El mapa abría con los 20 puntos en la mitad izquierda y Rionegro vacío a la derecha (c1440-0): fitBounds con menos margen y zoom máximo 14.
2. En el celular la ficha del plano quedaba debajo del mapa (los panes de Leaflet con z-index 400): .mapa-stage aislado; la ficha vacía ya no ocupa espacio en el celular.
3. La galería "Por dentro" medía 4.000 px con un hueco de media pantalla entre la quinta y la sexta foto: desplazamientos reducidos (22/14/16 vh).

Semilla del reparto de taste (draw a mano desde library/): 755502450. Semillas del sorteo de mundo: 1874785879 (finca, retirada) y 3229884304 (plano a escala).


## v2 (2026-12-08, tras el rechazo del usuario)
El usuario rechazó la v1 («demasiado tono azul, como una página antigua, nada que ver»; rescató el mapa). Eligió: «Claro, fotos grandes, muy actual» y «Mucho movimiento: que impresione». Mundo de reemplazo fijado por sus palabras (pinned). Se conservó: datos, fotos, fichas con WhatsApp, el mapa cianotipo, build.py. Se reemplazó: tipografía (Bricolage Grotesque), campos (blanco/gris, pie negro), hero (titular enorme + foto a sangre con paralaje), catálogo (cuadrícula editorial con precio sobre la foto y panel lateral), fincas (cifras de m² a 8vw), movimiento (cinta, contadores, revelados, paralaje).
ROUND 3 (v2): Seen in one second: «Habitar el Valle de Aburrá» enorme y un balcón sobre la ciudad. Layout words: hero=titular+foto a sangre / catálogo=cuadrícula editorial / mapa=split azul / fincas=pares alternos con cifra / vender=statement / preguntas=split sticky / pie=negro con nombre. Scores: design 8 · usability 8 · creativity 7.5 · content 8 → 7.9. Problemas: la foto del hero es de 979 px y se ve blanda a 1440; el h1 en el celular va a tres líneas autoradas; en 1024–1239 la frase de apoyo cae a una segunda fila bajo el titular.
