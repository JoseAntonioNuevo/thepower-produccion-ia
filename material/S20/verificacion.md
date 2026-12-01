# Verificación del material de S20

Ejecutado en el Mac de preparación, desde `material/S20/proyecto-final/`, el 16, 17 y 26/11 y el 01/12/2026.
Python 3.12.16 (uv 0.13.7), Docker 29.9.3. Todo en el **perfil doble** (sin modelo, sin coste),
salvo donde se indica.

El [ensayo completo del directo del 01/12](proyecto-final/evidencias/ensayo-directo-2026-12-01.md)
recoge los cuatro endpoints, la repetición sobre PostgreSQL, los tres turnos cotejados en
Langfuse, las dos ejecuciones de GitHub Actions y la comprobación de la limpieza en AWS.

## Comprobado

| Qué | Comando | Resultado |
|---|---|---|
| Lock al día | `uv lock --check` | 90 paquetes resueltos, sin cambios |
| Instalación y preflight (26/11) | `uv sync --frozen`, `uv run pytest -q`, `uv run pytest -q -m demo`, `uv run ruff check .` | **38 pasados**, 6 deseleccionados; **1 demo** pasada, Ruff sin avisos |
| Tests con PostgreSQL | `docker compose up -d --wait && uv run pytest -m db` | **5 pasados** |
| Estilo | `uv run ruff check .` · `uv run ruff format --check .` | sin avisos · 42 archivos ya formateados |
| Plantilla AWS | `uvx cfn-lint infra/plantilla.json` | sin avisos (salida 0) |
| Modo clase | `uv run python demo_clase.py --sin-pausa` y `uv run pytest -m demo` | 14 pasos sin fallos con PostgreSQL (~14 s); ensayo automático de los pasos 1–13 en memoria: 1 pasado |
| Aceptación en memoria | `uv run python -m agente.cli recorridos --guardar` | `todo_ok: true`, 10/10 |
| Aceptación en PostgreSQL | `S20_ALMACEN=postgres … recorridos --guardar` | `todo_ok: true`, 10/10 |
| Aceptación con fuentes en red | `S20_ALMACEN=postgres S20_FUENTES=red … recorridos --guardar` | `todo_ok: true`, 10/10; 2 fuentes, 520.105 bytes, 0,62 s |
| MCP real por stdio | `uv run python -m agente.cli mcp` y tests | descubrir 0,29 s; llamada 0,25 s; T-999 → `ok: false`; T-1 → error del servidor; herramienta no permitida → rechazada en el cliente |
| Memoria entre procesos | dos `cli chat` con `--thread reinicio-1` | el segundo proceso recuerda T-200; 10 checkpoints guardados |
| Aislamiento | `cli chat … --usuario luis` | «Esa conversación pertenece a otro usuario.» |
| Reingesta idempotente | `cli ingestar` ×2 | 10 documentos, 20 fragmentos las dos veces |
| API | `uvicorn agente.api:app --port 8020` + `curl` | `/health` 200; `/chat` sin token 401; con token 200; hilo ajeno 404; 4 rutas en OpenAPI; una línea JSON por turno |
| Imagen Docker | `docker build -t thepower-s20-agente:local .` + `docker run` | 613 MB; `/health` y `/chat` (con MCP dentro del contenedor) correctos; proceso como usuario `agente` |
| Ruta de código de Langfuse | `S20_LANGFUSE=1` con claves ficticias y `LANGFUSE_TRACING_ENABLED=false` | el turno termina sin errores; no se envía nada |
| Ensayo tras el recorte (26/11) | `docker compose up -d --wait`, `uv run pytest -q -m db`, `time uv run python demo_clase.py --sin-pausa` | PostgreSQL sano, 5 tests pasados. 14 pasos y «Fin del recorrido.» en **16,49 s** |
| Apertura (3) y API (10), 26/11 | Comandos de [comandos.md](proyecto-final/docs/comandos.md) | T-100 abierto, cita de `03-limites-y-cuotas-api` e investigación pendiente. `/health`, `/docs` e historial 200; `/chat` 401/200/404; log JSON con el mismo `request_id` |
| Paso 0 de S19 | `uv sync && uv run pytest && uv run python -m agente.cli recorridos` | `"todo_ok": true` |
| Imagen `linux/amd64` | `docker build --platform linux/amd64 -t s20-ensayo:local .` + `docker image inspect` | Arquitectura confirmada: `linux/amd64` |
| Ensayo AWS (26/11, `eu-north-1`) | ECR, `cloudformation CreateStack`, `ecs RunTask` y CloudWatch Logs | Pila creada en 11 min 29 s. API sana en ECS. Ingesta en RDS 17.11 con pgvector: código 0, 10 documentos y 20 fragmentos |
| Limpieza AWS (26/11) | `stack_delete_complete` e inventario de CloudFormation, ECR, ECS, RDS, Secrets Manager y CloudWatch Logs | Pila borrada a los 17 min 04 s y sin recursos activos del ensayo. ECS aceptó el borrado de la revisión, que seguía en `DELETE_IN_PROGRESS` en la última comprobación del ensayo |
| Ensayo AWS completo (01/12) | Ingesta en RDS 17.12, pruebas HTTP desde el Mac y consulta de CloudWatch | `/health` 200, chat 401/200/404, RAG con cita, MCP y dos `request_id` correlacionados. El ejecutor completó una investigación y reutilizó el mismo trabajo al repetir. [Evidencia](proyecto-final/evidencias/aws-ensayo-2026-12-01.md) |
| Secretos en evidencias | `grep` de tokens y contraseña en `evidencias/*.json` | ninguno |
| Presentación (25/11, tras el recorte) | `python check.py presentaciones/S20-proyecto-final.pptx` | 23 diapositivas (19 + anexo de 4), 0 problemas; QR vigente 1 (idéntico al de S16), QR antiguo 0, logotipo 3; horario continuo 18:30–20:00 en las notas |
| Render de la presentación | LibreOffice del runtime local → PDF → `pdftoppm` | 17/11: 24 páginas revisadas una a una frente a los renders del ejemplo S17. 25/11: PDF de 23 páginas; revisadas a ojo las nuevas o modificadas (2, 3, 4, 9, 11, 12, 20–23) |
| Presentación final (26/11) | `build.py`, `check.py`, LibreOffice y `pdftoppm` | 23 diapositivas, **0 problemas**. Las notas empiezan por `TIEMPO` y cubren de 18:30 a 20:00 sin huecos ni solapes. Se renderizaron las 23 páginas y se revisaron a ojo la 3 y las 15–17. Respecto al PDF del 25/11 solo cambiaron los píxeles de las 15–17 |
| Tipografías | `pdffonts` del PDF | Georgia, Arial y Courier New, como el ejemplo; DejaVu Sans solo para dos símbolos (✓ y ⇄) que Arial no tiene |

