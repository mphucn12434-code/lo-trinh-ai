from common import lesson, ex, fr, src

OPENED = "Mở ngày 31/12/2026"
C = "https://ocw.mit.edu/courses/15-s08-fintech-shaping-the-financial-world-spring-2020/"
P = "MIT OpenCourseWare, 15.S08 FinTech: Shaping the Financial World (Spring 2020), Gary Gensler, MIT Sloan, CC BY-NC-SA 4.0"
NOTE = OPENED + ": trang class mở được, gồm video bài giảng (YouTube nhúng, mã đọc từ trang), slide PDF, bài đọc bắt buộc (link ngoài, một số là báo chí) và câu hỏi chuẩn bị. Khoá dạy nửa học kỳ Spring 2020 nên ví dụ công ty và số liệu là của 2019 đến 2020; học khung phân tích, số liệu phải tự cập nhật."


def cls(slug, n, title, yid, part):
    return src(f"15.S08 Class {n}: {title}", P, C + f"pages/{slug}/", part, NOTE, youtube_id=yid)


LESSONS = [
lesson("R3", 1, "15.S08 Class 1: Intro and Key Technological Trends Affecting Financial Services", 2.5,
    "Nắm bức tranh fintech theo Gensler: các xu hướng công nghệ (AI, blockchain, open API, cloud, IoT) tác động tới dịch vụ tài chính, cấu trúc thị trường (ngân hàng truyền thống, big tech, startup) và cách họ vừa cạnh tranh vừa hợp tác.",
    ["Fintech là công nghệ đổi cách tiếp cận và đo rủi ro tài chính",
     "Ba nhóm chơi: ngân hàng, big tech, startup",
     "Xu hướng: AI, open API, blockchain, cloud, dữ liệu",
     "Lợi thế: niềm tin và giấy phép so với dữ liệu và trải nghiệm",
     "Hackathon ngân hàng thường chấm trải nghiệm khách và tính khả thi"],
    cls("intro-and-key-trends", 1, "Intro and Key Technological Trends Affecting Financial Services", "90JWoR9MfYU",
        "Video bài giảng và slide Class 1; ba bài đọc bắt buộc là báo cáo của BIS, FSB và FDIC (link trên trang); bốn câu hỏi chuẩn bị."),
    [fr("15.S08 Instructor Insights: What is FinTech?", C + "pages/instructor-insights-1/what-is-fintech/", "Toàn bộ trang",
        "Gensler giải thích cách ông định nghĩa fintech rộng hơn giao diện người dùng.")],
    [("15.S08 Class 1, Study Questions", C + "pages/intro-and-key-trends/", "Trả lời bốn câu hỏi chuẩn bị bằng ví dụ Việt Nam")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Sau khi xem Class 1: (a) liệt kê các xu hướng công nghệ Gensler nêu và với mỗi xu hướng cho một ví dụ ở Việt Nam (ngân hàng hoặc ví điện tử bạn biết, ghi rõ bạn biết từ đâu); (b) so sánh lợi thế của ngân hàng truyền thống, big tech và startup theo ba trục: niềm tin và giấy phép, dữ liệu, trải nghiệm; (c) vì sao Gensler nói ngân hàng và fintech vừa cạnh tranh vừa hợp tác?",
       "Không bịa ví dụ: nếu không chắc một ngân hàng có tính năng nào đó thì ghi 'cần kiểm'.",
       "(a) Bảng xu hướng và ví dụ có nguồn. (b) Ngân hàng: giấy phép, vốn, niềm tin; big tech: dữ liệu hành vi, kênh tiếp cận; startup: trải nghiệm, tốc độ. (c) Startup cần giấy phép và vốn của ngân hàng; ngân hàng cần công nghệ và trải nghiệm; nên hợp tác qua API và mua lại.",
       "(a) đủ xu hướng, ví dụ có nguồn (4 điểm). (b) ba trục (3 điểm). (c) đúng ý (3 điểm)."),
    ex("van_dung", "code",
       "Xây bản đồ hành trình khách hàng số hoá: định nghĩa hành trình mở tài khoản trực tuyến gồm 6 bước (tải app, nhập thông tin, eKYC chụp giấy tờ, xác thực khuôn mặt, ký điện tử, nạp tiền lần đầu); mô phỏng 10 000 khách với tỉ lệ rớt từng bước; tính tỉ lệ hoàn thành, bước rớt nhiều nhất, và 'giá trị của 5 điểm phần trăm' (nếu giảm rớt ở bước xấu nhất 5 điểm thì thêm bao nhiêu khách); vẽ biểu đồ phễu. Kiểm: tổng khách hoàn thành bằng tích các tỉ lệ; bước xấu nhất đúng với tham số.",
       "Phễu: khách còn lại sau bước i = khách trước × (1 − rớt_i). Giá trị cải thiện tính bằng chạy lại phễu với tham số mới.",
       "Bước 1: tham số rớt. Bước 2: mô phỏng và phễu. Bước 3: phân tích cải thiện. Bước 4: vẽ và assert.",
       "Phễu đúng (3 điểm). Phân tích bước xấu nhất và giá trị cải thiện (4 điểm). Biểu đồ và kiểm (3 điểm).",
       r'''import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BUOC = ["tải app", "nhập thông tin", "eKYC giấy tờ", "xác thực khuôn mặt", "ký điện tử", "nạp tiền đầu"]
ROT = [0.0, 0.15, 0.30, 0.12, 0.08, 0.25]   # tỉ lệ rớt ở từng bước (minh hoạ)


def pheu(n0, rot):
    con = [n0]
    for r in rot[1:]:
        con.append(con[-1] * (1 - r))
    return np.array(con)


if __name__ == "__main__":
    n0 = 10_000; con = pheu(n0, ROT); hoan_thanh = con[-1] / n0
    rot_tuyet_doi = np.diff(con, prepend=con[0]) * -1; i_xau = int(np.argmax(ROT))
    rot_moi = list(ROT); rot_moi[i_xau] -= 0.05; them = pheu(n0, rot_moi)[-1] - con[-1]
    fig, ax = plt.subplots(figsize=(7, 3.5)); ax.barh(BUOC[::-1], con[::-1], color=["#c0392b" if b == BUOC[i_xau] else "#9e9e9e" for b in BUOC[::-1]])
    for y, v in enumerate(con[::-1]):
        ax.text(v + 100, y, f"{v:,.0f}", va="center", fontsize=11)
    ax.set_title(f"Mất nhiều nhất ở bước {BUOC[i_xau]}; giảm rớt 5 điểm thêm {them:,.0f} khách", fontsize=12); ax.set_xlabel("Khách còn lại"); fig.tight_layout(); fig.savefig("pheu_ekyc.png", dpi=100)
    print(f"hoàn thành {hoan_thanh:.1%}; bước xấu nhất: {BUOC[i_xau]} (rớt {rot_tuyet_doi[i_xau]:,.0f} khách); thêm {them:,.0f} khách nếu cải thiện 5 điểm")
    assert abs(con[-1] - n0 * np.prod([1 - r for r in ROT])) < 1e-6 and BUOC[i_xau] == "eKYC giấy tờ" and them > 0
    print("OK")
'''),
    ex("mo_rong", "ly_thuyet",
       "Chọn một cuộc thi ngân hàng trong mục Cuộc thi của bạn; đọc thể lệ và tiêu chí chấm công khai (ghi link và ngày đọc); lập bảng đối chiếu: mỗi tiêu chí chấm ứng với xu hướng nào của Class 1 và module nào của lộ trình (K4 app, K5 mô hình, K7 agent); nêu một ý tưởng hợp tiêu chí và một ý tưởng hay nhưng không hợp (và vì sao vẫn không nên chọn).",
       "Tiêu chí thường gồm trải nghiệm khách, tính khả thi tích hợp với ngân hàng, bảo mật, tác động kinh doanh.",
       "Bảng tiêu chí × xu hướng × module; hai ý tưởng với lập luận.",
       "Đọc đúng thể lệ có nguồn (3 điểm). Bảng đối chiếu (4 điểm). Hai ý tưởng với lập luận (3 điểm)."),
    ],
    ["Ba nhóm chơi trong fintech và lợi thế của mỗi nhóm?",
     "Vì sao hành trình mở tài khoản là bài toán trải nghiệm quan trọng?",
     "Cuộc thi ngân hàng thường chấm gì?"]),

