#!/usr/bin/env bash
# Ba loại object của Git trong một kho có một commit
set -euo pipefail
work=$(mktemp -d)
cd "$work"
export GIT_EDITOR=true
tao_kho() {   # tao_kho <tên thư mục> <tên người>: kho mới có nhánh main và danh tính riêng
    git init -q -b main "$1"
    git -C "$1" config user.name "$2"
    git -C "$1" config user.email "hoc@example.com"
}

tao_kho kho "Nguoi Hoc"
cd kho
mkdir src
echo 'print("xin chao")' > src/main.py
git add .
git commit -q -m "Thêm main.py"

[ "$(git cat-file -t HEAD)" = "commit" ]
[ "$(git cat-file -t 'HEAD^{tree}')" = "tree" ]
[ "$(git cat-file -t HEAD:src)" = "tree" ]
[ "$(git cat-file -t HEAD:src/main.py)" = "blob" ]
git cat-file -p 'HEAD^{tree}'          # tree gốc liệt kê một tree con tên src
git cat-file -p HEAD:src               # tree src liệt kê blob tên main.py
[ "$(git cat-file -p HEAD:src/main.py)" = 'print("xin chao")' ]
echo OK
