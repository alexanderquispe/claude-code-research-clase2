"""Carpeta de audios -> un CSV con la transcripción de cada uno, con Whisper (local, gratis).
En Mac con chip Apple usa mlx-whisper; en Windows o Linux, faster-whisper.
Uso: python transcribir.py carpeta_audio transcripciones.csv"""
import csv, glob, os, sys, time, shutil

carpeta, salida = sys.argv[1], sys.argv[2]
if not shutil.which('ffmpeg'):                      # Whisper necesita ffmpeg a la vista
    import imageio_ffmpeg
    d = os.path.join(os.path.dirname(os.path.abspath(salida)), '.ffmpeg'); os.makedirs(d, exist_ok=True)
    enlace = os.path.join(d, 'ffmpeg.exe' if os.name == 'nt' else 'ffmpeg')
    if not os.path.exists(enlace): shutil.copy(imageio_ffmpeg.get_ffmpeg_exe(), enlace)
    os.environ['PATH'] = d + os.pathsep + os.environ['PATH']

try:
    import mlx_whisper
    def transcribir(ruta):
        r = mlx_whisper.transcribe(ruta, path_or_hf_repo='mlx-community/whisper-large-v3-turbo', language='es',
                                   condition_on_previous_text=False, no_speech_threshold=0.6)
        return [(s['start'], s['end'], s['text'].strip()) for s in r['segments'] if s.get('no_speech_prob', 0) < 0.6]
except ImportError:
    from faster_whisper import WhisperModel
    _m = WhisperModel('small', device='cpu', compute_type='int8')
    def transcribir(ruta):
        segs, _ = _m.transcribe(ruta, language='es', vad_filter=True)
        return [(s.start, s.end, s.text.strip()) for s in segs]

audios = sorted(glob.glob(os.path.join(carpeta, '*.mp3')) + glob.glob(os.path.join(carpeta, '*.wav')) + glob.glob(os.path.join(carpeta, '*.m4a')))
t = time.time()
with open(salida, 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f); w.writerow(['archivo', 'inicio_s', 'fin_s', 'texto'])
    for k, a in enumerate(audios, 1):
        try:
            for ini, fin, texto in transcribir(a):
                if texto: w.writerow([os.path.basename(a), f'{ini:.0f}', f'{fin:.0f}', texto])
        except Exception as e:
            print(f'  falló {os.path.basename(a)}: {str(e)[:80]}', flush=True)
        f.flush()
        if k % 25 == 0 or k == len(audios): print(f'{k} de {len(audios)} audios, {time.time() - t:.0f} s', flush=True)
