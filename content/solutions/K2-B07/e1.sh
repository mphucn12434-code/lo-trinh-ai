#!/usr/bin/env bash
# Đối chiếu dự đoán với git check-ignore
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
printf '%s\n' '*.csv' '!mau.csv' '__pycache__/' '/data/' '*.log' > .gitignore

bo_qua()  { git check-ignore -q "$1" || { echo "sai: $1 phải bị bỏ qua"; exit 1; }; }
giu_lai() { if git check-ignore -q "$1"; then echo "sai: $1 không được bị bỏ qua"; exit 1; fi; }

bo_qua  ket-qua.csv
giu_lai mau.csv
bo_qua  src/__pycache__/a.pyc
bo_qua  data/tho.txt
giu_lai src/data/x.txt
bo_qua  nhat-ky/app.log
giu_lai ghi-chu.md
echo OK
