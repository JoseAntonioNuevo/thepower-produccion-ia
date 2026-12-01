# Ensayo del directo de S20 · 1 de diciembre de 2026

Perfil doble, datos ficticios de AetherCloud y PostgreSQL 17 con pgvector en Docker. Los comandos se ejecutaron en el Mac, en bases de ensayo separadas para conservar las conversaciones del aula. Computer Use permitió operar Swagger, Brave y GitHub. El control de la ventana de Warp estaba bloqueado.

| Recorrido | Evidencia |
|---|---|
| Preparación | `uv sync --frozen` y `docker compose up -d --wait` terminaron correctamente. La ingesta por CLI devolvió 10 documentos y 20 fragmentos también al repetirla. |
| Modo clase | `uv run python demo_clase.py` en modo interactivo, avanzando con Enter. Los 14 pasos terminaron en 15,7 s sin pausas de explicación. Tras los ajustes se repitieron los 14 con `--sin-pausa`, sin marcas de fallo y con «Fin del recorrido.». |
| CLI y persistencia | `chat`, `mcp`, `ingestar`, `investigar`, `investigar --ver` y `recorridos --guardar`. Dos procesos recordaron T-200 y Luis quedó bloqueado en el hilo de Ana. Se comprobaron T-999, la abstención sin fuentes y el límite de una herramienta. |
| API por HTTP | Swagger ejecutó `GET /health` con 200 y 20 fragmentos. Con curl se probaron las cuatro rutas que declara OpenAPI. Chat devolvió 401 sin credencial o con credencial inválida, 422 con cuerpo inválido, 200 para Ana y 404 para Luis en el mismo hilo. El historial y la consulta de investigación devolvieron 401, 200 y 404 según identidad y propiedad. Se abrieron Swagger y ReDoc. |
| Investigación | El trabajo `INV-f8004f89` pasó de pendiente a completo con una cita interna y dos fuentes públicas. Al repetir la petición se recuperó el mismo trabajo. En otro hilo, el modo `S20_FUENTES=red` consultó los RFC 6585 y 9110 con origen `red` y cero errores. |
| Contenedor | Se construyó la imagen para `linux/amd64`, se arrancó el contenedor en loopback y `curl /health` respondió 200. En un proyecto Compose de ensayo se verificó que `down` conserva el volumen. Se retiraron los recursos temporales y las tres bases de prueba. El PostgreSQL del aula estaba arrancado al principio y quedó sano. |
| Aceptación y tests | `pytest -q` dio 38 aprobados, `pytest -q -m db` dio 5 y `pytest -q -m demo` dio 2. Ruff pasó en comprobación y formato. En la copia local corregida, dos ejecuciones consecutivas de `recorridos --guardar` sobre el mismo PostgreSQL dieron 10/10 y conservaron un trabajo ajeno pendiente. En memoria también se obtuvo 10/10. |
| Presentación | 23 diapositivas. `check.py` comprobó el horario continuo de 18:30 a 20:00 en las 19 principales y devolvió cero problemas. El curl de la diapositiva 10 se extrajo del código de la presentación y devolvió la cita de cuotas al ejecutarlo. |

## Los tres turnos que llegaron a Langfuse

| Origen | Sesión | `request_id` |
|---|---|---|
| CLI, caso completo | `lf-cli-20261201-105221` | `360f1998-e7f5-4a93-9f4c-73bb6a847c7e` |
| CLI, consulta de T-100 | `lf-cli-20261201-105221` | `a70d9ad7-c44a-49cc-92ee-e4b6774007fa` |
| FastAPI, consulta de T-100 | `lf-api-20261201-105221` | `b92e8e34-5329-4393-9202-b1bb6bc927c3` |

En Brave, **Sessions** mostró dos trazas en la primera sesión y una en la segunda. Los tres identificadores coincidieron con **Metadata**. En el turno de FastAPI también se comprobó el identificador de la línea JSON de uvicorn. El usuario era `ana` y las etiquetas eran `thepower`, `s20` y `doble`. Se vieron los nodos `inicio`, `agente` y `herramientas`. El caso completo llamó a `consultar_ticket`, `buscar_documentacion` e `investigar`.

En **Preview** de `inicio` apareció el texto ficticio del usuario y la salida del nodo. El perfil doble trabaja sin llamadas al modelo y la interfaz no mostró consumo facturable. La clave del laboratorio permite enviar trazas. La API de lectura devolvió 403 por falta de `traces:read`. La revisión se hizo con la sesión web del docente. Para proyectar, usar **Tree** y **Preview**. La vista completa de metadatos muestra también la clave pública.

## GitHub y AWS

La [PR #2](https://github.com/JoseAntonioNuevo/thepower-produccion-ia/pull/2) está integrada en `main`. El [segundo intento del workflow de la PR](https://github.com/JoseAntonioNuevo/thepower-produccion-ia/actions/runs/46533371867/attempts/2) y la [ejecución del push a main](https://github.com/JoseAntonioNuevo/thepower-produccion-ia/actions/runs/46534150589) terminaron con 12 de 12 trabajos en verde. Se descargaron el wheel y el ZIP del segundo intento y sus dos sumas SHA-256 coincidieron. En esa revisión publicada S20 tenía 38 pruebas base, 5 de PostgreSQL y 1 de demo. El segundo test de demo pertenece a la corrección local.

El workflow prueba y empaqueta. El despliegue de AWS se hizo desde el Mac con CloudFormation. En la consola real se consultaron los eventos de creación y borrado en `eu-north-1` y se contrastaron con el inventario de AWS CLI. En esta revisión se reutilizó el despliegue anterior por indicación de José. Los resultados HTTP, RDS, MCP, investigación, CloudWatch y las horas de limpieza están en la [evidencia de AWS](aws-ensayo-2026-12-01.md).

Gemini quedó sin ensayar al no facilitarse una clave para el perfil real.
