"""Construye la presentación S20 a partir de las partes indicadas (por defecto, todas).

Uso (desde esta carpeta):
    uv run --no-project --with python-pptx --with pillow --with lxml python build.py SALIDA.pptx [deck_part1 ...]
"""

import importlib
import sys

sys.path.insert(0, ".")
from deck_lib import WARNINGS, Deck  # noqa: E402

DEFAULT = ["deck_part1", "deck_part2", "deck_part3", "deck_part4", "deck_anexo"]

# Diapositiva → pasos de proyecto-final/demo_clase.py que la acompañan (el «EN VIVO»).
# Las diapositivas del anexo (31–34) no tienen paso: sus comandos ya corren en los pasos 9 y 11.
MODO_CLASE = {16: [1], 17: [2], 18: [3], 19: [4], 20: [5, 6], 21: [7], 22: [8, 9], 23: [10, 11],
              24: [12], 25: [12], 26: [13], 28: [14]}


def anotar_modo_clase(prs):
    """Añade el paso del modo clase justo después del horario de la diapositiva."""
    for numero, diapositiva in enumerate(prs.slides, 1):
        marco = diapositiva.notes_slide.notes_text_frame
        if numero == 13:
            linea = ("MODO CLASE: en la diapositiva 16 se lanza «uv run python demo_clase.py» y se avanza con Enter; "
                     "cada franja EN VIVO es un paso. «--solo N» repite un paso.")
        elif numero in MODO_CLASE:
            pasos = MODO_CLASE[numero]
            if len(pasos) == 1:
                linea = f"MODO CLASE: paso {pasos[0]} de 14 (Enter en demo_clase.py; repetirlo: --solo {pasos[0]})."
            else:
                linea = (f"MODO CLASE: pasos {pasos[0]} y {pasos[1]} de 14 (Enter en demo_clase.py; repetirlos: "
                         f"--solo {pasos[0]} y --solo {pasos[1]}).")
        else:
            continue
        tiempo, resto = marco.text.split("\n", 1)
        marco.text = "\n".join((tiempo, linea, resto))


def main(salida, modulos):
    partes = []
    for m in modulos:
        mod = importlib.import_module(m)
        partes += [v for k, v in vars(mod).items() if k.startswith("PART")][0]
    d = Deck()
    d.prs.core_properties.title = "S20 · Proyecto final: agente conversacional"
    d.prs.core_properties.author = "José Antonio Nuevo"
    d.prs.core_properties.subject = "thePower · AI Engineer · S20 · 2 de diciembre de 2026"
    for f in partes:
        f(d)
    if modulos == DEFAULT:  # solo con la presentación completa los números de diapositiva son los definitivos
        anotar_modo_clase(d.prs)
    d.save(salida)
    print("diapositivas", d.n)
    for w in WARNINGS:
        print("AVISO", w)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2:] or DEFAULT)