lesson("R3", 2, "15.S08 Class 2: Artificial Intelligence, Machine Learning, and Deep Learning", 2.5,
    "Ôn AI, học máy, học sâu dưới góc nhìn dịch vụ tài chính: nhận dạng mẫu và ra quyết định, xử lý ngôn ngữ tự nhiên cho giao diện khách hàng, và các mảng ngân hàng đã áp dụng nhiều nhất (tuân thủ, chăm sóc khách, rủi ro, thẩm định, đầu tư).",
    ["AI trong ngân hàng: nhận dạng mẫu, dự đoán, hội thoại",
     "Năm mảng áp dụng: tuân thủ, giao diện khách, rủi ro, thẩm định, đầu tư",
     "Chatbot và trợ lý giọng nói đổi giao diện ngân hàng",
     "Dữ liệu ngân hàng mất cân bằng và có yêu cầu giải thích",
     "Nối với K5: phân loại, hồi quy, đánh giá trên tập kiểm định"],
    cls("ai-machine-learning", 2, "Artificial Intelligence, Machine Learning, and Deep Learning", "nq8la9qknx8",
        "Video và slide Class 2; bài đọc bắt buộc gồm báo cáo của Financial Stability Board (trang 3 đến 23); ba câu hỏi chuẩn bị."),
    [fr("15.S08 Class 2 slides", C + "pages/ai-machine-learning/", "Class 2 Lecture Slides PDF",
        "Slide liệt kê các mảng áp dụng AI trong tài chính.")],
    [("15.S08 Class 2, Study Questions", C + "pages/ai-machine-learning/", "Ba câu hỏi chuẩn bị")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Với năm mảng áp dụng AI mà Class 2 nêu, ghi mỗi mảng một bài toán học máy cụ thể (đầu vào, đầu ra, loại bài toán theo K5) và một rủi ro nếu mô hình sai. (b) Vì sao giao diện hội thoại (chatbot) đổi trải nghiệm ngân hàng nhiều hơn các mảng khác dù độ phức tạp kỹ thuật không cao nhất? (c) Dữ liệu gian lận có tỉ lệ dương rất nhỏ; độ chính xác 99,5% có ý nghĩa gì và nên dùng chỉ số nào?",
       "Gian lận: precision, recall, PR-AUC; chi phí sai âm và sai dương khác nhau.",
       "(a) Bảng 5 hàng: tuân thủ (phát hiện giao dịch đáng ngờ, phân loại), giao diện (ý định câu hỏi, phân loại văn bản), rủi ro (xác suất vỡ nợ, phân loại có xác suất), thẩm định (điểm tín dụng, hồi quy hoặc phân loại), đầu tư (dự báo, chuỗi thời gian); rủi ro từng mảng. (b) Vì mọi khách đều chạm vào; chi phí phục vụ giảm; nhưng sai thì mất niềm tin ngay. (c) Dự đoán 'không gian lận' cho tất cả cũng đạt 99,5%; dùng recall ở mức precision chấp nhận được, hoặc PR-AUC.",
       "(a) năm mảng đủ ba cột (5 điểm). (b) đúng ý (2 điểm). (c) đúng chỉ số và lý do (3 điểm)."),
    ex("van_dung", "code",
       "Dựng bộ phân loại ý định cho chatbot ngân hàng: 8 ý định (số dư, chuyển tiền, khoá thẻ, sao kê, lãi suất, mở tài khoản, khiếu nại, gặp nhân viên) với 10 câu mẫu mỗi ý định tự viết (tiếng Việt có và không dấu, lỗi chính tả nhẹ); TF-IDF ký tự n-gram và logistic regression; đánh giá bằng kiểm định chéo 5 lần; thêm ngưỡng tin cậy: nếu xác suất cao nhất dưới 0,5 thì trả 'gặp nhân viên'; kiểm: độ chính xác kiểm định chéo từ 0,78 với 80 câu mẫu (ghi nhận rằng muốn cao hơn phải thu thêm câu thật từ người dùng); câu không liên quan ('thời tiết hôm nay') đi vào 'gặp nhân viên'.",
       "Bỏ dấu trước khi vector hoá rồi ghép char_wb n-gram 2 đến 5 với word n-gram 1 đến 2 để chịu được thiếu dấu và lỗi chính tả. Dùng predict_proba cho ngưỡng; dùng StratifiedKFold có xáo trộn vì dữ liệu xếp theo lớp.",
       "Bước 1: dữ liệu 80 câu. Bước 2: pipeline. Bước 3: cross_val_score. Bước 4: ngưỡng và assert.",
       "Dữ liệu đa dạng (3 điểm). Pipeline và đánh giá chéo (4 điểm). Ngưỡng tin cậy và kiểm (3 điểm).",
       r'''import unicodedata
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score
from sklearn.pipeline import make_pipeline, make_union


def bo_dau(s):
    s = unicodedata.normalize("NFD", s); return "".join(c for c in s if unicodedata.category(c) != "Mn").replace("đ", "d").lower()


Y_DINH = {
    "so_du": ["số dư tài khoản của tôi", "con bao nhiêu tien", "kiểm tra số dư", "tài khoản còn bao nhiêu", "xem so du", "tiền trong tài khoản", "balance của tôi", "còn bao nhiêu tiền trong thẻ", "so du hien tai", "tôi còn nhiêu tiền"],
    "chuyen_tien": ["chuyển tiền cho mẹ", "chuyen khoan 500k", "gửi tiền sang ngân hàng khác", "chuyển 2 triệu cho An", "tôi muốn chuyển khoản", "chuyen tien nhanh", "chuyển tiền liên ngân hàng", "gửi 1 triệu tới số tài khoản", "chuyển khoản theo số điện thoại", "chuyen cho ban toi"],
    "khoa_the": ["khoá thẻ giúp tôi", "mất thẻ rồi", "khoa the ngay", "thẻ bị đánh cắp", "chặn thẻ tín dụng", "tôi làm rơi thẻ", "khóa thẻ tạm thời", "the bi mat", "dừng thẻ khẩn", "khoá thẻ atm"],
    "sao_ke": ["xem sao kê tháng này", "lịch sử giao dịch", "sao ke 3 thang", "xuất sao kê pdf", "giao dịch gần đây", "lich su chuyen tien", "tải sao kê", "các giao dịch tuần trước", "sao kê thẻ tín dụng", "xem lại giao dịch"],
    "lai_suat": ["lãi suất tiết kiệm bao nhiêu", "lai suat gui 6 thang", "lãi suất vay mua nhà", "gửi tiết kiệm lãi mấy phần trăm", "lãi suất hiện tại", "lai suat the tin dung", "tiết kiệm 12 tháng lãi bao nhiêu", "lãi vay tiêu dùng", "bảng lãi suất", "lãi suất không kỳ hạn"],
    "mo_tai_khoan": ["mở tài khoản mới", "đăng ký tài khoản", "mo the moi", "tôi muốn mở thẻ tín dụng", "mở tài khoản online", "làm thẻ ghi nợ", "dang ky mo tai khoan", "mở sổ tiết kiệm", "mở tài khoản cho con", "thủ tục mở tài khoản"],
    "khieu_nai": ["tôi bị trừ tiền sai", "khiếu nại giao dịch", "giao dich loi nhung van tru tien", "chuyển nhầm tài khoản", "phí gì lạ trong sao kê", "tôi không thực hiện giao dịch này", "khieu nai phi", "tiền chưa về tài khoản người nhận", "giao dịch thất bại nhưng mất tiền", "báo lỗi app"],
    "gap_nhan_vien": ["cho tôi gặp nhân viên", "nói chuyện với người thật", "gap tong dai vien", "kết nối tổng đài", "tôi cần hỗ trợ trực tiếp", "chat với nhân viên", "gọi cho tôi", "toi muon gap nguoi", "hỗ trợ viên ơi", "chuyển máy cho nhân viên"],
}
X = [c for cs in Y_DINH.values() for c in cs]; y = [k for k, cs in Y_DINH.items() for _ in cs]
MO_HINH = make_pipeline(make_union(TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 5), preprocessor=bo_dau), TfidfVectorizer(analyzer="word", ngram_range=(1, 2), preprocessor=bo_dau)), LogisticRegression(max_iter=3000, C=20))


def du_doan(mo_hinh, cau, nguong=0.5):
    p = mo_hinh.predict_proba([cau])[0]; i = int(np.argmax(p))
    return (mo_hinh.classes_[i], float(p[i])) if p[i] >= nguong else ("gap_nhan_vien", float(p[i]))


if __name__ == "__main__":
    diem = cross_val_score(MO_HINH, X, y, cv=StratifiedKFold(5, shuffle=True, random_state=0)); print(f"độ chính xác kiểm định chéo {diem.mean():.2f} ± {diem.std():.2f} (80 câu mẫu; muốn cao hơn phải thu thêm câu thật)")
    MO_HINH.fit(X, y)
    for cau in ["con bao nhieu tien trong tk", "khoa gium cai the", "thời tiết hôm nay thế nào"]:
        print(cau, "->", du_doan(MO_HINH, cau))
    assert diem.mean() >= 0.78 and du_doan(MO_HINH, "thời tiết hôm nay thế nào")[0] == "gap_nhan_vien" and du_doan(MO_HINH, "khoa gium cai the")[0] == "khoa_the"
    print("OK")
'''),
    ex("mo_rong", "code",
       "Mô phỏng phát hiện gian lận với dữ liệu mất cân bằng: sinh 20 000 giao dịch với 0,5% gian lận (đặc trưng: số tiền, giờ, khoảng cách địa lý, số giao dịch trong 10 phút, thiết bị mới); huấn luyện logistic regression và rừng ngẫu nhiên; so sánh độ chính xác (gần 99,5% cho cả hai) với precision, recall, PR-AUC; chọn ngưỡng để recall ≥ 0,8 và báo precision tại đó; vẽ đường precision-recall; kiểm: mô hình 'luôn đoán không gian lận' có độ chính xác ≥ 0,99 nhưng recall 0.",
       "sklearn.metrics.precision_recall_curve và average_precision_score; class_weight='balanced'.",
       "Bước 1: sinh dữ liệu. Bước 2: hai mô hình. Bước 3: chỉ số và ngưỡng. Bước 4: vẽ và assert.",
       "Dữ liệu mất cân bằng hợp lý (3 điểm). So sánh chỉ số đúng (4 điểm). Ngưỡng theo recall và kiểm (3 điểm).",
       r'''import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, average_precision_score, precision_recall_curve, recall_score
from sklearn.model_selection import train_test_split
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rng = np.random.default_rng(3); n = 20_000; gian_lan = rng.random(n) < 0.005
so_tien = np.where(gian_lan, rng.lognormal(8.5, 1.0, n), rng.lognormal(6.0, 1.2, n))
gio = np.where(gian_lan, rng.choice(24, n, p=np.r_[np.full(6, 0.1), np.full(18, 0.4 / 18)]), rng.integers(0, 24, n))
khoang_cach = np.where(gian_lan, rng.exponential(300, n), rng.exponential(10, n))
so_gd_10p = np.where(gian_lan, rng.poisson(4, n), rng.poisson(0.3, n))
thiet_bi_moi = np.where(gian_lan, rng.random(n) < 0.7, rng.random(n) < 0.05).astype(int)
X = np.c_[np.log1p(so_tien), gio, np.log1p(khoang_cach), so_gd_10p, thiet_bi_moi]; y = gian_lan.astype(int)

if __name__ == "__main__":
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, random_state=0, stratify=y)
    mo_hinh = {"logistic": LogisticRegression(max_iter=2000, class_weight="balanced"), "rừng": RandomForestClassifier(200, class_weight="balanced", random_state=0)}
    fig, ax = plt.subplots()
    for ten, m in mo_hinh.items():
        m.fit(Xtr, ytr); p = m.predict_proba(Xte)[:, 1]; pr, rc, th = precision_recall_curve(yte, p); ap = average_precision_score(yte, p)
        i = np.argmax(rc[:-1] >= 0.8) if False else np.where(rc[:-1] >= 0.8)[0][-1]; print(f"{ten}: accuracy {accuracy_score(yte, m.predict(Xte)):.4f}, PR-AUC {ap:.2f}, tại recall≥0,8: precision {pr[i]:.2f}, ngưỡng {th[i]:.2f}")
        ax.plot(rc, pr, label=f"{ten} (AP {ap:.2f})")
    ax.set_xlabel("Recall"); ax.set_ylabel("Precision"); ax.set_title("Đường precision-recall trên dữ liệu gian lận 0,5%"); ax.legend(); fig.savefig("pr_gian_lan.png", dpi=100)
    ngay_tho = np.zeros_like(yte); print(f"luôn đoán 'không gian lận': accuracy {accuracy_score(yte, ngay_tho):.4f}, recall {recall_score(yte, ngay_tho):.2f}")
    assert accuracy_score(yte, ngay_tho) >= 0.99 and recall_score(yte, ngay_tho) == 0
    print("OK")
'''),
    ],
    ["Năm mảng ngân hàng áp dụng AI nhiều nhất là gì?",
     "Vì sao độ chính xác không đủ cho bài toán gian lận?",
     "Chatbot ngân hàng cần ngưỡng tin cậy để làm gì?"]),

