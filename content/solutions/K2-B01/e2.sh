#!/usr/bin/env bash
# Lấy 3 điểm cao nhất và đếm số dòng bằng pipe, chuyển hướng
set -euo pipefail
cd "$(mktemp -d)"
printf '%s\n' "An 7.5" "Binh 9.0" "Chi 6.0" "Dung 8.5" "Giang 9.5" > diem.txt

top3=$(LC_ALL=C sort -k2 -n -r diem.txt | head -n 3)
echo "$top3"
wc -l < diem.txt > so-dong.txt

[ "$top3" = "$(printf '%s\n' "Giang 9.5" "Binh 9.0" "Dung 8.5")" ]
[ "$(tr -d ' ' < so-dong.txt)" = "5" ]
echo OK
