from common import lesson, ex, fr, src

OPENED = "Mở ngày 31/12/2026"
OCW1805 = "https://ocw.mit.edu/courses/18-05-introduction-to-probability-and-statistics-spring-2022/"
P1805 = "MIT OpenCourseWare, 18.05 Introduction to Probability and Statistics (Spring 2022)"
OLL = "https://openlearninglibrary.mit.edu/courses/course-v1:MITx+6.036+1T2019/jump_to/block-v1:MITx+6.036+1T2019+type@sequential+block@"
P036 = "MIT Open Learning Library, 6.036 Introduction to Machine Learning (bản 2019, cũng là tài liệu của 6.036 Fall 2020 trên OCW)"
NOTES = "https://introml.mit.edu/notes/"
PNOTES = "MIT 6.390 (trước là 6.036) Intro to Machine Learning, course notes công khai, CC BY-NC-SA 4.0"
OLL_NOTE = (OPENED + ": trang xem được không cần đăng nhập, có video bài giảng YouTube nhúng và phần ghi chú. "
            "Mục Exercises, Lab, Homework chỉ mở khi đăng nhập tài khoản miễn phí và enroll; khoá đã lưu trữ, vẫn xem và làm được.")


def oll(block, title, part, yt, extra=""):
    return src(f"6.036 {title}", P036, OLL + block, part, OLL_NOTE + " " + extra, youtube_id=yt)


def hw(block, week, part):
    return src(f"6.036 Week {week}: Exercises, Lab và Homework", P036, OLL + block, part,
               OPENED + ": trang báo chỉ người đã đăng nhập và enroll mới xem được bài; tài khoản Open Learning Library miễn phí. Nguồn chấm tự động, không công bố lời giải riêng.",
               requires_account=True)


def notes(slug, ch, part, why):
    return fr(f"6.390 notes, Chapter {ch}", NOTES + slug, part, why)


