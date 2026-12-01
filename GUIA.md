# Guía paso a paso — Clase 2

Diez pasos. En cada uno: el pedido que le escriben a Claude Cowork, qué va a pasar y qué deben revisar para saber que salió bien. Reemplacen lo que está entre corchetes.

Regla de la clase: **ningún dato entra al informe sin que lo hayan verificado** contra el PDF o escuchando el audio.

## Paso 1 · Creen su repositorio desde cero

**Pedido para Cowork:**

> Crea en Documentos/GitHub una carpeta llamada extraccion-[apellido] y conviértela en un repositorio de Git. Copia dentro la carpeta insumos-clase2 que descargué. Crea las carpetas datos, scripts e informe, y un .gitignore que deje fuera los PDFs, los audios y el entorno de Python. Guarda la primera versión.

**Qué va a pasar**

- Cowork crea la carpeta y la deja lista como repositorio, con su carpeta oculta **.git**.
- Aparecen tres carpetas vacías y los insumos copiados adentro.
- Queda un primer commit: el punto de partida.

**Revisen que salió bien**

- [ ] Abran la carpeta en VS Code: ¿están insumos-clase2, datos, scripts e informe?
- [ ] Abran **.gitignore**: tiene que nombrar los PDFs, audio y .venv.
- [ ] Pregunten: “¿qué archivos entraron al primer commit?” No debe haber ningún PDF.

## Paso 2 · Instalen las dos herramientas

**Pedido para Cowork:**

> Crea un entorno de Python dentro de esta carpeta e instala PaddleOCR y la versión de Whisper que convenga a mi computadora. Prueba que los dos cargan, anota lo instalado en requirements.txt y dime cuánto ocupó.

**Qué va a pasar**

- Cowork revisa su equipo: en Mac con chip Apple elige mlx-whisper; en Windows, faster-whisper.
- Descarga más de 1 GB. Tarda varios minutos: por eso se lanza ahora.
- Crea la carpeta **.venv**: todo queda ahí, sin tocar el resto de su computadora.

**Revisen que salió bien**

- [ ] Cowork debe mostrarles la prueba: los dos programas cargaron sin error.
- [ ] Existe **requirements.txt** con los nombres de los paquetes.
- [ ] Si dice que falta ffmpeg, respondan: “no encuentra ffmpeg, arréglalo”.

## Paso 3 · Lean los diez escaneados

**Pedido para Cowork:**

> Escribe en scripts/ un programa que lea con PaddleOCR los PDFs de insumos-clase2/pdfs-escaneados y guarde en datos/ocr/ el texto de cada página, renglón por renglón. Usa varios núcleos. Pruébalo primero con un solo PDF y muéstrame una página.

**Qué va a pasar**

- Claude escribe el programa y lo prueba con un PDF antes de correr los diez.
- Les muestra el texto de una página: títulos de cuadros y filas con números.
- La corrida completa tarda entre 2 y 20 minutos, según su computadora.

**Revisen que salió bien**

- [ ] Abran ese PDF en la misma página: ¿el título del cuadro es el mismo, con sus tildes?
- [ ] Cuenten: deben salir 10 archivos y 5 páginas por cada uno.
- [ ] Elijan una fila cualquiera y compárenla, número por número, con el PDF.

## Paso 4 · Del texto a varios CSV

**Pedido para Cowork:**

> Con el texto de datos/ocr/ dime qué cuadros hay en cada PDF. Luego arma en datos/ un CSV por cada cuadro que se repite en los diez meses, con una columna “mes”. Dime cuántas filas tiene cada CSV en cada mes.

**Qué va a pasar**

- Cada PDF trae entre 7 y 10 cuadros: por región, tipo, actividad, autoridad, muertos y heridos.
- El mismo cuadro cambia de número entre meses: Claude lo reconoce por el título.
- Salen varios CSV. Elijan **dos** para su informe.

**Revisen que salió bien**

- [ ] Cada mes debe tener casi el mismo número de filas. Un mes con menos es una alarma.
- [ ] Abran un CSV: ¿los encabezados son los del cuadro y cada número está en su columna?
- [ ] ¿Están los diez meses, de agosto de 2025 a julio de 2026?

## Paso 5 · Verifiquen antes de creerle

**Pedido para Cowork:**

> Revisa los CSV de datos/. En cada mes comprueba que las filas sumen el TOTAL del cuadro, que estén todas las categorías y que los nombres se escriban igual en todos los meses. Dame la lista de lo que no cuadra, con PDF y página. No corrijas nada.

**Qué va a pasar**

- Claude devuelve una lista corta de inconsistencias, cada una con su PDF y su página.
- **Ustedes** abren el PDF en esa página y deciden cuál es el dato correcto.
- Recién entonces le piden corregir, uno por uno, y anotar cada cambio.

**Revisen que salió bien**

