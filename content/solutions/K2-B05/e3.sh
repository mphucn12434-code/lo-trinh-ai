#!/usr/bin/env bash
# Mã của blob là SHA-1 của "blob <số byte>\0<nội dung>"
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
echo "xin chao" > a.txt
cp a.txt b.txt

h1=$(git hash-object a.txt)
h2=$(git hash-object b.txt)
[ "$h1" = "$h2" ]

so_byte=$(wc -c < a.txt | tr -d ' ')
[ "$so_byte" = "9" ]
tay=$( { printf 'blob %s\0' "$so_byte"; cat a.txt; } | sha1sum | cut -d' ' -f1 )
echo "git: $h1"
echo "tay: $tay"
[ "$tay" = "$h1" ]

git add .
git commit -q -m "Hai file cùng nội dung"
git ls-tree HEAD
[ "$(git ls-tree HEAD | awk '{print $3}' | sort -u | wc -l | tr -d ' ')" = "1" ]
echo OK
