#!/usr/bin/env bash
# Hai người, một remote: push, clone, fetch, pull, tag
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
echo "# Du an" > README.md
git add README.md
git commit -q -m "Thêm README"
git remote add origin ../chung.git
git push -q -u origin main
cd ..

git clone -q chung.git binh
cd binh
git config user.name "Binh"
git config user.email "hoc@example.com"
echo "Bình bổ sung cách cài" >> README.md
git commit -q -am "Bổ sung README"
git push -q origin main
cd ../an

git fetch -q origin
[ "$(git rev-list --count main..origin/main)" = "1" ]      # 1 commit mới ở remote, chưa gộp
git pull -q --ff-only origin main
[ "$(git rev-parse main)" = "$(git -C ../binh rev-parse main)" ]

git tag -a v0.1 -m "Bản đầu"
git push -q origin v0.1
[ "$(git -C ../chung.git tag)" = "v0.1" ]
git remote -v
echo OK
