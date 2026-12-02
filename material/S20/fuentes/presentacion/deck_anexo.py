"""Anexo (diapositivas 31–34): no se presenta en la clase; se abre solo si alguien pregunta.

Son las tres diapositivas de detalle que se quitaron del recorrido para dejar margen de tiempo:
la llamada MCP paso a paso, el umbral de evidencia y la tabla de límites.
"""

from comun import EVIDENCIA
from deck_lib import *  # noqa: F401,F403
from deck_part3 import MCP_SDK


def anexo_portada(d):
    sl = d.slide(BG_SECTION, tag="anexo")
    img(sl, "thepower-logo.png", 38, 34, h=30)
    text(sl, 43, 84, 300, 14, "ANEXO", size=10, color=MINT, bold=True)
    text(sl, 43, 102, 600, 44, "Para preguntas", size=32, font=SERIF, color=TITLE)
    text(sl, 43, 154, 640, 40, "No se presentan en la clase. Cada una amplía una diapositiva del recorrido y trae el "
                               "comando para enseñarlo si alguien pregunta.", size=12.5, color=TEXT)
    filas = [("A1", "Qué ocurre en una llamada MCP: descubrir, comprobar, llamar", "amplía la diapositiva 22 · MCP"),
             ("A2", "Responder o rechazar: el umbral de evidencia", "amplía la diapositiva 23 · RAG"),
             ("A3", "Los límites están en el código, no en el prompt",
              "amplía las diapositivas 19, 22 y 24 · herramientas, MCP e investigación")]
    y = 216
    for i, (codigo_anexo, titulo, amplia) in enumerate(filas, 1):
        box(sl, 43, y, 874, 56, fill=CARD)
        box(sl, 43, y, 4, 56, fill=MINT, radius=0)
        chip(sl, 61, y + 14, 44, 28, codigo_anexo, fill=MINT_L, color=DARK, size=11, radius=4)
        text(sl, 121, y + 10, 600, 18, titulo, size=12.5, color=TITLE, bold=True)
        text(sl, 121, y + 31, 600, 16, amplia, size=10, color=MUTED)
        text(sl, 757, y + 19, 144, 18, f"diapositiva {d.n + i}", size=10.5, color=MINT_L, align="r", bold=True)
        y += 66
    nota(sl, None, None,
         "esta portada separa el anexo del recorrido. Si nadie pregunta, la clase termina en la diapositiva anterior "
         "(cierre) y no se llega aquí. Para saltar a una diapositiva del anexo durante la presentación, escribir su "
         "número y pulsar Enter (PowerPoint). Las tres se quitaron del recorrido para dejar margen: su idea principal "
         "ya se dice en la diapositiva que amplían y el modo clase ejecuta igualmente sus comandos (pasos 9 y 11).",
         fuentes="guion de S20 (proyecto-final/docs/guion-clase.md, «Si algo falla en directo» y «Anexo»).",
         imagenes="logotipo de thePower (recurso original del curso).")
    return sl


