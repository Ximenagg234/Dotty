# Crear un tablero idéntico (en otra cuenta de Claude)

El diseño completo está en `plantilla.html`; no rediseñar nada. Requiere las carpetas de OneDrive conectadas (`COMPARTIR-ONEDRIVE.md`), porque de ahí salen videos y portadas.

1. `python -I dashboard/construir.py` (genera `index.html` y copia los archivos a `dashboard/media/`).
2. Comprimir cada reel copiado, para que cargue rápido (el original de `05-video/terminados/` no se toca):
   `ffmpeg -y -i 05-video/terminados/NOMBRE.mp4 -vf scale=720:1280 -c:v libx264 -crf 24 -c:a aac -b:a 128k -movflags +faststart dashboard/media/NOMBRE.mp4`
3. Confirmar con la persona antes de publicar (hay personas identificables).
4. Publicar como artifact **nuevo y privado**: título `Tablero Viena Kids`, ícono `calendar`. Archivos: `index.html` y todo lo de `dashboard/media/` que `index.html` usa (incluido `logo-viena.png`), con rutas `media/...`.
5. Declarar las capacidades del artifact, exactamente: `{"db": {}, "user": {"scopes": ["profile"]}, "assets": {}, "downloads": true}`. Sin reglas de base de datos adicionales.
6. Abrirlo y comprobar: logo, las pestañas, el reel en Revisión y que se pueda dejar un comentario y que la pestaña Editar permita subir archivos.
7. Guardar el enlace propio en `dashboard/mi-enlace.md` (no se sube a GitHub). No cambiar `enlace.md`.
8. Crear la revisión automática de pedidos según `REVISION-AUTOMATICA.md`, las ideas semanales según `IDEAS-SEMANALES.md` y el resumen de los viernes según `RESUMEN-VIERNES.md`.

## Importante
Cada tablero tiene **sus propios comentarios y aprobaciones**. Para decidir en equipo, usar uno solo: el de `enlace.md`, compartido por su dueña con el botón Share. El propio sirve para experimentar.
