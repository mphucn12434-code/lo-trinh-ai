#!/usr/bin/env bash
# Bộ đếm lượt truy cập: web (thư viện chuẩn Python) và redis, dựng bằng Compose.
set -euo pipefail
export COMPOSE_PROJECT_NAME="r6b04-dem-$$"
trap 'docker compose down --volumes --timeout 1 >/dev/null 2>&1 || true' EXIT
cat > web.py <<'PY'
import socket
from http.server import BaseHTTPRequestHandler, HTTPServer

def tang():
    with socket.create_connection(("redis", 6379), timeout=3) as s:   # "redis" là tên dịch vụ
        s.sendall(b"INCR luot\r\n")
        return s.recv(64).decode().strip().lstrip(":")

class Web(BaseHTTPRequestHandler):
    def do_GET(self):
        than = tang().encode() if self.path == "/" else b"ok"
        self.send_response(200); self.end_headers(); self.wfile.write(than)

HTTPServer(("0.0.0.0", 8000), Web).serve_forever()
PY
cat > compose.yaml <<'YAML'
services:
  web:
    image: python:3.12-slim
    command: python /app/web.py
    volumes: ["./web.py:/app/web.py:ro"]
    ports: ["127.0.0.1::8000"]
    depends_on:
      redis: {condition: service_healthy}
    healthcheck:
      test: ["CMD", "python", "-c", "import urllib.request as u; u.urlopen('http://127.0.0.1:8000/suc-khoe')"]
      interval: 1s
      retries: 20
  redis:
    image: redis:7-alpine
    command: redis-server --appendonly yes
    volumes: ["dulieu:/data"]
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 1s
      retries: 20
volumes:
  dulieu:
YAML
len()  { docker compose up -d --wait >/dev/null 2>&1; }
goi()  { curl -fs "http://$(docker compose port web 8000)/"; }

len
[ "$(goi)$(goi)$(goi)" = "123" ];  echo "ba lần gọi: 1, 2, 3"
[ -z "$(docker compose ps redis --format '{{range .Publishers}}{{if .PublishedPort}}{{.PublishedPort}}{{end}}{{end}}')" ]
echo "redis không mở cổng ra máy"
docker compose down --timeout 1 >/dev/null 2>&1; len
[ "$(goi)" = "4" ];                echo "down rồi up: đếm tiếp 4, volume còn"
docker compose down --volumes --timeout 1 >/dev/null 2>&1; len
[ "$(goi)" = "1" ];                echo "down --volumes rồi up: đếm lại từ 1"
echo OK
