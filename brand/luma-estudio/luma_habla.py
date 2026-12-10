"""Luma 2D 'habla' (v2): la imagen oficial abre la boca con la voz y se mueve apenas.
Uso: python luma_habla.py carpeta_con_voz.mp3_y_env.json salida.mp4
Prueba interna: Luma aún no está aprobada."""
import json, math, random, subprocess, sys, pathlib
import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

SP, SALIDA = sys.argv[1], sys.argv[2]
AQUI = pathlib.Path(__file__).resolve().parent
W, H, FPS = 1080, 1920, 24
E = json.load(open(f"{SP}/env.json"))["env"]
N = len(E) + 6

def env(i):
    g = lambda j: E[j] if 0 <= j < len(E) else 0
    return (g(i - 1) + 2 * g(i) + g(i + 1)) / 4

fy = np.linspace(0, 1, H)[:, None]
a, b, c = np.array([0xE4, 0xDD, 0xF5]), np.array([0xCD, 0xC6, 0xEA]), np.array([0xF6, 0xDD, 0xE6])
f2 = np.where(fy < .55, fy / .55, (fy - .55) / .45)[..., None]
fondo = Image.fromarray(np.repeat(np.where(fy[..., None] < .55, a + (b - a) * f2, b + (c - b) * f2), W, axis=1).astype(np.uint8)).convert("RGBA")

orig = Image.open(AQUI / "luma-recorte.png").convert("RGBA")
ALTO = 1380
K = ALTO / orig.height
luma = orig.resize((int(orig.width * K), ALTO), Image.LANCZOS)
lw, lh = luma.size
PIES_Y = 1700
EST = (.88 * lw, .29 * lh)

# --- boca: coordenadas en la imagen original (916x1340), escaladas por K
P = lambda x, y: (x * K, y * K)
# zona permitida: a la izquierda del borde de la trompa
borde = [(400, 520), (448, 545), (467, 567), (490, 588), (513, 605), (527, 615), (527, 650), (400, 650)]
mascara = Image.new("L", luma.size, 0)
ImageDraw.Draw(mascara).polygon([P(*p) for p in borde], fill=255)
mascara = mascara.filter(ImageFilter.GaussianBlur(1.6))
CX, CY = 492, 573  # centro de la boca

