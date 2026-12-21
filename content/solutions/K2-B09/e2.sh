#!/usr/bin/env bash
# Viết kiem-tra-repo.sh rồi thử trên một kho đạt và một kho chưa đạt
set -euo pipefail
work=$(mktemp -d)
cd "$work"
export GIT_EDITOR=true
tao_kho() {   # tao_kho <tên thư mục> <tên người>: kho mới có nhánh main và danh tính riêng
    git init -q -b main "$1"
    git -C "$1" config user.name "$2"
    git -C "$1" config user.email "hoc@example.com"
}

cat > kiem-tra-repo.sh <<'SCRIPT'
#!/usr/bin/env bash
# Kiểm một kho theo yêu cầu sản phẩm K2. Dùng: ./kiem-tra-repo.sh <thư mục kho>
repo=${1:-.}
loi=0
bao() { echo "CHƯA ĐẠT: $1"; loi=1; }

[ -s "$repo/README.md" ] || bao "thiếu README.md hoặc README rỗng"
so_commit=$(git -C "$repo" rev-list --count HEAD 2> /dev/null || echo 0)
[ "$so_commit" -ge 10 ] || bao "mới có $so_commit commit, cần từ 10"
so_merge=$(git -C "$repo" rev-list --merges --count HEAD 2> /dev/null || echo 0)
[ "$so_merge" -ge 1 ] || bao "chưa có merge commit nào từ pull request"
[ -z "$(git -C "$repo" status --porcelain 2> /dev/null)" ] || bao "còn thay đổi chưa commit"

if [ "$loi" -eq 0 ]; then echo "ĐẠT: $so_commit commit, $so_merge merge commit"; fi
exit "$loi"
SCRIPT
chmod +x kiem-tra-repo.sh

# Kho đạt: README, 9 commit thường, 1 nhánh gộp bằng merge commit
tao_kho dat "Nguoi Hoc"
cd dat
echo "# Sổ chi tiêu" > README.md
git add . && git commit -q -m "Thêm README"
for i in 2 3 4 5 6 7 8 9; do
    echo "buoc $i" >> nhat-ky.txt
    git add . && git commit -q -m "Bước $i"
done
git switch -q -c them-bao-cao
echo "bao cao" > bao-cao.txt
git add . && git commit -q -m "Thêm báo cáo"
git switch -q main
git merge -q --no-ff --no-edit them-bao-cao
cd ..
./kiem-tra-repo.sh dat

# Kho chưa đạt: 3 commit, không README, không merge
tao_kho chua "Nguoi Hoc"
cd chua
for i in 1 2 3; do echo "$i" >> a.txt; git add . && git commit -q -m "Commit $i"; done
cd ..
if ./kiem-tra-repo.sh chua > bao-cao.txt; then
    echo "kho chua phải bị đánh giá chưa đạt"
    exit 1
fi
cat bao-cao.txt
[ "$(grep -c 'CHƯA ĐẠT' bao-cao.txt)" = "3" ]
echo OK
