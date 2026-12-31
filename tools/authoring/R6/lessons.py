from common import lesson, ex, fr, src

OPENED = "Mở ngày 31/12/2026"
DK = "https://docs.docker.com/learn/content/"
PATH = "?path=get-started-with-docker-containers"
PDK = "Docker Docs, learning path Get started with Docker containers, miễn phí không cần tài khoản"
MS = "https://missing.csail.mit.edu/2026/shipping-code"
WSL = " Lời giải là script bash: trên Windows 11 cài Docker Desktop với WSL 2 rồi chạy trong cửa sổ WSL."

LESSONS = [
lesson("R6", 1, "MIT Missing Semester: Packaging and Shipping Code", 2.5,
    "Hiểu vì sao 'chạy được trên máy tôi' chưa đủ để nộp bài: phụ thuộc, môi trường, artifact, lockfile, rồi container như cách đóng gói cả hệ thống tệp; đọc được một Dockerfile, đoán được layer nào phải dựng lại và chỉ ra lỗi thường gặp.",
    ["Image là bản đóng gói; container là một lần chạy của image",
     "Container dùng chung kernel của máy chủ, máy ảo thì không",
     "Mỗi lệnh Dockerfile tạo một layer được cache",
     "Đổi một layer thì mọi layer sau phải dựng lại",
     "Lockfile và phiên bản cố định giúp dựng lại y hệt"],
    src("Packaging and Shipping Code", "MIT, The Missing Semester of Your CS Education (2026), giấy phép CC BY-NC-SA 4.0", MS,
        "Xem video và đọc các mục Dependencies & Environments, Artifacts & Packaging, Reproducibility, VMs & Containers, Configuration, Services & Orchestration. Mục Publishing đọc lướt.",
        OPENED + ": trang mở không cần tài khoản, có video YouTube nhúng và phần Exercises. Ví dụ trong trang dùng uv để quản lý gói Python; cách làm bằng pip vẫn áp dụng cùng nguyên tắc.",
        youtube_id="KBMiB-8P4Ns"),
    [fr("Docker: What is a container?", DK + "what-is-a-container/" + PATH, "Các mục What a container is, What an image is, Images you can trust",
        "Cùng khái niệm theo cách trình bày của Docker, thêm phần chọn image đáng tin."),
     fr("Docker: Building best practices", "https://docs.docker.com/build/building/best-practices/", "Các mục Leverage build cache, Exclude with .dockerignore, USER",
        "Danh sách quy tắc chính thức để đối chiếu với bộ kiểm Dockerfile ở bài tập 3.")],
    [("The Missing Semester: Packaging and Shipping Code, Exercises", MS, "Bài 3 (cài Docker, dựng trang web của khoá bằng docker compose) và bài 4 (Dockerfile cho app Python chạy cùng Redis)")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Nêu hai điểm khác nhau giữa container và máy ảo, và một hệ quả về an toàn. (b) Từ một image chạy ba container: có mấy bản hệ thống tệp chỉ đọc, mấy lớp ghi riêng? (c) requirements.txt ghi 'fastapi' không kèm phiên bản. Hôm nay dựng image chạy tốt, ba tháng sau dựng lại thì lỗi. Giải thích và nêu cách sửa. (d) Vì sao đặt khoá API bằng lệnh ENV trong Dockerfile là sai, kể cả khi lệnh sau đó xoá biến?",
       "Câu (d): mỗi lệnh tạo một layer, layer cũ không mất đi khi layer sau ghi đè.",
       "(a) Container dùng chung kernel với máy chủ, máy ảo có kernel riêng; vì vậy container khởi động nhanh và nhẹ hơn, nhưng cách ly yếu hơn: lỗi kernel ảnh hưởng tới mọi container. (b) Một bộ layer chỉ đọc dùng chung, ba lớp ghi riêng. (c) Không ghi phiên bản thì pip lấy bản mới nhất ở thời điểm dựng; bản mới có thể đổi giao diện. Sửa bằng phiên bản cố định hoặc lockfile, và cố định cả tag của image nền. (d) Giá trị nằm trong metadata và lịch sử image, ai có image đều đọc được bằng docker history hoặc docker inspect. Truyền khoá lúc chạy (biến môi trường, tệp secret).",
       "(a) hai điểm khác và hệ quả (3 điểm). (b) đúng cả hai số (2 điểm). (c) nguyên nhân và cách sửa (3 điểm). (d) đúng lý do (2 điểm)."),
    ex("van_dung", "code",
       "Viết mô hình cache của Docker bằng Python: hàm dung(dockerfile, tep, cache) nhận danh sách lệnh, từ điển tên tệp và nội dung, tập khoá cache; trả về danh sách lệnh phải chạy lại. Khoá của một layer phụ thuộc khoá của layer trước, chuỗi lệnh, và với COPY thì cả nội dung các tệp được chép. Dùng mô hình so hai Dockerfile: bản A chép toàn bộ mã rồi mới cài thư viện, bản B chép requirements.txt, cài thư viện, rồi mới chép mã. Khi chỉ sửa main.py, bản nào phải chạy lại pip install?",
       "Dùng hashlib.sha256 trên khoá trước cộng nội dung lệnh. COPY . . tính mọi tệp; COPY requirements.txt . chỉ tính một tệp.",
       "Bước 1: tính khoá theo chuỗi, layer sau chứa khoá layer trước nên một thay đổi lan xuống dưới. Bước 2: khoá có trong cache thì bỏ qua, không có thì ghi là phải chạy. Bước 3: dựng lần đầu, sửa main.py, dựng lần hai cho từng bản. Kết quả: A chạy lại pip install, B chỉ chạy lại lệnh COPY . . cuối.",
       "Khoá phụ thuộc layer trước (4 điểm). COPY tính theo nội dung tệp (3 điểm). So sánh A và B có assert (3 điểm).",
       r'''
import hashlib


def bam(*phan):
    return hashlib.sha256("\x00".join(phan).encode("utf-8")).hexdigest()


def tep_duoc_chep(lenh, tep):
    """COPY <nguồn> <đích>: trả về các tệp mà lệnh này đọc."""
    nguon = lenh.split()[1]
    return sorted(tep) if nguon == "." else [nguon]


def dung(dockerfile, tep, cache):
    khoa, chay_lai = "", []
    for lenh in dockerfile:
        phan = [khoa, lenh]
        if lenh.startswith("COPY"):
            for ten in tep_duoc_chep(lenh, tep):
                phan += [ten, tep[ten]]
        khoa = bam(*phan)
        if khoa not in cache:
            chay_lai.append(lenh)
            cache.add(khoa)
    return chay_lai


A = ["FROM python:3.12-slim", "WORKDIR /app", "COPY . .",
     "RUN pip install -r requirements.txt", 'CMD ["python", "main.py"]']
B = ["FROM python:3.12-slim", "WORKDIR /app", "COPY requirements.txt .",
     "RUN pip install -r requirements.txt", "COPY . .", 'CMD ["python", "main.py"]']

if __name__ == "__main__":
    ket_qua = {}
    for ten, df in (("A", A), ("B", B)):
        tep = {"requirements.txt": "fastapi==0.115.0", "main.py": "print(1)"}
        cache = set()
        assert dung(df, tep, cache) == df          # lần đầu: chạy hết
        assert dung(df, tep, cache) == []          # không đổi gì: dùng cache hết
        tep["main.py"] = "print(2)"
        ket_qua[ten] = dung(df, tep, cache)
        print(f"{ten}: sửa main.py, chạy lại {len(ket_qua[ten])} lệnh: {ket_qua[ten]}")
    cai = "RUN pip install -r requirements.txt"
    assert cai in ket_qua["A"] and cai not in ket_qua["B"]
    print("OK")
'''),
    ex("mo_rong", "code",
       "Viết bộ kiểm Dockerfile kiem(van_ban) trả về tập mã lỗi, bắt được sáu lỗi: image nền không có tag hoặc dùng latest (TAG); cài gói Python không ghi phiên bản (PIN); chạy bằng root vì thiếu USER (ROOT); ghi khoá bằng ENV hoặc ARG (SECRET); chép toàn bộ mã trước khi cài thư viện (CACHE); CMD không ở dạng mảng (CMD). Thử với một Dockerfile xấu dính cả sáu lỗi và một Dockerfile tốt không dính lỗi nào.",
       "Gộp dòng kết thúc bằng dấu \\ trước khi xét. CACHE: vị trí của COPY . đứng trước lệnh pip install.",
       "Bước 1: chuẩn hoá thành danh sách (lệnh, đối số). Bước 2: viết từng luật thành một điều kiện nhỏ. Bước 3: hai ca thử và assert tập lỗi. Bộ kiểm này chỉ bắt mẫu dễ thấy, không thay cho công cụ quét image.",
       "Đủ sáu luật (6 điểm). Ca tốt không báo nhầm (2 điểm). Nêu được giới hạn của cách kiểm bằng mẫu (2 điểm).",
       r'''
import re

XAU = """
FROM python
ENV API_KEY=abc123
WORKDIR /app
COPY . .
RUN pip install fastapi uvicorn
CMD uvicorn main:app
"""
TOT = """
# image nền có tag, thư viện cố định trong requirements.txt
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir \\
    -r requirements.txt
COPY . .
RUN useradd --create-home nguoidung
USER nguoidung
CMD ["uvicorn", "main:app", "--host", "0.0.0.0"]
"""


def tach_lenh(van_ban):
    gop = re.sub(r"\\\s*\n\s*", " ", van_ban)
    dong = [d.strip() for d in gop.splitlines()]
    return [tuple(d.split(None, 1)) for d in dong if d and not d.startswith("#")]


def kiem(van_ban):
    lenh, loi = tach_lenh(van_ban), set()
    vi_tri_chep = vi_tri_cai = None
    nguoi_dung = "root"
    for i, (ten, doi_so) in enumerate(lenh):
        ten = ten.upper()
        if ten == "FROM":
            anh = doi_so.split()[0]
            if ":" not in anh or anh.endswith(":latest"):
                loi.add("TAG")
        elif ten in ("ENV", "ARG") and re.search(r"(KEY|TOKEN|SECRET|PASSWORD)\w*\s*[= ]\s*\S", doi_so, re.I):
            loi.add("SECRET")
        elif ten == "COPY" and doi_so.split()[0] == "." and vi_tri_chep is None:
            vi_tri_chep = i
        elif ten == "RUN" and "pip install" in doi_so:
            vi_tri_cai = i
            goi = [t for t in doi_so.split("pip install", 1)[1].split() if not t.startswith("-")]
            if "-r" not in doi_so.split() and any("==" not in g for g in goi):
                loi.add("PIN")
        elif ten == "USER":
            nguoi_dung = doi_so.strip()
        elif ten == "CMD" and not doi_so.startswith("["):
            loi.add("CMD")
    if nguoi_dung in ("root", "0"):
        loi.add("ROOT")
    if vi_tri_chep is not None and vi_tri_cai is not None and vi_tri_chep < vi_tri_cai:
        loi.add("CACHE")
    return loi


if __name__ == "__main__":
    print("bản xấu:", sorted(kiem(XAU)))
    print("bản tốt:", sorted(kiem(TOT)))
    assert kiem(XAU) == {"TAG", "PIN", "ROOT", "SECRET", "CACHE", "CMD"}
    assert kiem(TOT) == set()
    print("OK")
'''),
    ],
    ["Image khác container ở đâu?",
     "Sửa một dòng mã thì những layer nào phải dựng lại?",
     "Vì sao không ghi khoá API vào Dockerfile?"]),

