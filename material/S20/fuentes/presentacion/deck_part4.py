"""Diapositivas 15–20: bloque 6 (observar y desplegar) y bloque 7 (entrega y cierre).

La tabla de límites está en el anexo (deck_anexo.py).
"""

from comun import AWS, EVIDENCIA, LAURA, TEMARIO
from deck_lib import *  # noqa: F401,F403

LANGFUSE_DOCS = ("Documentación oficial de Langfuse, integración con LangChain/LangGraph y «Sessions» (langfuse.com/"
                 "integrations/frameworks/langchain y langfuse.com/docs/observability/features/sessions, consultadas el "
                 "16/11/2026): CallbackHandler en config['callbacks'] y propagate_attributes(session_id, user_id) dentro "
                 "de una observación que envuelve la llamada. SDK de Python 5.2.0 fijado en uv.lock.")


def s15_observar(d):
    sl = d.slide(tag="observar")
    header(sl, "Integración con Langfuse", "Langfuse: ¿cómo seguimos exactamente este turno?",
           "Una traza agrupa las operaciones de una petición. Cada tramo muestra qué nodo o herramienta se ejecutó. El thread_id agrupa turnos y el request_id identifica la petición concreta.")
    lineas = ['{"evento": "turno",',
              ' "request_id": "a7d48423-7d4d-4256-…",',
              ' "thread_id": "lf-api-20261126-000655",',
              ' "ruta": ["inicio", "agente",',
              '          "herramientas", "agente"],',
              ' "herramientas": [{"nombre":',
              '   "consultar_ticket", "ok": true, "ms": 322}],',
              ' "perfil": "doble", "prompt_version": "v1",',
              ' "duracion_ms": 642, "usuario": "ana"}']
    codigo(sl, 43, 134, 430, 206, lineas, "Log del turno · salida real (terminal de uvicorn)", size=9.5)
    side_note(sl, 43, 350, 430, 76, "Lo que nunca va al log",
              "El texto del usuario, los tokens de acceso, el cuerpo de un error del proveedor y la URL de la base con "
              "su contraseña.", accent=CORAL, size=10)
    panel(sl, 487, 134, 430, 292)
    shot(sl, "langfuse-traza-s20.png", 499, 163, h=224, kind="traza",
         caption="Captura real · Langfuse Cloud · 26/11/2026", cap_w=205)
    text(sl, 679, 164, 226, 21, "Qué se ve en la traza", size=13, color=TITLE, bold=True)
    bullets(sl, 679, 192, 226, 138, [
        "Sesión = thread_id. Usuario = ana.",
        "Etiquetas: thepower, s20 y doble.",
        "Entrada y salida de los nodos. El texto del usuario llega a Langfuse.",
        "El perfil doble funciona sin tokens ni coste de modelo.",
    ], size=10.5, space=6)
    en_vivo(sl, 43, 436, 874, "Swagger: Authorize → POST /chat → Execute   ·   Langfuse: Sessions → Open trace → inicio → Preview",
            size=9)
    takeaway(sl, "Buscad vuestro hilo en Sessions. Abrid turno-agente y señalad qué herramienta aportó el ticket, la política y la investigación.",
             "En vuestro proyecto")
    footer(sl, block=6)
    nota(sl, "19:33", "19:37",
         "BLOQUE 6 de 7 · Observar y desplegar (19:33–19:42). Temario: «integración con lagfuse». Dos niveles. El log "
         "estructurado existe siempre (también en AWS, en CloudWatch) y basta para responder «qué nodos recorrió y qué "
         "herramientas usó» sin repetir la petición. Langfuse añade la traza completa como en S6: el turno envuelto en "
         "una observación de tipo agent, la sesión es el thread_id y el usuario es el autenticado. El 26/11 se "
         "comprobaron dos turnos de CLI y uno de API en el laboratorio europeo de S19. El log mostrado es "
         "el de la API y su request_id coincide con Metadata. La captura es del caso completo de CLI. "
         "Al abrir inicio → Preview aparece el texto de entrada. Usar datos "
         "ficticios. En doble no hay tokens ni coste de modelo.",
         vivo="Abrir Swagger con Langfuse activo. Autorizar a Ana en privado y enviar el caso completo del T-100 en un hilo nuevo. Mantener el bloque Curl fuera de la proyección. En Langfuse abrir Sessions, buscar el hilo y pulsar Open trace. Señalar inicio → Preview y las tres herramientas. Para comprobar Metadata, pausar la proyección.",
         pregunta="«Un alumno dice que el agente “a veces no cita”. ¿Qué buscaríais en el log?» (Las herramientas "
                  "del turno: si buscar_documentacion devolvió ok: false.)",
         fuentes="proyecto-final/agente/observabilidad.py y servicios.py (anotar). " + LANGFUSE_DOCS + " Telemetría "
                 "de S6: 1-langGraph/app/soporte/telemetry.py. " + EVIDENCIA,
         imagenes="captura propia del árbol de Langfuse Cloud EU (26/11/2026), recortada al árbol de la traza.")
    return sl


