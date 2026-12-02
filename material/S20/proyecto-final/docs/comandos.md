# Comandos de la clase, en el orden de la presentación

> **Forma cómoda:** `uv run python demo_clase.py` ejecuta todo lo de esta página en el mismo
> orden, paso a paso (Enter para avanzar). Esta página es la versión manual, la que pueden
> teclear los alumnos.

Todos se ejecutan desde `proyecto-final/`. Terminal A para los comandos; terminal B para la API.

## Antes de empezar (una vez)

```bash
uv sync
docker compose up -d --wait
export S20_ALMACEN=postgres
uv run python -m agente.cli ingestar
CASO="El ticket T-100 sigue abierto. Resume el problema, consulta la política aplicable y prepara una recomendación con fuentes. Si falta información pública, investígala."
```

## Diapositiva 14 · El resultado primero

```bash
S20_ALMACEN=memoria uv run python -m agente.cli chat "$CASO" --thread apertura
# ticket T-100, política con cita [03-limites-y-cuotas-api § …] e investigación INV-… pendiente
# en memoria: el trabajo desaparece al cerrar. En la 25 se vuelve a registrar con PostgreSQL.
```

## Diapositiva 16 · El proyecto entero, en verde

```bash
uv run pytest
S20_ALMACEN=memoria uv run python -m agente.cli recorridos
```

## Diapositivas 18–19 · Grafo y herramientas

```bash
uv run python -m agente.cli chat "Hola, ¿qué puedes hacer?" --thread d8
# mirar "ruta": ["inicio", "agente"]  -> respuesta directa, sin herramientas

S20_MAX_HERRAMIENTAS=1 uv run python -m agente.cli chat "Mira el ticket T-100 y consulta la política aplicable" --thread d9
# solo se ejecuta la primera herramienta: el límite está en el código
```

## Diapositiva 20 · Memoria y propiedad

```bash
uv run python -m agente.cli chat "¿Cómo está el ticket T-200?" --thread clase
uv run python -m agente.cli chat "¿Qué ticket estábamos viendo?" --thread clase
# es OTRO proceso: la memoria viene de PostgreSQL

uv run python -m agente.cli chat "¿Qué ticket estábamos viendo?" --thread clase --usuario luis
# "Esa conversación pertenece a otro usuario."

docker exec thepower-s20-postgres psql -U s20 -d s20_agente -c "\dt"
docker exec thepower-s20-postgres psql -U s20 -d s20_agente -c "select * from conversaciones"
```

## Diapositiva 21 · API

```bash
# terminal B
S20_ALMACEN=postgres uv run uvicorn agente.api:app --port 8020
# navegador: http://127.0.0.1:8020/docs

# Terminal A. Cargar las credenciales locales en variables antes de proyectar.
credencial() {
  uv run --frozen python -c 'import sys; from agente.config import cargar_config; print(next(k for k, v in cargar_config().usuarios.items() if v == sys.argv[1]))' "$1"
}
ANA="$(credencial ana)"
LUIS="$(credencial luis)"
curl -s localhost:8020/health
curl -s -o /dev/null -w "%{http_code}\n" -X POST localhost:8020/chat \
  -H 'content-type: application/json' -d '{"thread_id":"api-1","mensaje":"hola"}'          # 401
curl -s -X POST localhost:8020/chat -H "authorization: Bearer $ANA" \
  -H 'content-type: application/json' -d '{"thread_id":"api-1","mensaje":"¿Cómo está el ticket T-100?"}'
curl -s -w " -> %{http_code}\n" -X POST localhost:8020/chat -H "authorization: Bearer $LUIS" \
  -H 'content-type: application/json' -d '{"thread_id":"api-1","mensaje":"hola"}'          # 404
curl -s localhost:8020/conversaciones/api-1 -H "authorization: Bearer $ANA"
```

## Diapositiva 22 · MCP (detalle de la llamada: anexo A1, diapositiva 32)

```bash
uv run python -m agente.cli mcp
uv run python -m agente.cli chat "¿Cómo está el ticket T-100?" --thread mcp
uv run python -m agente.cli chat "Consulta el ticket T-999" --thread mcp
```

## Diapositiva 23 · RAG (detalle del umbral: anexo A2, diapositiva 33)

```bash
uv run python -m agente.cli ingestar      # dos veces: sigue habiendo 20 fragmentos
uv run python -m agente.cli chat "¿Cuál es el límite de peticiones del plan Estándar?" --thread rag
uv run python -m agente.cli chat "¿Cuál es la política de teletrabajo de los empleados?" --thread rag
docker exec thepower-s20-postgres psql -U s20 -d s20_agente -c \
  "select fragmento_id, seccion from fragmentos order by 1 limit 6"
```

## Diapositiva 25 · Investigación como trabajo

```bash
# CASO ya está definido en «Antes de empezar»
uv run python -m agente.cli chat "$CASO" --thread caso     # registra INV-… (pendiente)
uv run python -m agente.cli investigar                      # el ejecutor lo termina
uv run python -m agente.cli chat "$CASO" --thread caso     # ahora trae el informe; no crea otro trabajo
uv run python -m agente.cli investigar                      # {"procesados": []}
uv run python -m agente.cli investigar --ver INV-xxxxxxxx   # informe completo, con consumo

# opcional, con internet: leer las fuentes reales de la lista blanca
S20_FUENTES=red uv run python -m agente.cli chat "Mira el ticket T-100 e investiga la tecnología implicada" --thread red
S20_FUENTES=red uv run python -m agente.cli investigar
```

