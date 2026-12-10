# Carpetas compartidas por OneDrive

Los videos y fotos no van en GitHub. Se comparten por OneDrive y ambos equipos trabajan sobre los mismos archivos.

## Quien tiene los archivos
En OneDrive, compartir estas 6 carpetas con **permiso de edición** y solo con el correo de la otra persona (nunca "cualquiera con el enlace": hay personas identificables).

| Carpeta | Qué tiene |
|---|---|
| `05-video\originales` | Videos grabados |
| `05-video\referencias` | Videos y capturas de referencia |
| `05-video\terminados` | Reels editados, portadas y fichas |
| `brand\inspiracion` | Fotos de la sede, Instagram actual, referentes, competidores, logo |
| `brand\luma-estudio\muestras` | Muestras de Luma |
| `brand\luma-estudio\fondos` | Fondos de la sede |

## Quien las recibe
1. En OneDrive web, "Compartido conmigo": en cada carpeta, **Agregar acceso directo a Mis archivos**.
2. Poner las 6 dentro de una carpeta llamada `Viena-Compartido`, sin cambiarles el nombre.
3. Clic derecho sobre ella → **Mantener siempre en este dispositivo** (unos 500 MB).
4. Clonar el repositorio **fuera** de OneDrive (Windows: `C:\Dotty`; Mac: `~/Dotty`) y, dentro de esa carpeta, correr el script. Detecta solo si es Windows o Mac y busca `Viena-Compartido`:

```
python conectar_onedrive.py
```

En Mac el comando es `python3`. Si no encuentra la carpeta, agregar su ruta al final entre comillas.

El script no borra nada: lo que había queda en carpetas terminadas en `_antes`.

## Para no pisarse
- Avisar antes de editar el mismo video; cada ronda crea una versión nueva (`_v2`, `_v3`).
- Lo escrito (guiones, calendario, scripts, estilo) viaja por GitHub: `git pull` antes de empezar y subir al terminar.
