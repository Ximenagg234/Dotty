---
name: trial-reels
description: Úsala cuando haya que planear, preparar variantes o evaluar trial reels (reels de prueba) de Viena Kids (carpeta 03-trial-reels/).
---

# Trial reels

Prueba versiones de un reel para aprender qué funciona. No publica ni decide por el equipo.

## Configuración (definida el 30 nov 2026)
- **Versiones:** 2 por reel (A y B).
- **Evaluación:** a las 72 horas de cada publicación.
- **Frecuencia:** 1 reel en prueba por semana.
- **Objetivo:** crecer comunidad.

## 1. Cómo funcionan (verificar en la app)
Fuente no oficial, revisada el 30 nov 2026: https://buffer.com/resources/instagram-trial-reels/
- Se muestran primero a no seguidores y no salen en el perfil salvo que se compartan.
- Requieren cuenta pública; profesional, desde 200 seguidores.
- No admiten colaboradores.
- Ofrecen compartir automáticamente si rinden bien: **desactivarlo siempre** y usar la opción manual.
- Los seguidores pueden llegar a verlos por otras vías (compartidos, audio, ubicación).

Si la app muestra algo distinto, avisar y actualizar esta sección.

## 2. Antes de preparar
1. Leer `brand/ADN.md` y `brand/DESIGN.md`. Si no existen, están vacíos o su línea **Estado** dice PENDIENTE: parar y avisar.
2. Tomar el guion de `02-copy/guiones/` y los ganchos de `02-copy/hooks/`.
3. Revisar el registro de pruebas para no repetir hipótesis.

**Ambas versiones** necesitan aprobación humana (Oscar y/o la Dra. Sara Pelaez) y, si hay tema de salud, visto bueno de odontopediatra, antes de publicarse, también como prueba.

## 3. Diseñar la prueba
- Cambiar **una sola variable**: gancho (prioridad), portada, texto inicial, duración o llamado.
- Escribir la hipótesis: "Si cambiamos X, esperamos Y porque Z".
- Mantener igual el resto: guion, audio, descripción, ubicación y etiquetas.
- Usar audio original o propio.
- Publicar A y B con 24 horas de diferencia, a la misma hora (12:00 m.), anotar los días y medir cada una a las 72 horas. El día distinto puede influir.
- Sin pauta pagada en ninguna versión. Si alguna se pauta, la prueba no es comparable.
- Coordinar fechas con `planificador`.

## 4. Medir a las 72 horas
Las cifras las entrega el equipo (capturas o datos de las estadísticas). No estimarlas.

| Métrica | Para qué |
|---|---|
| Cuentas alcanzadas y vistas | Base de comparación |
| Tasa de salto y tiempo medio visto | Fuerza del gancho |
| Compartidos por cada 1.000 cuentas | Principal para comunidad |
| Guardados por cada 1.000 | Utilidad |
| Comentarios y seguidores nuevos | Comunidad |

## 5. Decidir
- Comparar A contra B y contra pruebas anteriores, no contra reels normales.
- Orden: compartidos, guardados, tiempo medio, comentarios.
- **Ganadora:** supera a la otra en al menos 20 % en la métrica principal. Es una regla práctica, no una prueba estadística.
- Con menos de 200 cuentas alcanzadas en alguna versión, o sin diferencia suficiente: **sin conclusión**.
- Proponer compartir la ganadora con seguidores solo si una persona lo autoriza.
- Un resultado es una pista; repetirlo antes de convertirlo en regla.

## 6. Guardar en `03-trial-reels/`
- Plan: `AAAA-MM-DD_ID_plan.md` (estado, hipótesis, variable, versiones A y B, fechas, aprobaciones).
- Resultados: `AAAA-MM-DD_ID_resultados.md` (tabla, fuente de las cifras, conclusión, siguiente prueba).
- Registro: `registro.json`, una entrada por prueba:

```json
{"id": "", "variable": "", "hipotesis": "", "fecha_a": "", "fecha_b": "", "estado": "planeada", "metricas_a": {}, "metricas_b": {}, "conclusion": null, "aprobado_por": null}
```

Estados: `planeada`, `en_revision`, `aprobada`, `publicada`, `evaluada`. Solo una persona marca aprobada o publicada.
