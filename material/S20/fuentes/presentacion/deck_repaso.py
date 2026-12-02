"""Repaso visual previo a la demo. Cada lámina dedica un minuto a un concepto del proyecto."""

from dataclasses import dataclass
from functools import partial

from deck_lib import (
    AMBER, BLUE, BORDER, CARD, MINT, MINT_L, TEXT, TITLE, box, encajar,
    footer, header, line, nota, text,
)


@dataclass(frozen=True)
class Concepto:
    tema: str
    titulo: str
    definicion: str
    forma: str
    piezas: tuple
    accion: str
    prueba: str
    decir: str
    archivo: str


CONCEPTOS = [
    Concepto(
        "Prompt y configuración", "¿Qué necesita el agente antes de decidir?",
        "El prompt de sistema fija su papel y sus instrucciones. La configuración selecciona el perfil y los límites con los que se ejecuta.",
        "entradas", (
            ("g-document.png", "Instrucciones", "Cita la política y reconoce cuándo falta evidencia."),
            ("g-user.png", "Petición e historial", "El técnico pregunta por los errores 429 del T-100."),
            ("langgraph-icon.png", "Agente", "Elige la siguiente acción con el perfil configurado.")),
        "Definid el papel del agente y una versión del prompt para vuestro caso.",
        "En la respuesta podéis identificar el perfil y la versión utilizados.",
        "Un técnico necesita una recomendación con fuentes. Esa es la tarea. El prompt explica cómo debería responder el modelo y la configuración fija, por ejemplo, cuántas herramientas puede usar. En el aula usamos reglas para repetir las decisiones.",
        "agente/prompts.py y agente/config.py"),
    Concepto(
        "LangGraph y herramientas", "¿Quién decide qué paso viene después?",
        "Un grafo conecta funciones que comparten un estado. Una arista condicional examina la salida del agente para elegir el próximo nodo.",
        "bifurcacion", (
            ("langgraph-icon.png", "Nodo agente", "Lee el historial y produce una respuesta o una petición de herramienta."),
            ("g-user.png", "Si ya hay respuesta", "«Hola» termina en END."),
            ("g-gear.png", "Si pide una herramienta", "Consulta T-100 y devuelve el resultado al agente.")),
        "Conectad inicio, agente y herramientas. Comprobad el presupuesto antes de ejecutar.",
        "El saludo termina directamente. La ruta del ticket pasa por herramientas y regresa al agente.",
        "El estado viaja por las flechas. Seguid primero un saludo. Ahora seguid una consulta del ticket: el agente pide una acción y vuelve a decidir cuando recibe el dato. Más adelante abriremos las líneas que construyen exactamente este bucle.",
        "agente/grafo.py y agente/herramientas.py"),
    Concepto(
        "Model Context Protocol", "¿Cómo se pide un dato al sistema de negocio?",
        "MCP es un protocolo para descubrir e invocar herramientas y leer recursos que publica un servidor.",
        "camino", (
            ("g-client.png", "Cliente MCP", "Descubre consultar_ticket y el esquema de su argumento."),
            ("mcp-icon.png", "Servidor MCP", "Recibe T-100 por stdio y valida el identificador."),
            ("g-data-table.png", "Sistema de tickets", "Aporta el estado actual. La respuesta cita ticket:T-100.")),
        "Publicad una herramienta de lectura con un argumento validado. Adaptadla a vuestro dato.",
        "Un ID existente devuelve el registro. Un ID válido que falta devuelve no_encontrado.",
        "Si mañana cambia el estado del T-100, quiero preguntárselo al sistema de tickets. El cliente descubre la herramienta, el servidor valida qué registro pedimos y el dato vuelve al turno. En una biblioteca la misma operación podría consultar un préstamo.",
        "servidor_mcp/tickets.py y agente/mcp_cliente.py"),
    Concepto(
        "RAG, embeddings y pgvector", "¿De qué documento sale esta respuesta?",
        "RAG recupera texto propio para fundamentar la respuesta. Un embedding representa el texto con números y pgvector permite buscar fragmentos similares en PostgreSQL.",
        "camino", (
            ("g-document.png", "Preparar el corpus", "Dividid el manual en secciones y conservad título e identificador."),
            ("g-magnifier.png", "Buscar evidencia", "Vectorizad la pregunta con el mismo método y aplicad el umbral."),
            ("g-source-code.png", "Citar la sección", "Plan Estándar: 120 peticiones por minuto. Fuente: manual de cuotas.")),
        "Ingerid vuestros documentos y probad una pregunta cubierta y otra ajena al corpus.",
        "La primera respuesta permite abrir la sección citada. La segunda indica que faltan datos.",
        "El ticket dice que hubo errores 429. Para saber cuántas peticiones admite el plan, buscamos la política de cuotas. El vector ayuda a localizar un fragmento; la cita permite a la persona verificar el texto. Una coincidencia débil debe acabar en abstención.",
        "agente/rag.py, esquema.sql y datos/corpus/"),
    Concepto(
        "PostgreSQL y memoria", "¿Cómo continúa una conversación tras reiniciar?",
        "Un checkpoint guarda el estado del grafo entre turnos. El hilo identifica la conversación y su propietario determina quién puede recuperarla.",
        "camino", (
            ("g-user.png", "Ana abre un hilo", "Pregunta por T-200. El servicio registra a Ana como propietaria."),
            ("postgresql.png", "PostgreSQL", "Guarda el checkpoint asociado al thread_id."),
            ("g-server.png", "Otro proceso", "Con el mismo hilo, Ana pregunta «¿qué ticket veíamos?» y recupera T-200.")),
        "Persistid los checkpoints y comprobad el propietario antes de cargar el historial.",
        "Ana recuerda T-200 después de reiniciar. Luis recibe 404 al acceder al hilo de Ana por la API.",
        "El historial que veis en pantalla debe sobrevivir al proceso. Para demostrarlo abrimos otro proceso y reutilizamos el hilo de Ana. Después cambiamos solo la identidad. Tener el identificador del hilo no concede acceso.",
        "agente/almacen.py, agente/servicios.py y esquema.sql"),
    Concepto(
        "Deep Research y ejecutor", "¿Qué ocurre entre el encargo y el informe?",
        "Una investigación autónoma planifica consultas, lee fuentes permitidas y extrae evidencias. Un proceso ejecutor completa el trabajo fuera de la petición de chat.",
        "entradas", (
            ("g-globe.png", "Investigación pública", "El ejecutor consulta las fuentes permitidas sobre 429 y Retry-After."),
            ("g-document.png", "Recuperación propia", "El RAG aporta la sección aplicable del manual."),
            ("g-logs.png", "Informe INV", "Conserva ambos orígenes y explica qué evidencia falta.")),
        "Registrad el trabajo en la cola, limitad tiempo y fuentes y consultad su identificador.",
        "Repetir la petición recupera el mismo INV. Si falta la política interna, el informe queda parcial.",
        "El chat registra el encargo y devuelve un INV. El ejecutor trabaja después. En el informe podéis distinguir qué proviene del estándar público y qué procede de vuestra política. Comprobad ambas columnas antes de llamar completo al resultado.",
        "agente/investigacion.py y agente/almacen.py"),
    Concepto(
        "FastAPI y autenticación", "¿Cómo puede otra aplicación hablar con el agente?",
        "Un endpoint combina método y ruta. FastAPI valida el cuerpo de la petición y la aplicación usa la credencial para identificar al usuario.",
        "bifurcacion", (
            ("fastapi-icon.png", "POST /chat", "Swagger envía un mensaje, un thread_id y la credencial de laboratorio."),
            ("g-authuser.png", "Hilo propio", "Ana recibe 200, la respuesta y su request_id."),
            ("g-padlock.png", "Acceso rechazado", "Sin credencial válida: 401. Luis en el hilo de Ana: 404.")),
        "Exponed salud, chat, historial e investigación. Validar la identidad precede a leer el hilo.",
        "Probad en Swagger un turno autorizado y dos rechazos. Guardad los códigos HTTP.",
        "Swagger es el cliente que usamos para llamar a FastAPI. La credencial identifica a Ana y el hilo dice qué conversación quiere usar. Cuando Luis conoce ese mismo hilo, el servicio comprueba su propietario antes de devolver mensajes.",
        "agente/api.py y tests/test_api.py"),
    Concepto(
        "Observabilidad con Langfuse", "¿Cómo explicamos un turno después de ejecutarlo?",
        "El log registra un resumen estructurado. Una traza reúne los tramos del turno y permite abrir cada nodo o herramienta para inspeccionar lo sucedido.",
        "bifurcacion", (
            ("g-client.png", "Turno de Ana", "El servicio asigna un request_id a la petición sobre T-100."),
            ("g-json-script.png", "Log del servidor", "Ruta, herramientas y duración del turno."),
            ("langfuse-icon.png", "Traza en Langfuse", "La sesión corresponde al hilo. El árbol muestra las operaciones.")),
        "Enviad un caso ficticio por Swagger y localizad su sesión en vuestro proyecto Langfuse.",
        "El request_id coincide. En la traza podéis señalar qué herramienta consultó el ticket.",
        "Guardad dos identificadores distintos. El hilo agrupa la conversación; el request ID identifica una petición. La traza nos deja explicar por qué esa petición usó MCP y RAG sin ejecutar otra vez el agente.",
        "agente/observabilidad.py y docs/comandos.md"),
    Concepto(
        "Docker y AWS", "¿Qué servicio ejecuta cada pieza en AWS?",
        "La infraestructura de referencia se declara con CloudFormation. Una imagen Docker contiene el código de la API y del ejecutor, que se arrancan con comandos distintos.",
        "aws", (
            ("aws-ecr.png", "ECR", "Almacena la imagen por digest."),
            ("aws-fargate.png", "ECS Fargate", "Ejecuta la API y el trabajador."),
            ("aws-rds.png", "RDS PostgreSQL", "Guarda hilos, fragmentos y trabajos.")),
        "Seguid la plantilla y las evidencias del ensayo. La escuela confirmará qué ejecución individual se exige.",
        "La API responde, RDS contiene el corpus y el request_id del chat aparece en CloudWatch.",
        "Al construir la imagen todavía no hay un servidor. ECR guarda la imagen y ECS Fargate arranca los procesos. RDS conserva los datos en subredes privadas. Secrets Manager suministra la contraseña, los roles IAM conceden los permisos y CloudWatch recibe los logs. En clase veremos la evidencia del despliegue retirado.",
        "Dockerfile, infra/plantilla.json y docs/despliegue-aws.md"),
    Concepto(
        "Evaluación, CI y entrega", "¿Qué evidencia puede repetir otra persona?",
        "Una prueba de aceptación describe un resultado observable para el usuario. Las pruebas de integración comprueban que las piezas trabajan juntas.",
        "camino", (
            ("g-gear.png", "Probad las piezas", "Comprobad la herramienta, el RAG y la memoria con PostgreSQL."),
            ("g-user.png", "Recorred el caso", "Ejecutad un turno completo y otro sin evidencia suficiente."),
            ("g-json-script.png", "Guardad resultados", "Conservad las fuentes, los rechazos y el JSON de aceptación.")),
        "Preparad un README reproducible y anotad los resultados y límites de vuestro caso.",
        "Otra persona arranca el proyecto y reproduce una cita, una abstención y el aislamiento entre usuarios.",
        "Un test verde nos dice qué afirmación se ha comprobado. Elegid una que cualquiera pueda repetir, por ejemplo que Luis recibe 404 en el hilo de Ana. GitHub Actions repite las pruebas y empaqueta el proyecto. El despliegue en AWS tiene su propia evidencia.",
        "agente/cli.py, tests/ y docs/ejercicio.md"),
]