lesson("R6", 2, "Docker: chạy container đầu tiên", 2.5,
    "Dùng thành thạo vòng đời một container: chạy nền, công bố cổng, xem log, vào bên trong, đặt biến môi trường, dừng, chạy lại, xoá; hiểu dữ liệu trong container mất khi xoá container.",
    ["docker run tạo container mới từ image",
     "-p cổng_máy:cổng_container để truy cập từ ngoài",
     "docker logs và docker exec để quan sát bên trong",
     "stop giữ dữ liệu của container, rm thì xoá",
     "Cấu hình qua biến môi trường, không sửa image"],
    src("Run your first container", PDK, DK + "run-your-first-container/" + PATH,
        "Làm đủ bảy bước, từ Step 1: Get the app's image đến Step 7: Stop, start, and remove. Đọc trước trang What is a container? nếu chưa đọc ở bài 1.",
        OPENED + ": trang ghi khoảng 20 phút; image mẫu dựng từ repo docker/getting-started-todo-app." + WSL),
    [fr("Docker: What is a container?", DK + "what-is-a-container/" + PATH, "Toàn bộ trang và phần Check your understanding",
        "Bước đầu của learning path, giải thích registry, repository, tag."),
     fr("MIT Missing Semester: Packaging and Shipping Code", MS, "Mục VMs & Containers",
        "Đối chiếu lệnh docker run với khái niệm image và container.")],
    [("Docker: Run your first container", DK + "run-your-first-container/" + PATH, "Step 3 (chạy bản thứ hai ở cổng khác) và Step 6 (biến môi trường)")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Cho lệnh: docker run -d --name web -p 127.0.0.1:8080:80 -e CHE_DO=demo anh:1.2 (a) Giải thích từng phần. (b) Mở http://localhost:80 trên máy có thấy trang không, vì sao? (c) Muốn chạy thêm một container từ cùng image thì phải đổi hai chỗ nào? (d) Bỏ 127.0.0.1 đi thì khác gì khi bạn đang dùng Wi-Fi ở nơi thi?",
       "Vế trái của -p là phía máy bạn, vế phải là phía container.",
       "(a) -d chạy nền; --name đặt tên; -p nối cổng 8080 của máy, chỉ trên địa chỉ nội bộ, vào cổng 80 của container; -e đặt biến môi trường; anh:1.2 là image và tag. (b) Không: máy chỉ mở cổng 8080. (c) Tên container và cổng phía máy. (d) Cổng được mở trên mọi giao diện mạng, nên máy khác cùng mạng có thể truy cập.",
       "(a) đủ năm phần (4 điểm). (b), (c), (d) mỗi câu 2 điểm."),
    ex("van_dung", "code",
       "Viết script bash chạy hai container từ python:3.12-slim, mỗi container là một máy chủ web python -m http.server ở cổng 8000 bên trong, công bố ở hai cổng khác nhau của máy. Ghi vào container thứ nhất một tệp ghi_chu.txt. Script tự kiểm bốn điều: cả hai đều trả lời HTTP; tệp chỉ có ở container thứ nhất; docker logs thấy yêu cầu GET; tên máy (hostname) bên trong hai container khác nhau. Dọn sạch container khi kết thúc, kể cả khi lỗi.",
       "Dùng trap để dọn. Để Docker tự chọn cổng trống: -p 127.0.0.1::8000 rồi đọc bằng docker port.",
       "Bước 1: đặt trap gọi docker rm -f. Bước 2: chạy hai container, đọc cổng. Bước 3: chờ máy chủ sẵn sàng bằng vòng lặp curl thay vì sleep cố định. Bước 4: docker exec ghi tệp, curl hai cổng. Bước 5: kiểm log và hostname.",
       "Hai container chạy song song (3 điểm). Bốn phép kiểm (4 điểm). Dọn dẹp bằng trap, chờ có giới hạn (3 điểm).",
       r'''
#!/usr/bin/env bash
# Hai container từ một image: cùng cổng bên trong, khác cổng bên ngoài, dữ liệu tách rời.
set -euo pipefail
A="r6b02-a-$$"; B="r6b02-b-$$"
trap 'docker rm -f "$A" "$B" >/dev/null 2>&1 || true' EXIT

for ten in "$A" "$B"; do
  docker run -d --name "$ten" -p 127.0.0.1::8000 -w /web python:3.12-slim \
    python -u -m http.server 8000 >/dev/null
done
cong() { docker port "$1" 8000/tcp | head -n1 | sed 's/.*://'; }
cho() {   # chờ tối đa 20 giây cho tới khi máy chủ trả lời
  for _ in $(seq 40); do curl -fs "http://127.0.0.1:$1/" >/dev/null && return 0; sleep 0.5; done
  echo "cổng $1 không trả lời" >&2; return 1
}
CA=$(cong "$A"); CB=$(cong "$B")
cho "$CA"; cho "$CB"
echo "hai container đều trả lời, cổng khác nhau"; [ "$CA" != "$CB" ]

docker exec "$A" sh -c 'echo "chỉ có ở A" > /web/ghi_chu.txt'
[ "$(curl -fs "http://127.0.0.1:$CA/ghi_chu.txt")" = "chỉ có ở A" ]
[ "$(curl -s -o /dev/null -w '%{http_code}' "http://127.0.0.1:$CB/ghi_chu.txt")" = "404" ]
echo "tệp ghi ở A không xuất hiện ở B"

docker logs "$A" 2>&1 | grep -c 'GET /ghi_chu.txt' | grep -qx 1
echo "docker logs thấy yêu cầu GET"

[ "$(docker exec "$A" hostname)" != "$(docker exec "$B" hostname)" ]
echo "hostname khác nhau"
echo OK
''', lang="sh"),
    ex("mo_rong", "code",
       "Chứng minh bằng script vòng đời dữ liệu và giới hạn tài nguyên: (1) ghi tệp vào container, stop rồi start, tệp còn; (2) rm rồi run lại cùng tên, tệp mất; (3) đặt --memory 64m và --cpus 0.5, đọc lại hai giới hạn bằng docker inspect; (4) biến môi trường truyền lúc chạy hiện ra trong docker inspect, từ đó giải thích vì sao biến môi trường không phải nơi giấu khoá quan trọng.",
       "docker inspect -f '{{.HostConfig.Memory}}' trả về byte; --cpus 0.5 thành NanoCpus 500000000.",
       "Bước 1: container chạy sleep infinity, ghi tệp, stop -t 0, start, đọc lại. Bước 2: rm -f, run lại, test -e phải sai. Bước 3: so 64 * 1024 * 1024 và 500000000. Bước 4: tìm giá trị biến trong .Config.Env. Ai có quyền dùng Docker trên máy đều đọc được biến môi trường.",
       "Phân biệt stop và rm bằng phép kiểm (4 điểm). Hai giới hạn đọc lại đúng (3 điểm). Giải thích về biến môi trường (3 điểm).",
       r'''
#!/usr/bin/env bash
# stop giữ dữ liệu, rm xoá dữ liệu; đọc lại giới hạn tài nguyên và biến môi trường.
set -euo pipefail
C="r6b02-doi-$$"
trap 'docker rm -f "$C" >/dev/null 2>&1 || true' EXIT
chay() {
  docker run -d --name "$C" --memory 64m --cpus 0.5 -e MA_THU=gia-tri-mau \
    python:3.12-slim sleep infinity >/dev/null
}

chay
docker exec "$C" sh -c 'echo xin-chao > /tmp/du_lieu.txt'
docker stop -t 0 "$C" >/dev/null; docker start "$C" >/dev/null
[ "$(docker exec "$C" cat /tmp/du_lieu.txt)" = "xin-chao" ]
echo "stop rồi start: tệp còn"

docker rm -f "$C" >/dev/null; chay
if docker exec "$C" test -e /tmp/du_lieu.txt; then echo "tệp không được còn" >&2; exit 1; fi
echo "rm rồi run lại: tệp mất"

[ "$(docker inspect -f '{{.HostConfig.Memory}}' "$C")" = "$((64 * 1024 * 1024))" ]
[ "$(docker inspect -f '{{.HostConfig.NanoCpus}}' "$C")" = "500000000" ]
echo "giới hạn: 64 MB bộ nhớ, 0,5 CPU"

docker inspect -f '{{json .Config.Env}}' "$C" | grep -q 'MA_THU=gia-tri-mau'
echo "biến môi trường đọc được bằng docker inspect: đừng coi đó là chỗ giấu khoá"
echo OK
''', lang="sh"),
    ],
    ["Trong -p 8080:80, số nào là cổng của máy bạn?",
     "Khi nào dữ liệu trong container mất?",
     "Xem log và vào bên trong container bằng lệnh nào?"]),