def s16_aws(d):
    sl = d.slide(tag="aws")
    header(sl, "Despliegue en AWS", "¿Dónde se ejecuta cada pieza en AWS?",
           "Docker empaqueta la aplicación en una imagen. ECR almacena esa imagen, ECS Fargate ejecuta sus contenedores y RDS conserva los datos de PostgreSQL.")
    nodo(sl, 43, 196, 122, 52, "g-user.png", "Tu IP /32", "puerto 8020", icon_s=26)
    box(sl, 181, 134, 420, 194, fill=None, line="5A7A86", dash=True)
    encajar(sl, "aws-vpc.png", 189, 140, 20, 20)
    text(sl, 215, 143, 300, 14, "VPC del laboratorio · tu Región", size=9, color=MUTED, bold=True)
    box(sl, 195, 166, 196, 150, fill=CARD, line=BORDER)
    text(sl, 205, 172, 180, 12, "SUBRED PÚBLICA", size=8, color=MUTED, bold=True)
    encajar(sl, "aws-fargate.png", 205, 190, 30, 30)
    text(sl, 243, 192, 140, 28, "Tarea ECS Fargate\n0,5 vCPU · 1 GB", size=9.5, color=TITLE, bold=True)
    chip(sl, 205, 232, 176, 26, "api · uvicorn :8020", fill=CARD2, color=MINT_L, size=9, font=MONO, radius=4,
         line=BORDER)
    chip(sl, 205, 266, 176, 26, "ejecutor · investigar", fill=CARD2, color=MINT_L, size=9, font=MONO, radius=4,
         line=BORDER)
    box(sl, 405, 166, 182, 150, fill=CARD, line=BORDER)
    text(sl, 415, 172, 170, 12, "SUBREDES PRIVADAS", size=8, color=MUTED, bold=True)
    encajar(sl, "aws-rds.png", 415, 190, 30, 30)
    text(sl, 453, 192, 130, 28, "RDS PostgreSQL\ndb.t4g.micro", size=9.5, color=TITLE, bold=True)
    text(sl, 415, 232, 164, 70, "Sin IP pública. Solo acepta el grupo de seguridad del agente.", size=9, color=TEXT)
    line(sl, 167, 222, 193, 222, color=MINT)
    line(sl, 383, 262, 403, 262, color=MINT)
    text(sl, 384, 246, 24, 12, "5432", size=7.5, color=MINT, align="c", check=False)
    servicios = [("aws-ecr.png", "ECR", "imagen por digest"), ("aws-secrets.png", "Secrets Manager",
                                                              "contraseña de RDS"),
                 ("aws-cloudwatch.png", "CloudWatch Logs", "log JSON · 3 días")]
    for i, (ic, t, s) in enumerate(servicios):
        nodo(sl, 181 + i * 143, 340, 134, 52, ic, t, s, icon_s=26, tsize=9.5)
    text(sl, 181, 400, 420, 26, "Servicios regionales que usa la tarea: fuera de la VPC.", size=9, color=MUTED)
    filas = [["Pieza", "Local", "AWS"],
             ["Imagen", "docker build", "ECR, por digest"],
             ["Config.", ".env", "variables de la tarea"],
             ["Clave BD", "ficticia", "Secrets Manager"],
             ["PostgreSQL", "Docker", "RDS privado"],
             ["Logs", "terminal", "CloudWatch"],
             ["Tokens", "de ejemplo", "propios"]]
    table(sl, 615, 134, 302, [30, 30, 40], filas, size=9, row_h=24, bold_cols=(0,))
    side_note(sl, 615, 318, 302, 108, "Ensayo verificado · 01/12/2026",
              "Desde el Mac: chat 401/200/404, cita RAG y MCP. El ejecutor completó un informe y "
              "CloudWatch registró las peticiones.", accent=MINT, size=9.5)
    en_vivo(sl, 43, 436, 874, "abrir infra/plantilla.json   ·   docker build -t thepower-s20-agente:local .   ·   docker run -p 8021:8020 …",
            size=9)
    takeaway(sl, "Seguid imagen → tarea → base → log en la evidencia del ensayo. Localizad el request_id de un chat atendido por la API.",
             "En vuestro proyecto")
    footer(sl, block=6)
    nota(sl, "19:37", "19:42",
         "temario: «despliegue en aws». Enlazar con S16 (contenedor en Fargate) y S17 (IAM y secretos). La plantilla "
         "crea una VPC propia, una tarea Fargate con dos contenedores de la misma imagen (API y ejecutor de "
         "investigaciones), una base RDS PostgreSQL privada con contraseña gestionada por RDS en Secrets Manager, logs "
         "con retención de tres días y la entrada restringida a una IPv4 /32. El servidor MCP no se despliega aparte: "
         "es un subproceso dentro del contenedor. El 01/12 se publicó la imagen linux/amd64 en ECR, la tarea de "
         "ingesta cargó 20 fragmentos en RDS 17.12 y desde el Mac se verificaron /health, chat 401/200/404, RAG "
         "con cita y MCP. El ejecutor completó una investigación y CloudWatch registró los identificadores. "
         "Guía y limpieza: docs/despliegue-aws.md.",
         vivo="abrir infra/plantilla.json (Parameters, BaseDatos, Tarea) y enseñar el resultado en "
              "evidencias/aws-ensayo-2026-12-01.md. Si da tiempo, arrancar la imagen en local.",
         pregunta="«¿Por qué la base no tiene IP pública si la API sí?»",
         fuentes="proyecto-final/infra/plantilla.json, Dockerfile y docs/despliegue-aws.md. Plantilla de S16: "
                 "4-produccion-ia/infra/s16/servicio.json. cfn-lint ejecutado con uvx el 16/11/2026: sin avisos.",
         imagenes=AWS)
    return sl


