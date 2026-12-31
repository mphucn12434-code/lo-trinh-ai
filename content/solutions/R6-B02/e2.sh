#!/usr/bin/env bash
# Hai container từ một image: cùng cổng bên trong, khác cổng bên ngoài, dữ liệu tách rời.
set -euo pipefail
A="r6b02-a-$$"; B="r6b02-b-$$"
trap 'docker rm -f "$A" "$B" >/dev/null 2>&1 || true' EXIT

for ten in "$A" "$B"; do
  docker run -d --name "$ten" -p 127.0.0.1::8000 -w /web python:3.12-slim \
    python -u -m http.server 8000 >/dev/null
done
cong() { docker port "$1" 8000/tcp | head -n1 | sed 's/.*://'; }
cho() {   # chờ tối đa 20 giây cho tới khi máy chủ trả lời
  for _ in $(seq 40); do curl -fs "http://127.0.0.1:$1/" >/dev/null && return 0; sleep 0.5; done
  echo "cổng $1 không trả lời" >&2; return 1
}
CA=$(cong "$A"); CB=$(cong "$B")
cho "$CA"; cho "$CB"
echo "hai container đều trả lời, cổng khác nhau"; [ "$CA" != "$CB" ]

docker exec "$A" sh -c 'echo "chỉ có ở A" > /web/ghi_chu.txt'
[ "$(curl -fs "http://127.0.0.1:$CA/ghi_chu.txt")" = "chỉ có ở A" ]
[ "$(curl -s -o /dev/null -w '%{http_code}' "http://127.0.0.1:$CB/ghi_chu.txt")" = "404" ]
echo "tệp ghi ở A không xuất hiện ở B"

docker logs "$A" 2>&1 | grep -c 'GET /ghi_chu.txt' | grep -qx 1
echo "docker logs thấy yêu cầu GET"

[ "$(docker exec "$A" hostname)" != "$(docker exec "$B" hostname)" ]
echo "hostname khác nhau"
echo OK
