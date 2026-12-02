# Lista previa al directo · S20 (02/12/2026, L/X)

## La víspera

- [ ] Confirmar con Laura si la sesión es construcción guiada, revisión o defensa, y si hay
      rúbrica o fecha de entrega. Si las hay, actualizar la diapositiva 29 y `enunciado.md`.
- [ ] Revisar el [guion del directo](proyecto-final/docs/guion-clase.md)
      y hacer un ensayo oral con cronómetro.
- [ ] Desde una copia limpia del proyecto: `uv sync && uv run pytest && uv run python -m agente.cli recorridos`.
- [ ] Docker Desktop arrancado; `docker compose up -d --wait` y `uv run pytest -m db` en verde.
- [ ] Ensayo completo: `uv run python demo_clase.py --sin-pausa` termina en «Fin del recorrido.» sin fallos.
- [x] Langfuse Cloud EU comprobado el 26/11 con dos turnos de CLI y uno de API.
- [ ] Si se enseña Langfuse en vivo, preparar el `.env` ignorado y abrir la sesión de prueba
      antes de compartir pantalla. Usar mensajes ficticios y mantener las claves fuera de pantalla.
- [ ] Subir la presentación (PPTX/PDF) y el proyecto a la plataforma, según indique la escuela.

## 30 minutos antes

- [ ] Una terminal en `material/S20/proyecto-final/`, fuente grande, tema oscuro.
- [ ] `docker compose up -d --wait`
- [ ] Definir `CASO` en la terminal (comandos.md, «Antes de empezar»): su chat se ejecuta a mano en la
      diapositiva 14.
- [ ] Dejar escrito `uv run python demo_clase.py` sin ejecutar: se lanza en la diapositiva 16.
      Al empezar vacía conversaciones y trabajos e ingesta el corpus.
- [ ] Editor abierto en `agente/grafo.py`; navegador listo para `http://127.0.0.1:8020/docs`.
- [ ] Comprobar si hay internet (para `S20_FUENTES=red`); si no, usar las copias de aula.
- [ ] Presentación en modo presentador con notas visibles solo para el profesor.
- [ ] Visor de diagramas abierto en Brave y guion del directo a mano.
- [ ] Reunión, pantalla compartida y grabación comprobadas.

## Durante

- [ ] QR un minuto en la diapositiva 13 (evalúa S19 del 30/11).
- [ ] Decir al empezar que todo corre en el perfil doble (sin modelo ni coste).
- [ ] En la 2, explicar el enunciado visual. En la 29, explicar la entrega. Pedir dos casos con un dato para MCP
      y un documento para RAG.
- [ ] No pasar de la diapositiva 30 salvo que alguien pregunte: 31–34 son el anexo.
- [ ] No mostrar claves, tokens reales ni la URL de la base con contraseña.

## Al terminar

- [ ] Parar `uvicorn` (Ctrl+C) y `docker compose down` (conserva los datos; `-v` los borra).
- [ ] Anotar preguntas de los alumnos que convenga añadir a `docs/ejercicio.md`.
