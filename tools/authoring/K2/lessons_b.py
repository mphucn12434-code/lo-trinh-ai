from common import lesson, ex, fr, src

MS = "https://missing.csail.mit.edu/2026/"
PROVIDER = "MIT CSAIL, The Missing Semester of Your CS Education (bản 2026)"
PG = "https://git-scm.com/book/en/v2/"
PG_PROVIDER = "Pro Git, 2nd Edition (git-scm.com), Scott Chacon và Ben Straub"
PG_NOTE = "Mở ngày 21/12/2026: sách đọc miễn phí toàn bộ trên git-scm.com, giấy phép CC BY-NC-SA 3.0. Sách không có bài tập, nên bài này chỉ có bài tập tự soạn."

# Mọi lời giải git tự tạo kho trong thư mục tạm và chỉ đặt user.name, user.email ở mức local của kho đó.
DAU = r'''set -euo pipefail
work=$(mktemp -d)
cd "$work"
export GIT_EDITOR=true
tao_kho() {   # tao_kho <tên thư mục> <tên người>: kho mới có nhánh main và danh tính riêng
    git init -q -b main "$1"
    git -C "$1" config user.name "$2"
    git -C "$1" config user.email "hoc@example.com"
}
'''

LESSONS = [
lesson("K2", 5, "Git từ mô hình dữ liệu: blob, tree, commit, reference", 3,
    "Giải thích được Git lưu lịch sử thế nào và dùng các lệnh cơ bản mà không phải học thuộc.",
    ["Mô tả blob, tree, commit và quan hệ giữa chúng",
     "Giải thích lịch sử commit là đồ thị, mỗi commit trỏ tới commit cha",
     "Phân biệt object bất biến với reference thay đổi được",
     "Dùng staging area để chọn thay đổi đưa vào commit",
     "Tạo commit, xem log dạng đồ thị, xem diff"],
    src("Version Control and Git", PROVIDER, MS + "version-control/",
        "Video bài giảng; mục Git's data model (từ Snapshots đến Repositories), Staging area, và Git command-line interface gồm Basics, Branching and merging, Remotes, Undo. Advanced Git và Miscellaneous: đọc lướt.",
        "Mở ngày 21/12/2026 (bản lưu 20/12/2026): trang có video YouTube nhúng và mục Exercises 8 bài, nguồn không công bố lời giải.", youtube_id="9K8lB61dl3Y"),
    [fr("Git Docs: gittutorial", "https://git-scm.com/docs/gittutorial",
        "Các mục Importing a new project, Making changes, Viewing project history",
        "Cùng những thao tác đầu tiên, viết theo tài liệu chính thức của Git, để đối chiếu với cách giảng theo mô hình dữ liệu.")],
    [("Exercises của bài Version Control and Git", MS + "version-control/", "Mục Exercises, 8 bài; nguồn không công bố lời giải")],
    [
    ex("nhan_biet", "code",
       "Tạo một kho mới, thêm file src/main.py có một dòng print(\"xin chao\"), commit. Chưa chạy lệnh, hãy đoán loại object (blob, tree hay commit) của: (a) HEAD, (b) HEAD^{tree}, (c) HEAD:src, (d) HEAD:src/main.py. Sau đó kiểm bằng git cat-file -t, và dùng git cat-file -p để in nội dung object ở câu d.",
       "Commit trỏ tới một tree gốc. Tree giống thư mục: nó liệt kê tree con và blob. Blob chỉ chứa nội dung file, không chứa tên file.",
       "Bước 1: HEAD trỏ tới commit mới nhất, loại commit. Bước 2: HEAD^{tree} là ảnh chụp thư mục gốc của commit đó, loại tree. Bước 3: HEAD:src là mục src trong tree gốc; src là thư mục nên nó là tree. Bước 4: HEAD:src/main.py là nội dung file, loại blob. Bước 5: git cat-file -t với từng tên xác nhận bốn đáp án. Bước 6: git cat-file -p HEAD:src/main.py in đúng dòng print(\"xin chao\"); tên main.py không nằm trong blob mà nằm trong tree src.",
       "Đúng loại của bốn object: 2 điểm mỗi câu. Chỉ ra được tên file được lưu ở tree, không ở blob: 2 điểm.",
       "#!/usr/bin/env bash\n# Ba loại object của Git trong một kho có một commit\n" + DAU + r'''
tao_kho kho "Nguoi Hoc"
cd kho
mkdir src
echo 'print("xin chao")' > src/main.py
git add .
git commit -q -m "Thêm main.py"

[ "$(git cat-file -t HEAD)" = "commit" ]
[ "$(git cat-file -t 'HEAD^{tree}')" = "tree" ]
[ "$(git cat-file -t HEAD:src)" = "tree" ]
[ "$(git cat-file -t HEAD:src/main.py)" = "blob" ]
git cat-file -p 'HEAD^{tree}'          # tree gốc liệt kê một tree con tên src
git cat-file -p HEAD:src               # tree src liệt kê blob tên main.py
[ "$(git cat-file -p HEAD:src/main.py)" = 'print("xin chao")' ]
echo OK
''', lang="sh"),
    ex("van_dung", "code",
       "Kho có hai file a.txt và b.txt đã commit. Bạn sửa cả hai file nhưng chỉ muốn commit thay đổi của a.txt, còn b.txt để sửa tiếp. Thực hiện bằng staging area, rồi chứng minh: commit mới chỉ chứa a.txt, và b.txt vẫn ở trạng thái đã sửa nhưng chưa commit.",
       "git add nhận tên file cụ thể. git show --name-only liệt kê file của một commit. git diff --name-only liệt kê file đang khác với staging area.",
       "Bước 1: sửa cả a.txt và b.txt. Bước 2: git add a.txt chỉ đưa a.txt vào staging area. Bước 3: git commit -m \"Sửa a.txt\" tạo commit từ đúng những gì đang ở staging area. Bước 4: git show --name-only --format= HEAD in ra một dòng a.txt. Bước 5: git diff --name-only in b.txt, tức thay đổi của b.txt vẫn nằm ở thư mục làm việc. Bước 6: git status xác nhận b.txt là modified, chưa staged.",
       "Commit chỉ chứa a.txt (4 điểm). b.txt còn nguyên thay đổi (3 điểm). Có lệnh chứng minh cho cả hai điều (3 điểm).",
       "#!/usr/bin/env bash\n# Dùng staging area để commit một phần thay đổi\n" + DAU + r'''
tao_kho kho "Nguoi Hoc"
cd kho
echo a > a.txt
echo b > b.txt
git add .
git commit -q -m "Khởi tạo"

echo a2 >> a.txt
echo b2 >> b.txt
git add a.txt
git commit -q -m "Sửa a.txt"

[ "$(git show --name-only --format= HEAD)" = "a.txt" ]
[ "$(git diff --name-only)" = "b.txt" ]
[ "$(git status --porcelain)" = " M b.txt" ]     # M ở cột 2: đã sửa, chưa stage
git status --short
echo OK
''', lang="sh"),
    ex("mo_rong", "code",
       "Git đặt tên mỗi object bằng mã băm của nội dung. Kiểm chứng hai hệ quả: (a) hai file khác tên nhưng cùng nội dung chỉ tốn một blob; (b) mã của blob tính lại được bằng tay: băm SHA-1 chuỗi gồm chữ blob, một dấu cách, số byte của nội dung, một byte 0, rồi tới nội dung. Dùng git hash-object và sha1sum.",
       "printf 'blob %s\\0' in được phần đầu có byte 0. Ghép hai luồng bằng cặp ngoặc nhọn { lệnh1; lệnh2; } rồi pipe sang sha1sum. wc -c đếm số byte.",
       "Bước 1: tạo a.txt chứa dòng xin chao rồi cp thành b.txt. Bước 2: git hash-object a.txt và git hash-object b.txt cho cùng một mã, vì mã chỉ phụ thuộc nội dung. Bước 3: đếm số byte bằng wc -c < a.txt, được 9 (8 ký tự và dấu xuống dòng). Bước 4: { printf 'blob 9\\0'; cat a.txt; } | sha1sum cho đúng mã ở bước 2. Bước 5: commit cả hai file; git ls-tree HEAD liệt kê hai dòng, hai tên khác nhau nhưng cùng một mã blob. Hệ quả: sao chép file trong kho không làm kho phình ra, và nội dung bị đổi một byte thì mã đổi, nên không thể sửa lịch sử mà không lộ.",
       "Hai mã hash-object bằng nhau (2 điểm). Tính tay ra đúng mã (4 điểm). ls-tree cho thấy một blob dùng cho hai tên (2 điểm). Nêu được một hệ quả của việc đặt tên theo nội dung (2 điểm).",
       "#!/usr/bin/env bash\n# Mã của blob là SHA-1 của \"blob <số byte>\\0<nội dung>\"\n" + DAU + r'''
tao_kho kho "Nguoi Hoc"
cd kho
echo "xin chao" > a.txt
cp a.txt b.txt

h1=$(git hash-object a.txt)
h2=$(git hash-object b.txt)
[ "$h1" = "$h2" ]

so_byte=$(wc -c < a.txt | tr -d ' ')
[ "$so_byte" = "9" ]
tay=$( { printf 'blob %s\0' "$so_byte"; cat a.txt; } | sha1sum | cut -d' ' -f1 )
echo "git: $h1"
echo "tay: $tay"
[ "$tay" = "$h1" ]

git add .
git commit -q -m "Hai file cùng nội dung"
git ls-tree HEAD
[ "$(git ls-tree HEAD | awk '{print $3}' | sort -u | wc -l | tr -d ' ')" = "1" ]
echo OK
''', lang="sh"),
    ],
    ["Một commit lưu toàn bộ ảnh chụp dự án hay chỉ lưu phần thay đổi so với commit trước?",
     "Nhánh main là object hay reference? Điều gì thay đổi khi bạn tạo commit mới trên main?",
     "Vì sao hai người commit cùng nội dung file ở hai máy khác nhau lại có cùng mã blob?"]),

lesson("K2", 6, "Pro Git chương 1: cài đặt và cấu hình Git", 2,
    "Cài và cấu hình Git đúng cách trên máy của mình, và giải thích được vì sao Git là hệ quản lý phiên bản phân tán.",
    ["So sánh quản lý phiên bản cục bộ, tập trung và phân tán",
     "Nêu ba trạng thái modified, staged, committed của một file",
     "Cài Git và kiểm tra phiên bản bằng git --version",
     "Đặt user.name, user.email ở mức global và mức từng kho",
     "Tra trợ giúp bằng git help và git <lệnh> -h"],
    src("Pro Git, Chapter 1: Getting Started", PG_PROVIDER, PG + "Getting-Started-About-Version-Control",
        "Chương 1, mục 1.1 đến 1.7 (link mở mục 1.1, chuyển mục bằng nút next cuối trang). Ở mục 1.5 Installing Git, làm theo phần cài trên Linux, thực hiện trong WSL.",
        PG_NOTE),
    [fr("GitHub Docs: Set up Git", "https://docs.github.com/en/get-started/git-basics/set-up-git",
        "Các mục Setting up Git và Authenticating with GitHub from Git",
        "Nối Git trên máy với tài khoản GitHub và chọn kết nối HTTPS hay SSH, việc sách không đề cập ở chương 1.")],
    [],
    [
    ex("nhan_biet", "code",
       "Trong một kho mới, bạn lần lượt làm sáu việc với file ghi-chu.txt: (1) tạo file; (2) git add; (3) git commit; (4) sửa file; (5) git add; (6) sửa file thêm lần nữa. Sau mỗi việc, file đang ở trạng thái nào trong các trạng thái: untracked, staged, committed (không có gì thay đổi), modified? Có bước nào file ở hai trạng thái cùng lúc không? Kiểm bằng git status sau từng bước.",
       "Staging area giữ một bản chụp của file tại lúc git add. Sửa file sau khi add không làm bản đã stage thay đổi theo.",
       "Bước 1: sau khi tạo, Git chưa theo dõi file: untracked. Bước 2: sau git add, file là staged (file mới chờ commit). Bước 3: sau commit, thư mục làm việc sạch: committed. Bước 4: sửa file, trạng thái là modified. Bước 5: git add, phần sửa chuyển sang staged. Bước 6: sửa tiếp, file vừa staged (bản lúc add) vừa modified (phần sửa sau đó); git status liệt kê file ở cả hai nhóm. Nếu commit lúc này, chỉ bản đã stage vào commit. File lời giải kiểm từng bước bằng mã hai ký tự của git status --porcelain: ??, A, rỗng, M ở cột 2, M ở cột 1, rồi MM.",
       "Đúng trạng thái sau mỗi bước: 1,5 điểm mỗi bước, tối đa 9. Nêu đúng bước 6 có hai trạng thái và hậu quả khi commit: 1 điểm.",
       "#!/usr/bin/env bash\n# Trạng thái của một file qua sáu bước\n" + DAU + r'''
tao_kho kho "Nguoi Hoc"
cd kho
ma() { git status --porcelain; }

echo "dong 1" > ghi-chu.txt
[ "$(ma)" = "?? ghi-chu.txt" ]        # 1: untracked
git add ghi-chu.txt
[ "$(ma)" = "A  ghi-chu.txt" ]        # 2: staged (file mới)
git commit -q -m "Thêm ghi chú"
[ "$(ma)" = "" ]                      # 3: committed, không còn gì thay đổi
echo "dong 2" >> ghi-chu.txt
[ "$(ma)" = " M ghi-chu.txt" ]        # 4: modified
git add ghi-chu.txt
[ "$(ma)" = "M  ghi-chu.txt" ]        # 5: staged
echo "dong 3" >> ghi-chu.txt
[ "$(ma)" = "MM ghi-chu.txt" ]        # 6: vừa staged vừa modified
git commit -q -m "Thêm dòng 2"
[ "$(git show HEAD:ghi-chu.txt | wc -l | tr -d ' ')" = "2" ]   # commit chỉ lấy bản đã stage
echo OK
''', lang="sh"),
    ex("van_dung", "code",
       "Bạn dùng email cá nhân cho mọi kho, riêng kho bài tập ở trường phải dùng email trường. Hãy cấu hình: user.name và user.email ở mức global, rồi ghi đè user.email ở mức local cho một kho. Chứng minh bằng git config --show-origin và bằng tác giả của một commit trong kho đó. Để thử mà không đụng cấu hình thật của máy, đặt biến môi trường GIT_CONFIG_GLOBAL trỏ tới một file tạm.",
       "Git đọc cấu hình theo thứ tự system, global, local; giá trị đọc sau thắng. git log -1 --format='%an <%ae>' in tác giả của commit cuối.",
       "Bước 1: export GIT_CONFIG_GLOBAL=đường dẫn tới một file tạm, để lệnh git config --global ghi vào file đó. Bước 2: git config --global user.name và user.email với thông tin cá nhân. Bước 3: tạo kho mới; git config user.email trong kho trả về email global vì chưa có giá trị local. Bước 4: git config --local user.email với email trường. Bước 5: git config --show-origin user.email cho thấy giá trị đang dùng đến từ file .git/config của kho. Bước 6: tạo một commit; git log -1 cho tên lấy từ global và email lấy từ local. Trên máy thật, bỏ bước 1 và chạy bước 2 một lần duy nhất.",
       "Global và local đặt đúng mức (4 điểm). Commit mang email local, tên global (4 điểm). Không ghi vào cấu hình thật của máy khi thử (2 điểm).",
       r'''#!/usr/bin/env bash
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
''', lang="sh"),
    ex("mo_rong", "code",
       "Mô phỏng tình huống máy chủ chung bị hỏng để thấy khác biệt của hệ phân tán. Dùng một kho bare làm máy chủ và một kho làm việc đã push một commit. Đổi tên thư mục kho bare để giả lập máy chủ hỏng, rồi cho thấy: (a) vẫn commit được và xem được toàn bộ lịch sử; (b) push thất bại; (c) khi máy chủ trở lại, push thành công và máy chủ có đủ commit. Cuối cùng trả lời: với hệ tập trung, trong lúc máy chủ hỏng bạn mất những khả năng nào?",
       "git init --bare tạo kho không có thư mục làm việc, dùng làm nơi nhận push. Kho làm việc chứa toàn bộ lịch sử trong thư mục .git của nó.",
       "Bước 1: git init --bare may-chu.git; tạo kho an, thêm remote origin trỏ tới may-chu.git, commit và push. Bước 2: mv may-chu.git may-chu-hong.git để giả lập mất máy chủ. Bước 3: trong kho an, sửa file và commit: thành công, git log vẫn in đủ 2 commit vì lịch sử nằm ngay trong kho. Bước 4: git push báo lỗi vì không tìm thấy remote. Bước 5: đổi tên thư mục lại như cũ, git push thành công, đếm commit trên máy chủ được 2. Bước 6: với hệ tập trung, lịch sử chỉ nằm ở máy chủ, nên khi máy chủ hỏng thì không commit được, không xem được lịch sử, không tạo được nhánh; nếu ổ đĩa máy chủ mất mà không có bản sao lưu thì mất luôn lịch sử. Với Git, mỗi bản clone là một bản sao đầy đủ.",
       "Commit và xem log được khi mất máy chủ (3 điểm). Push thất bại rồi thành công sau khi máy chủ trở lại (3 điểm). Nêu đúng ít nhất hai việc hệ tập trung không làm được lúc mất máy chủ (4 điểm).",
       "#!/usr/bin/env bash\n# Mất máy chủ: kho phân tán vẫn làm việc được\n" + DAU + r'''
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
''', lang="sh"),
    ],
    ["Lệnh git config --global user.name ghi vào file nào trên máy bạn?",
     "Một file đã add rồi bị sửa tiếp: lần commit kế tiếp sẽ chứa bản nào?",
     "Kể một việc Git làm được khi không có mạng mà hệ quản lý phiên bản tập trung không làm được."]),

lesson("K2", 7, "Pro Git chương 2: làm việc hằng ngày với Git", 3.5,
    "Thực hiện trọn một vòng làm việc: tạo kho, commit, bỏ qua file rác, xem lịch sử, hoàn tác, đồng bộ với remote, gắn tag.",
    ["Tạo kho bằng git init và git clone",
     "Theo dõi, stage, commit, xoá và đổi tên file",
     "Viết .gitignore cho file sinh ra khi chạy",
     "Lọc và định dạng lịch sử bằng tuỳ chọn của git log",
     "Hoàn tác bằng commit --amend, restore --staged, restore",
     "Thêm remote, fetch, pull, push và gắn tag"],
    src("Pro Git, Chapter 2: Git Basics", PG_PROVIDER, PG + "Git-Basics-Getting-a-Git-Repository",
        "Chương 2, mục 2.1 đến 2.7 (link mở mục 2.1, chuyển mục bằng nút next cuối trang). Gõ lại mọi lệnh ví dụ trên một kho thử.",
        PG_NOTE),
    [fr("Git Docs: gitignore", "https://git-scm.com/docs/gitignore",
        "Các mục PATTERN FORMAT và EXAMPLES",
        "Quy tắc đầy đủ của mẫu trong .gitignore: dấu / ở đầu và cuối, dấu ! để loại trừ, dấu ** cho nhiều cấp thư mục.")],
    [],
    [
    ex("nhan_biet", "code",
       "File .gitignore có 5 dòng: *.csv, !mau.csv, __pycache__/, /data/, *.log. Với mỗi đường dẫn sau, cho biết Git có bỏ qua không: ket-qua.csv; mau.csv; src/__pycache__/a.pyc; data/tho.txt; src/data/x.txt; nhat-ky/app.log; ghi-chu.md. Kiểm bằng git check-ignore.",
       "Dấu ! ở đầu dòng lấy lại file đã bị một mẫu phía trên bỏ qua. Dấu / ở đầu mẫu neo mẫu vào thư mục chứa file .gitignore. Mẫu không có dấu / ở đầu hay giữa thì khớp ở mọi cấp thư mục.",
       "Bước 1: ket-qua.csv khớp *.csv: bị bỏ qua. Bước 2: mau.csv khớp *.csv nhưng dòng !mau.csv phía sau lấy lại: không bị bỏ qua. Bước 3: src/__pycache__/a.pyc nằm trong thư mục __pycache__ ở cấp bất kỳ: bị bỏ qua. Bước 4: data/tho.txt nằm trong thư mục data ở gốc kho, khớp /data/: bị bỏ qua. Bước 5: src/data/x.txt không khớp /data/ vì mẫu bị neo ở gốc: không bị bỏ qua. Bước 6: nhat-ky/app.log khớp *.log ở mọi cấp: bị bỏ qua. Bước 7: ghi-chu.md không khớp mẫu nào: không bị bỏ qua. git check-ignore trả mã 0 cho đường dẫn bị bỏ qua và mã 1 cho đường dẫn còn lại.",
       "Mỗi đường dẫn đúng: 1 điểm, tối đa 7. Giải thích đúng vai trò của dấu ! và dấu / ở đầu mẫu: 3 điểm.",
       "#!/usr/bin/env bash\n# Đối chiếu dự đoán với git check-ignore\n" + DAU + r'''
tao_kho kho "Nguoi Hoc"
cd kho
printf '%s\n' '*.csv' '!mau.csv' '__pycache__/' '/data/' '*.log' > .gitignore

bo_qua()  { git check-ignore -q "$1" || { echo "sai: $1 phải bị bỏ qua"; exit 1; }; }
giu_lai() { if git check-ignore -q "$1"; then echo "sai: $1 không được bị bỏ qua"; exit 1; fi; }

bo_qua  ket-qua.csv
giu_lai mau.csv
bo_qua  src/__pycache__/a.pyc
bo_qua  data/tho.txt
giu_lai src/data/x.txt
bo_qua  nhat-ky/app.log
giu_lai ghi-chu.md
echo OK
''', lang="sh"),
    ex("van_dung", "code",
       "Sửa ba sai sót thường gặp mà không tạo thêm commit thừa: (a) vừa commit bao-cao.md thì nhận ra quên file so-lieu.txt và message còn sơ sài: gộp file vào chính commit đó và đổi message; (b) lỡ git add file nhap.txt: bỏ nó khỏi staging area nhưng giữ file; (c) lỡ ghi đè hỏng bao-cao.md: lấy lại bản đã commit.",
       "git commit --amend thay commit cuối bằng một commit mới. git restore --staged tác động lên staging area; git restore không kèm tuỳ chọn tác động lên file trong thư mục làm việc.",
       "Bước 1: git add so-lieu.txt rồi git commit --amend -m \"Thêm báo cáo và số liệu\"; số commit vẫn là 1 và commit chứa cả hai file. Bước 2: git restore --staged nhap.txt; git status cho thấy nhap.txt trở lại untracked, nội dung còn nguyên. Bước 3: git restore bao-cao.md chép bản đã commit đè lên file hỏng. Lưu ý: --amend đổi mã của commit, nên chỉ dùng khi commit đó chưa được push; git restore trên file làm mất phần sửa chưa commit và không lấy lại được.",
       "Sau câu a vẫn chỉ có 1 commit chứa đủ 2 file (4 điểm). Câu b giữ được file nhap.txt (2 điểm). Câu c khôi phục đúng nội dung (2 điểm). Nêu được khi nào không dùng --amend (2 điểm).",
       "#!/usr/bin/env bash\n# Ba cách hoàn tác: amend, bỏ stage, lấy lại bản đã commit\n" + DAU + r'''
tao_kho kho "Nguoi Hoc"
cd kho
echo "v1" > bao-cao.md
echo "so lieu" > so-lieu.txt
git add bao-cao.md
git commit -q -m "bao cao"

# (a) gộp file quên vào commit cuối và đổi message
git add so-lieu.txt
git commit -q --amend -m "Thêm báo cáo và số liệu"
[ "$(git rev-list --count HEAD)" = "1" ]
[ "$(git show --name-only --format= HEAD | sort | tr '\n' ' ')" = "bao-cao.md so-lieu.txt " ]
[ "$(git log -1 --format=%s)" = "Thêm báo cáo và số liệu" ]

# (b) bỏ file khỏi staging area, giữ file
echo "nhap" > nhap.txt
git add nhap.txt
git restore --staged nhap.txt
[ "$(git status --porcelain)" = "?? nhap.txt" ]
[ "$(cat nhap.txt)" = "nhap" ]

# (c) lấy lại bản đã commit của file bị ghi đè
echo "hong" > bao-cao.md
git restore bao-cao.md
[ "$(cat bao-cao.md)" = "v1" ]
echo OK
''', lang="sh"),
    ex("mo_rong", "code",
       "Mô phỏng hai người làm chung qua một remote, không cần mạng: dùng kho bare chung.git làm remote. An tạo kho, thêm README, thêm remote origin và push. Bình clone về, sửa README, push. An dùng fetch để xem có bao nhiêu commit mới trước khi gộp, rồi pull. Cuối cùng An gắn tag có chú thích v0.1 và đẩy tag lên remote. Chứng minh hai kho làm việc trùng nhau và remote có tag.",
       "Sau git fetch, nhánh origin/main cập nhật còn main của bạn thì chưa. git rev-list --count main..origin/main đếm commit có ở remote mà main chưa có. Tag không tự đi theo git push thường.",
       "Bước 1: git init --bare chung.git. Bước 2: An commit README, git remote add origin ../chung.git, git push -u origin main. Bước 3: git clone chung.git binh; Bình sửa README, commit, git push origin main. Bước 4: ở kho An, git fetch origin rồi git rev-list --count main..origin/main in 1: có một commit mới chờ gộp. Bước 5: git pull --ff-only origin main đưa main của An tới commit đó; git rev-parse main ở hai kho cho cùng mã. Bước 6: git tag -a v0.1 -m \"Bản đầu\" rồi git push origin v0.1; git tag trong chung.git liệt kê v0.1.",
       "Hai kho làm việc có cùng mã commit ở main (3 điểm). Dùng fetch và đếm được 1 commit mới trước khi pull (3 điểm). Tag có mặt trên remote (2 điểm). Giải thích được khác nhau giữa fetch và pull (2 điểm).",
       "#!/usr/bin/env bash\n# Hai người, một remote: push, clone, fetch, pull, tag\n" + DAU + r'''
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
''', lang="sh"),
    ],
    ["Vì sao nên thêm __pycache__/ và file dữ liệu lớn vào .gitignore ngay từ commit đầu?",
     "git fetch khác git pull ở chỗ nào?",
     "Sau git commit --amend, mã của commit cuối có giữ nguyên không? Vì sao điều đó quan trọng khi đã push?"]),

lesson("K2", 8, "Pro Git chương 3: nhánh, merge, xung đột, rebase", 3.5,
    "Dùng nhánh cho từng việc, gộp nhánh, tự giải quyết xung đột và biết khi nào dùng rebase.",
    ["Giải thích branch là con trỏ tới commit, HEAD trỏ tới branch hiện tại",
     "Tạo, chuyển, xoá branch bằng git switch và git branch",
     "Phân biệt fast-forward merge và three-way merge",
     "Giải quyết merge conflict bằng tay rồi hoàn tất merge",
     "Đẩy branch mới lên remote và theo dõi remote branch",
     "Rebase một branch và nêu khi nào không được rebase"],
    src("Pro Git, Chapter 3: Git Branching", PG_PROVIDER, PG + "Git-Branching-Branches-in-a-Nutshell",
        "Chương 3, mục 3.1 đến 3.6 (link mở mục 3.1, chuyển mục bằng nút next cuối trang). Vẽ lại sơ đồ commit của từng ví dụ ra giấy trước khi gõ lệnh.",
        PG_NOTE),
    [fr("GitHub Docs: About pull requests", "https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/proposing-changes-to-your-work-with-pull-requests/about-pull-requests",
        "Các mục Working with pull requests và Collaborative development models",
        "Nối khái niệm nhánh của chương 3 với pull request, cách đề nghị gộp nhánh trên GitHub dùng ở bài sản phẩm.")],
    [],
    [
    ex("nhan_biet", "code",
       "Hai tình huống merge vào main. Tình huống 1: từ main tách nhánh them-readme, commit một lần trên nhánh đó, main không có commit mới. Tình huống 2: tiếp theo, tách nhánh them-test và commit một lần; trong lúc đó main cũng có thêm một commit ở file khác. Với mỗi tình huống, đoán: merge là fast-forward hay three-way, và commit ở đầu main sau merge có mấy commit cha? Kiểm bằng git log --graph và git rev-list --parents.",
       "Fast-forward chỉ dời con trỏ nhánh, không tạo commit mới. Khi hai nhánh đều có commit riêng, Git tạo một merge commit có hai cha.",
       "Bước 1: tình huống 1, main là tổ tiên trực tiếp của them-readme, nên Git chỉ dời main lên: fast-forward, commit ở đầu main là commit của nhánh, có 1 cha. Bước 2: tình huống 2, main và them-test đã rẽ thành hai hướng, Git gộp ba bản (tổ tiên chung và hai đầu nhánh) thành một merge commit: three-way, 2 cha. Bước 3: git rev-list --parents -n 1 HEAD in mã commit kèm mã các cha; đếm số từ được 2 ở tình huống 1 và 3 ở tình huống 2. Bước 4: git log --oneline --graph vẽ một đường thẳng rồi một hình thoi.",
       "Đúng loại merge của hai tình huống (4 điểm). Đúng số commit cha, 1 và 2 (4 điểm). Đọc được đồ thị của git log --graph (2 điểm).",
       "#!/usr/bin/env bash\n# Fast-forward và three-way merge\n" + DAU + r'''
tao_kho kho "Nguoi Hoc"
cd kho
so_cha() { echo $(( $(git rev-list --parents -n 1 HEAD | wc -w) - 1 )); }

echo a > a.txt
git add . && git commit -q -m "A"

# Tình huống 1: main không có commit mới
git switch -q -c them-readme
echo "# Du an" > README.md
git add . && git commit -q -m "B: thêm README"
git switch -q main
git merge -q them-readme
[ "$(so_cha)" = "1" ]                       # fast-forward: không có merge commit

# Tình huống 2: cả hai nhánh đều có commit mới
git switch -q -c them-test
echo "test" > test.txt
git add . && git commit -q -m "C: thêm test"
git switch -q main
echo "khac" > khac.txt
git add . && git commit -q -m "D: việc khác trên main"
git merge -q --no-edit them-test
[ "$(so_cha)" = "2" ]                       # three-way: merge commit có hai cha
git log --oneline --graph
echo OK
''', lang="sh"),
    ex("van_dung", "code",
       "File cau-hinh.txt có một dòng mau = xanh. Nhánh nhanh-a đổi thành mau = do, còn main đổi thành mau = vang. Merge nhanh-a vào main sẽ xung đột. Hãy: (a) cho thấy Git dừng merge và đánh dấu file; (b) giải quyết bằng cách giữ giá trị do; (c) hoàn tất merge. Chứng minh file không còn dấu xung đột và commit merge có hai cha.",
       "Khi xung đột, Git chèn vào file ba dòng đánh dấu bắt đầu bằng <<<<<<<, ======= và >>>>>>>. Bạn sửa file thành nội dung cuối cùng mình muốn, git add để báo đã giải quyết, rồi git commit.",
       "Bước 1: git merge nhanh-a báo CONFLICT và trả mã thoát khác 0; git status ghi cau-hinh.txt là both modified. Bước 2: mở file, thấy phần của main nằm giữa <<<<<<< và =======, phần của nhanh-a nằm giữa ======= và >>>>>>>. Bước 3: xoá cả ba dòng đánh dấu và dòng không dùng, để lại đúng một dòng mau = do. Bước 4: git add cau-hinh.txt. Bước 5: git commit --no-edit dùng message merge mà Git soạn sẵn. Bước 6: kiểm tra file không còn dòng đánh dấu và commit mới có hai cha.",
       "Nhận ra và chỉ đúng hai phần trong file xung đột (3 điểm). File sau khi sửa không còn dấu đánh dấu và có đúng giá trị đã chọn (4 điểm). Merge hoàn tất với hai cha (3 điểm).",
       "#!/usr/bin/env bash\n# Tạo, đọc và giải quyết một merge conflict\n" + DAU + r'''
tao_kho kho "Nguoi Hoc"
cd kho
echo "mau = xanh" > cau-hinh.txt
git add . && git commit -q -m "Cấu hình ban đầu"

git switch -q -c nhanh-a
echo "mau = do" > cau-hinh.txt
git commit -q -am "Đổi màu sang đỏ"
git switch -q main
echo "mau = vang" > cau-hinh.txt
git commit -q -am "Đổi màu sang vàng"

if git merge nhanh-a > /dev/null 2>&1; then
    echo "merge này phải xung đột"
    exit 1
fi
[ "$(git status --porcelain)" = "UU cau-hinh.txt" ]      # UU: cả hai bên cùng sửa
grep -q '^<<<<<<<' cau-hinh.txt
cat cau-hinh.txt

echo "mau = do" > cau-hinh.txt                           # nội dung cuối cùng sau khi quyết định
git add cau-hinh.txt
git commit -q --no-edit

if grep -q -E '^(<<<<<<<|=======|>>>>>>>)' cau-hinh.txt; then exit 1; fi
[ "$(cat cau-hinh.txt)" = "mau = do" ]
[ "$(git rev-list --parents -n 1 HEAD | wc -w | tr -d ' ')" = "3" ]
echo OK
''', lang="sh"),
    ex("mo_rong", "code",
       "Nhánh tinh-nang có 2 commit F1, F2, tách từ main lúc main mới có commit A. Sau đó main có thêm commit M1. Hãy đưa tinh-nang lên trên M1 bằng rebase rồi gộp vào main bằng fast-forward. Chứng minh: (a) lịch sử cuối cùng là một đường thẳng, không có merge commit; (b) mã của đầu nhánh tinh-nang đã đổi sau rebase. Giải thích vì sao điều ở câu b khiến ta không nên rebase những commit đã push lên nhánh dùng chung.",
       "Rebase phát lại từng commit của nhánh lên một gốc mới. Commit phát lại có cha khác, nên mã băm khác, dù nội dung thay đổi giống hệt.",
       "Bước 1: ghi lại mã đầu nhánh bằng git rev-parse tinh-nang. Bước 2: git switch tinh-nang rồi git rebase main: Git gỡ F1, F2, đặt nhánh lên M1 và áp lại F1, F2. Bước 3: git rev-parse tinh-nang cho mã khác mã cũ. Bước 4: git merge-base main tinh-nang bằng đúng đầu main, tức main là tổ tiên của tinh-nang. Bước 5: git switch main rồi git merge --ff-only tinh-nang: fast-forward. Bước 6: git rev-list --merges --count HEAD in 0, lịch sử là A, M1, F1, F2. Giải thích: mã commit phụ thuộc cả commit cha, nên F1, F2 sau rebase là commit mới. Nếu bản cũ đã được người khác kéo về, kho của họ còn commit cũ; khi họ gộp lại sẽ xuất hiện hai bản của cùng một thay đổi và lịch sử rối. Vì vậy chỉ rebase commit còn nằm riêng trên máy mình.",
       "Lịch sử thẳng, đúng thứ tự A, M1, F1, F2 (4 điểm). Chứng minh mã đầu nhánh đổi (2 điểm). Lời giải thích nêu được mã phụ thuộc commit cha và hậu quả với người đã kéo bản cũ (4 điểm).",
       "#!/usr/bin/env bash\n# Rebase rồi fast-forward: lịch sử thẳng, mã commit đổi\n" + DAU + r'''
tao_kho kho "Nguoi Hoc"
cd kho
ghi() { echo "$1" > "$1.txt"; git add "$1.txt"; git commit -q -m "$1"; }

ghi A
git switch -q -c tinh-nang
ghi F1
ghi F2
git switch -q main
ghi M1

truoc=$(git rev-parse tinh-nang)
git switch -q tinh-nang
git rebase -q main
[ "$(git rev-parse tinh-nang)" != "$truoc" ]                      # commit được tạo lại, mã đổi
[ "$(git merge-base main tinh-nang)" = "$(git rev-parse main)" ]  # main là tổ tiên của tinh-nang

git switch -q main
git merge -q --ff-only tinh-nang
[ "$(git rev-list --merges --count HEAD)" = "0" ]
[ "$(git log --reverse --format=%s | tr '\n' ' ')" = "A M1 F1 F2 " ]
git log --oneline --graph
echo OK
''', lang="sh"),
    ],
    ["Tạo một nhánh mới trong Git tốn bao nhiêu dung lượng? Vì sao?",
     "Trong file đang xung đột, phần nằm giữa ======= và >>>>>>> là của nhánh nào?",
     "Nhánh nào được phép rebase: nhánh chỉ có trên máy bạn hay nhánh cả đội đã kéo về?"]),

lesson("K2", 9, "Sản phẩm K2: repo trên GitHub có README, 10 commit, 1 pull request", 2.5,
    "Đưa chương trình của K1 lên GitHub theo đúng quy trình làm việc nhóm: commit nhỏ, nhánh riêng, pull request, merge.",
    ["Tạo repo trên GitHub và nối với kho trên máy",
     "Viết README nêu mục đích, cách cài và cách chạy",
     "Chia công việc thành commit nhỏ có message rõ",
     "Mở pull request từ một nhánh, tự review rồi merge"],
    src("Pro Git, Chapter 2, mục 2.5 Working with Remotes", PG_PROVIDER, PG + "Git-Basics-Working-with-Remotes",
        "Ôn mục 2.5, nhất là Adding Remote Repositories và Pushing to Your Remotes, rồi làm sản phẩm theo đề ở trang module. Phần lớn thời gian của bài là làm sản phẩm.",
        "Mở ngày 21/12/2026: sách đọc miễn phí toàn bộ. Làm sản phẩm cần tài khoản GitHub miễn phí; sách không có bài tập."),
    [fr("GitHub Docs: Hello World", "https://docs.github.com/en/get-started/start-your-journey/hello-world",
        "Step 1 đến Step 5: tạo repository, tạo branch, commit thay đổi, mở pull request, merge pull request (cần tài khoản GitHub miễn phí)",
        "Quy trình pull request trên giao diện web của GitHub, phần sách Pro Git chương 1 đến 3 không có."),
     fr("GitHub Docs: About the repository README file", "https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes",
        "Mục About READMEs",
        "README thường gồm những gì và GitHub hiển thị nó ở đâu trong repo.")],
    [],
    [
    ex("nhan_biet", "ly_thuyet",
       "Sáu message commit sau, message nào đạt, message nào không, vì sao? (1) update; (2) Sửa lỗi chia cho 0 khi danh sách điểm rỗng; (3) fix bug; (4) Thêm lệnh xuat-csv và 3 ca thử; (5) asdf; (6) Sửa README, thêm lọc theo tháng, đổi tên biến, xoá file thừa. Tiêu chí của khoá: message nói rõ thay đổi gì, đủ để người đọc log hiểu mà không cần mở diff, và mỗi commit chỉ làm một việc.",
       "Thử đọc từng message như một dòng trong git log --oneline sau ba tháng: bạn có biết commit đó làm gì không?",
       "Bước 1: message 2 và 4 đạt: nêu cụ thể việc đã làm và phạm vi. Bước 2: message 1, 3, 5 không đạt: không cho biết sửa gì, ở đâu; ba tháng sau phải mở diff mới hiểu. Bước 3: message 6 mô tả rõ nhưng commit gộp bốn việc không liên quan, vi phạm tiêu chí mỗi commit một việc; nên tách thành bốn commit để khi cần hoàn tác một việc không kéo theo ba việc kia. Bước 4: viết lại message 3 theo mẫu của message 2, ví dụ: Sửa lỗi đọc sai cột điểm khi dòng CSV có dấu cách thừa.",
       "Phân loại đúng cả sáu message (6 điểm). Chỉ ra message 6 sai ở chỗ gộp nhiều việc chứ không phải ở lời văn (2 điểm). Viết lại được một message không đạt (2 điểm)."),
    ex("van_dung", "code",
       "Viết script kiem-tra-repo.sh nhận đường dẫn một kho Git và kiểm bốn yêu cầu của sản phẩm K2 kiểm được trên máy: có README.md không rỗng; có từ 10 commit; có ít nhất một merge commit (dấu vết của pull request được merge bằng lựa chọn Create a merge commit); không còn thay đổi chưa commit. Script in từng mục chưa đạt, trả mã thoát 0 nếu đạt hết và 1 nếu còn mục chưa đạt.",
       "git -C thư_mục chạy lệnh git trong thư mục khác. git rev-list --count HEAD đếm commit; thêm --merges để chỉ đếm merge commit. [ -s file ] đúng khi file tồn tại và không rỗng.",
       "Bước 1: nhận tham số repo, đặt biến loi=0 và hàm bao in dòng CHƯA ĐẠT rồi gán loi=1. Bước 2: [ -s \"$repo/README.md\" ] || bao ... Bước 3: so_commit=$(git -C \"$repo\" rev-list --count HEAD), so với 10. Bước 4: so_merge với --merges, cần từ 1. Bước 5: git -C \"$repo\" status --porcelain phải rỗng. Bước 6: exit \"$loi\". Bước 7: thử trên hai kho dựng sẵn: một kho có README, 9 commit thường, một nhánh gộp bằng --no-ff (tổng 11 commit, 1 merge) phải đạt; một kho 3 commit không có README phải báo ba mục chưa đạt. Script chỉ kiểm phần trên máy; pull request thật phải xem trên GitHub.",
       "Kiểm đủ bốn yêu cầu (4 điểm). Mã thoát đúng cho kho đạt và kho chưa đạt (3 điểm). In rõ mục nào chưa đạt (2 điểm). Có thử trên ít nhất hai kho mẫu (1 điểm).",
       "#!/usr/bin/env bash\n# Viết kiem-tra-repo.sh rồi thử trên một kho đạt và một kho chưa đạt\n" + DAU + r'''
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
''', lang="sh"),
    ex("mo_rong", "code",
       "Diễn tập trọn quy trình pull request trên máy trước khi làm thật trên GitHub. Dùng kho bare làm remote. An tạo nhánh them-huong-dan, commit, đẩy nhánh lên remote. Một bản clone thứ hai đóng vai người review: gộp nhánh đó vào main bằng merge commit (việc nút Merge pull request làm), đẩy main, rồi xoá nhánh trên remote. An cập nhật main, xoá nhánh cũ trên máy và dọn tham chiếu remote đã mất. Chứng minh trạng thái cuối: main của An có merge commit và nội dung mới, không còn nhánh them-huong-dan ở máy lẫn remote.",
       "git push -u origin tên_nhánh đẩy nhánh mới và ghi nhớ nhánh remote tương ứng. git push origin --delete tên_nhánh xoá nhánh trên remote. git fetch --prune bỏ các tham chiếu origin/... mà remote không còn.",
       "Bước 1: An: git switch -c them-huong-dan, sửa README, commit, git push -u origin them-huong-dan. Bước 2: người review clone remote, chạy git merge --no-ff origin/them-huong-dan trên main để tạo merge commit, rồi git push origin main. Bước 3: người review xoá nhánh đã gộp: git push origin --delete them-huong-dan. Bước 4: An: git switch main, git pull --ff-only origin main. Bước 5: An: git branch -d them-huong-dan (Git cho xoá vì nhánh đã được gộp), rồi git fetch --prune origin. Bước 6: kiểm tra: git rev-list --merges --count main in 1; README có dòng mới; git branch và git branch -r không còn them-huong-dan. Trên GitHub, bước 2 và 3 là hai nút bấm trên trang pull request.",
       "Nhánh được đẩy lên và gộp bằng merge commit (4 điểm). main của An khớp remote sau khi pull (2 điểm). Dọn sạch nhánh ở cả hai nơi (2 điểm). Nối được từng bước với thao tác tương ứng trên GitHub (2 điểm).",
       "#!/usr/bin/env bash\n# Diễn tập quy trình pull request với một remote trên máy\n" + DAU + r'''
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
''', lang="sh"),
    ],
    ["README của bạn có đủ để một người lạ cài và chạy được chương trình trong 5 phút không?",
     "Vì sao làm việc trên nhánh riêng rồi mở pull request, thay vì commit thẳng vào main?",
     "Sau khi pull request được merge, bạn cần làm gì với nhánh cũ ở máy và ở GitHub?"]),
]
