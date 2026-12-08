# Video del Dúplex en Aves María (Sabaneta) con Seedance 2.5

Seis fotos, treinta segundos, cero look de inteligencia artificial. La clave no está en un prompt mágico sino en el método: **cada clip nace de una foto real como primer fotograma y la cámara apenas se mueve**, como lo haría un camarógrafo con un slider motorizado. Así el modelo no tiene que inventar paredes, muebles ni luz, solo tiene que mover la cámara unos centímetros, que es justo lo que hace bien.

Lo que no funciona, y por eso no lo recomiendo como versión principal: pedirle un solo recorrido continuo de 30 s por todo el apartamento a partir de las 6 fotos. Entre foto y foto el modelo tendría que inventarse la casa (pasillos, puertas, escaleras que no existen) y ahí es donde aparecen las superficies de plástico, las paredes que se derriten y la sensación de videojuego. Lo dejo al final como experimento, por si quieres probarlo con una sola generación.

## Los fotogramas de partida

En esta carpeta están los seis fotogramas ya listos, recortados a 16:9 y sin la marca de agua de Wasi (si se la dejas, Seedance la convierte en un logo flotante que se deforma):

| Orden | Archivo | Qué es | Duración del clip |
|---|---|---|---|
| 1 | `01-sala-comedor.jpg` | Sala y comedor con la vista | 6 s |
| 2 | `02-sala-tv.jpg` | Zona de televisión bajo la escalera | 4 s |
| 3 | `03-escalera.jpg` | Escalera de madera y pared verde | 5 s |
| 4 | `04-hall-segundo-piso.jpg` | Hall del segundo piso | 4 s |
| 5 | `05-bano.jpg` | Baño | 3 s |
| 6 | `06-balcon-vista.jpg` | Balcón con la vista al valle (cierre) | 6 s |

Total: 28 s de material, que en edición con los cortes quedan en 25–30 s.

## Cómo generar (Higgsfield u otra interfaz de Seedance 2.5)

1. Modo **Image to Video** (una sola imagen = primer fotograma; con una imagen el modelo respeta el encuadre y toma el 16:9 del archivo). No uses el modo de referencias múltiples para estos clips.
2. Modelo **Seedance 2.5**, resolución **1080p**, duración la de la tabla, audio nativo **apagado** (el sonido se pone en edición, el que genera el modelo delata la IA).
3. Pega el **bloque de estilo** y debajo el **prompt del clip**. Son dos piezas: el estilo es el mismo para los seis, el clip cambia.
4. Genera **2 o 3 tomas por clip** y quédate con la que tenga el movimiento más lento y limpio. Descarta sin piedad cualquier toma en la que un mueble cambie de forma, una pared "respire" o aparezca un objeto nuevo.
5. Opcional pero muy efectivo en 2.5: adjunta como `@Video1` un clip real de 5 s de una cámara en slider (cualquier video de un recorrido inmobiliario profesional grabado con gimbal) y escribe "Replicate only the camera motion of @Video1". El modelo copia la cadencia de una cámara de verdad.

### Bloque de estilo (va primero en los seis prompts)

```
Photorealistic real-estate film, 16:9, 24 fps, 1080p. Shot on a full-frame mirrorless camera with a 24 mm lens mounted on a motorized slider and gimbal. The video starts EXACTLY on the provided photo and keeps its framing, lens, exposure, white balance, colors, furniture, plants, objects and materials unchanged for the whole clip: nothing is added, removed, moved or restyled. Natural daylight only, soft overcast light from the windows, the same as in the photo. Deep focus, everything sharp, real surface textures preserved (grout lines on the floor tiles, wood grain, leather creases, fabric weave). No film grain added, no color grading, no vignette, no lens flare, no bloom, no light flicker, no haze, no particles, no VFX, no transitions, no text, no logos, no people, no animals. Only the camera moves, very slowly and perfectly smoothly, as a professional operator would move it.
```

### Prompt de cada clip (pegar debajo del bloque de estilo)

**Clip 1 · `01-sala-comedor.jpg` · 6 s**
```
Shot: 6 seconds, one continuous take. The camera glides slowly to the right on a slider, about 40 cm in total, with a very gentle push-in toward the dining table and the panoramic windows. The parallax between the black leather sofa in the foreground and the window reveals the depth of the room. The ceiling fan turns slowly. Through the windows, the clouds over the mountains of the Aburrá Valley drift almost imperceptibly. The leaves of the plant next to the balcony sway once, barely. Everything else is perfectly still.
```

**Clip 2 · `02-sala-tv.jpg` · 4 s**
```
Shot: 4 seconds, one continuous take. Slow push-in at seated height, about 30 cm, toward the leather sofas and the window on the right. The TV screen keeps exactly the paused image it shows in the photo, no flicker, no new content. The plant in the foreground on the left passes slowly out of frame as the camera advances, creating natural parallax. Nothing else moves.
```

**Clip 3 · `03-escalera.jpg` · 5 s**
```
Shot: 5 seconds, one continuous take. Slow dolly-in toward the wooden staircase with the teal accent wall, combined with a very slight crane up of about 15 cm, as if the camera were about to climb. The steel cables of the railing produce fine parallax against the wall. The steps keep their exact number, shape and spacing. The hanging plant on the wall sways once, very slightly. The reflections on the polished floor move coherently with the camera.
```

