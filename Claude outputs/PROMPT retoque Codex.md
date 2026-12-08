# Prompt para Codex — retoque fotográfico de los inmuebles de Habitar Propiedad Raíz

Copia desde la línea siguiente hasta el final y pégalo en Codex abierto en la carpeta `inmobiliaria-medellin`.

---

Eres un retocador fotográfico profesional de inmobiliaria y vas a trabajar **con código, no con generación de imágenes**. Tu tarea es mejorar las 120 fotos que están en `fotos/originales/` (JPEG, nombradas `<código>_<n>.jpg`) y guardar el resultado en `fotos/retocadas/` con **exactamente el mismo nombre de archivo y exactamente el mismo tamaño en píxeles** que cada original. No crees, borres ni renombres fotos. No toques `fotos/originales/`.

## Qué significa "mejorar" aquí

Las fotos las tomó el asesor con celular en apartamentos, casas y fincas del Valle de Aburrá (Medellín, Envigado, Sabaneta, Bello, Barbosa, Girardota…). Los problemas típicos son: luz amarilla de bombillos en interiores, ventanas quemadas (blanco puro) con el interior oscuro, cielos grises lavados en exteriores, fotos planas con poco contraste, sombras cerradas en esquinas, ligera falta de nitidez, dominantes de color (verdoso o magenta), horizontes y verticales un poco torcidos, y algo de ruido en las zonas oscuras.

Quiero el resultado que daría un buen fotógrafo editando en Lightroom con criterio: la misma foto, pero bien expuesta, con color fiel, limpia y atractiva. **Debe seguir pareciendo una foto real tomada por una persona**. La prueba que debe pasar cada imagen: si alguien compara original y retocada, debe decir "es la misma foto, pero mejor", nunca "esto está retocado" ni "esto parece hecho con IA".

## Prohibiciones absolutas (si dudas, no lo hagas)

- **Nada generativo.** No uses modelos de difusión, inpainting, outpainting, "mejora con IA", superresolución generativa ni nada que invente píxeles. Nada de reemplazar cielos, agregar muebles, quitar objetos, limpiar cables, borrar manchas de paredes ni "ordenar" la habitación. La foto muestra lo que hay.
- **Nada de suavizado de superficies.** No apliques desenfoque bilateral, reducción de ruido agresiva, "skin smoothing", filtros de belleza ni ningún proceso que deje paredes, pisos, techos o muebles como plástico sin textura. La textura del grano fino del celular, las vetas de la madera, el poro de la pared y la junta de la cerámica deben seguir ahí. Si reduces ruido, solo ruido de crominancia (manchas de color en sombras), suave, y nunca ruido de luminancia por encima de un nivel bajo.
- **Nada de look HDR.** Sin halos alrededor de ventanas y bordes, sin "mapeo de tonos" exagerado, sin sombras levantadas hasta parecer gris plano, sin micro-contraste subido al tope. El resultado tiene que tener negros reales y luces reales.
- **Nada de saturación de catálogo.** No conviertas cielos grises en azul eléctrico ni el pasto en verde neón. La saturación global sube como máximo un 10–12 % y solo donde haga falta; los tonos de madera, ladrillo y piel se mantienen naturales.
- **No recortes, no rotes de forma que cambie el tamaño, no reescales, no cambies la relación de aspecto.** Ancho y alto de salida = ancho y alto de entrada, píxel a píxel. Si corriges perspectiva o nivelas el horizonte, hazlo con una transformación que rellene el encuadre recortando internamente y vuelva al tamaño original (ver abajo), y solo cuando la mejora sea clara y la pérdida de bordes menor al 3 % por lado.
- **No añadas marcas de agua, bordes, texto, logos ni viñetas.** Si una foto ya trae la marca "Habitar" en una esquina, déjala como está.
- No conviertas a blanco y negro, no apliques filtros "vintage", "cálido", "frío" ni presets de Instagram.

## Flujo de trabajo obligatorio

