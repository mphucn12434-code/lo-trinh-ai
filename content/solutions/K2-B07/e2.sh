#!/usr/bin/env bash
# Ba cách hoàn tác: amend, bỏ stage, lấy lại bản đã commit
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
echo "v1" > bao-cao.md
echo "so lieu" > so-lieu.txt
git add bao-cao.md
git commit -q -m "bao cao"

# (a) gộp file quên vào commit cuối và đổi message
git add so-lieu.txt
git commit -q --amend -m "Thêm báo cáo và số liệu"
[ "$(git rev-list --count HEAD)" = "1" ]
[ "$(git show --name-only --format= HEAD | sort | tr '\n' ' ')" = "bao-cao.md so-lieu.txt " ]
[ "$(git log -1 --format=%s)" = "Thêm báo cáo và số liệu" ]

# (b) bỏ file khỏi staging area, giữ file
echo "nhap" > nhap.txt
git add nhap.txt
git restore --staged nhap.txt
[ "$(git status --porcelain)" = "?? nhap.txt" ]
[ "$(cat nhap.txt)" = "nhap" ]

# (c) lấy lại bản đã commit của file bị ghi đè
echo "hong" > bao-cao.md
git restore bao-cao.md
[ "$(cat bao-cao.md)" = "v1" ]
echo OK