lesson("R3", 3, "15.S08 Class 3: Artificial Intelligence in Finance", 3,
    "Đi sâu vào AI trong tài chính: cách AI thay đổi cạnh tranh giữa ngân hàng, big tech và startup, và các vấn đề chính sách công về công bằng, giải thích được, riêng tư, bền vững; áp dụng vào kiểm tra công bằng của một mô hình tín dụng.",
    ["AI tái định hình cạnh tranh qua dữ liệu và chi phí phục vụ",
     "Bốn vấn đề chính sách: công bằng, giải thích, riêng tư, bền vững",
     "Mô hình tín dụng phải giải thích được lý do từ chối",
     "Đo công bằng: tỉ lệ chấp thuận và lỗi theo nhóm",
     "Dữ liệu thay thế mở rộng tiếp cận nhưng tăng rủi ro thiên lệch"],
    cls("class-3-artificial-intelligence-in-finance", 3, "Artificial Intelligence in Finance", "OUAMdi281mQ",
        "Video và slide Class 3; bài đọc bắt buộc gồm báo cáo Oliver Wyman (trang 11 đến 30), Mayer Brown (trang 3 đến 13) và bài của St. Louis Fed; ba câu hỏi chuẩn bị."),
    [fr("15.S08 Class 3 slides", C + "pages/class-3-artificial-intelligence-in-finance/", "Class 3 Lecture Slides PDF",
        "Phần về chính sách công và quy định với AI trong tài chính.")],
    [("15.S08 Class 3, Study Questions", C + "pages/class-3-artificial-intelligence-in-finance/", "Câu hỏi 3 về công bằng, giải thích, riêng tư")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Theo Class 3, AI đổi cạnh tranh giữa ba nhóm chơi thế nào; nhóm nào có lợi nhất về dữ liệu và vì sao điều đó đáng lo với cơ quan quản lý? (b) Với bốn vấn đề chính sách (công bằng, giải thích được, riêng tư, bền vững), nêu mỗi vấn đề một ví dụ sai sót có thể xảy ra trong mô hình chấm điểm tín dụng và một biện pháp kỹ thuật. (c) Nếu sản phẩm hackathon của bạn dùng AI để quyết định hạn mức, bạn phải cho khách biết gì?",
       "Giải thích được: lý do từ chối cụ thể, không phải 'mô hình quyết định'.",
       "(a) Big tech có dữ liệu hành vi rộng, chi phí tiếp cận thấp; lo ngại tập trung quyền lực và dùng dữ liệu chéo. (b) Công bằng: tỉ lệ từ chối khác nhau theo nhóm, đo và hiệu chỉnh ngưỡng; giải thích: dùng mô hình giải thích được hoặc SHAP; riêng tư: tối thiểu hoá dữ liệu; bền vững: kiểm tra trôi dạt dữ liệu. (c) Lý do chính, dữ liệu dùng, quyền khiếu nại và được người xem xét.",
       "(a) đúng ý (3 điểm). (b) bốn ví dụ với biện pháp (4 điểm). (c) ba điều (3 điểm)."),
    ex("van_dung", "code",
       "Kiểm tra công bằng của mô hình tín dụng: sinh dữ liệu 5 000 hồ sơ với hai nhóm (A, B) có phân bố thu nhập khác nhau nhưng cùng xác suất trả nợ ở cùng thu nhập; huấn luyện logistic regression dự đoán vỡ nợ; tính theo nhóm: tỉ lệ được chấp thuận ở ngưỡng chung, tỉ lệ sai âm (từ chối người sẽ trả) và sai dương; chỉ ra chênh lệch; thử ngưỡng riêng theo nhóm để cân bằng tỉ lệ sai âm và báo cái giá về lợi nhuận kỳ vọng; viết 4 câu kết luận trung thực về đánh đổi.",
       "Đây là minh hoạ kỹ thuật; quyết định dùng ngưỡng riêng theo nhóm là vấn đề pháp lý và đạo đức, phải ghi rõ.",
       "Bước 1: sinh dữ liệu. Bước 2: mô hình. Bước 3: chỉ số theo nhóm. Bước 4: ngưỡng riêng và đánh đổi.",
       "Dữ liệu và mô hình (3 điểm). Chỉ số theo nhóm (4 điểm). Đánh đổi và kết luận (3 điểm).",
       r'''import numpy as np
from sklearn.linear_model import LogisticRegression

rng = np.random.default_rng(7); n = 5000
nhom = rng.choice(["A", "B"], n, p=[0.6, 0.4])
thu_nhap = np.where(nhom == "A", rng.normal(15, 4, n), rng.normal(11, 4, n)).clip(3, 40)      # triệu/tháng
no_hien_co = rng.exponential(5, n)
p_vo_no = 1 / (1 + np.exp(-( -1.5 - 0.15 * thu_nhap + 0.12 * no_hien_co + 1.0)))             # cùng công thức cho hai nhóm
vo_no = (rng.random(n) < p_vo_no).astype(int)
X = np.c_[thu_nhap, no_hien_co]


def chi_so(du_doan_vo_no, nhom, vo_no):
    kq = {}
    for g in ("A", "B"):
        m = nhom == g; chap = ~du_doan_vo_no[m].astype(bool); tra = vo_no[m] == 0
        kq[g] = {"chap_thuan": chap.mean(), "sai_am": (~chap & tra).sum() / tra.sum(), "sai_duong": (chap & ~tra).sum() / (~tra).sum()}
    return kq


def loi_nhuan(du_doan_vo_no, vo_no, lai=0.12, mat=1.0):
    chap = ~du_doan_vo_no.astype(bool); return float((chap & (vo_no == 0)).sum() * lai - (chap & (vo_no == 1)).sum() * mat)


if __name__ == "__main__":
    clf = LogisticRegression().fit(X, vo_no); p = clf.predict_proba(X)[:, 1]
    chung = (p > 0.3).astype(int); ks = chi_so(chung, nhom, vo_no); ln_chung = loi_nhuan(chung, vo_no)
    print("ngưỡng chung 0,3:", {g: {k: round(v, 3) for k, v in d.items()} for g, d in ks.items()}, f"lợi nhuận {ln_chung:.0f}")
    tot = None
    for tB in np.arange(0.3, 0.6, 0.01):
        rieng = np.where(nhom == "B", p > tB, p > 0.3).astype(int); k = chi_so(rieng, nhom, vo_no)
        if abs(k["A"]["sai_am"] - k["B"]["sai_am"]) < 0.02:
            tot = (tB, k, loi_nhuan(rieng, vo_no)); break
    assert ks["B"]["sai_am"] > ks["A"]["sai_am"] + 0.05 and tot is not None
    print(f"ngưỡng riêng nhóm B = {tot[0]:.2f}: sai âm A {tot[1]['A']['sai_am']:.3f}, B {tot[1]['B']['sai_am']:.3f}; lợi nhuận {tot[2]:.0f} (so với {ln_chung:.0f})")
    print("Kết luận: cùng mô hình, nhóm thu nhập thấp bị từ chối oan nhiều hơn; cân bằng sai âm bằng ngưỡng riêng làm đổi lợi nhuận kỳ vọng; việc có được dùng ngưỡng riêng theo nhóm hay không là câu hỏi pháp lý, không chỉ kỹ thuật; cần người xem xét và quyền khiếu nại.")
    print("OK")
'''),
    ex("mo_rong", "ly_thuyet",
       "Viết 'phiếu mô hình' (model card) một trang cho mô hình tín dụng của bài tập 2 theo bốn vấn đề của Class 3: mục đích và phạm vi; dữ liệu và nguồn; chỉ số tổng và theo nhóm; giải thích cho khách (mẫu câu lý do từ chối); rủi ro và giới hạn; quy trình khiếu nại và người xem xét; kế hoạch theo dõi trôi dạt. Thêm phần 'không dùng cho' với ba trường hợp.",
       "Phiếu mô hình là tài liệu người không kỹ thuật đọc được; mỗi số có cách tính.",
       "Tám mục; mẫu câu lý do từ chối cụ thể; ba trường hợp không dùng.",
       "Đủ tám mục (5 điểm). Giải thích cho khách và khiếu nại (3 điểm). Theo dõi và không dùng cho (2 điểm)."),
    ],
    ["Bốn vấn đề chính sách với AI trong tài chính là gì?",
     "Đo công bằng của mô hình tín dụng bằng chỉ số nào?",
     "Khách bị từ chối có quyền biết gì?"]),

