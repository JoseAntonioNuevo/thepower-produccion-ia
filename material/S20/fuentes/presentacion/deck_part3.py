"""Diapositivas 22–25: bloque 4 (MCP y RAG) y bloque 5 (Deep Research).

El detalle de la llamada MCP y del umbral de evidencia está en el anexo (deck_anexo.py).
"""

from comun import EVIDENCIA, TEMARIO
from deck_lib import *  # noqa: F401,F403

MCP_SDK = ("SDK oficial de MCP para Python, versión 2.3.0 fijada en uv.lock: en la serie 2.x FastMCP pasa a llamarse "
           "MCPServer (from mcp.server.mcpserver import MCPServer); importar mcp.server.fastmcp falla con un mensaje "
           "que remite a la guía de migración (py.sdk.modelcontextprotocol.io/v2/migration). Comprobado en el entorno "
           "del proyecto el 16/11/2026.")
LOGO_MCP = "Logotipo de Model Context Protocol (repositorio modelcontextprotocol/modelcontextprotocol, docs/logo)."


def s22_mcp(d):
    sl = d.slide(tag="mcp")
    header(sl, "Integración con MCP", "MCP: ¿cómo consulta el agente un ticket?",
           "Model Context Protocol (MCP) es un protocolo para descubrir y usar herramientas y recursos de otro proceso. Aquí el cliente pide T-100 al servidor que conoce el sistema de tickets.")
    nodo(sl, 43, 140, 220, 64, "langgraph-icon.png", "Agente · cliente MCP", "mcp_cliente.py", icon_s=32)
    line(sl, 265, 164, 455, 164, color=MINT, head="both")
    text(sl, 270, 144, 180, 14, "JSON-RPC por stdio", size=9, color=MINT, bold=True, align="c")
    text(sl, 270, 170, 180, 30, "initialize · tools/list\ntools/call · resources/read", size=8.5, font=MONO,
         color=MINT_L, align="c", bold=True)
    nodo(sl, 457, 140, 240, 64, "mcp-icon.png", "tickets-aethercloud", "servidor_mcp/tickets.py", icon_s=32,
         fill=TAKE_BG, line=MINT)
    line(sl, 699, 172, 727, 172, color=MINT)
    nodo(sl, 729, 140, 188, 64, "g-data-table.png", "tickets.json", "solo lectura · ficticio", icon_s=28)
    y = panel(sl, 43, 217, 430, 200, "1 · Publicad la capacidad")
    text(sl, 57, y+5, 396, 24, "¿Cómo está el T-100?", size=17, color=TITLE, bold=True)
    text(sl, 57, y+42, 396, 45, "En servidor_mcp/tickets.py, definid una herramienta que reciba el ID, consulte el registro y devuelva su estado.", size=13, color=TEXT)
    text(sl, 57, y+100, 396, 54, "Herramienta: consultar_ticket(ticket_id)\nRecurso de lectura: tickets://abiertos", size=11.5, font=MONO, color=MINT_L)
    y = panel(sl, 487, 217, 430, 200, "2 · Descubridla y probadla")
    text(sl, 501, y+5, 396, 24, "¿Qué devuelve el servidor?", size=17, color=TITLE, bold=True)
    text(sl, 501, y+42, 396, 46, "El cliente descubre el nombre y los argumentos. El grafo pide consultar_ticket y el servidor valida el identificador.", size=13, color=TEXT)
    text(sl, 501, y+100, 396, 54, "T-100 → abierto · fuente ticket:T-100\nT-999 → no_encontrado", size=11.5, font=MONO, color=MINT_L)
    en_vivo(sl, 43, 436, 874, "cli mcp   ·   chat \"¿Cómo está el ticket T-100?\"   ·   chat \"Consulta el ticket T-999\"   →   «…no existe en el sistema»",
            size=9)
    takeaway(sl, "Adaptad consultar_ticket a vuestro dato. Probad un ID válido, uno inexistente y uno que incumpla el formato.", "En vuestro proyecto")
    footer(sl, block=4)
    nota(sl, "19:12", "19:19",
         "BLOQUE 4 de 7 · MCP y RAG (19:12–19:25). Temario: «integración con mcps». Repasar las dos primitivas de S15 "
         "que usamos: una herramienta (el agente la solicita y el servidor valida sus argumentos) y un recurso "
         "(contexto que lee la aplicación). El transporte es stdio: el agente arranca el servidor como subproceso y "
         "hablan JSON-RPC por la entrada y salida estándar; por eso el servidor no puede usar print(). Ventaja frente "
         "a leer el JSON directamente: el sistema de tickets tiene su propio contrato y podría ser de otro equipo, "
         "otro lenguaje u otro servicio. Aviso práctico: quien use el SDK 2.x verá MCPServer, no FastMCP.",
         vivo="«uv run python -m agente.cli mcp» y abrir servidor_mcp/tickets.py. Después, los dos chats de la franja: "
              "con T-999 la herramienta devuelve ok: false y la respuesta lo dice sin inventar datos. Si preguntan "
              "por la lista blanca, el tiempo máximo o T-1: anexo A1.",
         pregunta="«¿Qué cambiaría en el agente si el servidor de tickets pasara a ser remoto?» (Solo el transporte "
                  "del cliente: Streamable HTTP en vez de stdio.)",
         fuentes=MCP_SDK + " " + TEMARIO,
         imagenes=LOGO_MCP + " Logotipo de LangGraph (repositorio langchain-ai/langgraph). Icono de tabla de datos: "
                  "AWS Architecture Icons (genéricos).")
    return sl


