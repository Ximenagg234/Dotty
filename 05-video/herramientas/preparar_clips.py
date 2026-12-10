"""Mejora imagen y audio de los clips antes de editar. No toca los originales.
Uso: python preparar_clips.py CARPETA_DE_CLIPS
Deja los resultados en CARPETA_DE_CLIPS/preparados/ junto con informe.md."""
import json, pathlib, re, shutil, subprocess, sys, tempfile

origen = pathlib.Path(sys.argv[1]); destino = origen / "preparados"; destino.mkdir(exist_ok=True)
clips = sorted(p for p in origen.iterdir() if p.suffix.lower() in (".mp4", ".mov", ".m4v"))
if not clips: sys.exit("No hay clips en " + str(origen))

def correr(*a):
    return subprocess.run(["ffmpeg", "-hide_banner", "-y", *map(str, a)], capture_output=True, text=True, encoding="utf-8", errors="replace", check=True).stderr

IA = pathlib.Path.home() / ".dotty/tools"
EXT = ".exe" if sys.platform == "win32" else ""
ESR = IA / f"realesrgan/realesrgan-ncnn-vulkan{EXT}"; DF = IA / f"deepfilter/deep-filter{EXT}"

def voz_ia(clip, tmp):
    """Quita el ruido de la voz con DeepFilterNet. Devuelve el wav limpio."""
    wav = tmp / "voz.wav"; correr("-i", clip, "-vn", "-ar", "48000", "-ac", "1", wav)
    subprocess.run([str(DF), "-o", str(tmp / "df"), str(wav)], check=True, capture_output=True)
    return tmp / "df" / "voz.wav"

def media_gris(p):
    return float(re.findall(r"YAVG=([\d.]+)", correr("-i", p, "-vf", "signalstats,metadata=print:key=lavfi.signalstats.YAVG", "-f", "null", "-"))[0])

def imagen_ia(clip, tmp):
    """Amplía con Real-ESRGAN (modelo rápido). Devuelve el patrón de cuadros, o None si salen mal."""
    ent, sal = tmp / "ent", tmp / "sal"; ent.mkdir(); sal.mkdir()
    correr("-i", clip, "-vf", "fps=30", ent / "%05d.png")
    # -t 128: con bloques automáticos esta tarjeta gráfica entrega cuadros negros
    subprocess.run([str(ESR), "-i", str(ent), "-o", str(sal), "-n", "realesr-animevideov3", "-s", "2", "-t", "128", "-f", "png"], check=True, capture_output=True)
    a, b = sorted(ent.glob("*.png")), sorted(sal.glob("*.png"))
    if len(a) != len(b) or any(abs(media_gris(a[i]) - media_gris(b[i])) > 12 for i in range(0, len(a), 10)):
        return None
    return sal / "%05d.png"

def info(p):
    d = json.loads(subprocess.check_output(["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(p)]))["streams"]
    v = next(s for s in d if s["codec_type"] == "video"); w, h = v["width"], v["height"]
    giro = next((abs(int(x["rotation"])) for x in v.get("side_data_list", []) if "rotation" in x), 0)
    if giro in (90, 270): w, h = h, w
    return w, h, v.get("color_transfer", ""), any(s["codec_type"] == "audio" for s in d)

def luz(p):
    r = correr("-i", p, "-vf", "fps=2,signalstats,metadata=print:key=lavfi.signalstats.YAVG", "-an", "-f", "null", "-")
    v = [float(x) for x in re.findall(r"YAVG=([\d.]+)", r)]
    return sum(v) / len(v)

LIMPIEZA = ("highpass=f=80,afftdn=nr=12:nf=-38:tn=1,equalizer=f=220:t=q:w=1:g=-2.5,equalizer=f=450:t=q:w=1.2:g=-1.5,"
            "equalizer=f=3400:t=q:w=1:g=3,highshelf=f=8500:g=2,deesser=i=0.35,acompressor=threshold=-21dB:ratio=3:attack=8:release=140:makeup=2")
OBJETIVO = "loudnorm=I=-16:TP=-1.5:LRA=9"
informe = ["# Informe de preparación", "", "| Clip | Resolución original | Luz (0-255) | Volumen antes (LUFS) | Aviso |", "|---|---|---|---|---|"]
for c in clips:
    w, h, transferencia, hay_audio = info(c); y = luz(c); aviso = []
    if min(w, h) < 1000: aviso.append("baja resolución: pedir el original del celular")
    if transferencia in ("arib-std-b67", "smpte2084"): aviso.append("HDR: revisar el color")
    gamma = min(max(1 + (135 - y) / 220, .94), 1.18)  # sube las tomas oscuras sin quemar las claras
    ruido = "hqdn3d=3:2.5:4.5:3.5" if min(w, h) < 1000 else "hqdn3d=1.5:1.2:3:2.5"
    video = (f"fps=30,{ruido},scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos+accurate_rnd,crop=1080:1920,"
             f"deband,cas=0.55,eq=gamma={gamma:.3f}:contrast=1.04:saturation=1.08,setsar=1")
    tmp = pathlib.Path(tempfile.mkdtemp()); antes = "sin audio"
    cuadros = imagen_ia(c, tmp) if min(w, h) < 1000 and ESR.exists() else None
    if cuadros:
        # mezcla 70 % IA y 30 % original ampliado para que la piel no quede plástica
        args = ["-framerate", "30", "-i", cuadros, "-i", c, "-filter_complex",
                "[0:v]scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,format=yuv420p[ia];"
                "[1:v]fps=30,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,format=yuv420p[or];"
                f"[ia][or]blend=all_mode=normal:all_opacity=0.7,cas=0.25,eq=gamma={gamma:.3f}:contrast=1.04:saturation=1.08,setsar=1[v]", "-map", "[v]"]
        aviso.append("imagen reconstruida con IA")
    else:
        args = ["-i", c, "-vf", video, "-map", "0:v"]
    if hay_audio:
        limpio = voz_ia(c, tmp) if DF.exists() else c
        # con la voz ya limpia por IA no se repite la reducción de ruido
        cadena = LIMPIEZA.replace("afftdn=nr=12:nf=-38:tn=1,", "") if DF.exists() else LIMPIEZA
        # dos pasadas: la primera mide, la segunda ajusta sin bombeo
        r = correr("-i", limpio, "-vn", "-af", cadena + "," + OBJETIVO + ":print_format=json", "-f", "null", "-")
        m = json.loads(r[r.rindex("{"):r.rindex("}") + 1])
        r0 = correr("-i", c, "-vn", "-af", "ebur128", "-f", "null", "-")
        antes = re.findall(r"I:\s+(-?[\d.]+) LUFS", r0)[-1]
        k = args.index("-filter_complex" if cuadros else "-vf"); args[k:k] = ["-i", limpio]  # las entradas van antes de los filtros
        args += ["-map", f"{2 if cuadros else 1}:a", "-af", f"{cadena},{OBJETIVO}:linear=true:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}",
                 "-c:a", "aac", "-b:a", "256k", "-ar", "48000"]
    else:
        aviso.append("sin audio")
    correr(*args, "-c:v", "libx264", "-crf", "15", "-preset", "slow", "-pix_fmt", "yuv420p", "-movflags", "+faststart", destino / (c.stem + ".mp4"))
    shutil.rmtree(tmp, ignore_errors=True)
    informe.append(f"| {c.name} | {w} x {h} | {y:.0f} | {antes} | {'; '.join(aviso) or '-'} |")
    print(informe[-1], flush=True)
(destino / "informe.md").write_text("\n".join(informe) + "\n", encoding="utf-8")