lesson("R3", 4, "15.S08 Class 4: Open APIs and Marketing Channels", 2.5,
    "Hiểu open banking và API mở: ngân hàng mở dữ liệu và dịch vụ cho bên thứ ba qua API có sự đồng ý của khách; phân biệt với screen scraping và RPA; thiết kế một API ngân hàng giả lập với đồng ý, phạm vi và nhật ký truy cập để sản phẩm hackathon tích hợp được.",
    ["Open API: khách cho phép bên thứ ba truy cập dữ liệu và dịch vụ",
     "Khác screen scraping ở chỗ có đồng ý, phạm vi và thu hồi",
     "Kênh tiếp thị đổi: nhúng dịch vụ tài chính vào app khác",
     "RPA tự động hoá quy trình nội bộ, không phải API",
     "Sản phẩm hackathon tích hợp qua API sandbox của ngân hàng"],
    cls("class-4-open-apis-marketing-channels", 4, "Open APIs and Marketing Channels", "LaP0Ut84GzI",
        "Video và slide Class 4; bài đọc bắt buộc gồm báo cáo của BIS về open banking và API; ba câu hỏi chuẩn bị."),
    [fr("K4 bài về FastAPI và xác thực", C + "pages/class-4-open-apis-marketing-channels/", "Đối chiếu với K4-B06 đến K4-B10 của lộ trình",
        "Kỹ thuật dựng API đã học ở K4; bài này thêm lớp đồng ý và phạm vi.")],
    [("15.S08 Class 4, Study Questions", C + "pages/class-4-open-apis-marketing-channels/", "Câu hỏi 2 và 3 về open API, RPA, screen scraping")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Theo Class 4 và báo cáo BIS, open banking gồm những thành phần nào (khách, ngân hàng, bên thứ ba, đồng ý, tiêu chuẩn API)? (b) Vì sao screen scraping rủi ro hơn API mở về bảo mật và trách nhiệm? (c) RPA khác API ở đâu và khi nào ngân hàng vẫn dùng RPA? (d) Kể hai cách 'nhúng tài chính' (dịch vụ ngân hàng xuất hiện trong app khác) mà bạn từng thấy ở Việt Nam, ghi nguồn hoặc đánh dấu cần kiểm.",
       "Screen scraping cần khách đưa mật khẩu cho bên thứ ba.",
       "(a) Năm thành phần với vai trò. (b) Khách chia sẻ mật khẩu, không giới hạn phạm vi, không thu hồi được, không rõ trách nhiệm khi mất tiền. (c) RPA là phần mềm bắt chước thao tác người trên giao diện cũ; dùng khi hệ thống lõi chưa có API. (d) Hai ví dụ có nguồn.",
       "(a) năm thành phần (3 điểm). (b) ba rủi ro (3 điểm). (c) đúng ý (2 điểm). (d) hai ví dụ (2 điểm)."),
    ex("van_dung", "code",
       "Dựng API ngân hàng giả lập theo mô hình open banking bằng FastAPI: endpoint tạo đồng ý (khách cấp cho app bên thứ ba phạm vi 'doc_so_du' hoặc 'doc_giao_dich' với hạn 90 ngày), endpoint thu hồi, endpoint dữ liệu yêu cầu token đồng ý còn hạn và đúng phạm vi, nhật ký mọi truy cập (ai, khi nào, phạm vi, kết quả). Kiểm bằng TestClient: app có đồng ý đọc được số dư nhưng không đọc được giao dịch (403); sau thu hồi bị 401; nhật ký ghi đủ 4 lần truy cập.",
       "Token đồng ý là chuỗi ngẫu nhiên lưu kèm phạm vi và hạn; không trả mật khẩu khách cho bên thứ ba.",
       "Bước 1: kho đồng ý trong bộ nhớ. Bước 2: dependency kiểm token và phạm vi. Bước 3: ba endpoint và nhật ký. Bước 4: assert.",
       "Đồng ý có phạm vi và hạn (4 điểm). Kiểm phạm vi và thu hồi (3 điểm). Nhật ký và kiểm (3 điểm).",
       r'''import datetime as dt
import secrets
from typing import Annotated
from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel

app = FastAPI(); DONG_Y = {}; NHAT_KY = []
KHACH = {"kh1": {"so_du": 12_500_000, "giao_dich": [{"ngay": "2027-07-01", "so_tien": -250_000}, {"ngay": "2027-07-02", "so_tien": 5_000_000}]}}


class YeuCauDongY(BaseModel):
    khach: str
    app: str
    pham_vi: list[str]
    so_ngay: int = 90


@app.post("/dong-y")
def tao_dong_y(y: YeuCauDongY):
    if not set(y.pham_vi) <= {"doc_so_du", "doc_giao_dich"}:
        raise HTTPException(400, "phạm vi không hợp lệ")
    token = secrets.token_urlsafe(16); DONG_Y[token] = {"khach": y.khach, "app": y.app, "pham_vi": set(y.pham_vi), "het_han": dt.datetime.now() + dt.timedelta(days=min(y.so_ngay, 90)), "thu_hoi": False}
    return {"token": token}


@app.post("/dong-y/{token}/thu-hoi")
def thu_hoi(token: str):
    DONG_Y[token]["thu_hoi"] = True; return {"ok": True}


def can_pham_vi(pham_vi):
    def kiem(authorization: Annotated[str | None, Header()] = None):
        token = (authorization or "").removeprefix("Bearer "); d = DONG_Y.get(token); ket_qua = "ok"
        try:
            if not d or d["thu_hoi"] or d["het_han"] < dt.datetime.now():
                ket_qua = "401"; raise HTTPException(401, "đồng ý không còn hiệu lực")
            if pham_vi not in d["pham_vi"]:
                ket_qua = "403"; raise HTTPException(403, "ngoài phạm vi đồng ý")
            return d
        finally:
            NHAT_KY.append({"app": d["app"] if d else None, "luc": dt.datetime.now().isoformat(), "pham_vi": pham_vi, "ket_qua": ket_qua})
    return kiem


@app.get("/tai-khoan/so-du")
def so_du(d: Annotated[dict, Depends(can_pham_vi("doc_so_du"))]):
    return {"so_du": KHACH[d["khach"]]["so_du"]}


@app.get("/tai-khoan/giao-dich")
def giao_dich(d: Annotated[dict, Depends(can_pham_vi("doc_giao_dich"))]):
    return KHACH[d["khach"]]["giao_dich"]


if __name__ == "__main__":
    c = TestClient(app); tk = c.post("/dong-y", json={"khach": "kh1", "app": "app-quan-ly-chi-tieu", "pham_vi": ["doc_so_du"]}).json()["token"]; h = {"Authorization": f"Bearer {tk}"}
    assert c.get("/tai-khoan/so-du", headers=h).json()["so_du"] == 12_500_000
    assert c.get("/tai-khoan/giao-dich", headers=h).status_code == 403
    c.post(f"/dong-y/{tk}/thu-hoi"); assert c.get("/tai-khoan/so-du", headers=h).status_code == 401
    assert c.get("/tai-khoan/so-du", headers={"Authorization": "Bearer sai"}).status_code == 401
    assert len(NHAT_KY) == 4 and [l["ket_qua"] for l in NHAT_KY] == ["ok", "403", "401", "401"]
    print(NHAT_KY[1]); print("OK")
'''),
    ex("mo_rong", "ly_thuyet",
       "Thiết kế màn hình đồng ý (consent screen) cho app của bạn khi xin quyền đọc dữ liệu ngân hàng: liệt kê đúng dữ liệu sẽ đọc, mục đích, thời hạn, cách thu hồi, ai nhìn thấy dữ liệu; viết văn bản dưới 120 từ bằng ngôn ngữ người thường; thiết kế 'bảng điều khiển đồng ý' nơi khách xem và thu hồi; nêu ba mẫu tối (dark pattern) phải tránh và vì sao chúng phá niềm tin (liên hệ với lợi thế niềm tin của ngân hàng ở Class 1).",
       "Mẫu tối: nút đồng ý nổi bật còn từ chối mờ, gộp nhiều phạm vi vào một ô, mặc định chọn sẵn.",
       "Văn bản dưới 120 từ; mô tả hai màn hình; ba mẫu tối với lý do.",
       "Văn bản đủ năm điều và dễ hiểu (4 điểm). Bảng điều khiển có thu hồi (3 điểm). Ba mẫu tối (3 điểm)."),
    ],
    ["Open banking khác screen scraping ở gì?",
     "Đồng ý của khách cần những thuộc tính nào?",
     "RPA dùng khi nào?"]),

