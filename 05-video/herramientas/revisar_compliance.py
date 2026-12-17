"""Revisión automática de textos antes de pasar una pieza a revisión humana.
Busca promesas clínicas, precios o descuentos, comparaciones, antes y después, teléfonos distintos
al oficial y otras señales. NO aprueba nada: solo marca para que una persona decida.

Uso (desde la carpeta del proyecto):
  python -I 05-video/herramientas/revisar_compliance.py ID            # una pieza, ej. 20261130-05
  python -I 05-video/herramientas/revisar_compliance.py archivo.md    # un archivo
  python -I 05-video/herramientas/revisar_compliance.py --todo        # todos los textos de 02-copy
Guarda el informe en 04-calendario/revisiones-compliance/."""
import datetime as dt
import pathlib
import re
import sys

R = pathlib.Path(__file__).resolve().parents[2]
OFICIAL = "3125340795"

REGLAS = [
    ("Promesa clínica", r"\b(garantiz\w*|sin dolor|no (te )?(va a )?(duel|dol)\w*|indoloro\w*|100 ?%|cura\w*|eliminar\w* (las )?caries|previene\w* (todas|toda))\b"),
    ("Precio, descuento u oferta", r"(\$\s?\d|\bCOP\b|\bdescuento\w*|\bpromoci[oó]n\w*|\boferta\w*|\bgratis\b|\bbarato\w*|\b\d+ ?% de descuento|\bcuota\w*)"),
    ("Comparación o superlativo", r"\b(el mejor|la mejor|los mejores|las mejores|n[uú]mero 1|l[ií]der|mejor que|m[aá]s barat\w*|[uú]nic[oa]s? en)\b"),
    ("Antes y después", r"\b(antes y despu[eé]s|antes/despu[eé]s|transformaci[oó]n)\b"),
    ("Posible dato de paciente o niño", r"\b(mi hij[oa]|su hij[oa] se llama|el ni[ñn]o [A-ZÁÉÍÓÚ]\w+|la ni[ñn]a [A-ZÁÉÍÓÚ]\w+|historia cl[ií]nica|c[eé]dula|tarjeta de identidad)\b"),
    ("Afirmación de salud con cifra o dato", r"\b(\d+ ?% de los ni[ñn]os|seg[uú]n estudios|est[aá] comprobado|cient[ií]ficamente)\b"),
    ("Urgencia o presión", r"\b([uú]ltimos cupos|solo hoy|no te lo pierdas|aprovecha ya|por tiempo limitado)\b"),
]
TEL = re.compile(r"(?<!\d)(?:\+?57[\s-]?)?(3\d{2})[\s-]?(\d{3})[\s-]?(\d{2})[\s-]?(\d{2})(?!\d)")


def revisar(ruta):
    hallazgos = []
    marcas = 0
    for n, linea in enumerate(ruta.read_text(encoding="utf-8").splitlines(), 1):
        if "REVISAR CON COMPLIANCE" in linea:
            marcas += 1
        for nombre, patron in REGLAS:
            for m in re.finditer(patron, linea, re.I):
                hallazgos.append((n, nombre, m.group(0), linea.strip()[:160]))
        for m in TEL.finditer(linea):
            if "".join(m.groups()) != OFICIAL:
                hallazgos.append((n, "Teléfono distinto al oficial", m.group(0), linea.strip()[:160]))
    return hallazgos, marcas


def archivos(arg):
    if arg == "--todo":
        return sorted((R / "02-copy").rglob("*.md"))
    p = pathlib.Path(arg)
    if p.exists():
        return [p]
    return sorted(f for f in (R / "02-copy").rglob("*.md") if f"_{arg}_" in f.name)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    fs = archivos(sys.argv[1])
    if not fs:
        sys.exit("No encontré textos para " + sys.argv[1])
    hoy = dt.date.today().isoformat()
    out = [f"# Revisión automática de compliance - {hoy}", "",
           "Estado: **PENDIENTE de revisión humana**. Es una ayuda, no una aprobación: una persona decide.", ""]
    total = 0
    for f in fs:
        h, marcas = revisar(f)
        total += len(h)
        rel = f.relative_to(R).as_posix() if R in f.parents else str(f)
        out.append(f"## {rel}")
        out.append(f"- Marcas \"REVISAR CON COMPLIANCE\" ya escritas: {marcas}")
        if not h:
            out.append("- Sin señales automáticas. Falta igual la lectura humana, el visto bueno de odontopediatra en temas de salud y la autorización de imagen.")
        for n, nombre, texto, linea in h:
            out.append(f"- **{nombre}**, línea {n}: «{texto}» → {linea}")
        out.append("")
    out += ["## Siempre falta (no lo ve un programa)",
            "- Autorización escrita de los padres si aparece un niño.",
            "- Visto bueno de odontopediatra en todo lo de salud.",
            "- Confirmación de precios, horarios y datos de la clínica.", ""]
    d = R / "04-calendario/revisiones-compliance"
    d.mkdir(parents=True, exist_ok=True)
    nombre = "todo" if sys.argv[1] == "--todo" else re.sub(r"[^\w-]+", "-", pathlib.Path(sys.argv[1]).stem)
    salida = d / f"{hoy}_{nombre}.md"
    salida.write_text("\n".join(out), encoding="utf-8", newline="\n")
    print(f"{len(fs)} archivos, {total} señales. Informe: {salida.relative_to(R).as_posix()}")


main()