LESSONS = [
lesson("K5", 1, "Xác suất: đếm, xác suất cơ bản, xác suất có điều kiện và Bayes", 3,
    "Tính được xác suất bằng đếm, dùng xác suất có điều kiện và định lý Bayes, và nhận ra nguỵ biện tỉ lệ cơ sở khi đọc kết quả một bộ phân loại.",
    ["Quy tắc nhân, hoán vị, tổ hợp và bù trừ",
     "Xác suất có điều kiện và tính độc lập",
     "Định lý Bayes và nguỵ biện tỉ lệ cơ sở",
     "Kiểm tra kết quả bằng mô phỏng Monte Carlo"],
    src("18.05 Class 1–3: Counting; Probability Basics; Conditional Probability, Independence, and Bayes' Theorem", P1805, OCW1805 + "pages/calendar/",
        "Theo lịch của khoá: Class 1, 2, 3. Đọc Reading 1b: Counting and Sets và Reading 3: Conditional Probability, Independence and Bayes' Theorem (link ở phần đọc mở rộng), xem slide tương ứng trong mục Classes: Reading and In-class Materials.",
        OPENED + ": trang Calendar mở được và liệt kê chủ đề từng buổi; hai bài đọc 1b và 3 mở được dạng PDF. Trang Classes không mở được bằng công cụ đọc web nên bài đọc của Class 2 chưa xác minh link riêng."),
    [fr("18.05 Reading 1b: Counting and Sets", OCW1805 + "resources/mit18_05_s22_class01-prep-b_pdf", "Toàn bộ, kể cả bài tập tự kiểm trong bài",
        "Nền cho mọi phép đếm xác suất rời rạc."),
     fr("18.05 Reading 3: Conditional Probability, Independence and Bayes' Theorem", OCW1805 + "resources/mit18_05_s22_class03-prep_pdf", "Toàn bộ, chú ý ví dụ về xét nghiệm và tỉ lệ cơ sở",
        "Bayes là nền cho cách đọc precision, recall ở bài 19.")],
    [("18.05 Problem Set 1", OCW1805 + "pages/problem-sets/", "Problem Set 1 (có lời giải mit18_05_s22_pset01_sol_pdf trên cùng trang)")],
    [
    ex("nhan_biet", "tinh_toan",
       "Một đội hackathon có 6 người. (a) Có bao nhiêu cách chọn một trưởng nhóm và một người thuyết trình khác nhau? (b) Có bao nhiêu cách chọn 2 người làm demo (không phân vai)? (c) Nếu chọn ngẫu nhiên 2 người, xác suất cả hai đều trong 4 người biết Python là bao nhiêu? (d) Xác suất ít nhất một trong hai biết Python?",
       "(a) là chỉnh hợp, (b) là tổ hợp. (d) dùng phần bù: trừ xác suất cả hai đều không biết Python.",
       "(a) 6 × 5 = 30. (b) C(6,2) = 15. (c) C(4,2)/C(6,2) = 6/15 = 2/5. (d) Cả hai không biết Python: C(2,2)/15 = 1/15, nên ít nhất một người biết là 14/15.",
       "Mỗi ý 2,5 điểm; (d) phải dùng phần bù hoặc liệt kê đủ trường hợp."),
    ex("van_dung", "code",
       "Một bộ phát hiện spam có độ nhạy 95% (spam bị bắt đúng) và độ đặc hiệu 98% (thư thường được cho qua đúng). Trong hộp thư, 2% là spam. Viết hàm bayes(prior, sens, spec) trả về xác suất một thư bị đánh dấu spam thật sự là spam. Rồi mô phỏng 200 000 thư với numpy để kiểm giá trị đó, sai số dưới 0,01. Giải thích vì sao con số nhỏ hơn 95% nhiều.",
       "P(spam | đánh dấu) = P(đánh dấu | spam) P(spam) / P(đánh dấu), với P(đánh dấu) = sens × prior + (1 − spec)(1 − prior).",
       "Bước 1: tử số 0,95 × 0,02 = 0,019; mẫu số 0,019 + 0,02 × 0,98 = 0,0386; kết quả gần 0,492. Bước 2: mô phỏng: sinh nhãn spam với xác suất 0,02; thư spam bị đánh dấu với xác suất 0,95, thư thường với 0,02; tính tỉ lệ spam trong số bị đánh dấu. Bước 3: con số thấp vì spam hiếm (tỉ lệ cơ sở 2%): số thư thường bị đánh dấu nhầm (2% của 98%) gần bằng số spam bị bắt (95% của 2%).",
       "Công thức Bayes đúng (4 điểm). Mô phỏng khớp trong sai số (3 điểm). Giải thích tỉ lệ cơ sở (3 điểm).",
       r'''import numpy as np


def bayes(prior, sens, spec):
    danh_dau = sens * prior + (1 - spec) * (1 - prior)
    return sens * prior / danh_dau


if __name__ == "__main__":
    ly_thuyet = bayes(0.02, 0.95, 0.98)
    assert abs(ly_thuyet - 0.019 / 0.0386) < 1e-12
    rng = np.random.default_rng(0)
    n = 200_000
    la_spam = rng.random(n) < 0.02
    bi_danh_dau = np.where(la_spam, rng.random(n) < 0.95, rng.random(n) < 0.02)
    mo_phong = la_spam[bi_danh_dau].mean()
    print(f"lý thuyết {ly_thuyet:.4f}, mô phỏng {mo_phong:.4f}")
    assert abs(mo_phong - ly_thuyet) < 0.01
    assert ly_thuyet < 0.5
    print("OK")
'''),
    ex("mo_rong", "code",
       "Hai sự kiện A và B độc lập khi P(A và B) = P(A)P(B). Với hai xúc xắc cân đối, viết hàm kiểm tra độc lập cho các cặp sự kiện bằng cách liệt kê đủ 36 kết quả: (A: xúc xắc 1 ra 6; B: tổng là 7), (A: xúc xắc 1 ra 6; B: tổng là 8), (A: tổng chẵn; B: hai mặt bằng nhau). Trả về P(A), P(B), P(A và B) dạng Fraction và kết luận.",
       "Dùng itertools.product để liệt kê và fractions.Fraction để không sai số. Độc lập khi tích đúng bằng xác suất giao.",
       "Bước 1: không gian 36 cặp. Bước 2: hàm P(sự kiện) đếm số cặp thoả chia 36. Bước 3: cặp 1: P(A)=1/6, P(B)=1/6, P(AB)=1/36, độc lập. Cặp 2: P(B)=5/36, P(AB)=1/36 khác 5/216, không độc lập. Cặp 3: P(A)=1/2, P(B)=1/6, P(AB)=1/6 (hai mặt bằng nhau thì tổng chẵn) khác 1/12, không độc lập.",
       "Liệt kê đúng không gian mẫu (2 điểm). Ba cặp kết luận đúng với số chính xác (6 điểm). Dùng Fraction, không so sánh float (2 điểm).",
       r'''from fractions import Fraction
from itertools import product

KHONG_GIAN = list(product(range(1, 7), repeat=2))


def xac_suat(dk):
    return Fraction(sum(1 for w in KHONG_GIAN if dk(w)), len(KHONG_GIAN))


def doc_lap(a, b):
    pa, pb, pab = xac_suat(a), xac_suat(b), xac_suat(lambda w: a(w) and b(w))
    return pa, pb, pab, pa * pb == pab


if __name__ == "__main__":
    c1 = doc_lap(lambda w: w[0] == 6, lambda w: sum(w) == 7)
    c2 = doc_lap(lambda w: w[0] == 6, lambda w: sum(w) == 8)
    c3 = doc_lap(lambda w: sum(w) % 2 == 0, lambda w: w[0] == w[1])
    assert c1 == (Fraction(1, 6), Fraction(1, 6), Fraction(1, 36), True)
    assert c2 == (Fraction(1, 6), Fraction(5, 36), Fraction(1, 36), False)
    assert c3 == (Fraction(1, 2), Fraction(1, 6), Fraction(1, 6), False)
    print("OK")
'''),
    ],
    ["Khi nào dùng tổ hợp, khi nào dùng chỉnh hợp?",
     "Nguỵ biện tỉ lệ cơ sở là gì và liên quan gì tới bộ phân loại?",
     "Hai sự kiện độc lập khác hai sự kiện xung khắc thế nào?"],
    prereq=[]),

lesson("K5", 2, "Biến ngẫu nhiên, kỳ vọng, phương sai, luật số lớn và định lý giới hạn trung tâm", 3,
    "Tính kỳ vọng và phương sai của biến rời rạc, hiểu biến liên tục qua hàm mật độ, và dùng luật số lớn, định lý giới hạn trung tâm để giải thích vì sao trung bình mẫu đáng tin.",
    ["Kỳ vọng là trung bình có trọng số theo xác suất",
     "Phương sai đo độ phân tán, độ lệch chuẩn cùng đơn vị với biến",
     "Kỳ vọng của tổng bằng tổng kỳ vọng, phương sai cộng được khi độc lập",
     "Luật số lớn: trung bình mẫu tiến về kỳ vọng",
     "Định lý giới hạn trung tâm: trung bình mẫu gần phân phối chuẩn"],
    src("18.05 Class 4–6: Discrete Random Variables; Variance; Continuous Random Variables; Law of Large Numbers, Central Limit Theorem", P1805, OCW1805 + "pages/calendar/",
        "Theo lịch của khoá: Class 4, 5a, 5b, 6a, 6b. Bài đọc và slide của từng buổi nằm trong mục Classes: Reading and In-class Materials.",
        OPENED + ": trang Calendar mở được; trang Classes không mở được bằng công cụ đọc web nên link bài đọc riêng của Class 4 đến 6 chưa xác minh, cần tự mở từ menu của khoá."),
    [fr("18.05 Problem Sets", OCW1805 + "pages/problem-sets/", "Problem Set 2 và 3 kèm lời giải",
        "Có lời giải chính thức để tự chấm.")],
    [("18.05 Problem Set 2 và 3", OCW1805 + "pages/problem-sets/", "Các bài về biến ngẫu nhiên rời rạc, kỳ vọng, phương sai; lời giải trên cùng trang")],
    [
    ex("nhan_biet", "tinh_toan",
       "Một bài kiểm tra trắc nghiệm 10 câu, mỗi câu đúng được 1 điểm, sai bị trừ 0,25, bỏ trống 0. Một người đoán ngẫu nhiên 4 phương án cho một câu. (a) Tính kỳ vọng điểm của một câu đoán. (b) Nếu loại được 2 phương án sai rồi mới đoán, kỳ vọng là bao nhiêu? (c) Với 10 câu đều đoán kiểu (b), kỳ vọng và phương sai của tổng điểm là bao nhiêu (các câu độc lập)?",
       "Kỳ vọng = tổng giá trị nhân xác suất. Phương sai của tổng các biến độc lập bằng tổng phương sai.",
       "(a) 1/4 × 1 + 3/4 × (−0,25) = 0,0625. (b) 1/2 × 1 + 1/2 × (−0,25) = 0,375. (c) Kỳ vọng tổng 3,75. Một câu: E[X²] = 1/2 × 1 + 1/2 × 0,0625 = 0,53125, phương sai = 0,53125 − 0,375² = 0,390625; tổng 10 câu: 3,90625, độ lệch chuẩn gần 1,98.",
       "(a) và (b) đúng (4 điểm). Kỳ vọng tổng (2 điểm). Phương sai tổng đúng, có nêu điều kiện độc lập (4 điểm)."),
    ex("van_dung", "code",
       "Mô phỏng định lý giới hạn trung tâm: lấy biến X là kết quả tung xúc xắc lệch với xác suất (0,4; 0,1; 0,1; 0,1; 0,1; 0,2) cho các mặt 1 đến 6. Tính kỳ vọng và phương sai lý thuyết. Với n = 1, 5, 30, 200, lấy 20 000 trung bình mẫu mỗi n; kiểm (a) trung bình của các trung bình mẫu gần kỳ vọng, (b) phương sai của trung bình mẫu gần σ²/n, (c) với n = 200, tỉ lệ trung bình mẫu nằm trong kỳ vọng ± 1,96 σ/√n gần 95%.",
       "np.random.default_rng().choice với p. Phương sai mẫu dùng ddof=0 hoặc 1 đều chấp nhận ở cỡ 20 000.",
       "Bước 1: μ = Σ k p_k = 3; σ² = Σ k² p_k − μ² = 13 − 9 = 4. Bước 2: với từng n, ma trận 20 000 × n, trung bình theo trục 1. Bước 3: kiểm ba điều kiện với sai số hợp lý.",
       "Kỳ vọng và phương sai lý thuyết đúng (3 điểm). Mô phỏng đúng cấu trúc (3 điểm). Ba kiểm tra với ngưỡng hợp lý (4 điểm).",
       r'''import numpy as np

P = np.array([0.4, 0.1, 0.1, 0.1, 0.1, 0.2])
MAT = np.arange(1, 7)

if __name__ == "__main__":
    mu = float((MAT * P).sum()); var = float((MAT ** 2 * P).sum() - mu ** 2)
    assert abs(mu - 3.0) < 1e-12 and abs(var - 4.0) < 1e-12
    rng = np.random.default_rng(1)
    for n in (1, 5, 30, 200):
        tb = rng.choice(MAT, size=(20_000, n), p=P).mean(axis=1)
        assert abs(tb.mean() - mu) < 0.05, (n, tb.mean())
        assert abs(tb.var() - var / n) < 0.1 * var / n + 0.01, (n, tb.var(), var / n)
        if n == 200:
            se = np.sqrt(var / n)
            ti_le = np.mean(np.abs(tb - mu) < 1.96 * se)
            assert abs(ti_le - 0.95) < 0.01, ti_le
            print(f"n=200: {ti_le:.3f} trung bình mẫu nằm trong ±1,96 SE")
    print("OK")
'''),
    ex("mo_rong", "code",
       "Viết hàm kỳ vọng và phương sai cho biến liên tục có hàm mật độ f trên [a, b] bằng tích phân số (scipy.integrate.quad). Áp dụng cho phân phối tam giác f(x) = 2x trên [0, 1] (kiểm f tích phân bằng 1) và so với mô phỏng bằng phương pháp nghịch đảo hàm phân phối: F(x) = x² nên X = √U. Sai số dưới 0,01.",
       "E[X] = ∫ x f(x) dx, E[X²] = ∫ x² f(x) dx. Nghịch đảo: U đều trên [0,1] thì F⁻¹(U) có phân phối F.",
       "Bước 1: quad(f, 0, 1) = 1. Bước 2: E[X] = 2/3, E[X²] = 1/2, Var = 1/2 − 4/9 = 1/18. Bước 3: mô phỏng X = sqrt(U) với 200 000 mẫu, so trung bình và phương sai.",
       "Kiểm tích phân bằng 1 (2 điểm). Kỳ vọng và phương sai bằng tích phân đúng (4 điểm). Mô phỏng nghịch đảo khớp (4 điểm).",
       r'''import numpy as np
from scipy.integrate import quad


def ky_vong_phuong_sai(f, a, b):
    tong, _ = quad(f, a, b)
    ex, _ = quad(lambda x: x * f(x), a, b)
    ex2, _ = quad(lambda x: x * x * f(x), a, b)
    return tong, ex, ex2 - ex ** 2


if __name__ == "__main__":
    tong, e, v = ky_vong_phuong_sai(lambda x: 2 * x, 0, 1)
    assert abs(tong - 1) < 1e-9 and abs(e - 2 / 3) < 1e-9 and abs(v - 1 / 18) < 1e-9
    rng = np.random.default_rng(2)
    x = np.sqrt(rng.random(200_000))
    assert abs(x.mean() - e) < 0.01 and abs(x.var() - v) < 0.01
    print(f"E={e:.4f}, Var={v:.4f}, mô phỏng {x.mean():.4f}, {x.var():.4f}")
    print("OK")
'''),
    ],
    ["Vì sao độ lệch chuẩn dễ đọc hơn phương sai?",
     "Luật số lớn và định lý giới hạn trung tâm nói hai điều khác nhau gì?",
     "Sai số chuẩn của trung bình mẫu giảm theo n thế nào?"]),

lesson("K5", 3, "6.036 Week 1: Học máy là gì, bài toán học có giám sát, giả thuyết và hàm mất mát", 4.5,
    "Phát biểu một bài toán học có giám sát theo sáu thành phần của ghi chú (lớp bài toán, giả định, tiêu chí đánh giá, loại mô hình, lớp mô hình, thuật toán), tính lỗi huấn luyện và lỗi kiểm tra.",
    ["Dữ liệu huấn luyện là cặp đặc trưng và nhãn",
     "Giả thuyết h là hàm từ đặc trưng sang dự đoán",
     "Hàm mất mát 0-1 cho phân loại, bình phương cho hồi quy",
     "Lỗi huấn luyện khác lỗi trên dữ liệu mới",
     "Lớp giả thuyết và thuật toán chọn giả thuyết"],
    oll("intro_ml", "Week 1: Introduction to ML", "Toàn bộ mục Introduction to ML: 7 video bài giảng L01a đến L01g và các trang ghi chú xen giữa. Đọc kèm Chapter 1 của course notes (phần đọc mở rộng).", "kXOsRyIVAdo"),
    [notes("index.html", "1: Introduction", "Mục 1.1 đến 1.6",
           "Bản ghi chú cập nhật của cùng khoá, cấu trúc sáu thành phần dùng cho bài tập.")],
    [("6.036 Week 1 Exercises", OLL + "week1_homework", "Week 1 Exercises và Homework 1 cần đăng nhập Open Learning Library (miễn phí)")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Bài toán: dự đoán một bài nộp hackathon có vào vòng chung kết không, từ 5 đặc trưng (số commit, số dòng README, có video demo, số thành viên, điểm vòng loại). Viết rõ sáu thành phần theo ghi chú: lớp bài toán, giả định về dữ liệu, tiêu chí đánh giá, loại mô hình, lớp mô hình, thuật toán. Nêu một giả định có thể sai ngoài đời.",
       "Lớp bài toán ở đây là phân loại nhị phân có giám sát. Lớp mô hình có thể là bộ phân loại tuyến tính. Giả định hay bị vi phạm: dữ liệu i.i.d. giữa các mùa thi.",
       "Lớp bài toán: phân loại nhị phân có giám sát. Giả định: các cặp (x, y) lấy độc lập cùng phân phối từ các mùa thi trước. Tiêu chí: lỗi 0-1 trên dữ liệu mới, hoặc tỉ lệ đúng. Loại mô hình: hàm h từ R⁵ sang {+1, −1}. Lớp mô hình: tuyến tính sign(θ·x + θ₀). Thuật toán: perceptron hoặc hồi quy logistic (học ở tuần sau). Giả định dễ sai: ban giám khảo và tiêu chí đổi theo năm nên phân phối không còn giống.",
       "Đủ sáu thành phần đúng chỗ (6 điểm). Giả định có thể sai nêu hợp lý (2 điểm). Tiêu chí đánh giá nói rõ trên dữ liệu mới (2 điểm)."),
    ex("van_dung", "code",
       "Viết hàm loss_01(h, X, y) và loss_binh_phuong(h, X, y) tính lỗi huấn luyện trung bình của một giả thuyết h trên tập dữ liệu, với h là hàm nhận một vector đặc trưng. Tạo tập 8 điểm 2 chiều có nhãn ±1 và hai giả thuyết tuyến tính h1, h2; so sánh lỗi 0-1. Tạo thêm tập hồi quy 6 điểm và hai giả thuyết tuyến tính; so sánh lỗi bình phương. Kiểm bằng assert giá trị đúng tính tay.",
       "Lỗi 0-1 là tỉ lệ dự đoán khác nhãn. Với numpy: (dự đoán != y).mean().",
       "Bước 1: X mảng 8×2, y ±1. Bước 2: h1 = sign(x1 − x2), h2 = sign(x1 − 0,5). Bước 3: tính lỗi 0-1 từng giả thuyết, assert theo tính tay: h1 sai ở (1,1) và (2,2) nên 2/8, h2 đúng cả 8. Bước 4: tập hồi quy, h3 = 2x, h4 = 2x + 1; lỗi bình phương trung bình.",
       "Hai hàm lỗi đúng (4 điểm). Dữ liệu và giả thuyết rõ, kết quả khớp tính tay (4 điểm). Dùng numpy vector hoá (2 điểm).",
       r'''import numpy as np


def loss_01(h, X, y):
    return float(np.mean(np.array([h(x) for x in X]) != y))


def loss_binh_phuong(h, X, y):
    return float(np.mean((np.array([h(x) for x in X]) - y) ** 2))


if __name__ == "__main__":
    X = np.array([[0, 0], [1, 0], [0, 1], [1, 1], [2, 0], [0, 2], [2, 2], [3, 1]], dtype=float)
    y = np.array([-1, 1, -1, 1, 1, -1, 1, 1])
    h1 = lambda x: 1 if x[0] - x[1] > 0 else -1          # sai ở (1,1), (2,2): 2/8
    h2 = lambda x: 1 if x[0] - 0.5 > 0 else -1           # đúng cả 8 điểm: 0/8
    assert loss_01(h1, X, y) == 2 / 8 and loss_01(h2, X, y) == 0
    Xr = np.array([[0.0], [1.0], [2.0], [3.0], [4.0], [5.0]])
    yr = np.array([1.0, 3.0, 5.0, 7.0, 9.0, 11.0])
    h3 = lambda x: 2 * x[0]                                 # lệch 1 ở mọi điểm: 1
    h4 = lambda x: 2 * x[0] + 1                             # khớp hoàn toàn: 0
    assert loss_binh_phuong(h3, Xr, yr) == 1.0 and loss_binh_phuong(h4, Xr, yr) == 0.0
    print("OK")
'''),
    ex("mo_rong", "code",
       "Minh hoạ lỗi huấn luyện không phải lỗi thật: sinh 30 điểm huấn luyện và 2 000 điểm kiểm tra từ cùng phân phối (nhãn theo x1 + x2 > 1 với 10% nhãn bị lật ngẫu nhiên). Thuật toán ngây thơ: ghi nhớ toàn bộ tập huấn luyện và dự đoán nhãn của điểm huấn luyện gần nhất. Tính lỗi huấn luyện (phải là 0) và lỗi kiểm tra; so với giả thuyết tuyến tính đúng sign(x1 + x2 − 1). Kết luận một câu.",
       "Điểm gần nhất với chính nó là nó, nên lỗi huấn luyện của bộ ghi nhớ bằng 0 khi không có điểm trùng toạ độ. Lỗi kiểm tra thì không.",
       "Bước 1: sinh dữ liệu với rng cố định. Bước 2: bộ ghi nhớ: với mỗi điểm kiểm tra, tìm chỉ số khoảng cách nhỏ nhất trong tập huấn luyện. Bước 3: lỗi huấn luyện 0; lỗi kiểm tra cao hơn lỗi của giả thuyết tuyến tính (gần 0,1 vì nhiễu). Kết luận: lỗi huấn luyện thấp không bảo đảm tổng quát hoá.",
       "Sinh dữ liệu có nhiễu nhãn (2 điểm). Bộ ghi nhớ đúng, lỗi huấn luyện 0 (3 điểm). So sánh lỗi kiểm tra và kết luận (5 điểm).",
       r'''import numpy as np


def sinh(rng, n):
    X = rng.random((n, 2)) * 2
    y = np.where(X.sum(axis=1) > 1, 1, -1)
    lat = rng.random(n) < 0.1
    y[lat] = -y[lat]
    return X, y


def du_doan_ghi_nho(Xtr, ytr, X):
    d = ((X[:, None, :] - Xtr[None, :, :]) ** 2).sum(axis=2)
    return ytr[d.argmin(axis=1)]


if __name__ == "__main__":
    rng = np.random.default_rng(3)
    Xtr, ytr = sinh(rng, 30)
    Xte, yte = sinh(rng, 2000)
    loi_tr = np.mean(du_doan_ghi_nho(Xtr, ytr, Xtr) != ytr)
    loi_te = np.mean(du_doan_ghi_nho(Xtr, ytr, Xte) != yte)
    tuyen_tinh = np.where(Xte.sum(axis=1) > 1, 1, -1)
    loi_tt = np.mean(tuyen_tinh != yte)
    print(f"ghi nhớ: huấn luyện {loi_tr:.3f}, kiểm tra {loi_te:.3f}; tuyến tính đúng: kiểm tra {loi_tt:.3f}")
    assert loi_tr == 0 and loi_te > loi_tt and abs(loi_tt - 0.1) < 0.03
    print("OK")
'''),
    ],
    ["Giả thuyết và lớp giả thuyết khác nhau thế nào?",
     "Vì sao lỗi huấn luyện không đủ để đánh giá?",
     "Hàm mất mát 0-1 có nhược điểm gì khi tối ưu?"]),

