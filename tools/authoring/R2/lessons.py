from common import lesson, ex, fr, src

OPENED = "Mở ngày 31/12/2026"
C = "https://ocw.mit.edu/courses/15-390-new-enterprises-spring-2013/"
P = "MIT OpenCourseWare, 15.390 New Enterprises (Spring 2013), Bill Aulet, MIT Sloan, CC BY-NC-SA 4.0"
NOTE_YT = OPENED + ": trang video mở được, có transcript PDF; mã YouTube đọc từ trang nguồn (oEmbed kiểm được cho Lecture 1; các mã khác đọc trực tiếp từ trang)."
NOTE_AR = OPENED + ": trang video mở được; video này lưu trên archive.org (không có mã YouTube) nên không nhúng được, xem trực tiếp trên trang OCW."


def lec(n, title, yid, part, note=NOTE_YT):
    return src(f"15.390 Lecture {n}: {title}", P, C + f"resources/lecture-{n}/", part, note, youtube_id=yid)


LESSONS = [
lesson("R2", 1, "15.390 Lecture 1–2: What is Entrepreneurship; What is Innovation", 3,
    "Phân biệt hai kiểu khởi nghiệp (SME và IDE) và phân biệt phát minh với đổi mới theo Bill Aulet; định vị ý tưởng dự thi của bạn trên hai trục đó để chọn cách viết hồ sơ phù hợp với cuộc thi.",
    ["SME tăng tuyến tính, IDE cần vốn và tăng theo cấp số",
     "Đổi mới = phát minh × thương mại hoá",
     "Ý tưởng hackathon thường là IDE giai đoạn rất sớm",
     "Hồ sơ dự thi phải nói rõ ai trả tiền và vì sao",
     "Chọn kiểu khởi nghiệp trước khi chọn mô hình kinh doanh"],
    lec(1, "What is Entrepreneurship", "Xcsp0486olY", "Toàn bộ video và transcript; xem tiếp Lecture 2 ở phần đọc mở rộng."),
    [fr("15.390 Lecture 2: What is Innovation", C + "resources/lecture-2/", "Toàn bộ video (mã YouTube oD7X3KvJAVk đọc từ trang)",
        "Nguồn chính thứ hai của bài: phát minh khác đổi mới ở thương mại hoá."),
     fr("15.390 Syllabus", C + "pages/syllabus/", "Course Description and Overview",
        "Khung 24 bước mà toàn bộ nhánh bám theo.")],
    [("15.390 Assignments 1A và 1B", C + "pages/assignments/", "Nộp ba ý tưởng và một elevator pitch theo mẫu của khoá")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Theo Lecture 1, SME và IDE khác nhau ở bốn điểm nào (thị trường, vốn, tăng trưởng, rủi ro)? (b) Theo Lecture 2, cho ví dụ một phát minh không thành đổi mới và một đổi mới không cần phát minh mới. (c) Xếp ba ý tưởng dự thi của bạn (từ các module K4 đến K7) vào SME hay IDE và nêu hệ quả cho hồ sơ: cần chứng minh gì?",
       "IDE nhắm thị trường toàn cầu, lỗ trước lãi sau; SME phục vụ địa phương, có lãi sớm.",
       "(a) SME: thị trường địa phương, ít vốn ngoài, tăng tuyến tính theo nhân lực, rủi ro thấp; IDE: thị trường rộng, cần vốn đầu tư, tăng theo cấp số sau giai đoạn lỗ, rủi ro cao. (b) Phát minh không đổi mới: công nghệ trong phòng thí nghiệm không ai mua; đổi mới không phát minh: mô hình thuê bao áp dụng cho dịch vụ cũ. (c) Ba dòng, mỗi dòng ghi kiểu và điều cần chứng minh: IDE cần quy mô thị trường và lợi thế; SME cần khách trả tiền sớm.",
       "(a) bốn điểm (4 điểm). (b) hai ví dụ (2 điểm). (c) ba ý tưởng với hệ quả (4 điểm)."),
    ex("van_dung", "code",
       "Mô phỏng hai đường tăng trưởng theo Lecture 1: SME có doanh thu tăng tuyến tính và dương từ năm 1; IDE lỗ 3 năm đầu rồi tăng 60%/năm. Viết hàm dòng tiền tích luỹ 10 năm cho mỗi kiểu, tìm năm hoà vốn tích luỹ, vốn tối thiểu cần huy động (đáy của tích luỹ) và tổng tích luỹ năm 10; vẽ hai đường; kiểm: IDE có đáy âm sâu hơn, hoà vốn muộn hơn nhưng tổng năm 10 lớn hơn.",
       "Tích luỹ = cumsum của dòng tiền năm. Năm hoà vốn là năm đầu tích luỹ ≥ 0.",
       "Bước 1: hai hàm dòng tiền. Bước 2: ba chỉ số. Bước 3: vẽ và assert.",
       "Hai mô hình đúng mô tả (3 điểm). Ba chỉ số (4 điểm). Vẽ và kiểm (3 điểm).",
       r'''import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NAM = np.arange(1, 11)


def sme():
    return 0.2 + 0.15 * (NAM - 1)          # tỷ đồng mỗi năm, dương và tuyến tính


def ide():
    dt = np.where(NAM <= 3, -1.0, 0.5 * 1.6 ** (NAM - 4)); return dt


def chi_so(dong_tien):
    tl = np.cumsum(dong_tien); hoa_von = int(NAM[np.argmax(tl >= 0)]) if (tl >= 0).any() else None
    return {"hoa_von_nam": hoa_von, "von_can": float(-min(tl.min(), 0)), "tich_luy_10": float(tl[-1])}, tl


if __name__ == "__main__":
    cs_s, tl_s = chi_so(sme()); cs_i, tl_i = chi_so(ide())
    fig, ax = plt.subplots(); ax.plot(NAM, tl_s, marker="o", label="SME"); ax.plot(NAM, tl_i, marker="s", label="IDE"); ax.axhline(0, color="gray", lw=0.8)
    ax.set_xlabel("Năm"); ax.set_ylabel("Dòng tiền tích luỹ (tỷ đồng, minh hoạ)"); ax.set_title("IDE lỗ sâu rồi vượt xa SME"); ax.legend(); fig.savefig("sme_ide.png", dpi=100)
    print("SME", cs_s); print("IDE", cs_i)
    assert cs_i["von_can"] > cs_s["von_can"] and cs_i["hoa_von_nam"] > cs_s["hoa_von_nam"] and cs_i["tich_luy_10"] > cs_s["tich_luy_10"]
    print("OK")
'''),
    ex("mo_rong", "ly_thuyet",
       "Viết elevator pitch 60 giây (dưới 150 từ) cho ý tưởng dự thi theo mẫu Assignment 1B: khách hàng, vấn đề, giải pháp, vì sao bạn, vì sao bây giờ, điều cần từ người nghe. Viết hai phiên bản: một cho ban giám khảo kỹ thuật, một cho nhà đầu tư; chỉ ra ba từ thay đổi giữa hai bản và lý do.",
       "Giám khảo kỹ thuật muốn nghe tính khả thi và dữ liệu; nhà đầu tư muốn nghe thị trường và lợi thế.",
       "Hai đoạn dưới 150 từ; bảng ba từ thay đổi với lý do.",
       "Đủ sáu thành phần (4 điểm). Dưới 150 từ, nói được trong 60 giây (2 điểm). Khác biệt hai bản có lý do (4 điểm)."),
    ],
    ["SME và IDE khác nhau ở gì?",
     "Đổi mới khác phát minh thế nào?",
     "Ý tưởng dự thi của bạn thuộc kiểu nào và hồ sơ cần chứng minh gì?"]),

