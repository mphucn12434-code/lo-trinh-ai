#!/usr/bin/env bash
# thu_lai N lệnh...: chạy lệnh tối đa N lần cho tới khi thành công
set -euo pipefail
cd "$(mktemp -d)"

thu_lai() {
    local toi_da=$1
    shift
    local lan=1
    while [ "$lan" -le "$toi_da" ]; do
        if "$@"; then
            return 0
        fi
        lan=$((lan + 1))
    done
    return 1
}

# Lệnh giả: thất bại 2 lần đầu, thành công từ lần thứ 3; số lần gọi ghi trong dem.txt
hay_loi() {
    local n=$(( $(cat dem.txt) + 1 ))
    echo "$n" > dem.txt
    [ "$n" -ge 3 ]
}

echo 0 > dem.txt
thu_lai 5 hay_loi
echo "thành công sau $(cat dem.txt) lần"
[ "$(cat dem.txt)" = "3" ]

echo 0 > dem.txt
if thu_lai 2 hay_loi; then
    echo "thu_lai 2 không được thành công"
    exit 1
fi
[ "$(cat dem.txt)" = "2" ]

thu_lai 3 true
if thu_lai 3 false; then exit 1; fi
echo OK
