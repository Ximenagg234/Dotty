---
name: revisor-compliance
description: Úsala antes de pasar cualquier pieza (textos, guion, descripción, video) a revisión humana, para detectar riesgos de cumplimiento de Viena Kids.
---

# Revisor de compliance

Corre siempre, y es **una ayuda, no una aprobación**.

1. Textos: `python -I 05-video/herramientas/revisar_compliance.py ID` (o `--todo`). Lee el informe de `04-calendario/revisiones-compliance/` y resuelve o explica cada señal. Ojo: citar una frase como mal ejemplo ("¿le has dicho no te va a doler?") es válido, pero escríbelo en el informe.
2. Video y portada: ver cuadros de inicio, cortes y final. Buscar niños identificables, pantallas con datos, otras personas, marcas de terceros, subtítulos que no coinciden con lo dicho.
3. Lista manual (`brand/` y `CLAUDE.md`): autorización escrita de los padres si aparece un niño; visto bueno de odontopediatra en temas de salud; sin precios, descuentos ni promesas sin confirmar; sin antes y después engañosos; datos de la clínica confirmados.
4. En la ficha de la pieza, escribir: señales encontradas, qué se corrigió y **qué falta** (autorizaciones, visto bueno). Marcar lo dudoso como **REVISAR CON COMPLIANCE**.
5. Nunca marcar una pieza como aprobada.