lesson("R2", 2, "15.390 Lecture 3–5: Varieties of Innovation; Three Ways to Start a Company; Six Myths of Entrepreneurship", 3,
    "Nhận diện các loại đổi mới (công nghệ, quy trình, mô hình kinh doanh, định vị), ba điểm xuất phát (đam mê, ý tưởng, công nghệ) và sáu lầm tưởng về khởi nghiệp; dùng chúng để viết phần 'đổi mới ở đâu' trong hồ sơ cho đúng.",
    ["Đổi mới không chỉ là công nghệ",
     "Xuất phát từ đam mê, ý tưởng hay công nghệ đều cần qua khách hàng",
     "Khởi nghiệp là kỷ luật và quy trình, không phải tính cách",
     "Hồ sơ ghi rõ loại đổi mới và bằng chứng",
     "Tránh lầm tưởng khi trình bày đội và kế hoạch"],
    lec(3, "Varieties of Innovation", "1mw_Uo5ba58", "Toàn bộ video; xem tiếp Lecture 4 và 5 ở phần đọc mở rộng."),
    [fr("15.390 Lecture 4: Three Ways to Start a Company", C + "resources/lecture-4/", "Toàn bộ video (mã YouTube NExvTgq5IM4)",
        "Nguồn chính thứ hai của bài."),
     fr("15.390 Lecture 5: Six Myths of Entrepreneurship", C + "resources/lecture-5/", "Toàn bộ video (mã YouTube _zWgGX71Iws)",
        "Nguồn chính thứ ba của bài.")],
    [("15.390 Lecture Notes session 2 và 3", C + "pages/lecture-notes/", "Generating ideas; Filtering ideas with a sanity check")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Theo Lecture 3, liệt kê các loại đổi mới và cho mỗi loại một ví dụ công ty bằng lời của bạn; ý tưởng dự thi của bạn đổi mới ở loại nào? (b) Theo Lecture 4, bạn xuất phát từ đam mê, ý tưởng hay công nghệ; bước kế tiếp bắt buộc là gì? (c) Chọn ba trong sáu lầm tưởng của Lecture 5 mà bạn từng tin, và nêu điều video nói ngược lại.",
       "Lầm tưởng hay gặp ở sinh viên: cần ý tưởng độc nhất, cần tính cách lôi cuốn, cần bỏ học.",
       "(a) Bảng loại đổi mới với ví dụ riêng; ý tưởng dự thi thường là đổi mới quy trình hoặc mô hình dựa trên công nghệ sẵn có. (b) Xuất phát điểm bất kỳ nhưng phải chuyển sang xác định khách hàng. (c) Ba lầm tưởng với phản bác từ video.",
       "(a) đủ loại và định vị (4 điểm). (b) đúng bước kế tiếp (2 điểm). (c) ba lầm tưởng (4 điểm)."),
    ex("van_dung", "code",
       "Viết công cụ 'sanity check' lọc ý tưởng theo Lecture Notes session 3: nhập danh sách ý tưởng với điểm 1 đến 5 cho 6 tiêu chí (đam mê của đội, kỹ năng đội, quy mô thị trường, mức đau của khách, khả năng tiếp cận khách, tính khả thi trong 48 giờ hackathon) và trọng số; tính điểm có trọng số, loại ý tưởng có tiêu chí nào bằng 1 (điểm chết), xếp hạng, và in bảng Markdown. Kiểm với 5 ý tưởng trong đó một ý tưởng điểm trung bình cao nhưng có điểm chết.",
       "Điểm chết: một tiêu chí = 1 thì loại dù tổng cao. Trọng số chuẩn hoá về tổng 1.",
       "Bước 1: dữ liệu. Bước 2: hàm chấm. Bước 3: bảng và assert.",
       "Điểm có trọng số (3 điểm). Luật điểm chết (3 điểm). Bảng xếp hạng và kiểm (4 điểm).",
       r'''TIEU_CHI = ["đam mê", "kỹ năng", "thị trường", "mức đau", "tiếp cận", "khả thi 48h"]
TRONG_SO = [1, 2, 2, 2, 1, 2]
Y_TUONG = {"trợ lý quy chế": [4, 5, 3, 4, 5, 5], "app chấm bài AI": [5, 4, 5, 5, 2, 3], "nền tảng y tế AI": [5, 3, 5, 5, 1, 2], "bot lịch học": [3, 5, 2, 2, 5, 5], "phân loại rác CV": [4, 4, 3, 3, 3, 4]}


def cham(y_tuong, trong_so=TRONG_SO):
    w = [t / sum(trong_so) for t in trong_so]; ket_qua = []
    for ten, diem in y_tuong.items():
        tong = sum(d * wi for d, wi in zip(diem, w)); chet = [TIEU_CHI[i] for i, d in enumerate(diem) if d == 1]
        ket_qua.append({"ten": ten, "diem": round(tong, 2), "loai": bool(chet), "ly_do": ", ".join(chet)})
    return sorted(ket_qua, key=lambda r: (r["loai"], -r["diem"]))


if __name__ == "__main__":
    kq = cham(Y_TUONG)
    print("| hạng | ý tưởng | điểm | loại | lý do |\n|---|---|---|---|---|")
    for i, r in enumerate(kq, 1):
        print(f"| {i} | {r['ten']} | {r['diem']} | {'x' if r['loai'] else ''} | {r['ly_do']} |")
    y_te = next(r for r in kq if r["ten"] == "nền tảng y tế AI"); assert y_te["loai"] and y_te["diem"] >= 3.3
    assert kq[0]["ten"] == "trợ lý quy chế" and not kq[0]["loai"]
    print("OK")
'''),
    ex("mo_rong", "ly_thuyet",
       "Viết mục 'Đổi mới và đội ngũ' một trang cho hồ sơ: loại đổi mới và bằng chứng (số đo từ sản phẩm K4 đến K7); điểm xuất phát của đội và việc đã làm với khách hàng; ba lầm tưởng mà giám khảo có thể gán cho đội sinh viên và cách hồ sơ chủ động trả lời (bằng dữ liệu, không bằng lời hứa).",
       "Chủ động trả lời lầm tưởng 'sinh viên không có kỷ luật' bằng nhật ký commit và bộ kiểm thử.",
       "Ba phần; mỗi lầm tưởng kèm một bằng chứng cụ thể (link repo, số ca kiểm thử, số người dùng thử).",
       "Loại đổi mới có bằng chứng (4 điểm). Điểm xuất phát và việc với khách (3 điểm). Trả lời ba lầm tưởng bằng dữ liệu (3 điểm)."),
    ],
    ["Các loại đổi mới là gì?",
     "Ba điểm xuất phát khởi nghiệp là gì?",
     "Lầm tưởng nào hay xuất hiện trong hồ sơ sinh viên?"]),

