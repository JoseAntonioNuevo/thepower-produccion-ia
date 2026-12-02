# Guion de clase · S20 Proyecto final: agente conversacional

**Miércoles 02/12/2026 · grupo L/X · 18:30–20:00 (Europe/Madrid) · 90 minutos con preguntas.**

Método acordado con la escuela (Laura, 04/11): **teoría de la mano de la práctica**. Cada bloque
tiene una o dos diapositivas de concepto y termina en un momento **EN VIVO** con el proyecto.
Los comandos, en el mismo orden, están en [comandos.md](comandos.md).
Para repetir las demostraciones, sigue los [comandos del recorrido](comandos.md).

La clase se da entera en el **perfil doble** (sin modelo ni coste de inferencia). Decirlo al
principio y recordarlo cuando aparezca el rótulo `[perfil doble · reglas, sin modelo]`: lo que
se enseña es la arquitectura y la integración, no la calidad de un modelo.

## Estructura: 30 diapositivas y un anexo

La presentación tiene **30 diapositivas de recorrido** y un **anexo de 4** (31–34) que solo se abre
si alguien pregunta. La diapositiva 2 presenta el encargo. De 18:33 a 18:43 las diapositivas 3–12 refrescan los conceptos con infografías. Después vienen la encuesta y el caso T-100 en directo.

- **Fusionadas:** piezas del temario y planificación (ahora la 15), y memoria en PostgreSQL con dueño
  del hilo (ahora la 20).
- **Al anexo:** la llamada MCP paso a paso (A1, 32), el umbral de evidencia (A2, 33) y la tabla de
  límites (A3, 34). Su idea principal se dice en la diapositiva que amplían, y el modo clase sigue
  ejecutando sus comandos (pasos 9 y 11).
- **El resultado primero:** en la diapositiva 14 se ejecuta la petición completa del técnico. El
  resto de la clase desmonta esa respuesta pieza a pieza.
- **Margen:** el bloque 7 dura 18 minutos. Ahí caben la explicación de la entrega, dos ejemplos
  de los alumnos y las preguntas.

## Cómo se lleva la demo: modo clase

El proyecto ya está terminado: en clase no se programa, se enseña funcionando. Para no teclear
comandos en directo, el modo clase recorre el proyecto en el orden de las diapositivas:

```bash
uv run python demo_clase.py            # 14 pasos; Enter para avanzar
uv run python demo_clase.py --solo 7   # repetir un paso si alguien pregunta
uv run python demo_clase.py --lista    # índice de pasos
```

Cada paso muestra la diapositiva que acompaña, el archivo que hay que abrir, la frase clave, el
comando equivalente (el que pueden escribir los alumnos) y la salida que hay que señalar. Si
PostgreSQL está arrancado lo usa y empieza con las tablas vacías; si no, sigue en memoria y lo dice.

| Paso | Diapositiva | Qué se ve |
|---:|---|---|
| 1 | 16 | Diez comprobaciones de aceptación en verde |
| 2 | 17 | Configuración efectiva y primeras líneas del prompt v1 |
| 3 | 18 | Ruta sin herramientas y ruta con herramientas |
| 4 | 19 | Con el límite a 1, la segunda herramienta no se ejecuta |
| 5 | 20 | Dos procesos: en memoria se olvida, en PostgreSQL se recuerda |
| 6 | 20 | Luis no entra en el hilo de Ana |
| 7 | 21 | API real: 200, 401, 200 y 404; Swagger abierto hasta pulsar Enter |
| 8 | 22 | Herramienta y recurso descubiertos por MCP |
| 9 | 22 | T-100, T-999, T-1 y una herramienta no permitida (detalle: anexo A1) |
| 10 | 23 | Reingesta sin duplicados y un fragmento con título y sección |
| 11 | 23 | Similitud frente al umbral: cita o «no consta» (detalle: anexo A2) |
| 12 | 24–25 | Trabajo pendiente → ejecutor → informe → no se duplica |
| 13 | 26 | La línea JSON del turno con su request_id |
| 14 | 28 | `pytest` y `pytest -m db` |

La diapositiva 14 no es un paso del modo clase: ese chat se teclea a mano, antes de lanzar
`demo_clase.py` en la 16. Los comandos sueltos siguen en [comandos.md](comandos.md) por si se
prefiere teclearlos.

## Antes de las 18:30

- Seguir [checklist.md](../../checklist.md). Lo mínimo: Docker arrancado,
  `docker compose up -d --wait`, un ensayo con `uv run python demo_clase.py --sin-pausa`, una
  terminal en `proyecto-final/` con fuente grande, `CASO` ya definido (ver
  [comandos.md](comandos.md)) y el editor con `agente/grafo.py`.