lesson("K5", 4, "6.036 Week 1: Bộ phân loại tuyến tính và Homework 1", 4.5,
    "Biểu diễn bộ phân loại tuyến tính bằng θ và θ₀, hiểu ý nghĩa hình học của siêu phẳng, cài thuật toán chọn ngẫu nhiên và đánh giá, rồi làm Homework 1 trên Open Learning Library.",
    ["h(x) = sign(θ·x + θ₀) chia không gian bằng siêu phẳng",
     "θ vuông góc với siêu phẳng, θ₀ dịch siêu phẳng",
     "Khoảng cách có dấu từ điểm tới siêu phẳng",
     "Thuật toán ngẫu nhiên: thử nhiều θ, giữ cái lỗi thấp nhất",
     "Đánh giá thuật toán học khác đánh giá một giả thuyết"],
    hw("week1_homework", 1, "Làm Week 1 Exercises rồi Homework 1 trên Open Learning Library sau khi xem hết video tuần 1 (bài 3). Phần ghi chú Linear classifiers trong tuần 1 đọc cùng Chapter 4 mục 4.2 của course notes."),
    [notes("classification.html", "4: Classification", "Mục 4.1 và 4.2 Linear classifiers",
           "Định nghĩa và ví dụ bộ phân loại tuyến tính, cùng ký hiệu với video."),
     notes("regression.html", "2: Regression", "Mục 2.4 A gloriously simple linear regression algorithm và 2.8 Evaluating learning algorithms",
           "Thuật toán chọn ngẫu nhiên và cách đánh giá thuật toán học.")],
    [("6.036 Homework 1", OLL + "week1_homework", "Toàn bộ Homework 1, chấm tự động trên trang, cần đăng nhập")],
    [
    ex("nhan_biet", "tinh_toan",
       "Cho θ = (2, −1), θ₀ = −1. (a) Viết phương trình siêu phẳng trong mặt phẳng và vẽ tay. (b) Phân loại các điểm (0, 0), (1, 0), (1, 2), (3, 1). (c) Tính khoảng cách có dấu từ (3, 1) tới siêu phẳng. (d) Nếu nhân cả θ và θ₀ với 5, bộ phân loại có đổi không, khoảng cách có dấu có đổi không?",
       "Khoảng cách có dấu là (θ·x + θ₀)/‖θ‖. Dấu của θ·x + θ₀ quyết định nhãn.",
       "(a) 2x₁ − x₂ − 1 = 0, tức x₂ = 2x₁ − 1. (b) (0,0): −1 → −1; (1,0): 1 → +1; (1,2): −1 → −1; (3,1): 4 → +1. (c) 4/√5 ≈ 1,79. (d) Bộ phân loại không đổi vì dấu không đổi; khoảng cách có dấu cũng không đổi vì tử và mẫu cùng nhân 5.",
       "(a) và (b) đúng (5 điểm). (c) đúng (2 điểm). (d) đúng cả hai ý (3 điểm)."),
    ex("van_dung", "code",
       "Cài thuật toán học đơn giản của ghi chú: sinh k bộ (θ, θ₀) ngẫu nhiên, tính lỗi huấn luyện 0-1 của từng bộ, giữ bộ tốt nhất. Dữ liệu: 60 điểm 2 chiều tách được tuyến tính (nhãn theo x₂ > 0,5x₁ + 0,2 với lề nhỏ). So lỗi huấn luyện và lỗi trên 1 000 điểm kiểm tra khi k = 1, 10, 100, 1 000. Dùng vector hoá numpy, không vòng lặp qua từng điểm.",
       "Dự đoán cho mọi điểm cùng lúc: np.sign(X @ theta + theta0). Với θ ngẫu nhiên lấy từ phân phối chuẩn và θ₀ đều trong [−1, 1].",
       "Bước 1: hàm sinh dữ liệu. Bước 2: hàm hoc_ngau_nhien(X, y, k, rng) trả về θ, θ₀ tốt nhất. Bước 3: lặp k, in lỗi huấn luyện và kiểm tra. Bước 4: assert lỗi huấn luyện không tăng theo k và với k = 1000 lỗi kiểm tra dưới 0,1.",
       "Thuật toán đúng và vector hoá (4 điểm). Bốn giá trị k với hai loại lỗi (3 điểm). Nhận xét xu hướng và assert (3 điểm).",
       r'''import numpy as np


def sinh(rng, n):
    X = rng.random((n, 2)) * 2 - 1
    y = np.where(X[:, 1] > 0.5 * X[:, 0] + 0.2, 1, -1)
    return X, y


def loi(theta, theta0, X, y):
    return float(np.mean(np.where(X @ theta + theta0 > 0, 1, -1) != y))


def hoc_ngau_nhien(X, y, k, rng):
    tot = None
    for _ in range(k):
        th = rng.normal(size=X.shape[1]); th0 = rng.uniform(-1, 1)
        e = loi(th, th0, X, y)
        if tot is None or e < tot[0]:
            tot = (e, th, th0)
    return tot[1], tot[2]


if __name__ == "__main__":
    rng = np.random.default_rng(4)
    Xtr, ytr = sinh(rng, 60); Xte, yte = sinh(rng, 1000)
    truoc = 1.0
    for k in (1, 10, 100, 1000):
        th, th0 = hoc_ngau_nhien(Xtr, ytr, k, np.random.default_rng(10))
        e_tr, e_te = loi(th, th0, Xtr, ytr), loi(th, th0, Xte, yte)
        print(f"k={k:5d}: huấn luyện {e_tr:.3f}, kiểm tra {e_te:.3f}")
        assert e_tr <= truoc; truoc = e_tr
    assert e_te < 0.1
    print("OK")
'''),
    ex("mo_rong", "code",
       "Đánh giá thuật toán học chứ không phải một giả thuyết: lặp 50 lần, mỗi lần sinh tập huấn luyện 60 điểm mới và tập kiểm tra 1 000 điểm, chạy thuật toán ngẫu nhiên với k = 200, ghi lỗi kiểm tra. Báo cáo trung bình và độ lệch chuẩn của lỗi kiểm tra; so với một thuật toán khác là chọn θ bằng hiệu trung bình hai lớp (θ = mean(X⁺) − mean(X⁻), θ₀ chọn để siêu phẳng đi qua trung điểm). Thuật toán nào tốt hơn trên phân phối này?",
       "Thuật toán trọng tâm: θ₀ = −θ·(mean(X⁺) + mean(X⁻))/2. Lặp với rng khác nhau cho mỗi lần.",
       "Bước 1: tái dùng sinh và loi của bài trước. Bước 2: hàm trong_tam(X, y). Bước 3: vòng 50 lần, hai mảng lỗi. Bước 4: in trung bình và độ lệch chuẩn, assert cả hai dưới 0,15 và in thuật toán có trung bình thấp hơn.",
       "Lặp đúng theo nghĩa đánh giá thuật toán (3 điểm). Thuật toán trọng tâm đúng (3 điểm). Báo cáo trung bình và độ lệch chuẩn, kết luận (4 điểm).",
       r'''import numpy as np


def sinh(rng, n):
    X = rng.random((n, 2)) * 2 - 1
    return X, np.where(X[:, 1] > 0.5 * X[:, 0] + 0.2, 1, -1)


def loi(theta, theta0, X, y):
    return float(np.mean(np.where(X @ theta + theta0 > 0, 1, -1) != y))


def ngau_nhien(X, y, k, rng):
    tot = None
    for _ in range(k):
        th = rng.normal(size=2); th0 = rng.uniform(-1, 1); e = loi(th, th0, X, y)
        if tot is None or e < tot[0]:
            tot = (e, th, th0)
    return tot[1], tot[2]


def trong_tam(X, y):
    mp, mm = X[y == 1].mean(axis=0), X[y == -1].mean(axis=0)
    th = mp - mm
    return th, -th @ (mp + mm) / 2


if __name__ == "__main__":
    rng = np.random.default_rng(5)
    e_nn, e_tt = [], []
    for _ in range(50):
        Xtr, ytr = sinh(rng, 60); Xte, yte = sinh(rng, 1000)
        e_nn.append(loi(*ngau_nhien(Xtr, ytr, 200, rng), Xte, yte))
        e_tt.append(loi(*trong_tam(Xtr, ytr), Xte, yte))
    e_nn, e_tt = np.array(e_nn), np.array(e_tt)
    print(f"ngẫu nhiên k=200: {e_nn.mean():.3f} ± {e_nn.std():.3f}; trọng tâm: {e_tt.mean():.3f} ± {e_tt.std():.3f}")
    print("tốt hơn:", "trọng tâm" if e_tt.mean() < e_nn.mean() else "ngẫu nhiên")
    assert e_nn.mean() < 0.15 and e_tt.mean() < 0.15
    print("OK")
'''),
    ],
    ["θ cho biết gì về hướng của siêu phẳng?",
     "Vì sao nhân θ và θ₀ với cùng một số dương không đổi bộ phân loại?",
     "Đánh giá một thuật toán học cần lặp lại điều gì?"]),