lesson("R2", 3, "15.390 Lecture 6–7: How to Do Market Segmentation; What is a Beachhead Market", 4,
    "Thực hiện phân khúc thị trường có kỷ luật: liệt kê người dùng cuối tiềm năng, phỏng vấn sơ bộ, lập ma trận phân khúc theo các tiêu chí, rồi chọn một thị trường đầu cầu (beachhead) đủ nhỏ để thắng và đủ lớn để có ý nghĩa.",
    ["Bắt đầu từ người dùng cuối, không từ sản phẩm",
     "Ma trận phân khúc: khách, vấn đề, lợi ích, cạnh tranh, quy mô",
     "Beachhead: nhỏ, đồng nhất, tiếp cận được, lan sang phân khúc kế",
     "Phỏng vấn khách thật trước khi chốt phân khúc",
     "Hồ sơ dự thi cần một beachhead rõ, không phải 'mọi người'"],
    lec(6, "How to Do Market Segmentation", "JyYoXu0cJwA", "Toàn bộ video; xem tiếp Lecture 7 ở phần đọc mở rộng."),
    [fr("15.390 Lecture 7: What is a Beachhead Market", C + "resources/lecture-7/", "Toàn bộ video (mã YouTube 2KpOZ9N2QOQ)",
        "Nguồn chính thứ hai của bài."),
     fr("15.390 Lecture Notes session 6 và 7", C + "pages/lecture-notes/", "Identifying target customers; Narrowing market segments and doing primary customer research",
        "Slide của buổi học về phân khúc và nghiên cứu khách hàng sơ cấp.")],
    [("15.390 Assignment 3 và 4", C + "pages/assignments/", "Description of Target Customer & Value Proposition; Market Definition Section")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Theo Lecture 6, vì sao phải liệt kê rộng nhiều phân khúc trước khi thu hẹp, và các cột của ma trận phân khúc gồm gì? (b) Theo Lecture 7, ba điều kiện của một beachhead tốt là gì và vì sao 'thị trường lớn' không phải tiêu chí đầu? (c) Với ý tưởng dự thi của bạn, liệt kê 8 phân khúc người dùng cuối khác nhau (không trùng vai trò).",
       "Phân khúc theo người dùng cuối và tình huống dùng, không theo đặc điểm nhân khẩu chung chung.",
       "(a) Để không bỏ sót phân khúc tốt và để so sánh có kỷ luật; cột: người dùng cuối, nhiệm vụ, lợi ích, khách tham chiếu, quy mô, cạnh tranh, kênh, điều kiện bổ sung. (b) Khách trong phân khúc mua sản phẩm giống nhau, có chu kỳ bán giống nhau, truyền miệng cho nhau; thị trường lớn đến sau vì phải thắng được trước. (c) Tám dòng phân khúc.",
       "(a) lý do và cột (4 điểm). (b) ba điều kiện và lý do (3 điểm). (c) tám phân khúc khác vai trò (3 điểm)."),
    ex("van_dung", "code",
       "Dựng ma trận phân khúc có trọng số và chọn beachhead: nhập 6 phân khúc với 7 tiêu chí (khách có tiền, tiếp cận được, lý do mua mạnh, giao được sản phẩm trọn vẹn, cạnh tranh yếu, lan sang phân khúc khác, hợp giá trị đội) chấm 1 đến 5; tính điểm, ước lượng TAM của beachhead bằng phương pháp từ dưới lên (số khách × doanh thu mỗi khách mỗi năm); đánh dấu phân khúc TAM dưới ngưỡng tối thiểu hoặc trên ngưỡng 'quá lớn để thắng'; in bảng và beachhead đề xuất. Kiểm với dữ liệu giả lập có một phân khúc điểm cao nhưng TAM quá lớn.",
       "TAM từ dưới lên: số người dùng cuối × tỉ lệ có thể chuyển đổi × giá trị hằng năm. Beachhead nên có TAM trong một khoảng vừa phải.",
       "Bước 1: dữ liệu. Bước 2: điểm và TAM. Bước 3: lọc theo khoảng TAM. Bước 4: bảng và assert.",
       "Ma trận có trọng số (3 điểm). TAM từ dưới lên (3 điểm). Chọn beachhead với luật khoảng TAM (4 điểm).",
       r'''TIEU_CHI = ["có tiền", "tiếp cận", "lý do mua", "giao trọn", "cạnh tranh yếu", "lan toả", "hợp đội"]
PHAN_KHUC = {   # điểm 7 tiêu chí, số khách tiềm năng, tỉ lệ chuyển đổi, giá trị/khách/năm (triệu đồng)
    "CLB sinh viên tổ chức hackathon": ([4, 5, 4, 5, 4, 4, 5], 300, 0.3, 5),
    "Trường đại học (phòng CTSV)": ([5, 3, 3, 4, 3, 5, 4], 240, 0.1, 60),
    "Doanh nghiệp tổ chức sự kiện": ([5, 2, 4, 3, 2, 3, 2], 5000, 0.05, 200),
    "Giáo viên THPT": ([2, 4, 2, 4, 4, 3, 4], 20000, 0.02, 1),
    "Trung tâm tiếng Anh": ([4, 3, 3, 3, 3, 2, 3], 3000, 0.05, 30),
    "Ban tổ chức cuộc thi toàn quốc": ([5, 2, 5, 3, 3, 4, 4], 30, 0.2, 150),
}
TAM_MIN, TAM_MAX = 200, 20000   # triệu đồng/năm: đủ lớn để đáng làm, đủ nhỏ để thắng được


def phan_tich(pk):
    kq = []
    for ten, (diem, so_khach, ti_le, gia_tri) in pk.items():
        tam = so_khach * ti_le * gia_tri; ghi_chu = "TAM quá nhỏ" if tam < TAM_MIN else "quá lớn để thắng sớm" if tam > TAM_MAX else ""
        kq.append({"ten": ten, "diem": sum(diem) / len(diem), "tam": tam, "ghi_chu": ghi_chu})
    hop_le = [r for r in kq if not r["ghi_chu"]]; beachhead = max(hop_le, key=lambda r: r["diem"]) if hop_le else None
    return sorted(kq, key=lambda r: -r["diem"]), beachhead


if __name__ == "__main__":
    bang, bh = phan_tich(PHAN_KHUC)
    print("| phân khúc | điểm TB | TAM (triệu/năm) | ghi chú |\n|---|---|---|---|")
    for r in bang:
        print(f"| {r['ten']} | {r['diem']:.2f} | {r['tam']:,.0f} | {r['ghi_chu']} |")
    print("beachhead đề xuất:", bh["ten"])
    dn = next(r for r in bang if r["ten"].startswith("Doanh nghiệp")); assert dn["ghi_chu"] == "quá lớn để thắng sớm"
    assert bh["ten"] == "CLB sinh viên tổ chức hackathon" and next(r for r in bang if r["ten"].startswith("Giáo viên"))["tam"] == 400
    print("OK")
'''),
    ex("mo_rong", "ly_thuyet",
       "Thực hiện 5 cuộc phỏng vấn sơ cấp (trực tiếp hoặc gọi điện) với người thuộc 2 phân khúc đứng đầu ma trận của bạn, theo kịch bản 8 câu hỏi mở (không hỏi 'bạn có mua không'); ghi lại nguyên văn 3 câu đáng chú ý mỗi người; cập nhật ma trận sau phỏng vấn và ghi điều gì thay đổi; chốt beachhead và viết đoạn 'Thị trường đầu cầu' 150 từ cho hồ sơ.",
       "Hỏi về việc họ đang làm, cách họ giải quyết hiện nay, chi phí và nỗi khó chịu; không giới thiệu sản phẩm trước.",
       "Kịch bản 8 câu; bảng 5 người × 3 trích dẫn; ma trận trước và sau; đoạn 150 từ có số từ phỏng vấn.",
       "Phỏng vấn đúng phương pháp (4 điểm). Ma trận cập nhật có thay đổi được giải thích (3 điểm). Đoạn beachhead (3 điểm)."),
    ],
    ["Ma trận phân khúc có những cột nào?",
     "Ba điều kiện của beachhead là gì?",
     "Vì sao phải phỏng vấn trước khi chốt phân khúc?"]),