- Para la demostración opcional de Langfuse, preparar el `.env` del laboratorio fuera de la
  pantalla compartida. El recorrido principal funciona sin claves.

## Recorrido

| Hora | Diap. | Bloque | Qué se explica | EN VIVO |
|---|---|---|---|---|
| 18:30 | 1 | Apertura | Qué vamos a montar: un agente que integra todo el curso | — |
| 18:31 | 2 | Apertura | Enunciado del proyecto | Seguir el recorrido del agente en la infografía |
| 18:33 | 3 | Repaso visual | Prompt y configuración | Señalar la infografía y su comprobación |
| 18:34 | 4 | Repaso visual | LangGraph y herramientas | Señalar la infografía y su comprobación |
| 18:35 | 5 | Repaso visual | Model Context Protocol | Señalar la infografía y su comprobación |
| 18:36 | 6 | Repaso visual | RAG, embeddings y pgvector | Señalar la infografía y su comprobación |
| 18:37 | 7 | Repaso visual | PostgreSQL y memoria | Señalar la infografía y su comprobación |
| 18:38 | 8 | Repaso visual | Deep Research y ejecutor | Señalar la infografía y su comprobación |
| 18:39 | 9 | Repaso visual | FastAPI y autenticación | Señalar la infografía y su comprobación |
| 18:40 | 10 | Repaso visual | Observabilidad con Langfuse | Señalar la infografía y su comprobación |
| 18:41 | 11 | Repaso visual | Docker y AWS | Señalar la infografía y su comprobación |
| 18:42 | 12 | Repaso visual | Evaluación, CI y entrega | Señalar la infografía y su comprobación |
| 18:43 | 13 | Apertura | QR de la encuesta de **S19 (30/11)** y plan de la sesión | Dejar el QR un minuto |
| 18:44 | 14 | Apertura | El caso del técnico y las tres fuentes de verdad: **el resultado primero** | `S20_ALMACEN=memoria … chat "$CASO" --thread apertura` → ticket, política con cita e investigación pendiente |
| 18:47 | 15 | 1 · Proyecto | Seis etapas para construir el agente y demostrar cada resultado | — |
| 18:49 | 16 | 1 · Proyecto | Arquitectura completa | Lanzar `uv run python demo_clase.py` · paso 1: `recorridos` todo verde |
| 18:51 | 17 | 2 · Agente | Prompt versionado y configuración por entorno | Paso 2 · abrir `config.py` y `prompts.py` |
| 18:53 | 18 | 2 · Agente | Estado, nodos, aristas y bucle | Paso 3 · abrir `grafo.py`; `chat "Hola…"` y leer `ruta` |
| 18:56 | 19 | 2 · Agente | El modelo propone, el código ejecuta; límite por turno | Paso 4 · `S20_MAX_HERRAMIENTAS=1 … chat "Mira el ticket T-100 y consulta la política aplicable"` |
| 19:00 | 20 | 3 · Memoria y API | Checkpointer por `thread_id`; `thread_id` no autoriza | Pasos 5–6 · T-200 y **otro proceso** pregunta «¿Qué ticket estábamos viendo?»; `--usuario luis` → rechazado |
| 19:07 | 21 | 3 · Memoria y API | Contrato de la API; `/health` no llama al modelo | Paso 7 · `uvicorn` · `/docs` · `curl /health` · `curl /chat` con y sin token |
| 19:12 | 22 | 4 · MCP y RAG | Servidor MCP propio: herramienta y recurso | Pasos 8–9 · `cli mcp`; T-100 (existe) y T-999 (no existe) |
| 19:19 | 23 | 4 · MCP y RAG | De documento a fragmento con cita, o «no consta» | Pasos 10–11 · `cli ingestar` dos veces; plan Estándar → cita; teletrabajo → «No consta» |
| 19:25 | 24 | 5 · Deep Research | Investigar con límites; interno y público no se mezclan | — |
| 19:29 | 25 | 5 · Deep Research | La investigación es un trabajo con estado: aquí repetimos el caso de la 14 con PostgreSQL y completamos el trabajo | Paso 12 · caso completo → `cli investigar` → repetir el caso → `--ver INV-…` |
| 19:33 | 26 | 6 · Observar y desplegar | Seguir un turno: `request_id`, ruta, traza | Paso 13 · línea JSON y captura. Opcional: `S20_LANGFUSE=1 uv run --env-file .env …` y **Sessions → Open trace → Tree** |
| 19:37 | 27 | 6 · Observar y desplegar | Lo mismo en AWS: qué cambia y qué no | Abrir `infra/plantilla.json` y la evidencia del ensayo. En vivo, contenedor local |
| 19:42 | 28 | 7 · Entrega y cierre | Recorridos de aceptación y pirámide de tests | Paso 14 · `uv run pytest` · `uv run pytest -m db` |
| 19:45 | 29 | 7 · Entrega y cierre | Cómo se entrega y cómo se valora (propuesta) | Abrir la guía y pedir un caso con un dato para MCP y un documento para RAG |
| 19:55 | 30 | 7 · Entrega y cierre | Lo que nos llevamos y preguntas | — |
| — | 31–34 | Anexo | Solo si alguien pregunta: llamada MCP (A1), umbral (A2), límites (A3) | Comandos en cada diapositiva |

