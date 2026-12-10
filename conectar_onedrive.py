"""Conecta las carpetas compartidas de OneDrive con el repositorio (Windows y Mac). No borra nada.
Uso: python conectar_onedrive.py [ruta de la carpeta Viena-Compartido]"""
import os, pathlib, subprocess, sys

REPO = pathlib.Path(__file__).resolve().parent
CARPETAS = ["05-video/originales", "05-video/referencias", "05-video/terminados",
            "brand/inspiracion", "brand/luma-estudio/muestras", "brand/luma-estudio/fondos"]

def buscar():
    casa = pathlib.Path.home()
    for patron in ("OneDrive*/Viena-Compartido", "Library/CloudStorage/OneDrive*/Viena-Compartido"):
        for p in casa.glob(patron):
            return p
    sys.exit("No encontré la carpeta Viena-Compartido. Pásala así: python conectar_onedrive.py RUTA")

def es_enlace(p):
    try:
        os.readlink(p); return True
    except OSError:
        return False

def git(*a):
    return subprocess.run(["git", "-C", str(REPO), *a], capture_output=True, text=True, encoding="utf-8").stdout

compartidas = pathlib.Path(sys.argv[1]).expanduser() if len(sys.argv) > 1 else buscar()
for c in CARPETAS:
    destino = REPO / c
    origen = compartidas / destino.name
    if not origen.is_dir():
        print("FALTA en OneDrive:", origen); continue
    if es_enlace(destino):
        print("Ya conectada:", c); continue
    if destino.exists():
        destino.rename(destino.with_name(destino.name + "_antes"))
    destino.parent.mkdir(parents=True, exist_ok=True)
    if os.name == "nt":
        import _winapi
        _winapi.CreateJunction(str(origen.resolve()), str(destino))
    else:
        destino.symlink_to(origen.resolve(), target_is_directory=True)
        # En Mac, Git ve el enlace como un archivo: se le dice que ignore estas carpetas.
        seguidos = [f for f in git("ls-files", "-z", "--", c).split("\0") if f]
        if seguidos:
            git("update-index", "--skip-worktree", "--", *seguidos)
        excluir = REPO / ".git/info/exclude"
        if excluir.parent.is_dir():
            with excluir.open("a", encoding="utf-8") as f:
                f.write(f"\n/{c}\n")
    print("Conectada:", c)