lesson("R2", 4, "15.390 Lecture 8–10: Our Passion for Entrepreneurship at MIT; Market Segmentation with SensAble Technologies", 3.5,
    "Học qua ca thực tế SensAble: một công nghệ (3D haptics) được phân khúc như thế nào, các phân khúc bị loại vì sao, và bài học về bám khách hàng; rút ra mẫu phân khúc cho công nghệ AI của đội.",
    ["Công nghệ hay vẫn phải tìm đúng khách",
     "Phân khúc ban đầu nhiều, loại dần bằng dữ liệu",
     "Khách tham chiếu và chu kỳ bán quyết định chọn phân khúc",
     "Động lực khởi nghiệp gắn với bài toán xã hội",
     "Ghi lại quyết định và lý do để hồ sơ có câu chuyện"],
    src("15.390 Lecture 9: Market Segmentation with SensAble Technologies: Part I", P, C + "resources/lecture-9/",
        "Toàn bộ video Part I; xem tiếp Part II và Lecture 8 ở phần đọc mở rộng.", NOTE_AR),
    [fr("15.390 Lecture 10: Market Segmentation with SensAble Technologies: Part II", C + "resources/lecture-10/", "Toàn bộ video (lưu trên archive.org)",
        "Nguồn chính thứ hai của bài."),
     fr("15.390 Lecture 8: Our Passion for Entrepreneurship at MIT", C + "resources/lecture-8/", "Toàn bộ video (lưu trên archive.org)",
        "Lý do khởi nghiệp gắn với các bài toán lớn; dùng cho phần động lực của hồ sơ.")],
    [("15.390 Lecture Notes session 8 và 9", C + "pages/lecture-notes/", "What your business can offer customers; What makes your offering distinctive")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Sau khi xem hai phần SensAble: (a) công nghệ gốc là gì và đội đã liệt kê những phân khúc nào; (b) tiêu chí nào khiến họ loại phần lớn phân khúc; (c) phân khúc được chọn có đặc điểm gì về khách tham chiếu và chu kỳ bán; (d) viết lại quy trình đó thành 6 bước áp dụng cho công nghệ của đội bạn (ví dụ mô hình phân loại ảnh K6 hoặc agent K7).",
       "Chú ý các phân khúc hấp dẫn về quy mô nhưng bị loại vì chu kỳ bán dài hoặc cần tính năng đội chưa có.",
       "(a) đến (c) tóm tắt bằng lời của bạn từ video. (d) sáu bước: liệt kê người dùng cuối, phỏng vấn, ma trận, loại theo tiêu chí, chọn beachhead, kiểm bằng khách tham chiếu.",
       "(a) đến (c) đúng nội dung video (6 điểm). (d) sáu bước áp dụng được (4 điểm)."),
    ex("van_dung", "code",
       "Mô phỏng quyết định của SensAble dưới dạng bài toán tối ưu nhỏ: 8 phân khúc với quy mô, chu kỳ bán (tháng), chi phí phát triển tính năng còn thiếu (tháng công), xác suất có khách tham chiếu; đội có 12 tháng tiền mặt và 2 kỹ sư; tính cho mỗi phân khúc thời gian tới doanh thu đầu = phát triển/2 + chu kỳ bán; loại phân khúc vượt 12 tháng; trong số còn lại chọn theo giá trị kỳ vọng = quy mô × xác suất tham chiếu; vẽ biểu đồ bong bóng; kiểm phân khúc lớn nhất bị loại vì thời gian.",
       "Thời gian tới doanh thu phải nhỏ hơn số tháng tiền mặt còn lại; đó là ràng buộc cứng.",
       "Bước 1: dữ liệu. Bước 2: ràng buộc và điểm. Bước 3: vẽ. Bước 4: assert.",
       "Ràng buộc thời gian (3 điểm). Giá trị kỳ vọng (3 điểm). Biểu đồ và kiểm (4 điểm).",
       r'''import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

PK = {  # quy mô (tỷ), chu kỳ bán (tháng), tháng công phát triển, xác suất khách tham chiếu
    "ô tô": (500, 18, 12, 0.5), "y tế": (300, 14, 10, 0.6), "thiết kế đồ chơi": (40, 3, 2, 0.8), "giáo dục": (60, 9, 4, 0.5),
    "giải trí": (120, 6, 8, 0.4), "quân sự": (400, 24, 6, 0.3), "kiến trúc": (90, 5, 3, 0.6), "nha khoa": (50, 4, 3, 0.7)}
TIEN_MAT_THANG, KY_SU = 12, 2


def danh_gia(pk):
    kq = []
    for ten, (quy_mo, chu_ky, phat_trien, p_ref) in pk.items():
        t = phat_trien / KY_SU + chu_ky; kq.append({"ten": ten, "thang": t, "kha_thi": t <= TIEN_MAT_THANG, "gia_tri": quy_mo * p_ref, "quy_mo": quy_mo})
    chon = max((r for r in kq if r["kha_thi"]), key=lambda r: r["gia_tri"]); return kq, chon


if __name__ == "__main__":
    kq, chon = danh_gia(PK)
    fig, ax = plt.subplots(figsize=(7, 4.5))
    for r in kq:
        ax.scatter(r["thang"], r["gia_tri"], s=r["quy_mo"], color="#1f5fbf" if r["kha_thi"] else "#bbbbbb"); ax.annotate(r["ten"], (r["thang"], r["gia_tri"]), fontsize=9)
    ax.axvline(TIEN_MAT_THANG, color="#c0392b", ls="--"); ax.set_xlabel("Tháng tới doanh thu đầu"); ax.set_ylabel("Giá trị kỳ vọng (tỷ)"); ax.set_title(f"Chọn {chon['ten']}: khả thi trong 12 tháng và giá trị kỳ vọng cao nhất")
    fig.tight_layout(); fig.savefig("sensable_mo_phong.png", dpi=100)
    lon_nhat = max(kq, key=lambda r: r["quy_mo"]); assert not lon_nhat["kha_thi"] and chon["ten"] == "kiến trúc"
    print("chọn:", chon["ten"], "| bị loại vì thời gian:", [r["ten"] for r in kq if not r["kha_thi"]]); print("OK")
'''),
    ex("mo_rong", "ly_thuyet",
       "Viết 'câu chuyện phân khúc' 300 từ cho hồ sơ của đội theo cấu trúc video SensAble: công nghệ ban đầu, các phân khúc đã cân nhắc (ít nhất 6), dữ liệu khiến loại từng phân khúc, phân khúc chọn và khách tham chiếu đầu tiên (tên hoặc vai trò thật nếu có), điều đội sẽ làm trong 3 tháng tới. Kết bằng một đoạn 'động lực' 80 từ lấy cảm hứng từ Lecture 8 nhưng bằng trải nghiệm của chính bạn.",
       "Câu chuyện có dữ liệu loại bỏ thuyết phục hơn danh sách lợi ích.",
       "Năm phần với số liệu; đoạn động lực không sáo rỗng, gắn với một việc cụ thể bạn đã làm.",
       "Sáu phân khúc với dữ liệu loại (4 điểm). Khách tham chiếu và kế hoạch 3 tháng (3 điểm). Đoạn động lực (3 điểm)."),
    ],
    ["SensAble loại phân khúc theo tiêu chí nào?",
     "Khách tham chiếu quan trọng vì sao?",
     "Ràng buộc nào quyết định phân khúc khả thi với đội nhỏ?"]),