def s23_ingesta(d):
    sl = d.slide(tag="ingesta")
    header(sl, "Deep Research + RAG · recuperación propia", "RAG: ¿cómo sabe el agente qué política citar?",
           "RAG (Retrieval-Augmented Generation) recupera fragmentos de documentos propios para fundamentar una respuesta. En el T-100, la cuota sale de la sección del manual que el agente cita.")
    pasos = [("g-document.png", "10 documentos", "Markdown ficticios"),
             ("g-source-code.png", "Secciones «##»", "un trozo por sección"),
             ("g-data-table.png", "20 fragmentos", "id, título y sección"),
             ("g-sdk.png", "Embedding", "768 dimensiones"),
             ("postgresql.png", "pgvector", "HNSW · coseno")]
    for i, (ic, t, s) in enumerate(pasos):
        x = 43 + i * 178.5
        nodo(sl, x, 140, 160, 58, ic, t, s, icon_s=28)
        if i < len(pasos) - 1:
            line(sl, x + 162, 169, x + 176, 169, color=MINT)
    y = panel(sl, 43, 212, 430, 214, "La pregunta del técnico")
    text(sl, 57, y+5, 398, 44, "¿Cuántas peticiones admite el plan Estándar?", size=17, color=TITLE, bold=True)
    text(sl, 57, y+64, 398, 38, "120 por minuto", size=25, color=MINT_L, bold=True)
    text(sl, 57, y+108, 398, 62, "La respuesta se puede contrastar en el documento 03-limites-y-cuotas-api, sección «Cuotas por plan de suscripción».", size=13, color=TEXT)
    y0 = panel(sl, 487, 212, 430, 214, "Cómo se construye la consulta con RAG")
    bullets(sl, 499, y0, 406, 176,
            ["1. Dividid el manual en secciones. Guardad el texto con su título y el identificador del documento.",
             "2. Un embedding representa el texto con números. pgvector guarda esos vectores en PostgreSQL.",
             "3. Convertid la pregunta en un vector con el mismo método y buscad las secciones más parecidas.",
             "4. Si hay evidencia, citad documento y sección. Por debajo del umbral, responded «no consta»."],
            size=11.5, space=7)
    en_vivo(sl, 43, 436, 874, "ingestar ×2 → 20 fragmentos   ·   chat \"¿…límite del plan Estándar?\" → cita   ·   chat \"¿…teletrabajo…?\" → «No consta»",
            size=9)
    takeaway(sl, "Añadid un documento, ingeridlo y probad dos preguntas. Una debe citar su sección y la otra debe devolver «no consta».",
             "En vuestro proyecto")
    footer(sl, block=4)
    nota(sl, "19:19", "19:25",
         "temario: «Deep-research + RAG… combinadas con recuperación de información propia». Esta es la parte de "
         "recuperación propia: el RAG de S10 en pequeño. Seguir la tubería de arriba con el documento 03. Explicar por "
         "qué el fragmento guarda título, sección y modelo: el primero y el segundo hacen posible la cita; el modelo "
         "evita mezclar vectores de modelos distintos (un error silencioso: la búsqueda devolvería basura con buena "
         "puntuación). El corpus son los mismos diez documentos ficticios de AetherCloud de S10. Recordar que en el "
         "perfil doble no hay modelo de embeddings: con S20_PERFIL=real se usa gemini-embedding-2 a 768 dimensiones "
         "(no ejecutado en la preparación). Cerrar con el umbral: la recuperación siempre devuelve «el más parecido»; "
         "si su similitud no llega a 0,20, el agente dice que no consta. La gráfica con las ocho preguntas medidas "
         "está en el anexo A2 (diapositiva 33).",
         vivo="«uv run python -m agente.cli ingestar» dos veces (sigue en 20). Después, la pregunta del plan Estándar "
              "(cita) y la de teletrabajo («No consta»). La consulta SQL de comandos.md, solo si sobra tiempo.",
         pregunta="«¿Qué pasaría si indexáis con un modelo y consultáis con otro?»",
         fuentes="proyecto-final/agente/rag.py (fragmentar, ingestar) y esquema.sql; tests/test_rag.py. Corpus: "
                 "datos/corpus/PROCEDENCIA.md (copia de 3-rag/lab/corpus/aethercloud-s10). Modelo de embeddings del "
                 "perfil real: documentación de la Gemini API, «Embeddings» (ai.google.dev/gemini-api/docs/embeddings, "
                 "consultada el 16/11/2026).",
         imagenes="Logotipo de PostgreSQL (postgresql.org). Iconos genéricos de AWS Architecture Icons (documento, "
                  "código, tabla y SDK).")
    return sl