lesson("R3", 5, "15.S08 Class 6: Payments", 2.5,
    "Hiểu kiến trúc hệ thống thanh toán (tài khoản, bù trừ, quyết toán, mạng thẻ, ví), bài học từ big tech và fintech thanh toán, và câu hỏi về stablecoin; dựng máy trạng thái của một giao dịch thanh toán với đối soát.",
    ["Thanh toán: uỷ quyền, bù trừ, quyết toán là ba bước khác nhau",
     "Ví và QR giảm chi phí tiếp cận; mạng thẻ thu phí trung gian",
     "Bài học Alipay, WeChat Pay, Square, Stripe: nhúng vào hành trình mua",
     "Giao dịch phải idempotent và đối soát được",
     "Stablecoin và token hoá: câu hỏi mở về khoảng trống thật"],
    cls("class-6-payments", 6, "Payments", "4FGNLl9Btfw",
        "Video và slide Class 6; ba bài đọc (Fed, Codete, BlueSnap) là bài của 2019 đến 2020; ba câu hỏi chuẩn bị."),
    [fr("15.S08 Class 6 slides", C + "pages/class-6-payments/", "Class 6 Lecture Slides PDF",
        "Sơ đồ kiến trúc thanh toán và các lớp trung gian.")],
    [("15.S08 Class 6, Study Questions", C + "pages/class-6-payments/", "Câu hỏi 1 và 2 về kiến trúc và bài học big tech")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Theo Class 6, phân biệt uỷ quyền (authorization), bù trừ (clearing) và quyết toán (settlement) bằng ví dụ một lần quẹt thẻ; ai thu phí ở đâu? (b) Bài học từ Alipay và WeChat Pay khác bài học từ Stripe thế nào về chỗ đứng trong hành trình khách? (c) Với thanh toán QR ở Việt Nam, nêu một lợi ích và một rủi ro cho ngân hàng (ghi nguồn hoặc đánh dấu cần kiểm). (d) Câu hỏi 3 của Class 6 về stablecoin: bạn trả lời thế nào với bằng chứng hiện có?",
       "Uỷ quyền xảy ra trong vài giây; quyết toán có thể sau một hoặc nhiều ngày.",
       "(a) Uỷ quyền: xác nhận thẻ và hạn mức; bù trừ: trao đổi thông tin giao dịch giữa các bên; quyết toán: chuyển tiền thật; phí trung gian chủ yếu ở mạng thẻ và ngân hàng phát hành. (b) Alipay và WeChat Pay nằm trong siêu ứng dụng nơi khách sống hằng ngày; Stripe nằm trong hạ tầng của người bán. (c) Một lợi ích và một rủi ro có nguồn. (d) Câu trả lời có bằng chứng và nêu phần chưa chắc.",
       "(a) ba bước và phí (4 điểm). (b) đúng ý (2 điểm). (c) có nguồn (2 điểm). (d) lập luận có bằng chứng (2 điểm)."),
    ex("van_dung", "code",
       "Dựng máy trạng thái giao dịch thanh toán: trạng thái tạo → uỷ quyền → đã bù trừ → đã quyết toán, với nhánh thất bại và hoàn tiền; mỗi giao dịch có khoá idempotency để gửi lại không tạo giao dịch kép; hàm doi_soat so sánh sổ cái nội bộ với báo cáo của mạng thẻ (danh sách giao dịch) và liệt kê lệch: thiếu bên nào, lệch số tiền. Kiểm: gửi lại cùng khoá trả về cùng giao dịch; chuyển trạng thái sai bị từ chối; đối soát bắt được 3 loại lệch đã cài.",
       "Bảng chuyển trạng thái hợp lệ dưới dạng dict; idempotency: dict khoá → id giao dịch.",
       "Bước 1: lớp GiaoDich và bảng chuyển. Bước 2: idempotency. Bước 3: đối soát. Bước 4: assert.",
       "Máy trạng thái đúng (4 điểm). Idempotency (2 điểm). Đối soát ba loại lệch (4 điểm).",
       r'''CHUYEN = {"tao": {"uy_quyen", "that_bai"}, "uy_quyen": {"bu_tru", "that_bai"}, "bu_tru": {"quyet_toan"}, "quyet_toan": {"hoan_tien"}, "that_bai": set(), "hoan_tien": set()}


class SoCai:
    def __init__(self):
        self.gd, self.idem, self.dem = {}, {}, 0

    def tao(self, khoa_idem, so_tien):
        if khoa_idem in self.idem:
            return self.gd[self.idem[khoa_idem]]
        self.dem += 1; gid = f"gd{self.dem}"; self.gd[gid] = {"id": gid, "so_tien": so_tien, "trang_thai": "tao"}; self.idem[khoa_idem] = gid; return self.gd[gid]

    def chuyen(self, gid, moi):
        cu = self.gd[gid]["trang_thai"]
        if moi not in CHUYEN[cu]:
            raise ValueError(f"không được chuyển {cu} -> {moi}")
        self.gd[gid]["trang_thai"] = moi


def doi_soat(so_cai, bao_cao_mang):
    noi_bo = {g["id"]: g["so_tien"] for g in so_cai.gd.values() if g["trang_thai"] in ("bu_tru", "quyet_toan")}
    mang = {b["id"]: b["so_tien"] for b in bao_cao_mang}; lech = []
    for gid in noi_bo.keys() - mang.keys():
        lech.append(("thiếu ở mạng thẻ", gid))
    for gid in mang.keys() - noi_bo.keys():
        lech.append(("thiếu ở sổ nội bộ", gid))
    for gid in noi_bo.keys() & mang.keys():
        if noi_bo[gid] != mang[gid]:
            lech.append(("lệch số tiền", gid))
    return sorted(lech)


if __name__ == "__main__":
    s = SoCai(); a = s.tao("k1", 100); assert s.tao("k1", 100) is a and s.dem == 1
    s.chuyen(a["id"], "uy_quyen"); s.chuyen(a["id"], "bu_tru"); s.chuyen(a["id"], "quyet_toan")
    b = s.tao("k2", 200); s.chuyen(b["id"], "uy_quyen"); s.chuyen(b["id"], "bu_tru")
    c = s.tao("k3", 300); s.chuyen(c["id"], "uy_quyen"); s.chuyen(c["id"], "bu_tru")
    try:
        s.chuyen(c["id"], "hoan_tien"); raise AssertionError
    except ValueError:
        pass
    bao_cao = [{"id": "gd1", "so_tien": 100}, {"id": "gd2", "so_tien": 250}, {"id": "gd9", "so_tien": 50}]
    lech = doi_soat(s, bao_cao); print(lech)
    assert lech == [("lệch số tiền", "gd2"), ("thiếu ở mạng thẻ", "gd3"), ("thiếu ở sổ nội bộ", "gd9")]
    print("OK")
'''),
    ex("mo_rong", "code",
       "Mô phỏng kinh tế của thanh toán QR so với thẻ cho một cửa hàng nhỏ: 2 000 giao dịch/tháng với phân bố giá trị lệch phải; phí thẻ gồm phần trăm cộng cố định, phí QR phần trăm nhỏ hoặc miễn; tính tổng phí, phí trung bình theo nhóm giá trị (dưới 50 nghìn, 50 đến 500 nghìn, trên 500 nghìn), và điểm hoà vốn giá trị giao dịch mà hai phương thức bằng phí; vẽ. Kiểm: với giao dịch nhỏ, thẻ đắt hơn hẳn theo tỉ lệ; điểm hoà vốn tính đúng công thức.",
       "Phí thẻ = a × giá trị + b; phí QR = c × giá trị; hoà vốn khi (a − c) × v + b = 0 nếu c > a, ngược lại thẻ luôn đắt hơn.",
       "Bước 1: sinh giao dịch. Bước 2: hai hàm phí. Bước 3: nhóm và hoà vốn. Bước 4: vẽ và assert.",
       "Mô phỏng và hai hàm phí (3 điểm). Phân tích theo nhóm (3 điểm). Hoà vốn và kiểm (4 điểm).",
       r'''import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rng = np.random.default_rng(11); gia_tri = rng.lognormal(np.log(120_000), 1.0, 2000)   # đồng
A, B = 0.02, 2_000      # thẻ: 2% + 2 000 đồng (minh hoạ, tra biểu phí thật khi dùng)
C_QR = 0.005            # QR: 0,5% (minh hoạ)


def phi_the(v): return A * v + B
def phi_qr(v): return C_QR * v


if __name__ == "__main__":
    nhom = np.digitize(gia_tri, [50_000, 500_000]); ten = ["<50k", "50k–500k", ">500k"]
    for i, t in enumerate(ten):
        v = gia_tri[nhom == i]; print(f"{t:>9}: {len(v):4d} gd, phí thẻ TB {phi_the(v).mean() / v.mean():.2%}, phí QR TB {phi_qr(v).mean() / v.mean():.2%}")
    hoa_von = None if C_QR <= A else B / (C_QR - A)
    print(f"tổng phí thẻ {phi_the(gia_tri).sum():,.0f} đ, QR {phi_qr(gia_tri).sum():,.0f} đ; hoà vốn: {'không có, thẻ luôn đắt hơn' if hoa_von is None else f'{hoa_von:,.0f} đ'}")
    v = np.linspace(10_000, 2_000_000, 200); fig, ax = plt.subplots(); ax.plot(v / 1000, phi_the(v) / v * 100, label="thẻ"); ax.plot(v / 1000, phi_qr(v) / v * 100, label="QR")
    ax.set_xlabel("Giá trị giao dịch (nghìn đồng)"); ax.set_ylabel("Phí (% giá trị)"); ax.set_title("Phí cố định làm thẻ đắt với giao dịch nhỏ"); ax.legend(); fig.savefig("phi_qr_the.png", dpi=100)
    nho = gia_tri[nhom == 0]; assert phi_the(nho).mean() / nho.mean() > 3 * (phi_qr(nho).mean() / nho.mean()) and hoa_von is None
    print("OK")
'''),
    ],
    ["Ba bước của một giao dịch thẻ là gì?",
     "Idempotency trong thanh toán để làm gì?",
     "Vì sao phí cố định bất lợi cho giao dịch nhỏ?"]),

