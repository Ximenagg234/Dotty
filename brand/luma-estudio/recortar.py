"""Recorta a Luma del fondo lila de la imagen base (relleno desde los bordes)."""
import collections, pathlib
from PIL import Image, ImageFilter
B = pathlib.Path(__file__).resolve().parent.parent
im = Image.open(B / "mascota-bocetos/elefanta-3D-opcion1.webp").convert("RGB")
w, h = im.size
px = im.load()
fondo = bytearray(w * h)
cola = collections.deque()
for x in range(w):
    cola.append((x, 0, px[x, 0])); cola.append((x, h - 1, px[x, h - 1]))
for y in range(h):
    cola.append((0, y, px[0, y])); cola.append((w - 1, y, px[w - 1, y]))
def lila(c):
    r, g, b = c
    return b - g > 22 and b > 150 and r > 130
while cola:
    x, y, prev = cola.popleft()
    if not (0 <= x < w and 0 <= y < h) or fondo[y * w + x]:
        continue
    c = px[x, y]
    if sum(abs(a - b) for a, b in zip(c, prev)) > 16 or not lila(c):
        continue
    fondo[y * w + x] = 1
    for dx, dy in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        cola.append((x + dx, y + dy, c))
m = Image.frombytes("L", (w, h), bytes(0 if f else 255 for f in fondo))
m = m.filter(ImageFilter.MinFilter(3)).filter(ImageFilter.GaussianBlur(1))
out = im.convert("RGBA"); out.putalpha(m)
out = out.crop(m.point(lambda v: 255 if v > 128 else 0).getbbox())
out.save(B / "luma-estudio/luma-recorte.png")
prueba = Image.new("RGBA", out.size, (40, 120, 70, 255)); prueba.alpha_composite(out)
prueba.convert("RGB").resize((out.width // 2, out.height // 2)).save(B / "luma-estudio/_prueba.jpg")
print(out.size, sum(fondo) / (w * h))
