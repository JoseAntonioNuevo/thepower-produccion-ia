# Fuente editable de la presentación S20

`presentaciones/S20-proyecto-final.pptx`: **34 diapositivas**, todas con notas del orador (tiempo,
qué explicar, qué ejecutar en vivo, pregunta de comprobación, fuentes e imágenes): 30 de recorrido
(18:30–20:00) y un anexo de 4 (portada y A1–A3) que solo se abre si alguien pregunta.

Recorte del 25/11 (antes eran 24): se fusionaron piezas + planificación (4) y memoria + dueño del
hilo (9), y pasaron al anexo la llamada MCP (A1), el umbral (A2) y la tabla de límites (A3).

El diseño es el del PowerPoint de ejemplo `S17-serverless-ai.pptx`: lienzo 960 × 540 pt, fondo
`0F1B22`, portada y cierre en `123630`, tarjetas `18272E`, acento menta `4FD1A1`, Georgia para
títulos, Arial para texto y Courier New para código; antetítulo, título, entradilla, banda
«IDEA GUÍA» y pie con navegación por bloques. Texto y tablas son editables.

Las diapositivas 3–12 dedican un minuto a cada concepto. El enunciado está en la 2, la encuesta en la 13 y la primera demo en la 14.

## Archivos

- `deck_repaso.py` define las diez infografías, las instrucciones para el alumnado y el texto de las notas.

- `deck_lib.py`: copia del sistema visual de S17 (`material/S17/fuentes/rediseno-visual/deck_lib.py`)
  con los bloques de S20 y cinco añadidos: `en_vivo`, `panel`, `codigo`, `encajar` (logotipos sin
  deformar), `nodo` y `nota` (notas con formato fijo). El archivo de S17 no se ha modificado.
- `comun.py`: textos de procedencia compartidos.
- `deck_part1.py` … `deck_part4.py`: diapositivas 1–16, 17–21, 22–25 y 26–30. `deck_anexo.py`: 31–34.
- `build.py` anota en las notas qué paso de `proyecto-final/demo_clase.py` acompaña a cada diapositiva
  (`MODO_CLASE`); si cambia el orden, actualizar ese mapa y la columna de diapositiva de `demo_clase.py`.
- `build.py`: construye la presentación. `check.py`: notas, límites del lienzo, QR vigente y logotipo.
- `scripts/preparar_assets.py`: convierte los logotipos de `descargas/` a PNG en `assets/` y copia los
  iconos de AWS de S16/S17.
- `fonts.conf`: hace que LibreOffice use las fuentes del sistema al exportar a PDF.

## Regenerar

Desde esta carpeta:

```bash
uv run --no-project --with resvg-py --with pillow python scripts/preparar_assets.py   # solo si cambian los logotipos
uv run --no-project --with python-pptx --with pillow --with lxml python build.py ../../presentaciones/S20-proyecto-final.pptx
uv run --no-project --with python-pptx --with pillow --with lxml python check.py ../../presentaciones/S20-proyecto-final.pptx
FONTCONFIG_FILE="$PWD/fonts.conf" soffice --headless --convert-to pdf \
  --outdir ../../presentaciones ../../presentaciones/S20-proyecto-final.pptx
```

En este Mac `soffice` y `pdftoppm` no están en el PATH: se usaron los del runtime local
`~/.cache/codex-runtimes/codex-primary-runtime/dependencies/bin/override/`.

Después de regenerar: revisar las 34 páginas del PDF y, si cambian resultados del proyecto,
actualizar los valores medidos (diapositivas 20, 24 y 28, y A1 y A2 en el anexo) con las evidencias nuevas.

## Valores que aparecen en las diapositivas

Todos salen de ejecuciones locales del perfil doble: similitudes del anexo A2, diapositiva 33
(`agente.rag.recuperar` con ocho preguntas), tiempos MCP del anexo A1 (32), recorridos de
`proyecto-final/evidencias/` y `curl` de la 21 (prueba de la API del 16/11). El log y el árbol
de la 26 son del 26/11: turno de API y turno de CLI en Langfuse Cloud EU, ambos en perfil doble.

Procedencia de los logotipos: [../../fuentes.md](../../fuentes.md#imágenes-de-la-presentación).