Evidencias guardadas: `proyecto-final/evidencias/recorridos-doble-{memoria-locales,postgres-locales,postgres-red}.json`.

## Langfuse Cloud EU · 26/11/2026

Con el `.env` ignorado por Git y `S20_LANGFUSE=1`, se ejecutaron dos `cli chat` y un
`POST /chat` autenticado. En **Sessions** apareció una traza `turno-agente` por sesión:

| Sesión | Qué se envió | Evidencia |
|---|---|---|
| `lf-cli-20261126-000613` | El caso completo del técnico | `inicio`, `agente` y `herramientas`, incluidas `consultar_ticket`, `buscar_documentacion` e `investigar` |
| `lf-cli-simple-20261126-000613` | «¿Cómo está el ticket T-100?» | Mismos nodos, con `consultar_ticket` |
| `lf-api-20261126-000655` | «¿Cómo está el ticket T-100?» por FastAPI | HTTP 200. La línea de uvicorn y **Metadata** en la raíz coinciden: `a7d48423-7d4d-4256-a467-a010d135d073` |

Cada sesión corresponde a su `thread_id`, con usuario ficticio `ana` y etiquetas
`thepower`, `s20` y `doble`. En **Preview** de `inicio` se ve el mensaje del usuario
en **Input** y la ruta y los contadores en **Output**. La observación raíz agrupa el turno
y sus nodos contienen las entradas y salidas. El log de uvicorn solo registra identificadores,
ruta y contadores. Como el perfil doble no llama a un modelo, no registra tokens ni coste de
modelo. [Captura del árbol](fuentes/presentacion/assets/langfuse-traza-s20.png).

## Pendiente o no verificado

| Qué | Por qué | Cómo cerrarlo |
|---|---|---|
| Perfil real (Gemini) | No se facilitó `GOOGLE_API_KEY` para este ensayo | Comprobar modelos, precios y cuota vigentes antes de ingestar y ejecutar `S20_PERFIL=real … recorridos --guardar` |
| Umbral de evidencia con modelo real | Depende del modelo de embeddings | Medir con preguntas reservadas, como en S19 |
| Ejecutor caído a mitad de trabajo | El trabajo queda `en_curso` sin plazo | Mejora pendiente: tiempo máximo y reintento |
| Formato del directo, fecha y rúbrica | No constan en los correos revisados | Confirmar con Laura |
| Rendimiento | Tiempos de un portátil, sin carga | No usar como compromiso de latencia |

## Avisos sobre el perfil doble

El «cerebro» doble son reglas escritas a mano (`agente/cerebro.py`) y el embedding doble es una
bolsa de palabras (`agente/rag.py`). El umbral 0,20 se eligió mirando ocho preguntas propias: el
margen es pequeño (0,232 frente a 0,192) y no mide calidad. Todas las salidas del doble llevan el
rótulo `[perfil doble · reglas, sin modelo]`.
