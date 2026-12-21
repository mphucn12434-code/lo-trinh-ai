#!/usr/bin/env bash
# Mất máy chủ: kho phân tán vẫn làm việc được
set -euo pipefail
work=$(mktemp -d)
cd "$work"
export GIT_EDITOR=true
tao_kho() {   # tao_kho <tên thư mục> <tên người>: kho mới có nhánh main và danh tính riêng
    git init -q -b main "$1"
    git -C "$1" config user.name "$2"
    git -C "$1" config user.email "hoc@example.com"
}

git init -q --bare -b main may-chu.git
tao_kho an "An"
cd an
git remote add origin ../may-chu.git
echo 1 > a.txt
git add a.txt
git commit -q -m "Commit 1"
git push -q -u origin main
cd ..

mv may-chu.git may-chu-hong.git                 # máy chủ hỏng
cd an
echo 2 >> a.txt
git commit -q -am "Commit 2, làm khi mất máy chủ"
[ "$(git rev-list --count HEAD)" = "2" ]        # commit và xem lịch sử vẫn được
if git push -q origin main 2> /dev/null; then
    echo "push phải thất bại khi không có máy chủ"
    exit 1
fi
cd ..

mv may-chu-hong.git may-chu.git                 # máy chủ trở lại
git -C an push -q origin main
[ "$(git -C may-chu.git rev-list --count main)" = "2" ]
echo OK