lesson("R2", 5, "15.390 Lecture 11–12: From Passion to Idea or Technology; What Makes a Business", 3.5,
    "Chuyển đam mê thành ý tưởng hoặc công nghệ bằng bộ câu hỏi của Aulet, và nắm điều kiện cần và đủ của một doanh nghiệp: khách hàng trả tiền; từ đó viết đề xuất giá trị định lượng và mô hình kinh doanh.",
    ["Từ đam mê sang ý tưởng: hỏi ai, việc gì, vì sao chưa ai làm",
     "Điều kiện cần và đủ của doanh nghiệp: khách trả tiền",
     "Đề xuất giá trị định lượng: lợi ích đo được so với hiện trạng",
     "Mô hình kinh doanh: ai trả, trả cho gì, bao nhiêu, khi nào",
     "Hồ sơ phải có con số về giá trị và cách thu tiền"],
    lec(11, "From Passion to Idea or Technology", "NS0pxSF0Kmo", "Toàn bộ video; xem tiếp Lecture 12 ở phần đọc mở rộng."),
    [fr("15.390 Lecture 12: What Makes a Business", C + "resources/lecture-12/", "Toàn bộ video (mã YouTube cKJ0Bx3N2tQ)",
        "Nguồn chính thứ hai của bài."),
     fr("15.390 Lecture Notes session 13 và 14", C + "pages/lecture-notes/", "How you earn revenue and capture value; Business plans and business model design",
        "Slide về mô hình kinh doanh và cách thu tiền.")],
    [("15.390 Assignment 3 và 7", C + "pages/assignments/", "Value Proposition; Go To Market Section (Sales, Marketing, Pricing)")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Theo Lecture 11, bộ câu hỏi để đi từ đam mê sang ý tưởng gồm gì; trả lời cho đam mê của bạn. (b) Theo Lecture 12, điều kiện cần và đủ của một doanh nghiệp là gì và vì sao 'nhiều người dùng' chưa đủ? (c) Viết đề xuất giá trị định lượng cho beachhead của bạn theo dạng: khách hiện mất X (thời gian hoặc tiền) để làm việc Y; với sản phẩm, còn Z; nguồn của X và Z.",
       "X và Z phải đến từ phỏng vấn hoặc đo thử, không ước đoán.",
       "(a) Bộ câu hỏi và câu trả lời cá nhân. (b) Có khách hàng sẵn sàng trả tiền; người dùng miễn phí không tạo doanh nghiệp nếu không có ai trả. (c) Một câu định lượng với nguồn.",
       "(a) đủ và cá nhân hoá (3 điểm). (b) đúng và giải thích (3 điểm). (c) định lượng có nguồn (4 điểm)."),
    ex("van_dung", "code",
       "Viết bộ tính kinh tế đơn vị cho ba mô hình thu tiền (thuê bao tháng, trả theo lượt dùng, bán giấy phép năm) với cùng beachhead: nhập giá, chi phí biến đổi mỗi khách (gồm chi phí gọi API LLM ước lượng từ K7), tỉ lệ rời bỏ tháng, chi phí có được khách (CAC); tính LTV, LTV/CAC, tháng hoàn vốn CAC, doanh thu năm 1 với 100 khách đầu; in bảng so sánh và đề xuất; kiểm: mô hình có LTV/CAC dưới 3 bị đánh dấu; thuê bao với churn 5% cho LTV = biên × 20.",
       "LTV = biên gộp hằng tháng / tỉ lệ rời bỏ. Hoàn vốn CAC = CAC / biên gộp tháng.",
       "Bước 1: tham số ba mô hình. Bước 2: công thức. Bước 3: bảng và đề xuất. Bước 4: assert.",
       "Công thức đúng (4 điểm). Ba mô hình so sánh được (3 điểm). Kiểm và đề xuất (3 điểm).",
       r'''MO_HINH = {  # giá/tháng tương đương, chi phí biến đổi/khách/tháng, churn tháng, CAC (nghìn đồng)
    "thuê bao tháng": {"gia": 99, "bien_doi": 19, "churn": 0.05, "cac": 600},
    "trả theo lượt": {"gia": 60, "bien_doi": 25, "churn": 0.12, "cac": 150},
    "giấy phép năm": {"gia": 150, "bien_doi": 19, "churn": 0.02, "cac": 2500},
}


def kinh_te(m):
    bien = m["gia"] - m["bien_doi"]; ltv = bien / m["churn"]; ty_le = ltv / m["cac"]; hoan_von = m["cac"] / bien
    doanh_thu_nam1 = sum(100 * (1 - m["churn"]) ** t * m["gia"] for t in range(12))
    return {"bien": bien, "ltv": ltv, "ltv_cac": ty_le, "hoan_von_thang": hoan_von, "doanh_thu_nam1": doanh_thu_nam1, "canh_bao": ty_le < 3}


if __name__ == "__main__":
    kq = {ten: kinh_te(m) for ten, m in MO_HINH.items()}
    print("| mô hình | biên/tháng | LTV | LTV/CAC | hoàn vốn (tháng) | doanh thu năm 1 (100 khách) | cảnh báo |\n|---|---|---|---|---|---|---|")
    for ten, r in kq.items():
        print(f"| {ten} | {r['bien']} | {r['ltv']:.0f} | {r['ltv_cac']:.1f} | {r['hoan_von_thang']:.1f} | {r['doanh_thu_nam1']:,.0f} | {'x' if r['canh_bao'] else ''} |")
    tot = max(kq, key=lambda k: kq[k]["ltv_cac"]); print("đề xuất:", tot)
    assert abs(kq["thuê bao tháng"]["ltv"] - 80 * 20) < 1e-9 and kq["trả theo lượt"]["canh_bao"] and kq["giấy phép năm"]["canh_bao"]
    print("OK")
'''),
    ex("mo_rong", "ly_thuyet",
       "Viết mục 'Mô hình kinh doanh và định giá' một trang: ai trả tiền (có thể khác người dùng), trả cho gì, cách tính giá (dựa trên giá trị định lượng của bài tập 1, không dựa trên chi phí), ba mức giá thử nghiệm và cách kiểm trong 2 tuần (landing page, thư chào, bán thử), rủi ro chính của mô hình và cách giảm. Kèm bảng kinh tế đơn vị từ bài tập 2 với giả định được ghi nguồn.",
       "Định giá theo giá trị: lấy một phần (ví dụ 10 đến 30%) của giá trị khách tiết kiệm được.",
       "Năm phần; mỗi giả định số có nguồn (phỏng vấn, đo thử, bảng giá công khai của API).",
       "Ai trả và trả cho gì rõ (3 điểm). Định giá theo giá trị với ba mức và cách kiểm (4 điểm). Rủi ro và bảng có nguồn (3 điểm)."),
    ],
    ["Điều kiện cần và đủ của doanh nghiệp là gì?",
     "Đề xuất giá trị định lượng viết thế nào?",
     "LTV và CAC dùng để kết luận gì?"]),

