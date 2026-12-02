# Cobertura del temario de S20

Fuente: [fuentes/temario-S20-original.txt](fuentes/temario-S20-original.txt) (correo de Laura del
17/07/2026). Diapositivas de `presentaciones/S20-proyecto-final.pptx` (versión del 02/12: 30 de recorrido y anexo A1–A3 en
las 32–34); archivos relativos a
`proyecto-final/`. Las pruebas del perfil doble se hicieron entre el 16 y el 26/11/2026.

| Punto del temario | Diapositivas | En vivo | Archivo | Estado |
|---|---|---|---|---|
| Integrar todo lo aprendido en un único proyecto | 1, 14, 15, 16 | `chat "$CASO"`, `cli recorridos` | `README.md`, `agente/servicios.py` | Verificado |
| Introducción al proyecto y planificación | 14, 15 | — | `docs/arquitectura.md`, `agente/cli.py` (recorridos) | Verificado |
| Prompts y configuración del agente | 3, 17 | abrir `config.py`, `prompts.py` | `agente/config.py`, `agente/prompts.py`, `.env.example` | Verificado |
| Construcción del grafo | 4, 18 | `chat "Hola…"` → ruta | `agente/grafo.py` | Verificado |
| Módulos y herramientas | 4, 19, A3 (34) | `S20_MAX_HERRAMIENTAS=1 …` | `agente/herramientas.py`, `agente/cerebro.py` | Verificado |
| Aplicación | 21 | `uvicorn` + `/docs` + `curl` | `agente/api.py`, `agente/cli.py` | Verificado |
| Integración con PostgreSQL | 7, 20 | dos procesos, mismo hilo; otro usuario | `agente/almacen.py`, `esquema.sql`, `compose.yaml` | Verificado (Docker local) |
| Integración con Langfuse | 10, 26 | línea JSON y árbol del turno | `agente/observabilidad.py`, `docs/comandos.md` | Verificado en Langfuse Cloud EU (26/11): dos turnos de CLI y uno de API, con el mismo `request_id` en uvicorn y en la traza de API |
| Exposición vía FastAPI | 9, 21 | `curl /health`, `/chat` 401/200/404 | `agente/api.py` | Verificado |
| Integración con MCPs | 5, 22, A1 (32) | `cli mcp`; T-100 y T-999 | `servidor_mcp/tickets.py`, `agente/mcp_cliente.py` | Verificado (stdio real) |
| Despliegue en AWS | 11, 16, 27 | abrir plantilla y evidencia del ensayo; `docker build/run` local | `Dockerfile`, `infra/plantilla.json`, `docs/despliegue-aws.md` | Verificado en `eu-north-1` (01/12): ECS, RDS, API desde el Mac, ejecutor y correlación en CloudWatch |
| Deep Research: investigación autónoma | 8, 14, 24, 25 | caso completo → `investigar` → caso | `agente/investigacion.py` | Verificado (copias de aula y red) |
| … combinada con recuperación propia (RAG) | 6, 23, 24, A2 (33) | `ingestar`; cita y rechazo | `agente/rag.py` | Verificado (perfil doble) |
| Integración de todos los componentes | 12, 28 | `pytest`, `pytest -m db`, `recorridos --guardar` | `tests/`, `evidencias/` | Verificado en doble. Gemini pendiente porque no se facilitó una clave para el ensayo |
| Entrega de este proyecto final | 2, 29 | abrir `docs/ejercicio.md` | `docs/ejercicio.md`, `../enunciado.md` | Propuesta; **rúbrica pendiente con la escuela** |

## Criterios de cierre del plan (PLAN-S16-S20, sección 7)

| Criterio | Estado |
|---|---|
| Turno directo, tool MCP válida, tool inexistente, RAG con cita, rechazo y research con evidencia | Hecho: `evidencias/recorridos-doble-*.json` |
| La memoria continúa tras reinicio y una identidad no accede a otra conversación | Hecho: `tests/test_postgres.py`, `tests/test_api.py`, recorridos |
| PostgreSQL y FastAPI funcionan en el despliegue AWS del laboratorio | Hecho en el ensayo del 01/12: ingesta en RDS, `/health` y `/chat` desde el Mac, RAG, MCP e investigación |
| La traza Langfuse permite seguir una consulta de extremo a extremo | Hecho: sesión, usuario, etiquetas, nodos, entradas y salidas, y correlación del turno de API con el log |
| Una investigación real tiene resultado, fuentes y consumo; volver a consultarla no duplica | Hecho con fuentes reales en red; sin modelo (perfil doble) |
| Se observan límites y un fallo controlado; el informe parcial no se presenta como completo | Hecho: tests de límite, herramienta inventada, fallo del modelo e informe parcial |
| Starter, solución y ensayo funcionan sin rutas privadas del Mac | Hecho: el proyecto es autónomo (rutas relativas, `uv.lock`) |
| Formato del directo, entrega y rúbrica acordados antes de publicarlos | **Pendiente** con la escuela |

## Cambio respecto al plan del 17/10

El plan proponía reutilizar el RAG de S19 y la API desplegada de S16/S18. El proyecto final es
**autónomo** (no importa nada de otras carpetas) para que el grupo L/X lo pueda ejecutar entero sin
depender de material de otras sesiones, siguiendo la petición de un repositorio menos denso.