def a1_llamada(d):
    sl = d.slide(tag="llamada-mcp")
    header(sl, "Anexo A1 · Integración con MCP", "Qué ocurre en una llamada: descubrir, comprobar, llamar",
           "Cada llamada recorre el protocolo completo a la vista. Abrir un proceso por llamada es lento pero fácil de "
           "seguir; en producción se mantiene la sesión abierta o se usa un servidor remoto.")
    pasos = [("Arrancar el servidor como subproceso (stdio) e inicializar la sesión.", None),
             ("tools/list: descubrir qué herramientas publica y con qué esquema.", None),
             ("Comprobar nuestra lista blanca.", 'PERMITIDAS = {"consultar_ticket"}'),
             ("tools/call con un tiempo máximo.", "S20_MCP_TIMEOUT_S = 10"),
             ("Cualquier fallo se convierte en ErrorMCP: el grafo lo registra y sigue.", None)]
    y0 = panel(sl, 43, 134, 430, 292, "Cliente MCP del agente · mcp_cliente.py")
    y = y0 + 4
    for i, (t, c) in enumerate(pasos, 1):
        badge(sl, 55, y + 1, i, fill=MINT, d=18, size=9)
        text(sl, 83, y, 378, 32, t, size=11, color=TITLE)
        if c:
            text(sl, 83, y + 20, 378, 14, c, size=9.5, font=MONO, color=MINT_L, bold=True)
        y += 54 if c else 46
    filas = [["Llamada", "Resultado", "Lo decide"],
             ["consultar_ticket T-100", "ok: true y los datos", "servidor"],
             ["consultar_ticket T-999", "ok: false · no_encontrado", "servidor"],
             ["consultar_ticket T-1", "error de validación", "servidor (esquema)"],
             ["borrar_ticket", "no permitida; no sale del agente", "cliente (lista blanca)"],
             ["servidor colgado", "timeout → ErrorMCP", "cliente"]]
    table(sl, 487, 134, 430, [36, 40, 24], filas, size=9, row_h=24, font_cols={0: MONO}, colors={0: MINT_L},
          bold_cols=(0,))
    y1 = panel(sl, 487, 296, 430, 130, "Medido en local · 16/11/2026", accent=VIOLET)
    bullets(sl, 499, y1, 406, 96,
            ["≈ 0,25 s por llamada: casi todo es arrancar el proceso de Python.",
             "Descubrir herramientas: 0,29 s.",
             "6 tests con llamadas MCP reales por stdio (tests/test_mcp.py)."], size=10.5, mark_color=VIOLET, space=5)
    en_vivo(sl, 43, 436, 874, "chat \"¿Cómo está el ticket T-100?\"   ·   chat \"Consulta el ticket T-999\"   →   «…no existe en el sistema»",
            size=9, etiqueta="COMANDO")
    takeaway(sl, "La lista blanca está en el cliente: aunque el servidor publique más, el agente solo usa lo permitido.",
             "Idea guía")
    footer(sl, block=4)
    nota(sl, None, None,
         "amplía la diapositiva 22: el paso 9 del modo clase ya enseñó T-100, T-999, T-1 y la herramienta "
         "no permitida. Recorrer los cinco pasos con el código de agente/mcp_cliente.py. Insistir en dos ideas de seguridad MCP "
         "vistas en S15: no confiar ciegamente en lo que publica un servidor (lista blanca en el cliente) y poner "
         "siempre un tiempo máximo. La tabla distingue quién decide cada resultado: el servidor valida argumentos y "
         "dice si el ticket existe; el cliente decide qué herramientas puede usar el agente. Los tiempos son de la "
         "prueba local (Mac, Python 3.12): orientativos, no un compromiso de rendimiento.",
         vivo="los dos chats de la franja. En el de T-999, señalar que la herramienta devolvió ok: false y que la "
              "respuesta lo dice sin inventar datos.",
         pregunta="«¿Por qué T-1 lo rechaza el servidor y borrar_ticket el cliente?»",
         fuentes="proyecto-final/agente/mcp_cliente.py y servidor_mcp/tickets.py; tests/test_mcp.py. Mediciones: "
                 "ejecución local del 16/11/2026 (descubrir 0,29 s; llamar 0,25 s). " + MCP_SDK,
         imagenes="sin imágenes externas: formas y tablas nativas.")
    return sl


SIMILITUDES = [("Límite del plan Estándar", 0.404), ("Rollback en un canary", 0.357),
               ("Rotación de certificados", 0.302), ("Precio del plan Empresa", 0.232),
               ("Política de vacaciones", 0.192), ("Teletrabajo de empleados", 0.156),
               ("Soporte telefónico en Japón", 0.154), ("Tiempo en Madrid", 0.127)]
UMBRAL = 0.20