def s17_validar(d):
    sl = d.slide(tag="validar")
    header(sl, "Integración de todos los componentes", "¿Qué prueba demuestra que el proyecto funciona?",
           "Una prueba de aceptación describe un resultado que el usuario puede comprobar. Un test de integración verifica que piezas reales, como el agente y PostgreSQL, colaboran correctamente.")
    y0 = panel(sl, 43, 134, 430, 292, "Recorridos de aceptación · 16/11/2026")
    checks = ["Respuesta directa sin herramientas", "Ticket consultado por MCP", "Ticket inexistente dicho claro",
              "Respuesta con cita", "Rechazo sin fuentes", "Caso completo con tres herramientas",
              "Investigación sin duplicar", "Informe con fuentes públicas", "Memoria del hilo",
              "Aislamiento entre usuarios"]
    for i, c in enumerate(checks):
        x = 55 + (i % 2) * 206
        y = y0 + 2 + (i // 2) * 34
        circle(sl, x, y + 2, 16, MINT)
        text(sl, x, y + 3, 16, 14, "✓", size=9, color=DARK, bold=True, align="c", check=False)
        text(sl, x + 22, y, 180, 30, c, size=9.5, color=TITLE)
    box(sl, 55, y0 + 178, 406, 70, fill="14222A", radius=4)
    text(sl, 67, y0 + 184, 382, 60,
         [[("10 de 10 ", {"bold": True, "color": MINT_L}), ("en las tres configuraciones: memoria, PostgreSQL y "
                                                             "PostgreSQL con fuentes leídas en red.", {})],
          [("evidencias/recorridos-doble-*.json", {"font": MONO, "color": MINT_L, "bold": True, "size": 8.5})]],
         size=10, color=TEXT, space=4)
    niveles = [("Perfil real con modelo", "pendiente · falta la clave", 200, CORAL, CORAL_BG),
               ("Recorridos de aceptación", "10 comprobaciones · 3 configuraciones", 270, MINT, TAKE_BG),
               ("Integración con PostgreSQL", "5 tests · uv run pytest -m db", 340, BLUE, BLUE_BG),
               ("Tests sin red ni coste", "38 tests · uv run pytest · unos 4 s", 410, VIOLET, VIOLET_BG)]
    y = 134
    for t, s, w, c, f in niveles:
        x = 487 + (430 - w) / 2
        box(sl, x, y, w, 56, fill=f, line=c)
        text(sl, x + 8, y + 9, w - 16, 16, t, size=10.5, color=TITLE, bold=True, align="c")
        text(sl, x + 8, y + 29, w - 16, 16, s, size=9, color=c, align="c", bold=True)
        y += 62
    text(sl, 487, y + 4, 430, 28, "Además: ruff check y ruff format sin avisos · cfn-lint sin avisos · imagen Docker "
                                  "construida y arrancada.", size=9.5, color=MUTED, align="c")
    en_vivo(sl, 43, 436, 874, "uv run pytest   ·   uv run pytest -m db   ·   uv run python -m agente.cli recorridos --guardar")
    takeaway(sl, "Repetid los recorridos, guardad el JSON y explicad un caso con cita, una abstención y un acceso rechazado.", "En vuestro proyecto")
    footer(sl, block=7)
    nota(sl, "19:42", "19:45",
         "BLOQUE 7 de 7 · Entrega y cierre (19:42–20:00). Temario: «integración de todos los componentes». Conectar con "
         "S18 (tests automáticos en CI) y S19 (evaluación): la pirámide va de lo más barato y rápido (38 tests con "
         "dobles, sin red) al perfil con modelo, que requiere una clave y tiene coste de inferencia. No se facilitó "
         "una clave de Gemini para este ensayo. "
         "Los recorridos de aceptación son la evidencia de que los requisitos de la diapositiva 4 se cumplen; se "
         "guardan en JSON para entregarlos. Separar siempre lo verificado de lo pendiente.",
         vivo="«uv run pytest» (unos 4 s) y, con Docker, «uv run pytest -m db». Terminar con «recorridos --guardar».",
         pregunta="«¿Qué test añadiríais antes de pasar al perfil real?» (Uno marcado llm con presupuesto y un umbral "
                  "medido, como en S19.)",
         fuentes="proyecto-final/tests (test_mcp, test_rag, test_grafo, test_investigacion, test_api, test_postgres) y "
                 "agente/cli.py (recorridos). Resultados de la ejecución local del 16/11/2026: 38 pasados sin marca, 5 "
                 "con -m db, ruff y cfn-lint sin avisos. " + EVIDENCIA)
    return sl


def s18_enunciado(d):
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
    footer(sl, block=7)
    nota(sl, "19:45", "19:47",
         "«El encargo de la escuela es integrar todo lo aprendido en un único proyecto y entregarlo. Elegid vuestro caso, planificad qué datos necesitáis y seguid las flechas: la API recibe, el grafo decide y las herramientas reúnen la evidencia. La investigación debe combinar fuentes públicas con información propia. PostgreSQL conserva el hilo, Langfuse permite seguirlo y AWS aloja la aplicación». El T-100 es el ejemplo del profesor. El correo no fija formato, plazo, pesos ni qué recursos debe provisionar cada alumno.",
         pregunta="«En vuestro caso, ¿qué consultaría MCP y qué documento recuperaría RAG?»",
         fuentes=TEMARIO + " Transcripción en fuentes/temario-S20-original.txt. Síntesis didáctica del bloque recibido el 17/07/2026.",
         imagenes="Infografía con formas editables y logotipos del proyecto. " + AWS)
    return sl


def s19_entrega(d):
    sl = d.slide(tag="entrega")
    header(sl, "Entrega del proyecto final", "Qué se entrega y cómo se valora",
           "El temario pide la entrega del proyecto final. El formato, el plazo y la rúbrica están pendientes de "
           "confirmación. Estos son los criterios propuestos para orientar el trabajo.")
    y0 = panel(sl, 43, 134, 430, 178, "Qué se entrega")
    entregables = ["Repositorio o ZIP con un README: el caso y cómo ejecutarlo desde cero.",
                   "evidencias/recorridos-….json generado con --guardar.",
                   "Tus ocho preguntas (cinco con respuesta, tres sin) y su resultado.",
                   "Media página de límites: qué no hace, qué falló y qué mejorarías."]
    for i, e in enumerate(entregables, 1):
        badge(sl, 55, y0 + (i - 1) * 36 + 1, i, fill=MINT, d=17, size=8.5)
        text(sl, 80, y0 + (i - 1) * 36, 380, 32, e, size=10.5, color=TITLE)
    y1 = panel(sl, 43, 322, 430, 104, "Paso a paso · docs/ejercicio.md")
    pasos = ["1 Caso", "2 Datos", "3 MCP", "4 Prompt", "5 Memoria", "6 Citar o rechazar",
             "7 Investigar", "8 API y traza", "9 Nube"]
    x, y = 55, y1
    for p in pasos:
        w = len(p) * 5.6 + 18
        if x + w > 461:
            x, y = 55, y + 28
        chip(sl, x, y, w, 22, p, fill=CARD2, color=MINT_L, size=8.5, line=BORDER)
        x += w + 6
    filas = [["Criterio propuesto", "Peso"],
             ["Funcionamiento y recorrido completo", "25 %"],
             ["RAG, fuentes y rechazo", "20 %"],
             ["Memoria, aislamiento y límites", "15 %"],
             ["Herramienta MCP e investigación integrada", "15 %"],
             ["Observabilidad, evaluación y tests", "15 %"],
             ["Reproducción, despliegue, coste y documentación", "10 %"]]
    table(sl, 487, 134, 430, [82, 18], filas, size=10, row_h=26, bold_cols=(1,), colors={1: MINT_L})
    tag(sl, 487, 322, "propuesta", w=430, h=18, size=8.5)
    side_note(sl, 487, 348, 430, 78, "Sin claves ni datos personales",
              "Trabajad en el perfil doble y guardad las credenciales del laboratorio fuera del repositorio.", size=10.5)
    en_vivo(sl, 43, 436, 874, "Abrir docs/ejercicio.md   ·   chat: vuestro caso, un dato para MCP y un documento para RAG")
    takeaway(sl, "Elegid un caso pequeño y decidid qué evidencia enseñará que funciona.",
             "Siguiente paso")
    footer(sl, block=7)
    nota(sl, "19:47", "19:55",
         "temario: «Proyecto final: Entrega de este proyecto final». Lo que sí consta: el temario pide la entrega; las "
         "prácticas de cada sesión son opcionales (Laura, 04/11) y a los alumnos se les dijo que lo obligatorio es el "
         "proyecto final (correo de José del 03/11). Lo que NO consta: formato, fecha límite y rúbrica. Presentar los "
         "entregables y los pesos como propuesta pendiente de confirmar con la escuela, sin dar una fecha. Abrir "
         "docs/ejercicio.md y explicar el orden: caso, datos, herramienta y prompt; después memoria, RAG, "
         "investigación y API. Pedir dos ejemplos en el chat. Explicar cómo presentar los recorridos, las preguntas "
         "propias y los límites. Reservar el resto del bloque para dudas sobre la entrega.",
         vivo="abrir proyecto-final/docs/ejercicio.md. Pedir dos casos con un dato de negocio y un documento. "
              "Enseñar una cita y una abstención como ejemplos de prueba.",
         pregunta="«¿Qué dato consultaría vuestro agente con MCP y qué documento citaría con RAG?»",
         fuentes=TEMARIO + " " + LAURA + " Correo de José del 03/11/2026 en el mismo hilo (citado en 1a1a6346ce2eb942): "
                 "«lo obligatorio es el proyecto final». Propuesta de valoración: PLAN-S16-S20, sección 7 («Material y "
                 "propuesta de valoración»).")
    return sl


def s20_cierre(d):
    sl = d.slide(BG_SECTION, tag="cierre")
    img(sl, "thepower-logo.png", 38, 34, h=30)
    text(sl, 43, 84, 300, 14, "CIERRE", size=10, color=MINT, bold=True)
    text(sl, 43, 102, 520, 44, "Lo que nos llevamos", size=32, font=SERIF, color=TITLE)
    puntos = ["Un agente es un grafo con estado: el modelo propone y el código decide.",
              "Cada fuente tiene su contrato: tickets por MCP, política por RAG, lo público por investigación.",
              "thread_id identifica la conversación; su dueño, guardado en la base, autoriza.",
              "Citar o rechazar: «no consta» e «informe parcial» son respuestas correctas.",
              "Lo que tarda es un trabajo con estado: repetir la petición no lo duplica.",
              "«Funciona» = recorridos de aceptación que cualquiera puede repetir."]
    y = 158
    for i, p in enumerate(puntos):
        circle(sl, 43, y, 22, MINT_L)
        text(sl, 43, y + 3, 22, 16, str(i + 1), size=10.5, color=DARK, bold=True, align="c", check=False)
        text(sl, 76, y + 1, 470, 44, p, size=12, color=TITLE)
        y += 50
    box(sl, 584, 130, 333, 336, fill="1A463C", radius=8)
    text(sl, 604, 146, 300, 40, "¿Preguntas?", size=30, font=SERIF, color=MINT_L)
    text(sl, 604, 198, 300, 12, "PARA COMPROBAR", size=9, color=MINT, bold=True)
    preguntas = ["¿Dónde está el límite de herramientas por turno?",
                 "¿Qué responde la API si usas el thread_id de otra persona?",
                 "¿Qué devuelve la investigación si no encuentra fuente?"]
    bullets(sl, 604, 216, 300, 96, preguntas, size=10.5, color=TITLE, mark_color=MINT, space=4)
    text(sl, 604, 322, 300, 12, "ÚLTIMA SESIÓN DEL PROGRAMA", size=9, color=MINT, bold=True)
    text(sl, 604, 338, 300, 40, "Gracias por el curso. Tomad un caso pequeño y usad las pruebas para respaldar la entrega.",
         size=10.5, color=TITLE)
    text(sl, 604, 388, 300, 12, "MATERIALES DE S20", size=9, color=MINT, bold=True)
    text(sl, 604, 404, 300, 56, "proyecto-final: código, tests, guion, comandos y práctica paso a paso; y esta "
                                "presentación.", size=10.5, color=TITLE)
    nota(sl, "19:55", "20:00",
         "dos minutos de recapitulación y tres de preguntas. Leer los seis puntos y pedir a un alumno que recorra en "
         "voz alta el dibujo de la diapositiva 5 nombrando qué pieza toca cada paso del caso T-100. RESPUESTAS: límite "
         "de herramientas → grafo.py, S20_MAX_HERRAMIENTAS; thread_id ajeno → 404 «Conversación no encontrada»; sin "
         "fuente → informe parcial con la lista «faltan». SI NADIE PREGUNTA: «¿Cómo paso al perfil real?» "
         "(S20_PERFIL=real, clave en una variable, reingestar y volver a medir el umbral) y «¿Puedo cambiar MCP por una "
         "función Python?» (funcionaría, pero no cubre el temario: hace falta una llamada MCP real con descubrimiento). "
         "Al terminar: «docker compose down» (conserva los datos) y cerrar uvicorn. Es la última sesión del grupo L/X. Después de "
         "esta diapositiva empieza el anexo (21–24): no avanzar salvo que alguien pregunte.",
         pregunta="las tres del recuadro «Para comprobar».",
         fuentes="guion de S20 (proyecto-final/docs/guion-clase.md). " + TEMARIO,
         imagenes="logotipo de thePower (recurso original del curso).")
    return sl


PART4 = [s15_observar, s16_aws, s17_validar, s18_enunciado, s19_entrega, s20_cierre]