def s24_research(d):
    sl = d.slide(tag="research")
    header(sl, "Deep Research + RAG", "Deep Research: ¿qué investigamos fuera del ticket?",
           "Una investigación divide el tema en consultas, lee fuentes permitidas y reúne evidencias en un informe. Para el T-100 contrasta las reglas de HTTP con la política interna.")
    pasos = [("planificar", "divide el tema en consultas"), ("buscar", "solo en la lista blanca"),
             ("leer", "copia de aula o red"), ("extraer", "párrafos que responden"),
             ("verificar", "¿falta evidencia?"), ("informe", "completo o parcial")]
    w = (874 - 5 * 14) / 6
    for i, (t, s) in enumerate(pasos):
        x = 43 + i * (w + 14)
        box(sl, x, 134, w, 52, fill=CARD, line=BLOCK_COLORS[4] if i in (0, 5) else BORDER)
        text(sl, x + 10, 140, w - 20, 16, f"{i + 1} · {t}", size=10.5, color=TITLE, bold=True)
        text(sl, x + 10, 160, w - 20, 22, s, size=9, color=TEXT)
        if i < len(pasos) - 1:
            line(sl, x + w + 1, 160, x + w + 13, 160, color=BLOCK_COLORS[4])
    filas = [["Límite", "Valor"], ["Consultas por investigación", "3"], ["Fuentes leídas", "3"],
             ["Bytes por fuente", "1,5 MB"], ["Tiempo total", "30 s"], ["Llamadas al modelo", "0 doble · 1 real"]]
    table(sl, 43, 198, 300, [64, 36], filas, size=9.5, row_h=24, bold_cols=(0,))
    side_note(sl, 43, 354, 300, 72, "Por qué una lista blanca",
              "Reproducible y acotada. La búsqueda web abierta es una extensión.", accent=BLOCK_COLORS[4], size=10)
    y0 = panel(sl, 357, 198, 560, 228, "Informe real · tema «HTTP 429 Too Many Requests y cabecera Retry-After»",
               accent=BLUE)
    text(sl, 369, y0, 260, 12, "POLÍTICA INTERNA · RAG", size=8.5, color=MINT, bold=True)
    text(sl, 369, y0 + 15, 260, 96,
         "[03-limites-y-cuotas-api § Respuesta ante exceso de cuota] HTTP 429 con error_code RATE_LIMIT_EXCEEDED y "
         "cabecera Retry-After en segundos enteros.", size=10.5, color=TITLE)
    text(sl, 643, y0, 262, 12, "INFORMACIÓN PÚBLICA · LISTA BLANCA", size=8.5, color=BLUE, bold=True)
    text(sl, 643, y0 + 15, 262, 130,
         [{"runs": [("[rfc6585-429] ", {"bold": True, "color": BLUE}),
                    ("«The 429 status code indicates that the user has sent too many requests in a given amount of "
                     "time.»", {})], "space": 6},
          {"runs": [("[rfc9110-retry-after] ", {"bold": True, "color": BLUE}),
                    ('«Servers send the "Retry-After" header field to indicate how long the user agent ought to '
                     'wait…»', {})]}], size=10.5, color=TITLE, space=8)
    line(sl, 633, y0 + 2, 633, y0 + 150, color=BORDER, w=1, head="none")
    box(sl, 369, y0 + 158, 536, 32, fill="14222A", radius=4)
    text(sl, 379, y0 + 158, 520, 32, "estado: completo · faltan: [] · 2 fuentes · 520.105 bytes · 0,62 s · "
                                     "0 llamadas al modelo", size=9, font=MONO, color=MINT_L, bold=True, anchor="m")
    en_vivo(sl, 43, 436, 874, "S20_FUENTES=red uv run python -m agente.cli investigar   →   lee rfc-editor.org (solo la lista blanca)")
    takeaway(sl, "Añadid dos fuentes públicas permitidas. Revisad la cita interna y los extractos públicos antes de dar el informe por completo.", "En vuestro proyecto")
    footer(sl, block=5)
    nota(sl, "19:25", "19:29",
         "BLOQUE 5 de 7 · Deep Research (19:25–19:33). Temario: «Extensión del agente con capacidades de investigación "
         "autónoma combinadas con recuperación de información propia». Es el recorrido de S12 reducido a lo esencial y "
         "portado a Python: planificar consultas, buscar en una lista blanca, leer con límite de bytes, extraer los "
         "párrafos que responden, verificar si falta algo y redactar. En el perfil doble el informe usa una plantilla "
         "(0 llamadas); en el real, el modelo redacta una vez con las evidencias ya reunidas, sin navegar. El informe "
         "de la derecha es real: fuentes descargadas de rfc-editor.org el 17/11/2026 (S20_FUENTES=red); los extractos "
         "públicos se citan en su idioma original. Si una consulta no encuentra fuente, va a «faltan» y el informe "
         "sale parcial (hay un test).",
         vivo="solo si hay internet: «S20_FUENTES=red» con un trabajo pendiente (o «recorridos» con esa variable). "
              "Sin red, el mismo recorrido usa las copias de aula de datos/fuentes_publicas y da el mismo informe.",
         pregunta="«¿Qué haríais si la investigación encuentra una fuente pública que contradice la política "
                  "interna?» (Gana la política interna; la discrepancia se señala.)",
         fuentes=TEMARIO + " proyecto-final/agente/investigacion.py; datos/fuentes_publicas/catalogo.json. RFC 6585, "
                 "sección 4 (rfc-editor.org/rfc/rfc6585.txt) y RFC 9110, sección 10.2.3 (rfc-editor.org/rfc/rfc9110.txt). "
                 "Núcleo de investigación de S12: 3-rag/packages/research/src. Ejecución: evidencias/"
                 "recorridos-doble-postgres-red.json.",
         imagenes="sin imágenes externas: formas y tablas nativas.")
    return sl


