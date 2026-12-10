"""Piezas gráficas y video de muestra con Luma. CONCEPTO: Luma no está aprobada."""
import pathlib, shutil, subprocess, tempfile, urllib.parse
A = pathlib.Path(__file__).resolve().parent
S = A / "muestras"; S.mkdir(exist_ok=True)
EDGE = next(p for p in [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
                        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
                        "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
                        "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"] if pathlib.Path(p).exists())
T = pathlib.Path(tempfile.mkdtemp())
uri = lambda p: p.resolve().as_uri()
LUMA, FONDO, LOGO = uri(A / "luma-recorte.png"), uri(A / "fondos/sede-juego.png"), uri(A.parent / "inspiracion/marca/logo.png")
CSS = """<link href="https://fonts.googleapis.com/css2?family=Quicksand:wght@700&family=Nunito:wght@600&display=swap" rel="stylesheet">
<style>*{margin:0;box-sizing:border-box}body{overflow:hidden;color:#3F4466;font-family:Nunito}
.l{position:relative;width:1080px;overflow:hidden}h1{font:700 88px/1.08 Quicksand}p{font:600 40px/1.35 Nunito}
img{position:absolute}.caja{position:absolute;left:80px;right:80px;background:rgba(255,255,255,.93);border-radius:44px;padding:40px;text-align:center}
.nota{position:absolute;font:600 24px Nunito;background:#3F4466;color:#fff;padding:6px 16px;border-radius:20px}</style>"""
def foto(nombre, w, h, cuerpo, transparente=False):
    f = T / "p.html"; f.write_text("<!DOCTYPE html><meta charset='utf-8'>" + CSS + cuerpo, encoding="utf-8")
    args = [EDGE, "--headless=new", "--disable-gpu", f"--user-data-dir={T/'e'}", f"--window-size={w},{h}",
            "--hide-scrollbars", "--virtual-time-budget=9000", "--allow-file-access-from-files", f"--screenshot={nombre}"]
    if transparente: args.append("--default-background-color=00000000")
    subprocess.run(args + [uri(f)], check=True, capture_output=True, timeout=90)
nota = "<span class='nota' style='left:24px;top:24px'>Concepto · Luma sin aprobar</span>"
foto(S / "post-hola-luma.png", 1080, 1350, f"<div class='l' style='height:1350px;background:#B9BED2'><div class='caja' style='top:90px'><h1>¡Hola! Soy Luma</h1><p>Vengo a descubrir contigo la magia de Viena Kids</p></div><img src='{LUMA}' style='height:880px;left:239px;top:400px'><img src='{LOGO}' style='width:170px;right:40px;bottom:36px'>{nota}</div>")
foto(S / "post-a-tu-ritmo.png", 1080, 1350, f"<div class='l' style='height:1350px;background:#FCE2BA'><div class='caja' style='top:110px'><h1>Vamos a tu ritmo</h1><p>Cada niño descubre el consultorio a su manera</p></div><img src='{LUMA}' style='height:760px;left:300px;top:455px'><img src='{LOGO}' style='width:170px;right:40px;bottom:36px'>{nota}</div>")
foto(S / "video-luma-portada.png", 1080, 1920, f"<div class='l' style='height:1920px'><img src='{FONDO}' style='width:1180px;left:-50px;top:0'><img src='{LUMA}' style='height:1080px;left:170px;top:760px'><div class='caja' style='top:230px'><h1>¡Ven a descubrirlo!</h1></div>{nota}</div>")
foto(T / "fondo.png", 1080, 1920, f"<div class='l' style='height:1920px'><img src='{FONDO}' style='width:1180px;left:-50px;top:0'>{nota}</div>")
for i, t in enumerate(["¡Hola! Soy Luma", "Este es nuestro rincón para explorar", "Vamos a tu ritmo"], 1):
    foto(T / f"t{i}.png", 1080, 1920, f"<style>html,body{{background:transparent}}</style><div class='l' style='height:1920px'><div class='caja' style='top:300px'><h1 style='font-size:72px'>{t}</h1></div></div>", True)
filtro = ("[0:v]scale=1188:2112,zoompan=z='min(1+0.0004*on,1.1)':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=1:s=1080x1920:fps=30[bg];"
          "[1:v]scale=-1:1080[lu];[bg][lu]overlay=x='170+8*sin(t*1.3)':y='if(lt(t,1),760+1200*pow(1-t,2),760+16*sin(t*3))'[a];"
          "[a][2:v]overlay=enable='between(t,0.8,3.8)'[b];[b][3:v]overlay=enable='between(t,3.8,7)'[c];"
          "[c][4:v]overlay=enable='gte(t,7)',format=yuv420p[v]")
ent = []
for p in [T / "fondo.png", A / "luma-recorte.png", T / "t1.png", T / "t2.png", T / "t3.png"]:
    ent += ["-loop", "1", "-framerate", "30", "-i", str(p)]
subprocess.run(["ffmpeg", "-y", "-v", "error", *ent, "-filter_complex", filtro, "-map", "[v]", "-t", "10", "-c:v", "libx264", "-crf", "24", "-movflags", "+faststart", str(S / "video-luma.mp4")], check=True, timeout=400)
subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(S / "video-luma.mp4"), "-vf", "select='eq(n,15)+eq(n,75)+eq(n,160)+eq(n,260)',scale=270:480,tile=4x1", "-frames:v", "1", str(T / "cuadros.png")], check=True)
shutil.copy(T / "cuadros.png", S / "_cuadros.png")
for p in S.iterdir(): print(p.name, p.stat().st_size)
