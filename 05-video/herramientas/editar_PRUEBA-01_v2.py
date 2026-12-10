"""PRUEBA-01 v2: recorte de persona, collage, tipografía mezclada, transiciones y sonido.
Uso: python editar_PRUEBA-01_v2.py CARPETA_TRABAJO   (la carpeta debe tener emo/ y dl/)"""
import math, pathlib, subprocess, sys, time, wave
import numpy as np
from PIL import Image, ImageChops, ImageDraw, ImageFilter

V = pathlib.Path(__file__).resolve().parents[1]
O = V / "originales/PRUEBA-01_tres-aliados-del-cepillado"
W = pathlib.Path(sys.argv[1]); T = W / "v2"; T.mkdir(parents=True, exist_ok=True)
SAL = V / "terminados"; BASE = "2026-12-04_PRUEBA-01_tres-aliados_v2"
LOGO = V.parent / "brand/inspiracion/marca/logo.png"
EDGE = next(p for p in [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
                        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
                        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"] if pathlib.Path(p).exists())
FPS, ANCHO, ALTO = 30, 1080, 1920
def ff(*a): subprocess.run(["ffmpeg", "-y", "-v", "error", *map(str, a)], check=True, timeout=900)

# ---------- textos ----------
CSS = """<link href="https://fonts.googleapis.com/css2?family=Montserrat:wght@900&family=Playfair+Display:ital,wght@0,800;1,600&family=Pacifico&family=Anton&display=swap" rel="stylesheet">
<style>*{margin:0;padding:0}html,body{background:transparent;overflow:hidden}body{width:1080px;height:900px;display:flex;align-items:center;justify-content:center}
span{white-space:nowrap;padding:40px;line-height:1.15}
.cap{font:900 92px Montserrat;letter-spacing:-4px;color:#fff;text-shadow:0 4px 0 rgba(0,0,0,.18),0 6px 26px rgba(0,0,0,.55)}
.lima{font:900 150px Montserrat;letter-spacing:-8px;color:#EEFFA8;-webkit-text-stroke:14px #1d1d1d;paint-order:stroke fill;filter:drop-shadow(0 10px 0 rgba(0,0,0,.25))}
.gig{font:400 330px Anton;letter-spacing:2px;color:#fff;text-shadow:0 10px 40px rgba(0,0,0,.25)}
.rosa{font:400 330px Anton;color:#FF8FB8;text-shadow:0 10px 40px rgba(0,0,0,.2)}
.cur{font:400 118px Pacifico;color:#fff;text-shadow:0 4px 22px rgba(0,0,0,.55)}
.curR{font:400 130px Pacifico;color:#E8548B;-webkit-text-stroke:18px #fff;paint-order:stroke fill;filter:drop-shadow(0 8px 12px rgba(0,0,0,.25))}
.ser{font:italic 600 150px 'Playfair Display';color:#2F5D46}
.serB{font:800 190px 'Playfair Display';color:#E8548B;-webkit-text-stroke:20px #fff;paint-order:stroke fill;filter:drop-shadow(0 8px 12px rgba(0,0,0,.2))}
.tag{font:900 76px Montserrat;color:#222;background:#fff;box-shadow:0 8px 24px rgba(0,0,0,.25);border-radius:60px;padding:20px 44px}</style>"""
_cache = {}
def texto(t, clase, ancho_max=1040):
    k = (t, clase)
    if k in _cache: return _cache[k]
    n = len(_cache); h = T / f"t{n}.html"; s = T / f"t{n}.png"; s.unlink(missing_ok=True)
    h.write_text(f"<!DOCTYPE html><meta charset='utf-8'>{CSS}<span class='{clase}' id='s'>{t}</span><script>document.fonts.ready.then(()=>{{const e=document.getElementById('s');const w=e.offsetWidth;if(w>{ancho_max})e.style.zoom={ancho_max}/w}})</script>", encoding="utf-8")
    for _ in range(3):
        subprocess.run([EDGE, "--headless=new", "--disable-gpu", f"--user-data-dir={T/'e'}", "--window-size=1080,900", "--hide-scrollbars",
                        "--virtual-time-budget=9000", "--default-background-color=00000000", f"--screenshot={s}", h.as_uri()], check=True, capture_output=True, timeout=90)
        for _ in range(40):
            if s.exists() and s.stat().st_size: break
            time.sleep(.5)
        if s.exists(): break
    time.sleep(.2); im = Image.open(s).convert("RGBA"); im = im.crop(im.getbbox()); _cache[k] = im; return im

# ---------- stickers ----------
def borde(im, g=16):
    p = Image.new("RGBA", (im.width + g * 4, im.height + g * 4)); p.paste(im, (g * 2, g * 2), im)
    a = p.getchannel("A").point(lambda v: 255 if v > 90 else 0)
    gr = a.filter(ImageFilter.GaussianBlur(g * .6)).point(lambda v: 255 if v > 14 else 0).filter(ImageFilter.GaussianBlur(1))
    base = Image.new("RGBA", p.size); sombra = Image.new("RGBA", p.size, (40, 25, 30, 255)); sombra.putalpha(ImageChops.offset(gr, 6, 12).filter(ImageFilter.GaussianBlur(10)).point(lambda v: v * 90 // 255))
    base.alpha_composite(sombra); b = Image.new("RGBA", p.size, "white"); b.putalpha(gr); base.alpha_composite(b); base.alpha_composite(p); return base
def emo(n, px, con_borde=True):
    im = Image.open(W / "emo" / f"{n}.png").convert("RGBA").resize((px, px), Image.LANCZOS)
    return borde(im) if con_borde else im

# ---------- fondos collage ----------
papel = Image.open(W / "dl/papel5.jpg").convert("L").resize((ANCHO, ALTO))
def fondo(color, linea=None, rayas=None):
    f = Image.new("RGB", (ANCHO, ALTO), color); d = ImageDraw.Draw(f)
    if rayas:
        for x in range(0, ANCHO, 150): d.rectangle([x, 0, x + 70, ALTO], fill=rayas)
    if linea:
        for x in range(0, ANCHO, 72): d.line([x, 0, x, ALTO], fill=linea, width=3)
        for y in range(0, ALTO, 72): d.line([0, y, ANCHO, y], fill=linea, width=3)
    m = np.asarray(papel, np.float32); m = (m - m.mean()) * 1.6
    return Image.fromarray(np.clip(np.asarray(f, np.float32) + m[..., None], 0, 255).astype(np.uint8)).convert("RGBA")
F_ROSA = fondo((252, 220, 232), linea=(255, 240, 246))
F_DURAZNO = fondo((255, 232, 196), rayas=(255, 214, 170))
F_CIELO = fondo((205, 219, 250), linea=(232, 238, 255))

# ---------- animación ----------
def rebote(x):  # 0→1 con sobrepaso
    x = min(max(x, 0), 1); c = 2.2; return 1 + (c + 1) * (x - 1) ** 3 + c * (x - 1) ** 2
def poner(cv, el, t):
    if not el["a"] <= t < el["b"]: return
    p = rebote((t - el["a"]) / el.get("dur", .28)); im = el["im"]
    esc = max(.05, .35 + .65 * p) if el.get("anim", "pop") == "pop" else 1
    dx = dy = 0
    if el.get("anim") == "sube": dy = (1 - p) * 140
    if el.get("anim") == "izq": dx = -(1 - p) * 900
    if el.get("anim") == "der": dx = (1 - p) * 900
    ang = el.get("rot", 0) + el.get("meneo", 0) * math.sin((t - el["a"]) * 7)
    dy += el.get("flota", 0) * math.sin((t - el["a"]) * 4.2)
    if esc != 1: im = im.resize((max(1, int(im.width * esc)), max(1, int(im.height * esc))), Image.BICUBIC)
    if ang: im = im.rotate(ang, Image.BICUBIC, expand=True)
    cv.alpha_composite_safe(im, int(el["x"] + dx - im.width / 2), int(el["y"] + dy - im.height / 2))
def _seguro(self, im, x, y):
    capa = Image.new("RGBA", self.size); capa.paste(im, (x, y)); self.alpha_composite(capa)
Image.Image.alpha_composite_safe = _seguro
def E(im, x, y, a, b, **k): return dict(im=im, x=x, y=y, a=a, b=b, **k)
def zoom(im, z, cx=.5, cy=.34, dx=0):
    if z <= 1.001 and not dx: return im
    w, h = ANCHO / z, ALTO / z; x = min(max((ANCHO - w) * cx + dx, 0), ANCHO - w); y = (ALTO - h) * cy
    return im.resize((ANCHO, ALTO), Image.BICUBIC, box=(x, y, x + w, y + h))

# ---------- escenas: tiempos relativos al recorte ----------
C = lambda t, x, y, a, b, c="cap", **k: E(texto(t, c), x, y, a, b, **k)
ESC = [
 dict(clip="01_gancho", ini=0.0, d=2.9, fondo=None, golpes=[(0, 1.0), (1.25, 1.14), (2.0, 1.04)], entra="flash",
      detras=[C("CEPILLADO", 540, 335, .55, 2.9, "gig", anim="sube")],
      delante=[C("la hora del", 540, 150, .05, 2.9, "cur", rot=4), C("se vuelve", 330, 1360, 1.25, 2.0),
               C("¿una pelea?", 540, 1480, 2.0, 2.9, "lima", rot=6, meneo=3),
               E(emo("face_screaming_in_fear", 250), 890, 1190, 2.1, 2.9, meneo=9),
               E(emo("toothbrush", 230), 140, 640, .35, 2.9, rot=-12, flota=14), E(emo("tooth", 190), 950, 700, .75, 2.9, rot=10, flota=14)]),
 dict(clip="02_intro", ini=0.6, d=2.45, fondo=F_ROSA, golpes=[(0, 1.0), (1.2, 1.07)], entra="latigo",
      detras=[C("tres", 540, 170, .6, 2.45, "ser", anim="izq"), C("aliados", 540, 360, 1.1, 2.45, "serB", anim="der"),
              E(emo("headphone", 300), 175, 700, 1.2, 2.45, rot=14, flota=16), E(emo("hourglass_not_done", 300), 925, 740, 1.4, 2.45, rot=-10, flota=16),
              E(emo("mirror", 290), 170, 1110, 1.6, 2.45, rot=-8, flota=16), E(emo("sparkles", 200), 930, 1130, 1.75, 2.45, meneo=8)],
      delante=[C("prueba con estos", 540, 1500, .15, 1.2, "tag", anim="sube"), C("3 aliados ✨", 540, 1500, 1.2, 2.45, "tag", rot=-3)]),
 dict(clip="03_cancion", ini=0.55, d=2.95, fondo=None, golpes=[(0, 1.12), (.75, 1.0), (1.4, 1.1)], entra="zoom",
      detras=[C("CANCIÓN", 540, 320, 1.35, 2.95, "rosa", anim="sube")],
      delante=[C("uno", 250, 130, .1, 2.95, "curR", rot=10), C("una", 540, 1450, 1.25, 1.4),
               C("canción", 540, 1450, 1.4, 1.98, "lima", rot=-4), C("que le guste", 540, 1480, 1.98, 2.95, "cur", rot=3),
               E(emo("musical_notes", 250), 900, 700, 1.45, 2.95, rot=-12, flota=26), E(emo("headphone", 250), 150, 840, 1.65, 2.95, rot=18, flota=20),
               E(emo("star", 130), 880, 230, 2.0, 2.95, meneo=14)]),
 dict(clip="04_reloj", ini=0.2, d=2.35, fondo=F_DURAZNO, golpes=[(0, 1.0), (1.12, 1.13)], entra="latigo",
      detras=[C("dos", 540, 160, .1, 2.35, "curR", rot=-8), C("RELOJ", 540, 400, 1.14, 2.35, "gig", anim="sube"),
              E(emo("hourglass_not_done", 430), 860, 870, 1.25, 2.35, rot=-14, meneo=5), E(emo("sparkles", 180), 150, 760, 1.5, 2.35, meneo=10),
              E(emo("star", 150), 160, 1130, 1.7, 2.35, meneo=14)],
      delante=[C("un reloj", 540, 1420, 1.14, 2.35, "cap"), C("de arena", 540, 1545, 1.5, 2.35, "lima", rot=4)]),
 dict(clip="05_espejo", ini=0.25, d=2.8, fondo=None, golpes=[(0, 1.1), (.94, 1.0), (1.76, 1.15)], entra="flash",
      detras=[C("ESPEJO", 540, 320, .98, 2.8, "gig", anim="sube")],
      delante=[C("tres", 260, 130, .1, 2.8, "curR", rot=10), C("un espejo", 540, 1450, .94, 1.74),
               C("para mirarse", 540, 1400, 1.76, 2.8), C("juntos ♡", 540, 1550, 2.1, 2.8, "curR", rot=-5),
               E(emo("mirror", 280), 900, 760, 1.05, 2.8, rot=-12, flota=18), E(emo("sparkles", 190), 920, 240, 1.2, 2.8, meneo=12),
               E(emo("sparkles", 130), 130, 660, 1.5, 2.8, meneo=12), E(emo("ribbon", 150), 120, 960, 1.9, 2.8, rot=14, flota=12)]),
 dict(clip="06_cierre", ini=1.1, d=2.25, fondo=None, golpes=[(0, 1.0), (1.14, 1.13)], entra="zoom",
      detras=[],
      delante=[C("guárdalo", 540, 1400, .15, 2.25, "lima", rot=-5), C("para esta noche", 540, 1560, 1.15, 2.25, "cur", rot=3),
               E(emo("bookmark", 220), 900, 1180, .3, 2.25, meneo=10), E(emo("crescent_moon", 230), 150, 650, 1.2, 2.25, rot=-10, flota=18),
               E(emo("star", 120), 920, 600, 1.45, 2.25, meneo=14), E(emo("bubbles", 220, False), 130, 1130, .6, 2.25, flota=30)]),
]

# ---------- cuadros y recorte ----------
from rembg import new_session, remove
ses = new_session("u2net_human_seg")
salida = T / "cuadros"; salida.mkdir(exist_ok=True)
num = 0; eventos = []; reloj = 0.0; ultimo = None
for i, s in enumerate(ESC):
    d = T / f"s{i}"; d.mkdir(exist_ok=True)
    ff("-ss", s["ini"], "-t", s["d"], "-i", O / (s["clip"] + ".mp4"), "-vf",
       "fps=30,hqdn3d=2.5:2:4:3,scale=1080:1920:flags=lanczos,unsharp=5:5:0.7:5:5:0,eq=brightness=0.035:contrast=1.07:saturation=1.14,colorbalance=rm=0.025:bm=-0.02:bh=0.02", d / "%04d.png")
    fs = sorted(d.glob("*.png")); ms = []
    for f in fs:
        chico = Image.open(f).convert("RGB").resize((540, 960))
        ms.append(np.asarray(remove(chico, session=ses, only_mask=True), np.float32))
    eventos.append((reloj, "whoosh"))
    eventos += [(reloj + e["a"], "brillo" if e["y"] < 300 else "pop") for e in s["detras"] + s["delante"] if e["a"] > .3]
    for j, f in enumerate(fs):
        t = j / FPS; orig = Image.open(f).convert("RGBA")
        m = (ms[max(j - 1, 0)] + 2 * ms[j] + ms[min(j + 1, len(ms) - 1)]) / 4
        m = np.clip((m - 70) * 1.7, 0, 255).astype(np.uint8)
        mask = Image.fromarray(m).resize((ANCHO, ALTO), Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.2))
        persona = orig.copy(); persona.putalpha(mask)
        if s["fondo"] is not None:
            def abajo(x, modo):
                c = Image.new(modo, (ANCHO, ALTO)); c.paste(x.resize((907, 1613), Image.BICUBIC), (86, ALTO - 1613)); return c
            persona = abajo(persona, "RGBA"); mask = abajo(mask, "L")
        if s["fondo"] is not None:
            cv = s["fondo"].copy()
            for e in s["detras"]: poner(cv, e, t)
            g = mask.resize((270, 480)).point(lambda v: 255 if v > 120 else 0).filter(ImageFilter.MaxFilter(7)).resize((ANCHO, ALTO), Image.BICUBIC)
            blanco = Image.new("RGBA", cv.size, "white"); blanco.putalpha(g); cv.alpha_composite(blanco); cv.alpha_composite(persona)
        else:
            cv = orig.copy()
            for e in s["detras"]: poner(cv, e, t)
            if any(e["a"] <= t < e["b"] for e in s["detras"]): cv.alpha_composite(persona)
        g0, z = [g for g in s["golpes"] if g[0] <= t][-1]
        z += .018 * (t - g0)
        if 0 < g0: z += .035 * max(0, 1 - (t - g0) / .15)
        cv = zoom(cv, z)
        for e in s["delante"]: poner(cv, e, t)
        if j < 6:
            k = 1 - j / 6
            if s["entra"] == "flash": cv = Image.blend(cv, Image.new("RGBA", cv.size, "white"), .85 * k ** 2)
            elif s["entra"] == "zoom": cv = zoom(cv, 1 + .45 * k ** 2, cy=.4).filter(ImageFilter.GaussianBlur(9 * k))
            else:
                a = np.asarray(cv, np.float32); acc = sum(np.roll(a, int(k * k * 520) + n * int(60 * k), axis=1) for n in range(6)) / 6
                cv = Image.fromarray(acc.astype(np.uint8))
        cv.convert("RGB").save(salida / f"{num:05d}.jpg", quality=94); num += 1
        if i == 5: ultimo = persona
        if i == 2 and j == int(2.3 * FPS):
            p = orig.copy(); poner(p, E(texto("CEPILLADO", "rosa"), 540, 390, 0, 9), 5); p.alpha_composite(persona)
            for e in [E(texto("la hora del", "cur"), 540, 190, 0, 9), E(texto("3 aliados", "lima"), 540, 1500, 0, 9, rot=5),
                      E(emo("toothbrush", 240), 150, 700, 0, 9, rot=-12), E(emo("sparkles", 200), 920, 700, 0, 9)]: poner(p, e, 5)
            p.convert("RGB").save(SAL / (BASE + "_portada.png"))
    reloj += len(fs) / FPS
    print("escena", i, len(fs), flush=True)

# cierre collage
logo = Image.open(LOGO).convert("RGBA"); logo = logo.resize((560, int(logo.height * 560 / logo.width)), Image.LANCZOS)
fin = [E(logo, 540, 520, .1, 9), E(texto("guárdalo", "serB"), 540, 1060, .35, 9, anim="izq"), E(texto("para esta noche", "curR"), 540, 1300, .55, 9, anim="der"),
       E(emo("toothbrush", 250), 170, 1580, .7, 9, rot=-12, flota=16), E(emo("crescent_moon", 220), 910, 1590, .85, 9, flota=16),
       E(emo("sparkles", 180), 930, 190, .5, 9, meneo=12), E(emo("tooth", 200), 540, 1600, 1.0, 9, meneo=7)]
eventos += [(reloj, "whoosh")] + [(reloj + e["a"], "pop") for e in fin]
for j in range(66):
    cv = F_CIELO.copy()
    for e in fin: poner(cv, e, j / FPS)
    if j < 6:
        a = np.asarray(cv, np.float32); k = 1 - j / 6; cv = Image.fromarray((sum(np.roll(a, int(k * k * 600) + n * int(60 * k), axis=0) for n in range(6)) / 6).astype(np.uint8))
    cv.convert("RGB").save(salida / f"{num:05d}.jpg", quality=94); num += 1
total = num / FPS

# ---------- sonido: voz limpia, efectos y música propia ----------
SR = 48000
partes = []
for i, s in enumerate(ESC):
    p = T / f"a{i}.wav"; dur = len(list((T / f"s{i}").glob("*.png"))) / FPS
    ff("-ss", s["ini"], "-i", O / (s["clip"] + ".mp4"), "-vn", "-af", f"apad,atrim=0:{dur},afade=t=in:d=0.03,afade=t=out:st={dur-.05}:d=0.05", "-ar", SR, "-ac", 1, p)
    partes.append(p)
lista = T / "a.txt"; lista.write_text("".join(f"file '{p.as_posix()}'\n" for p in partes), encoding="utf-8")
voz = T / "voz.wav"
ff("-f", "concat", "-safe", 0, "-i", lista, "-af",
   "highpass=f=85,afftdn=nr=14:nf=-35:tn=1,equalizer=f=220:t=q:w=1:g=-3,equalizer=f=450:t=q:w=1.2:g=-2,equalizer=f=3400:t=q:w=1:g=4,highshelf=f=8500:g=3,"
   "deesser=i=0.35,acompressor=threshold=-21dB:ratio=3.2:attack=8:release=140:makeup=2,loudnorm=I=-15:TP=-2:LRA=8", "-ar", SR, "-ac", 1, voz)
with wave.open(str(voz)) as w: v = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
n = int(total * SR); mix = np.zeros(n, np.float32); mix[:min(len(v), n)] += v[:n]
rng = np.random.default_rng(7)
def sfx(tipo):
    if tipo == "pop":
        t = np.arange(int(.09 * SR)) / SR; return .16 * np.sin(2 * np.pi * (380 * t + 3600 * t * t)) * np.exp(-t * 38)
    if tipo == "brillo":
        t = np.arange(int(.5 * SR)) / SR
        return .05 * sum(np.sin(2 * np.pi * f * t) * np.exp(-np.maximum(t - k * .06, 0) * 12) * (t >= k * .06) for k, f in enumerate([1568, 2093, 2637, 3136]))
    t = np.arange(int(.32 * SR)) / SR; r = rng.standard_normal(len(t))
    r = np.convolve(r, np.ones(14) / 14, "same") - np.convolve(r, np.ones(90) / 90, "same")
    return .33 * r * np.sin(np.pi * t / .32) ** 3
def sumar(x, en, g=1.0):
    i = int(en * SR); j = min(n, i + len(x))
    if j > i: mix[i:j] += g * x[:j - i]
previo = -1
for en, tipo in sorted(eventos):
    if tipo == "whoosh": sumar(sfx(tipo), max(en - .14, 0))
    elif en - previo > .17: sumar(sfx(tipo), en); previo = en
def cuerda(f, dur=.9):  # síntesis Karplus-Strong, tipo ukelele
    N = int(SR / f); b = rng.uniform(-1, 1, N); b = (b + np.roll(b, 1)) / 2; out = [b]
    for _ in range(int(dur * f)): b = .996 * (b + np.roll(b, -1)) / 2; out.append(b)
    return np.concatenate(out).astype(np.float32)
acordes = [[261.6, 329.6, 392.0, 523.3], [220.0, 261.6, 329.6, 440.0], [174.6, 220.0, 261.6, 349.2], [196.0, 246.9, 293.7, 392.0]]
paso = 60 / 108 / 2; k = 0; en = 0.0
while en < total:
    a = acordes[(k // 8) % 4]; sumar(cuerda(a[[0, 2, 1, 3, 2, 1, 3, 2][k % 8]]), en, .045)
    if k % 8 == 0: sumar(cuerda(a[0] / 2, 1.6), en, .06)
    if k % 2 == 1: sumar((.012 * np.diff(rng.standard_normal(2401)) * np.exp(-np.arange(2400) / 500)).astype(np.float32), en)
    k += 1; en += paso
cola = int(.6 * SR); mix[-cola:] *= np.linspace(1, 0, cola)
mix = np.tanh(mix * 1.05) / 1.05
with wave.open(str(T / "mix.wav"), "wb") as w:
    w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes())
sal = SAL / (BASE + ".mp4")
ff("-framerate", FPS, "-i", salida / "%05d.jpg", "-i", T / "mix.wav", "-c:v", "libx264", "-crf", 18, "-preset", "slow", "-pix_fmt", "yuv420p",
   "-af", "loudnorm=I=-14:TP=-1.5:LRA=9", "-ar", SR, "-ac", 2, "-c:a", "aac", "-b:a", "192k", "-t", total, "-movflags", "+faststart", sal)
# hojas de revisión
for k, t in enumerate([.2, .9, 1.7, 2.4, 3.5, 4.8, 6.0, 7.6, 8.9, 10.0, 11.4, 12.8, 13.9, 15.2, 16.6, 17.4]):
    ff("-ss", t, "-i", sal, "-frames:v", 1, "-vf", "scale=360:640", T / f"r{k:02d}.png")
ff("-i", T / "r%02d.png", "-vf", "tile=4x4", "-frames:v", 1, W / "rev2.png")
print("listo", sal, total)
