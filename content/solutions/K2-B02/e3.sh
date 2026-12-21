#!/usr/bin/env bash
# Script tự dọn file tạm khi bị dừng bằng tín hiệu
set -euo pipefail
cd "$(mktemp -d)"

cat > lam-viec.sh <<'SCRIPT'
#!/usr/bin/env bash
tam=$(mktemp ./tam.XXXXXX)
don_dep() { rm -f "$tam"; }
trap don_dep EXIT
trap 'exit 130' INT
trap 'exit 143' TERM
echo "$tam" > ten-file-tam.txt
while true; do sleep 0.1; done
SCRIPT
chmod +x lam-viec.sh

./lam-viec.sh &
pid=$!
until [ -s ten-file-tam.txt ]; do sleep 0.05; done   # chờ script tạo xong file tạm
tam=$(cat ten-file-tam.txt)
[ -e "$tam" ]

kill -TERM "$pid"
ma=0
wait "$pid" || ma=$?
echo "mã thoát: $ma"
[ "$ma" = "143" ]
[ ! -e "$tam" ]
echo OK