lesson("K5", 5, "6.036 Week 2: Thuật toán Perceptron", 4.5,
    "Cài perceptron qua gốc và có offset, chạy tay vài bước cập nhật, hiểu lề của tập dữ liệu và định lý hội tụ.",
    ["Cập nhật perceptron: θ ← θ + y x khi dự đoán sai",
     "Offset xử lý bằng cách thêm toạ độ 1 vào x",
     "Tách được tuyến tính và lề γ của tập dữ liệu",
     "Định lý hội tụ: số lần sai không quá (R/γ)²",
     "Validation để đánh giá bộ phân loại học được"],
    oll("perceptron", "Week 2: The Perceptron", "Toàn bộ mục The Perceptron: 9 video từ The perceptron algorithm đến Proof sketch of the perceptron convergence theorem và các trang ghi chú xen giữa.", "Rn_x12VHplM"),
    [notes("classification.html", "4: Classification", "Mục 4.2 Linear classifiers; perceptron xuất hiện trong phần ghi chú tuần 2 của Open Learning Library",
           "Ghi chú tuần 2 trên Open Learning Library là nguồn đầy đủ nhất về perceptron; course notes 6.390 hiện tập trung vào logistic regression.")],
    [("6.036 Week 2 Exercises", OLL + "week2_homework", "Week 2 Exercises, cần đăng nhập")],
    [
    ex("nhan_biet", "tinh_toan",
       "Chạy tay perceptron qua gốc (θ bắt đầu bằng 0, duyệt theo thứ tự, lặp đến khi không còn sai) trên ba điểm: x¹ = (1, 2) nhãn +1; x² = (−1, 1) nhãn −1; x³ = (2, −1) nhãn +1. Ghi θ sau mỗi lần cập nhật và tổng số lần sai. Quy ước θ·x = 0 tính là sai.",
       "Mỗi lượt duyệt kiểm θ·x > 0 với nhãn +1 hoặc < 0 với nhãn −1; sai thì θ ← θ + y x.",
       "Lượt 1: x¹: θ·x = 0 sai, θ = (1, 2). x²: θ·x = 1 > 0 mà nhãn −1, sai, θ = (2, 1). x³: θ·x = 3 đúng. Lượt 2: x¹: 4 đúng; x²: −1 đúng; x³: 3 đúng. Dừng, θ = (2, 1), 2 lần sai.",
       "Mỗi bước cập nhật đúng (6 điểm). Dừng đúng lúc và tổng số lần sai (4 điểm)."),
    ex("van_dung", "code",
       "Cài perceptron(X, y, T) trả về θ, θ₀ và số lần cập nhật, duyệt tối đa T lượt, dừng sớm khi một lượt không sai. Cài bằng cách thêm cột 1 vào X để dùng chung một θ. Kiểm trên ví dụ bài tập 1 (phải ra θ = (2, 1) với θ₀ = 0 khi không thêm cột 1, hoặc tương đương khi có), và trên 100 điểm tách được tuyến tính sinh ngẫu nhiên: lỗi huấn luyện 0 và số lượt dưới T.",
       "Thêm cột 1: Xb = np.hstack([X, np.ones((n,1))]). Sau khi học, θ = w[:-1], θ₀ = w[-1].",
       "Bước 1: hàm với tham số them_offset. Bước 2: vòng ngoài T lượt, vòng trong từng điểm, đếm cập nhật, cờ sai. Bước 3: kiểm ví dụ nhỏ và dữ liệu lớn.",
       "Thuật toán đúng với dừng sớm (4 điểm). Offset qua cột 1 (2 điểm). Hai ca kiểm (4 điểm).",
       r'''import numpy as np


def perceptron(X, y, T=100, them_offset=True):
    Xb = np.hstack([X, np.ones((len(X), 1))]) if them_offset else X
    w = np.zeros(Xb.shape[1]); cap_nhat = 0
    for luot in range(T):
        sai = False
        for xi, yi in zip(Xb, y):
            if yi * (w @ xi) <= 0:
                w = w + yi * xi; cap_nhat += 1; sai = True
        if not sai:
            break
    if them_offset:
        return w[:-1], w[-1], cap_nhat, luot + 1
    return w, 0.0, cap_nhat, luot + 1


if __name__ == "__main__":
    X = np.array([[1, 2], [-1, 1], [2, -1]], dtype=float); y = np.array([1, -1, 1])
    th, th0, cn, _ = perceptron(X, y, them_offset=False)
    assert np.allclose(th, [2, 1]) and cn == 2
    rng = np.random.default_rng(6)
    Xl = rng.random((100, 2)) * 2 - 1
    yl = np.where(Xl[:, 1] - 0.7 * Xl[:, 0] - 0.1 > 0, 1, -1)
    th, th0, cn, luot = perceptron(Xl, yl, T=500)
    assert np.all(np.where(Xl @ th + th0 > 0, 1, -1) == yl) and luot < 500
    print(f"cập nhật {cn} lần, {luot} lượt")
    print("OK")
'''),
    ex("mo_rong", "code",
       "Kiểm định lý hội tụ bằng thực nghiệm: với tập dữ liệu tách được qua gốc, tính R = max‖x‖ và lề γ = min y(θ*·x)/‖θ*‖ với θ* là bộ phân loại dùng để sinh nhãn (chuẩn hoá). Chạy perceptron qua gốc với 20 hoán vị thứ tự dữ liệu khác nhau; số lần cập nhật lớn nhất quan sát được phải không vượt (R/γ)². Lặp với lề nhỏ hơn (điểm sát siêu phẳng hơn) để thấy số lần cập nhật tăng.",
       "Để khống chế lề, sinh điểm rồi loại những điểm có |θ*·x|/‖θ*‖ nhỏ hơn γ mong muốn. Đếm cập nhật trên toàn bộ quá trình đến khi hội tụ.",
       "Bước 1: hàm sinh với lề tối thiểu gamma. Bước 2: perceptron qua gốc đếm cập nhật. Bước 3: với γ = 0,3 và 0,05, chạy 20 hoán vị, lấy max; assert max ≤ (R/γ)² và max ở γ nhỏ lớn hơn ở γ lớn.",
       "Tính R và γ đúng (3 điểm). Chạy nhiều hoán vị và so với cận (4 điểm). Thí nghiệm hai mức lề và kết luận (3 điểm).",
       r'''import numpy as np

THETA_SAO = np.array([1.0, 1.0]) / np.sqrt(2)


def sinh(rng, n, gamma):
    X = rng.random((n * 4, 2)) * 2 - 1
    X = X[np.abs(X @ THETA_SAO) >= gamma][:n]
    return X, np.where(X @ THETA_SAO > 0, 1, -1)


def dem_cap_nhat(X, y, T=10000):
    th = np.zeros(2); cn = 0
    for _ in range(T):
        sai = False
        for xi, yi in zip(X, y):
            if yi * (th @ xi) <= 0:
                th = th + yi * xi; cn += 1; sai = True
        if not sai:
            return cn
    raise RuntimeError("không hội tụ")


if __name__ == "__main__":
    rng = np.random.default_rng(7)
    ket_qua = {}
    for gamma in (0.3, 0.05):
        X, y = sinh(rng, 80, gamma)
        R = np.linalg.norm(X, axis=1).max()
        le = np.min(y * (X @ THETA_SAO))
        can = (R / le) ** 2
        lon_nhat = max(dem_cap_nhat(X[p], y[p]) for p in (rng.permutation(len(X)) for _ in range(20)))
        print(f"γ≈{le:.3f}, R={R:.2f}, cận (R/γ)²={can:.0f}, cập nhật nhiều nhất {lon_nhat}")
        assert lon_nhat <= can
        ket_qua[gamma] = lon_nhat
    assert ket_qua[0.05] > ket_qua[0.3]
    print("OK")
'''),
    ],
    ["Perceptron cập nhật khi nào và cập nhật thế nào?",
     "Lề γ của tập dữ liệu ảnh hưởng gì tới số lần sai?",
     "Thêm toạ độ 1 vào x giải quyết việc gì?"]),

