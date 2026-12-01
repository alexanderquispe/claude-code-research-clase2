"""De los renglones que dejó ocr_pdf.py saca un CSV por cada cuadro.
Un cuadro empieza en el renglón 'Cuadro N° X' y termina en 'Fuente:'.
Uso: python separar_cuadros.py carpeta_ocr carpeta_cuadros"""
import csv, glob, os, re, sys
import pandas as pd

entrada, salida = sys.argv[1], sys.argv[2]
os.makedirs(salida, exist_ok=True)
indice = []
for f in sorted(glob.glob(os.path.join(entrada, '*.csv'))):
    d = pd.read_csv(f); base = os.path.basename(f).replace('-escaneado.csv', '')
    numero, titulo, filas, vistos = None, [], [], 0
    def cerrar():
        global numero, titulo, filas
        if numero and filas:
            ancho = max(len(x) for x in filas)
            nombre = f'{base}_cuadro-{int(numero):02d}.csv'
            with open(os.path.join(salida, nombre), 'w', newline='', encoding='utf-8') as g:
                csv.writer(g).writerows([x + [''] * (ancho - len(x)) for x in filas])
            indice.append({'archivo': nombre, 'cuadro': int(numero), 'titulo': ' '.join(titulo)[:110], 'filas': len(filas), 'columnas': ancho,
                           'filas_incompletas': sum(len(x) != ancho for x in filas)})
        numero, titulo, filas = None, [], []
    for t in d.texto.astype(str):
        m = re.match(r'Cuadro\s*N\.?\s*[°º]?\s*(\d+)\s*:?\s*(.*)', t)
        if m:
            cerrar(); numero = m.group(1); titulo = [m.group(2)] if m.group(2) else []
        elif numero and re.match(r'(Fuente|Elaboraci.n|Gr.fico)', t):
            cerrar()
        elif numero:
            celdas = [c.strip() for c in t.split('|')]
            if not filas and len(celdas) == 1: titulo.append(t)      # el título ocupa uno o dos renglones
            else: filas.append(celdas)
    cerrar()
ix = pd.DataFrame(indice); ix.to_csv(os.path.join(salida, '_indice.csv'), index=False)
print(f'{len(ix)} cuadros en {ix.archivo.str[:11].nunique()} reportes; {int((ix.filas_incompletas > 0).sum())} con filas incompletas')
