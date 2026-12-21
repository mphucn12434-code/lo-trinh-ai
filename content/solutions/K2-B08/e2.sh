#!/usr/bin/env bash
# Tạo, đọc và giải quyết một merge conflict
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
echo "mau = xanh" > cau-hinh.txt
git add . && git commit -q -m "Cấu hình ban đầu"

git switch -q -c nhanh-a
echo "mau = do" > cau-hinh.txt
git commit -q -am "Đổi màu sang đỏ"
git switch -q main
echo "mau = vang" > cau-hinh.txt
git commit -q -am "Đổi màu sang vàng"

if git merge nhanh-a > /dev/null 2>&1; then
    echo "merge này phải xung đột"
    exit 1
fi
[ "$(git status --porcelain)" = "UU cau-hinh.txt" ]      # UU: cả hai bên cùng sửa
grep -q '^<<<<<<<' cau-hinh.txt
cat cau-hinh.txt

echo "mau = do" > cau-hinh.txt                           # nội dung cuối cùng sau khi quyết định
git add cau-hinh.txt
git commit -q --no-edit

if grep -q -E '^(<<<<<<<|=======|>>>>>>>)' cau-hinh.txt; then exit 1; fi
[ "$(cat cau-hinh.txt)" = "mau = do" ]
[ "$(git rev-list --parents -n 1 HEAD | wc -w | tr -d ' ')" = "3" ]
echo OK