def tarjeta(sl, x, y, w, h, pieza, acento=MINT):
    icono, titulo, detalle = pieza
    box(sl, x, y, w, h, fill=CARD, line=acento, radius=5)
    encajar(sl, icono, x+13, y+14, 33, 33)
    text(sl, x+56, y+14, w-69, 33, titulo, size=15, color=TITLE, bold=True)
    text(sl, x+14, y+55, w-28, h-62, detalle, size=12, color=TEXT)


def dibujar(sl, c):
    if c.forma in ("camino", "aws"):
        y, h = (145, 114) if c.forma == "aws" else (183, 142)
        for i, pieza in enumerate(c.piezas):
            x = 43+i*301
            tarjeta(sl, x, y, 272, h, pieza)
            if i < 2:
                line(sl, x+272, y+h/2, x+300, y+h/2, color=MINT, w=2)
        if c.forma == "aws":
            soportes = [
                ("aws-vpc.png", "VPC", "Aísla la base en subredes privadas."),
                ("aws-secrets.png", "Secrets Manager + IAM", "Entregan la clave con permisos acotados."),
                ("aws-cloudwatch.png", "CloudWatch Logs", "Conserva el registro del turno."),
            ]
            for i, pieza in enumerate(soportes):
                tarjeta(sl, 43+i*301, 270, 272, 100, pieza, BLUE)
    else:
        entra = c.forma == "entradas"
        x_doble, x_uno = (43, 560) if entra else (563, 43)
        pares = c.piezas[:2] if entra else c.piezas[1:]
        tarjeta(sl, x_uno, 185, 352, 140, c.piezas[2] if entra else c.piezas[0], AMBER)
        for i, pieza in enumerate(pares):
            y = 131+i*124
            tarjeta(sl, x_doble, y, 352, 114, pieza)
            y_centro = y+57
            if entra:
                line(sl, x_doble+352, y_centro, 480, y_centro, color=MINT, head=None)
            else:
                line(sl, 480, y_centro, x_doble, y_centro, color=MINT)
        line(sl, 480, 188, 480, 312, color=MINT, head=None)
        if entra:
            line(sl, 480, 255, x_uno, 255, color=MINT)
        else:
            line(sl, x_uno+352, 255, 480, 255, color=MINT, head=None)


