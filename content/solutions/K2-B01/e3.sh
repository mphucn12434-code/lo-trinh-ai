#!/usr/bin/env bash
# Viết dem.sh rồi thử nó trên một thư mục mẫu
set -euo pipefail
cd "$(mktemp -d)"

cat > dem.sh <<'SCRIPT'
#!/usr/bin/env bash
# Đếm file .py và .csv nằm trực tiếp trong thư mục $1
if [ ! -d "$1" ]; then
    echo "Không có thư mục: $1" >&2
    exit 1
fi
py=0
csv=0
for f in "$1"/*; do
    if [[ $f == *.py ]]; then
        py=$((py + 1))
    elif [[ $f == *.csv ]]; then
        csv=$((csv + 1))
    fi
done
echo "py: $py"
echo "csv: $csv"
SCRIPT
chmod +x dem.sh

mkdir -p thu/con
touch thu/a.py thu/b.py thu/c.csv thu/ghi-chu.txt thu/con/d.py
./dem.sh thu
[ "$(./dem.sh thu)" = "$(printf 'py: 2\ncsv: 1')" ]

if ./dem.sh khong-co 2> loi.txt; then
    echo "dem.sh phải thất bại khi thư mục không tồn tại"
    exit 1
fi
[ -s loi.txt ]
echo OK