**Clip 4 · `04-hall-segundo-piso.jpg` · 4 s**
```
Shot: 4 seconds, one continuous take. Slow lateral slide to the left of about 30 cm, keeping the camera level, so the wooden shelves and the monstera plant reveal their depth against the wall. The front door stays closed. The objects on the shelves do not change. Nothing moves except the camera.
```

**Clip 5 · `05-bano.jpg` · 3 s**
```
Shot: 3 seconds, one continuous take. Gentle push-in from the doorway of about 20 cm toward the white vessel sink and the wooden-framed mirror. The reflection in the mirror stays geometrically consistent with the camera movement. The door frame on the left slides slowly out of frame. Nothing else moves.
```

**Clip 6 · `06-balcon-vista.jpg` · 6 s (cierre)**
```
Shot: 6 seconds, one continuous take. The camera moves slowly forward past the wooden high table and the rattan stools, about 50 cm, toward the balcony railing, and ends holding on the skyline of Sabaneta and Medellín with the green mountains behind. Real cloud motion: the clouds drift slowly and the light shifts almost nothing. The city stays exactly as in the photo, no added buildings, no traffic, no birds. The last second is a calm hold on the valley.
```

## Edición (CapCut, DaVinci Resolve o Premiere)

- Orden: 1 → 2 → 3 → 4 → 5 → 6. Cortes directos, sin fundidos ni zooms de edición. Si algún clip tiene un primer medio segundo raro (pasa a veces en el arranque), córtalo.
- Velocidad: si un clip salió ligeramente rápido, bájalo a 85–90 %, nunca más, porque se nota.
- Color: no toques nada o aplica solo la misma curva suave a los seis para que casen entre sí.
- Textos en edición, nunca en la generación: un rótulo pequeño en la esquina al inicio («Dúplex en Aves María · Sabaneta · 199 m²»), y una tarjeta final de 3 s con el logo de Habitar, «$1.150.000.000», «4 alcobas · 5 baños · 2 garajes · piso 13» y el WhatsApp.
- Sonido, que es la mitad del realismo: una cama de ambiente de ciudad lejana muy baja en los clips de ventana y balcón, un leve ambiente de interior en los demás, y música encima.

### Música (prompt para Suno)

```
Warm minimal piano and soft felt-piano chords with a slow, airy pad and subtle upright bass, 70 bpm, no drums, no vocals, intimate and elegant, modern real-estate film score, gentle build toward the end, 35 seconds.
```

### Efectos de sonido (ElevenLabs SFX o banco gratuito)

- «distant city ambience from a high balcony, light breeze, soft traffic far below» (clips 1 y 6, al 10–15 % de volumen)
- «quiet apartment interior room tone» (clips 2 a 5, al 5 %)

## Versión vertical para reels

Repite las generaciones con los mismos prompts cambiando `16:9` por `9:16` y usando recortes verticales de las fotos (se pierden los laterales de la sala, así que para el reel conviene elegir las fotos 3, 4, 5 y 6, que aguantan mejor el formato). Seedance toma la proporción del fotograma inicial, así que el recorte hay que hacerlo antes de subir.

## Experimento: un solo plano de 30 segundos (modo referencias)

Solo si quieres probarlo. En 2.5 el modo de referencias múltiples acepta las seis fotos a la vez; el modelo las usará como guía de cada ambiente e inventará las transiciones. El resultado será más espectacular y menos fiel, y hay que revisarlo con lupa antes de publicarlo porque un comprador toma el video como información real del apartamento.

```
Total: 30 seconds / 6 shots / 16:9. Photorealistic real-estate film shot on a 24 mm lens on a gimbal, natural overcast daylight, no color grading, no VFX, no people, no text.
@Image1 is the living and dining room, @Image2 the TV lounge under the stairs, @Image3 the wooden staircase with the teal wall, @Image4 the upstairs hall, @Image5 the bathroom, @Image6 the balcony with the view of Sabaneta and Medellín. Keep every room exactly as in its reference image: same furniture, plants, materials and light; do not add rooms, doors or objects.
Shot 1 (0-6 s): slow slider move to the right across @Image1 toward the windows.
Shot 2 (6-10 s): cut to @Image2, slow push-in toward the sofas.
Shot 3 (10-15 s): cut to @Image3, slow dolly-in and slight crane up toward the staircase.
Shot 4 (15-19 s): cut to @Image4, slow lateral slide to the left along the shelves.
Shot 5 (19-22 s): cut to @Image5, gentle push-in toward the sink.
Shot 6 (22-30 s): cut to @Image6, slow move forward past the table to the railing, ending on a calm hold over the valley with slowly drifting clouds.
Use straight cuts between shots, never morphs or dissolves. Only the camera moves, slowly and smoothly.
```

## Lo que delata la IA y cómo lo evitamos

| Síntoma | Causa | Qué hace este método |
|---|---|---|
| Superficies de plástico, sin textura | el modelo repinta la escena | el prompt prohíbe cambiar materiales y pide texturas reales; el clip parte de la foto |
| Paredes que respiran, muebles que cambian | movimientos de cámara largos o giros | movimientos de 20–50 cm, nunca giros de 90°, nunca atravesar puertas |
| Luz que parpadea, destellos | «cinematic lighting», «lens flare» en el prompt | luz natural idéntica a la foto, sin efectos |
| Transiciones derretidas entre ambientes | pedir un recorrido continuo | un clip por foto y cortes en edición |
| Logo flotante deformado | marca de agua en la foto | fotogramas ya recortados sin marca |
| Audio sintético | audio nativo del modelo | audio apagado, sonido real en edición |
