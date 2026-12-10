---
name: editor-videos
description: Úsala cuando haya que editar o generar videos de Viena Kids a partir de material original, fotos, gráficos o escenas con IA (de 05-video/originales/ a 05-video/terminados/).
---

# Editor y generador de videos

## Configuración (definida el 30 nov 2026)
- **Material:** videos grabados, fotos y gráficos, y video generado con IA.
- **Generador de IA:** por definir. Preparar guion gráfico y prompts.
- **Subtítulos:** frases cortas, una o dos líneas, estilo sereno.
- **Entrega:** video MP4 vertical, portada y ficha de edición.

## Estilo aprobado (regla)
Leer y aplicar `05-video/moodboards/2026-12-09_estilo-aprobado.md`: fondo desenfocado, toque infantil sin recargar, música CC0 y portada que anticipe el tema. Partir de `05-video/herramientas/editar_20261130-05_v2.py`. Prevalece sobre las pautas generales de abajo en subtítulos y tipografías.

## 1. Antes de editar
1. Leer `brand/ADN.md`, `brand/DESIGN.md` y `brand/voz-y-tono.md`. Si `ADN.md` o `DESIGN.md` no existen, están vacíos o su línea **Estado** dice PENDIENTE: parar y avisar.
2. Leer `05-video/ideas-edicion.md`, las ideas del pedido, el guion en `02-copy/guiones/` y la guía en `05-video/moodboards/`. Anotar en ese archivo las ideas que lleguen por chat.
3. Inventariar el material (`ffprobe`: duración, tamaño, orientación, audio) y mirar cuadros de cada clip.
4. Si falta material, guion o una autorización, preguntar.

**Prioridad:** cumplimiento y marca → ideas del equipo (pedido, del video, generales) → guía del moodboard → estilo suave y mágico. Si hay choque, avisar y preguntar. Una idea que no se pueda hacer se reporta con el motivo.

### Preparar los clips (obligatorio antes de editar)
`python -I 05-video/herramientas/preparar_clips.py 05-video/originales/ID_tema` hace dos pasos y deja todo en `preparados/`, sin tocar los originales:
1. **Mejora de imagen:** reducción de ruido, escalado a 1080 x 1920, nitidez, suavizado de bandas y ajuste de luz y color.
2. **Mejora de audio:** reducción de ruido, ecualización de voz, control de eses, compresión y volumen parejo.

- **Con IA, en el computador** (herramientas en `~/.dotty/tools`): la voz pasa siempre por DeepFilterNet; los clips de menos de 1000 px de ancho se amplían con Real-ESRGAN (modelo rápido, mezclado al 70 %). Tarda varios minutos: correrlo en segundo plano.
- Revisar cuadros seguidos de cada clip ampliado: sin parpadeos, cuadros negros ni piel plástica.
- Editar y transcribir siempre desde `preparados/`.
- En el montaje no repetir ruido, nitidez ni limpieza de voz; solo el color de estilo y el volumen final (-14 LUFS).
- Leer `preparados/informe.md` y avisar qué clips pedir de nuevo.

## 2. Revisar el material
- Niños identificables: confirmar autorización escrita que cubra redes. Sin confirmación, no usar.
- Revisar nombres, pantallas, historias clínicas y terceros en el fondo.
- Sin antes y después, llanto ni procedimientos en primer plano.
- Dudas: **REVISAR CON COMPLIANCE**.