def repasar(d, indice, concepto):
    sl = d.slide(tag="repaso")
    header(sl, concepto.tema, concepto.titulo, concepto.definicion)
    dibujar(sl, concepto)
    for x, etiqueta, frase, color in [(43, "En vuestro proyecto", concepto.accion, MINT),
                                      (487, "Cómo comprobarlo", concepto.prueba, BLUE)]:
        box(sl, x, 387, 430, 98, fill=CARD, line=BORDER)
        text(sl, x+12, 398, 405, 15, etiqueta.upper(), size=9.5, color=color, bold=True)
        text(sl, x+12, 419, 405, 58, frase, size=13, color=TITLE)
    footer(sl, block=1)
    nota(sl, f"18:{33+indice:02}", f"18:{34+indice:02}", concepto.decir + " Para vuestro proyecto: " + concepto.accion,
         vivo="Seguir el dibujo con el cursor. La ejecución práctica viene después del repaso.",
         pregunta="¿Cómo lo comprobaríais en vuestro caso? " + concepto.prueba, fuentes="proyecto-final/" + concepto.archivo,
         imagenes="Iconos y logotipos del curso, documentados en material/S20/fuentes.md.")


REPASO = [partial(repasar, indice=i, concepto=c) for i, c in enumerate(CONCEPTOS)]