lesson("K5", 6, "6.036 Week 2: Lab và Homework về perceptron", 4,
    "Làm Week 2 Lab và Homework trên Open Learning Library, cài thêm averaged perceptron và đánh giá bằng validation.",
    ["Averaged perceptron ổn định hơn perceptron thường",
     "Dữ liệu không tách được thì perceptron không dừng",
     "Dùng tập validation để so hai thuật toán",
     "Cross-validation khi dữ liệu ít"],
    hw("week2_homework", 2, "Week 2 Lab và Week 2 Homework trên Open Learning Library; làm sau khi xong bài 5."),
    [notes("regression.html", "2: Regression", "Mục 2.8.2 Evaluating learning algorithms: Validation và Cross validation",
           "Quy trình validation dùng để so sánh perceptron và averaged perceptron.")],
    [("6.036 Week 2 Lab và Homework", OLL + "week2_homework", "Toàn bộ, chấm tự động, cần đăng nhập")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Vì sao perceptron thường có thể cho bộ phân loại kém dù vừa sửa xong điểm cuối cùng? (b) Averaged perceptron trả về gì và vì sao thường tốt hơn trên dữ liệu kiểm tra? (c) Trên dữ liệu không tách được tuyến tính, perceptron làm gì và cách dừng thực tế là gì? (d) Khi có 50 điểm dữ liệu, nên chia train và validation thế nào, hay dùng cách khác?",
       "Averaged perceptron trả về trung bình của mọi θ xuất hiện trong quá trình chạy, tính theo số bước mỗi θ tồn tại.",
       "(a) θ cuối chỉ phản ánh vài điểm sửa sau cùng, có thể lệch so với đa số. (b) Trả về trung bình của θ qua mọi bước; các θ tồi tồn tại ngắn nên ít ảnh hưởng, kết quả mượt hơn và thường tổng quát hoá tốt hơn. (c) Cập nhật mãi không dừng; thực tế giới hạn T lượt và giữ θ tốt nhất hoặc dùng averaged. (d) 50 điểm quá ít để tách riêng validation; dùng k-fold cross-validation (ví dụ 5 hoặc 10 fold).",
       "Mỗi câu 2,5 điểm."),
    ex("van_dung", "code",
       "Cài averaged_perceptron(X, y, T) trả về trung bình của θ và θ₀ qua mọi bước (kể cả bước không cập nhật). Sinh dữ liệu 2 chiều có 8% nhãn nhiễu, 150 điểm huấn luyện, 2 000 điểm kiểm tra. So lỗi kiểm tra của perceptron thường (T = 50) và averaged (T = 50) trên 10 lần sinh dữ liệu khác nhau; averaged phải thắng ở đa số lần.",
       "Cách tính trung bình hiệu quả: giữ tổng tích luỹ của θ sau mỗi điểm duyệt rồi chia cho n×T.",
       "Bước 1: hàm perceptron thường giới hạn T lượt (không dừng sớm vì nhiễu). Bước 2: averaged: cộng θ vào tổng sau mỗi điểm. Bước 3: 10 lần sinh, so lỗi, đếm số lần averaged thắng ≥ 6.",
       "Averaged đúng công thức trung bình (4 điểm). Thí nghiệm 10 lần (3 điểm). Kết luận và assert (3 điểm).",
       r'''import numpy as np


def sinh(rng, n):
    X = rng.random((n, 2)) * 2 - 1
    y = np.where(X[:, 1] - 0.5 * X[:, 0] > 0, 1, -1)
    lat = rng.random(n) < 0.08; y[lat] = -y[lat]
    return np.hstack([X, np.ones((n, 1))]), y


def perceptron(Xb, y, T):
    w = np.zeros(Xb.shape[1])
    for _ in range(T):
        for xi, yi in zip(Xb, y):
            if yi * (w @ xi) <= 0:
                w = w + yi * xi
    return w


def averaged_perceptron(Xb, y, T):
    w = np.zeros(Xb.shape[1]); tong = np.zeros_like(w)
    for _ in range(T):
        for xi, yi in zip(Xb, y):
            if yi * (w @ xi) <= 0:
                w = w + yi * xi
            tong += w
    return tong / (T * len(Xb))


def loi(w, Xb, y):
    return float(np.mean(np.where(Xb @ w > 0, 1, -1) != y))


if __name__ == "__main__":
    rng = np.random.default_rng(8)
    thang = 0
    for _ in range(10):
        Xtr, ytr = sinh(rng, 150); Xte, yte = sinh(rng, 2000)
        e1 = loi(perceptron(Xtr, ytr, 50), Xte, yte)
        e2 = loi(averaged_perceptron(Xtr, ytr, 50), Xte, yte)
        thang += e2 < e1
    print(f"averaged thắng {thang}/10")
    assert thang >= 6
    print("OK")
'''),
    ex("mo_rong", "code",
       "Cài k-fold cross-validation (k = 5) để chọn giữa perceptron thường và averaged perceptron trên một tập 100 điểm có nhiễu, không được dùng tập kiểm tra riêng. Hàm cross_validate(thuat_toan, X, y, k, rng) trộn dữ liệu, chia k phần, lần lượt giữ một phần làm validation, trả về lỗi trung bình. In lỗi CV của hai thuật toán và chọn thuật toán có lỗi thấp hơn; sau đó mới kiểm trên 2 000 điểm độc lập để xem lựa chọn có đúng không.",
       "np.array_split sau khi hoán vị chỉ số. Mỗi fold huấn luyện trên phần còn lại.",
       "Bước 1: hàm cross_validate tổng quát nhận hàm học. Bước 2: chạy cho hai thuật toán. Bước 3: chọn. Bước 4: kiểm tra độc lập: thuật toán được chọn có lỗi kiểm tra không lớn hơn thuật toán kia quá 0,02.",
       "Chia fold đúng, không rò rỉ (4 điểm). Dùng chung hàm cho hai thuật toán (2 điểm). Chọn rồi kiểm độc lập, nhận xét (4 điểm).",
       r'''import numpy as np


def sinh(rng, n):
    X = rng.random((n, 2)) * 2 - 1
    y = np.where(X[:, 1] - 0.5 * X[:, 0] > 0, 1, -1)
    lat = rng.random(n) < 0.08; y[lat] = -y[lat]
    return np.hstack([X, np.ones((n, 1))]), y


def perceptron(Xb, y, T=30):
    w = np.zeros(Xb.shape[1])
    for _ in range(T):
        for xi, yi in zip(Xb, y):
            if yi * (w @ xi) <= 0:
                w = w + yi * xi
    return w


def averaged(Xb, y, T=30):
    w = np.zeros(Xb.shape[1]); tong = np.zeros_like(w)
    for _ in range(T):
        for xi, yi in zip(Xb, y):
            if yi * (w @ xi) <= 0:
                w = w + yi * xi
            tong += w
    return tong / (T * len(Xb))


def loi(w, Xb, y):
    return float(np.mean(np.where(Xb @ w > 0, 1, -1) != y))


def cross_validate(hoc, X, y, k, rng):
    chi_so = rng.permutation(len(X))
    folds = np.array_split(chi_so, k)
    tong = 0.0
    for i in range(k):
        val = folds[i]; tr = np.concatenate([folds[j] for j in range(k) if j != i])
        tong += loi(hoc(X[tr], y[tr]), X[val], y[val])
    return tong / k


if __name__ == "__main__":
    rng = np.random.default_rng(9)
    X, y = sinh(rng, 100); Xte, yte = sinh(rng, 2000)
    cv = {"perceptron": cross_validate(perceptron, X, y, 5, np.random.default_rng(0)),
          "averaged": cross_validate(averaged, X, y, 5, np.random.default_rng(0))}
    chon = min(cv, key=cv.get)
    te = {"perceptron": loi(perceptron(X, y), Xte, yte), "averaged": loi(averaged(X, y), Xte, yte)}
    print("CV:", cv, "| chọn:", chon, "| kiểm tra độc lập:", te)
    assert te[chon] <= min(te.values()) + 0.02
    print("OK")
'''),
    ],
    ["Averaged perceptron khác perceptron thường ở đầu ra nào?",
     "Vì sao không được dùng tập kiểm tra để chọn thuật toán?",
     "k-fold cross-validation tốn gì và được gì?"]),

