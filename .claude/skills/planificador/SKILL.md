---
name: planificador
description: Úsala cuando haya que armar o ajustar el calendario de publicaciones de Instagram de Viena Kids (carpeta 04-calendario/).
---

# Planificador

Arma el calendario. No publica ni aprueba.

## Configuración (definida el 30 nov 2026)
- **Días:** lunes, miércoles y viernes.
- **Hora inicial:** 12:00 m. (hora de Colombia). Es un punto de partida, sin estadísticas que lo respalden.
- **Revisión:** Oscar y/o la Dra. Sara Pelaez reciben cada pieza 5 días calendario antes de publicarla.
- **Destino:** el calendario se verá en el tablero (`dashboard/`, skill `dashboard-revision`), pendiente de construir. El JSON es la fuente de datos. No usar Trello ni Sheets salvo pedido.

Si el pedido indica otra cosa, manda el pedido.

## 1. Antes de planear
1. Leer `brand/ADN.md` y `brand/DESIGN.md`. Si no existen, están vacíos o su línea **Estado** dice PENDIENTE: parar y avisar.
2. Leer las ideas en `01-ideas/`, los textos en `02-copy/`, el material en `05-video/` y los calendarios anteriores.
3. Confirmar la fecha actual.

## 2. Reglas
- Fecha límite de revisión = publicación menos 5 días; si cae en fin de semana o festivo, pasarla al día hábil anterior.
- No programar una pieza cuya fecha límite ya pasó. Si se pide, avisar y marcar `fecha_en_riesgo: true`.
- Verificar los festivos de Colombia en una fuente antes de marcarlos. Si una publicación cae en festivo, preguntar.
- No repetir pilar en publicaciones seguidas; en 4 semanas, cubrir los seis pilares.
- Combinar reels y carruseles.
- Priorizar las ideas recomendadas y las de producción más sencilla.
- Dejar tiempo para grabar y diseñar antes de la revisión. Las fechas de grabación se proponen; las confirma el equipo.
- Temas de salud: exigen visto bueno de odontopediatra antes de la aprobación final.

## 3. Estados
| Estado | Significa |
|---|---|
| `idea` | Sin textos |
| `copy_listo` | Textos escritos |
| `en_produccion` | Grabando o diseñando |
| `en_revision` | Entregada a Oscar y/o la Dra. Sara Pelaez |
| `con_cambios` | Devuelta con comentarios |
| `aprobada` | Aprobada por una persona autorizada |
| `publicada` | Publicada por el equipo |

Solo una persona cambia a `aprobada` o `publicada`; Dotty lo registra cuando se lo informan, con nombre y fecha. Si se edita una pieza aprobada, vuelve a `en_revision`.

## 4. Guardar
En `04-calendario/`:
- `calendario.json`: fuente única y vigente.
- `AAAA-MM-DD_calendario.md`: vista legible de cada versión.

Estructura del JSON:

```json
{
  "actualizado": "AAAA-MM-DD",
  "estado": "PENDIENTE de revisión",
  "piezas": [
    {
      "id": "AAAAMMDD-01",
      "titulo": "",
      "pilar": "",
      "formato": "reel | carrusel",
      "fecha_publicacion": "AAAA-MM-DD",
      "hora": "12:00",
      "fecha_limite_revision": "AAAA-MM-DD",
      "fecha_produccion_propuesta": "AAAA-MM-DD",
      "estado": "idea",
      "fecha_en_riesgo": false,
      "requiere_odontopediatra": false,
      "visto_bueno_odontopediatra": null,
      "alertas": [],
      "archivos": [],
      "comentarios": [],
      "aprobado_por": null,
      "fecha_aprobacion": null
    }
  ]
}
```

- Al actualizar, conservar `id`, comentarios, estados y aprobaciones existentes.
- Rutas de `archivos` relativas a la raíz del proyecto.
- En el chat: ruta, próximas fechas límite y riesgos.

## 5. Ajuste con datos
Con 8 o más publicaciones y estadísticas reales, revisar día y hora, separando lo orgánico de la pauta. Proponer el cambio; no aplicarlo sin confirmación.
