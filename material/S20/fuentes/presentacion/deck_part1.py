"""Diapositivas 1–16: apertura y bloque 1 (el proyecto: piezas y planificación, y arquitectura)."""

from deck_repaso import REPASO
from comun import AWS, DOBLE, EVIDENCIA, LAURA, LOGOS, PROYECTO, TEMARIO
from deck_lib import *  # noqa: F401,F403


def s01_portada(d):
    sl = d.slide(BG_SECTION, "portada")
    img(sl, "thepower-logo.png", 38, 34, h=32)
    text(sl, 43, 104, 420, 14, "S20 · AI ENGINEER", size=10, color=MINT, bold=True)
    text(sl, 43, 124, 450, 92, "Proyecto final:\nagente conversacional", size=36, font=SERIF, color=TITLE)
    text(sl, 43, 226, 425, 78,
         "Integramos en un solo proyecto lo aprendido en el curso: un agente LangGraph que consulta tickets por MCP, "
         "responde con fuentes gracias al RAG, investiga con límites, recuerda en PostgreSQL, se observa con Langfuse "
         "y se expone con FastAPI, listo para AWS.", size=12.5, color=TEXT)
    text(sl, 43, 322, 420, 16, "José Antonio Nuevo", size=12.5, color=TITLE, bold=True)
    text(sl, 43, 342, 440, 34, "Miércoles 2 de diciembre de 2026 · grupo L/X\n18:30–20:00 · hora de Madrid",
         size=10.5, color=MUTED)
    box(sl, 497, 52, 420, 410, fill=BG, line="2A5246", radius=8)
    text(sl, 515, 70, 380, 14, "TECNOLOGÍAS QUE INTEGRAMOS", size=9, color=MINT, bold=True)
    items = [("langgraph-icon.png", "LangGraph"), ("mcp-icon.png", "MCP"), ("postgresql.png", "PostgreSQL"),
             ("fastapi-icon.png", "FastAPI"), ("langfuse-icon.png", "Langfuse"), ("aws-fargate.png", "AWS")]
    for i, (ic, lab) in enumerate(items):
        x = 515 + i * 64
        encajar(sl, ic, x + 12, 92, 40, 40)
        text(sl, x - 4, 138, 72, 14, lab, size=9, color=TITLE, align="c", bold=True)
    text(sl, 515, 172, 380, 12, "EL RECORRIDO DE UN TURNO", size=9, color=MINT, bold=True)
    flujo = ["cliente", "FastAPI", "grafo", "herramientas", "respuesta"]
    anchos = [56, 62, 50, 92, 74]
    x = 515
    for i, (f, w) in enumerate(zip(flujo, anchos)):
        chip(sl, x, 192, w, 22, f, fill=TAKE_BG, color=MINT_L, size=9.5, line="2A5246")
        if i < len(flujo) - 1:
            line(sl, x + w + 2, 203, x + w + 12, 203, color=MINT, w=1.25)
        x += w + 14
    filas = [("mcp-icon.png", "MCP", "trae los datos del ticket desde su propio servidor."),
             ("g-document.png", "RAG", "cita la política interna o dice que no consta."),
             ("g-globe.png", "Deep Research", "añade fuentes públicas, con límites.")]
    y = 228
    for ic, t, b in filas:
        encajar(sl, ic, 515, y, 22, 22)
        text(sl, 545, y + 3, 360, 16, [[(t + "  ", {"bold": True, "color": TITLE}), (b, {})]], size=10.5, color=TEXT)
        y += 30
    box(sl, 515, 330, 384, 114, fill=CARD, radius=6)
    text(sl, 527, 340, 360, 12, "CADA PIEZA VIENE DE UNA SESIÓN DEL CURSO", size=8.5, color=MUTED, bold=True)
    sesiones = ["S5 · LangGraph", "S6 · Langfuse", "S9 · PostgreSQL", "S10–S12 · RAG", "S15 · MCP",
                "S16–S17 · AWS"]
    for i, s in enumerate(sesiones):
        chip(sl, 527 + (i % 3) * 122, 362 + (i // 3) * 34, 116, 24, s, fill=CARD2, color=MINT_L, size=8.5,
             line="2A5246")
    nota(sl, "18:30", "18:31",
         "título del temario: «Proyecto final: Agente conversacional». Es la última sesión del programa para el grupo "
         "L/X. No presentamos tecnología nueva: juntamos en un proyecto pequeño lo que vimos por separado (LangGraph en "
         "S5, Langfuse en S6, PostgreSQL en S9, RAG y Deep Research en S10–S12, MCP en S15, AWS en S16–S17) y "
         "comprobamos que funciona junto. " + DOBLE,
         pregunta="«Si tuvierais que enseñar a alguien que vuestro agente funciona, ¿qué le enseñaríais?»",
         fuentes=TEMARIO + " Calendario: GUIA-DE-CLASES-2026.md (S20, 02/12, L/X). " + PROYECTO,
         imagenes=LOGOS)
    return sl


def s02_enunciado(d):
    sl = d.slide(tag="enunciado")
    header(sl, "El proyecto final · enunciado del temario",
           "Construid un agente conversacional de principio a fin",
           "Planificad un caso de uso y entregad una aplicación que responda a una petición combinando herramientas, investigación autónoma y documentación propia.")

    def pieza(x, y, ancho, icono, titulo, detalle, acento=MINT):
        box(sl, x, y, ancho, 76, fill=CARD, line=acento, radius=5)
        encajar(sl, icono, x + 12, y + 14, 33, 33)
        text(sl, x + 53, y + 10, ancho - 62, 22, titulo, size=14, bold=True, color=TITLE)
        text(sl, x + 53, y + 34, ancho - 62, 36, detalle, size=11, color=TEXT)

    text(sl, 43, 134, 450, 15, "CÓMO RESPONDE VUESTRA APLICACIÓN", size=9, bold=True, color=MINT)
    # La bifurcación representa dos capacidades del agente. Las líneas se dibujan detrás de las cajas.
    line(sl, 224, 240, 262, 240, color=MINT)
    line(sl, 441, 240, 457, 240, color=MINT)
    line(sl, 457, 197, 457, 285, color=MINT, head=None)
    line(sl, 457, 197, 476, 197, color=MINT)
    line(sl, 457, 285, 476, 285, color=MINT)
    line(sl, 712, 197, 730, 197, color=MINT)
    line(sl, 712, 285, 730, 285, color=MINT, head=None)
    line(sl, 730, 197, 730, 285, color=MINT, head=None)
    line(sl, 730, 240, 750, 240, color=MINT)
    pieza(43, 202, 181, "fastapi-icon.png", "Petición", "Exponed el chat mediante FastAPI.")
    pieza(262, 202, 179, "langgraph-icon.png", "Decisión", "Cread el grafo y su prompt.")
    pieza(476, 159, 236, "mcp-icon.png", "Herramientas MCP", "Conectad un módulo que consulte un dato de negocio.")
    pieza(476, 247, 236, "g-document.png", "Deep Research + RAG", "Investigad fuentes públicas y recuperad información propia.")
    pieza(750, 202, 167, "g-document.png", "Respuesta", "Reunid el dato y las evidencias.", AMBER)

    text(sl, 43, 344, 500, 15, "QUÉ SOSTIENE EL RECORRIDO", size=9, bold=True, color=MINT)
    pieza(43, 366, 277, "postgresql.png", "PostgreSQL", "Guardad el hilo y recuperad su estado en otro turno.")
    pieza(340, 366, 277, "langfuse-icon.png", "Langfuse", "Seguid una petición e identificad las herramientas que usó.")
    pieza(637, 366, 280, "aws-logo-dark.png", "AWS", "Desplegad la aplicación y comprobad que atiende la petición.")
    takeaway(sl, "Ejemplo del curso: consultar el T-100, citar la política de cuotas e investigar cómo reintentar tras un 429.", "Un turno")
    footer(sl, block=1)
    nota(sl, "18:31", "18:33",
         "«El encargo de la escuela es integrar todo lo aprendido en un único proyecto y entregarlo. Elegid vuestro caso, planificad qué datos necesitáis y seguid las flechas: la API recibe, el grafo decide y las herramientas reúnen la evidencia. La investigación debe combinar fuentes públicas con información propia. PostgreSQL conserva el hilo, Langfuse permite seguirlo y AWS aloja la aplicación». El T-100 es el ejemplo del profesor. El correo no fija formato, plazo, pesos ni qué recursos debe provisionar cada alumno.",
         pregunta="«En vuestro caso, ¿qué consultaría MCP y qué documento recuperaría RAG?»",
         fuentes=TEMARIO + " Transcripción en fuentes/temario-S20-original.txt. Síntesis didáctica del bloque recibido el 17/07/2026.",
         imagenes="Infografía con formas editables y logotipos del proyecto. " + AWS)
    return sl


def s13_encuesta(d):
    sl = d.slide(tag="encuesta")
    header(sl, "Antes de empezar", "Encuesta de S19 y plan de la sesión",
           "Un minuto para valorar la sesión anterior de tu grupo. A continuación recorreremos el proyecto final "
           "pieza a pieza: cada bloque explica un concepto y lo enseña funcionando.")
    box(sl, 43, 140, 250, 326, fill=CARD, line=BORDER)
    box(sl, 70, 156, 196, 196, fill="FFFFFF", radius=6)
    img(sl, "qr-ai-engineer.jpg", 78, 164, w=180, h=180)
    text(sl, 55, 362, 226, 18, "Encuesta de la sesión anterior · S19", size=11.5, color=TITLE, bold=True, align="c")
    text(sl, 55, 382, 226, 14, "Formulario de AI Engineer", size=10, color=MUTED, align="c")
    text(sl, 55, 402, 226, 50, "Valora S19, la sesión del lunes 30/11 (no la de hoy). Escanea el código con la "
                               "cámara del móvil.", size=10, color=TEXT, align="c")
    filas = [("18:30", "Apertura", "Encargo, repaso visual, encuesta y primera respuesta", 17, MUTED),
             ("18:47", "1 · Proyecto", "Planificación y arquitectura", 4, BLOCK_COLORS[0]),
             ("18:51", "2 · Agente", "Prompt, configuración, grafo y herramientas", 9, BLOCK_COLORS[1]),
             ("19:00", "3 · Memoria y API", "PostgreSQL, dueño del hilo y FastAPI", 12, BLOCK_COLORS[2]),
             ("19:12", "4 · MCP y RAG", "Servidor MCP propio, citas y rechazo", 13, BLOCK_COLORS[3]),
             ("19:25", "5 · Deep Research", "Investigación acotada como trabajo", 8, BLOCK_COLORS[4]),
             ("19:33", "6 · Observar y desplegar", "Traza del turno y despliegue en AWS", 9, BLOCK_COLORS[5]),
             ("19:42", "7 · Entrega y cierre", "Pruebas, montaje, entrega y preguntas", 18, BLOCK_COLORS[6])]
    text(sl, 312, 140, 60, 12, "HORA", size=8.5, color=MUTED, bold=True)
    text(sl, 385, 140, 180, 12, "BLOQUE", size=8.5, color=MUTED, bold=True)
    text(sl, 580, 140, 280, 12, "QUÉ HAREMOS", size=8.5, color=MUTED, bold=True)
    text(sl, 862, 140, 55, 12, "MIN", size=8.5, color=MUTED, bold=True, align="r")
    y = 156
    for t, b, desc, m, col in filas:
        box(sl, 312, y, 605, 35, fill=CARD)
        box(sl, 312, y, 4, 35, fill=col, radius=0)
        text(sl, 324, y + 10, 56, 16, t, size=11, font=MONO, color=MINT_L, bold=True)
        text(sl, 385, y + 10, 195, 16, b, size=11, color=TITLE, bold=True)
        text(sl, 580, y + 4, 275, 28, desc, size=10, color=TEXT, anchor="m")
        text(sl, 862, y + 10, 45, 16, str(m), size=11.5, color=col, bold=True, align="r")
        y += 39
    takeaway(sl, "Hoy todo corre en el perfil doble: sin modelo, sin claves y sin coste. Lo real es la integración.",
             "Formato")
    footer(sl)
    nota(sl, "18:43", "18:44",
         "dar un minuto para escanear. La encuesta evalúa S19, la sesión anterior del grupo L/X (lunes 30/11, "
         "evaluación y testing, impartida por José). Después, presentar la agenda: siete bloques que siguen un turno "
         "del agente desde la petición HTTP hasta la respuesta con fuentes, y terminan en cómo se entrega el proyecto. "
         "Formato pedido por la escuela: teoría y práctica a la vez. Cada bloque tiene una franja «EN VIVO» con el "
         "comando que se ejecuta. El bloque 7 dura 18 minutos para explicar el montaje y la entrega y resolver "
         "preguntas. Después del cierre hay un anexo de cuatro diapositivas: portada y tres detalles para preguntas. "
         + DOBLE,
         vivo="aún no. Tener abiertas dos terminales en proyecto-final/ y el contenedor de PostgreSQL arrancado.",
         pregunta="«¿Qué pieza del curso os costó más conectar con las demás?»",
         fuentes="QR de AI Engineer recibido de Laura el 19/10/2026 (Gmail 1a1533d7800144ad), el mismo que S16–S19, "
                 "sin modificar (SHA-256 29c9041e…). Laura pidió el QR «al inicio o al final de todas las» clases "
                 "(29/09/2026). " + LAURA,
         imagenes="QR de AI Engineer (material/S20/assets/qr-ai-engineer.jpg, copia byte a byte de material/S16/assets).")
    return sl


def _fuente(sl, x, y, w, h, icono, titulo, cuerpo, accent):
    box(sl, x, y, w, h, fill=CARD)
    box(sl, x, y, 3.5, h, fill=accent, radius=0)
    encajar(sl, icono, x + 14, y + (h - 30) / 2, 30, 30)
    text(sl, x + 56, y + 9, w - 66, 15, titulo, size=11, color=TITLE, bold=True)
    text(sl, x + 56, y + 27, w - 66, h - 32, cuerpo, size=9.5, color=TEXT)


def s14_caso(d):
    sl = d.slide(tag="caso")
    header(sl, "Caso conductor", "¿De dónde sale cada dato sobre el T-100?",
           "Un técnico quiere saber qué ocurrió, qué exige su empresa y cómo reintentar la petición. Cada pregunta tiene una fuente que podéis comprobar.")
    panel(sl, 43, 134, 420, 86, "La petición del técnico")
    text(sl, 55, 160, 396, 56,
         "«El ticket T-100 sigue abierto. Resume el problema, consulta la política aplicable y prepara una "
         "recomendación con fuentes. Si falta información pública, investígala.»",
         size=11.5, color=TITLE, font=SERIF, italic=True)
    _fuente(sl, 43, 228, 420, 60, "mcp-icon.png", "1 · Sistema de tickets → MCP",
            "Solo a través de un servidor MCP propio. T-100: abierto, plan Estándar, respuestas 429 en la carga "
            "nocturna.", BLOCK_COLORS[3])
    _fuente(sl, 43, 294, 420, 60, "g-document.png", "2 · Documentación interna → RAG",
            "Diez documentos ficticios de AetherCloud. La política de cuotas y del error 429 sale de aquí, con cita.",
            MINT)
    _fuente(sl, 43, 360, 420, 60, "g-globe.png", "3 · Información pública → Deep Research",
            "Lista blanca de fuentes: RFC 6585 (429) y RFC 9110 (Retry-After). Complementa; no sustituye.",
            BLOCK_COLORS[4])
    lineas = ['"herramientas": [',
              '    "consultar_ticket",',
              '    "buscar_documentacion",',
              '    "investigar"],',
              '"fuentes": [',
              '    "ticket:T-100",',
              '    "doc:03-limites-y-cuotas-api',
              '         § Respuesta ante exceso de cuota",',
              '    "web:rfc6585-429",',
              '    "web:rfc9110-retry-after"]']
    codigo(sl, 480, 134, 437, 198, lineas, "Lo que devuelve el agente · salida real", size=10.5)
    side_note(sl, 480, 340, 437, 80, "La regla",
              "Dato del ticket → solo del sistema de tickets. Política → solo de la documentación. Lo público "
              "complementa, pero nunca rellena una política que falte. Si falta una fuente, la respuesta lo dice: "
              "«no consta» o «informe parcial».", size=10)
    en_vivo(sl, 43, 436, 874, "chat \"$CASO\" --thread apertura   →   ticket, política con cita e investigación pendiente",
            size=9)
    takeaway(sl, "Elegid un dato que cambie, una política interna y una fuente pública que ayude a interpretar el problema.", "En vuestro proyecto")
    footer(sl)
    nota(sl, "18:44", "18:47",
         "el resultado primero. Leer la petición del técnico: es el caso que recorreremos toda la clase. Ejecutarla "
         "en vivo antes de explicar nada y decir: «durante una hora vamos a desmontar esta respuesta pieza a pieza». "
         "Señalar las tres fuentes y por qué no se mezclan: el ticket es un dato de negocio con su propio sistema (no "
         "lo leemos de un archivo, lo pedimos por MCP); la política es interna y solo vale la documentación propia "
         "(RAG); lo público ayuda a explicar la tecnología (qué es un 429, cómo se usa Retry-After) pero nunca "
         "sustituye una política que no exista. A la derecha, la salida real del proyecto para este caso (perfil "
         "doble) cuando el ejecutor ya ha terminado la investigación: tres herramientas y cuatro fuentes. En vivo la "
         "investigación sale «pendiente» y se pierde al cerrar el proceso en memoria. En el bloque 5 repetimos el "
         "caso con PostgreSQL y completamos el nuevo trabajo. Los tickets son ficticios.",
         vivo="con CASO ya definido en la terminal (comandos.md, «Antes de empezar»): «S20_ALMACEN=memoria uv run "
              "python -m agente.cli chat \"$CASO\" --thread apertura». Señalar ticket T-100, la cita "
              "[03-limites-y-cuotas-api § Respuesta ante exceso de cuota] y «He registrado la investigación INV-… "
              "(estado: pendiente)». Aún no es el modo clase: demo_clase.py se lanza en la diapositiva 16.",
         pregunta="«Si la documentación no dijera nada sobre el 429, ¿podría el agente usar la RFC como política?» "
                  "(No: diría que no consta en la documentación.)",
         fuentes="Caso definido en PLAN-S16-S20 (sección 7, «Caso y alcance»). Datos: proyecto-final/datos/tickets.json "
                 "y datos/corpus (copiado de 3-rag/lab/corpus/aethercloud-s10). " + EVIDENCIA,
         imagenes="Logotipo de MCP (repositorio modelcontextprotocol/modelcontextprotocol). Iconos genéricos de AWS "
                  "Architecture Icons (documento y globo).")
    return sl


def s15_planificar(d):
    sl = d.slide(tag="planificar")
    header(sl, "Introducción y planificación", "Cómo construir vuestro agente, paso a paso",
           "Elegid una pregunta que necesite datos de negocio y documentación propia. Construid una pieza cada vez y guardad el resultado de su prueba.")
    etapas = [
        ("1 · Elegid el caso", "Escribid quién pregunta, qué necesita y qué dato podéis consultar.", "Un compañero entiende la petición leyendo vuestro README."),
        ("2 · Conectad un dato", "Preparad tres registros y publicad una consulta en vuestro servidor MCP.", "Un identificador válido devuelve el dato y uno ausente queda señalado."),
        ("3 · Dibujad la decisión", "Definid el prompt y conectad los nodos de LangGraph.", "Un saludo termina directamente. La consulta del dato pasa por herramientas."),
        ("4 · Guardad y recuperad", "Persistid el hilo en PostgreSQL e indexad vuestros documentos para RAG.", "El hilo recuerda el dato tras reiniciar. La política aparece con su cita."),
        ("5 · Investigad y exponed", "Registrad el trabajo, ejecutadlo y consultad el informe desde la API.", "El informe reúne las dos fuentes. Repetir la petición recupera el mismo trabajo."),
        ("6 · Demostrad la entrega", "Seguid un turno en Langfuse, explicad el despliegue en AWS y ejecutad las pruebas.", "Guardad el JSON de aceptación y los resultados de vuestras ocho preguntas."),
    ]
    for i, (titulo, accion, prueba) in enumerate(etapas):
        x, y = 43 + (i % 3) * 295, 135 + (i // 3) * 155
        panel(sl, x, y, 284, 144)
        text(sl, x+12, y+11, 260, 21, titulo, size=14, color=MINT_L, bold=True)
        text(sl, x+12, y+40, 260, 48, accion, size=12, color=TITLE)
        text(sl, x+12, y+91, 260, 47, prueba, size=10.5, color=TEXT)
    takeaway(sl, "Completad una frase: mi usuario pregunta…, el dato sale de… y la regla está escrita en…", "Vuestro caso")
    footer(sl, block=1)
    nota(sl, "18:47", "18:49",
         "Decir: «Mirad primero el resultado de cada casilla. Para un agente de biblioteca, el préstamo se consulta en el sistema y la política de devolución se busca en el reglamento. Con esas dos fuentes ya puedo escribir una pregunta y decidir cómo probar la respuesta». Abrir el diagrama 01 del guion y seguir el turno desde la entrada hasta la base.",
         pregunta="«¿Qué dato cambiaría mañana aunque el reglamento siguiera igual?»",
         fuentes=TEMARIO + " proyecto-final/docs/ejercicio.md y docs/arquitectura.md.",
         imagenes="Esquema de elaboración propia en formas editables.")
    return sl


def s16_arquitectura(d):
    sl = d.slide(tag="arquitectura")
    header(sl, "Arquitectura", "¿Qué hace el agente cuando recibe una pregunta?",
           "Un agente conversacional usa el mensaje y el historial para elegir una acción y responder. En el perfil doble, unas reglas toman esa decisión.")
    nodo(sl, 43, 180, 120, 52, "g-client.png", "Cliente", "curl o CLI")
    line(sl, 165, 206, 181, 206, color=MINT)
    nodo(sl, 183, 180, 134, 52, "fastapi-icon.png", "FastAPI", "token → usuario")
    line(sl, 319, 206, 333, 206, color=MINT)
    box(sl, 335, 160, 162, 92, fill=TAKE_BG, line="2A5246")
    encajar(sl, "langgraph-icon.png", 345, 170, 30, 30)
    text(sl, 383, 174, 110, 16, "Grafo LangGraph", size=10.5, color=TITLE, bold=True)
    text(sl, 345, 206, 146, 40, "inicio → agente ⇄ herramientas\ncerebro: modelo o doble", size=8.5, color=TEXT)
    herramientas = ["consultar_ticket", "buscar_documentacion", "investigar"]
    destinos = [("mcp-icon.png", "Servidor MCP", "tickets.json · stdio"),
                ("postgresql.png", "RAG · pgvector", "20 fragmentos con cita"),
                ("g-globe.png", "Ejecutor de trabajos", "lista blanca de fuentes")]
    for i, (h, (ic, t, s)) in enumerate(zip(herramientas, destinos)):
        y = 136 + i * 50
        line(sl, 499, 206, 523, y + 22, color=MINT, w=1.25)
        chip(sl, 525, y, 168, 44, h, fill=CARD2, color=MINT_L, size=9.5, font=MONO, radius=5, line=BORDER)
        line(sl, 695, y + 22, 713, y + 22, color=MINT, w=1.25)
        nodo(sl, 715, y, 202, 44, ic, t, s, icon_s=24)
    box(sl, 43, 300, 274, 62, fill=CARD, line=BORDER, dash=True)
    encajar(sl, "langfuse-icon.png", 53, 315, 32, 32)
    text(sl, 95, 310, 214, 16, "Langfuse · opcional", size=10.5, color=TITLE, bold=True)
    text(sl, 95, 328, 214, 30, "una traza por turno; log JSON siempre", size=9, color=TEXT)
    line(sl, 360, 254, 290, 298, color=MUTED, w=1, dash=True)
    line(sl, 430, 254, 430, 298, color=MINT, head="both")
    box(sl, 335, 300, 582, 62, fill=CARD, line=BORDER)
    encajar(sl, "postgresql.png", 345, 314, 32, 32)
    text(sl, 387, 308, 520, 14, "PostgreSQL · lo que debe sobrevivir a un reinicio", size=10, color=TITLE, bold=True)
    tablas = [("checkpoints", "memoria"), ("conversaciones", "dueño"), ("fragmentos", "vector 768"),
              ("trabajos", "investigaciones")]
    for i, (t, s) in enumerate(tablas):
        chip(sl, 387 + i * 130, 330, 124, 22, f"{t} · {s}", fill=CARD2, color=MINT_L, size=8.5, line=BORDER)
    box(sl, 43, 374, 874, 42, fill=CARD)
    for i, ic in enumerate(["aws-fargate.png", "aws-rds.png", "aws-secrets.png", "aws-cloudwatch.png"]):
        encajar(sl, ic, 53 + i * 32, 383, 24, 24)
    text(sl, 189, 374, 718, 42,
         [[("En AWS  ", {"bold": True, "color": TITLE}),
           ("la misma imagen en ECS Fargate (API y ejecutor), PostgreSQL en RDS privado, secretos en Secrets "
            "Manager y logs en CloudWatch.", {})]], size=10, color=TEXT, anchor="m")
    en_vivo(sl, 43, 426, 874, "uv run python -m agente.cli recorridos      →   \"todo_ok\": true · 10 de 10")
    takeaway(sl, "Seguid una petición desde la CLI o FastAPI hasta la herramienta. Comprobad el resultado con recorridos.",
             "En vuestro proyecto")
    footer(sl, block=1)
    nota(sl, "18:49", "18:51",
         "seguir el dibujo de izquierda a derecha con el caso de T-100: el cliente llama a FastAPI con un token; la API "
         "traduce el token a un usuario y comprueba que el hilo es suyo; el grafo decide qué herramientas usar; cada "
         "herramienta habla con su fuente (MCP para tickets, pgvector para la documentación, un trabajo en PostgreSQL "
         "para la investigación). Abajo, lo que persiste (cuatro familias de tablas) y la observabilidad. La franja de "
         "AWS adelanta el bloque 6: la arquitectura no cambia, cambia dónde se ejecuta.",
         vivo="uv sync; después «uv run python -m agente.cli recorridos». Señalar las diez comprobaciones en verde. "
              "Dura unos segundos y no necesita Docker (perfil doble, almacén en memoria).",
         pregunta="«¿Qué pieza tendríais que tocar para cambiar de proveedor de modelos?» (Solo la configuración.)",
         fuentes="proyecto-final/docs/arquitectura.md. PLAN-S16-S20, sección 7 («Arquitectura propuesta»). " + EVIDENCIA,
         imagenes=LOGOS + " " + AWS)
    return sl


PART1 = [s01_portada, s02_enunciado, *REPASO, s13_encuesta, s14_caso, s15_planificar, s16_arquitectura]
