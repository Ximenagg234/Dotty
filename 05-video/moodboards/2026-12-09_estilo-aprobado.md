# Estilo aprobado de video (REGLA)

Aprobado el 9 dic 2026 sobre el reel 20261130-05 v2: "ME FASCINÓ, 2000/10". **Todo reel nuevo parte de este estilo**, salvo que pidan otra cosa.

Referencia ejecutable: `05-video/herramientas/editar_20261130-05_v2.py` (copiarlo y cambiar escenas, tiempos y textos).
Resultado: `05-video/terminados/2026-12-09_20261130-05_frases-que-asustan_v2.mp4`.

## Imagen
- 1080 x 1920, 30 fps. Color claro y cálido con toque lila (variable `GRADO` del script). Ese ajuste se hizo para esa grabación: revisarlo en cada una.
- **Fondo desenfocado** con IA (Robust Video Matting) en todas las escenas; la persona queda nítida.
- Acercamientos por golpes (1.0 a 1.1) al cambiar de frase, más un zoom lento continuo.
- Transiciones: desenfoque, acercamiento y barrido (7 cuadros).

## Texto
- Por capas y fino: gruesa (Inter) + manuscrita amarillo suave (Pinyon Script), letra por letra.
- Sobre fondo pastel, la manuscrita va en morado `#5B3FA8` con brillo blanco.
- Los subtítulos dicen **textualmente** lo que se dice. Verificar palabra por palabra (ej.: "tus dientes", no "sus dientes").
- Nunca montar un texto encima de otro ni taparle la cara a quien habla.
- Elementos de celular: nota de Notas, botón o buscador.

## Toque infantil: acompaña, no recarga
- 1 a 3 emojis 3D (`05-video/elementos/`) por frase, relacionados con lo que se dice, que entran con rebote y se balancean. Casi siempre **detrás** de la persona y a los lados.
  - Ejemplos: corazones en "con amor", nube con carita en "imaginarlo", diente y cepillo al hablar de dientes, arcoíris en "sin prisa", sobre en "envíaselo".
- Máximo **un** momento collage: fondo pastel con puntos, persona con contorno blanco y números de colores.
- Evitar: muchos emojis a la vez y palabras gigantes en todas las escenas.

## Audio
- Voz limpia (DeepFilterNet, con `preparar_clips.py`).
- Música CC0 de `05-video/musica/` (usada: `ukelele-jingle_buzbe20_389758.mp3`) muy por debajo de la voz; sube un poco en el cierre. Solo toques suaves de sonido.
- Final a -14 LUFS.

## Portada
Nunca solo la persona. Debe anticipar el tema: fondo pastel, persona recortada, pregunta grande, 2 a 4 elementos del tema y un adelanto de la respuesta (ej.: frase tachada ❌ y frase recomendada ✅).

## Cierre
Última toma desenfocada, logo de Viena Kids y "El Tesoro · Medellín".

## Siempre
Revisar cuadros antes de entregar, declarar que el audio no se escuchó, ficha con licencias y alertas, y publicar la vista previa en el tablero. Nada se aprueba sin una persona.
