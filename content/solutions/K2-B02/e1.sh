#!/usr/bin/env bash
# stdout và stderr đi hai đường khác nhau
set -euo pipefail
cd "$(mktemp -d)"

hai_luong() {
    echo "ket qua"
    echo "canh bao" >&2
}

hai_luong > out.txt 2> err.txt
[ "$(cat out.txt)" = "ket qua" ]
[ "$(cat err.txt)" = "canh bao" ]
[ "$(hai_luong 2>/dev/null | wc -l | tr -d ' ')" = "1" ]   # pipe chỉ nhận stdout
[ "$(hai_luong 2>&1 | wc -l | tr -d ' ')" = "2" ]           # gộp stderr vào stdout rồi mới pipe
echo OK
