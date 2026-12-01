"""El ensayo se puede repetir en el mismo almacén sin tocar trabajos de otros hilos."""

import pytest

from agente.cli import recorridos


@pytest.mark.demo
def test_dos_recorridos_en_el_mismo_almacen_con_otro_trabajo_pendiente(servicios):
    ajeno = servicios.almacen.crear_trabajo("otro-hilo", "luis", "cabecera Retry-After")
    primero = recorridos(servicios)
    segundo = recorridos(servicios)
    assert primero["todo_ok"] and segundo["todo_ok"]
    assert primero["pasos"]["6b_ejecutor"] != segundo["pasos"]["6b_ejecutor"]
    assert servicios.almacen.leer_trabajo(ajeno["trabajo_id"])["estado"] == "pendiente"