lesson("R3", 6, "15.S08 Class 7: Credit and Lending", 2.5,
    "Hiểu cách big tech và fintech tham gia tín dụng (cho vay ngang hàng, cho vay tại điểm bán), dữ liệu thay thế và học máy trong thẩm định; dựng mô hình điểm tín dụng đơn giản có giải thích và kiểm tra tác động của dữ liệu thay thế.",
    ["Cho vay ngang hàng và tại điểm bán đổi cách tiếp cận tín dụng",
     "Dữ liệu thay thế: thanh toán hoá đơn, hành vi app, dữ liệu kinh doanh",
     "Mô hình thẩm định phải giải thích được lý do",
     "Dữ liệu thay thế mở rộng tiếp cận nhưng có thể mã hoá thiên lệch",
     "Vòng đời khoản vay: thẩm định, giải ngân, thu hồi, xử lý nợ"],
    cls("class-7-credit-lending", 7, "Credit and Lending", "JuKKBf-uSDI",
        "Video và slide Class 7; bốn bài đọc (Crunchbase, NBC, American Banker, Experian về dữ liệu thay thế); ba câu hỏi chuẩn bị."),
    [fr("15.S08 Class 3 slides", C + "pages/class-3-artificial-intelligence-in-finance/", "Phần công bằng và giải thích",
        "Nối với yêu cầu giải thích khi dùng học máy để thẩm định.")],
    [("15.S08 Class 7, Study Questions", C + "pages/class-7-credit-lending/", "Câu hỏi 3 về dữ liệu thay thế và học máy")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Theo Class 7, cho vay ngang hàng và cho vay tại điểm bán khác ngân hàng truyền thống ở nguồn vốn, thời điểm tiếp cận khách và dữ liệu thẩm định như thế nào? (b) Liệt kê 6 loại dữ liệu thay thế mà bài đọc Experian nêu và với mỗi loại, nêu nó giúp ai được tiếp cận tín dụng và rủi ro thiên lệch nào. (c) Nếu sản phẩm hackathon của bạn chấm điểm tín dụng cho sinh viên không có lịch sử tín dụng, bạn dùng dữ liệu gì, không dùng dữ liệu gì, và vì sao?",
       "Không dùng dữ liệu mạng xã hội hoặc danh bạ: thiên lệch và riêng tư.",
       "(a) Vốn từ nhà đầu tư cá nhân hoặc nền tảng; tiếp cận ngay lúc mua; dữ liệu giao dịch và hành vi. (b) Bảng 6 loại với hai cột. (c) Dùng: lịch sử trả hoá đơn, thu nhập có chứng từ, hành vi tiết kiệm có đồng ý; không dùng: mạng xã hội, danh bạ, vị trí; lý do riêng tư và thiên lệch.",
       "(a) ba khác biệt (3 điểm). (b) sáu loại đủ hai cột (4 điểm). (c) lựa chọn có lý do (3 điểm)."),
    ex("van_dung", "code",
       "Dựng điểm tín dụng giải thích được: sinh 4 000 hồ sơ với 5 đặc trưng truyền thống và 2 đặc trưng thay thế (tỉ lệ trả hoá đơn đúng hạn, độ ổn định thu nhập từ sao kê); huấn luyện logistic regression có chuẩn hoá; chuyển hệ số thành 'thẻ điểm' (điểm cộng trừ theo từng đặc trưng); hàm giai_thich(ho_so) trả về ba yếu tố ảnh hưởng mạnh nhất kèm chiều; so sánh AUC khi có và không có dữ liệu thay thế; kiểm: AUC tăng; giải thích của một hồ sơ bị từ chối nêu đúng yếu tố đã cài.",
       "Đóng góp của đặc trưng = hệ số × giá trị đã chuẩn hoá; sắp theo giá trị tuyệt đối.",
       "Bước 1: dữ liệu. Bước 2: hai mô hình. Bước 3: thẻ điểm và giải thích. Bước 4: assert.",
       "Mô hình và AUC so sánh (3 điểm). Thẻ điểm (3 điểm). Giải thích đúng và kiểm (4 điểm).",
       r'''import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

rng = np.random.default_rng(5); n = 4000
TEN = ["thu_nhap", "tuoi", "no_hien_co", "so_the", "tham_nien", "tra_hoa_don_dung_han", "on_dinh_thu_nhap"]
X = np.c_[rng.normal(12, 4, n), rng.integers(20, 60, n), rng.exponential(4, n), rng.integers(0, 4, n), rng.exponential(3, n), rng.beta(5, 2, n), rng.beta(4, 2, n)]
logit = -1.0 - 0.12 * X[:, 0] + 0.15 * X[:, 2] - 0.1 * X[:, 4] - 2.5 * (X[:, 5] - 0.7) - 1.5 * (X[:, 6] - 0.65)
vo_no = (rng.random(n) < 1 / (1 + np.exp(-logit))).astype(int)


def the_diem(pipe, ten):
    sc, lr = pipe.named_steps["standardscaler"], pipe.named_steps["logisticregression"]
    return {t: {"he_so": float(w), "trung_binh": float(m), "do_lech": float(s)} for t, w, m, s in zip(ten, lr.coef_[0], sc.mean_, sc.scale_)}


def giai_thich(the, ho_so, ten):
    dong_gop = {t: the[t]["he_so"] * (v - the[t]["trung_binh"]) / the[t]["do_lech"] for t, v in zip(ten, ho_so)}
    top = sorted(dong_gop.items(), key=lambda kv: -abs(kv[1]))[:3]
    return [(t, "tăng rủi ro" if d > 0 else "giảm rủi ro", round(d, 2)) for t, d in top]


if __name__ == "__main__":
    Xtr, Xte, ytr, yte = train_test_split(X, vo_no, test_size=0.3, random_state=0)
    cu = make_pipeline(StandardScaler(), LogisticRegression()).fit(Xtr[:, :5], ytr); moi = make_pipeline(StandardScaler(), LogisticRegression()).fit(Xtr, ytr)
    auc_cu, auc_moi = roc_auc_score(yte, cu.predict_proba(Xte[:, :5])[:, 1]), roc_auc_score(yte, moi.predict_proba(Xte)[:, 1])
    print(f"AUC truyền thống {auc_cu:.3f}, có dữ liệu thay thế {auc_moi:.3f}")
    the = the_diem(moi, TEN); ho_so = [8, 24, 12, 1, 0.5, 0.2, 0.3]; gt = giai_thich(the, ho_so, TEN); print("từ chối vì:", gt)
    assert auc_moi > auc_cu + 0.02 and {t for t, _, _ in gt} >= {"tra_hoa_don_dung_han"} and all(c == "tăng rủi ro" for _, c, _ in gt)
    print("OK")
'''),
    ex("mo_rong", "ly_thuyet",
       "Thiết kế hành trình khách cho khoản vay tại điểm bán (mua trả sau) trong app bán hàng: 7 bước từ lúc chọn 'trả sau' tới lần thu nợ đầu; với mỗi bước ghi dữ liệu thu, quyết định tự động hay có người, thông tin phải hiển thị cho khách theo nguyên tắc minh bạch (lãi, phí, lịch trả, hậu quả trễ), và điểm có thể gây hại (vay quá khả năng). Nêu ba biện pháp bảo vệ người vay mà sản phẩm nên có dù cuộc thi không yêu cầu.",
       "Bảo vệ người vay: trần số khoản vay đồng thời, nhắc trước hạn, tạm dừng khi dấu hiệu khó khăn.",
       "Bảng 7 bước × 4 cột; ba biện pháp với lý do.",
       "Hành trình đủ 7 bước (4 điểm). Minh bạch đủ bốn thông tin (3 điểm). Ba biện pháp bảo vệ (3 điểm)."),
    ],
    ["Cho vay tại điểm bán khác cho vay truyền thống ở đâu?",
     "Dữ liệu thay thế có lợi và rủi ro gì?",
     "Thẻ điểm giải thích một hồ sơ thế nào?"]),

