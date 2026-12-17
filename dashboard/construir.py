"""Genera 04-calendario/calendario.json (si no existe), dashboard/datos.json
e inserta los datos en dashboard/index.html. Uso: python dashboard/construir.py"""
import datetime as dt
import json
import pathlib
import re

R = pathlib.Path(__file__).resolve().parent.parent
HOY = "2026-12-04"
FESTIVOS = {"2026-12-08", "2026-12-25", "2027-01-01", "2027-01-11"}
PLAN = [("01", "2026-12-14"), ("03", "2026-12-16"), ("05", "2026-12-18"), ("04", "2026-12-21"),
        ("11", "2026-12-23"), ("07", "2026-12-28"), ("09", "2026-12-30"), ("06", "2027-01-04"),
        ("02", "2027-01-06"), ("10", "2027-01-08"), ("08", "2027-01-13"), ("12", "2027-01-15")]
SALUD = {"03", "04", "05", "06", "07", "10"}


def leer(p):
    return p.read_text(encoding="utf-8")


def escribir(p, t):
    p.write_text(t, encoding="utf-8", newline="\n")


def limite(fecha):
    d = dt.date.fromisoformat(fecha) - dt.timedelta(days=5)
    while d.weekday() > 4 or d.isoformat() in FESTIVOS:
        d -= dt.timedelta(days=1)
    return d.isoformat()


# Lee todas las tandas de ideas (01-ideas/AAAA-MM-DD_ideas.md, y -2 si hay dos el mismo día)
puntos, ideas = {}, {}
for archivo in sorted((R / "01-ideas").glob("*_ideas*.md")):
    ideas_md = leer(archivo)
    for linea in ideas_md.splitlines():
        if re.match(r"\| \d{8}-\d+ ", linea):
            c = [x.strip().strip("*") for x in linea.strip("|").split("|")]
            puntos[c[0]] = {"comunidad": int(c[4]), "marca": int(c[5]), "facilidad": int(c[6]), "total": int(c[7])}
    for bloque in re.split(r"(?m)^### ", ideas_md)[1:]:
        cab, cuerpo = bloque.split("\n", 1)
        pa = re.search(r"\*\*Pilar / audiencia / formato:\*\*\s*(.+)", cuerpo)
        if not re.match(r"\d{8}-\d+ ·", cab) or not pa:
            continue
        iid, titulo = [x.strip() for x in cab.split("·", 1)]

        def campo(nombre):
            m = re.search(r"\*\*" + nombre + r":\*\*\s*(.+?)(?=\s*\*\*[^*]+:\*\*|\n- |\n\n|\Z)", cuerpo, re.S)
            return m.group(1).replace("**", "").strip() if m else ""

        pilar, audiencia, formato = [x.strip(" .") for x in pa.group(1).split("·")]
        alertas = re.search(r"\*\*Alertas:\*\*\s*(.+)", cuerpo)
        ideas[iid] = {"id": iid, "titulo": titulo, "pilar": pilar, "audiencia": audiencia,
                      "formato": "reel" if "reel" in formato else "carrusel",
                      "gancho": campo("Gancho").strip('"'), "desarrollo": campo("Desarrollo"),
                      "llamado": campo("Llamado").strip('"'),
                      "alertas": alertas.group(1).replace("**", "") if alertas else "",
                      "puntos": puntos[iid]}

ruta_cal = R / "04-calendario/calendario.json"
if ruta_cal.exists():
    cal = json.loads(leer(ruta_cal))
else:
    piezas = []
    for n, fecha in PLAN:
        i = ideas["20261130-" + n]
        archivos = sorted(p.relative_to(R).as_posix() for p in (R / "02-copy").rglob(f"*_{i['id']}_*.md"))
        lim = limite(fecha)
        piezas.append({"id": i["id"], "titulo": i["titulo"], "pilar": i["pilar"], "formato": i["formato"],
                       "fecha_publicacion": fecha, "hora": "12:00", "fecha_limite_revision": lim,
                       "fecha_produccion_propuesta": None, "estado": "copy_listo" if archivos else "idea",
                       "fecha_en_riesgo": lim < HOY, "requiere_odontopediatra": n in SALUD,
                       "visto_bueno_odontopediatra": None, "alertas": [i["alertas"]] if i["alertas"] else [],
                       "archivos": archivos, "comentarios": [], "aprobado_por": None, "fecha_aprobacion": None})
    cal = {"actualizado": HOY, "estado": "PENDIENTE de revisión", "piezas": piezas}
    escribir(ruta_cal, json.dumps(cal, ensure_ascii=False, indent=2) + "\n")
    filas = "\n".join(f"| {p['fecha_publicacion']} 12:00 | {p['titulo']} | {p['pilar']} | {p['formato']} | {p['estado']} | {p['fecha_limite_revision']} |" for p in piezas)
    escribir(R / f"04-calendario/{HOY}_calendario.md",
             "# Calendario borrador\n\nEstado: PENDIENTE de revisión.\n\n| Publicación | Pieza | Pilar | Formato | Estado | Revisar a más tardar |\n|---|---|---|---|---|---|\n"
             + filas + "\n\nSe saltaron el 25 de diciembre, el 1 y el 11 de enero como festivos: **confirmar en una fuente oficial**.\n")

