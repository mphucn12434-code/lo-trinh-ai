#!/usr/bin/env bash
# stop giữ dữ liệu, rm xoá dữ liệu; đọc lại giới hạn tài nguyên và biến môi trường.
set -euo pipefail
C="r6b02-doi-$$"
trap 'docker rm -f "$C" >/dev/null 2>&1 || true' EXIT
chay() {
  docker run -d --name "$C" --memory 64m --cpus 0.5 -e MA_THU=gia-tri-mau \
    python:3.12-slim sleep infinity >/dev/null
}

chay
docker exec "$C" sh -c 'echo xin-chao > /tmp/du_lieu.txt'
docker stop -t 0 "$C" >/dev/null; docker start "$C" >/dev/null
[ "$(docker exec "$C" cat /tmp/du_lieu.txt)" = "xin-chao" ]
echo "stop rồi start: tệp còn"

docker rm -f "$C" >/dev/null; chay
if docker exec "$C" test -e /tmp/du_lieu.txt; then echo "tệp không được còn" >&2; exit 1; fi
echo "rm rồi run lại: tệp mất"

[ "$(docker inspect -f '{{.HostConfig.Memory}}' "$C")" = "$((64 * 1024 * 1024))" ]
[ "$(docker inspect -f '{{.HostConfig.NanoCpus}}' "$C")" = "500000000" ]
echo "giới hạn: 64 MB bộ nhớ, 0,5 CPU"

docker inspect -f '{{json .Config.Env}}' "$C" | grep -q 'MA_THU=gia-tri-mau'
echo "biến môi trường đọc được bằng docker inspect: đừng coi đó là chỗ giấu khoá"
echo OK
