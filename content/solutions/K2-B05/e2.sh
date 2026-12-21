#!/usr/bin/env bash
# Dùng staging area để commit một phần thay đổi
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
echo a > a.txt
echo b > b.txt
git add .
git commit -q -m "Khởi tạo"

echo a2 >> a.txt
echo b2 >> b.txt
git add a.txt
git commit -q -m "Sửa a.txt"

[ "$(git show --name-only --format= HEAD)" = "a.txt" ]
[ "$(git diff --name-only)" = "b.txt" ]
[ "$(git status --porcelain)" = " M b.txt" ]     # M ở cột 2: đã sửa, chưa stage
git status --short
echo OK