lesson("R6", 3, "Docker: giữ dữ liệu bằng volume và bind mount", 2.5,
    "Giữ dữ liệu sống lâu hơn container: dùng named volume cho dữ liệu của ứng dụng, bind mount cho tệp bạn tự sửa, gắn chỉ đọc khi có thể; sao lưu và khôi phục được một volume trước ngày thi.",
    ["Lớp ghi của container mất khi docker rm",
     "Named volume do Docker quản lý, sống lâu hơn container",
     "Bind mount chia sẻ thư mục của máy với container",
     ":ro chặn ghi, kể cả khi container chạy bằng root",
     "Volume cần sao lưu như mọi dữ liệu khác"],
    src("Keep data with volumes and bind mounts", PDK, DK + "keep-data-with-volumes-and-bind-mounts/" + PATH,
        "Làm đủ năm bước, từ Step 1: Watch the data disappear đến Step 5: Choose between a volume and a bind mount, rồi Clean up.",
        OPENED + ": trang ghi khoảng 20 phút." + WSL),
    [fr("Docker: Building best practices", "https://docs.docker.com/build/building/best-practices/", "Các mục Create ephemeral containers và VOLUME",
        "Vì sao nên thiết kế container bỏ đi được và để dữ liệu ở ngoài."),
     fr("MIT Missing Semester: Packaging and Shipping Code", MS, "Mục Configuration",
        "Tách cấu hình khỏi mã, cùng ý với việc gắn tệp cấu hình từ ngoài vào.")],
    [("Docker: Keep data with volumes and bind mounts", DK + "keep-data-with-volumes-and-bind-mounts/" + PATH, "Step 2 và Step 4: volume có tên, rồi gắn chỉ đọc và quan sát ứng dụng lỗi khi cần ghi")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Chọn named volume, bind mount hay không gắn gì cho từng trường hợp và nêu lý do một câu: (a) cơ sở dữ liệu của app ghi chú; (b) mã nguồn đang sửa, muốn container thấy thay đổi ngay; (c) tệp cấu hình chỉ đọc; (d) tệp tạm khi xử lý ảnh; (e) trọng số mô hình 2 GB tải một lần dùng nhiều lần. Sau đó: lệnh docker volume prune nguy hiểm ở chỗ nào?",
       "Hỏi: ai sở hữu dữ liệu, ứng dụng hay bạn? Mất đi có sao không?",
       "(a) Volume: ứng dụng sở hữu, phải còn sau khi thay container. (b) Bind mount: bạn sửa trên máy. (c) Bind mount kèm :ro. (d) Không gắn, mất cũng được. (e) Volume (hoặc bind mount tới thư mục mô hình) để không tải lại và không làm image phình. docker volume prune xoá các volume không có container nào dùng; container vừa bị xoá thì volume dữ liệu của nó cũng thành không được dùng.",
       "Năm lựa chọn có lý do (7 điểm). Giải thích prune (3 điểm)."),
    ex("van_dung", "code",
       "Viết script chạy app ghi chú SQLite nhỏ (một tệp Python dùng sqlite3) trong container. App nằm trên máy, gắn vào bằng bind mount chỉ đọc; cơ sở dữ liệu nằm trong named volume. Kiểm ba điều: thêm hai ghi chú ở hai container khác nhau (mỗi container chạy xong là xoá) vẫn đọc ra đủ hai; không gắn volume thì danh sách rỗng; container không ghi được vào thư mục gắn chỉ đọc.",
       "docker run --rm xoá container ngay khi xong. Gắn: -v \"$PWD/app:/app:ro\" và -v ten_volume:/du_lieu.",
       "Bước 1: viết app/ghi_chu.py với hai lệnh them và xem. Bước 2: hàm chạy container với hai mount. Bước 3: thêm hai lần, xem một lần, so chuỗi. Bước 4: chạy lại không có volume. Bước 5: thử touch /app/x và mong lỗi.",
       "Tách mã (bind, chỉ đọc) và dữ liệu (volume) đúng (4 điểm). Ba phép kiểm (4 điểm). Dọn volume khi xong (2 điểm).",
       r'''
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
''', lang="sh"),
    ex("mo_rong", "code",
       "Viết hai hàm sao_luu và khoi_phuc cho một volume, dùng container tạm để nén và giải nén bằng tar. Kiểm: tạo volume có ba tệp, sao lưu ra tệp .tar.gz trên máy, xoá volume, khôi phục vào volume mới, so mã băm của toàn bộ nội dung trước và sau. Volume nguồn phải được gắn chỉ đọc khi sao lưu.",
       "Container tạm gắn cả volume lẫn thư mục hiện tại: tar czf /ra/sao_luu.tgz -C /vao . Mã băm: find ... | sort | xargs sha256sum | sha256sum.",
       "Bước 1: tạo volume và ghi ba tệp. Bước 2: tính mã băm nội dung. Bước 3: sao lưu với nguồn :ro. Bước 4: xoá volume, tạo volume mới, giải nén. Bước 5: so mã băm. Với cơ sở dữ liệu đang chạy, phải dừng ứng dụng hoặc dùng lệnh sao lưu riêng của nó, vì chép tệp giữa lúc ghi có thể ra bản hỏng.",
       "Sao lưu và khôi phục đúng (5 điểm). So mã băm (3 điểm). Nêu lưu ý khi dữ liệu đang được ghi (2 điểm).",
       r'''
#!/usr/bin/env bash
# Sao lưu một volume ra tệp nén trên máy rồi khôi phục sang volume mới.
set -euo pipefail
CU="r6b03-cu-$$"; MOI="r6b03-moi-$$"; ANH=python:3.12-slim
trap 'docker volume rm -f "$CU" "$MOI" >/dev/null 2>&1 || true' EXIT

sao_luu()   { docker run --rm -v "$1:/vao:ro" -v "$PWD:/ra" "$ANH" tar czf "/ra/$2" -C /vao .; }
khoi_phuc() { docker run --rm -v "$2:/ra" -v "$PWD:/vao:ro" "$ANH" tar xzf "/vao/$1" -C /ra; }
ma_bam()    { docker run --rm -v "$1:/d:ro" "$ANH" sh -c 'cd /d && find . -type f | sort | xargs sha256sum | sha256sum'; }

docker run --rm -v "$CU:/d" "$ANH" sh -c 'mkdir -p /d/anh && echo 1 > /d/a.txt && echo 2 > /d/b.txt && head -c 20000 /dev/urandom > /d/anh/c.bin'
truoc=$(ma_bam "$CU")
sao_luu "$CU" sao_luu.tgz
[ -s sao_luu.tgz ]; echo "đã sao lưu ra sao_luu.tgz"

docker volume rm "$CU" >/dev/null
khoi_phuc sao_luu.tgz "$MOI"
[ "$(ma_bam "$MOI")" = "$truoc" ]
echo "khôi phục xong, mã băm nội dung trùng khớp"
echo OK
''', lang="sh"),
    ],
    ["Dữ liệu nào nên để trong volume, dữ liệu nào nên dùng bind mount?",
     "Gắn :ro có tác dụng gì?",
     "Bạn khôi phục volume từ bản sao lưu bằng cách nào?"]),

