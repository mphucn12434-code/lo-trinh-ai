#!/usr/bin/env bash
# Rebase rồi fast-forward: lịch sử thẳng, mã commit đổi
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
ghi() { echo "$1" > "$1.txt"; git add "$1.txt"; git commit -q -m "$1"; }

ghi A
git switch -q -c tinh-nang
ghi F1
ghi F2
git switch -q main
ghi M1

truoc=$(git rev-parse tinh-nang)
git switch -q tinh-nang
git rebase -q main
[ "$(git rev-parse tinh-nang)" != "$truoc" ]                      # commit được tạo lại, mã đổi
[ "$(git merge-base main tinh-nang)" = "$(git rev-parse main)" ]  # main là tổ tiên của tinh-nang

git switch -q main
git merge -q --ff-only tinh-nang
[ "$(git rev-list --merges --count HEAD)" = "0" ]
[ "$(git log --reverse --format=%s | tr '\n' ' ')" = "A M1 F1 F2 " ]
git log --oneline --graph
echo OK