def s25_trabajo(d):
    sl = d.slide(tag="trabajo")
    header(sl, "Deep Research + RAG", "¿Quién termina la investigación pendiente?",
           "Un ejecutor recoge trabajos de una cola en PostgreSQL y guarda sus resultados. El chat devuelve el identificador de inmediato para que el usuario pueda consultar el informe después.")
    chip(sl, 43, 156, 112, 30, "pendiente", fill=CARD2, color=TITLE, size=10, font=MONO, radius=5, line=BORDER)
    line(sl, 157, 171, 189, 171, color=BLOCK_COLORS[4])
    chip(sl, 191, 156, 112, 30, "en_curso", fill=CARD2, color=TITLE, size=10, font=MONO, radius=5, line=BORDER)
    for i, (e, f, c) in enumerate([("completo", GREEN_BG, MINT_L), ("parcial", AMBER_BG, AMBER),
                                   ("error", CORAL_BG, CORAL)]):
        y = 134 + i * 26
        line(sl, 305, 171, 339, y + 11, color=BLOCK_COLORS[4], w=1.25)
        chip(sl, 341, y, 100, 22, e, fill=f, color=c, size=9.5, font=MONO, radius=4)
    text(sl, 43, 192, 140, 24, "lo registra el agente", size=8.5, color=MUTED)
    text(sl, 191, 192, 140, 24, "lo toma el ejecutor\n(SKIP LOCKED)", size=8.5, color=MUTED)
    y0 = panel(sl, 467, 134, 450, 86, "Idempotencia", accent=BLOCK_COLORS[4])
    text(sl, 479, y0, 426, 14, "clave = sha256(thread_id | tema normalizado)", size=9.5, font=MONO, color=MINT_L,
         bold=True)
    text(sl, 479, y0 + 18, 426, 32, "Misma conversación y mismo tema = mismo trabajo. UNIQUE(clave) en PostgreSQL.",
         size=9.5, color=TEXT)
    filas = [["Paso", "Comando", "Salida real"],
             ["1 · Turno del agente", 'chat "$CASO" --thread caso', "«He registrado la investigación INV-b6055bd5 "
                                                                    "(estado: pendiente).»"],
             ["2 · Ejecutor", "agente.cli investigar", '{"procesados": ["INV-b6055bd5"]}'],
             ["3 · Misma pregunta", 'chat "$CASO" --thread caso', "«Investigación INV-b6055bd5 (completo): … "
                                                                  "[rfc6585-429] … [rfc9110-retry-after]»"],
             ["4 · Ejecutor otra vez", "agente.cli investigar", '{"procesados": []} · no se duplica']]
    table(sl, 43, 232, 874, [17, 27, 56], filas, size=9.5, row_h=36, bold_cols=(0, 1), font_cols={1: MONO},
          colors={1: MINT_L})
    en_vivo(sl, 43, 436, 874, "CASO=\"El ticket T-100 sigue abierto…\"  ·  chat  ·  investigar  ·  chat  ·  investigar --ver INV-…",
            size=9)
    takeaway(sl, "Guardad el INV del primer turno. Ejecutad investigar y repetid la petición: debéis recuperar ese mismo INV.", "En vuestro proyecto")
    footer(sl, block=5)
    nota(sl, "19:29", "19:33",
         "por qué un trabajo y no una llamada dentro de la petición: una investigación real puede durar más que el "
         "plazo de una API (recordar los 30 s de HTTP API en S17) y, si el proceso se reinicia, una tarea en memoria "
         "se pierde. Aquí el estado vive en la tabla trabajos. El ejecutor toma pendientes con FOR UPDATE SKIP LOCKED: "
         "dos ejecutores no toman el mismo (test test_dos_ejecutores_no_toman_el_mismo_trabajo). La clave idempotente "
         "evita pagar dos veces la misma investigación. Las salidas de la tabla son de la ejecución local del 16/11 "
         "(el identificador INV-… cambia en cada ejecución). En AWS el ejecutor es el segundo contenedor de la tarea.",
         vivo="los cuatro pasos de comandos.md (diapositiva 25) con S20_ALMACEN=postgres. Terminar con "
              "«investigar --ver INV-…» para enseñar el informe completo con consumo y límites.",
         pregunta="«¿Qué pasa si el ejecutor se cae a mitad de un trabajo?» (Queda en_curso: hace falta un plazo y un "
                  "reintento; es una mejora pendiente, no está implementada.)",
         fuentes="proyecto-final/agente/almacen.py (crear_trabajo, tomar_pendiente), investigacion.py "
                 "(procesar_pendientes) y esquema.sql; tests/test_investigacion.py y test_postgres.py. Decisión de "
                 "diseño: PLAN-S16-S20, sección 7, punto 7. " + EVIDENCIA,
         imagenes="sin imágenes externas: formas y tablas nativas.")
    return sl


PART3 = [s22_mcp, s23_ingesta, s24_research, s25_trabajo]
