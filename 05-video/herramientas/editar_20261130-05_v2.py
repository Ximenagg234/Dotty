"""Reel 20261130-05 Frases que pueden asustar sin querer. v2: fondo desenfocado con IA, elementos infantiles, música CC0 y portada con anticipo.
Uso: python -I editar_20261130-05_v2.py CARPETA_TRABAJO [muestra]"""
import math, pathlib, subprocess, sys, time, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont
import onnxruntime as ort

V = pathlib.Path(__file__).resolve().parents[1]
O = V / "originales/20261130-05_frases-que-asustan/preparados"
W = pathlib.Path(sys.argv[1]); T = W / "v06"; T.mkdir(parents=True, exist_ok=True)
SAL = V / "terminados"; BASE = "2026-12-09_20261130-05_frases-que-asustan_v2"
LOGO = V.parent / "brand/inspiracion/marca/logo.png"
EDGE = next(p for p in [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
                        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
                        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"] if pathlib.Path(p).exists())
FPS, AN, AL = 30, 1080, 1920
GRADO = "scale=1080:1920,eq=brightness=0.06:contrast=0.95:saturation=0.99:gamma=1.07,colorbalance=rm=0.025:gm=-0.025:bm=0.055:rh=0.01:gh=-0.015:bh=0.045:bs=0.05,vignette=PI/14"
def ff(*a): subprocess.run(["ffmpeg", "-y", "-v", "error", *map(str, a)], check=True, timeout=900)

# ---------- textos y elementos de interfaz ----------
CSS = """<link href="https://fonts.googleapis.com/css2?family=Inter:wght@500;800&family=Pinyon+Script&family=Caveat:wght@600&display=swap" rel="stylesheet">
<style>*{margin:0;padding:0;box-sizing:border-box}html,body{background:transparent;overflow:hidden}body{width:1080px;height:800px;display:flex;align-items:center;justify-content:center}
#s{display:inline-block;white-space:nowrap;padding:44px;line-height:1.1}
.g{font:800 92px Inter;letter-spacing:-4px;color:#fff;text-shadow:0 3px 24px rgba(60,40,70,.65)}
.G{font:800 134px Inter;letter-spacing:-7px;color:#fff;text-shadow:0 3px 26px rgba(60,40,70,.65)}
.X{font:800 215px Inter;letter-spacing:-12px;color:#fff;text-shadow:0 6px 40px rgba(60,40,70,.4)}
.s{font:400 138px 'Pinyon Script';color:#FFEE80;text-shadow:0 0 3px rgba(90,60,40,.9),0 3px 16px rgba(60,40,70,.75)}
.m{font:500 52px Inter;color:#fff;text-shadow:0 2px 14px rgba(60,40,70,.75)}
.sd{font:400 150px 'Pinyon Script';color:#5B3FA8;text-shadow:0 0 14px #fff,0 0 6px #fff}
.h{font:600 78px Caveat;color:#FFEE80;text-shadow:0 2px 12px rgba(60,40,70,.8);text-align:center}
.ui{background:rgba(255,255,255,.97);border-radius:28px;box-shadow:0 16px 36px rgba(40,20,50,.28);font:500 50px Inter;color:#222}
.nota{width:720px;padding:30px 42px!important;white-space:normal!important}.nota b{display:block;color:#E0A800;font:500 40px Inter;margin-bottom:14px}
.pill{border-radius:60px;padding:24px 48px!important}</style>"""
_c = {}
def tx(html, clase):
    k = (html, clase)
    if k in _c: return _c[k]
    n = len(_c); h = T / f"t{n}.html"; s = T / f"t{n}.png"; s.unlink(missing_ok=True)
    margen = "style='margin:44px'" if "ui" in clase else ""
    h.write_text(f"<!DOCTYPE html><meta charset='utf-8'>{CSS}<div {margen}><div id='s' class='{clase}'>{html}</div></div>", encoding="utf-8")
    for _ in range(3):
        subprocess.run([EDGE, "--headless=new", "--disable-gpu", f"--user-data-dir={T/'e'}", "--window-size=1080,800", "--hide-scrollbars",
                        "--virtual-time-budget=9000", "--default-background-color=00000000", f"--screenshot={s}", h.as_uri()], check=True, capture_output=True, timeout=90)
        for _ in range(40):
            if s.exists() and s.stat().st_size: break
            time.sleep(.5)
        if s.exists(): break
    time.sleep(.2); im = Image.open(s).convert("RGBA"); im = im.crop(im.getbbox()); _c[k] = im; return im
flecha = lambda d: f"<svg width='260' height='170' fill='none' stroke='#FFEE80' stroke-width='7' stroke-linecap='round'>{d}</svg>"
F_DER = flecha("<path d='M15 15C25 120 130 150 235 100'/><path d='M195 88l42 10-20 38'/>")
F_IZQ = flecha("<path d='M245 15C235 120 130 150 25 100'/><path d='M65 88l-42 10 20 38'/>")

# ---------- elementos y animación ----------
ELEM = V / "elementos"
def pegatina(nombre, px):
    im = Image.open(ELEM / f"{nombre}.png").convert("RGBA").resize((px, px), Image.LANCZOS)
    base = Image.new("RGBA", (px + 60, px + 60)); sombra = Image.new("RGBA", base.size)
    sombra.paste((60, 40, 80, 255), (30, 42), im.getchannel("A").point(lambda v: v * 90 // 255))
    base.alpha_composite(sombra.filter(ImageFilter.GaussianBlur(12))); base.alpha_composite(im, (30, 30)); return base
def S_(nombre, px, x, y, a, b, rot=0, flota=14):
    return dict(im=pegatina(nombre, px), x=x, y=y, a=a, b=b, anim="pop", rot=rot, flota=flota)
def numero(n, x, y, a, b, color):
    im = Image.new("RGBA", (170, 170)); d = ImageDraw.Draw(im)
    d.ellipse([10, 10, 160, 160], fill=color, outline=(255, 255, 255, 255), width=9)
    f = ImageFont.truetype(next(f for f in ["C:/Windows/Fonts/segoeuib.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf"] if pathlib.Path(f).exists()), 90); d.text((85, 80), str(n), font=f, fill=(255, 255, 255, 255), anchor="mm")
    return dict(im=im, x=x, y=y, a=a, b=b, anim="pop", flota=10)
def E(im, x, y, a, b, anim="foco", **k): return dict(im=im, x=x, y=y, a=a, b=b, anim=anim, **k)
def componer(cv, im, x, y):
    x0, y0 = max(x, 0), max(y, 0); x1, y1 = min(x + im.width, cv.width), min(y + im.height, cv.height)
    if x1 > x0 and y1 > y0: cv.alpha_composite(im, (x0, y0), (x0 - x, y0 - y, x1 - x, y1 - y))
def suave(x): x = min(max(x, 0), 1); return 1 - (1 - x) ** 3
def poner(cv, e, t):
    if not e["a"] <= t < e["b"]: return
    im = e["im"](t - e["a"]) if callable(e["im"]) else e["im"]
    u = t - e["a"]; an = e["anim"]; dx = dy = 0; alfa = min(1, (e["b"] - t) / .1)
    if an == "escribe":      # aparece de izquierda a derecha, con borde desenfocado
        p = min(u / e.get("dur", .45), 1)
        if p < 1:
            borde = int(-90 + (im.width + 180) * p)
            rampa = np.clip((borde - np.arange(im.width)) / 90 + .5, 0, 1)
            a = (np.asarray(im.getchannel("A"), np.float32) * rampa).astype(np.uint8)
            nit = im.copy(); nit.putalpha(Image.fromarray(a))
            im = Image.blend(nit.filter(ImageFilter.GaussianBlur(7)), nit, p)
    elif an == "foco":       # entra desenfocado
        p = suave(u / .3)
        if p < 1: im = im.filter(ImageFilter.GaussianBlur(16 * (1 - p))); alfa *= p
        dy = (1 - p) * 26
    elif an == "pop":        # salta con rebote y se balancea
        p = min(u / .45, 1); esc = max(.05, 1 + 2.7 * (p - 1) ** 3 + 1.7 * (p - 1) ** 2)
        im = im.resize((max(1, int(im.width * esc)), max(1, int(im.height * esc))), Image.BICUBIC)
        im = im.rotate(6 * math.sin(u * 3.1), Image.BICUBIC, expand=True)
    elif an == "sube":
        p = suave(u / .35); dy = (1 - p) * 120; alfa *= p
    elif an == "entra":
        p = suave(u / .4); dx = (1 - p) * 500; alfa *= p
    if e.get("rot"): im = im.rotate(e["rot"], Image.BICUBIC, expand=True)
    dy += e.get("flota", 0) * math.sin(u * 2.4)
    if alfa < .99:
        im = im.copy(); im.putalpha(im.getchannel("A").point(lambda v: int(v * max(alfa, 0))))
    componer(cv, im, int(e["x"] + dx - im.width / 2), int(e["y"] + dy - im.height / 2))
def zoom(im, z, cy=.2):
    if z <= 1.001: return im
    w, h = AN / z, AL / z; x = (AN - w) / 2; y = (AL - h) * cy
    return im.resize((AN, AL), Image.BICUBIC, box=(x, y, x + w, y + h))

def cuadros(clip, ini, dur, carpeta, extra=""):
    d = T / carpeta; d.mkdir(exist_ok=True)
    ff("-ss", ini, "-t", dur, "-i", O / (clip + ".mp4"), "-vf", "fps=30," + GRADO + extra, d / "%04d.png")
    return sorted(d.glob("*.png"))
def tarjeta(fs, ancho):  # foto en movimiento, tomada de los propios clips
    ims = []
    for f in fs:
        im = Image.open(f).convert("RGBA"); im = im.resize((ancho, int(im.height * ancho / im.width)), Image.LANCZOS)
        base = Image.new("RGBA", (ancho + 80, im.height + 80)); s = Image.new("RGBA", base.size)
        ImageDraw.Draw(s).rounded_rectangle([40, 52, 40 + ancho, 52 + im.height], 18, fill=(40, 20, 50, 110))
        base.alpha_composite(s.filter(ImageFilter.GaussianBlur(20)))
        m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, im.width - 1, im.height - 1], 18, fill=255)
        base.paste(im, (40, 40), m); ims.append(base)
    return lambda u: ims[min(int(u * FPS), len(ims) - 1)]

def C(h, c, x, y, a, b, anim="foco", **k): return E(tx(h, c), x, y, a, b, anim, **k)
def nota(texto, a, b, y=1420):
    pasos = [tx(f"<b>&lsaquo; Notas</b>&#9675;&nbsp; {texto[:i]}<span style='color:#E0A800'>|</span><span style='visibility:hidden'>{texto[i:]}</span>", "ui nota")
             for i in sorted({round(len(texto) * k / 6) for k in range(7)})]
    return E(lambda u: pasos[min(int(u / .1), len(pasos) - 1)], 540, y, a, b, "sube")

# ---------- escenas (tiempos relativos a cada recorte) ----------
LILA, ROSA, AMAR = (150, 135, 215, 255), (240, 140, 175, 255), (240, 190, 70, 255)
ESC = [
 dict(clip="01_gancho", ini=0.0, d=2.6, golpes=[(0, 1.0), (1.6, 1.1)], entra="foco",
      detras=[S_("sparkles", 190, 140, 720, .7, 2.6, -8), S_("fearful_face", 230, 910, 760, 1.75, 2.6, 10)],
      delante=[C("¿le has dicho", "m", 540, 190, .02, 2.6, "escribe", dur=.3),
               C("“tranquilo”", "G", 540, 310, .6, 2.6),
               C("no te va a doler?", "s", 560, 440, 1.62, 2.6, "escribe")]),
 dict(clip="02_amor", ini=0.0, d=4.75, golpes=[(0, 1.0), (1.32, 1.1), (3.08, 1.0)], entra="zoom",
      detras=[S_("red_heart", 220, 170, 730, .6, 1.3, -12), S_("red_heart", 130, 920, 880, .8, 1.3, 14),
              S_("thought_balloon", 330, 880, 700, 3.2, 4.75, 0), S_("fearful_face", 120, 885, 672, 3.9, 4.75, 0)],
      delante=[C("lo dices", "g", 540, 210, .05, 1.3, "escribe", dur=.3), C("con amor", "s", 590, 340, .5, 1.3, "escribe"),
               C("pero al mencionar", "m", 540, 220, 1.32, 3.08, "escribe"), C("el dolor", "G", 540, 340, 2.28, 3.08),
               E(tx("Tranquilo, no te va a doler &#129401;", "ui pill"), 540, 1520, 1.45, 3.08, "sube"),
               C("puede empezar a", "g", 540, 230, 3.1, 4.75, "escribe", dur=.5), C("imaginarlo", "s", 580, 370, 3.9, 4.75, "escribe")]),
 dict(clip="03_prueba", ini=0.0, d=7.85, golpes=[(0, 1.08), (1.34, 1.0), (3.35, 1.0), (5.1, 1.0), (6.5, 1.08)], entra="barrido",
      collage=(3.35, 5.08),
      detras=[C("prueba", "X", 540, 690, .55, 1.32, "sube"),
              S_("magic_wand", 230, 150, 760, 1.5, 3.35, -10), S_("tooth", 240, 920, 800, 2.4, 3.35, 12),
              S_("rainbow", 380, 850, 650, 5.35, 6.5, 8), S_("sparkles", 170, 150, 780, 5.8, 6.5),
              S_("speech_balloon", 270, 900, 720, 6.9, 7.85, 6)],
      delante=[C("mejor", "g", 540, 300, .05, 1.32, "escribe", dur=.3),
               C("mejor", "G", 400, 230, 1.34, 3.35), C("di esto", "s", 700, 350, 1.5, 3.35, "escribe"),
               nota("Vamos a conocer a la doctora", 1.36, 3.35, 1460),
               C("ven, contemos", "G", 540, 230, 3.4, 5.08), C("tus dientes", "sd", 600, 360, 3.9, 5.08, "escribe"),
               numero(1, 170, 720, 3.7, 5.08, LILA), numero(2, 910, 690, 4.05, 5.08, ROSA), numero(3, 930, 1020, 4.4, 5.08, AMAR),
               S_("tooth", 270, 170, 1480, 3.5, 5.08, -12), S_("toothbrush", 250, 900, 1530, 4.1, 5.08, 10),
               C("cuéntaselo", "G", 540, 230, 5.1, 6.5), C("sin prisa", "s", 600, 355, 5.8, 6.5, "escribe"),
               C("y deja que", "g", 540, 230, 6.5, 7.85, "escribe", dur=.35), C("pregunte", "s", 590, 365, 7.0, 7.85, "escribe")]),
 dict(clip="04_cierre", ini=0.5, d=2.55, golpes=[(0, 1.0), (1.2, 1.1)], entra="zoom",
      detras=[S_("envelope_with_arrow", 250, 900, 760, .5, 2.55, 10), S_("red_heart", 160, 160, 780, .9, 2.55, -12),
              S_("sparkles", 150, 150, 1050, 1.4, 2.55)],
      delante=[C("envíaselo", "G", 540, 220, .15, 2.55), C("a quien acompañe", "s", 560, 350, .6, 2.55, "escribe"),
               C("al niño a las citas", "m", 540, 1430, 1.22, 2.55, "escribe"),
               E(tx("&#9993;&#65039;&nbsp; Enviar a un amigo", "ui pill"), 540, 1600, 1.0, 2.55, "sube")]),
]

# ---------- montaje ----------
opc = ort.SessionOptions(); opc.log_severity_level = 3
rvm = ort.InferenceSession(str(pathlib.Path.home() / ".dotty/tools/rvm/rvm_resnet50_fp32.onnx"), opc, providers=["CPUExecutionProvider"])
def nuevo_estado(): return [np.zeros((1, 1, 1, 1), np.float32)] * 4
def recortar(orig, estado):
    x = np.asarray(orig.convert("RGB"), np.float32).transpose(2, 0, 1)[None] / 255
    r = rvm.run(None, {"src": x, "r1i": estado[0], "r2i": estado[1], "r3i": estado[2], "r4i": estado[3], "downsample_ratio": np.array([.25], np.float32)})
    return np.clip(r[1][0, 0], 0, 1), r[2:6]
def fondo_suave(orig, a):
    """Desenfoca el fondo sin que el color de la persona se riegue alrededor."""
    rgb = np.asarray(orig.convert("RGB").resize((270, 480), Image.BILINEAR), np.float32)
    am = Image.fromarray((a * 255).astype(np.uint8)).resize((270, 480), Image.BILINEAR).filter(ImageFilter.MaxFilter(5))
    peso = 1 - np.asarray(am, np.float32) / 255
    def g(c, r): return np.asarray(Image.fromarray(np.clip(c, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32)
    def lleno(r):
        num = np.dstack([g(rgb[..., k] * peso, r) for k in range(3)]); den = g(peso * 255, r)[..., None] / 255
        return num / np.maximum(den, .02), den
    cerca, d1 = lleno(5); lejos, _ = lleno(30)
    m = np.clip(d1 * 3, 0, 1); b = cerca * m + lejos * (1 - m)
    b = b * .93 + np.array([248, 236, 250]) * .07
    return Image.fromarray(np.clip(b, 0, 255).astype(np.uint8)).resize((AN, AL), Image.BICUBIC).convert("RGBA")
def papel():
    """Fondo infantil para el momento collage: pastel con puntos, estrellas y trazos."""
    im = Image.new("RGBA", (AN, AL), (222, 214, 246, 255)); d = ImageDraw.Draw(im); r = np.random.default_rng(5)
    for y in range(40, AL, 90):
        for x in range(40 + (y // 90 % 2) * 45, AN, 90): d.ellipse([x - 7, y - 7, x + 7, y + 7], fill=(255, 255, 255, 150))
    d.ellipse([-260, 1250, 620, 2200], fill=(252, 214, 226, 255)); d.ellipse([620, 380, 1360, 1120], fill=(253, 232, 190, 255))
    return im
PAPEL = papel()
def componer_persona(cuadro, a, s, t):
    persona = cuadro.copy(); persona.putalpha(Image.fromarray((a * 255).astype(np.uint8)))
    col = s.get("collage")
    if col and col[0] <= t < col[1]:
        cv = PAPEL.copy()
        borde = persona.getchannel("A").point(lambda v: 255 if v > 110 else 0).resize((270, 480)).filter(ImageFilter.MaxFilter(7)).resize((AN, AL), Image.BICUBIC)
        blanco = Image.new("RGBA", (AN, AL), (255, 255, 255, 0)); blanco.putalpha(borde); cv.alpha_composite(blanco)
    else:
        cv = fondo_suave(cuadro, a)
    for e in s["detras"]: poner(cv, e, t)
    cv.alpha_composite(persona)
    return cv
def cuadro_final(orig, a, s, t):
    cv = componer_persona(orig, a, s, t)
    g0, z = [g for g in s["golpes"] if g[0] <= t][-1]
    cv = zoom(cv, z * 1.1 + .02 * (t - g0), .7)
    for e in s["delante"]: poner(cv, e, t)
    return cv

# portada: anticipa el tema (la frase que no y la frase que sí)
def portada():
    f = cuadros("04_cierre", 1.65, .1, "port")[0]
    orig = Image.open(f).convert("RGBA"); a, _ = recortar(orig, nuevo_estado())
    for _i in range(3): a, _ = recortar(orig, _)  if _i else recortar(orig, nuevo_estado())
    persona = orig.copy(); persona.putalpha(Image.fromarray((a * 255).astype(np.uint8)))
    cv = PAPEL.copy(); cv.alpha_composite(zoom(persona, 1.04, 1.0), (0, 90))
    no = tx("<s style='color:#9A3B3B;text-decoration-thickness:6px'><span style='color:#555'>“No te va a doler”</span></s> &#10060;", "ui pill")
    si = tx("“Contemos tus dientes” &#9989;", "ui pill")
    els = [C("antes de la cita", "g", 540, 330, 0, 9, "nada"), C("¿qué le dices?", "sd", 560, 470, 0, 9, "nada"),
           E(no, 520, 1370, 0, 9, "nada", rot=-4), E(si, 570, 1530, 0, 9, "nada", rot=3),
           dict(im=pegatina("tooth", 250), x=160, y=720, a=0, b=9, anim="nada", rot=-14),
           dict(im=pegatina("thought_balloon", 250), x=920, y=680, a=0, b=9, anim="nada"),
           dict(im=pegatina("fearful_face", 95), x=923, y=660, a=0, b=9, anim="nada"),
           dict(im=pegatina("sparkles", 160), x=930, y=1180, a=0, b=9, anim="nada")]
    for e in els: poner(cv, e, 1)
    cv.convert("RGB").save(SAL / (BASE + "_portada.png"))

if "muestra" in sys.argv:
    portada()
    hojas = [Image.open(SAL / (BASE + "_portada.png")).resize((360, 640))]
    for i, t in [(0, 2.3), (1, 1.0), (1, 4.4), (2, 2.9), (2, 4.6), (2, 6.2), (3, 2.0)]:
        s = ESC[i]; f = cuadros(s["clip"], s["ini"] + t, .1, f"m{i}_{int(t*10)}")[0]
        orig = Image.open(f).convert("RGBA"); est = nuevo_estado()
        for _ in range(4): a, est = recortar(orig, est)
        hojas.append(cuadro_final(orig, a, s, t).convert("RGB").resize((360, 640)))
    h = Image.new("RGB", (1440, 1280), "white")
    for k, im in enumerate(hojas): h.paste(im, ((k % 4) * 360, (k // 4) * 640))
    h.save(W / "muestra2.png"); print("muestra lista"); sys.exit()

portada()
salida = T / "cuadros"; salida.mkdir(exist_ok=True)
num = 0; eventos = []; reloj = 0.0; previo = None
def guardar(cv):
    global num, previo
    previo = cv; cv.convert("RGB").save(salida / f"{num:05d}.jpg", quality=94); num += 1
def transicion(cv, j, tipo):
    if j >= 7 or previo is None: return cv
    p = j / 7; k = 1 - p
    if tipo == "foco":
        return Image.blend(zoom(previo, 1 + .08 * p).filter(ImageFilter.GaussianBlur(22 * p)), cv.filter(ImageFilter.GaussianBlur(22 * k)), suave(p))
    if tipo == "zoom": return zoom(cv, 1 + .3 * k * k, .35).filter(ImageFilter.GaussianBlur(12 * k))
    a = np.asarray(cv, np.float32)
    return Image.fromarray((sum(np.roll(a, int(k * k * 420) + n * int(55 * k), axis=1) for n in range(6)) / 6).astype(np.uint8))

for i, s in enumerate(ESC):
    fs = cuadros(s["clip"], s["ini"], s["d"], f"s{i}")
    ant = previo; eventos.append((reloj, "aire"))
    eventos += [(reloj + e["a"], "toque") for e in s["delante"] + s["detras"] if e["a"] > .3]
    estado = nuevo_estado()
    for j, f in enumerate(fs):
        t = j / FPS; orig = Image.open(f).convert("RGBA")
        a, estado = recortar(orig, estado)
        cv = cuadro_final(orig, a, s, t)
        if i and j < 7: previo = ant
        cv = transicion(cv, j, s["entra"]) if i else cv
        guardar(cv)
        f.unlink() if j else None
    reloj += len(fs) / FPS
    print("escena", i, len(fs), flush=True)

# cierre: la última toma desenfocada, logo y texto fino
logo = Image.open(LOGO).convert("RGBA"); logo = logo.resize((470, int(logo.height * 470 / logo.width)), Image.LANCZOS)
fondo = Image.blend(previo.filter(ImageFilter.GaussianBlur(45)), Image.new("RGBA", (AN, AL), (232, 224, 244, 255)), .72)
fin = [E(logo, 540, 760, .15, 9), E(tx("<span style='color:#5B5F80;text-shadow:none'>El Tesoro &middot; Medell&iacute;n</span>", "m"), 540, 1180, .5, 9, "escribe", dur=.7)]
eventos.append((reloj, "aire")); ant = previo
for j in range(54):
    cv = fondo.copy()
    for e in fin: poner(cv, e, j / FPS)
    if j < 7: previo = ant
    guardar(transicion(cv, j, "foco"))
total = num / FPS

# ---------- sonido ----------
SR = 48000; partes = []
for i, s in enumerate(ESC):
    p = T / f"a{i}.wav"; dur = round(s["d"] * FPS) / FPS
    ff("-ss", s["ini"], "-i", O / (s["clip"] + ".mp4"), "-vn", "-af", f"apad,atrim=0:{dur},afade=t=in:d=0.03,afade=t=out:st={dur-.05}:d=0.05", "-ar", SR, "-ac", 1, p)
    partes.append(p)
lista = T / "a.txt"; lista.write_text("".join(f"file '{p.as_posix()}'\n" for p in partes), encoding="utf-8")
voz = T / "voz.wav"
ff("-f", "concat", "-safe", 0, "-i", lista, "-af", "loudnorm=I=-15:TP=-2:LRA=8", "-ar", SR, "-ac", 1, voz)
with wave.open(str(voz)) as w: v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
n = int(total * SR); mix = np.zeros(n, np.float32); mix[:min(len(v), n)] += v[:n]
rng = np.random.default_rng(3)
def sumar(x, en, g=1.0):
    i = int(en * SR); j = min(n, i + len(x))
    if j > i: mix[i:j] += (g * x[:j - i]).astype(np.float32)
ult = -1
for en, tipo in sorted(eventos):
    if tipo == "aire":
        t = np.arange(int(.35 * SR)) / SR; r = rng.standard_normal(len(t))
        sumar(np.convolve(r, np.ones(30) / 30, "same") * np.sin(np.pi * t / .35) ** 3, max(en - .16, 0), .22)
    elif en - ult > .35:
        t = np.arange(int(.06 * SR)) / SR; sumar(np.sin(2 * np.pi * 900 * t) * np.exp(-t * 80), en, .05); ult = en
# música CC0 (ver musica/licencias.md), por debajo de la voz
mw = T / "musica.wav"
ff("-stream_loop", -1, "-i", V / "musica/ukelele-jingle_buzbe20_389758.mp3", "-t", total, "-af", "loudnorm=I=-31:TP=-6:LRA=7,afade=t=in:d=0.4", "-ar", SR, "-ac", 1, mw)
with wave.open(str(mw)) as w: mu = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
sube = np.interp(np.arange(len(mu)) / SR, [0, total - 2.0, total - 1.5, total], [1, 1, 2.2, 2.2])
sumar(mu * sube, 0)
cola = int(.6 * SR); mix[-cola:] *= np.linspace(1, 0, cola)
with wave.open(str(T / "mix.wav"), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())
sal = SAL / (BASE + ".mp4")
ff("-framerate", FPS, "-i", salida / "%05d.jpg", "-i", T / "mix.wav", "-c:v", "libx264", "-crf", 18, "-preset", "medium", "-pix_fmt", "yuv420p",
   "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", SR, "-ac", 2, "-c:a", "aac", "-b:a", "192k", "-t", total, "-movflags", "+faststart", sal)
for k in range(16):
    ff("-ss", .25 + k * (total - .5) / 15, "-i", sal, "-frames:v", 1, "-vf", "scale=360:640", T / f"r{k:02d}.png")
ff("-i", T / "r%02d.png", "-vf", "tile=4x4", "-frames:v", 1, W / "rev06.png")
print("listo", sal, total)
