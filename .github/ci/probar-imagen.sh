#!/usr/bin/env bash
# Cada job dispone de un runner efímero. Solo arrancamos el contenedor en loopback.
set -euo pipefail

esperar_salud() {
  curl -fsS --retry 30 --retry-all-errors --retry-delay 1 --max-time 5 "$1"
}

case "$1" in
  base)
    docker build -t curso .
    docker run -d -e API_MODE=demo -p 127.0.0.1:8016:8000 curso
    esperar_salud http://127.0.0.1:8016/health >/dev/null
    uv run --locked python -m scripts.ensayo_local
    ;;
  s16)
    docker build -t curso material/S16/demo-openrouter
    docker run -d -e API_MODE=demo -p 127.0.0.1:8000:8000 curso
    esperar_salud http://127.0.0.1:8000/health | jq -e '.estado == "ok" and .modo == "demo"'
    curl -fsS -H 'Content-Type: application/json' -d '{"texto":"Consulta ficticia de soporte"}' \
      http://127.0.0.1:8000/clasificar | jq -e '.modo == "demo" and .resultado.categoria == "consulta"'
    ;;
  s17)
    docker build -f infra/s17/Dockerfile -t curso .
    docker run -d -p 127.0.0.1:9017:8080 curso curso_ia.serverless.local_handler.lambda_handler
    # El emulador acepta HTTP en este puerto, sin exponer una ruta /health.
    curl -sS --retry 30 --retry-all-errors --retry-delay 1 --max-time 5 http://127.0.0.1:9017/ >/dev/null
    uv run --locked --all-extras python -m scripts.ensayo_s17
    ;;
  s18)
    cd material/S18/demo-cicd
    docker build --provenance=false --build-arg "APP_VERSION=$GITHUB_SHA" -t curso .
    docker run -d --read-only --cap-drop ALL -p 127.0.0.1:8000:8000 curso
    bash scripts/smoke.sh http://127.0.0.1:8000 "$GITHUB_SHA"
    ;;
  s20)
    docker build -t curso material/S20/proyecto-final
    docker run -d -p 127.0.0.1:8020:8020 curso
    esperar_salud http://127.0.0.1:8020/health | jq -e '.estado == "ok" and .perfil == "doble" and .almacen == "memoria"'
    curl -fsS --max-time 30 -H 'Content-Type: application/json' -H 'Authorization: Bearer token-ana' \
      -d '{"thread_id":"prueba-ci","mensaje":"Estado del ticket T-100"}' http://127.0.0.1:8020/chat \
      | jq -e '.perfil == "doble" and .fuentes == ["ticket:T-100"]'
    ;;
  *) exit 2 ;;
esac
