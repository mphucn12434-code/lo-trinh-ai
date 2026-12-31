#!/usr/bin/env bash
# Mã ở bind mount chỉ đọc, dữ liệu ở named volume; container dùng xong là xoá.
set -euo pipefail
V="r6b03-dulieu-$$"
trap 'docker volume rm -f "$V" >/dev/null 2>&1 || true' EXIT
mkdir -p app
cat > app/ghi_chu.py <<'PY'
import os, sqlite3, sys
os.makedirs("/du_lieu", exist_ok=True)
db = sqlite3.connect("/du_lieu/ghi_chu.db")
db.execute("CREATE TABLE IF NOT EXISTS ghi_chu (id INTEGER PRIMARY KEY, noi_dung TEXT)")
if sys.argv[1] == "them":
    db.execute("INSERT INTO ghi_chu (noi_dung) VALUES (?)", (sys.argv[2],)); db.commit()
else:
    print("|".join(r[0] for r in db.execute("SELECT noi_dung FROM ghi_chu ORDER BY id")))
PY
app() { docker run --rm -v "$PWD/app:/app:ro" -v "$V:/du_lieu" python:3.12-slim python /app/ghi_chu.py "$@"; }

app them "on dao ham"
app them "nop bao cao"
[ "$(app xem)" = "on dao ham|nop bao cao" ]
echo "hai container khác nhau, dữ liệu còn đủ trong volume"

rong=$(docker run --rm -v "$PWD/app:/app:ro" python:3.12-slim python /app/ghi_chu.py xem)
[ -z "$rong" ]
echo "không gắn volume: danh sách rỗng"

if docker run --rm -v "$PWD/app:/app:ro" python:3.12-slim touch /app/x 2>/dev/null; then
  echo "đáng ra không ghi được" >&2; exit 1
fi
[ ! -e app/x ]
echo "bind mount chỉ đọc: không ghi được, dù container chạy bằng root"
echo OK
