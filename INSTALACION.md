# Instalación de Dotty

Todo lo que necesita Dotty para funcionar en un computador nuevo, **Windows o Mac**. Dotty: detecta primero el sistema operativo y usa los pasos que correspondan.

Las secciones 1 a 6 muestran Windows; las diferencias de Mac están en la sección 7.

**Regla para Dotty:** antes de editar video, revisa que esto esté instalado. Si falta algo, avisa y pide permiso para instalarlo. Si empiezas a usar una herramienta nueva, agrégala aquí.

## 1. Programas

| Programa | Para qué | Cómo instalarlo |
|---|---|---|
| Claude Code | Correr a Dotty | https://claude.com/claude-code |
| Git | Bajar y subir el repositorio | `winget install Git.Git` |
| Python 3.11 | Scripts de edición | `winget install Python.Python.3.11` |
| FFmpeg (incluye ffprobe) | Cortar, unir y exportar video y audio | `winget install Gyan.FFmpeg` |
| Microsoft Edge | Dibujar los textos de los videos | Ya viene con Windows |

También se usa la fuente Segoe UI (viene con Windows) y Google Fonts (Inter, Pinyon Script, Caveat), que se cargan por internet al editar.

## 2. Librerías de Python

Van en un entorno propio, en `.dotty\venv` dentro de tu carpeta de usuario:

```powershell
python -m venv "$env:USERPROFILE\.dotty\venv"
```

```powershell
& "$env:USERPROFILE\.dotty\venv\Scripts\python.exe" -m pip install pillow==13.0.0 numpy==2.4.6 onnxruntime==1.32.0 faster-whisper==1.2.1 rembg==2.0.89 edge-tts==7.4.2
```

El script `preparar_clips.py` se corre con el Python del sistema:

```powershell
python -m pip install pillow numpy
```

| Librería | Para qué |
|---|---|
| pillow, numpy | Componer cada cuadro del video |
| onnxruntime | Correr la IA que separa a la persona del fondo |
| faster-whisper | Transcribir con tiempos por palabra |
| rembg | Recortar fondos de imágenes |
| edge-tts | Voz de prueba para Luma (usa internet) |

## 3. Herramientas de IA

Van en `.dotty\tools` dentro de tu carpeta de usuario. Los nombres de carpeta y archivo deben quedar así:

| Ruta dentro de `.dotty\tools` | Para qué | Descarga |
|---|---|---|
| `rvm\rvm_resnet50_fp32.onnx` (~100 MB) | Desenfocar el fondo del video (GPL-3.0) | https://github.com/PeterL1n/RobustVideoMatting/releases/download/v1.0.0/rvm_resnet50_fp32.onnx |
| `deepfilter\deep-filter.exe` (versión 0.5.6) | Limpiar la voz | https://github.com/Rikorose/DeepFilterNet/releases/tag/v0.5.6 (el archivo de Windows, renombrado a `deep-filter.exe`) |
| `realesrgan\realesrgan-ncnn-vulkan.exe` y carpeta `models` | Mejorar la calidad de imagen | https://github.com/xinntao/Real-ESRGAN/releases/tag/v0.2.5.0 (el zip `ncnn-vulkan` de Windows) |

Los modelos de faster-whisper (`small`) y de rembg se descargan solos la primera vez que se usan.

## 4. Lo que ya viene en el repositorio

- Música libre: `05-video/musica/` (licencias en `licencias.md`).
- Elementos animados: `05-video/elementos/`.
- Scripts de edición: `05-video/herramientas/`.

## 5. Lo que NO viene en el repositorio

Videos, portadas e imágenes con personas reales y fotos de la sede. Están en OneDrive y hay que copiarlos aparte.

## 6. Comprobar que quedó bien

```powershell
ffmpeg -version
```

```powershell
& "$env:USERPROFILE\.dotty\venv\Scripts\python.exe" -c "import PIL, numpy, onnxruntime, faster_whisper, rembg; print('Todo listo')"
```

```powershell
Get-ChildItem "$env:USERPROFILE\.dotty\tools" -Recurse -Include *.exe,*.onnx
```

Se recomienda tener al menos 5 GB libres en disco: cada video usa cerca de 1,5 GB temporales.

## 7. En Mac

**Programas** (con Homebrew, https://brew.sh). En lugar de Edge sirve Google Chrome.

```
brew install git python@3.11 ffmpeg
brew install --cask google-chrome
```

**Librerías de Python:**

```
python3.11 -m venv ~/.dotty/venv
~/.dotty/venv/bin/python -m pip install pillow==13.0.0 numpy==2.4.6 onnxruntime==1.32.0 faster-whisper==1.2.1 rembg==2.0.89 edge-tts==7.4.2
python3 -m pip install pillow numpy
```

Si el último comando da error "externally-managed-environment", correr `preparar_clips.py` con `~/.dotty/venv/bin/python`.

**Herramientas de IA**, en `~/.dotty/tools`, sin `.exe`:

| Ruta | Descarga |
|---|---|
| `rvm/rvm_resnet50_fp32.onnx` | El mismo enlace de la sección 3 |
| `deepfilter/deep-filter` | Release v0.5.6, archivo `apple-darwin` (`aarch64` para chip Apple, `x86_64` para Intel) |
| `realesrgan/realesrgan-ncnn-vulkan` y `models/` | Release v0.2.5.0, el zip `ncnn-vulkan` de macOS |

Después de descargarlas: `chmod +x ~/.dotty/tools/deepfilter/deep-filter ~/.dotty/tools/realesrgan/realesrgan-ncnn-vulkan`. Si macOS las bloquea, la persona debe permitirlas en Ajustes → Privacidad y seguridad.

**Comprobar:** `ffmpeg -version` y `~/.dotty/venv/bin/python -c "import PIL, numpy, onnxruntime, faster_whisper, rembg; print('Todo listo')"`.

Los pasos de Mac aún no se han probado en un Mac real.