def a2_umbral(d):
    sl = d.slide(tag="umbral")
    header(sl, "Anexo A2 · Responder o rechazar", "Si el mejor fragmento no supera el umbral, no consta",
           "La recuperación siempre devuelve «el más parecido», aunque no tenga nada que ver. El umbral de evidencia "
           "convierte esa similitud en una decisión: responder con cita o decir que no consta.")
    y0 = panel(sl, 43, 134, 560, 292, "Similitud del mejor fragmento · valores medidos, perfil doble", accent=VIOLET)
    x0, ancho, escala = 225, 300, 300 / 0.45
    for i, (q, v) in enumerate(SIMILITUDES):
        y = y0 + 8 + i * 30
        responde = v >= UMBRAL
        text(sl, 55, y + 2, 166, 16, q, size=9.5, color=TITLE if responde else MUTED, align="r")
        box(sl, x0, y, ancho, 20, fill="14222A", radius=3)
        box(sl, x0, y, v * escala, 20, fill=MINT if responde else CORAL, radius=3)
        text(sl, max(x0 + v * escala, x0 + UMBRAL * escala + 2) + 6, y + 3, 60, 14, f"{v:.3f}".replace(".", ","),
             size=9, font=MONO,
             color=MINT_L if responde else CORAL, bold=True, check=False)
    xu = x0 + UMBRAL * escala
    line(sl, xu, y0 + 2, xu, y0 + 246, color=AMBER, w=1.5, head="none", dash=True)
    chip(sl, xu - 44, y0 + 248, 88, 16, "umbral 0,20", fill=AMBER, color=DARK, size=8, radius=3)
    text(sl, 55, y0 + 248, 150, 14, "responde", size=8.5, color=MINT, bold=True, check=False)
    text(sl, 120, y0 + 248, 80, 14, "rechaza", size=8.5, color=CORAL, bold=True, check=False)
    y1 = panel(sl, 617, 134, 300, 104, "Con evidencia · cita", fill=GREEN_BG, borde="2A5246")
    text(sl, 629, y1, 276, 70, "«Plan Estándar: hasta 120 peticiones por minuto…» "
                               "[03-limites-y-cuotas-api § Cuotas por plan de suscripción]", size=10.5, color=TITLE)
    y2 = panel(sl, 617, 246, 300, 82, "Sin evidencia · rechazo", accent=CORAL, fill=CORAL_BG, borde="5A3A32")
    text(sl, 629, y2, 276, 48, "«No consta en la documentación de AetherCloud: no puedo responder a eso con fuentes.»",
         size=10.5, color=TITLE)
    side_note(sl, 617, 336, 300, 90, "Margen estrecho",
              "0,232 frente a 0,192. Con un modelo real el umbral se vuelve a medir con preguntas reservadas (S19).",
              accent=AMBER, size=10.5)
    en_vivo(sl, 43, 436, 874, "chat \"¿Cuál es la política de teletrabajo de los empleados?\"   →   «No consta en la documentación…»",
            etiqueta="COMANDO")
    takeaway(sl, "«No consta» es una respuesta correcta; inventar con el fragmento más parecido no lo es.", "Idea guía")
    footer(sl, block=4)
    nota(sl, None, None,
         "amplía la diapositiva 23: el paso 11 del modo clase ya enseñó la cita y el «no consta». La gráfica es real: similitud coseno del mejor fragmento para ocho preguntas, medida el 16/11/2026 con el "
         "perfil doble. Las cuatro primeras tienen respuesta en el corpus; las cuatro últimas no. Con el umbral 0,20 "
         "todas aciertan, pero el margen es pequeño (0,232 frente a 0,192): el doble es una bolsa de palabras y "
         "«política» o «plan» aparecen en sitios que no responden. Ese umbral se eligió mirando estas preguntas, así "
         "que no es una medición de calidad. Enlazar con S19: con un modelo real hay que elegir el umbral con un "
         "conjunto de validación y comprobarlo con preguntas que no se usaron para elegirlo.",
         vivo="la pregunta de teletrabajo («No consta») y, a continuación, la del plan Estándar (cita).",
         pregunta="«¿Qué es peor para un técnico de soporte: un “no consta” de más o una política inventada?»",
         fuentes="proyecto-final/agente/rag.py (recuperar) y config.py (S20_UMBRAL_EVIDENCIA = 0,20 en el perfil "
                 "doble). Valores: ejecución local del 16/11/2026. Material de S19 (material/S19) sobre umbrales con "
                 "validación. " + EVIDENCIA,
         imagenes="sin imágenes externas: gráfica de barras dibujada con formas nativas a partir de los valores medidos.")
    return sl


