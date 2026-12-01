"""PDFs escaneados -> texto con posición, renglón por renglón, con PaddleOCR (local, gratis).
Por cada PDF escribe un CSV con una línea por renglón de la página; las celdas van
separadas por ' | ' en el orden en que aparecen de izquierda a derecha.

Uso: python ocr_pdf.py carpeta_pdfs carpeta_salida [small|medium|tiny] [procesos]

PaddleOCR corre en CPU (en Mac no usa la GPU). La velocidad sale de leer varias
páginas a la vez: un proceso por cada grupo de núcleos."""
import csv, glob, os, sys, time
from concurrent.futures import ProcessPoolExecutor

HILOS = 3  # núcleos por proceso
_ocr = None

def preparar(modelo):
    global _ocr
    os.environ['OMP_NUM_THREADS'] = str(HILOS)
    from paddleocr import PaddleOCR
    _ocr = PaddleOCR(text_detection_model_name=f'PP-OCRv6_{modelo}_det', text_recognition_model_name=f'PP-OCRv6_{modelo}_rec',
                     use_doc_orientation_classify=False, use_doc_unwarping=False, use_textline_orientation=False)

def renglones(textos, cajas, puntajes):
    """Agrupa las cajas de texto en renglones según su altura en la página."""
    items = sorted(zip(cajas, textos, puntajes), key=lambda c: (c[0][1] + c[0][3]) / 2)
    filas, actual, y_ref = [], [], None
    for caja, texto, p in items:
        yc, alto = (caja[1] + caja[3]) / 2, caja[3] - caja[1]
        if y_ref is not None and abs(yc - y_ref) > 0.6 * alto:
            filas.append(actual); actual = []
        actual.append((int(caja[0]), texto, float(p))); y_ref = yc
    if actual: filas.append(actual)
    return [sorted(f) for f in filas]

def leer_pagina(tarea):
    import numpy as np, pymupdf
    pdf, i = tarea
    pix = pymupdf.open(pdf)[i].get_pixmap(dpi=150)
    img = np.frombuffer(pix.samples, dtype=np.uint8).reshape(pix.height, pix.width, pix.n)[:, :, :3][:, :, ::-1].copy()
    r = _ocr.predict(img)[0]
    return pdf, i, [(f'{min(c[2] for c in fila):.2f}', ' | '.join(c[1] for c in fila))
                    for fila in renglones(r['rec_texts'], r['rec_boxes'], r['rec_scores'])]

if __name__ == '__main__':
    import pymupdf
    entrada, salida = sys.argv[1], sys.argv[2]
    modelo = sys.argv[3] if len(sys.argv) > 3 else 'small'
    procesos = int(sys.argv[4]) if len(sys.argv) > 4 else max(1, (os.cpu_count() or 2) // HILOS)
    os.makedirs(salida, exist_ok=True)
    pdfs = sorted(glob.glob(os.path.join(entrada, '*.pdf')))
    tareas = [(p, i) for p in pdfs for i in range(len(pymupdf.open(p)))]
    print(f'{len(pdfs)} PDFs, {len(tareas)} páginas, modelo {modelo}, {procesos} procesos', flush=True)
    t = time.time(); paginas = {}
    with ProcessPoolExecutor(procesos, initializer=preparar, initargs=(modelo,)) as ex:
        for k, (pdf, i, filas) in enumerate(ex.map(leer_pagina, tareas), 1):
            paginas[(pdf, i)] = filas
            if k % 20 == 0 or k == len(tareas): print(f'  {k} de {len(tareas)} páginas, {time.time() - t:.0f} s', flush=True)
    for pdf in pdfs:
        base = os.path.splitext(os.path.basename(pdf))[0]
        with open(os.path.join(salida, base + '.csv'), 'w', newline='', encoding='utf-8') as f:
            w = csv.writer(f); w.writerow(['archivo', 'pagina', 'renglon', 'confianza_minima', 'texto'])
            for (p, i), filas in sorted(paginas.items()):
                if p == pdf:
                    for n, (conf, texto) in enumerate(filas, 1): w.writerow([base, i + 1, n, conf, texto])
    print(f'{len(tareas)} páginas en {time.time() - t:.0f} s: {(time.time() - t) / len(tareas):.2f} s por página')