import shutil


def estructurar(p):
    t = {"escenas": [], "laminas": [], "hooks": [], "porque": "", "portada": "", "descripcion": "", "cta": "", "alternativa": "", "revisar": ""}
    for ruta in p["archivos"]:
        tipo, s = ruta.split("/")[1], leer(R / ruta)
        if tipo == "guiones":
            for clase, destino in (("Escena", "escenas"), ("Lámina", "laminas")):
                for m in re.finditer(r"(?ms)^### " + clase + r" \d+ · (.+?)\n(.*?)(?=^### |^## |^\*\*|^Palabras|\Z)", s):
                    campos = {k: v.strip() for k, v in re.findall(r"(?m)^- \*\*([^:]+):\*\* (.+)$", m[2])}
                    t[destino].append({"titulo": m[1].strip(), **campos})
            m = re.search(r"\*\*Portada:\*\* (.+)", s)
            t["portada"] = m[1] if m else ""
            m = re.search(r"(?s)## Requiere revisión de odontopediatra\n(.+)", s)
            if m:
                filas = [l for l in m[1].strip().splitlines() if not l.startswith(("|---", "| Afirmación"))]
                t["revisar"] = "\n".join(l.strip("| ").replace(" | ", " — Fuente: ") for l in filas)
        elif tipo == "hooks":
            for m in re.finditer(r"(?m)^### Opción \d · ([^·\n]+?)( · Recomendada)?\n(.+)$", s):
                t["hooks"].append({"tipo": m[1].strip(), "texto": m[3], "recomendada": bool(m[2])})
            m = re.search(r"\*\*Por qué la recomendada:\*\* (.+)", s)
            t["porque"] = m[1] if m else ""
        elif tipo == "descripciones":
            cuerpo = s.split("\n---")[0]
            t["descripcion"] = "\n".join(l for l in cuerpo.splitlines() if not l.startswith(("# ", "Estado:"))).strip()
    return t


media = R / "dashboard/media"
media.mkdir(exist_ok=True)
for p in cal["piezas"]:
    p["textos"] = estructurar(p)
    p["idea"] = ideas.get(p["id"])
    p["media"] = {}
    for f in sorted((R / "05-video/terminados").glob(f"*_{p['id']}_*")):
        clave = "video" if f.suffix == ".mp4" else "portada" if f.name.endswith("_portada.png") else None
        if clave:
            shutil.copy(f, media / f.name)
            p["media"][clave] = "media/" + f.name
    d = next((R / "05-video/originales").glob(p["id"] + "_*"), None)
    g = next((R / "05-video/guias-grabacion").glob(p["id"] + "_*_guia.md"), None)
    p["guia"] = leer(g) if g else ""
    p["carpeta"] = d.relative_to(R).as_posix() if d else ""
    p["clips"] = len([f for f in d.iterdir() if f.suffix.lower() in (".mp4", ".mov")]) if d else 0

for f in (R / "brand/luma-estudio/muestras").glob("[!_]*"):
    shutil.copy(f, media / f.name)
luma = [
    {"id": "luma-video-01", "titulo": "Luma te presenta la sede", "formato": "reel", "media": {"video": "media/video-luma.mp4", "portada": "media/video-luma-portada.png"},
     "descripcion": "¡Hola! Soy Luma ✨ Ven a descubrir conmigo nuestro rincón para explorar.\n\n#vienakids #odontopediatriamedellin"},
    {"id": "luma-post-01", "titulo": "¡Hola! Soy Luma", "formato": "post", "media": {"portada": "media/post-hola-luma.png"},
     "descripcion": "Te presentamos a Luma 💜 Viene a descubrir contigo la magia de Viena Kids.\n\n#vienakids #eltesoromedellin"},
    {"id": "luma-post-02", "titulo": "Vamos a tu ritmo", "formato": "post", "media": {"portada": "media/post-a-tu-ritmo.png"},
     "descripcion": "Cada niño descubre el consultorio a su manera 🌈 Comparte esta imagen con otra familia.\n\n#vienakids #odontopediatria"},
]
datos = {"actualizado": cal["actualizado"], "piezas": cal["piezas"], "ideas": list(ideas.values()), "luma": luma}
texto = json.dumps(datos, ensure_ascii=False)
escribir(R / "dashboard/datos.json", texto + "\n")
html = leer(R / "dashboard/plantilla.html")
seguro = texto.replace("<", "\\u003c")
html, n = re.subn(r'(<script type="application/json" id="datos">).*?(</script>)',
                  lambda m: m.group(1) + seguro + m.group(2), html, flags=re.S)
assert n == 1
escribir(R / "dashboard/index.html", html)
print(len(cal["piezas"]), "piezas;", len(ideas), "ideas")
for p in cal["piezas"]:
    print(p["fecha_publicacion"], p["fecha_limite_revision"], p["id"][-2:], p["estado"], len(p["textos"]["escenas"]), len(p["textos"]["laminas"]), len(p["textos"]["hooks"]))