lesson("R6", 4, "Docker: nhiều container với Compose", 2.5,
    "Mô tả một ứng dụng nhiều dịch vụ bằng compose.yaml: mạng riêng có tên miền theo tên dịch vụ, volume, healthcheck, thứ tự khởi động; dựng và dọn cả hệ bằng một lệnh để giám khảo chạy lại được.",
    ["Mỗi container một việc: web riêng, dữ liệu riêng",
     "Trong mạng Compose, tên dịch vụ là tên miền",
     "depends_on kèm service_healthy mới thật sự chờ sẵn sàng",
     "Chỉ công bố cổng của dịch vụ cần mở ra ngoài",
     "down giữ volume; down --volumes xoá luôn dữ liệu"],
    src("Run a multi-container app with Compose", PDK, DK + "run-a-multi-container-app-with-compose/" + PATH,
        "Làm đủ sáu bước: nối tay hai container ở Step 3, rồi viết compose.yaml ở Step 4 đến Step 6. Đọc mục What Compose did for you.",
        OPENED + ": trang ghi khoảng 25 phút, dùng image mysql:9.3 (tải về khá nặng)." + WSL),
    [fr("MIT Missing Semester: Packaging and Shipping Code", MS, "Mục Services & Orchestration",
        "Vì sao tách dịch vụ và khi nào mới cần công cụ điều phối lớn hơn Compose."),
     fr("FastAPI in Containers - Docker", "https://fastapi.tiangolo.com/deployment/docker/", "Các mục Deployment Concepts và Replication - Number of Processes",
        "Chuẩn bị cho bài 5: một tiến trình mỗi container hay nhiều worker.")],
    [("The Missing Semester: Packaging and Shipping Code, Exercises", MS, "Bài 4: docker-compose.yml chạy app Python cùng Redis"),
     ("Docker: Run a multi-container app with Compose", DK + "run-a-multi-container-app-with-compose/" + PATH, "Step 3, mục What happens if you forget the network")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Một compose.yaml có hai dịch vụ web và db; db không có mục ports; web có depends_on: [db]. (a) web nối tới db bằng địa chỉ nào? (b) Từ trình duyệt trên máy có nối thẳng tới db được không? Điều đó tốt hay xấu? (c) Thỉnh thoảng web lỗi 'connection refused' ngay sau khi khởi động dù có depends_on. Vì sao và sửa thế nào? (d) docker compose down khác docker compose down --volumes ra sao?",
       "depends_on dạng ngắn chỉ bảo đảm container đã được khởi động, chưa bảo đảm dịch vụ bên trong đã sẵn sàng.",
       "(a) Tên dịch vụ db và cổng bên trong container. (b) Không, vì cổng không được công bố; tốt, vì giảm bề mặt tấn công. (c) db đã chạy nhưng chưa nhận kết nối; thêm healthcheck cho db và depends_on với condition: service_healthy, đồng thời web nên tự thử lại. (d) Lệnh đầu xoá container và mạng, giữ volume; lệnh sau xoá cả volume, tức mất dữ liệu.",
       "(a) 2 điểm. (b) 2 điểm. (c) nguyên nhân và cách sửa (4 điểm). (d) 2 điểm."),
    ex("van_dung", "code",
       "Viết compose.yaml và script kiểm cho bộ đếm lượt truy cập: dịch vụ web là máy chủ HTTP bằng thư viện chuẩn của Python, mỗi lần gọi tăng một khoá trong Redis (nói chuyện với Redis qua socket, lệnh INCR); dịch vụ redis lưu dữ liệu vào volume và có healthcheck. Kiểm: ba lần gọi trả về 1, 2, 3; sau down rồi up, lần gọi kế trả về 4; sau down --volumes rồi up, trả về 1.",
       "Giao thức Redis nhận lệnh dạng dòng: gửi b'INCR luot\\r\\n', nhận b':1\\r\\n'. Redis lưu ra đĩa khi bật --appendonly yes.",
       "Bước 1: web.py mở socket tới máy tên redis. Bước 2: compose.yaml với healthcheck redis-cli ping và depends_on condition service_healthy. Bước 3: up -d --wait. Bước 4: gọi ba lần, down, up, gọi tiếp. Bước 5: down --volumes và kiểm số về 1.",
       "Compose đúng: mạng, volume, healthcheck (4 điểm). Ba phép kiểm vòng đời (4 điểm). Redis không công bố cổng (2 điểm).",
       r'''
#!/usr/bin/env bash
# Bộ đếm lượt truy cập: web (thư viện chuẩn Python) và redis, dựng bằng Compose.
set -euo pipefail
export COMPOSE_PROJECT_NAME="r6b04-dem-$$"
trap 'docker compose down --volumes --timeout 1 >/dev/null 2>&1 || true' EXIT
cat > web.py <<'PY'
import socket
from http.server import BaseHTTPRequestHandler, HTTPServer

def tang():
    with socket.create_connection(("redis", 6379), timeout=3) as s:   # "redis" là tên dịch vụ
        s.sendall(b"INCR luot\r\n")
        return s.recv(64).decode().strip().lstrip(":")

class Web(BaseHTTPRequestHandler):
    def do_GET(self):
        than = tang().encode() if self.path == "/" else b"ok"
        self.send_response(200); self.end_headers(); self.wfile.write(than)

HTTPServer(("0.0.0.0", 8000), Web).serve_forever()
PY
cat > compose.yaml <<'YAML'
services:
  web:
    image: python:3.12-slim
    command: python /app/web.py
    volumes: ["./web.py:/app/web.py:ro"]
    ports: ["127.0.0.1::8000"]
    depends_on:
      redis: {condition: service_healthy}
    healthcheck:
      test: ["CMD", "python", "-c", "import urllib.request as u; u.urlopen('http://127.0.0.1:8000/suc-khoe')"]
      interval: 1s
      retries: 20
  redis:
    image: redis:7-alpine
    command: redis-server --appendonly yes
    volumes: ["dulieu:/data"]
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 1s
      retries: 20
volumes:
  dulieu:
YAML
len()  { docker compose up -d --wait >/dev/null 2>&1; }
goi()  { curl -fs "http://$(docker compose port web 8000)/"; }

len
[ "$(goi)$(goi)$(goi)" = "123" ];  echo "ba lần gọi: 1, 2, 3"
[ -z "$(docker compose ps redis --format '{{range .Publishers}}{{if .PublishedPort}}{{.PublishedPort}}{{end}}{{end}}')" ]
echo "redis không mở cổng ra máy"
docker compose down --timeout 1 >/dev/null 2>&1; len
[ "$(goi)" = "4" ];                echo "down rồi up: đếm tiếp 4, volume còn"
docker compose down --volumes --timeout 1 >/dev/null 2>&1; len
[ "$(goi)" = "1" ];                echo "down --volumes rồi up: đếm lại từ 1"
echo OK
''', lang="sh"),
    ex("mo_rong", "code",
       "Chia mạng để giảm thiệt hại khi một dịch vụ bị chiếm: ba dịch vụ cong (cổng vào), api, kho (Redis). cong và api ở mạng ngoai; api và kho ở mạng trong, mạng trong đặt internal: true. Script kiểm bằng cách thử mở kết nối TCP từ bên trong từng container: cong tới api được, api tới kho được, cong tới kho không được. Giải thích ích lợi khi cong có lỗ hổng.",
       "Thử kết nối bằng python -c với socket.create_connection và timeout ngắn. Tên không phân giải được cũng tính là không tới được.",
       "Bước 1: compose.yaml hai mạng. Bước 2: hàm toi_duoc(dịch vụ, đích, cổng). Bước 3: ba phép kiểm. Nếu cong bị chiếm, kẻ tấn công chưa chạm được tới kho mà phải đi qua api, nơi có kiểm quyền; đây là cách ly theo nguyên tắc quyền tối thiểu.",
       "Hai mạng khai báo đúng (4 điểm). Ba phép kiểm, gồm một phép kiểm phủ định (4 điểm). Giải thích (2 điểm).",
       r'''
#!/usr/bin/env bash
# Hai mạng: cổng vào không chạm được tới kho dữ liệu.
set -euo pipefail
export COMPOSE_PROJECT_NAME="r6b04-mang-$$"
trap 'docker compose down --volumes --timeout 1 >/dev/null 2>&1 || true' EXIT
cat > compose.yaml <<'YAML'
services:
  cong:
    image: python:3.12-slim
    command: python -m http.server 8000
    networks: [ngoai]
  api:
    image: python:3.12-slim
    command: python -m http.server 8000
    networks: [ngoai, trong]
    depends_on:
      kho: {condition: service_healthy}
    healthcheck:
      test: ["CMD", "python", "-c", "import socket; socket.create_connection(('127.0.0.1', 8000), 1)"]
      interval: 1s
      retries: 20
  kho:
    image: redis:7-alpine
    networks: [trong]
    healthcheck:
      test: ["CMD", "redis-cli", "ping"]
      interval: 1s
      retries: 20
networks:
  ngoai:
  trong:
    internal: true
YAML
docker compose up -d --wait >/dev/null 2>&1

toi_duoc() {  # toi_duoc <từ dịch vụ> <đích> <cổng>
  docker compose exec -T "$1" python -c "import socket; socket.create_connection(('$2', $3), 2)" 2>/dev/null
}
toi_duoc cong api 8000; echo "cong tới api: được"
toi_duoc api kho 6379;  echo "api tới kho: được"
if toi_duoc cong kho 6379; then echo "cong không được chạm tới kho" >&2; exit 1; fi
echo "cong tới kho: bị chặn"
echo OK
''', lang="sh"),
    ],
    ["Trong mạng Compose, web gọi db bằng tên gì?",
     "depends_on dạng ngắn thiếu điều gì?",
     "Lệnh nào xoá cả dữ liệu?"]),

