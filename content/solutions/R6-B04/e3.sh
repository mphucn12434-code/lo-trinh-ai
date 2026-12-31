#!/usr/bin/env bash
# Hai mạng: cổng vào không chạm được tới kho dữ liệu.
set -euo pipefail
export COMPOSE_PROJECT_NAME="r6b04-mang-$$"
trap 'docker compose down --volumes --timeout 1 >/dev/null 2>&1 || true' EXIT
cat > compose.yaml <<'YAML'
services:
  cong:
    image: python:3.12-slim
    command: python -m http.server 8000
    networks: [ngoai]
  api:
    image: python:3.12-slim
    command: python -m http.server 8000
    networks: [ngoai, trong]
    depends_on:
      kho: {condition: service_healthy}
    healthcheck:
      test: ["CMD", "python", "-c", "import socket; socket.create_connection(('127.0.0.1', 8000), 1)"]
      interval: 1s
      retries: 20
  kho:
    image: redis:7-alpine
    networks: [trong]
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 1s
      retries: 20
networks:
  ngoai:
  trong:
    internal: true
YAML
docker compose up -d --wait >/dev/null 2>&1

toi_duoc() {  # toi_duoc <từ dịch vụ> <đích> <cổng>
  docker compose exec -T "$1" python -c "import socket; socket.create_connection(('$2', $3), 2)" 2>/dev/null
}
toi_duoc cong api 8000; echo "cong tới api: được"
toi_duoc api kho 6379;  echo "api tới kho: được"
if toi_duoc cong kho 6379; then echo "cong không được chạm tới kho" >&2; exit 1; fi
echo "cong tới kho: bị chặn"
echo OK