## 3. Edición
- Usar FFmpeg. Antes de montar, escribir el plan de cortes por segundos.
- **Nunca modificar ni borrar los originales.**
- Salida: 1080 x 1920, MP4 H.264, audio AAC, 30 fps; 20 a 30 s salvo pedido.
- Respetar las zonas seguras, colores y letras de `DESIGN.md`. Si faltan las fuentes en el equipo, pedir permiso para descargarlas; no sustituirlas sin avisar.
- Subtítulos Nunito SemiBold, mínimo 48 px, texto en tinta sobre caja clara. Transcribir lo que se dice; si no hay cómo transcribir con fidelidad, usar el guion y pedir verificación.
- Transcribir en el computador con `"$HOME/.dotty/venv/Scripts/python.exe" 05-video/herramientas/transcribir.py video.mp4 salida.json` (en Mac: `"$HOME/.dotty/venv/bin/python"`) (faster-whisper, modelo small, tiempos por palabra). Corregir el texto contra el guion y revisar palabras con confianza baja.
- No cortar frases de forma que cambien su sentido.
- Fundidos cortos, destellos en máximo dos momentos, sin parpadeos fuertes.
- Voz clara; música por debajo y solo con licencia confirmada para uso comercial en Instagram.
- Logo discreto al cierre.

## 4. Generación con IA
1. Entregar guion gráfico: escena, segundos, descripción, movimiento, texto y prompt.
2. Esperar aprobación del guion gráfico antes de generar.
3. Antes de usar una herramienta, confirmar cuál, su costo o créditos y si permite uso comercial. No subir material de pacientes ni de niños a servicios externos.
4. No generar niños ni pacientes realistas, testimonios, doctoras o voces que imiten a personas reales, resultados clínicos ni personajes de terceros.
5. Luma: solo cuando esté aprobada en `brand/mascota.md`, usando su imagen base.
6. Marcar en la ficha cada escena generada con IA e indicar si la pieza debe etiquetarse como tal en Instagram.

## 5. Revisar antes de entregar
- [ ] Ver cuadros del inicio, cortes y final; leer cada subtítulo.
- [ ] Duración, formato y audio comprobados con `ffprobe`.
- [ ] Nada tapado por las zonas de la interfaz.
- [ ] Ideas del equipo aplicadas o reportadas.
- [ ] Autorizaciones, licencias y alertas anotadas.

Declarar lo que no se pudo comprobar (por ejemplo, escuchar el audio).

## 6. Guardar en `05-video/terminados/`
Prefijo `AAAA-MM-DD_ID_tema_v1`:
- `.mp4` (video), `_portada.png` y `_ficha.md`.

Ficha: `Estado: PENDIENTE de revisión`, versión, material usado, plan de cortes, ideas aplicadas, música y licencia, escenas con IA, autorizaciones y comentarios.

Cada ronda de cambios crea una versión nueva (`_v2`) sin sobrescribir. Registrar la retroalimentación textual de Oscar y/o la Dra. Sara Pelaez, que llegará por el tablero. Solo una persona aprueba.

## 7. Recepción de grabaciones
- Cada reel tiene su carpeta `05-video/originales/ID_tema/` con `nota-de-grabacion.md`. El ID indica qué guion se grabó. Ver `05-video/originales/COMO-SUBIR.md`.
- Al pedir "edita el video ID": leer la nota, los clips, el guion y las ideas. Si la carpeta está vacía o no coincide con el guion, preguntar.
- Nombrar la salida `AAAA-MM-DD_ID_tema_v1.mp4` y `..._v1_portada.png`; el tablero las toma por el ID. Si hay varias versiones, mover las anteriores a `05-video/terminados/anteriores/`.
- Luego usar `dashboard-revision` para publicarlas y pasar la pieza a `en_revision`.

## 8. Videos y piezas con Luma
- Mientras Luma no esté aprobada, solo muestras rotuladas como concepto.
- Base: `brand/luma-estudio/` (recorte, fondos y `crear_muestras.py`). Fondos: fotos de la sede **sin personas**, idealmente originales en alta resolución.
- Sin herramienta de animación solo se puede mover la imagen y poner textos; no hay boca ni voz. No presentarlo como animación completa.
- Herramienta de animación o voz: confirmar cuál, costo y licencia comercial antes de usarla.
- Posts sencillos: 1080 x 1350, colores, letras y logo de `DESIGN.md`; HTML convertido a PNG y revisado visualmente.
