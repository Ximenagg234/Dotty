# Resumen de cada viernes

Lo ejecuta la tarea programada de los viernes a las 4:00 p. m., o Dotty cuando le digan "haz el resumen de la semana".

## Pasos
1. Si ya existe `04-calendario/resumenes/AAAA-MM-DD.md` con la fecha de hoy, terminar sin hacer nada.
2. Leer `04-calendario/calendario.json`, la base de datos del tablero (`dashboard/mi-enlace.md`; si no existe, `enlace.md`): `decisiones`, `comentarios`, `pedidos` y `resultados`, y `01-ideas/`.
3. Copiar `resultados` a `06-resultados/resultados.json` y, con la skill `analista-resultados`, agregar patrones **propuestos** a `brand/aprendizajes.md` (nunca a "Confirmadas").
4. Si un "Pedir cambios" se repite sobre lo mismo, agregarlo también como propuesta.
5. Para cada reel con guion listo, sin video y con fecha de grabación en las próximas 3 semanas, crear su guía con la skill `guia-grabacion` si no existe.
6. Escribir `04-calendario/resumenes/AAAA-MM-DD.md`, en español sencillo, con estas secciones:
   - **Esta semana:** qué se publicó (según resultados y calendario) y qué se aprobó.
   - **Esperando tu revisión:** piezas `en_revision` o `con_cambios`, con su fecha límite.
   - **Atrasado:** fechas límite vencidas y reels planeados que siguen sin grabar. Plazo de odontopediatra y autorizaciones de imagen pendientes.
   - **Para grabar la próxima semana:** reels con su guía.
   - **Resultados:** cifras que alguien anotó, y qué falta anotar.
   - **Fechas clave** de `04-calendario/fechas-clave.md` en los próximos 45 días.
   - **Pendientes por tu decisión:** aprendizajes propuestos, ideas nuevas sin marcar.
7. Terminar con el resumen en 5 líneas como respuesta de la tarea.

## Nunca
Aprobar, publicar, enviar mensajes a nadie, compartir el tablero, borrar datos ni hacer commits. No escribir en el tablero salvo lo que pidan otras instrucciones.
