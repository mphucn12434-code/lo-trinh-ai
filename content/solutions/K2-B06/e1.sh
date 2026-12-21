#!/usr/bin/env bash
# Trạng thái của một file qua sáu bước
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
ma() { git status --porcelain; }

echo "dong 1" > ghi-chu.txt
[ "$(ma)" = "?? ghi-chu.txt" ]        # 1: untracked
git add ghi-chu.txt
[ "$(ma)" = "A  ghi-chu.txt" ]        # 2: staged (file mới)
git commit -q -m "Thêm ghi chú"
[ "$(ma)" = "" ]                      # 3: committed, không còn gì thay đổi
echo "dong 2" >> ghi-chu.txt
[ "$(ma)" = " M ghi-chu.txt" ]        # 4: modified
git add ghi-chu.txt
[ "$(ma)" = "M  ghi-chu.txt" ]        # 5: staged
echo "dong 3" >> ghi-chu.txt
[ "$(ma)" = "MM ghi-chu.txt" ]        # 6: vừa staged vừa modified
git commit -q -m "Thêm dòng 2"
[ "$(git show HEAD:ghi-chu.txt | wc -l | tr -d ' ')" = "2" ]   # commit chỉ lấy bản đã stage
echo OK
