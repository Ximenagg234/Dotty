# Ideas nuevas cada lunes

## Qué hacer cada lunes
1. Si ya existe un archivo `01-ideas/*_ideas*.md` con la fecha de hoy, terminar sin hacer nada.
2. Leer `brand/aprendizajes.md`, `06-resultados/resultados.json` y `04-calendario/fechas-clave.md`. Seguir la skill `generadora-ideas`, con **6 ideas** (una por pilar), sin repetir ideas anteriores ni del calendario. Priorizar lo que los resultados muestran que funciona, sin dejar de variar pilares, y proponer ideas para las fechas clave verificadas de las próximas 3 semanas. En cada ficha, una línea "Aprendizaje usado".
3. Guardar en `01-ideas/AAAA-MM-DD_ideas.md` con **el mismo formato** de `01-ideas/2026-11-30_ideas.md` (tabla resumen con C, M, F, Total y fichas `### AAAAMMDD-NN · Título`). El tablero depende de ese formato.
4. `python -I dashboard/construir.py` y comprobar que la cantidad de ideas subió en 6.
5. Publicar **solo** `dashboard/index.html` sobre el tablero (`dashboard/mi-enlace.md`; si no existe, `dashboard/enlace.md`). No cambiar quién puede verlo.

No agregar ideas al calendario, no aprobar, no publicar en redes y no hacer commits.

## Cómo crear la tarea en un computador
Con `create_scheduled_task`:
- `taskId`: `dotty-ideas-semanales`
- `title`: `Dotty: ideas nuevas cada lunes`
- `cronExpression`: `0 8 * * 1`
- `description`: `Propone 6 ideas nuevas cada lunes y las pone en el tablero`
- `prompt` (reemplazar RUTA): `Eres Dotty. Trabaja en la carpeta RUTA. Lee RUTA/CLAUDE.md y sigue exactamente RUTA/dashboard/IDEAS-SEMANALES.md.`

Usar un solo computador por tablero.