lesson("K5", 7, "6.036 Week 3: Biểu diễn đặc trưng", 4.5,
    "Biến đổi đặc trưng để bộ phân loại tuyến tính giải được bài toán phi tuyến: cơ sở đa thức, đặc trưng rời rạc, văn bản và số.",
    ["Thêm toạ độ 1 biến siêu phẳng qua gốc thành không qua gốc",
     "XOR không tách tuyến tính, tách được sau biến đổi",
     "Cơ sở đa thức bậc k sinh các tích toạ độ",
     "One-hot cho đặc trưng rời rạc, bag of words cho văn bản",
     "Chuẩn hoá đặc trưng số về cùng thang"],
    oll("feature_representation", "Week 3: Feature representation", "Toàn bộ mục Feature representation: 4 video và các trang ghi chú, kể cả Linear classifiers and the XOR dataset và Hand-constructing features for real domains.", "5TW1A1ToaXg"),
    [notes("feature_representation.html", "5: Feature Representation", "Mục 5.1 đến 5.3",
           "Cùng nội dung với video, có bảng và công thức để tra khi làm bài.")],
    [("6.036 Week 3 Exercises", OLL + "week3_homework", "Week 3 Exercises, cần đăng nhập")],
    [
    ex("nhan_biet", "tinh_toan",
       "Tập XOR: (0,0) → −1, (0,1) → +1, (1,0) → +1, (1,1) → −1. (a) Chứng minh không có θ, θ₀ nào phân loại đúng cả bốn điểm (lập bốn bất đẳng thức và chỉ ra mâu thuẫn). (b) Với biến đổi φ(x) = (x₁, x₂, x₁x₂), tìm một θ và θ₀ phân loại đúng. (c) Cơ sở đa thức bậc 2 của (x₁, x₂) gồm những đặc trưng nào?",
       "Cộng bất đẳng thức của (0,1) và (1,0) rồi so với của (0,0) và (1,1).",
       "(a) Từ (0,0): θ₀ < 0; (0,1): θ₂ + θ₀ > 0; (1,0): θ₁ + θ₀ > 0; (1,1): θ₁ + θ₂ + θ₀ < 0. Cộng hai bất đẳng thức giữa: θ₁ + θ₂ + 2θ₀ > 0; trừ bất đẳng thức cuối: θ₀ > 0, mâu thuẫn với θ₀ < 0. (b) θ = (1, 1, −2), θ₀ = −0,5: giá trị tại bốn điểm là −0,5; 0,5; 0,5; −0,5. (c) 1, x₁, x₂, x₁², x₁x₂, x₂².",
       "Chứng minh (a) chặt (4 điểm). (b) kiểm đủ bốn điểm (3 điểm). (c) đủ 6 đặc trưng (3 điểm)."),
    ex("van_dung", "code",
       "Viết hàm co_so_da_thuc(X, bac) sinh mọi đơn thức bậc không quá bac của các toạ độ (dùng itertools.combinations_with_replacement), kể cả hằng số 1. Chạy perceptron trên XOR với bậc 1 (phải không hội tụ trong 100 lượt) và bậc 2 (phải hội tụ, lỗi 0). Rồi áp dụng cho 200 điểm có nhãn theo vòng tròn x₁² + x₂² < 0,5 với bậc 1, 2, 3 và báo lỗi huấn luyện.",
       "Với mỗi tổ hợp lặp của chỉ số toạ độ, đặc trưng là tích các toạ độ; tổ hợp rỗng cho hằng 1.",
       "Bước 1: hàm sinh cơ sở. Bước 2: perceptron giới hạn lượt, trả về cờ hội tụ. Bước 3: XOR: bậc 1 không hội tụ, bậc 2 hội tụ. Bước 4: vòng tròn: lỗi bậc 2 và 3 thấp hơn bậc 1 rõ rệt.",
       "Cơ sở đa thức đúng số đặc trưng (3 điểm). XOR hai kết quả như đề (4 điểm). Thí nghiệm vòng tròn và nhận xét (3 điểm).",
       r'''from itertools import combinations_with_replacement
import numpy as np


def co_so_da_thuc(X, bac):
    cot = []
    for b in range(bac + 1):
        for chi_so in combinations_with_replacement(range(X.shape[1]), b):
            cot.append(np.prod(X[:, list(chi_so)], axis=1) if chi_so else np.ones(len(X)))
    return np.column_stack(cot)


def perceptron(Phi, y, T=100):
    w = np.zeros(Phi.shape[1])
    for luot in range(T):
        sai = False
        for xi, yi in zip(Phi, y):
            if yi * (w @ xi) <= 0:
                w = w + yi * xi; sai = True
        if not sai:
            return w, True
    return w, False


if __name__ == "__main__":
    X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float); y = np.array([-1, 1, 1, -1])
    assert co_so_da_thuc(X, 2).shape == (4, 6)
    assert perceptron(co_so_da_thuc(X, 1), y)[1] is False
    w, hoi_tu = perceptron(co_so_da_thuc(X, 2), y)
    assert hoi_tu and np.all(np.where(co_so_da_thuc(X, 2) @ w > 0, 1, -1) == y)
    rng = np.random.default_rng(10)
    Xc = rng.random((200, 2)) * 2 - 1; yc = np.where((Xc ** 2).sum(axis=1) < 0.5, 1, -1)
    loi = {}
    for bac in (1, 2, 3):
        Phi = co_so_da_thuc(Xc, bac); w, _ = perceptron(Phi, yc, T=200)
        loi[bac] = float(np.mean(np.where(Phi @ w > 0, 1, -1) != yc))
    print("lỗi huấn luyện theo bậc:", loi)
    assert loi[2] < loi[1] - 0.1 and loi[3] < loi[1] - 0.1
    print("OK")
'''),
    ex("mo_rong", "code",
       "Xây bộ đặc trưng cho bảng hồ sơ đội thi gồm: trường (rời rạc, 4 giá trị), số thành viên (số nguyên 2 đến 6), mô tả ngắn (văn bản). Viết: one_hot(cot, tu_vung), chuan_hoa(cot) về trung bình 0 độ lệch chuẩn 1 (tham số học từ tập huấn luyện và áp cho tập kiểm tra), bag_of_words(van_ban, tu_vung) đếm từ. Ghép thành ma trận đặc trưng. Kiểm: kích thước đúng, one-hot mỗi hàng có đúng một số 1, chuẩn hoá trên tập huấn luyện cho trung bình gần 0, và tập kiểm tra dùng đúng tham số của tập huấn luyện.",
       "Lỗi hay gặp: chuẩn hoá tập kiểm tra bằng trung bình của chính nó; phải dùng trung bình và độ lệch của tập huấn luyện.",
       "Bước 1: ba hàm với từ vựng xây từ tập huấn luyện. Bước 2: hàm ghép. Bước 3: dữ liệu 6 hàng huấn luyện, 2 hàng kiểm tra. Bước 4: assert theo đề, kể cả hàng kiểm tra có từ ngoài từ vựng bị bỏ qua và trường lạ cho vector toàn 0.",
       "Ba hàm đúng (4 điểm). Tham số chuẩn hoá học từ huấn luyện và áp cho kiểm tra (3 điểm). Xử lý giá trị ngoài từ vựng (3 điểm).",
       r'''import numpy as np


def one_hot(cot, tu_vung):
    vi_tri = {v: i for i, v in enumerate(tu_vung)}
    M = np.zeros((len(cot), len(tu_vung)))
    for r, v in enumerate(cot):
        if v in vi_tri:
            M[r, vi_tri[v]] = 1
    return M


def hoc_chuan_hoa(cot):
    cot = np.asarray(cot, dtype=float)
    return cot.mean(), cot.std()


def chuan_hoa(cot, mu, sigma):
    return (np.asarray(cot, dtype=float) - mu) / sigma


def bag_of_words(van_ban, tu_vung):
    vi_tri = {t: i for i, t in enumerate(tu_vung)}
    M = np.zeros((len(van_ban), len(tu_vung)))
    for r, cau in enumerate(van_ban):
        for tu in cau.lower().split():
            if tu in vi_tri:
                M[r, vi_tri[tu]] += 1
    return M


def dac_trung(truong, so_tv, mo_ta, tv_truong, mu, sigma, tv_tu):
    return np.hstack([one_hot(truong, tv_truong), chuan_hoa(so_tv, mu, sigma)[:, None], bag_of_words(mo_ta, tv_tu)])


if __name__ == "__main__":
    truong = ["HUCE", "BKHN", "HUCE", "NEU", "FTU", "BKHN"]; so_tv = [3, 5, 4, 2, 6, 4]
    mo_ta = ["app học ai", "web bán hàng", "app ai cho học", "bot chat", "web ai", "app chat"]
    tv_truong = sorted(set(truong)); tv_tu = sorted({t for c in mo_ta for t in c.split()})
    mu, sigma = hoc_chuan_hoa(so_tv)
    Ftr = dac_trung(truong, so_tv, mo_ta, tv_truong, mu, sigma, tv_tu)
    assert Ftr.shape == (6, 4 + 1 + len(tv_tu)) and np.all(Ftr[:, :4].sum(axis=1) == 1)
    assert abs(Ftr[:, 4].mean()) < 1e-12 and abs(Ftr[:, 4].std() - 1) < 1e-12
    Fte = dac_trung(["HUCE", "VNU"], [4, 8], ["app ai mới", "xe tự lái"], tv_truong, mu, sigma, tv_tu)
    assert Fte[1, :4].sum() == 0 and Fte[0, 4] == (4 - mu) / sigma
    assert Fte[1, 5:].sum() == 0 and Fte[0, 5:].sum() == 2
    print("OK")
'''),
    ],
    ["Vì sao XOR không tách được tuyến tính?",
     "Cơ sở đa thức bậc cao có nguy cơ gì?",
     "Tham số chuẩn hoá phải học từ tập nào?"]),
]
