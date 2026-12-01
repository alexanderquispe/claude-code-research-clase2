# Clase 2 — De PDFs y radios a una base de datos

Curso **Claude Code for Research** (Q-LAB, PUCP). Segunda clase: extraer datos de documentos escaneados con **PaddleOCR** y de audio con **Whisper**, todo en su propia computadora, y entregar un informe reproducible.

El trabajo es **individual**: cada participante crea su repositorio desde cero.

## Qué van a hacer

| Fuente | Herramienta | Resultado |
|---|---|---|
| 10 reportes escaneados de conflictos sociales de la Defensoría del Pueblo (agosto 2025 a julio 2026) | PaddleOCR | Varios CSV, un cuadro por archivo |
| Radios en vivo de su departamento | Whisper | Un CSV con radio, hora y cita literal |

Con las dos tablas escriben un **informe de dos páginas** (Word o LaTeX), publican todo en un repositorio de GitHub y lo presentan con un artifact de Claude.

## Cómo empezar

1. Descarguen los insumos: **[insumos-clase2.zip](https://github.com/alexanderquispe/claude-code-research-clase2/releases/latest/download/insumos-clase2.zip)** (6 MB).
2. **Descomprímanlo.** En Mac, doble clic. En Windows, clic derecho y «Extraer todo»: abrirlo sin extraer no sirve.
3. Sigan la **[guía paso a paso](GUIA.md)**: diez pasos, cada uno con el pedido para Claude Cowork y lo que deben revisar.
4. Al terminar, peguen sus enlaces en el **[issue de entrega](https://github.com/alexanderquispe/claude-code-research-clase2/issues/1)**.

## Qué hay en este repositorio

| Carpeta | Contenido |
|---|---|
| [`insumos-clase2/`](insumos-clase2) | Los datos de partida: 10 PDFs escaneados (50 páginas, 80 cuadros) y `radios.csv`, un catálogo de 348 radios del Perú |
| [`GUIA.md`](GUIA.md) | Los diez pasos del ejercicio |
| [`respaldo/`](respaldo) | Programas y resultados del instructor, para quien se quede atascado |

## Modelos

- **PaddleOCR** — <https://github.com/PaddlePaddle/PaddleOCR> (Apache 2.0)
- **Whisper large-v3-turbo** — <https://huggingface.co/openai/whisper-large-v3-turbo> (MIT)
- **MMS**, para audios en quechua o aimara — <https://huggingface.co/facebook/mms-1b-all> (CC BY-NC 4.0, uso no comercial)

## Fuentes y créditos

- Reportes de conflictos sociales: [Defensoría del Pueblo del Perú](https://www.defensoria.gob.pe/categorias_de_documentos/reportes/). Los PDFs originales tienen texto; aquí se convirtieron a imagen para practicar el OCR.
- Catálogo de radios: proyecto [Tremor](https://github.com/nicosil02/tremor) de Nicolás Silva Andújar (licencia MIT).
- Manuscritos: procedencia de cada imagen en [`respaldo/manuscritos/fuentes.csv`](respaldo/manuscritos/fuentes.csv).

Las grabaciones de radio son material de terceros: se publica la transcripción citada y el análisis, no el audio.
