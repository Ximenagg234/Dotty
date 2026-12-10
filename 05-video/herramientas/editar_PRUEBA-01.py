"""Montaje de PRUEBA-01 (v1). No modifica los originales."""
import pathlib, subprocess, tempfile, time

V = pathlib.Path(__file__).resolve().parents[1]
O = V / "originales/PRUEBA-01_tres-aliados-del-cepillado"
SAL = V / "terminados"
BASE = "2026-12-04_PRUEBA-01_tres-aliados_v1"
LOGO = (V.parent / "brand/inspiracion/marca/logo.png").as_uri()
EDGE = next(p for p in [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
                        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
                        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"] if pathlib.Path(p).exists())
T = pathlib.Path(__import__("sys").argv[1]).parent / "tmp"; T.mkdir(exist_ok=True)

CSS = """<link href="https://fonts.googleapis.com/css2?family=Quicksand:wght@700&family=Nunito:wght@600;800&display=swap" rel="stylesheet">
<style>*{margin:0;box-sizing:border-box}html,body{background:transparent;overflow:hidden;color:#3F4466}
.l{position:relative;width:1080px;height:1920px}.a{position:absolute}
.sub{position:absolute;left:60px;right:130px;top:1350px;text-align:center}
.sub span{display:inline-block;background:rgba(255,255,255,.95);border-radius:30px;padding:16px 38px;font:600 66px/1.2 Nunito}
.t{font:700 62px Quicksand;display:inline-block;background:#fff;border-radius:60px;padding:12px 38px}
.g{font:700 124px/1.05 Quicksand;display:inline-block;background:#FCE2BA;border-radius:40px;padding:6px 34px;margin-top:14px;transform:rotate(-2deg)}
.n{left:70px;top:200px;width:200px;height:200px;border-radius:50%;background:#FCE2BA;border:10px solid #fff;font:700 120px/180px Quicksand;text-align:center}
.s{filter:drop-shadow(0 8px 14px rgba(63,68,102,.35))}</style>"""

def foto(nombre, cuerpo, transparente=True):
    f = T / (nombre + ".html"); s = T / (nombre + ".png")
    f.write_text("<!DOCTYPE html><meta charset='utf-8'>" + CSS + "<div class='l'>" + cuerpo + "</div>", encoding="utf-8")
    a = [EDGE, "--headless=new", "--disable-gpu", f"--user-data-dir={T/'e'}", "--window-size=1080,1920", "--hide-scrollbars",
         "--virtual-time-budget=9000", "--allow-file-access-from-files", f"--screenshot={s}"]
    if transparente: a.append("--default-background-color=00000000")
    for _ in range(3):
        subprocess.run(a + [f.as_uri()], check=True, capture_output=True, timeout=90)
        for _ in range(40):
            if s.exists() and s.stat().st_size: time.sleep(0.2); return s
            time.sleep(0.5)
    raise RuntimeError("Edge no generó " + str(s))

sub = lambda t: f"<div class='sub'><span>{t}</span></div>"
numero = lambda n: f"<div class='a n s'>{n}</div>"
titulo = ("<div class='a' style='left:0;right:0;top:170px;text-align:center'><div class='t s'>¿La hora del cepillado</div><br>"
          "<div class='g s'>es una pelea?</div></div>")
nota = ("<svg class='a s' style='left:780px;top:200px' width='220' height='220' viewBox='0 0 100 100'><circle cx='50' cy='50' r='48' fill='#F5BFD0'/>"
        "<path d='M40 68V30l32-7v38' stroke='#3F4466' stroke-width='6' fill='none'/><circle cx='33' cy='69' r='9' fill='#3F4466'/><circle cx='65' cy='62' r='9' fill='#3F4466'/></svg>")
reloj = ("<svg class='a s' style='left:740px;top:170px' width='280' height='320' viewBox='0 0 100 114'><rect x='12' y='4' width='76' height='11' rx='5' fill='#646B96'/>"
         "<rect x='12' y='99' width='76' height='11' rx='5' fill='#646B96'/><path d='M22 15h56c0 24-20 30-22 42 2 12 22 18 22 42H22c0-24 20-30 22-42-2-12-22-18-22-42Z' fill='#fff' stroke='#646B96' stroke-width='4'/>"
         "<path d='M32 30h36c-4 10-14 15-18 22-4-7-14-12-18-22Z' fill='#D9AE4E'/><path d='M29 96c2-14 14-18 21-22 7 4 19 8 21 22Z' fill='#D9AE4E'/></svg>")
brillo = lambda x, y, w: (f"<svg class='a s' style='left:{x}px;top:{y}px' width='{w}' height='{w}' viewBox='0 0 100 100'>"
                          "<path d='M50 0C56 36 64 44 100 50 64 56 56 64 50 100 44 64 36 56 0 50 36 44 44 36 50 0Z' fill='#FCE2BA' stroke='#fff' stroke-width='5'/></svg>")

# clip, inicio, fin, zoom inicial, avance, capas [(desde, hasta, html)] en tiempo del recorte
PLAN = [
 ("01_gancho", 0.00, 2.90, 1.00, .06, [(0, 2.9, titulo), (0.05, 1.25, sub("La hora del")), (1.25, 2.0, sub("cepillado se vuelve")) , (2.0, 2.9, sub("una pelea"))]),
 ("02_intro",  0.60, 3.05, 1.10, .04, [(0.15, 1.05, sub("Prueba con estos")), (1.05, 2.45, sub("tres aliados")), (1.25, 2.45, numero(3))]),
 ("03_cancion",0.55, 3.50, 1.00, .05, [(0.1, 2.95, numero(1)), (0.1, 1.2, sub("Uno:")), (1.25, 1.98, sub("una canción")), (1.98, 2.95, sub("que le guste")), (1.35, 2.95, nota)]),
 ("04_reloj",  0.20, 2.55, 1.12, .04, [(0.05, 2.35, numero(2)), (0.1, 1.1, sub("Dos:")), (1.14, 2.35, sub("un reloj de arena")), (1.25, 2.35, reloj)]),
 ("05_espejo", 0.25, 3.05, 1.00, .05, [(0.1, 2.8, numero(3)), (0.1, 0.9, sub("Tres:")), (0.94, 1.74, sub("un espejo")), (1.76, 2.8, sub("para mirarse juntos")), (1.1, 2.8, brillo(800,230,170)), (1.35, 2.8, brillo(930,430,100))]),
 ("06_cierre", 1.10, 3.35, 1.08, .06, [(0.15, 1.35, sub("Guárdalo")), (1.35, 2.25, sub("para esta noche"))]),
]

def ff(*a): subprocess.run(["ffmpeg", "-y", "-v", "error", *map(str, a)], check=True, timeout=600)
COD = ["-c:v", "libx264", "-crf", "19", "-preset", "medium", "-pix_fmt", "yuv420p", "-r", "30", "-c:a", "aac", "-ar", "48000", "-ac", "2"]
partes = []
for i, (c, ini, fin, z, av, capas) in enumerate(PLAN):
    d = fin - ini; n = round(d * 30)
    ent = ["-ss", ini, "-t", d, "-i", O / (c + ".mp4")]
    f = (f"[0:v]fps=30,scale=2160:3840:flags=lanczos,setsar=1,zoompan=z='{z}+{av}*on/{n}':x='iw/2-iw/zoom/2':y='(ih-ih/zoom)*0.35':d=1:s=1080x1920:fps=30,"
         "eq=brightness=0.025:saturation=1.05[v0];")
    for k, (a, b, html) in enumerate(capas):
        p = foto(f"c{i}_{k}", html)
        ent += ["-loop", "1", "-framerate", "30", "-t", d, "-i", p]
        # entrada suave: fundido y pequeño ascenso
        f += (f"[{k+1}:v]format=rgba,fade=t=in:st={a}:d=0.14:alpha=1[l{k}];"
              f"[v{k}][l{k}]overlay=y='30*max(0,1-(t-{a})/0.18)':enable='between(t,{a},{b-0.001})'[v{k+1}];")
    f += f"[0:a]afade=t=in:d=0.05,afade=t=out:st={d-0.07}:d=0.07[au]"
    s = T / f"p{i}.mp4"
    ff(*ent, "-filter_complex", f, "-map", f"[v{len(capas)}]", "-map", "[au]", "-t", d, *COD, s)
    partes.append(s)

cierre = foto("final", f"<div class='a' style='inset:0;background:#FBF9EC'></div><img class='a' src='{LOGO}' style='width:620px;left:230px;top:520px'>"
              "<div class='a' style='left:80px;right:80px;top:1140px;text-align:center;font:700 82px/1.2 Quicksand'>Guárdalo para<br>esta noche</div>", False)
s = T / "p_fin.mp4"
ff("-loop", "1", "-framerate", "30", "-i", cierre, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-vf", "fade=t=in:d=0.35:color=0xFBF9EC", "-t", "1.8", *COD, s)
partes.append(s)

lista = T / "lista.txt"; lista.write_text("".join(f"file '{p.as_posix()}'\n" for p in partes), encoding="utf-8")
sal = SAL / (BASE + ".mp4")
ff("-f", "concat", "-safe", "0", "-i", lista, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-c:v", "copy", "-c:a", "aac", "-b:a", "160k", "-ar", "48000", "-movflags", "+faststart", sal)
ff("-ss", "2.4", "-i", O / "03_cancion.mp4", "-i", foto("portada", "<div class='a' style='left:0;right:0;top:230px;text-align:center'><div class='t s'>La hora del cepillado</div><br><div class='g s'>3 aliados</div></div>"),
   "-filter_complex", "[0:v]scale=1080:1920:flags=lanczos,eq=brightness=0.025[f];[f][1:v]overlay", "-frames:v", "1", SAL / (BASE + "_portada.png"))
n = 20
dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(sal)]))
rev = pathlib.Path(__import__("sys").argv[1])
ff("-i", sal, "-vf", f"fps={n/dur},scale=324:576,tile=5x4", "-frames:v", "1", rev)
print(sal, dur)