lesson("R3", 7, "15.S08 Class 8: Challenger Banks", 2,
    "Hiểu ngân hàng số thách thức (neobank): khoảng trống họ nhắm tới, mô hình kinh tế mỏng dựa trên chi phí thấp và trải nghiệm, các thách thức về lợi nhuận và giấy phép; dùng để thiết kế sản phẩm trải nghiệm khách cho hackathon.",
    ["Neobank: không chi nhánh, mở tài khoản phút, giao diện là sản phẩm",
     "Khoảng trống: phí ẩn, mở tài khoản chậm, phục vụ nhóm bị bỏ quên",
     "Kinh tế mỏng: phí trao đổi thẻ, lãi tiền gửi, bán chéo",
     "Thách thức: lợi nhuận, giấy phép, niềm tin khi có sự cố",
     "Ngân hàng truyền thống phản ứng bằng app mới và hợp tác"],
    cls("class-8-challenger-banks", 8, "Challenger Banks", "oYR6xdcFNwc",
        "Video và slide Class 8; ba bài đọc (The Financial Brand, Forbes, TechCrunch) của 2019 đến 2020; ba câu hỏi chuẩn bị."),
    [fr("15.S08 Class 1 slides", C + "pages/intro-and-key-trends/", "Phần về cấu trúc thị trường",
        "Đặt neobank vào bức tranh ba nhóm chơi của Class 1.")],
    [("15.S08 Class 8, Study Questions", C + "pages/class-8-challenger-banks/", "Ba câu hỏi về neobank")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Theo Class 8, neobank nhắm vào những 'điểm đau' nào của ngân hàng truyền thống? (b) Vì sao nhiều neobank khó có lãi; nguồn thu của họ là gì và phụ thuộc vào điều gì? (c) Ngân hàng Việt Nam đã phản ứng thế nào (app ngân hàng số, mở tài khoản eKYC); ghi nguồn hoặc đánh dấu cần kiểm. (d) Điều gì trong trải nghiệm neobank bạn có thể làm được trong 48 giờ hackathon và điều gì không (giấy phép, lõi ngân hàng)?",
       "Nguồn thu neobank: phí trao đổi khi khách quẹt thẻ, chênh lệch lãi, gói trả phí; tất cả cần khách dùng thường xuyên.",
       "(a) Phí ẩn, mở tài khoản chậm, giao diện cũ, nhóm thu nhập thấp hoặc không có lịch sử. (b) Chi phí thu hút khách cao, doanh thu mỗi khách thấp, khách dùng làm tài khoản phụ. (c) Ví dụ có nguồn. (d) Làm được: giao diện, luồng mở tài khoản giả lập, thông báo chi tiêu, chatbot; không: giữ tiền thật, giấy phép, kết nối lõi.",
       "(a) đủ điểm đau (3 điểm). (b) đúng cơ chế (3 điểm). (c) có nguồn (2 điểm). (d) phân định rõ (2 điểm)."),
    ex("van_dung", "code",
       "Mô hình kinh tế đơn vị của một neobank: khách mang lại phí trao đổi theo chi tiêu thẻ hằng tháng, chênh lệch lãi trên số dư, một phần mua gói trả phí; chi phí gồm CAC, chi phí vận hành mỗi khách mỗi tháng, chi phí gian lận; mô phỏng 3 nhóm khách (dùng chính, dùng phụ, không hoạt động) với tỉ lệ cho trước; tính doanh thu và biên mỗi khách theo nhóm, LTV với churn theo nhóm, và tỉ lệ 'dùng chính' tối thiểu để tổng LTV/CAC ≥ 3; vẽ. Kiểm: nhóm không hoạt động có biên âm; ngưỡng tìm được nằm trong (0, 1).",
       "Khách dùng phụ có số dư và chi tiêu thấp; khách không hoạt động chỉ tốn chi phí vận hành.",
       "Bước 1: tham số theo nhóm. Bước 2: biên và LTV theo nhóm. Bước 3: quét tỉ lệ dùng chính. Bước 4: vẽ và assert.",
       "Mô hình ba nhóm (3 điểm). LTV theo nhóm (3 điểm). Ngưỡng dùng chính và kiểm (4 điểm).",
       r'''import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

NHOM = {  # chi tiêu thẻ/tháng, số dư TB, tỉ lệ mua gói, churn tháng (nghìn đồng; minh hoạ)
    "dùng chính": {"chi_tieu": 8000, "so_du": 15000, "goi": 0.25, "churn": 0.015},
    "dùng phụ": {"chi_tieu": 1500, "so_du": 2000, "goi": 0.05, "churn": 0.05},
    "không hoạt động": {"chi_tieu": 0, "so_du": 200, "goi": 0.0, "churn": 0.10},
}
PHI_TRAO_DOI, CHENH_LAI_THANG, GIA_GOI, VAN_HANH, GIAN_LAN, CAC = 0.008, 0.004, 49, 12, 0.001, 350


def bien_thang(g):
    thu = g["chi_tieu"] * PHI_TRAO_DOI + g["so_du"] * CHENH_LAI_THANG + g["goi"] * GIA_GOI
    return thu - VAN_HANH - g["chi_tieu"] * GIAN_LAN


def ltv(g):
    return bien_thang(g) / g["churn"]


if __name__ == "__main__":
    for ten, g in NHOM.items():
        print(f"{ten:>16}: biên/tháng {bien_thang(g):7.1f}, LTV {ltv(g):8.0f}")
    ty_le = np.linspace(0, 1, 101); tong = []
    for p in ty_le:
        con = 1 - p; mix = {"dùng chính": p, "dùng phụ": con * 0.6, "không hoạt động": con * 0.4}
        tong.append(sum(mix[k] * ltv(NHOM[k]) for k in NHOM) / CAC)
    tong = np.array(tong); nguong = float(ty_le[np.argmax(tong >= 3)]) if (tong >= 3).any() else None
    fig, ax = plt.subplots(); ax.plot(ty_le * 100, tong); ax.axhline(3, color="#c0392b", ls="--"); ax.set_xlabel("Tỉ lệ khách dùng chính (%)"); ax.set_ylabel("LTV/CAC tổng"); ax.set_title(f"Cần từ {nguong:.0%} khách dùng chính để LTV/CAC ≥ 3"); fig.savefig("neobank.png", dpi=100)
    print(f"ngưỡng dùng chính: {nguong:.0%}")
    assert bien_thang(NHOM["không hoạt động"]) < 0 and nguong is not None and 0 < nguong < 1
    print("OK")
'''),
    ex("mo_rong", "ly_thuyet",
       "Thiết kế một tính năng trải nghiệm khách cho hackathon ngân hàng theo tinh thần neobank nhưng chạy trên ngân hàng hiện có (qua API bài 4): mô tả người dùng mục tiêu và điểm đau (từ 3 cuộc trò chuyện thật), luồng 5 màn hình, chỉ số thành công (ví dụ thời gian hoàn thành, tỉ lệ bỏ dở), cách đo trong demo, và điều kiện kỹ thuật để ngân hàng triển khai thật (API, bảo mật, tuân thủ) để ban giám khảo thấy tính khả thi.",
       "Tính năng nhỏ nhưng đo được thắng tính năng lớn nhưng không chứng minh.",
       "Năm phần; ba trích dẫn trò chuyện; chỉ số có cách đo.",
       "Điểm đau có bằng chứng (3 điểm). Luồng và chỉ số đo được (4 điểm). Điều kiện triển khai thật (3 điểm)."),
    ],
    ["Neobank nhắm vào điểm đau nào?",
     "Vì sao neobank khó có lãi?",
     "Trong 48 giờ hackathon, phần nào của trải nghiệm ngân hàng làm được?"]),