Para saltar al anexo durante la presentación: escribir el número de la diapositiva y pulsar
Enter (PowerPoint). Volver con el número de la diapositiva en la que se estaba.

En la 26, si se abre Langfuse, usar un hilo ficticio de la [prueba de API](comandos.md#diapositiva-26--observabilidad).
En **Sessions → Open trace → Tree**, abrir `inicio` → **Preview** para ver que llega el texto
del usuario. Pausar la proyección y cotejar el `request_id` del log en `turno-agente` →
**Metadata**, donde también se ve la clave pública. Volver a **Preview** y reanudar la proyección.
El log contiene identificadores y tiempos. La traza también contiene entradas y salidas.

## Frases que conviene decir tal cual

- «El perfil doble no es un modelo: son reglas. Lo que es real es todo lo demás.»
- «Durante una hora vamos a desmontar esta respuesta pieza a pieza.» (diapositiva 14)
- «`thread_id` dice qué conversación es; no dice quién puede leerla.»
- «El modelo no ejecuta nada: propone. El código decide.»
- «Un ticket que no existe es una respuesta, no un error.»
- «Si no hay evidencia, la respuesta correcta es "no consta".»
- «Un informe parcial que dice lo que falta es mejor que uno completo inventado.»
- «La información pública nunca sustituye a una política interna.»

## Preguntas de comprobación (una por bloque)

1. ¿Qué pieza del proyecto cambiarías para usar otro proveedor de modelos? (`config.py`: una variable.)
2. ¿Dónde está el límite de herramientas por turno: en el prompt o en el código? (En `grafo.py`.)
3. Si conozco el `thread_id` de otra persona, ¿puedo leer su conversación? (No: 404.)
4. ¿Por qué el agente no abre directamente `tickets.json`? (El sistema de tickets tiene su propio contrato: MCP.)
5. ¿Qué devuelve la investigación si una de las preguntas no tiene fuente? (Informe parcial con `faltan`.)
6. ¿Qué demuestra `/health`? (Que el proceso vive; no que el modelo responda.)
7. ¿Qué evidencia enseñarías para decir que tu proyecto funciona? (Los recorridos de aceptación.)

## Si algo falla en directo

| Fallo | Qué hacer |
|---|---|
| Docker no arranca | Seguir con `S20_ALMACEN=memoria` y `cli recorridos`; enseñar la memoria con el test `test_postgres.py` leído en el editor |
| Puerto 54520 u 8020 ocupado | Cambiar el puerto en `compose.yaml` / `--port` y `S20_DATABASE_URL` |
| No hay internet | Todo funciona sin red; no usar `S20_FUENTES=red` |
| Langfuse no disponible | Enseñar la línea JSON y la captura del árbol de la diapositiva 26 |
| Se alarga un bloque | Mostrar el resultado del paso 4 y pasar al siguiente. En la 27, enseñar el diagrama y la evidencia. Reservar el bloque 7 para explicar la entrega |
| Alguien pregunta por un detalle | Contestar con el anexo (31–34) solo si sobra tiempo; si no, remitir a la diapositiva del anexo en el PDF |

## Lo que NO se afirma en clase

- El perfil real queda pendiente porque no se facilitó una clave de Gemini para el ensayo.
  Los resultados de clase corresponden al perfil doble.
- El ensayo temporal del 01/12 comprobó la ingesta, la API desde el Mac, el ejecutor
  y la correlación en CloudWatch. Mostrar la [evidencia del ensayo](../evidencias/aws-ensayo-2026-12-01.md).
- La propuesta de valoración de la entrega no es una norma de thePower hasta que la escuela la confirme.