lesson("R2", 6, "15.390 Lecture Notes và Assignments: kinh tế đơn vị, cạnh tranh, tài chính của một ý tưởng", 3.5,
    "Dùng slide các buổi 11 đến 18 của khoá (cạnh tranh, thu hút khách, thu tiền, mô hình kinh doanh, bán hàng, tài chính) để hoàn thiện các mục còn thiếu của hồ sơ: lợi thế cạnh tranh, kênh thu hút khách, báo cáo tài chính 3 năm đơn giản.",
    ["Lợi thế cạnh tranh: điều đối thủ khó sao chép, không phải tính năng",
     "Chi phí có được khách tính theo kênh, kiểm bằng thử nhỏ",
     "Dự báo tài chính: giả định rõ, kịch bản thấp và cao",
     "Kế hoạch bán hàng theo chu kỳ và quy mô đội",
     "Mọi con số trong hồ sơ có nguồn hoặc cách đo"],
    src("15.390 Lecture Notes", P, C + "pages/lecture-notes/",
        "Slide các buổi 11 (Competition), 12 (How customers find and acquire your product), 13 (How you earn revenue), 14 (Business plans and business model design), 15 (Sales and distribution plans), 18 (Building financial statements).",
        OPENED + ": trang mở được, slide PDF tải tự do; buổi 10, 16, 23, 24 không có slide trên trang."),
    [fr("15.390 Assignments", C + "pages/assignments/", "Assignment 5 Competitive Advantage, 6 Customer Acquisition Analysis, 9 Financial Section and Human Resources Section",
        "Mẫu các mục hồ sơ mà bài tập điền.")],
    [("15.390 Assignment 5, 6, 9", C + "pages/assignments/", "Ba mục của kế hoạch kinh doanh")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Theo slide buổi 11, phân biệt lợi thế cạnh tranh bền vững với tính năng; với ý tưởng của bạn, điều gì đối thủ có vốn lớn vẫn khó sao chép trong 12 tháng (dữ liệu, quan hệ khách, chi phí chuyển đổi, cộng đồng)? (b) Theo buổi 12, vẽ hành trình khách từ lúc biết tới lúc trả tiền với 5 bước và người ra quyết định ở mỗi bước. (c) Theo buổi 18, ba báo cáo tài chính là gì và hồ sơ dự thi cần tối thiểu báo cáo nào?",
       "Trả lời thật: nếu chưa có lợi thế bền vững, ghi 'chưa có' và kế hoạch xây.",
       "(a) Lợi thế bền vững đến từ tài sản tích luỹ; tính năng sao chép được trong vài tuần; đội sinh viên thường có lợi thế tiếp cận cộng đồng và dữ liệu riêng. (b) Biết, quan tâm, dùng thử, quyết định mua, gia hạn; người dùng khác người quyết định ở tổ chức. (c) Kết quả kinh doanh, dòng tiền, cân đối kế toán; hồ sơ cần dòng tiền và kết quả kinh doanh 3 năm với giả định.",
       "(a) phân biệt và trả lời thật (4 điểm). (b) hành trình 5 bước (3 điểm). (c) ba báo cáo (3 điểm)."),
    ex("van_dung", "code",
       "Viết mô hình tài chính 36 tháng theo buổi 18 với giả định trong một dict: khách mới mỗi tháng tăng theo công thức, churn, giá, chi phí biến đổi, chi phí cố định (lương 2 người, máy chủ), CAC theo kênh; xuất bảng kết quả kinh doanh theo quý, dòng tiền tích luỹ, tháng hoà vốn, vốn cần; chạy ba kịch bản (thấp, cơ sở, cao) chỉ khác tỉ lệ tăng khách và churn; vẽ ba đường tích luỹ; kiểm: kịch bản cao hoà vốn sớm nhất, vốn cần của kịch bản thấp lớn nhất, mọi số có trong dict giả định.",
       "Khách cuối tháng = khách đầu × (1 − churn) + khách mới. Lưu giả định riêng để in kèm bảng.",
       "Bước 1: dict giả định. Bước 2: vòng 36 tháng. Bước 3: ba kịch bản. Bước 4: vẽ và assert.",
       "Mô hình đúng cơ chế (4 điểm). Ba kịch bản và chỉ số (3 điểm). Giả định tách rõ, kiểm (3 điểm).",
       r'''import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

GIA_DINH = {"gia": 99, "bien_doi": 19, "co_dinh": 30000, "cac": 300, "khach_moi_dau": 40}   # nghìn đồng; giả định minh hoạ, thay bằng số đo của bạn
KICH_BAN = {"thấp": {"tang": 0.02, "churn": 0.08}, "cơ sở": {"tang": 0.06, "churn": 0.05}, "cao": {"tang": 0.10, "churn": 0.03}}


def mo_hinh(gd, kb, thang=36):
    khach, tich_luy, dong = 0, 0.0, []
    for t in range(thang):
        moi = gd["khach_moi_dau"] * (1 + kb["tang"]) ** t; khach = khach * (1 - kb["churn"]) + moi
        doanh_thu = khach * gd["gia"]; chi = khach * gd["bien_doi"] + gd["co_dinh"] + moi * gd["cac"]
        tich_luy += doanh_thu - chi; dong.append(tich_luy)
    dong = np.array(dong); loi_thang = np.diff(dong, prepend=0.0)
    hoa_von = int(np.argmax(loi_thang > 0)) + 1 if (loi_thang > 0).any() else None   # tháng đầu có lãi tháng
    return {"tich_luy": dong, "hoa_von_thang": hoa_von, "von_can": float(-dong.min()), "khach_cuoi": khach}


if __name__ == "__main__":
    kq = {ten: mo_hinh(GIA_DINH, kb) for ten, kb in KICH_BAN.items()}
    fig, ax = plt.subplots()
    for ten, r in kq.items():
        ax.plot(range(1, 37), r["tich_luy"] / 1000, label=f"{ten}: hoà vốn tháng {r['hoa_von_thang']}, vốn {r['von_can'] / 1000:,.0f} triệu")
    ax.axhline(0, color="gray", lw=0.8); ax.set_xlabel("Tháng"); ax.set_ylabel("Dòng tiền tích luỹ (triệu)"); ax.legend(fontsize=8); ax.set_title("Ba kịch bản 36 tháng"); fig.savefig("tai_chinh_36.png", dpi=100)
    print("giả định:", GIA_DINH)
    for ten, r in kq.items():
        print(f"{ten}: hoà vốn tháng {r['hoa_von_thang']}, vốn cần {r['von_can']:,.0f} nghìn, khách cuối {r['khach_cuoi']:.0f}")
    assert kq["cao"]["hoa_von_thang"] < kq["cơ sở"]["hoa_von_thang"] <= (kq["thấp"]["hoa_von_thang"] or 99)
    assert kq["thấp"]["von_can"] > kq["cơ sở"]["von_can"] > kq["cao"]["von_can"]
    print("OK")
'''),
    ex("mo_rong", "ly_thuyet",
       "Lập bảng phân tích cạnh tranh theo slide buổi 11 với 4 đối thủ hoặc giải pháp thay thế (kể cả 'không làm gì' và 'bảng tính Excel'), 6 tiêu chí mà khách hàng ưu tiên (theo phỏng vấn, không phải tiêu chí bạn thích), chấm từng ô có bằng chứng (link, giá công khai, dùng thử); kết luận lợi thế và điểm yếu trung thực; viết kế hoạch thu hút khách 90 ngày với 3 kênh, chi phí và chỉ số theo dõi từng kênh.",
       "Tiêu chí lấy từ khách: 'rẻ hơn' hiếm khi là tiêu chí đầu; 'tin được' và 'ít việc phải đổi' thường quan trọng hơn.",
       "Bảng 4 × 6 có nguồn; kết luận có cả điểm yếu; kế hoạch 90 ngày với ngân sách và chỉ số.",
       "Bảng cạnh tranh có bằng chứng (4 điểm). Kết luận trung thực (2 điểm). Kế hoạch 90 ngày đo được (4 điểm)."),
    ],
    ["Lợi thế cạnh tranh bền vững khác tính năng thế nào?",
     "Hồ sơ cần báo cáo tài chính nào?",
     "Vì sao cần ba kịch bản?"]),

