#!/usr/bin/env bash
# Sao lưu một volume ra tệp nén trên máy rồi khôi phục sang volume mới.
set -euo pipefail
CU="r6b03-cu-$$"; MOI="r6b03-moi-$$"; ANH=python:3.12-slim
trap 'docker volume rm -f "$CU" "$MOI" >/dev/null 2>&1 || true' EXIT

sao_luu()   { docker run --rm -v "$1:/vao:ro" -v "$PWD:/ra" "$ANH" tar czf "/ra/$2" -C /vao .; }
khoi_phuc() { docker run --rm -v "$2:/ra" -v "$PWD:/vao:ro" "$ANH" tar xzf "/vao/$1" -C /ra; }
ma_bam()    { docker run --rm -v "$1:/d:ro" "$ANH" sh -c 'cd /d && find . -type f | sort | xargs sha256sum | sha256sum'; }

docker run --rm -v "$CU:/d" "$ANH" sh -c 'mkdir -p /d/anh && echo 1 > /d/a.txt && echo 2 > /d/b.txt && head -c 20000 /dev/urandom > /d/anh/c.bin'
truoc=$(ma_bam "$CU")
sao_luu "$CU" sao_luu.tgz
[ -s sao_luu.tgz ]; echo "đã sao lưu ra sao_luu.tgz"

docker volume rm "$CU" >/dev/null
khoi_phuc sao_luu.tgz "$MOI"
[ "$(ma_bam "$MOI")" = "$truoc" ]
echo "khôi phục xong, mã băm nội dung trùng khớp"
echo OK