def boca(im, abre):
    """Dibuja una boca que se abre sobre la cara, detrás de la trompa."""
    if abre < .06:
        return im
    capa = Image.new("RGBA", im.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(capa)
    rx, ry = 19 + 12 * abre, 3 + 19 * abre
    cx, cy = CX - 3 * abre, CY + 3 * abre
    d.ellipse([P(cx - rx, cy - ry), P(cx + rx, cy + ry)], fill=(78, 22, 40, 255))
    d.ellipse([P(cx - rx * .7, cy + ry * .15), P(cx + rx * .7, cy + ry * 1.05)], fill=(206, 102, 116, 255))
    capa = capa.filter(ImageFilter.GaussianBlur(1.2))
    m = Image.composite(capa.split()[3], Image.new("L", im.size, 0), mascara)
    capa.putalpha(Image.fromarray((np.array(capa.split()[3]).astype(float) * np.array(mascara).astype(float) / 255).astype(np.uint8)))
    out = im.copy()
    out.alpha_composite(capa)
    return out

random.seed(4)
chispas = [(random.uniform(60, W - 60), random.uniform(240, 1500), random.uniform(0, 6.28), random.uniform(.6, 1.4)) for _ in range(22)]

def estrella(d, x, y, r, col):
    pts = [(x + math.cos(math.pi / 4 * k - math.pi / 2) * (r if k % 2 == 0 else r * .28), y + math.sin(math.pi / 4 * k - math.pi / 2) * (r if k % 2 == 0 else r * .28)) for k in range(8)]
    d.polygon(pts, fill=col)

fuente = ImageFont.truetype(next(f for f in ["C:/Windows/Fonts/segoeuib.ttf", "/System/Library/Fonts/Supplemental/Arial Bold.ttf"] if pathlib.Path(f).exists()), 64)
corte = min(range(30, 60), key=lambda i: sum(env(j) for j in (i - 1, i, i + 1)))
FRASES = [(0, corte, "¡Hola! Soy Luma."), (corte, N, "Hoy vamos a tu ritmo.")]

ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                       "-i", f"{SP}/voz.mp3", "-af", "adelay=150|150,loudnorm=I=-16:TP=-1.5",
                       "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "17", "-c:a", "aac", "-b:a", "160k", "-shortest", SALIDA], stdin=subprocess.PIPE)

for f in range(N):
    t = f / FPS
    e = min(1, env(f) ** .8 * 1.1)
    kk = min(1, t / .35)
    pop = 1 - (1 - kk) ** 3 * math.cos(kk * 5) if kk < 1 else 1
    esc = .94 + .06 * pop
    resp = 1 + .006 * math.sin(t * 2.6)           # respiración
    sy, sx = esc * resp * (1 + .008 * e), esc * (1 - .004 * e)
    salto = 4 * e + 3 * math.sin(t * 2.6)
    rot = .7 * math.sin(t * 1.9)
    base = boca(luma, e)
    im = base.resize((int(lw * sx), int(lh * sy)), Image.LANCZOS).rotate(rot, resample=Image.BICUBIC, expand=True, center=(lw * sx / 2, lh * sy))
    lienzo = fondo.copy()
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse((W / 2 - 280, PIES_Y - 22, W / 2 + 280, PIES_Y + 34), fill=(90, 70, 130, 90))
    lienzo = Image.alpha_composite(lienzo, sh.filter(ImageFilter.GaussianBlur(18)))
    x, y = int(W / 2 - im.width / 2), int(PIES_Y - im.height + 40 - salto)
    lienzo.alpha_composite(im, (x, y))
    fx = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(fx)
    for (cx, cy, ph, v) in chispas:
        s = .5 + .5 * math.sin(t * 3 * v + ph)
        estrella(d, cx, cy + 14 * math.sin(t * 1.5 + ph), 8 + 14 * s, (255, 255, 255, int(70 + 140 * s)))
    ex, ey = x + EST[0] * sx, y + EST[1] * sy
    p = .5 + .5 * math.sin(t * 9)
    halo = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(halo).ellipse((ex - 110, ey - 110, ex + 110, ey + 110), fill=(255, 232, 140, int(70 + 70 * p)))
    lienzo = Image.alpha_composite(lienzo, halo.filter(ImageFilter.GaussianBlur(40)))
    for dx, dy, r in [(-70, -60, 18), (80, -30, 14), (30, -110, 12), (-20, 70, 10)]:
        estrella(d, ex + dx, ey + dy + 8 * math.sin(t * 4 + dx), r * (.6 + .6 * p), (255, 244, 190, 230))
    lienzo = Image.alpha_composite(lienzo, fx)
    for a0, a1, txt in FRASES:
        if a0 <= f < a1:
            tm = ImageDraw.Draw(lienzo).textbbox((0, 0), txt, font=fuente); tw = tm[2] - tm[0]
            pill = Image.new("RGBA", (W, H), (0, 0, 0, 0)); pd = ImageDraw.Draw(pill)
            pd.rounded_rectangle((W / 2 - tw / 2 - 40, 1752, W / 2 + tw / 2 + 40, 1852), radius=50, fill=(255, 255, 255, 235))
            pd.text((W / 2 - tw / 2, 1767), txt, font=fuente, fill=(46, 50, 84, 255))
            lienzo = Image.alpha_composite(lienzo, pill)
    ff.stdin.write(lienzo.convert("RGB").tobytes())
    if f in (8, 38, 56, 90):
        lienzo.convert("RGB").crop((380, 780, 780, 1080)).save(f"{SP}/c_{f}.png")
ff.stdin.close(); ff.wait()
print("listo", N, "corte", corte, "envolvente en esos cuadros:", [round(env(i), 2) for i in (8, 38, 56, 90)])
