#!/usr/bin/env bash
# Fast-forward và three-way merge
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
so_cha() { echo $(( $(git rev-list --parents -n 1 HEAD | wc -w) - 1 )); }

echo a > a.txt
git add . && git commit -q -m "A"

# Tình huống 1: main không có commit mới
git switch -q -c them-readme
echo "# Du an" > README.md
git add . && git commit -q -m "B: thêm README"
git switch -q main
git merge -q them-readme
[ "$(so_cha)" = "1" ]                       # fast-forward: không có merge commit

# Tình huống 2: cả hai nhánh đều có commit mới
git switch -q -c them-test
echo "test" > test.txt
git add . && git commit -q -m "C: thêm test"
git switch -q main
echo "khac" > khac.txt
git add . && git commit -q -m "D: việc khác trên main"
git merge -q --no-edit them-test
[ "$(so_cha)" = "2" ]                       # three-way: merge commit có hai cha
git log --oneline --graph
echo OK