lesson("R3", 8, "Sản phẩm R3: bản phân tích một hành trình khách hàng ngân hàng", 2.5,
    "Viết bản phân tích theo mẫu bài tập cá nhân của 15.S08 (900 đến 1 200 từ, có đánh giá riêng) cho một hành trình khách hàng ngân hàng cụ thể, kèm nguyên mẫu đo được từ các bài trước, để nộp cho hackathon ngân hàng.",
    ["Một hành trình, một nhóm khách, điểm đau có bằng chứng",
     "Phân tích đối thủ: ngân hàng, big tech, fintech",
     "Đề xuất có đánh giá riêng, không chỉ tóm tắt",
     "Nguyên mẫu đo được: phễu, chatbot, API đồng ý",
     "Rủi ro: công bằng, riêng tư, gian lận, tuân thủ"],
    src("15.S08 Assignments", P, C + "pages/assignments/",
        "Dùng cấu trúc bài tập cá nhân (900 đến 1 200 từ, đánh giá riêng về tác động kinh doanh) và khung bài nhóm (khuyến nghị cho một CEO về một mảng) làm mẫu cho bản phân tích.",
        OPENED + ": trang mở được, mô tả bài tập cá nhân 30% và bài nhóm 40% của khoá."),
    [fr("15.S08 Instructor Insights", C + "pages/instructor-insights-1/", "Toàn bộ trang",
        "Cách Gensler đánh giá bài: phán đoán riêng có lập luận hơn là tóm tắt.")],
    [("15.S08 Group Research Paper", C + "pages/assignments/", "Khung khuyến nghị cho CEO về một mảng; thu gọn cho một hành trình")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Lập dàn ý bản phân tích 900 đến 1 200 từ: hành trình chọn (ví dụ mở tài khoản, khiếu nại giao dịch, vay tại điểm bán) và nhóm khách; điểm đau với bằng chứng (phỏng vấn, số liệu công khai); cách ngân hàng, big tech, fintech đang giải (bài 1, 7); đề xuất của bạn và đánh giá riêng về tác động kinh doanh (bài 5, 6); nguyên mẫu đo được (bài 1, 2, 4); rủi ro và tuân thủ (bài 3); số từ dự kiến mỗi phần.",
       "Phần đánh giá riêng phải có lập luận và số, không phải ý kiến suông.",
       "Dàn ý 6 phần với số từ; mỗi phần ghi bằng chứng sẽ dùng.",
       "Dàn ý đủ và cân đối (5 điểm). Bằng chứng từng phần (3 điểm). Phần đánh giá riêng có số (2 điểm)."),
    ex("van_dung", "code",
       "Ghép nguyên mẫu đo được: một app FastAPI gồm (1) endpoint phễu nhận sự kiện bước của hành trình và trả tỉ lệ hoàn thành theo thời gian thực; (2) endpoint chatbot dùng bộ phân loại ý định bài 2 với ngưỡng; (3) endpoint đồng ý và dữ liệu theo bài 4; (4) endpoint /bao-cao tổng hợp ba chỉ số (hoàn thành phễu, tỉ lệ câu chatbot chuyển nhân viên, số đồng ý đang hiệu lực). Kiểm bằng TestClient với 50 sự kiện và 20 câu hỏi; báo cáo trả đúng ba số.",
       "Tái dùng mã của bài 1, 2, 4; giữ trong một tệp để demo chạy một lệnh.",
       "Bước 1: ghép ba thành phần. Bước 2: endpoint báo cáo. Bước 3: mô phỏng dữ liệu. Bước 4: assert.",
       "Ba thành phần chạy (4 điểm). Báo cáo đúng số (3 điểm). Mô phỏng và kiểm (3 điểm).",
       r'''import secrets
from collections import defaultdict
from typing import Annotated
from fastapi import Depends, FastAPI, Header, HTTPException
from fastapi.testclient import TestClient
from pydantic import BaseModel
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import make_pipeline
import numpy as np

app = FastAPI(); BUOC = ["tai_app", "nhap_thong_tin", "ekyc", "ky", "nap_tien"]; SU_KIEN = defaultdict(set); CHAT = {"tong": 0, "chuyen_nv": 0}; DONG_Y = {}
Y_DINH = {"so_du": ["số dư", "con bao nhieu tien", "kiểm tra số dư", "tiền trong tài khoản", "xem so du"], "khoa_the": ["khoá thẻ", "mất thẻ", "khoa the", "chặn thẻ", "thẻ bị đánh cắp"],
          "chuyen_tien": ["chuyển tiền", "chuyen khoan", "gửi tiền", "chuyển 2 triệu", "chuyen cho ban"], "gap_nhan_vien": ["gặp nhân viên", "người thật", "tổng đài", "hỗ trợ trực tiếp", "gọi cho tôi"]}
X = [c for cs in Y_DINH.values() for c in cs]; y = [k for k, cs in Y_DINH.items() for _ in cs]
BOT = make_pipeline(TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 4)), LogisticRegression(max_iter=2000, C=5)).fit(X, y)


class SuKien(BaseModel):
    khach: str
    buoc: str


class Cau(BaseModel):
    text: str


@app.post("/pheu/su-kien")
def su_kien(s: SuKien):
    SU_KIEN[s.khach].add(s.buoc); return {"ok": True}


def ti_le_hoan_thanh():
    return sum(1 for b in SU_KIEN.values() if "nap_tien" in b) / max(len(SU_KIEN), 1)


@app.post("/chat")
def chat(c: Cau):
    p = BOT.predict_proba([c.text])[0]; i = int(np.argmax(p)); y_dinh = BOT.classes_[i] if p[i] >= 0.5 else "gap_nhan_vien"
    CHAT["tong"] += 1; CHAT["chuyen_nv"] += y_dinh == "gap_nhan_vien"; return {"y_dinh": y_dinh, "tin_cay": float(p[i])}


@app.post("/dong-y")
def dong_y(khach: str, pham_vi: str):
    t = secrets.token_urlsafe(8); DONG_Y[t] = {"khach": khach, "pham_vi": pham_vi, "hieu_luc": True}; return {"token": t}


@app.post("/dong-y/{t}/thu-hoi")
def thu_hoi(t: str):
    DONG_Y[t]["hieu_luc"] = False; return {"ok": True}


@app.get("/tai-khoan/so-du")
def so_du(authorization: Annotated[str | None, Header()] = None):
    d = DONG_Y.get((authorization or "").removeprefix("Bearer "))
    if not d or not d["hieu_luc"] or d["pham_vi"] != "doc_so_du":
        raise HTTPException(401)
    return {"so_du": 1_000_000}


@app.get("/bao-cao")
def bao_cao():
    return {"hoan_thanh_pheu": ti_le_hoan_thanh(), "ti_le_chuyen_nhan_vien": CHAT["chuyen_nv"] / max(CHAT["tong"], 1), "dong_y_hieu_luc": sum(d["hieu_luc"] for d in DONG_Y.values())}


if __name__ == "__main__":
    c = TestClient(app); rng = np.random.default_rng(0)
    for k in range(50):
        n_buoc = int(rng.choice([2, 3, 4, 5], p=[0.2, 0.3, 0.2, 0.3]))
        for b in BUOC[:n_buoc]:
            c.post("/pheu/su-kien", json={"khach": f"k{k}", "buoc": b})
    cau = ["con bao nhieu tien", "khoa the giup", "chuyển 500k", "thời tiết", "gặp người thật"] * 4
    for q in cau:
        c.post("/chat", json={"text": q})
    t1 = c.post("/dong-y", params={"khach": "k1", "pham_vi": "doc_so_du"}).json()["token"]; t2 = c.post("/dong-y", params={"khach": "k2", "pham_vi": "doc_so_du"}).json()["token"]; c.post(f"/dong-y/{t2}/thu-hoi")
    assert c.get("/tai-khoan/so-du", headers={"Authorization": f"Bearer {t1}"}).status_code == 200
    bc = c.get("/bao-cao").json(); print(bc)
    hoan = sum(1 for b in SU_KIEN.values() if "nap_tien" in b) / 50
    assert abs(bc["hoan_thanh_pheu"] - hoan) < 1e-9 and 0.3 <= bc["ti_le_chuyen_nhan_vien"] <= 0.5 and bc["dong_y_hieu_luc"] == 1
    print("OK")
'''),
    ex("mo_rong", "ly_thuyet",
       "Viết bản phân tích hoàn chỉnh 900 đến 1 200 từ theo dàn ý bài tập 1, kèm phụ lục: ảnh hoặc số đo từ nguyên mẫu bài tập 2, bảng rủi ro theo bốn vấn đề của Class 3, và một trang 'điều kiện để ngân hàng triển khai thật'. Nhờ một người không học tài chính đọc và ghi lại ba chỗ họ không hiểu; sửa. Đối chiếu với tiêu chí chấm của cuộc thi đã chọn ở bài 1.",
       "Đếm từ; cắt phần tóm tắt lý thuyết để dành chỗ cho đánh giá riêng.",
       "Bản 900 đến 1 200 từ; phụ lục ba phần; ba chỗ đã sửa; bảng đối chiếu tiêu chí.",
       "Bản phân tích đủ và có đánh giá riêng (5 điểm). Phụ lục đo được (3 điểm). Phản hồi và đối chiếu (2 điểm)."),
    ],
    ["Bản phân tích cần phần nào là đánh giá riêng?",
     "Nguyên mẫu đo được gồm những gì?",
     "Điều kiện để ngân hàng triển khai thật là gì?"]),
]
