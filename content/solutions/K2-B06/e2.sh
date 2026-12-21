#!/usr/bin/env bash
# Cấu hình global và ghi đè ở mức local, thử với một file global giả
set -euo pipefail
work=$(mktemp -d)
cd "$work"
export GIT_CONFIG_GLOBAL="$work/gitconfig-thu"   # git config --global sẽ ghi vào đây
export GIT_CONFIG_NOSYSTEM=1

git config --global user.name "An Nguyen"
git config --global user.email "an@example.com"

git init -q -b main bai-tap-truong
cd bai-tap-truong
[ "$(git config user.email)" = "an@example.com" ]        # chưa có local: dùng global
git config --local user.email "an@truong.edu.vn"
[ "$(git config user.email)" = "an@truong.edu.vn" ]      # local thắng global
[ "$(git config --global user.email)" = "an@example.com" ]
git config --show-origin user.email

echo a > a.txt
git add a.txt
git commit -q -m "Thử danh tính"
git log -1 --format='%an <%ae>'
[ "$(git log -1 --format='%an <%ae>')" = "An Nguyen <an@truong.edu.vn>" ]
echo OK
