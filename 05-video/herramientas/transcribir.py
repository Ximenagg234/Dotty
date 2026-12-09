"""Transcribe en el computador. Uso: python transcribir.py video.mp4 salida.json"""
import json, sys
from faster_whisper import WhisperModel

modelo = WhisperModel("small", device="cpu", compute_type="int8")
segmentos, _ = modelo.transcribe(sys.argv[1], language="es", word_timestamps=True, vad_filter=True)
palabras = [{"inicio": round(w.start, 2), "fin": round(w.end, 2), "texto": w.word.strip(),
             "confianza": round(w.probability, 2)} for s in segmentos for w in s.words]
with open(sys.argv[2], "w", encoding="utf-8") as f:
    json.dump(palabras, f, ensure_ascii=False, indent=1)
print(len(palabras), "palabras:", " ".join(p["texto"] for p in palabras))
