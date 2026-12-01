"""Graba N segundos de cada radio del catálogo, todas a la vez.
Uso: python grabar_radios.py radios.csv carpeta_audio SEGUNDOS"""
import csv, os, re, subprocess, sys, shutil, time
from concurrent.futures import ThreadPoolExecutor

catalogo, destino, segundos = sys.argv[1], sys.argv[2], int(sys.argv[3])
ffmpeg = shutil.which('ffmpeg')
if not ffmpeg:
    import imageio_ffmpeg
    ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()
os.makedirs(destino, exist_ok=True)
sello = time.strftime('%Y%m%d-%H%M')

def grabar(r):
    nombre = re.sub(r'[^a-z0-9]+', '-', r['medio'].lower()).strip('-')[:40]
    ruta = os.path.join(destino, f"{r['departamento'].lower()}_{nombre}_{sello}.mp3")
    try:
        subprocess.run([ffmpeg, '-loglevel', 'error', '-y', '-reconnect', '1', '-reconnect_streamed', '1',
                        '-i', r['stream'], '-t', str(segundos), '-vn', '-ac', '1', '-ar', '16000', '-b:a', '32k', ruta],
                       stdin=subprocess.DEVNULL, timeout=segundos + 60, check=False, capture_output=True)
    except subprocess.TimeoutExpired:
        pass
    ok = os.path.exists(ruta) and os.path.getsize(ruta) > 20_000
    if not ok and os.path.exists(ruta): os.remove(ruta)
    return r['medio'], r['departamento'], ok, (os.path.getsize(ruta) / 1e6 if ok else 0)

filas = list(csv.DictReader(open(catalogo, encoding='utf-8')))
t = time.time()
with ThreadPoolExecutor(max_workers=len(filas)) as ex:
    res = list(ex.map(grabar, filas))
for medio, dep, ok, mb in res:
    print(f"{'OK ' if ok else 'SIN'} {dep:14s} {medio[:45]:45s} {mb:4.1f} MB")
print(f"\n{sum(r[2] for r in res)} de {len(res)} radios grabadas en {time.time() - t:.0f} s")