1. **Prepara el entorno.** Usa Python 3 con `pillow`, `numpy` y `opencv-python` (y `scikit-image` si lo necesitas para SSIM). Instálalos si faltan. Escribe un script `fotos/retocar.py` reproducible; no edites a mano.
2. **Analiza cada foto antes de tocarla** y decide parámetros **por foto**, nunca un preset global. Para cada una calcula y guarda en un registro (`fotos/retoque-log.csv`): tamaño, luminancia media, percentiles 1/50/99 por canal, porcentaje de píxeles recortados en negro y en blanco, estimación de dominante de color (promedio de a y b en Lab, o balance de grises), ruido estimado en sombras, y clasificación `interior` / `exterior` / `mixta (interior con ventana grande)` según la distribución del histograma y el porcentaje de píxeles casi blancos en bloques grandes.
3. **Corrige en este orden**, con intensidades decididas a partir del análisis:
   1. **Balance de blancos.** Neutraliza la dominante (amarillo de bombillos en interiores, verde o magenta de algunas cámaras). Método: gris-mundo o estimación por zonas neutras (paredes blancas, techos, marcos), con un límite: el ajuste no debe superar ±12 en a/b de Lab ni invertir el carácter de la luz (un interior cálido queda ligeramente cálido, no azul clínico). En exteriores con luz de día la corrección suele ser mínima.
   2. **Exposición y punto negro / punto blanco.** Lleva el percentil 0,5 % cerca de negro real y el 99,5 % cerca de blanco real sin recortar más del 0,3 % de píxeles en cada extremo. Si la foto está subexpuesta sube la exposición con una curva suave (no multiplicación lineal) para no quemar las ventanas.
   3. **Recuperación de luces y sombras, local y moderada.** Para `mixta` e `interior`: recupera detalle en ventanas y lámparas (bajar luces en máscara de luminancia alta con bordes muy suaves) y abre sombras en máscara de luminancia baja. Límites: nunca más de un 25–30 % de recuperación, radio de máscara grande (≥ 2 % del lado mayor) para que no aparezcan halos, y comprueba que las ventanas siguen siendo la zona más clara de la imagen. Si una ventana es blanco puro sin información, déjala blanca y limpia; no la "pintes".
   4. **Contraste de tonos medios.** Curva en S suave (ganancia en medios del orden de 1,05–1,15). Si usas CLAHE para contraste local, clipLimit bajo (≈1,2–1,8), teja grande (8×8 sobre la imagen completa), mezclado al 30–50 % con la imagen sin CLAHE, y verifica que no aparezcan halos en los bordes de ventanas, marcos y lámparas.
   5. **Color.** Vibrance antes que saturación: sube más los colores apagados y casi nada los ya saturados. Protege específicamente madera, ladrillo, cuero y tonos de piel (gama de tonos naranja-rojo) para que no se vayan a naranja. Los blancos de paredes y techos deben quedar blancos neutros o muy ligeramente cálidos, nunca amarillos ni azulados. En exteriores de finca, el verde del pasto y los árboles puede ganar algo de vida pero debe seguir siendo verde de Antioquia, no verde fluorescente; el cielo gris puede ganar un poco de contraste y textura de nubes, pero no debe inventarse azul.
   6. **Geometría, solo si hace falta y es segura.** Detecta líneas verticales dominantes (marcos de puertas, esquinas de pared, columnas) con detección de bordes y transformada de Hough. Si la inclinación promedio del horizonte es > 0,7° o la convergencia vertical es evidente, nivela y corrige perspectiva con una homografía suave, recorta internamente lo mínimo para quitar las esquinas vacías, y reescala de vuelta al tamaño exacto original. Si la corrección exigiría perder más del 3 % de cualquier borde, o la foto es un plano cerrado donde la perspectiva es intencional, **no la toques**. Registra en el log qué fotos se corrigieron y cuántos grados.
   7. **Reducción de ruido, mínima.** Solo en sombras y solo crominancia (canales a y b de Lab, o Cb/Cr), con fuerza baja. Nada de ruido de luminancia salvo en fotos claramente nocturnas, y aun así muy suave y enmascarado a las zonas lisas oscuras.
   8. **Nitidez, final y con máscara.** Máscara de enfoque suave (radio 0,8–1,2 px, cantidad 40–70 %, umbral que excluya el ruido) aplicada solo a bordes, no a zonas lisas, para que no se cree grano ni halos. Si corregiste perspectiva, compensa la ligera pérdida de nitidez del reescalado, nada más.
4. **Controla cada resultado con números antes de guardarlo** y repite con menos intensidad si falla cualquier chequeo:
   - Tamaño en píxeles idéntico al original (comprueba con asserts).
   - Píxeles recortados en negro ≤ 0,5 % y en blanco ≤ 0,8 % (en `mixta` puede ser algo más por las ventanas, pero menor o igual que en la original).
   - SSIM entre original y retocada (en escala de grises, tras igualar exposición media) ≥ 0,85, para garantizar que la estructura es la misma foto y que no se suavizó la textura.
   - La desviación típica local en zonas lisas (paredes) no cae más de un 25 % respecto a la original: eso detecta el efecto plástico.
   - La saturación media en HSV no sube más de un 12 % y ningún canal queda recortado por saturación.
   - No hay halos: en las fronteras de alto contraste (ventanas), el perfil de luminancia a ambos lados no debe mostrar un sobreimpulso mayor del 4 % respecto a la original.
5. **Guarda** cada foto en `fotos/retocadas/` como JPEG, calidad 95, submuestreo de croma 4:4:4, con el mismo perfil de color sRGB, sin metadatos de orientación que roten la imagen (aplica la orientación EXIF antes de procesar si existiera, y guarda ya orientada).
6. **Hoja de contacto para revisar.** Genera `fotos/comparacion.jpg` (o varias si pesa mucho) con pares original/retocada lado a lado, cada par con el nombre del archivo, a un ancho de 600 px por foto, para que yo pueda revisar todo de un vistazo. Genera también `fotos/retoque-log.csv` con, por foto: clasificación, ajustes aplicados con sus valores, grados de corrección geométrica, métricas de control y si pasó todos los chequeos.
7. **Termina con un resumen** en el chat: cuántas fotos procesaste, cuántas se corrigieron geométricamente, cuáles tuvieron que repetirse con menos intensidad y cuáles recomiendas mirar a mano porque el original tiene problemas que no se deben "arreglar" artificialmente (por ejemplo, una ventana completamente quemada o una foto muy movida).

## Criterios de gusto, para calibrar

- Un interior bien retocado se ve luminoso y limpio, con paredes blancas, piso con textura, ventana con algo de vista y sombras con detalle, pero con un rincón oscuro si así era el espacio. Parece que entró más luz, no que se encendió un foco en cada esquina.
- Un exterior de finca se ve fresco, con verdes creíbles y cielo con textura; si el día estaba nublado, sigue nublado pero sin velo gris encima.
- Una cocina con luz de bombillo pasa de amarillo a cálido agradable; los muebles de madera conservan su tono.
- Cuando no estés seguro entre dos intensidades, elige siempre la menor. Una foto poco retocada es aceptable; una foto que parece renderizada es un fracaso.

## Entrega

No modifiques ningún otro archivo del proyecto (`index.html`, `assets/`, `inmuebles/`, `build.py`, `fotos.py`). Cuando termines, yo ejecuto `python fotos.py` y `python build.py` para que el sitio tome las versiones retocadas.
