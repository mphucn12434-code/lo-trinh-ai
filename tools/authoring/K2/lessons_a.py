from common import lesson, ex, fr, src

MS = "https://missing.csail.mit.edu/2026/"
PROVIDER = "MIT CSAIL, The Missing Semester of Your CS Education (bản 2026)"
NO_SOLUTION = "nguồn không công bố lời giải"

LESSONS = [
lesson("K2", 1, "Shell: lệnh, đường dẫn, pipe và script đầu tiên", 3,
    "Dùng được terminal Linux trên Windows 11 để di chuyển, xem file, nối lệnh và viết một script bash ngắn.",
    ["Mở terminal Linux trên Windows 11 bằng WSL",
     "Di chuyển bằng cd, pwd, ls với đường dẫn tuyệt đối và tương đối",
     "Tra cách dùng một lệnh bằng man và --help",
     "Nối lệnh bằng pipe, ghi kết quả ra file bằng > và >>",
     "Viết script .sh có biến, if và vòng for",
     "Giải thích shell tìm chương trình qua biến PATH"],
    src("Course Overview + Introduction to the Shell", PROVIDER, MS + "course-shell/",
        "Video bài giảng và phần Topic 1: The Shell, từ What is the shell? đến The shell language (bash). Hai mục Who are we? và Class structure chỉ cần đọc lướt.",
        "Mở ngày 21/12/2026 (bản lưu cùng ngày): trang có video YouTube nhúng và mục Exercises 18 bài, " + NO_SOLUTION + ". Trang khuyên người dùng Windows dùng WSL hoặc máy ảo Linux, không dùng cmd.exe hay PowerShell cho khoá này.", youtube_id="MSgoeuMqUmU"),
    [fr("How to install Linux on Windows with WSL (Microsoft Learn)", "https://learn.microsoft.com/en-us/windows/wsl/install",
        "Các mục Prerequisites, Install WSL command, Set up your Linux user info",
        "Cài môi trường Linux trên Windows 11 mà bài giảng yêu cầu, bằng lệnh wsl --install."),
     fr("The Missing Semester 2020: Shell Tools and Scripting", "https://missing.csail.mit.edu/2020/shell-tools/",
        "Mục Shell Scripting",
        "Thêm về biến, hàm, tham số $1 và mã thoát khi viết script dài hơn.")],
    [("Exercises của bài Introduction to the Shell", MS + "course-shell/", "Mục Exercises cuối trang, 18 bài; " + NO_SOLUTION)],
    [
    ex("nhan_biet", "code",
       "Trong một thư mục tạm, tạo cấu trúc du-an/data và du-an/src, rồi tạo file rỗng du-an/src/main.py. Đang đứng trong du-an/data, hãy viết (a) đường dẫn tương đối tới main.py, (b) đường dẫn tuyệt đối tới thư mục du-an. Dùng ls và pwd để chứng minh cả hai đường dẫn đúng.",
       "Hai dấu chấm .. nghĩa là thư mục cha. Đường dẫn tuyệt đối luôn bắt đầu bằng dấu /; lệnh pwd in ra đường dẫn tuyệt đối của nơi đang đứng.",
       "Bước 1: mkdir -p du-an/data du-an/src tạo cả hai thư mục trong một lệnh. Bước 2: touch du-an/src/main.py tạo file rỗng. Bước 3: cd du-an/data. Bước 4: từ data, lùi một cấp rồi vào src, nên đường dẫn tương đối là ../src/main.py; ls ../src/main.py in lại đúng tên đó. Bước 5: đường dẫn tuyệt đối của du-an là kết quả của pwd khi đứng ở du-an; cd .. rồi pwd sẽ in ra nó. Bước 6: ls với đường dẫn tuyệt đối nối thêm /src/main.py cũng tìm thấy file, chứng tỏ hai cách viết chỉ cùng một nơi.",
       "Tạo đúng cấu trúc (2 điểm). Đường dẫn tương đối đúng và không chứa tên thư mục tạm (4 điểm). Đường dẫn tuyệt đối bắt đầu bằng / và ls tìm thấy file (4 điểm).",
       r'''#!/usr/bin/env bash
# Đường dẫn tương đối và tuyệt đối, thử trong một thư mục tạm
set -euo pipefail
work=$(mktemp -d)
cd "$work"
goc=$(pwd -P)
mkdir -p du-an/data du-an/src
touch du-an/src/main.py
cd du-an/data
ls ../src/main.py                          # tương đối: lùi một cấp rồi vào src
ls "$goc/du-an/src/main.py" > /dev/null    # tuyệt đối: bắt đầu từ /
[ "$(cd .. && pwd -P)" = "$goc/du-an" ]
echo OK
''', lang="sh"),
    ex("van_dung", "code",
       "File diem.txt có 5 dòng, mỗi dòng gồm tên và điểm cách nhau một dấu cách: An 7.5, Binh 9.0, Chi 6.0, Dung 8.5, Giang 9.5. Chỉ dùng pipe và chuyển hướng, không mở trình soạn thảo: (a) in ra 3 người điểm cao nhất theo thứ tự giảm dần, (b) ghi số dòng của file vào so-dong.txt.",
       "sort có tuỳ chọn -k để chọn cột, -n để so theo số, -r để đảo thứ tự. Đặt LC_ALL=C trước sort để dấu chấm luôn được hiểu là dấu thập phân. wc -l đọc từ stdin sẽ chỉ in con số.",
       "Bước 1: sắp theo cột 2, kiểu số, giảm dần: LC_ALL=C sort -k2 -n -r diem.txt. Bước 2: nối sang head -n 3 để lấy 3 dòng đầu; kết quả là Giang 9.5, Binh 9.0, Dung 8.5. Bước 3: wc -l < diem.txt đọc file qua stdin nên chỉ in số 5, không kèm tên file. Bước 4: thêm > so-dong.txt để ghi con số đó vào file. Kiểm lại bằng cat so-dong.txt.",
       "Ba dòng đúng và đúng thứ tự (5 điểm). so-dong.txt chỉ chứa số 5 (3 điểm). Không dùng trình soạn thảo hay ngôn ngữ khác (2 điểm).",
       r'''#!/usr/bin/env bash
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
''', lang="sh"),
    ex("mo_rong", "code",
       "Viết script dem.sh nhận một tham số là tên thư mục. Script đếm số file .py và số file .csv nằm trực tiếp trong thư mục đó (không tính thư mục con) rồi in hai dòng dạng py: 2 và csv: 1. Nếu thư mục không tồn tại, script in thông báo ra stderr và thoát với mã 1.",
       "Tham số đầu tiên là $1. Kiểm tra thư mục bằng [ -d ... ]. Vòng for f in \"$1\"/* đi qua từng mục trong thư mục; [[ $f == *.py ]] so tên với mẫu. Ghi ra stderr bằng >&2.",
       "Bước 1: đầu script, nếu [ ! -d \"$1\" ] thì echo thông báo >&2 rồi exit 1. Bước 2: đặt hai biến đếm py=0 và csv=0. Bước 3: lặp for f in \"$1\"/*; với mỗi f, nếu tên khớp *.py thì tăng py, nếu khớp *.csv thì tăng csv, bằng phép tính $((py + 1)). Bước 4: in hai dòng kết quả. Bước 5: chmod +x dem.sh rồi thử với một thư mục có 2 file .py, 1 file .csv, 1 file .txt và một thư mục con chứa file .py: kết quả phải là py: 2, csv: 1 vì vòng lặp không đi vào thư mục con. Bước 6: thử với tên thư mục không có thật, kiểm tra mã thoát bằng echo $? phải là 1.",
       "Đếm đúng trên thư mục thử (4 điểm). Không đếm file trong thư mục con (2 điểm). Thư mục không tồn tại: có thông báo ở stderr và mã thoát 1 (3 điểm). Biến được đặt trong dấu nháy kép (1 điểm).",
       r'''#!/usr/bin/env bash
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
''', lang="sh"),
    ],
    ["Lệnh cd ../.. đưa bạn tới đâu nếu đang ở /home/an/du-an/src?",
     "Khác nhau giữa > và >> khi ghi vào một file đã có nội dung?",
     "Vì sao gõ python chạy được dù file python không nằm trong thư mục hiện tại?"]),

lesson("K2", 2, "Môi trường dòng lệnh: tham số, luồng, mã thoát, tín hiệu, SSH", 3,
    "Điều khiển được chương trình dòng lệnh qua tham số, ba luồng dữ liệu, biến môi trường, mã thoát và tín hiệu; biết tạo SSH key.",
    ["Truyền argument, flag và glob cho một chương trình",
     "Chuyển hướng riêng stdout và stderr",
     "Đặt biến môi trường bằng export, xem bằng printenv",
     "Nối lệnh theo mã thoát bằng && và ||",
     "Dừng và chạy nền tiến trình bằng Ctrl-C, kill, jobs, fg, bg",
     "Tạo SSH key và đặt bí danh máy trong ~/.ssh/config"],
    src("Command-line Environment", PROVIDER, MS + "command-line-environment/",
        "Video bài giảng và các mục từ The Command Line Interface đến Remote Machines. Terminal Multiplexers và Customizing the Shell: đọc và làm thử 15 phút. AI in the Shell và Terminal Emulators: đọc để biết.",
        "Mở ngày 21/12/2026 (bản lưu 20/12/2026): trang có video YouTube nhúng và mục Exercises 24 bài chia 8 nhóm, " + NO_SOLUTION + ".", youtube_id="ccBGsPedE9Q"),
    [fr("GNU Bash Reference Manual", "https://www.gnu.org/software/bash/manual/bash.html",
        "Mục 3.6 Redirections và mục 3.7.5 Exit Status",
        "Định nghĩa chính xác từng dạng chuyển hướng và quy ước mã thoát mà bài giảng chỉ nêu qua ví dụ."),
     fr("GitHub Docs: Connecting to GitHub with SSH", "https://docs.github.com/en/authentication/connecting-to-github-with-ssh",
        "Ba bài Generating a new SSH key and adding it to the ssh-agent, Adding a new SSH key to your GitHub account, Testing your SSH connection (bước thêm key cần tài khoản GitHub miễn phí)",
        "Dùng chính SSH key vừa học để đẩy mã lên GitHub ở bài sản phẩm của module.")],
    [("Exercises của bài Command-line Environment", MS + "command-line-environment/",
      "Mục Exercises, 24 bài trong 8 nhóm; ưu tiên các nhóm Arguments and Globs, Return Codes, Signals and Job Control; " + NO_SOLUTION)],
    [
    ex("nhan_biet", "code",
       "Hàm hai_luong in dòng ket qua ra stdout và dòng canh bao ra stderr. Chưa chạy, hãy đoán: (a) sau hai_luong > out.txt 2> err.txt, mỗi file chứa gì; (b) hai_luong 2>/dev/null | wc -l in số mấy; (c) hai_luong 2>&1 | wc -l in số mấy. Sau đó chạy để đối chiếu.",
       "Pipe chỉ nối stdout của lệnh bên trái sang lệnh bên phải. 2>&1 bảo shell cho stderr đi chung đường với stdout.",
       "Bước 1: > chỉ chuyển stdout, 2> chỉ chuyển stderr, nên out.txt chứa ket qua và err.txt chứa canh bao. Bước 2: ở câu b, stderr bị đổ vào /dev/null, chỉ một dòng stdout đi qua pipe, wc -l in 1. Bước 3: ở câu c, 2>&1 gộp stderr vào stdout trước khi vào pipe, nên wc -l đếm được 2 dòng. Bước 4: chạy script để kiểm cả ba dự đoán.",
       "Đúng nội dung hai file (4 điểm). Đúng hai con số 1 và 2 (4 điểm). Giải thích được vì sao pipe không mang stderr (2 điểm).",
       r'''#!/usr/bin/env bash
# stdout và stderr đi hai đường khác nhau
set -euo pipefail
cd "$(mktemp -d)"

hai_luong() {
    echo "ket qua"
    echo "canh bao" >&2
}

hai_luong > out.txt 2> err.txt
[ "$(cat out.txt)" = "ket qua" ]
[ "$(cat err.txt)" = "canh bao" ]
[ "$(hai_luong 2>/dev/null | wc -l | tr -d ' ')" = "1" ]   # pipe chỉ nhận stdout
[ "$(hai_luong 2>&1 | wc -l | tr -d ' ')" = "2" ]           # gộp stderr vào stdout rồi mới pipe
echo OK
''', lang="sh"),
    ex("van_dung", "code",
       "Viết hàm bash thu_lai nhận số lần tối đa N và một lệnh kèm tham số của nó. Hàm chạy lệnh nhiều nhất N lần, dừng ngay khi lệnh thành công. Hàm trả mã thoát 0 nếu có một lần thành công và 1 nếu cả N lần đều thất bại. Ví dụ dùng: thu_lai 5 curl -fsS https://example.com.",
       "shift bỏ tham số đầu tiên, sau đó \"$@\" chính là lệnh cần chạy. if \"$@\"; then ... kiểm tra mã thoát của lệnh mà không cần đọc $?.",
       "Bước 1: lưu N vào biến local rồi shift để phần còn lại của \"$@\" là lệnh. Bước 2: dùng biến đếm lan bắt đầu từ 1 và vòng while [ \"$lan\" -le \"$toi_da\" ]. Bước 3: trong vòng lặp, if \"$@\"; then return 0; fi, nếu không thì tăng lan. Bước 4: ra khỏi vòng lặp nghĩa là hết lượt, return 1. Bước 5: thử với một lệnh giả thất bại 2 lần đầu rồi thành công ở lần 3 (đếm số lần gọi bằng một file): thu_lai 5 phải thành công sau đúng 3 lần, thu_lai 2 phải thất bại sau đúng 2 lần.",
       "Dừng ngay khi thành công, không chạy thừa (3 điểm). Trả đúng mã 0 và 1 (3 điểm). Lệnh có tham số chứa dấu cách vẫn chạy đúng nhờ \"$@\" (2 điểm). Có ca thử chứng minh số lần gọi (2 điểm).",
       r'''#!/usr/bin/env bash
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
''', lang="sh"),
    ex("mo_rong", "code",
       "Viết script lam-viec.sh: tạo một file tạm, ghi tên file đó vào ten-file-tam.txt, rồi chạy vòng lặp vô hạn. Khi script bị dừng bằng SIGTERM hoặc Ctrl-C, nó phải tự xoá file tạm trước khi thoát. Chứng minh: chạy script ở nền, gửi SIGTERM, kiểm tra file tạm đã mất và mã thoát là 143.",
       "trap 'lệnh' EXIT chạy lệnh mỗi khi script thoát. Thêm trap cho INT và TERM để biến tín hiệu thành một lần exit bình thường. $! là PID của tiến trình nền vừa chạy; wait PID trả về mã thoát của nó.",
       "Bước 1: trong lam-viec.sh, tạo file bằng mktemp và viết hàm don_dep xoá file đó. Bước 2: trap don_dep EXIT để hàm chạy ở mọi lần thoát; trap 'exit 130' INT và trap 'exit 143' TERM để khi nhận tín hiệu thì script thoát, kéo theo trap EXIT. Bước 3: vòng lặp while true; do sleep 0.1; done giữ script sống. Bước 4: ở terminal, chạy ./lam-viec.sh & rồi lấy pid=$!. Bước 5: chờ tới khi ten-file-tam.txt có nội dung, đọc tên file tạm, kiểm tra nó tồn tại. Bước 6: kill -TERM \"$pid\" rồi wait \"$pid\"; mã thoát 143 bằng 128 cộng 15, số của SIGTERM. Bước 7: kiểm tra file tạm không còn.",
       "File tạm bị xoá sau SIGTERM (4 điểm). Mã thoát là 143 (2 điểm). Dùng trap EXIT thay vì lặp lại lệnh xoá ở nhiều nơi (2 điểm). Có bước chờ script khởi động xong trước khi gửi tín hiệu (2 điểm).",
       r'''#!/usr/bin/env bash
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
''', lang="sh"),
    ],
    ["Lệnh make && ./chay || echo loi in chữ loi trong những trường hợp nào?",
     "Khác nhau giữa SIGTERM và SIGKILL đối với một script có trap?",
     "Biến đặt bằng x=1 và export x=1 khác nhau thế nào với chương trình con?"]),

lesson("K2", 3, "Môi trường phát triển: Vim, language server, công cụ AI trong editor", 2.5,
    "Sửa được file bằng Vim ở mức cơ bản và thiết lập editor có gợi ý, báo lỗi cho dự án Python trong WSL.",
    ["Chuyển giữa Normal, Insert và Visual mode trong Vim",
     "Ghép lệnh Vim từ thao tác, số đếm và chuyển động",
     "Dùng modifier i và a để sửa trong ngoặc, trong nháy",
     "Bật language server để có go-to-definition và báo lỗi khi gõ",
     "Mở thư mục dự án nằm trong WSL bằng VS Code"],
    src("Development Environment and Tools", PROVIDER, MS + "development-environment/",
        "Video bài giảng; mục Text editing and Vim từ Modal editing đến Putting it all together; mục Code intelligence and language servers. Hai mục AI-powered development và Extensions and other IDE functionality: đọc để biết.",
        "Mở ngày 21/12/2026 (bản lưu 13/12/2026): trang có video YouTube nhúng và mục Exercises 4 bài, " + NO_SOLUTION + ".", youtube_id="QnM1nVzrkx8"),
    [fr("The Missing Semester 2020: Editors (Vim)", "https://missing.csail.mit.edu/2020/editors/",
        "Các mục Customizing Vim và Vim-mode in other programs",
        "Cấu hình Vim tối thiểu và bật phím Vim trong shell, trong editor khác."),
     fr("Visual Studio Code Docs: Developing in WSL", "https://code.visualstudio.com/docs/remote/wsl",
        "Mục Getting started",
        "Cách mở thư mục dự án nằm trong WSL bằng VS Code chạy trên Windows 11.")],
    [("Exercises của bài Development Environment and Tools", MS + "development-environment/",
      "Mục Exercises, 4 bài; bài 3 về cấu hình language server là bài nên làm trước; " + NO_SOLUTION)],
    [
    ex("nhan_biet", "ly_thuyet",
       "File có đúng một dòng: total = price * (1 + tax) # tam. Con trỏ ở ký tự đầu dòng, Vim đang ở Normal mode. Với mỗi lệnh sau, áp lên dòng gốc, hãy viết nội dung file sau khi gõ: (a) dw, (b) 2dw, (c) f(di(, (d) fpD, (e) yyp.",
       "Đọc lệnh theo dạng thao tác cộng chuyển động: d là xoá, w là tới đầu từ kế tiếp, f( là nhảy tới dấu ( gần nhất trên dòng, i( là phần bên trong cặp ngoặc, D xoá tới cuối dòng.",
       "Bước 1: dw xoá từ con trỏ tới đầu từ kế tiếp, còn lại = price * (1 + tax) # tam. Bước 2: 2dw làm việc đó hai lần, xoá cả total và dấu =, còn lại price * (1 + tax) # tam. Bước 3: f( đưa con trỏ tới dấu (, di( xoá phần trong ngoặc, còn lại total = price * () # tam. Bước 4: fp nhảy tới chữ p của price, D xoá từ đó tới cuối dòng, còn lại total = và một dấu cách ở cuối. Bước 5: yy sao chép cả dòng, p dán xuống dưới, file có hai dòng giống hệt dòng gốc. Kiểm tra: file lời giải chạy Vim thật với từng chuỗi phím và so kết quả.",
       "Mỗi câu đúng từng ký tự: 2 điểm, tối đa 10. Đạt khi được từ 8 điểm và đọc được mỗi lệnh thành lời.",
       r'''"""Kiểm đáp án bằng cách chạy Vim thật ở chế độ không giao diện."""
import shutil
import subprocess
import tempfile
from pathlib import Path

GOC = "total = price * (1 + tax) # tam\n"
CASES = {
    "dw": "= price * (1 + tax) # tam\n",
    "2dw": "price * (1 + tax) # tam\n",
    "f(di(": "total = price * () # tam\n",
    "fpD": "total = \n",
    "yyp": GOC + GOC,
}


def go_phim(keys, text):
    """Mở file chứa text, gõ keys ở Normal mode từ đầu file, lưu, trả về nội dung mới."""
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "a.txt"
        path.write_text(text, encoding="utf-8")
        subprocess.run(["vim", "-u", "NONE", "-N", "-es", "-c", "normal! gg0" + keys, "-c", "wq", str(path)],
                       check=True, timeout=20)
        return path.read_text(encoding="utf-8")


if __name__ == "__main__":
    assert shutil.which("vim"), "Chưa có Vim: trong WSL chạy sudo apt install vim"
    for keys, want in CASES.items():
        got = go_phim(keys, GOC)
        assert got == want, (keys, got)
        print(f"{keys:6} -> {got.rstrip()!r}")
    print("OK")
''', lang="py"),
    ex("van_dung", "code",
       "File tinh.py có 3 dòng và 4 lỗi: dòng 1 là def area(w, h) thiếu dấu hai chấm; dòng 2 là retun w * w (sai chính tả và nhân nhầm w với w); dòng 3 là print(area(3 4)) thiếu dấu phẩy. Chỉ dùng phím của Vim, không dùng chuột hay phím mũi tên, hãy viết chuỗi phím sửa cả 4 lỗi theo thứ tự từ trên xuống, bắt đầu từ đầu file ở Normal mode. Chạy file sau khi sửa phải in 12.",
       "A vào Insert mode ở cuối dòng. f theo sau là một ký tự sẽ nhảy tới ký tự đó về phía sau con trỏ, F nhảy ngược về phía trước. Khi xuống dòng bằng j, con trỏ giữ nguyên cột, nên sau khi sửa ở cuối dòng trên thì con trỏ đang ở gần cuối dòng dưới. r thay đúng một ký tự mà không rời Normal mode.",
       "Bước 1: dòng 1, gõ A rồi : rồi Esc để thêm dấu hai chấm cuối dòng. Bước 2: j xuống dòng 2; con trỏ đang ở cuối dòng nên dùng Fn để nhảy ngược tới chữ n của retun (fn sẽ thất bại vì phía sau con trỏ không còn chữ n); i rồi r rồi Esc chèn chữ r vào trước n, thành return. Bước 3: $ tới ký tự cuối dòng là chữ w thứ hai; rh thay nó bằng h. Bước 4: j xuống dòng 3, con trỏ lại ở cuối dòng; F3 nhảy ngược tới số 3; a rồi , rồi Esc thêm dấu phẩy sau số 3. Bước 5: :wq để lưu và thoát. Chuỗi phím đầy đủ: A:<Esc> j Fn ir<Esc> $ rh j F3 a,<Esc>. Chạy python3 tinh.py in ra 12.",
       "File sau khi sửa chạy được và in 12 (4 điểm). Mỗi lỗi sửa bằng không quá 5 phím (4 điểm). Không dùng phím mũi tên hay chuột (2 điểm).",
       r'''"""Gõ chuỗi phím Vim lên file lỗi, rồi chạy file đã sửa."""
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

LOI = "def area(w, h)\n    retun w * w\nprint(area(3 4))\n"
DUNG = "def area(w, h):\n    return w * h\nprint(area(3, 4))\n"
ESC = "\x1b"
PHIM = "A:" + ESC + "jFnir" + ESC + "$rhjF3a," + ESC   # sau j con trỏ ở cuối dòng nên tìm ngược bằng F

if __name__ == "__main__":
    assert shutil.which("vim"), "Chưa có Vim: trong WSL chạy sudo apt install vim"
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "tinh.py"
        path.write_text(LOI, encoding="utf-8")
        subprocess.run(["vim", "-u", "NONE", "-N", "-es", "-c", "normal! gg0" + PHIM, "-c", "wq", str(path)],
                       check=True, timeout=20)
        assert path.read_text(encoding="utf-8") == DUNG, path.read_text(encoding="utf-8")
        out = subprocess.run([sys.executable, str(path)], capture_output=True, text=True, check=True).stdout
        print(out.strip())
        assert out.strip() == "12"
    print("OK")
''', lang="py"),
    ex("mo_rong", "code",
       "Language server báo lỗi ngay khi bạn gõ, không cần chạy chương trình. Đọc file sau và đoán ba cảnh báo mà một công cụ phân tích tĩnh sẽ nêu, kèm số dòng: dòng 1 import os; dòng 2 import math; dòng 3 trống; dòng 4 def chu_vi(r):; dòng 5 return 2 * math.pi * R; dòng 6 trống; dòng 7 ket_qua = chu_vi(2); dòng 8 print(ketqua). Sau đó cài pyflakes (pip install pyflakes) và chạy python -m pyflakes trên file để đối chiếu. Cuối cùng sửa file cho hết cảnh báo.",
       "Phân tích tĩnh chỉ đọc mã: nó thấy tên nào được import mà không dùng và tên nào được dùng mà chưa từng được gán. Python phân biệt chữ hoa với chữ thường.",
       "Bước 1: dòng 1 import os nhưng cả file không dùng os: cảnh báo import không dùng. Bước 2: dòng 5 dùng R trong khi tham số tên r: tên chưa định nghĩa. Bước 3: dòng 8 in ketqua trong khi biến tên ket_qua: tên chưa định nghĩa. Bước 4: chạy pyflakes, công cụ in đúng ba dòng cảnh báo ở các dòng 1, 5, 8. Bước 5: sửa bằng cách xoá import os, đổi R thành r, đổi ketqua thành ket_qua; chạy lại pyflakes không còn in gì, và chương trình in 12.566370614359172. Hai lỗi tên chưa định nghĩa chỉ lộ ra lúc chạy tới dòng đó; language server giúp thấy chúng trước.",
       "Đoán đúng ba cảnh báo kèm số dòng (6 điểm). Bản sửa không còn cảnh báo và chạy đúng (3 điểm). Nêu được vì sao lỗi dòng 8 không được phát hiện nếu dòng 5 làm chương trình dừng trước (1 điểm).",
       r'''"""Đối chiếu ba cảnh báo dự đoán với pyflakes, rồi kiểm bản đã sửa."""
import subprocess
import sys
import tempfile
from pathlib import Path

LOI = """import os
import math

def chu_vi(r):
    return 2 * math.pi * R

ket_qua = chu_vi(2)
print(ketqua)
"""
SUA = LOI.replace("import os\n", "").replace("* R", "* r").replace("print(ketqua)", "print(ket_qua)")


def pyflakes(path):
    p = subprocess.run([sys.executable, "-m", "pyflakes", str(path)], capture_output=True, text=True)
    assert "No module named pyflakes" not in p.stderr, "Chưa cài pyflakes: pip install pyflakes"
    return p.stdout.strip().splitlines()


if __name__ == "__main__":
    with tempfile.TemporaryDirectory() as tmp:
        a = Path(tmp) / "loi.py"
        a.write_text(LOI, encoding="utf-8")
        lines = pyflakes(a)
        for line in lines:
            print(line.split("loi.py:")[-1])
        assert len(lines) == 3
        assert any(":1:" in x and "imported but unused" in x for x in lines)
        assert any(":5:" in x and "undefined name 'R'" in x for x in lines)
        assert any(":8:" in x and "undefined name 'ketqua'" in x for x in lines)

        b = Path(tmp) / "sua.py"
        b.write_text(SUA, encoding="utf-8")
        assert pyflakes(b) == []
        out = subprocess.run([sys.executable, str(b)], capture_output=True, text=True, check=True).stdout.strip()
        assert out == "12.566370614359172", out
    print("OK")
''', lang="py"),
    ],
    ["Trong Vim, vì sao phải Esc trước khi gõ lệnh dd?",
     "Lệnh ci\" làm gì và khác di\" ở điểm nào?",
     "Language server lấy thông tin gì từ dự án để nhảy tới định nghĩa của một hàm?"]),

lesson("K2", 4, "Gỡ lỗi và đo hiệu năng", 2,
    "Tìm được nguyên nhân lỗi bằng logging và debugger, và đo được đoạn mã nào chậm trước khi tối ưu.",
    ["Thay print bằng logging có mức DEBUG, INFO, WARNING",
     "Đặt breakpoint, chạy từng bước và xem biến bằng debugger",
     "Đo thời gian bằng lệnh time, phân biệt real, user, sys",
     "Dùng profiler tìm hàm chiếm nhiều thời gian nhất",
     "So sánh hai cách cài đặt bằng phép đo lặp lại nhiều lần"],
    src("Debugging and Profiling", PROVIDER, MS + "debugging-profiling/",
        "Video bài giảng; các mục Printf Debugging and Logging, Debuggers, AI for Debugging, Timing, CPU Profilers, Benchmarking. Các mục về system call, eBPF, mạng, bộ nhớ, perf và Valgrind dành cho chương trình C: đọc lướt để biết tên công cụ.",
        "Mở ngày 21/12/2026 (bản lưu 19/12/2026): trang có video YouTube nhúng và mục Exercises 10 bài (5 bài Debugging, 5 bài Profiling), " + NO_SOLUTION + ".", youtube_id="8VYT9TcUmKs"),
    [fr("Python Docs: pdb, The Python Debugger", "https://docs.python.org/3/library/pdb.html",
        "Mục Debugger commands",
        "Bảng lệnh đầy đủ của pdb để áp phần Debuggers của bài giảng vào Python; trang khuyên chèn điểm dừng bằng breakpoint()."),
     fr("Python Docs: profile, Pure Python profiler", "https://docs.python.org/3/library/profile.html",
        "Mục What is deterministic profiling?",
        "Giải thích profiler kiểu đếm từng lời gọi hàm hoạt động thế nào; trang cũng ghi module profile đang được thay bằng profiling.tracing.")],
    [("Exercises của bài Debugging and Profiling", MS + "debugging-profiling/",
      "Mục Exercises: 5 bài Debugging và 5 bài Profiling; nhiều bài dùng công cụ cho C, chọn các bài làm được với Python; " + NO_SOLUTION)],
    [
    ex("nhan_biet", "code",
       "Hàm doc_diem(dong) nhận một dòng dạng tên,điểm và trả về (tên, điểm kiểu float). Viết hàm sao cho: dòng hợp lệ thì ghi một log mức DEBUG; điểm ngoài khoảng 0 đến 10 thì ghi log mức WARNING và vẫn trả kết quả; dòng không tách được thì ghi log mức ERROR và trả None. Sau đó cho biết: khi đặt mức log là WARNING, ba dòng An,8.5 và Binh,11 và hong thì có mấy dòng log hiện ra?",
       "Tạo logger bằng logging.getLogger(__name__). Mức log đặt ở WARNING sẽ ẩn mọi thông báo DEBUG và INFO.",
       "Bước 1: log = logging.getLogger(\"diem\"). Bước 2: trong hàm, thử tách dong.split(\",\") và đổi float trong khối try; nếu ValueError thì log.error rồi return None. Bước 3: nếu điểm nằm ngoài [0, 10] thì log.warning. Bước 4: log.debug cho mọi dòng đọc được, rồi return. Bước 5: với mức WARNING, dòng An,8.5 chỉ sinh DEBUG nên không hiện; Binh,11 sinh một WARNING; hong sinh một ERROR. Có 2 dòng log hiện ra. Bước 6: hạ mức xuống DEBUG thì có 4 dòng, vì hai dòng hợp lệ mỗi dòng thêm một DEBUG.",
       "Ba mức log dùng đúng chỗ (4 điểm). Trả đúng giá trị cho cả ba loại dòng (3 điểm). Đếm đúng 2 dòng ở mức WARNING và 4 dòng ở mức DEBUG (3 điểm).",
       r'''import logging

log = logging.getLogger("diem")


def doc_diem(dong):
    """Trả về (tên, điểm) hoặc None nếu dòng hỏng."""
    try:
        ten, diem = dong.split(",")
        diem = float(diem)
    except ValueError:
        log.error("Dòng hỏng: %r", dong)
        return None
    if not 0 <= diem <= 10:
        log.warning("Điểm ngoài khoảng 0-10: %r", dong)
    log.debug("Đọc được %s = %s", ten, diem)
    return ten, diem


class Dem(logging.Handler):
    """Handler gom các bản ghi log để đếm trong ca thử."""
    def __init__(self):
        super().__init__()
        self.ban_ghi = []

    def emit(self, record):
        self.ban_ghi.append(record.levelname)


if __name__ == "__main__":
    dem = Dem()
    log.addHandler(dem)
    dong_thu = ["An,8.5", "Binh,11", "hong"]

    log.setLevel(logging.WARNING)
    ket_qua = [doc_diem(d) for d in dong_thu]
    assert ket_qua == [("An", 8.5), ("Binh", 11.0), None]
    assert dem.ban_ghi == ["WARNING", "ERROR"]
    print("mức WARNING:", len(dem.ban_ghi), "dòng log")

    dem.ban_ghi.clear()
    log.setLevel(logging.DEBUG)
    for d in dong_thu:
        doc_diem(d)
    assert dem.ban_ghi == ["DEBUG", "WARNING", "DEBUG", "ERROR"]
    print("mức DEBUG:", len(dem.ban_ghi), "dòng log")
    print("OK")
'''),
    ex("van_dung", "code",
       "Hàm trung_binh_truot(xs, k) phải trả về list các trung bình của mọi cửa sổ k phần tử liên tiếp; với xs = [1, 2, 3, 4, 5] và k = 2 kết quả đúng là [1.5, 2.5, 3.5, 4.5]. Bản đang có là: return [sum(xs[i:i + k]) / k for i in range(len(xs) - k)] và nó trả thiếu một phần tử. Dùng pdb (đặt breakpoint() trước dòng return) để xem len(xs) - k và các cửa sổ, tìm lỗi rồi sửa. Hàm sửa xong phải trả list rỗng khi k lớn hơn len(xs).",
       "Trong pdb: p biểu_thức để in giá trị, n để chạy dòng kế, c để chạy tiếp. Đếm xem với 5 phần tử và k = 2 thì có mấy vị trí bắt đầu hợp lệ cho cửa sổ.",
       "Bước 1: thêm breakpoint() vào đầu hàm, chạy file; chương trình dừng ở dấu nhắc (Pdb). Bước 2: gõ p len(xs) - k được 3, tức range(3) cho i = 0, 1, 2: chỉ ba cửa sổ. Bước 3: gõ p [xs[i:i + k] for i in range(len(xs) - k + 1)] thấy bốn cửa sổ [1, 2], [2, 3], [3, 4], [4, 5]: cận đúng phải là len(xs) - k + 1. Bước 4: gõ q để thoát, xoá breakpoint(), sửa range. Bước 5: khi k > len(xs) thì len(xs) - k + 1 nhỏ hơn hoặc bằng 0, range rỗng, hàm tự trả []. Bước 6: chạy các assert để chắc bản sửa đúng với k = 1, k = len(xs) và k lớn hơn len(xs).",
       "Chỉ ra đúng lỗi lệch một ở cận của range (4 điểm). Bản sửa qua cả bốn ca thử (4 điểm). Mô tả được ít nhất hai lệnh pdb đã dùng (2 điểm).",
       r'''def trung_binh_truot(xs, k):
    """Trung bình của mọi cửa sổ k phần tử liên tiếp trong xs."""
    # Bản lỗi dùng range(len(xs) - k): thiếu cửa sổ cuối cùng.
    return [sum(xs[i:i + k]) / k for i in range(len(xs) - k + 1)]


if __name__ == "__main__":
    assert trung_binh_truot([1, 2, 3, 4, 5], 2) == [1.5, 2.5, 3.5, 4.5]
    assert trung_binh_truot([1, 2, 3, 4, 5], 1) == [1.0, 2.0, 3.0, 4.0, 5.0]
    assert trung_binh_truot([1, 2, 3, 4, 5], 5) == [3.0]
    assert trung_binh_truot([1, 2, 3], 4) == []
    print(trung_binh_truot([1, 2, 3, 4, 5], 2))
    print("OK")
'''),
    ex("mo_rong", "code",
       "Hai hàm cùng đếm số phần tử của list a có mặt trong list b: dem_cham dùng phép in trên list, dem_nhanh đổi b thành set trước. Với a và b cùng dài 3000 phần tử: (a) dùng cProfile chạy một hàm gọi cả hai, tìm hàm chiếm nhiều thời gian nhất; (b) dùng timeit đo riêng từng hàm, lấy giá trị nhỏ nhất của 3 lần lặp; (c) giải thích tỉ số thời gian bằng độ phức tạp đã học ở K1.",
       "cProfile.Profile() có enable() và disable(); pstats.Stats sắp theo tottime cho biết hàm nào tự nó tốn thời gian nhất. Với timeit.repeat, lấy min vì các lần chậm hơn là do nhiễu của máy.",
       "Bước 1: viết dem_cham bằng sum(1 for x in a if x in b) và dem_nhanh giống vậy nhưng với tap = set(b). Bước 2: kiểm hai hàm cho cùng kết quả. Bước 3: bọc lời gọi cả hai trong Profile, lấy bảng thống kê sắp theo tottime: dòng đầu là dem_cham hoặc biểu thức sinh bên trong nó. Bước 4: timeit.repeat mỗi hàm 3 lần, mỗi lần gọi 1 lượt, lấy min. Bước 5: tỉ số thường từ vài chục tới vài trăm lần tuỳ máy. Lý do: x in list phải dò lần lượt, tốn O(n) mỗi lần, cả hàm là O(n²); với dữ liệu thử trong file lời giải là khoảng 5,6 triệu phép so (1500 phần tử không có trong b, mỗi phần tử dò hết 3000 vị trí; 1500 phần tử còn lại dò trung bình khoảng 750 vị trí). x in set trung bình O(1), cả hàm là O(n). Bước 6: kết luận chỉ tối ưu sau khi profiler chỉ ra đúng chỗ chậm.",
       "Hai hàm cho cùng kết quả (2 điểm). Profiler chỉ ra đúng dem_cham (3 điểm). Phép đo lặp lại và lấy min (2 điểm). Giải thích bằng O(n²) so với O(n) (3 điểm).",
       r'''import cProfile
import pstats
import timeit


def dem_cham(a, b):
    """Đếm phần tử của a có trong list b: mỗi phép in dò cả list."""
    return sum(1 for x in a if x in b)


def dem_nhanh(a, b):
    """Như trên nhưng tra trong set."""
    tap = set(b)
    return sum(1 for x in a if x in tap)


def ca_hai(a, b):
    return dem_cham(a, b), dem_nhanh(a, b)


if __name__ == "__main__":
    n = 3000
    a = list(range(n))
    b = list(range(n // 2, n + n // 2))      # nửa sau của a trùng nửa đầu của b
    assert ca_hai(a, b) == (n // 2, n // 2)

    prof = cProfile.Profile()
    prof.enable()
    ca_hai(a, b)
    prof.disable()
    stats = pstats.Stats(prof)
    cham_nhat = max(stats.stats.items(), key=lambda kv: kv[1][2])   # kv[1][2] là tottime
    ten_ham = cham_nhat[0][2]
    dong = cham_nhat[0][1]
    print("tốn thời gian nhất:", ten_ham, "dòng", dong)
    # Biểu thức sinh trong dem_cham nằm ở dòng 8 của file này.
    assert ten_ham in ("dem_cham", "<genexpr>") and dong in (6, 8), cham_nhat[0]

    t_cham = min(timeit.repeat(lambda: dem_cham(a, b), number=1, repeat=3))
    t_nhanh = min(timeit.repeat(lambda: dem_nhanh(a, b), number=1, repeat=3))
    print(f"dem_cham {t_cham * 1000:.1f} ms, dem_nhanh {t_nhanh * 1000:.3f} ms, tỉ số {t_cham / t_nhanh:.0f}")
    assert t_cham > 5 * t_nhanh
    print("OK")
'''),
    ],
    ["Vì sao nên để lại log mức DEBUG trong mã thay vì xoá các lệnh print sau khi sửa xong lỗi?",
     "Lệnh time in real 2.0s, user 0.1s, sys 0.1s. Chương trình chủ yếu đang làm gì trong 1,8 giây còn lại?",
     "Vì sao lấy giá trị nhỏ nhất, không phải trung bình, khi đo thời gian chạy lặp lại?"]),
]
