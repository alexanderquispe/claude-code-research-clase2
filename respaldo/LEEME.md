# Respaldo

Úsenlo **solo si se quedan atascados**. El ejercicio consiste en que cada uno pida a Claude Cowork sus propios programas y verifique sus propios resultados.

- `scripts/`: los cuatro programas probados por el instructor (OCR en paralelo, separar cuadros, grabar radios, transcribir) y `requirements.txt`.
- `ocr/` y `cuadros/`: los 10 PDFs ya leídos con el modelo small de PaddleOCR, **sin verificar**. Tienen errores: encontrarlos es parte del ejercicio.
- `transcripciones-radios.csv`: 5 minutos de 329 radios, grabados el 30 de noviembre de 2026 a las 17:55 (hora de Lima) y transcritos con Whisper. Contiene frases que nadie dijo, como «¡Suscríbete al canal!».
- `manuscritos/`: 8 manuscritos peruanos de 1555 a 1879, con `fuentes.csv`. Ni PaddleOCR ni PaddleOCR-VL los leen de forma utilizable.