## Diapositiva 26 · Observabilidad

El paso 13 enseña la línea JSON de uvicorn. Para abrir también una traza, preparar fuera de
pantalla un `.env` ignorado por Git con las tres variables `LANGFUSE_*` del laboratorio
europeo y `S20_LANGFUSE=1`. Usar solo mensajes ficticios.

```bash
HILO="lf-cli-$(date +%Y%m%d-%H%M%S)"
S20_LANGFUSE=1 uv run --env-file .env python -m agente.cli chat "$CASO" --thread "$HILO"

# Para enlazar el log y la traza, arrancar esta variante en la terminal B (puerto 8020 libre).
S20_ALMACEN=postgres S20_LANGFUSE=1 uv run --env-file .env uvicorn agente.api:app --port 8020
# Terminal A, con la variable ANA que se preparó en el ejemplo de la diapositiva 21.
HILO_API="lf-api-$(date +%Y%m%d-%H%M%S)"
curl -s localhost:8020/chat -H "authorization: Bearer $ANA" \
  -H 'content-type: application/json' \
  -d "{\"thread_id\":\"$HILO_API\",\"mensaje\":\"¿Cómo está el ticket T-100?\"}"
```

En Langfuse, abrir **Sessions**, buscar el hilo exacto y pulsar **Open trace**. En **Tree**,
seleccionar `inicio` → **Preview** para ver la entrada y la salida de ese nodo. Pausar
la proyección antes de abrir **Metadata** en `turno-agente` y comparar el `request_id`
con la línea JSON de uvicorn. La vista completa incluye la clave pública del proyecto.
Volver a **Preview** antes de compartir pantalla. En
el perfil doble no hay tokens ni coste de modelo. Si falla la red, usar la captura de la 26.

### Repetir el T-100 desde Swagger hasta Langfuse

Con la base de práctica arrancada, prepara un `.env` ignorado por Git con las claves del proyecto Langfuse al que tengas acceso y su URL. Conserva tus credenciales en privado. Para probar primero la API local puedes dejar Langfuse desactivado.

Si empiezas desde cero, ejecuta `uv sync --frozen`, `docker compose up -d --wait` y `S20_ALMACEN=postgres uv run --frozen python -m agente.cli ingestar`. Comprueba los 10 documentos y 20 fragmentos. Si aún no tienes `.env`, copia `.env.example` a `.env` y configura las variables del laboratorio. `S20_USUARIOS` define las credenciales locales de Ana y Luis. Las claves de Langfuse solo las usa el servidor para enviar trazas.

En macOS, este comando copia al portapapeles la cabecera de Ana para el paso 2, sin mostrar el valor en pantalla:

```bash
uv run --env-file .env python -c 'from agente.config import cargar_config; t=next(k for k,v in cargar_config().usuarios.items() if v=="ana"); print("Bearer "+t,end="")' | pbcopy
```

1. Arranca la API con `S20_ALMACEN=postgres S20_PERFIL=doble S20_LANGFUSE=1 LANGFUSE_TRACING_ENVIRONMENT=s20 uv run --env-file .env uvicorn agente.api:app --host 127.0.0.1 --port 8020`.
2. En [Swagger local](http://127.0.0.1:8020/docs), pulsa **Authorize**. En **Value** introduce `Bearer ` seguido de la credencial local de Ana. Pulsa **Authorize → Close**. Para proyectar, prepara este paso en privado.
3. Pulsa **POST /chat → Try it out**. En **Request body** pega este JSON, cambia el sufijo del hilo para cada ensayo y pulsa **Execute**.

```json
{"thread_id":"s20-swagger-t100-01","mensaje":"El ticket T-100 sigue abierto. Resume el problema, consulta la política aplicable y prepara una recomendación con fuentes. Si falta información pública, investígala."}
```

4. En **Server response**, comprueba el 200 y anota `request_id`, `thread_id` e `INV-…`. Mantén fuera de la proyección el bloque **Curl**, que puede incluir la credencial.
5. En tu proyecto Langfuse, abre **Sessions → tu hilo → Open trace**. En **Tree → inicio → Preview** se ve la petición. Señala en orden `consultar_ticket`, `buscar_documentacion` e `investigar`. La vista completa de metadatos se consulta en privado.
6. Si no tienes un ejecutor activo, en otra terminal ejecuta `S20_ALMACEN=postgres S20_PERFIL=doble uv run --env-file .env python -m agente.cli investigar`. Consulta **GET /investigaciones/{trabajo_id}** con el identificador de la respuesta. En este caso el informe debe contener política interna y fuentes públicas. Si falta evidencia de cualquiera de esos orígenes, el informe nuevo queda parcial y detalla la carencia.

## Diapositiva 27 · Contenedor

```bash
docker build -t thepower-s20-agente:local .
docker run --rm -p 8021:8020 thepower-s20-agente:local      # otra terminal: curl localhost:8021/health
```

## Diapositiva 28 · Validación

```bash
uv run pytest                 # 38 tests sin coste
uv run pytest -m db           # 5 tests con PostgreSQL
uv run ruff check .
uv run python -m agente.cli recorridos --guardar
```

## Al terminar

```bash
docker compose down           # conserva los datos
docker compose down -v        # los borra
```
