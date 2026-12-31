#!/usr/bin/env bash
# Đóng gói app FastAPI: hai tầng, người dùng thường, healthcheck, không lộ .env.
set -euo pipefail
ANH="r6b05-app-$$"; C="r6b05-chay-$$"
trap 'docker rm -f "$C" >/dev/null 2>&1 || true; docker rmi -f "$ANH" >/dev/null 2>&1 || true' EXIT
mkdir -p app
cat > app/main.py <<'PY'
import os
from fastapi import FastAPI

app = FastAPI(title=os.environ.get("TEN_APP", "App K4"))

@app.get("/suc-khoe")
def suc_khoe():
    return {"trang_thai": "ok", "uid": os.getuid()}

@app.get("/tinh")
def tinh(a: float, b: float):
    return {"tong": a + b}
PY
printf 'fastapi==0.115.6\nuvicorn==0.34.0\n' > requirements.txt
echo 'GEMINI_API_KEY=khoa-gia-de-thu' > .env
printf '.env\n.git\n.venv\n__pycache__\n*.db\n' > .dockerignore
cat > Dockerfile <<'DOCKER'
FROM python:3.12-slim AS dung
WORKDIR /dung
COPY requirements.txt .
RUN python -m venv /venv && /venv/bin/pip install --no-cache-dir -r requirements.txt

FROM python:3.12-slim
RUN useradd --create-home --uid 10001 nguoidung
COPY --from=dung /venv /venv
WORKDIR /srv
COPY . .
USER nguoidung
ENV PATH=/venv/bin:$PATH PYTHONUNBUFFERED=1
EXPOSE 8000
HEALTHCHECK --interval=1s --retries=20 CMD ["python", "-c", "import urllib.request as u; u.urlopen('http://127.0.0.1:8000/suc-khoe')"]
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
DOCKER
docker build -q -t "$ANH" . >/dev/null
docker run -d --name "$C" -e TEN_APP=thu -p 127.0.0.1::8000 "$ANH" >/dev/null
for _ in $(seq 40); do [ "$(docker inspect -f '{{.State.Health.Status}}' "$C")" = healthy ] && break; sleep 0.5; done
[ "$(docker inspect -f '{{.State.Health.Status}}' "$C")" = healthy ];  echo "healthcheck: healthy"
D="http://$(docker port "$C" 8000/tcp | head -n1)"
curl -fs "$D/suc-khoe" | grep -q '"uid":10001';                        echo "chạy bằng uid 10001, không phải root"
curl -fs "$D/tinh?a=2&b=3.5" | grep -q '"tong":5.5';                   echo "API trả đúng"
if docker run --rm "$ANH" test -e /srv/.env; then echo ".env lọt vào image" >&2; exit 1; fi
echo ".env không nằm trong image"
t0=$(date +%s); docker stop "$C" >/dev/null; t=$(( $(date +%s) - t0 ))
[ "$t" -lt 5 ];                                                       echo "docker stop kết thúc nhanh, app nhận được tín hiệu tắt"
echo OK
