#!/usr/bin/env bash
# Mang image đi offline: save, kiểm mã băm, load, chạy không có mạng.
set -euo pipefail
ANH="r6b05-offline:$$"
trap 'docker rmi -f "$ANH" >/dev/null 2>&1 || true' EXIT
echo 'print("ket qua", sum(range(101)))' > tinh.py
printf 'FROM python:3.12-slim\nCOPY tinh.py /tinh.py\nCMD ["python", "/tinh.py"]\n' > Dockerfile
docker build -q -t "$ANH" . >/dev/null
id_cu=$(docker image inspect -f '{{.Id}}' "$ANH")

docker save "$ANH" | gzip -1 > anh.tgz
sha256sum anh.tgz > anh.tgz.sha256
docker rmi -f "$ANH" >/dev/null
if docker image inspect "$ANH" >/dev/null 2>&1; then echo "image vẫn còn" >&2; exit 1; fi
echo "đã xuất ra anh.tgz và xoá image khỏi máy"

sha256sum -c --quiet anh.tgz.sha256
docker load -q -i anh.tgz >/dev/null
[ "$(docker image inspect -f '{{.Id}}' "$ANH")" = "$id_cu" ]
echo "mã băm khớp, nạp lại đúng image cũ"

[ "$(docker run --rm --network none "$ANH")" = "ket qua 5050" ]
echo "chạy đúng khi không có mạng"
echo OK