lesson("R2", 7, "Sản phẩm R2: hồ sơ đề xuất cho một ý tưởng dự thi", 4.5,
    "Ghép các mục đã làm thành hồ sơ đề xuất 8 đến 10 trang theo cấu trúc bài tập của 15.390, có executive summary một trang, phụ lục dữ liệu phỏng vấn và mô hình tài chính; tự phản biện và sửa theo tiêu chí chấm của cuộc thi mục tiêu.",
    ["Executive summary một trang viết sau cùng, đọc trước tiên",
     "Mỗi mục có con số và nguồn; không có khẳng định không chứng minh",
     "Phụ lục: phỏng vấn, giả định tài chính, kết quả kỹ thuật",
     "Đối chiếu với tiêu chí chấm của cuộc thi mục tiêu",
     "Phản biện chéo với người ngoài đội trước khi nộp"],
    src("15.390 Assignments", P, C + "pages/assignments/",
        "Dùng Assignment 2 (Executive Summary), 3 đến 9 (các mục) và 10 (Executive Summary Re-write) làm cấu trúc hồ sơ.",
        OPENED + ": trang mở được, liệt kê 12 bài tập của khoá."),
    [fr("15.390 Lecture Notes session 21", C + "pages/lecture-notes/", "Scaling the business, the team section, and presenting a plan",
        "Mục đội ngũ và cách trình bày kế hoạch.")],
    [("15.390 Assignment 12: Final Paper", C + "pages/assignments/", "Bài cuối của khoá, tương đương hồ sơ của bạn")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Lập mục lục hồ sơ 8 đến 10 trang với số trang dự kiến từng mục: executive summary; khách hàng và beachhead; đề xuất giá trị định lượng; sản phẩm và bằng chứng kỹ thuật (K4 đến K7); cạnh tranh và lợi thế; mô hình kinh doanh và định giá; thu hút khách và bán hàng; tài chính 3 năm; đội ngũ; rủi ro; phụ lục. Với mỗi mục ghi bài nào của nhánh đã tạo ra nội dung và còn thiếu gì.",
       "Executive summary dưới một trang, có 5 con số quan trọng nhất.",
       "Bảng 11 mục × (số trang, nguồn nội dung, còn thiếu).",
       "Mục lục đủ và cân đối (5 điểm). Còn thiếu ghi thật (3 điểm). Năm con số của executive summary (2 điểm)."),
    ex("van_dung", "code",
       "Viết công cụ kiểm hồ sơ: đọc hồ sơ Markdown, kiểm (1) có đủ 11 mục theo tiêu đề; (2) mỗi khẳng định có số (câu chứa chữ số) đi kèm dấu nguồn [n] hoặc 'theo phỏng vấn'; (3) executive summary dưới 350 từ; (4) không có từ cấm kiểu 'cách mạng', 'độc nhất', 'không có đối thủ'; (5) mọi [n] có mục tương ứng trong Tài liệu tham khảo. In báo cáo lỗi theo dòng. Kiểm với hồ sơ mẫu tốt và hồ sơ mẫu lỗi.",
       "Tách câu bằng regex; câu có chữ số mà không có [n] hoặc 'theo phỏng vấn' là thiếu nguồn.",
       "Bước 1: năm hàm kiểm. Bước 2: hai hồ sơ mẫu ngắn. Bước 3: assert.",
       "Năm phép kiểm (5 điểm). Báo lỗi theo dòng (2 điểm). Hai mẫu và kiểm (3 điểm).",
       r'''import re

MUC = ["Executive summary", "Khách hàng và beachhead", "Đề xuất giá trị", "Sản phẩm", "Cạnh tranh", "Mô hình kinh doanh", "Thu hút khách", "Tài chính", "Đội ngũ", "Rủi ro", "Phụ lục"]
TU_CAM = ["cách mạng", "độc nhất", "không có đối thủ", "chắc chắn thành công"]


def kiem_ho_so(md):
    loi = []; tieu_de = re.findall(r"^## (.+)$", md, flags=re.M)
    for m in MUC:
        if not any(t.lower().startswith(m.lower()) for t in tieu_de):
            loi.append(f"thiếu mục: {m}")
    for i, dong in enumerate(md.splitlines(), 1):
        if dong.startswith("#") or not dong.strip():
            continue
        for cau in re.split(r"(?<=[.!?])\s+", dong):
            if re.search(r"\d", cau) and not re.search(r"\[\d+\]|theo phỏng vấn", cau, flags=re.I):
                loi.append(f"dòng {i}: số không có nguồn: {cau[:50]}")
        for tu in TU_CAM:
            if tu in dong.lower():
                loi.append(f"dòng {i}: từ cấm '{tu}'")
    es = re.search(r"## Executive summary\n(.*?)(?=\n## )", md, flags=re.S)
    if es and len(es.group(1).split()) > 350:
        loi.append("executive summary dài hơn 350 từ")
    tham_chieu = set(re.findall(r"\[(\d+)\]", md.split("## Phụ lục")[0])); muc_tltk = set(re.findall(r"^\[(\d+)\]", md, flags=re.M))
    loi += [f"[{n}] không có trong tài liệu tham khảo" for n in sorted(tham_chieu - muc_tltk, key=int)]
    return loi


TOT = "\n".join([f"## {m}\nNội dung." for m in MUC[:-1]]) + "\n## Executive summary\nKhách mất 15 phút mỗi lần tra quy chế [1]. Theo phỏng vấn 5 người, 4 người muốn trả 99 nghìn mỗi tháng.\n## Phụ lục\n[1] Phỏng vấn CLB, 12/2026."
XAU = "## Executive summary\nSản phẩm cách mạng giúp tiết kiệm 80% thời gian. Thị trường 500 tỷ [2].\n## Tài chính\nDoanh thu năm 1 là 2 tỷ.\n## Phụ lục\n[1] Nguồn."

if __name__ == "__main__":
    assert kiem_ho_so(TOT) == [], kiem_ho_so(TOT)
    loi = kiem_ho_so(XAU); print("\n".join(loi))
    assert sum(l.startswith("thiếu mục") for l in loi) == 8 and any("từ cấm" in l for l in loi) and any("[2] không có" in l for l in loi) and sum("số không có nguồn" in l for l in loi) == 2
    print("OK")
'''),
    ex("mo_rong", "ly_thuyet",
       "Tổ chức một buổi phản biện 30 phút với 2 người ngoài đội (một kỹ thuật, một không kỹ thuật) đọc hồ sơ trước; ghi lại mọi câu hỏi họ đặt, xếp theo mục; với mỗi câu hỏi ghi: trả lời được bằng dữ liệu có sẵn, cần thêm dữ liệu (lấy ở đâu, bao lâu), hay là điểm yếu thật phải ghi vào mục Rủi ro. Sửa hồ sơ và viết nhật ký thay đổi 10 dòng. Đối chiếu lần cuối với tiêu chí chấm công khai của cuộc thi mục tiêu.",
       "Câu hỏi không trả lời được là nội dung quý nhất của buổi phản biện.",
       "Bảng câu hỏi × phân loại; nhật ký 10 dòng; bảng đối chiếu tiêu chí cuộc thi.",
       "Ghi đủ câu hỏi và phân loại (4 điểm). Sửa và nhật ký (3 điểm). Đối chiếu tiêu chí cuộc thi (3 điểm)."),
    ],
    ["Executive summary viết khi nào và dài bao nhiêu?",
     "Mỗi con số trong hồ sơ cần gì?",
     "Phản biện chéo nhằm tìm gì?"]),
]