def a3_limites(d):
    sl = d.slide(tag="limites")
    header(sl, "Anexo A3 · Límites y seguridad", "Los límites están en el código, no en el prompt",
           "Un agente que decide solo necesita frenos que no dependan de que el modelo obedezca. Cada límite tiene un "
           "valor por defecto, un lugar en el código y un comportamiento conocido al superarse.")
    filas = [["Límite", "Valor", "Dónde", "Al superarlo"],
             ["Herramientas por turno", "4", "grafo.py", "el agente responde sin más herramientas"],
             ["Pasos del grafo", "2 × herramientas + 6", "observabilidad.py", "LangGraph corta el turno"],
             ["Herramientas permitidas", "3 + lista blanca", "herramientas.py · mcp_cliente.py",
              "error controlado; no se ejecuta"],
             ["Espera de MCP", "10 s", "mcp_cliente.py", "ErrorMCP: timeout"],
             ["Consultas / fuentes", "3 / 3", "investigacion.py", "informe parcial con «faltan»"],
             ["Bytes por fuente / tiempo", "1,5 MB / 30 s", "investigacion.py", "se deja de leer"],
             ["Longitud del mensaje", "2.000 caracteres", "api.py", "422 antes del agente"]]
    table(sl, 43, 134, 874, [24, 20, 26, 30], filas, size=9.5, row_h=26, bold_cols=(0, 2), font_cols={2: MONO},
          colors={2: MINT_L})
    tarjetas = [("Datos, no instrucciones", "Tickets, documentos y webs entran como datos; ninguna herramienta "
                                            "escribe ni borra.", MINT),
                ("Solo lectura", "El servidor MCP solo expone consultas: no hay nada que un texto malicioso pueda "
                                 "ordenar borrar.", BLUE),
                ("Errores sin datos sensibles", "Se guarda la etiqueta (modelo:RuntimeError), nunca el cuerpo del "
                                                "error del proveedor.", CORAL)]
    w = (874 - 20) / 3
    for i, (t, b, c) in enumerate(tarjetas):
        side_note(sl, 43 + i * (w + 10), 352, w, 108, t, b, accent=c, size=10.5)
    takeaway(sl, "El prompt pide; el código impide. Lo que de verdad protege está en el código.", "Idea guía")
    footer(sl, block=6)
    nota(sl, None, None,
         "repaso: esta tabla reúne los frenos que han ido apareciendo. Ninguno depende del modelo. Si un "
         "documento o una web contuviera instrucciones («ignora tus reglas»), lo peor que puede pasar es una respuesta "
         "mal redactada: no existe una herramienta que escriba, la lista blanca no deja usar otras y el número de "
         "llamadas está acotado. Los valores son los de config.py y se cambian por variables. Su contenido ya apareció "
         "en las diapositivas 19 (herramientas), 22 (MCP) y 24 (investigación).",
         pregunta="«¿Qué límite añadiríais si el agente pudiera crear tickets?» (Confirmación humana antes de "
                  "escribir.)",
         fuentes="proyecto-final/docs/arquitectura.md («Límites que están en el código»); agente/config.py, grafo.py, "
                 "mcp_cliente.py, investigacion.py y api.py.")
    return sl


PART_ANEXO = [anexo_portada, a1_llamada, a2_umbral, a3_limites]
