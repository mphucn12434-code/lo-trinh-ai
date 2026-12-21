#!/usr/bin/env bash
# Đường dẫn tương đối và tuyệt đối, thử trong một thư mục tạm
set -euo pipefail
work=$(mktemp -d)
cd "$work"
goc=$(pwd -P)
mkdir -p du-an/data du-an/src
touch du-an/src/main.py
cd du-an/data
ls ../src/main.py                          # tương đối: lùi một cấp rồi vào src
ls "$goc/du-an/src/main.py" > /dev/null    # tuyệt đối: bắt đầu từ /
[ "$(cd .. && pwd -P)" = "$goc/du-an" ]
echo OK