lesson("R6", 5, "Sản phẩm R6: app K4 chạy trong container", 2.5,
    "Đóng gói app FastAPI của K4 thành image nhỏ, chạy bằng người dùng thường, có healthcheck và cấu hình qua biến môi trường; viết hướng dẫn để người khác chạy bằng một lệnh, và chuẩn bị bản mang đi được khi nơi thi mạng yếu.",
    ["Chép requirements trước, chép mã sau để tận dụng cache",
     "CMD dạng mảng để app tắt gọn và nhận tín hiệu",
     "Chạy bằng người dùng thường, không phải root",
     ".dockerignore giữ .env và .git ngoài image",
     "docker save và docker load để mang image đi offline"],
    src("FastAPI in Containers - Docker", "FastAPI docs, miễn phí không cần tài khoản", "https://fastapi.tiangolo.com/deployment/docker/",
        "Các mục Build a Docker Image for FastAPI (Package Requirements, Dockerfile, Docker Cache), Check it, Deployment Concepts, Deploy the Container Image.",
        OPENED + ": trang mở được. Trang ghi rõ nên dùng CMD dạng mảng và không dùng image tiangolo/uvicorn-gunicorn-fastapi nữa vì đã ngừng hỗ trợ." + WSL),
    [fr("Docker: Building best practices", "https://docs.docker.com/build/building/best-practices/", "Các mục Use multi-stage builds, Choose the right base image, Exclude with .dockerignore, USER",
        "Danh sách kiểm trước khi nộp."),
     fr("MIT Missing Semester: Packaging and Shipping Code", MS, "Mục Reproducibility và Publishing",
        "Tiêu chí 'người khác dựng lại được' cho phần README.")],
    [("The Missing Semester: Packaging and Shipping Code, Exercises", MS, "Bài 5: dựng image và đẩy lên ghcr.io (cần tài khoản GitHub)")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Viết kế hoạch đóng gói app K4 của bạn trong nửa trang: (1) app gồm mấy tiến trình, mỗi tiến trình một container hay gộp; (2) dữ liệu nào phải còn sau khi thay container và để ở đâu; (3) danh sách biến môi trường, biến nào là bí mật; (4) nội dung .dockerignore; (5) lệnh duy nhất để giám khảo chạy; (6) cách biết app đã sẵn sàng.",
       "Đối chiếu sáu mục với bài 1 đến bài 4.",
       "Mẫu trả lời: (1) FastAPI và Streamlit là hai dịch vụ trong compose. (2) Tệp SQLite trong named volume gắn ở /du_lieu. (3) DATABASE_URL, GEMINI_API_KEY (bí mật, truyền qua tệp .env không commit, kèm .env.example không có giá trị). (4) .git, .env, .venv, __pycache__, *.db. (5) docker compose up --build. (6) Healthcheck gọi /suc-khoe, README ghi địa chỉ mở và kết quả mong đợi.",
       "Đủ sáu mục, áp vào app thật (7 điểm). Tách đúng biến bí mật (2 điểm). Một lệnh chạy (1 điểm)."),
    ex("van_dung", "code",
       "Viết script tạo một app FastAPI nhỏ có /suc-khoe và /tinh, Dockerfile hai tầng (tầng dựng cài thư viện vào môi trường ảo, tầng chạy chỉ chép môi trường ảo và mã), .dockerignore có .env; rồi dựng, chạy và kiểm: /suc-khoe trả 200; tiến trình không chạy bằng root; .env không nằm trong image; docker stop kết thúc dưới 5 giây (app nhận được tín hiệu); healthcheck báo healthy.",
       "CMD dạng mảng thì uvicorn là tiến trình số 1 và nhận SIGTERM. Dạng chuỗi thì shell nhận thay.",
       "Bước 1: tạo tệp app, requirements có phiên bản, .env giả, .dockerignore. Bước 2: Dockerfile hai tầng, USER thường, HEALTHCHECK. Bước 3: build, run với cổng tự chọn. Bước 4: năm phép kiểm. Áp nguyên khung này cho app K4, thay phần app và requirements.",
       "Dockerfile hai tầng, cố định phiên bản (3 điểm). Không root, không lộ .env (3 điểm). Healthcheck và tắt gọn (2 điểm). Script kiểm tự động (2 điểm).",
       r'''
#!/usr/bin/env bash
# Đóng gói app FastAPI: hai tầng, người dùng thường, healthcheck, không lộ .env.
set -euo pipefail
ANH="r6b05-app-$$"; C="r6b05-chay-$$"
trap 'docker rm -f "$C" >/dev/null 2>&1 || true; docker rmi -f "$ANH" >/dev/null 2>&1 || true' EXIT
mkdir -p app
cat > app/main.py <<'PY'
import os
from fastapi import FastAPI

app = FastAPI(title=os.environ.get("TEN_APP", "App K4"))

@app.get("/suc-khoe")
def suc_khoe():
    return {"trang_thai": "ok", "uid": os.getuid()}

@app.get("/tinh")
def tinh(a: float, b: float):
    return {"tong": a + b}
PY
printf 'fastapi==0.115.6\nuvicorn==0.34.0\n' > requirements.txt
echo 'GEMINI_API_KEY=khoa-gia-de-thu' > .env
printf '.env\n.git\n.venv\n__pycache__\n*.db\n' > .dockerignore
cat > Dockerfile <<'DOCKER'
FROM python:3.12-slim AS dung
WORKDIR /dung
COPY requirements.txt .
RUN python -m venv /venv && /venv/bin/pip install --no-cache-dir -r requirements.txt

FROM python:3.12-slim
RUN useradd --create-home --uid 10001 nguoidung
COPY --from=dung /venv /venv
WORKDIR /srv
COPY . .
USER nguoidung
ENV PATH=/venv/bin:$PATH PYTHONUNBUFFERED=1
EXPOSE 8000
HEALTHCHECK --interval=1s --retries=20 CMD ["python", "-c", "import urllib.request as u; u.urlopen('http://127.0.0.1:8000/suc-khoe')"]
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
DOCKER
docker build -q -t "$ANH" . >/dev/null
docker run -d --name "$C" -e TEN_APP=thu -p 127.0.0.1::8000 "$ANH" >/dev/null
for _ in $(seq 40); do [ "$(docker inspect -f '{{.State.Health.Status}}' "$C")" = healthy ] && break; sleep 0.5; done
[ "$(docker inspect -f '{{.State.Health.Status}}' "$C")" = healthy ];  echo "healthcheck: healthy"
D="http://$(docker port "$C" 8000/tcp | head -n1)"
curl -fs "$D/suc-khoe" | grep -q '"uid":10001';                        echo "chạy bằng uid 10001, không phải root"
curl -fs "$D/tinh?a=2&b=3.5" | grep -q '"tong":5.5';                   echo "API trả đúng"
if docker run --rm "$ANH" test -e /srv/.env; then echo ".env lọt vào image" >&2; exit 1; fi
echo ".env không nằm trong image"
t0=$(date +%s); docker stop "$C" >/dev/null; t=$(( $(date +%s) - t0 ))
[ "$t" -lt 5 ];                                                       echo "docker stop kết thúc nhanh, app nhận được tín hiệu tắt"
echo OK
''', lang="sh"),
    ex("mo_rong", "code",
       "Chuẩn bị bản mang đi khi nơi thi không có mạng: script dựng một image nhỏ, xuất bằng docker save thành tệp nén, ghi mã băm sha256, xoá image, nạp lại bằng docker load rồi chạy với --network none để chắc rằng app không cần mạng. Kiểm: mã băm khớp trước khi nạp; image sau khi nạp có cùng ID; app trả đúng kết quả khi không có mạng.",
       "docker save anh | gzip > anh.tgz; docker load đọc được tệp gzip. Lấy ID bằng docker image inspect -f '{{.Id}}'.",
       "Bước 1: dựng image có một chương trình tính nhỏ. Bước 2: save, gzip, sha256sum. Bước 3: rmi, kiểm image không còn. Bước 4: sha256sum -c, load, so ID. Bước 5: chạy với --network none. App cần tải mô hình lúc chạy sẽ hỏng ở bước 5, nên phải tải mô hình vào image hoặc volume trước.",
       "Xuất, kiểm băm và nạp đúng (5 điểm). Chạy không mạng (3 điểm). Nêu việc phải tải trước (2 điểm).",
       r'''
#!/usr/bin/env bash
# Mang image đi offline: save, kiểm mã băm, load, chạy không có mạng.
set -euo pipefail
ANH="r6b05-offline:$$"
trap 'docker rmi -f "$ANH" >/dev/null 2>&1 || true' EXIT
echo 'print("ket qua", sum(range(101)))' > tinh.py
printf 'FROM python:3.12-slim\nCOPY tinh.py /tinh.py\nCMD ["python", "/tinh.py"]\n' > Dockerfile
docker build -q -t "$ANH" . >/dev/null
id_cu=$(docker image inspect -f '{{.Id}}' "$ANH")

docker save "$ANH" | gzip -1 > anh.tgz
sha256sum anh.tgz > anh.tgz.sha256
docker rmi -f "$ANH" >/dev/null
if docker image inspect "$ANH" >/dev/null 2>&1; then echo "image vẫn còn" >&2; exit 1; fi
echo "đã xuất ra anh.tgz và xoá image khỏi máy"

sha256sum -c --quiet anh.tgz.sha256
docker load -q -i anh.tgz >/dev/null
[ "$(docker image inspect -f '{{.Id}}' "$ANH")" = "$id_cu" ]
echo "mã băm khớp, nạp lại đúng image cũ"

[ "$(docker run --rm --network none "$ANH")" = "ket qua 5050" ]
echo "chạy đúng khi không có mạng"
echo OK
''', lang="sh"),
    ],
    ["Người khác chạy app của bạn bằng đúng một lệnh nào?",
     "Vì sao CMD dạng mảng giúp app tắt gọn?",
     "Khoá API nằm ở đâu, và làm sao biết nó không có trong image?"]),
]