- [ ] Elijan 10 celdas al azar y compárenlas a mano con el escaneado.
- [ ] Después de corregir, repitan el control: la lista debe quedar vacía.
- [ ] Debe existir un archivo con lo corregido: va al informe, en limitaciones.

## Paso 6 · Graben las radios de una región

**Pedido para Cowork:**

> Del catálogo insumos-clase2/radios.csv elige hasta 8 radios de [un departamento] que respondieron (columna respondio_30nov). Escribe en scripts/ un programa que grabe 5 minutos de todas a la vez en audio/. Dime cuáles grabaron y cuáles no.

**Qué va a pasar**

- Tarda cinco minutos exactos, sean 2 radios u 8. Es buen momento para la pausa.
- Algunas no responderán: las radios pequeñas apagan o cambian su señal.
- Los audios quedan en **audio/**, fuera del repositorio.

**Revisen que salió bien**

- [ ] Cada archivo debe durar cerca de 5 minutos y pesar más de 1 MB.
- [ ] Escuchen 15 segundos de dos audios: ¿hay gente hablando o solo música?
- [ ] Si todo es música, pidan otras radios o graben 5 minutos más.

## Paso 7 · Del audio a una tabla

**Pedido para Cowork:**

> Escribe en scripts/ un programa que transcriba con Whisper los audios de audio/. Luego arma datos/radios.csv: una fila por noticia o anuncio, con radio, provincia, minuto, tema, lugar y cita literal. Marca aparte música, publicidad y ruido.

**Qué va a pasar**

- Whisper transcribe todo: noticias, canciones y avisos comerciales.
- Claude separa lo hablado de lo demás y arma la tabla.
- En una laptop sin tarjeta gráfica puede tardar varios minutos por audio.

**Revisen que salió bien**

- [ ] Busquen “Suscríbete” y “Gracias por ver”: son frases que Whisper inventa.
- [ ] Elijan tres filas y **escuchen ese minuto**: ¿la cita es lo que se dijo?
- [ ] ¿Lo marcado como noticia es noticia, o es la letra de una canción?

## Paso 8 · El informe: dos páginas

**Pedido para Cowork:**

> Con los CSV de datos/ escribe en informe/ un informe de dos páginas en [Word | LaTeX]: pregunta, fuentes y cómo se extrajeron, una tabla de la Defensoría, una tabla de las radios, un hallazgo y una sección de limitaciones con los errores que corregí.

**Qué va a pasar**

- **Word** es la opción por defecto: Claude genera el .docx directamente.
- **LaTeX** solo si ya lo tienen instalado o usan Overleaf.
- Sale un borrador completo en uno o dos minutos.

**Revisen que salió bien**

- [ ] Elijan dos cifras del texto y búsquenlas en su CSV: tienen que coincidir.
- [ ] Abran el archivo: ¿se ven bien las dos tablas?
- [ ] ¿La sección de limitaciones nombra los errores que ustedes encontraron?

## Paso 9 · Publiquen su repositorio

**Pedido para Cowork:**

> Escribe un README que explique qué hice, de dónde vienen los datos y cómo repetirlo. Guarda la versión con el mensaje "extracción e informe" y publica la carpeta en mi GitHub como repositorio PÚBLICO llamado extraccion-[apellido]. Dame el enlace.

**Qué va a pasar**

- Suben datos/, scripts/, informe/ y el README.
- Se quedan en su computadora los audios, los PDFs y el entorno de Python.
- Cowork les devuelve un enlace de github.com.

**Revisen que salió bien**

- [ ] Abran el enlace en una ventana privada: ¿se ve sin iniciar sesión?
- [ ] Revisen que no haya ningún PDF ni audio en GitHub.
- [ ] Pestaña **Commits**: deben verse varias versiones, no una sola.

## Paso 10 · Su presentación, también con Claude

**Pedido para Cowork:**

> Con mi informe y mis CSV crea una presentación de 4 slides como artifact de Claude: la pregunta, una tabla, un hallazgo y un error que encontré al verificar y cómo lo detecté. Usa las cifras exactas de mis CSV. Dame el enlace.

**Qué va a pasar**

- Claude publica la presentación en claude.ai y les da un enlace.
- Se abre en cualquier navegador. Estos slides del curso están hechos así.
- Es privada hasta que la compartan desde el menú **Share**.

**Revisen que salió bien**

- [ ] Revisen cada cifra de los slides contra su CSV.
- [ ] Compártanla con “cualquiera con el enlace” y ábranla en una ventana privada.
- [ ] Peguen el enlace en el README de su repositorio y guarden la versión.

## Entrega · Peguen sus enlaces en el issue

Abran el [issue de entrega](https://github.com/alexanderquispe/claude-code-research-clase2/issues/1), bajen hasta el final y dejen un comentario con el enlace de su repositorio y el de su presentación. El formato del comentario está en el mismo issue.
