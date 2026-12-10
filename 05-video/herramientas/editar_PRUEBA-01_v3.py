"""PRUEBA-01 v3: estilo equilibrado (ver moodboards/2026-12-07_estilo-equilibrado.md).
Uso: python editar_PRUEBA-01_v3.py CARPETA_TRABAJO   (debe tener emo/)"""
import math, pathlib, subprocess, sys, time, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from rembg import new_session, remove

V = pathlib.Path(__file__).resolve().parents[1]
O = V / "originales/PRUEBA-01_tres-aliados-del-cepillado"
W = pathlib.Path(sys.argv[1]); T = W / "v3"; T.mkdir(parents=True, exist_ok=True)
SAL = V / "terminados"; BASE = "2026-12-07_PRUEBA-01_tres-aliados_v3"
LOGO = V.parent / "brand/inspiracion/marca/logo.png"
EDGE = next(p for p in [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
                        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
                        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"] if pathlib.Path(p).exists())
FPS, AN, AL = 30, 1080, 1920
GRADO = ("hqdn3d=2:2:3:3,scale=1080:1920:flags=lanczos,unsharp=5:5:0.55,eq=brightness=0.05:contrast=1.06:saturation=1.12:gamma=1.06,"
         "colorbalance=rm=0.03:bs=0.05:bm=0.035:bh=0.03,vignette=PI/9")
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

ins_aud = tarjeta(cuadros("03_cancion", 1.9, 1.4, "i_aud", ",crop=760:860:150:900"), 430)
ins_esp = tarjeta(cuadros("05_espejo", .9, 1.9, "i_esp", ",crop=700:860:0:900"), 380)
ins_cep = tarjeta(cuadros("06_cierre", 1.4, 1.5, "i_cep", ",crop=720:820:180:1060"), 400)
emo = lambda n, px: Image.open(W / "emo" / f"{n}.png").convert("RGBA").resize((px, px), Image.LANCZOS)

def C(h, c, x, y, a, b, anim="foco", **k): return E(tx(h, c), x, y, a, b, anim, **k)
def nota(texto, a, b, y=1420):
    pasos = [tx(f"<b>&lsaquo; Notas</b>&#9675;&nbsp; {texto[:i]}<span style='color:#E0A800'>|</span><span style='visibility:hidden'>{texto[i:]}</span>", "ui nota")
             for i in sorted({round(len(texto) * k / 6) for k in range(7)})]
    return E(lambda u: pasos[min(int(u / .1), len(pasos) - 1)], 540, y, a, b, "sube")

# ---------- escenas (tiempos relativos a cada recorte) ----------
ESC = [
 dict(clip="01_gancho", ini=0.0, d=2.9, golpes=[(0, 1.0), (2.0, 1.1)], entra="foco", recorte=True,
      detras=[C("cepillado", "X", 540, 330, .6, 2.0, "sube")],
      delante=[C("la hora del", "m", 300, 170, .05, 2.9, "escribe"),
               C("cepillado", "G", 540, 260, 2.0, 2.9), C("¿una pelea?", "s", 640, 385, 2.1, 2.9, "escribe"),
               C("se vuelve", "g", 540, 1480, 1.25, 2.0, "escribe", dur=.3)]),
 dict(clip="02_intro", ini=0.6, d=2.45, golpes=[(0, 1.0), (1.2, 1.07)], entra="zoom", recorte=True, collage=(1.2, 2.45),
      detras=[],
      delante=[C("prueba con estos", "m", 540, 1450, .15, 1.2, "escribe"),
               C("tres aliados", "G", 540, 220, 1.2, 2.45), C("para esta noche", "s", 600, 345, 1.55, 2.45, "escribe")]),
 dict(clip="03_cancion", ini=0.55, d=2.95, golpes=[(0, 1.08), (1.25, 1.0)], entra="foco",
      delante=[C("uno", "G", 300, 210, .1, 2.95), C("una canción", "s", 610, 330, 1.35, 2.95, "escribe"),
               C("que le guste", "m", 700, 440, 2.0, 2.95, "escribe"),
               E(tx("&#128269;&nbsp; su canci&oacute;n favorita", "ui pill"), 540, 1560, 1.9, 2.95, "sube")]),
 dict(clip="04_reloj", ini=0.2, d=2.35, golpes=[(0, 1.0), (1.12, 1.09)], entra="barrido",
      delante=[C("dos", "G", 280, 200, .1, 2.35), C("un reloj de arena", "s", 560, 325, 1.1, 2.35, "escribe"),
               E(emo("hourglass_not_done", 300), 860, 1050, 1.25, 2.35, "entra", rot=-8, flota=12),
               nota("mientras cae la arena", 1.4, 2.35)]),
 dict(clip="05_espejo", ini=0.25, d=2.8, golpes=[(0, 1.06), (1.76, 1.0)], entra="foco",
      delante=[C("tres", "G", 300, 200, .1, 2.8), C("un espejo", "s", 600, 320, .95, 2.8, "escribe"),
               C("para mirarse", "g", 540, 1480, 1.76, 2.8, "escribe", dur=.35), C("juntos", "s", 650, 1600, 2.15, 2.8, "escribe"),
               E(ins_esp, 800, 900, 1.0, 1.76, "entra", rot=4)]),
 dict(clip="06_cierre", ini=1.1, d=2.25, golpes=[(0, 1.0), (1.14, 1.1)], entra="zoom",
      delante=[C("guárdalo", "G", 540, 220, .15, 2.25), C("para esta noche", "s", 580, 345, 1.1, 2.25, "escribe"),
               E(tx("&#128278;&nbsp; Guardar publicación", "ui pill"), 540, 1600, .9, 2.25, "sube")]),
]

# ---------- montaje ----------
ses = new_session("u2net_human_seg")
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
    ms = [np.asarray(remove(Image.open(f).convert("RGB").resize((540, 960)), session=ses, only_mask=True), np.float32) for f in fs] if s.get("recorte") else None
    ant = previo; eventos.append((reloj, "aire"))
    eventos += [(reloj + e["a"], "toque") for e in s["delante"] if e["a"] > .3]
    for j, f in enumerate(fs):
        t = j / FPS; orig = Image.open(f).convert("RGBA"); cv = orig.copy()
        if ms is not None:
            m = (ms[max(j - 1, 0)] + 2 * ms[j] + ms[min(j + 1, len(ms) - 1)]) / 4
            mask = Image.fromarray(np.clip((m - 70) * 1.7, 0, 255).astype(np.uint8)).resize((AN, AL), Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.4))
            persona = orig.copy(); persona.putalpha(mask)
            col = s.get("collage")
            if col and col[0] <= t < col[1]:
                # collage corto: fondo desenfocado de la propia toma, tarjetas de los tres objetos y la persona delante
                cv = Image.blend(orig.filter(ImageFilter.GaussianBlur(38)), Image.new("RGBA", orig.size, (236, 228, 246, 255)), .55)
                u = t - col[0]
                for e in [E(ins_aud, 225, 760, 0, 9, "sube", rot=7), E(ins_esp, 870, 830, .2, 9, "sube", rot=-7)]: poner(cv, e, u)
                chica = Image.new("RGBA", (AN, AL)); componer(chica, persona.resize((940, 1671), Image.BICUBIC), 70, AL - 1671); cv.alpha_composite(chica)
                poner(cv, E(ins_cep, 215, 1500, .4, 9, "entra", rot=-5), u)
            else:
                activos = [e for e in s["detras"] if e["a"] <= t < e["b"]]
                for e in activos: poner(cv, e, t)
                if activos: cv.alpha_composite(persona)
        g0, z = [g for g in s["golpes"] if g[0] <= t][-1]
        cv = zoom(cv, z + .02 * (t - g0))
        for e in s["delante"]: poner(cv, e, t)
        if i and j < 7: previo = ant
        cv = transicion(cv, j, s["entra"]) if i else cv
        guardar(cv)
        if i == 0 and j == int(2.75 * FPS): cv.convert("RGB").save(SAL / (BASE + "_portada.png"))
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
    p = T / f"a{i}.wav"; dur = len(list((T / f"s{i}").glob("*.png"))) / FPS
    ff("-ss", s["ini"], "-i", O / (s["clip"] + ".mp4"), "-vn", "-af", f"apad,atrim=0:{dur},afade=t=in:d=0.03,afade=t=out:st={dur-.05}:d=0.05", "-ar", SR, "-ac", 1, p)
    partes.append(p)
lista = T / "a.txt"; lista.write_text("".join(f"file '{p.as_posix()}'\n" for p in partes), encoding="utf-8")
voz = T / "voz.wav"
ff("-f", "concat", "-safe", 0, "-i", lista, "-af",
   "highpass=f=85,afftdn=nr=14:nf=-35:tn=1,equalizer=f=220:t=q:w=1:g=-3,equalizer=f=450:t=q:w=1.2:g=-2,equalizer=f=3400:t=q:w=1:g=3.5,highshelf=f=8500:g=2.5,"
   "deesser=i=0.35,acompressor=threshold=-21dB:ratio=3:attack=8:release=140:makeup=2,loudnorm=I=-15:TP=-2:LRA=8", "-ar", SR, "-ac", 1, voz)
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
# cama musical suave, compuesta aquí: acordes largos
acordes = [[261.6, 329.6, 392.0, 493.9], [220.0, 261.6, 329.6, 392.0], [174.6, 220.0, 261.6, 329.6], [196.0, 246.9, 293.7, 329.6]]
largo = 60 / 92 * 4; k = 0
while k * largo < total:
    t = np.arange(int((largo + .4) * SR)) / SR; env = np.minimum(t / .5, 1) * np.minimum((largo + .4 - t) / .4, 1)
    sumar(sum(np.sin(2 * np.pi * f * t) + .25 * np.sin(4 * np.pi * f * t) for f in acordes[k % 4]) * env, k * largo, .006)
    for b in range(8):
        tt = np.arange(int(.7 * SR)) / SR; f = acordes[k % 4][[0, 2, 1, 3, 2, 3, 1, 2][b]] * 2
        sumar(np.sin(2 * np.pi * f * tt) * np.exp(-tt * 6) * np.minimum(tt / .006, 1), k * largo + b * largo / 8, .014)
    k += 1
cola = int(.6 * SR); mix[-cola:] *= np.linspace(1, 0, cola)
with wave.open(str(T / "mix.wav"), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())
sal = SAL / (BASE + ".mp4")
ff("-framerate", FPS, "-i", salida / "%05d.jpg", "-i", T / "mix.wav", "-c:v", "libx264", "-crf", 18, "-preset", "medium", "-pix_fmt", "yuv420p",
   "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", SR, "-ac", 2, "-c:a", "aac", "-b:a", "192k", "-t", total, "-movflags", "+faststart", sal)
for k, t in enumerate([.3, 1.0, 1.7, 2.7, 3.5, 4.9, 6.5, 8.0, 9.3, 10.4, 11.5, 12.9, 14.2, 15.4, 16.7, 17.5]):
    ff("-ss", t, "-i", sal, "-frames:v", 1, "-vf", "scale=360:640", T / f"r{k:02d}.png")
ff("-i", T / "r%02d.png", "-vf", "tile=4x4", "-frames:v", 1, W / "rev3.png")
print("listo", sal, total)
