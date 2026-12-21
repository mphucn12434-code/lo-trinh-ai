#!/usr/bin/env bash
# Diễn tập quy trình pull request với một remote trên máy
set -euo pipefail
work=$(mktemp -d)
cd "$work"
export GIT_EDITOR=true
tao_kho() {   # tao_kho <tên thư mục> <tên người>: kho mới có nhánh main và danh tính riêng
    git init -q -b main "$1"
    git -C "$1" config user.name "$2"
    git -C "$1" config user.email "hoc@example.com"
}

git init -q --bare -b main chung.git

tao_kho an "An"
cd an
echo "# Sổ chi tiêu" > README.md
git add . && git commit -q -m "Thêm README"
git remote add origin ../chung.git
git push -q -u origin main

# An làm việc trên nhánh riêng rồi đẩy nhánh lên
git switch -q -c them-huong-dan
echo "## Cách chạy" >> README.md
git commit -q -am "Thêm mục Cách chạy vào README"
git push -q -u origin them-huong-dan
cd ..

# Người review gộp nhánh vào main bằng merge commit, đẩy lên, xoá nhánh đã gộp
git clone -q chung.git review
cd review
git config user.name "Binh"
git config user.email "hoc@example.com"
git merge -q --no-ff -m "Merge pull request: thêm mục Cách chạy" origin/them-huong-dan
git push -q origin main
git push -q origin --delete them-huong-dan
cd ../an

# An cập nhật và dọn nhánh
git switch -q main
git pull -q --ff-only origin main
git branch -q -d them-huong-dan
git fetch -q --prune origin

[ "$(git rev-list --merges --count main)" = "1" ]
grep -q "Cách chạy" README.md
[ -z "$(git branch --list them-huong-dan)" ]
[ -z "$(git branch -r --list 'origin/them-huong-dan')" ]
[ "$(git rev-parse main)" = "$(git rev-parse origin/main)" ]
git log --oneline --graph
echo OK
