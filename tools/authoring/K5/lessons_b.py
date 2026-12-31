from common import lesson, ex, fr
from lessons_a import oll, hw, notes, OLL

LESSONS = [
lesson("K5", 8, "6.036 Week 3: Lab và Homework về đặc trưng", 4,
    "Làm Week 3 Lab và Homework, rồi tự xây quy trình chọn đặc trưng bằng validation trên một bảng dữ liệu nhỏ.",
    ["Đặc trưng tốt làm bài toán gần tuyến tính hơn",
     "Thêm đặc trưng làm tăng nguy cơ overfit",
     "So sánh bộ đặc trưng bằng validation, không bằng lỗi huấn luyện",
     "Thang đo đặc trưng ảnh hưởng tới perceptron và gradient descent"],
    hw("week3_homework", 3, "Week 3 Lab và Homework trên Open Learning Library, làm sau bài 7."),
    [notes("feature_representation.html", "5: Feature Representation", "Mục 5.3 Hand-constructing features for real domains và 5.4 Final remarks",
           "Các lựa chọn mã hoá cho từng loại dữ liệu thật.")],
    [("6.036 Week 3 Lab và Homework", OLL + "week3_homework", "Toàn bộ, chấm tự động, cần đăng nhập")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Cho bảng dữ liệu nhà trọ với các cột: quận (rời rạc, 12 giá trị), diện tích (m²), tầng (1 đến 30), có thang máy (có/không), giá (nhãn). Với mỗi cột, chọn cách mã hoá (one-hot, số thô, chuẩn hoá, thang theo thứ tự) và giải thích. Cột nào không nên mã hoá thành số thứ tự 1 đến 12, vì sao?",
       "Số thứ tự ngụ ý khoảng cách giữa các giá trị; quận không có khoảng cách như thế.",
       "Quận: one-hot 12 cột, vì mã số 1 đến 12 sẽ gán quận 12 xa quận 1 gấp 11 lần một cách vô nghĩa. Diện tích: số, chuẩn hoá. Tầng: số có thứ tự thật, có thể giữ thô rồi chuẩn hoá, hoặc thêm đặc trưng bậc hai nếu giá không tuyến tính theo tầng. Thang máy: một cột 0/1. Giá: nhãn hồi quy, có thể lấy log nếu lệch phải.",
       "Mỗi cột có cách mã hoá và lý do hợp lý (8 điểm). Giải thích vì sao quận không mã số thứ tự (2 điểm)."),
    ex("van_dung", "code",
       "Sinh dữ liệu phân loại 2 chiều với nhãn thật phụ thuộc x₁² − x₂ (phi tuyến). Dùng perceptron từ bài 7 với ba bộ đặc trưng: thô, cơ sở đa thức bậc 2, bậc 6. Chia 300 điểm thành 200 huấn luyện và 100 validation. Báo lỗi huấn luyện và validation của ba bộ; bộ nào được chọn theo validation? Thêm 15% nhiễu nhãn rồi nhận xét bậc 6 có overfit không (không phải lúc nào cũng có với 200 điểm).",
       "Dùng lại co_so_da_thuc; perceptron giới hạn 50 lượt (dữ liệu nhiễu không hội tụ). Chọn theo lỗi validation thấp nhất.",
       "Bước 1: sinh dữ liệu nhiễu. Bước 2: ba bộ đặc trưng, perceptron 50 lượt. Bước 3: bảng lỗi. Bước 4: assert bậc 1 kém nhất trên validation; in bậc được chọn. Với seed trong lời giải, bậc 6 vẫn tốt nhất trên validation: overfit chưa xuất hiện vì perceptron 50 lượt là một dạng dừng sớm; đổi seed hoặc tăng T để quan sát thêm.",
       "Quy trình tách train và validation đúng (3 điểm). Ba bộ đặc trưng (3 điểm). Bảng lỗi và kết luận chọn (4 điểm).",
       r'''from itertools import combinations_with_replacement
import numpy as np


def co_so_da_thuc(X, bac):
    cot = []
    for b in range(bac + 1):
        for cs in combinations_with_replacement(range(X.shape[1]), b):
            cot.append(np.prod(X[:, list(cs)], axis=1) if cs else np.ones(len(X)))
    return np.column_stack(cot)


def perceptron(Phi, y, T=50):
    w = np.zeros(Phi.shape[1])
    for _ in range(T):
        for xi, yi in zip(Phi, y):
            if yi * (w @ xi) <= 0:
                w = w + yi * xi
    return w


def loi(w, Phi, y):
    return float(np.mean(np.where(Phi @ w > 0, 1, -1) != y))


if __name__ == "__main__":
    rng = np.random.default_rng(11)
    X = rng.random((300, 2)) * 2 - 1
    y = np.where(X[:, 0] ** 2 - X[:, 1] > 0, 1, -1)
    lat = rng.random(300) < 0.15; y[lat] = -y[lat]
    Xtr, ytr, Xva, yva = X[:200], y[:200], X[200:], y[200:]
    bang = {}
    for bac in (1, 2, 6):
        w = perceptron(co_so_da_thuc(Xtr, bac), ytr)
        bang[bac] = (loi(w, co_so_da_thuc(Xtr, bac), ytr), loi(w, co_so_da_thuc(Xva, bac), yva))
        print(f"bậc {bac}: huấn luyện {bang[bac][0]:.3f}, validation {bang[bac][1]:.3f}")
    chon = min(bang, key=lambda b: bang[b][1])
    print("chọn bậc", chon)
    assert bang[1][1] > bang[2][1] and bang[1][1] > bang[6][1]
    print("OK")
'''),
    ex("mo_rong", "code",
       "Chứng minh bằng thực nghiệm rằng thang đo đặc trưng ảnh hưởng tới perceptron: tập dữ liệu tách được với x₁ trong [0, 1] và x₂ trong [0, 1000] (nhãn phụ thuộc cả hai). Đếm số lần cập nhật của perceptron (a) trên dữ liệu thô, (b) sau khi chuẩn hoá từng cột. Lặp 10 lần sinh dữ liệu và báo trung vị số cập nhật; giải thích bằng tỉ số R/γ.",
       "Chuẩn hoá làm R và γ cùng thang nên R/γ thường giảm. Dùng perceptron có offset qua cột 1.",
       "Bước 1: sinh dữ liệu với lề bảo đảm (loại điểm sát biên theo bộ phân loại đã chuẩn hoá). Bước 2: hàm đếm cập nhật với T lớn. Bước 3: so trung vị hai trường hợp; assert trường hợp chuẩn hoá ít cập nhật hơn.",
       "Hai điều kiện thí nghiệm rõ ràng (3 điểm). Lặp và lấy trung vị (3 điểm). Giải thích bằng R/γ (4 điểm).",
       r'''import numpy as np


def sinh(rng, n):
    X = np.column_stack([rng.random(n * 3), rng.random(n * 3) * 1000])
    Z = (X - X.mean(axis=0)) / X.std(axis=0)
    gia_tri = Z[:, 0] + Z[:, 1]
    giu = np.abs(gia_tri) > 0.3
    X, gia_tri = X[giu][:n], gia_tri[giu][:n]
    return X, np.where(gia_tri > 0, 1, -1)


def dem(X, y, T=5000):
    Xb = np.hstack([X, np.ones((len(X), 1))]); w = np.zeros(3); cn = 0
    for _ in range(T):
        sai = False
        for xi, yi in zip(Xb, y):
            if yi * (w @ xi) <= 0:
                w = w + yi * xi; cn += 1; sai = True
        if not sai:
            return cn
    return cn


if __name__ == "__main__":
    rng = np.random.default_rng(12)
    tho, chuan = [], []
    for _ in range(10):
        X, y = sinh(rng, 80)
        tho.append(dem(X, y))
        chuan.append(dem((X - X.mean(axis=0)) / X.std(axis=0), y))
    print(f"trung vị số cập nhật: thô {np.median(tho):.0f}, chuẩn hoá {np.median(chuan):.0f}")
    assert np.median(chuan) < np.median(tho)
    print("OK")
'''),
    ],
    ["Vì sao không mã hoá biến rời rạc bằng số thứ tự?",
     "Dấu hiệu nào cho thấy bộ đặc trưng quá phức tạp?",
     "Chuẩn hoá đặc trưng giúp perceptron thế nào?"]),

lesson("K5", 9, "6.036 Week 4: Hồi quy logistic và gradient descent", 4.5,
    "Xem học máy như bài toán tối ưu: hàm sigmoid, mất mát negative log-likelihood, gradient descent một chiều và nhiều chiều, cài hồi quy logistic bằng gradient descent.",
    ["Mất mát 0-1 không có gradient hữu ích, thay bằng NLL",
     "Sigmoid biến điểm số thành xác suất",
     "Gradient descent: đi ngược gradient với bước η",
     "NLL của logistic là lồi nên GD hội tụ về cực tiểu toàn cục",
     "Regularization thêm λ‖θ‖² để tránh θ lớn vô hạn"],
    oll("logistic_regression", "Week 4: Logistic Regression và Gradient Descent", "Toàn bộ mục Logistic Regression (9 video từ Machine learning as optimization đến a few comments about regularization) và mục Gradient Descent cùng tuần.", "ajjRNuYS_aM"),
    [notes("classification.html", "4: Classification", "Mục 4.3 Linear logistic classifiers và 4.4 Gradient descent for logistic regression",
           "Công thức gradient của NLL để đối chiếu với mã."),
     notes("gradient_descent.html", "3: Gradient Descent", "Mục 3.1 và 3.2",
           "Thuật toán gradient descent một và nhiều chiều với điều kiện dừng.")],
    [("6.036 Week 4 Exercises", OLL + "week4_homework", "Week 4 Exercises, cần đăng nhập")],
    [
    ex("nhan_biet", "tinh_toan",
       "(a) Tính σ(0), σ(2), σ(−2) với σ(z) = 1/(1 + e^(−z)), làm tròn 3 chữ số. (b) Chứng minh σ'(z) = σ(z)(1 − σ(z)). (c) Với một điểm x có nhãn y = 1 và θ·x + θ₀ = 2, tính NLL = −ln σ(2); nếu nhãn là 0 thì NLL = −ln(1 − σ(2)); so sánh. (d) Vì sao nhân θ với số lớn làm NLL giảm trên dữ liệu tách được, và regularization chặn điều đó thế nào?",
       "Đạo hàm: viết σ = (1 + e^(−z))⁻¹ rồi lấy đạo hàm hợp. Khi θ lớn, σ tiến về 0 hoặc 1 nên NLL tiến về 0.",
       "(a) 0,5; 0,881; 0,119. (b) σ' = e^(−z)/(1 + e^(−z))² = σ · (e^(−z)/(1 + e^(−z))) = σ(1 − σ). (c) y=1: −ln 0,881 ≈ 0,127; y=0: −ln 0,119 ≈ 2,127, lớn hơn nhiều vì dự đoán sai hướng. (d) Trên dữ liệu tách được, phóng to θ đẩy mọi σ về đúng 0 hoặc 1 nên NLL giảm mãi, θ không hội tụ; thêm λ‖θ‖² làm mục tiêu tăng khi θ lớn nên có cực tiểu hữu hạn.",
       "(a) đúng (2 điểm). (b) chứng minh đủ (3 điểm). (c) đúng (2 điểm). (d) đúng cả hai vế (3 điểm)."),
    ex("van_dung", "code",
       "Cài gradient descent tổng quát gd(f, grad, x0, eta, eps, max_iter) dừng khi |f(xₜ) − f(xₜ₋₁)| < eps. Thử trên f(x) = (x − 3)² + 1 với eta = 0,1 (hội tụ về 3) và eta = 1,1 (phân kỳ, giá trị tăng; bắt bằng giới hạn lần lặp và kiểm f tăng). Rồi trên hàm hai biến f(x, y) = x² + 10y² với eta = 0,05: hội tụ về (0, 0) nhưng chậm theo trục nào?",
       "Phân kỳ khi eta lớn hơn 2 chia hệ số bậc hai lớn nhất. Trục y có độ cong 10 nên eta phải nhỏ, trục x vì thế đi chậm.",
       "Bước 1: hàm gd trả về điểm cuối và số lần lặp. Bước 2: eta 0,1 hội tụ gần 3; eta 1,1 giá trị f sau 20 bước lớn hơn ban đầu. Bước 3: hàm hai biến hội tụ; so số lần lặp cần để mỗi toạ độ nhỏ hơn 1e-3: trục x cần nhiều lần hơn.",
       "gd đúng với điều kiện dừng (4 điểm). Ca hội tụ và phân kỳ (3 điểm). Nhận xét về trục chậm có số liệu (3 điểm).",
       r'''import numpy as np


def gd(f, grad, x0, eta, eps=1e-10, max_iter=10000):
    x = np.array(x0, dtype=float); fx = f(x); duong = [x.copy()]
    for t in range(1, max_iter + 1):
        x = x - eta * grad(x); duong.append(x.copy())
        fx_moi = f(x)
        if abs(fx_moi - fx) < eps:
            return x, t, duong
        fx = fx_moi
    return x, max_iter, duong


if __name__ == "__main__":
    f1 = lambda x: (x[0] - 3) ** 2 + 1; g1 = lambda x: np.array([2 * (x[0] - 3)])
    x, t, _ = gd(f1, g1, [0.0], 0.1)
    assert abs(x[0] - 3) < 1e-4
    x_pk, _, _ = gd(f1, g1, [0.0], 1.1, max_iter=20)
    assert f1(x_pk) > f1(np.array([0.0]))
    f2 = lambda v: v[0] ** 2 + 10 * v[1] ** 2; g2 = lambda v: np.array([2 * v[0], 20 * v[1]])
    x, t, duong = gd(f2, g2, [5.0, 5.0], 0.05, eps=1e-14)
    assert np.allclose(x, 0, atol=1e-3)
    duong = np.array(duong)
    buoc_x = int(np.argmax(np.abs(duong[:, 0]) < 1e-3)); buoc_y = int(np.argmax(np.abs(duong[:, 1]) < 1e-3))
    print(f"trục x cần {buoc_x} bước, trục y cần {buoc_y} bước")
    assert buoc_x > buoc_y
    print("OK")
'''),
    ex("mo_rong", "code",
       "Cài hồi quy logistic bằng gradient descent trên NLL trung bình có regularization λ‖θ‖² (không phạt θ₀). Viết hàm nll(θ, θ₀, X, y, lam) và gradient giải tích; kiểm gradient bằng sai phân hữu hạn (sai số tương đối dưới 1e-5). Huấn luyện trên dữ liệu 2 chiều nhãn 0/1 với λ = 0 và λ = 0,1; so ‖θ‖ và độ chính xác validation.",
       "Gradient theo θ: (1/n) Σ (σ(zᵢ) − yᵢ) xᵢ + 2λθ; theo θ₀: (1/n) Σ (σ(zᵢ) − yᵢ). Sai phân hữu hạn: (f(θ + h eⱼ) − f(θ − h eⱼ)) / 2h.",
       "Bước 1: sigmoid ổn định số. Bước 2: nll và grad. Bước 3: kiểm gradient tại điểm ngẫu nhiên. Bước 4: GD 2 000 bước, eta 0,5; so sánh ‖θ‖ của hai λ: λ = 0,1 nhỏ hơn; độ chính xác cả hai trên 0,85.",
       "NLL và gradient đúng, qua kiểm sai phân (5 điểm). Huấn luyện hội tụ, độ chính xác (3 điểm). So sánh ‖θ‖ hai mức λ (2 điểm).",
       r'''import numpy as np


def sigmoid(z):
    return np.where(z >= 0, 1 / (1 + np.exp(-z)), np.exp(z) / (1 + np.exp(z)))


def nll(th, th0, X, y, lam):
    z = X @ th + th0
    p = np.clip(sigmoid(z), 1e-12, 1 - 1e-12)
    return float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p)) + lam * th @ th)


def grad(th, th0, X, y, lam):
    d = sigmoid(X @ th + th0) - y
    return X.T @ d / len(X) + 2 * lam * th, float(d.mean())


def kiem_gradient(X, y, lam, rng):
    th = rng.normal(size=2); th0 = rng.normal(); h = 1e-6
    g_th, g_th0 = grad(th, th0, X, y, lam)
    for j in range(2):
        e = np.zeros(2); e[j] = h
        so = (nll(th + e, th0, X, y, lam) - nll(th - e, th0, X, y, lam)) / (2 * h)
        assert abs(so - g_th[j]) / max(abs(so), 1e-8) < 1e-5
    so0 = (nll(th, th0 + h, X, y, lam) - nll(th, th0 - h, X, y, lam)) / (2 * h)
    assert abs(so0 - g_th0) / max(abs(so0), 1e-8) < 1e-5


def huan_luyen(X, y, lam, eta=0.5, buoc=2000):
    th = np.zeros(2); th0 = 0.0
    for _ in range(buoc):
        g, g0 = grad(th, th0, X, y, lam); th -= eta * g; th0 -= eta * g0
    return th, th0


if __name__ == "__main__":
    rng = np.random.default_rng(13)
    X = rng.normal(size=(400, 2)); y = (X[:, 0] + 0.5 * X[:, 1] + 0.3 * rng.normal(size=400) > 0).astype(float)
    kiem_gradient(X[:50], y[:50], 0.1, rng)
    Xtr, ytr, Xva, yva = X[:300], y[:300], X[300:], y[300:]
    chuan = {}
    for lam in (0.0, 0.1):
        th, th0 = huan_luyen(Xtr, ytr, lam)
        acc = np.mean((sigmoid(Xva @ th + th0) > 0.5) == yva)
        chuan[lam] = np.linalg.norm(th)
        print(f"λ={lam}: ‖θ‖={chuan[lam]:.3f}, độ chính xác validation {acc:.3f}")
        assert acc > 0.85
    assert chuan[0.1] < chuan[0.0]
    print("OK")
'''),
    ],
    ["Vì sao không tối ưu trực tiếp lỗi 0-1?",
     "Bước η quá lớn thì gradient descent gặp gì?",
     "Regularization sửa vấn đề gì của hồi quy logistic trên dữ liệu tách được?"]),

lesson("K5", 10, "6.036 Week 4: Lab và Homework về hồi quy logistic", 4,
    "Làm Week 4 Lab và Homework, thực nghiệm ảnh hưởng của bước học, số lần lặp và λ, đọc đường cong mất mát.",
    ["Đường cong mất mát theo số lần lặp cho biết η phù hợp chưa",
     "λ lớn làm underfit, λ nhỏ hoặc bằng 0 dễ overfit",
     "Chọn λ bằng validation, không bằng lỗi huấn luyện",
     "Ngưỡng 0,5 không bắt buộc, thay đổi được theo mục tiêu"],
    hw("week4_homework", 4, "Week 4 Lab và Homework trên Open Learning Library, làm sau bài 9."),
    [notes("classification.html", "4: Classification", "Mục 4.4.1 Convexity of the NLL Loss Function và 4.6 Prediction accuracy and validation",
           "Lý do GD tìm được cực tiểu toàn cục và cách đánh giá.")],
    [("6.036 Week 4 Lab và Homework", OLL + "week4_homework", "Toàn bộ, chấm tự động, cần đăng nhập")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Ba đường cong NLL theo số lần lặp: (A) giảm đều rồi phẳng; (B) tăng dần hoặc dao động mạnh; (C) giảm rất chậm, sau 2 000 bước vẫn dốc. Với mỗi đường, chẩn đoán η và nêu cách sửa. Thêm: nếu NLL huấn luyện giảm đều nhưng NLL validation bắt đầu tăng sau bước 500 thì kết luận gì?",
       "Dao động hay tăng là η quá lớn; chậm là η quá nhỏ. NLL validation tăng khi huấn luyện vẫn giảm là dấu hiệu overfit.",
       "(A) η hợp lý. (B) η quá lớn, giảm η (chia 10) hoặc chuẩn hoá đặc trưng. (C) η quá nhỏ hoặc đặc trưng chưa chuẩn hoá, tăng η hoặc chuẩn hoá. Validation tăng từ bước 500: overfit; dừng sớm quanh bước 500 hoặc tăng λ.",
       "Ba chẩn đoán đúng kèm cách sửa (6 điểm). Kết luận overfit và hai cách xử lý (4 điểm)."),
    ex("van_dung", "code",
       "Dùng hồi quy logistic của bài 9 trên dữ liệu có đặc trưng đa thức bậc 5 (dễ overfit) với 80 điểm huấn luyện và 400 điểm validation. Quét λ trong {0, 1e-4, 1e-3, 1e-2, 1e-1, 1}; với mỗi λ ghi NLL huấn luyện, NLL validation và độ chính xác validation. Chọn λ theo NLL validation nhỏ nhất. Kiểm: NLL huấn luyện tăng theo λ (đơn điệu không giảm) và λ được chọn không phải 0 cũng không phải 1.",
       "Chuẩn hoá các cột đặc trưng đa thức trước khi GD để η dùng chung được. Gradient và NLL như bài 9 nhưng với d chiều.",
       "Bước 1: sinh dữ liệu phi tuyến có nhiễu; cơ sở đa thức bậc 5; chuẩn hoá theo tập huấn luyện. Bước 2: vòng quét λ, GD 1 500 bước. Bước 3: bảng và chọn. Bước 4: assert hai điều kiện.",
       "Quy trình quét λ đúng với validation (4 điểm). Chuẩn hoá đặc trưng theo huấn luyện (2 điểm). Hai kiểm tra và bảng kết quả (4 điểm).",
       r'''from itertools import combinations_with_replacement
import numpy as np


def sigmoid(z):
    return np.where(z >= 0, 1 / (1 + np.exp(-z)), np.exp(z) / (1 + np.exp(z)))


def co_so(X, bac):
    cot = [np.prod(X[:, list(cs)], axis=1) for b in range(1, bac + 1) for cs in combinations_with_replacement(range(X.shape[1]), b)]
    return np.column_stack(cot)


def nll(th, th0, X, y, lam):
    p = np.clip(sigmoid(X @ th + th0), 1e-12, 1 - 1e-12)
    return float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p)) + lam * th @ th)


def huan_luyen(X, y, lam, eta=0.3, buoc=1500):
    th = np.zeros(X.shape[1]); th0 = 0.0
    for _ in range(buoc):
        d = sigmoid(X @ th + th0) - y
        th -= eta * (X.T @ d / len(X) + 2 * lam * th); th0 -= eta * d.mean()
    return th, th0


if __name__ == "__main__":
    rng = np.random.default_rng(14)
    X = rng.random((480, 2)) * 2 - 1
    y = ((X[:, 0] ** 2 + X[:, 1] ** 2 < 0.5) ^ (rng.random(480) < 0.15)).astype(float)
    Ptr, Pva = co_so(X[:80], 5), co_so(X[80:], 5)
    mu, sd = Ptr.mean(axis=0), Ptr.std(axis=0) + 1e-12
    Ptr, Pva = (Ptr - mu) / sd, (Pva - mu) / sd
    ytr, yva = y[:80], y[80:]
    lams = [0, 1e-4, 1e-3, 1e-2, 1e-1, 1]
    bang = []
    for lam in lams:
        th, th0 = huan_luyen(Ptr, ytr, lam)
        bang.append((lam, nll(th, th0, Ptr, ytr, 0), nll(th, th0, Pva, yva, 0), float(np.mean((sigmoid(Pva @ th + th0) > 0.5) == yva))))
        print("λ=%g: NLL tr %.3f, NLL va %.3f, acc va %.3f" % bang[-1])
    tr = [b[1] for b in bang]
    assert all(tr[i] <= tr[i + 1] + 1e-9 for i in range(len(tr) - 1))
    chon = min(bang, key=lambda b: b[2])[0]
    print("chọn λ =", chon)
    assert chon not in (0, 1)
    print("OK")
'''),
    ex("mo_rong", "code",
       "Minh hoạ chọn ngưỡng khác 0,5: huấn luyện hồi quy logistic cho bài toán phát hiện bài nộp đạo văn (lớp dương hiếm 10%). Với ngưỡng 0,5; 0,3; 0,1 tính precision, recall và số bài bị gắn nhầm. Nếu ban tổ chức muốn bỏ sót không quá 10% bài đạo văn (recall ≥ 0,9), ngưỡng nào đạt và phải trả giá bằng bao nhiêu bài gắn nhầm trên 1 000 bài?",
       "Precision = TP/(TP+FP), recall = TP/(TP+FN). Ngưỡng giảm thì recall tăng, precision giảm.",
       "Bước 1: sinh dữ liệu lệch lớp với đặc trưng tách một phần. Bước 2: GD như bài 9. Bước 3: với mỗi ngưỡng tính ma trận nhầm lẫn trên 1 000 điểm kiểm tra. Bước 4: tìm ngưỡng lớn nhất trong danh sách đạt recall ≥ 0,9 và in số FP tương ứng; assert recall tăng khi ngưỡng giảm.",
       "Tính precision và recall đúng (3 điểm). Bảng theo ba ngưỡng (3 điểm). Trả lời câu hỏi nghiệp vụ với số liệu (4 điểm).",
       r'''import numpy as np


def sigmoid(z):
    return np.where(z >= 0, 1 / (1 + np.exp(-z)), np.exp(z) / (1 + np.exp(z)))


def huan_luyen(X, y, eta=0.5, buoc=2000):
    th = np.zeros(X.shape[1]); th0 = 0.0
    for _ in range(buoc):
        d = sigmoid(X @ th + th0) - y
        th -= eta * X.T @ d / len(X); th0 -= eta * d.mean()
    return th, th0


def sinh(rng, n):
    y = (rng.random(n) < 0.1).astype(float)
    X = rng.normal(size=(n, 2)) + y[:, None] * np.array([2.5, 1.5])
    return X, y


if __name__ == "__main__":
    rng = np.random.default_rng(15)
    Xtr, ytr = sinh(rng, 3000); Xte, yte = sinh(rng, 1000)
    th, th0 = huan_luyen(Xtr, ytr)
    p = sigmoid(Xte @ th + th0)
    bang = {}
    for nguong in (0.5, 0.3, 0.1):
        du = p >= nguong
        tp = int(np.sum(du & (yte == 1))); fp = int(np.sum(du & (yte == 0))); fn = int(np.sum(~du & (yte == 1)))
        bang[nguong] = (tp / max(tp + fp, 1), tp / max(tp + fn, 1), fp)
        print(f"ngưỡng {nguong}: precision {bang[nguong][0]:.2f}, recall {bang[nguong][1]:.2f}, gắn nhầm {fp}")
    assert bang[0.1][1] >= bang[0.3][1] >= bang[0.5][1]
    dat = [n for n in (0.5, 0.3, 0.1) if bang[n][1] >= 0.9]
    print("ngưỡng đạt recall ≥ 0,9:", dat, "| gắn nhầm ở ngưỡng cao nhất đạt:", bang[dat[0]][2] if dat else "không có")
    assert dat
    print("OK")
'''),
    ],
    ["Đọc đường cong mất mát để chẩn đoán η thế nào?",
     "λ được chọn bằng tiêu chí nào?",
     "Khi nào nên dùng ngưỡng khác 0,5?"]),

lesson("K5", 11, "6.036 Week 5: Hồi quy tuyến tính, OLS và ridge", 4.5,
    "Giải hồi quy tuyến tính bằng công thức đóng OLS, hiểu vì sao cần ridge khi XᵀX suy biến, và tối ưu cùng mục tiêu bằng gradient descent.",
    ["Mục tiêu bình phương trung bình và nghiệm đóng θ = (XᵀX)⁻¹Xᵀy",
     "XᵀX không khả nghịch khi đặc trưng phụ thuộc tuyến tính hoặc n < d",
     "Ridge: thêm λI làm nghiệm luôn tồn tại và nhỏ hơn",
     "Gradient descent cho cùng kết quả khi hội tụ",
     "Lỗi cấu trúc và lỗi ước lượng"],
    oll("regression", "Week 5: Regression", "Toàn bộ mục Regression: 11 video từ Regression and the ordinary least squares problem đến structural error and estimation error, và các trang ghi chú.", "GYY_VzamnaY"),
    [notes("regression.html", "2: Regression", "Mục 2.3 đến 2.7",
           "Công thức OLS, centering và ridge regression để đối chiếu với mã.")],
    [("6.036 Week 5 Exercises", OLL + "week5_homework", "Week 5 Exercises, cần đăng nhập")],
    [
    ex("nhan_biet", "tinh_toan",
       "Cho ba điểm (x, y): (0, 1), (1, 3), (2, 5) và mô hình y = θx + θ₀. (a) Viết ma trận X (có cột 1) và vector y. (b) Tính XᵀX, Xᵀy và nghiệm OLS bằng tay. (c) Thêm điểm (1, 3) trùng; nghiệm đổi không? (d) Nếu hai đặc trưng là x và 2x thì XᵀX có khả nghịch không, vì sao?",
       "XᵀX là ma trận 2×2 gồm Σx², Σx, n. Nghiệm hệ 2×2 giải tay được.",
       "(a) X = [[0,1],[1,1],[2,1]], y = (1, 3, 5). (b) XᵀX = [[5, 3],[3, 3]], Xᵀy = (13, 9); giải: θ = 2, θ₀ = 1, khớp hoàn toàn. (c) Không đổi vì điểm thêm nằm đúng trên đường (lỗi 0 vẫn đạt). (d) Không: cột 2x bằng 2 lần cột x nên các cột phụ thuộc tuyến tính, XᵀX suy biến; cần ridge hoặc bỏ một cột.",
       "(a) và (b) đúng (6 điểm). (c) đúng có lý do (2 điểm). (d) đúng (2 điểm)."),
    ex("van_dung", "code",
       "Cài ols(X, y) bằng np.linalg.solve (không dùng inv), ridge(X, y, lam) với λI không phạt cột 1, và gd_hoi_quy(X, y, eta, buoc). Trên dữ liệu 200 điểm 3 đặc trưng có nhiễu: (a) OLS và GD cho cùng θ (sai khác dưới 1e-3); (b) tạo cột thứ tư bằng tổng hai cột đầu, OLS bằng solve phải báo lỗi hoặc cho nghiệm bất ổn, còn ridge λ = 0,01 vẫn cho nghiệm hữu hạn; (c) ‖θ‖ của ridge giảm khi λ tăng.",
       "Bắt np.linalg.LinAlgError cho trường hợp suy biến; với float có thể không ném lỗi mà cho số rất lớn, kiểm bằng cond(XᵀX).",
       "Bước 1: ba hàm. Bước 2: dữ liệu và so OLS với GD. Bước 3: cột phụ thuộc: kiểm điều kiện số của XᵀX lớn hơn 1e10 hoặc bắt LinAlgError; ridge hữu hạn. Bước 4: quét λ và assert ‖θ‖ không tăng.",
       "Ba hàm đúng (4 điểm). OLS khớp GD (2 điểm). Xử lý suy biến và ridge (2 điểm). ‖θ‖ theo λ (2 điểm).",
       r'''import numpy as np


def them_1(X):
    return np.hstack([X, np.ones((len(X), 1))])


def ols(X, y):
    Xb = them_1(X)
    return np.linalg.solve(Xb.T @ Xb, Xb.T @ y)


def ridge(X, y, lam):
    Xb = them_1(X); I = np.eye(Xb.shape[1]); I[-1, -1] = 0
    return np.linalg.solve(Xb.T @ Xb + lam * len(X) * I, Xb.T @ y)


def gd_hoi_quy(X, y, eta=0.1, buoc=5000):
    Xb = them_1(X); th = np.zeros(Xb.shape[1])
    for _ in range(buoc):
        th -= eta * 2 * Xb.T @ (Xb @ th - y) / len(X)
    return th


if __name__ == "__main__":
    rng = np.random.default_rng(16)
    X = rng.normal(size=(200, 3)); th_that = np.array([1.5, -2.0, 0.5]); y = X @ th_that + 1 + 0.3 * rng.normal(size=200)
    a, b = ols(X, y), gd_hoi_quy(X, y)
    assert np.allclose(a, b, atol=1e-3) and np.allclose(a[:3], th_that, atol=0.15)
    X4 = np.hstack([X, (X[:, 0] + X[:, 1])[:, None]])
    Xb = them_1(X4)
    suy_bien = False
    try:
        th4 = ols(X4, y); suy_bien = np.linalg.cond(Xb.T @ Xb) > 1e10
    except np.linalg.LinAlgError:
        suy_bien = True
    assert suy_bien
    r = ridge(X4, y, 0.01); assert np.all(np.isfinite(r)) and np.linalg.norm(r) < 10
    chuan = [np.linalg.norm(ridge(X, y, lam)[:3]) for lam in (0, 0.1, 1, 10)]
    assert all(chuan[i] >= chuan[i + 1] - 1e-9 for i in range(3)), chuan
    print("OK")
'''),
    ex("mo_rong", "code",
       "Tách lỗi cấu trúc và lỗi ước lượng: dữ liệu thật y = sin(2πx) + nhiễu chuẩn σ = 0,1 trên [0, 1]. Lớp mô hình: đa thức bậc 1 và bậc 5 (OLS). Với mỗi bậc: (a) lỗi cấu trúc: MSE nhỏ nhất đạt được trên 100 000 điểm (khớp với rất nhiều dữ liệu, gần bằng khớp tốt nhất trong lớp); (b) lỗi ước lượng: MSE kiểm tra của mô hình học từ 20 điểm, trừ đi lỗi cấu trúc, trung bình qua 200 lần lấy mẫu. Bậc nào có lỗi cấu trúc lớn, bậc nào có lỗi ước lượng lớn?",
       "Lỗi cấu trúc do lớp mô hình quá đơn giản; lỗi ước lượng do ít dữ liệu. MSE không thể dưới σ² = 0,01.",
       "Bước 1: hàm sinh và cơ sở đa thức một biến. Bước 2: khớp trên 100 000 điểm, đo MSE trên 100 000 điểm khác: lỗi cấu trúc. Bước 3: lặp 200 lần với 20 điểm, đo MSE kiểm tra, trừ lỗi cấu trúc. Bước 4: bậc 1 lỗi cấu trúc lớn, bậc 5 lỗi ước lượng lớn hơn bậc 1; assert.",
       "Quy trình đo lỗi cấu trúc (3 điểm). Lỗi ước lượng qua lặp (4 điểm). Kết luận đúng hai chiều (3 điểm).",
       r'''import numpy as np


def co_so(x, bac):
    return np.column_stack([x ** k for k in range(bac + 1)])


def sinh(rng, n):
    x = rng.random(n)
    return x, np.sin(2 * np.pi * x) + 0.1 * rng.normal(size=n)


def khop(x, y, bac):
    P = co_so(x, bac)
    return np.linalg.lstsq(P, y, rcond=None)[0]


def mse(th, x, y, bac):
    return float(np.mean((co_so(x, bac) @ th - y) ** 2))


if __name__ == "__main__":
    rng = np.random.default_rng(17)
    xb, yb = sinh(rng, 100_000); xt, yt = sinh(rng, 100_000)
    kq = {}
    for bac in (1, 5):
        cau_truc = mse(khop(xb, yb, bac), xt, yt, bac)
        uoc_luong = np.mean([mse(khop(*sinh(rng, 20), bac), xt, yt, bac) for _ in range(200)]) - cau_truc
        kq[bac] = (cau_truc, uoc_luong)
        print(f"bậc {bac}: lỗi cấu trúc {cau_truc:.4f}, lỗi ước lượng {uoc_luong:.4f}")
    assert kq[1][0] > kq[5][0] and kq[5][1] > kq[1][1] and kq[5][0] >= 0.01 - 1e-3
    print("OK")
'''),
    ],
    ["Khi nào XᵀX không khả nghịch?",
     "Ridge đổi nghiệm OLS theo hướng nào?",
     "Lỗi cấu trúc giảm bằng cách nào, lỗi ước lượng giảm bằng cách nào?"]),

lesson("K5", 12, "6.036 Week 5: Lab và Homework về hồi quy", 4,
    "Làm Week 5 Lab và Homework, cài stochastic gradient descent, chọn λ của ridge bằng cross-validation và dùng mô hình hồi quy trên dữ liệu thật của K3.",
    ["SGD cập nhật theo từng điểm hoặc mini-batch",
     "Bước học giảm dần giúp SGD hội tụ",
     "Chọn λ bằng cross-validation trên tập huấn luyện",
     "Báo cáo MSE và R² trên tập kiểm tra chưa dùng"],
    hw("week5_homework", 5, "Week 5 Lab và Homework trên Open Learning Library, làm sau bài 11."),
    [notes("gradient_descent.html", "3: Gradient Descent", "Mục 3.3 Application to ridge regression và 3.4 Stochastic gradient descent",
           "SGD và điều kiện về bước học giảm dần.")],
    [("6.036 Week 5 Lab và Homework", OLL + "week5_homework", "Toàn bộ, chấm tự động, cần đăng nhập")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Một bước SGD dùng bao nhiêu điểm dữ liệu, so với một bước GD? (b) Vì sao SGD với bước học cố định không hội tụ hẳn mà dao động quanh nghiệm? (c) Điều kiện về dãy bước học ηₜ mà ghi chú nêu để SGD hội tụ là gì (nêu ý, không cần chứng minh)? (d) Với 10 triệu điểm, vì sao SGD hay mini-batch thực tế hơn GD?",
       "Gradient của một điểm là ước lượng không chệch nhưng có nhiễu của gradient toàn tập.",
       "(a) SGD một điểm (mini-batch vài chục), GD toàn bộ n điểm. (b) Gradient từng điểm có nhiễu; bước cố định làm nghiệm nhảy quanh cực tiểu theo nhiễu đó. (c) Σηₜ phân kỳ nhưng Σηₜ² hội tụ, ví dụ ηₜ = c/t. (d) Mỗi bước GD phải quét 10 triệu điểm; SGD cập nhật ngay sau vài điểm, tiến bộ nhanh hơn nhiều trên cùng thời gian tính.",
       "Mỗi câu 2,5 điểm."),
    ex("van_dung", "code",
       "Cài sgd_ridge(X, y, lam, eta0, epoch, batch) với bước học ηₜ = η₀/(1 + t/100) và mini-batch trộn lại mỗi epoch. So với nghiệm đóng của ridge trên 2 000 điểm: sai khác ‖θ_sgd − θ_đóng‖ dưới 0,05 sau 30 epoch với batch 32. Vẽ không cần, nhưng in mục tiêu sau mỗi 10 epoch để thấy giảm.",
       "Gradient của mục tiêu trung bình trên batch: 2 Xᵦᵀ(Xᵦθ − yᵦ)/|B| + 2λθ (không phạt cột 1).",
       "Bước 1: nghiệm đóng để đối chiếu. Bước 2: vòng epoch, hoán vị, cắt batch, cập nhật với ηₜ giảm. Bước 3: in mục tiêu; assert sai khác và mục tiêu cuối nhỏ hơn mục tiêu đầu.",
       "SGD mini-batch đúng (4 điểm). Bước học giảm dần (2 điểm). Khớp nghiệm đóng trong sai số (4 điểm).",
       r'''import numpy as np


def them_1(X):
    return np.hstack([X, np.ones((len(X), 1))])


def ridge_dong(X, y, lam):
    Xb = them_1(X); I = np.eye(Xb.shape[1]); I[-1, -1] = 0
    return np.linalg.solve(Xb.T @ Xb / len(X) + lam * I, Xb.T @ y / len(X))


def muc_tieu(th, Xb, y, lam):
    return float(np.mean((Xb @ th - y) ** 2) + lam * th[:-1] @ th[:-1])


def sgd_ridge(X, y, lam, eta0=0.05, epoch=30, batch=32, rng=None):
    rng = rng or np.random.default_rng(0)
    Xb = them_1(X); th = np.zeros(Xb.shape[1]); mask = np.ones_like(th); mask[-1] = 0; t = 0
    for e in range(epoch):
        for i in range(0, len(X), batch):
            idx = rng.permutation(len(X))[i:i + batch] if i == 0 else idx_all[i:i + batch]
            if i == 0:
                idx_all = rng.permutation(len(X)); idx = idx_all[:batch]
            g = 2 * Xb[idx].T @ (Xb[idx] @ th - y[idx]) / len(idx) + 2 * lam * th * mask
            th -= eta0 / (1 + t / 100) * g; t += 1
        if e % 10 == 9:
            print(f"epoch {e + 1}: mục tiêu {muc_tieu(th, Xb, y, lam):.4f}")
    return th


if __name__ == "__main__":
    rng = np.random.default_rng(18)
    X = rng.normal(size=(2000, 4)); y = X @ np.array([2, -1, 0.5, 3]) + 0.7 + 0.5 * rng.normal(size=2000)
    dong = ridge_dong(X, y, 0.01)
    sgd = sgd_ridge(X, y, 0.01, rng=rng)
    print("sai khác", np.linalg.norm(sgd - dong))
    assert np.linalg.norm(sgd - dong) < 0.05
    print("OK")
'''),
    ex("mo_rong", "code",
       "Áp dụng toàn bộ quy trình cho một bảng dữ liệu nhỏ sinh giả lập theo kiểu dữ liệu K3 (nhiệt độ bất thường theo năm, có xu hướng và nhiễu): chia 80/20 train/test; trên train, chọn λ của ridge với đặc trưng đa thức bậc 3 bằng 5-fold cross-validation từ {0, 1e-3, 1e-2, 1e-1, 1}; huấn luyện lại trên toàn bộ train với λ đã chọn; báo cáo MSE và R² trên test. Kiểm: R² test trên 0,8 và λ chọn ra bằng CV cho MSE test không tệ hơn λ xấu nhất.",
       "R² = 1 − SSE/SST với SST tính quanh trung bình của y test. Chuẩn hoá năm về [0,1] trước khi lấy luỹ thừa.",
       "Bước 1: sinh 100 năm dữ liệu với xu hướng bậc hai nhẹ và nhiễu. Bước 2: hàm cv_chon_lambda. Bước 3: huấn luyện lại và đo. Bước 4: assert.",
       "Tách test trước mọi lựa chọn (3 điểm). CV chọn λ đúng (4 điểm). Báo MSE và R² test (3 điểm).",
       r'''import numpy as np


def co_so(t, bac):
    return np.column_stack([t ** k for k in range(bac + 1)])


def ridge(P, y, lam):
    I = np.eye(P.shape[1]); I[0, 0] = 0
    return np.linalg.solve(P.T @ P / len(P) + lam * I, P.T @ y / len(P))


def mse(th, P, y):
    return float(np.mean((P @ th - y) ** 2))


def cv_chon_lambda(P, y, lams, k, rng):
    folds = np.array_split(rng.permutation(len(P)), k)
    diem = {}
    for lam in lams:
        tong = 0
        for i in range(k):
            va = folds[i]; tr = np.concatenate([folds[j] for j in range(k) if j != i])
            tong += mse(ridge(P[tr], y[tr], lam), P[va], y[va])
        diem[lam] = tong / k
    return min(diem, key=diem.get), diem


if __name__ == "__main__":
    rng = np.random.default_rng(19)
    nam = np.arange(1920, 2020); t = (nam - 1920) / 100
    y = -0.2 + 0.3 * t + 1.1 * t ** 2 + 0.12 * rng.normal(size=len(t))
    idx = rng.permutation(len(t)); tr, te = idx[:80], idx[80:]
    Ptr, Pte = co_so(t[tr], 3), co_so(t[te], 3)
    lams = [0, 1e-3, 1e-2, 1e-1, 1]
    lam, diem = cv_chon_lambda(Ptr, y[tr], lams, 5, rng)
    th = ridge(Ptr, y[tr], lam)
    m = mse(th, Pte, y[te]); r2 = 1 - m * len(te) / np.sum((y[te] - y[te].mean()) ** 2)
    print(f"λ chọn = {lam}, MSE test {m:.4f}, R² test {r2:.3f}")
    xau = max(lams, key=lambda l: mse(ridge(Ptr, y[tr], l), Pte, y[te]))
    assert r2 > 0.8 and m <= mse(ridge(Ptr, y[tr], xau), Pte, y[te])
    print("OK")
'''),
    ],
    ["SGD đổi gì so với GD và được lợi gì?",
     "Vì sao phải tách tập kiểm tra trước khi cross-validation?",
     "R² cho biết gì mà MSE không cho biết?"]),

lesson("K5", 13, "6.036 Week 6: Mạng nơ-ron, phần 1", 4.5,
    "Dựng mạng nơ-ron từ phần tử cơ bản, chọn hàm kích hoạt và hàm mất mát phù hợp đầu ra, và tính gradient bằng lan truyền ngược trên mạng nhỏ.",
    ["Một nơ-ron là hàm tuyến tính rồi qua kích hoạt phi tuyến",
     "Nhiều lớp xếp chồng cho hàm phi tuyến phức tạp",
     "ReLU, sigmoid, tanh, softmax và khi nào dùng",
     "Lan truyền ngược là quy tắc dây chuyền áp dụng từ cuối về đầu",
     "Khởi tạo trọng số ngẫu nhiên nhỏ, không bằng 0"],
    oll("neural_networks", "Week 6: Neural Networks", "Toàn bộ mục Neural Networks: 8 video từ basic element đến output layer activation functions và các trang ghi chú.", "jUcdIVQyXow"),
    [notes("neural_networks.html", "6: Neural Networks", "Mục 6.1 đến 6.5",
           "Ký hiệu và công thức lan truyền ngược đầy đủ để đối chiếu khi cài.")],
    [("6.036 Week 6 Exercises", OLL + "week6_homework", "Week 6 Exercises, cần đăng nhập")],
    [
    ex("nhan_biet", "tinh_toan",
       "Mạng có 2 đầu vào, một lớp ẩn 2 nơ-ron ReLU, một đầu ra sigmoid. Trọng số lớp ẩn W¹ = [[1, −1], [0, 2]] (cột là nơ-ron), b¹ = (0, −1); lớp ra w² = (1, 1), b² = −0,5. Với x = (1, 1): (a) tính tiền kích hoạt và kích hoạt lớp ẩn; (b) tính đầu ra; (c) với nhãn y = 1 và mất mát NLL, tính đạo hàm của mất mát theo b² (dùng σ' = σ(1 − σ) và dạng gọn (σ − y)).",
       "ReLU(z) = max(0, z). Với NLL và sigmoid, dL/dz² = σ(z²) − y.",
       "(a) z¹ = Wᵀx + b = (1·1 + 0·1 + 0, −1·1 + 2·1 − 1) = (1, 0); a¹ = (1, 0). (b) z² = 1·1 + 1·0 − 0,5 = 0,5; σ(0,5) ≈ 0,622. (c) dL/db² = σ(z²) − y ≈ −0,378.",
       "(a) đúng (4 điểm). (b) đúng (3 điểm). (c) đúng dạng gọn (3 điểm)."),
    ex("van_dung", "code",
       "Cài lớp tuyến tính và kích hoạt ReLU, sigmoid, tanh, softmax dưới dạng hàm forward; kiểm: softmax của mỗi hàng cộng bằng 1 và ổn định số với đầu vào lớn (1000); ReLU và sigmoid cho giá trị đúng tại vài điểm; mạng 2 lớp với ma trận đã cho ở bài tập 1 cho đúng 0,622 tại x = (1, 1). Viết thêm forward cho một batch 100 điểm bằng phép nhân ma trận (không vòng lặp).",
       "Softmax ổn định: trừ max theo hàng trước khi exp. Batch: Z = X @ W + b với X kích thước n×d.",
       "Bước 1: các hàm kích hoạt. Bước 2: forward(X, cac_lop) với list (W, b, kich_hoat). Bước 3: assert theo đề.",
       "Kích hoạt đúng và softmax ổn định (4 điểm). Forward theo batch bằng ma trận (3 điểm). Khớp số của bài tập 1 (3 điểm).",
       r'''import numpy as np


def relu(z): return np.maximum(0, z)
def sigmoid(z): return np.where(z >= 0, 1 / (1 + np.exp(-z)), np.exp(z) / (1 + np.exp(z)))
def tanh(z): return np.tanh(z)
def softmax(z):
    e = np.exp(z - z.max(axis=1, keepdims=True)); return e / e.sum(axis=1, keepdims=True)


def forward(X, lop):
    A = X
    for W, b, f in lop:
        A = f(A @ W + b)
    return A


if __name__ == "__main__":
    s = softmax(np.array([[1000.0, 0.0, -1000.0], [1.0, 2.0, 3.0]]))
    assert np.allclose(s.sum(axis=1), 1) and np.all(np.isfinite(s)) and s[0, 0] > 0.999
    assert relu(np.array([-2.0, 0.0, 3.0])).tolist() == [0, 0, 3] and abs(sigmoid(np.array([0.0]))[0] - 0.5) < 1e-12
    W1 = np.array([[1.0, -1.0], [0.0, 2.0]]); b1 = np.array([0.0, -1.0]); W2 = np.array([[1.0], [1.0]]); b2 = np.array([-0.5])
    mang = [(W1, b1, relu), (W2, b2, sigmoid)]
    out = forward(np.array([[1.0, 1.0]]), mang)
    assert abs(out[0, 0] - sigmoid(np.array([0.5]))[0]) < 1e-12 and round(float(out[0, 0]), 3) == 0.622
    X = np.random.default_rng(0).normal(size=(100, 2))
    assert forward(X, mang).shape == (100, 1)
    print("OK")
'''),
    ex("mo_rong", "code",
       "Cài lan truyền ngược cho mạng một lớp ẩn (ReLU) và đầu ra sigmoid với mất mát NLL trung bình trên batch. Trả về gradient theo W¹, b¹, W², b². Kiểm bằng sai phân hữu hạn trên từng phần tử với sai số tương đối dưới 1e-5 (tránh điểm đúng tại gãy của ReLU bằng cách chọn dữ liệu ngẫu nhiên liên tục). Khởi tạo trọng số ngẫu nhiên nhỏ.",
       "Đầu ra: δ² = (σ − y)/n. dW² = A¹ᵀ δ², db² = Σδ². δ¹ = (δ² W²ᵀ) ⊙ 1[z¹ > 0]. dW¹ = Xᵀ δ¹, db¹ = Σδ¹.",
       "Bước 1: forward lưu z¹, a¹, z², a². Bước 2: backward theo công thức. Bước 3: hàm mất mát để kiểm sai phân. Bước 4: lặp qua từng phần tử của 4 tham số, so sánh.",
       "Backward đúng công thức (5 điểm). Kiểm sai phân từng phần tử (4 điểm). Khởi tạo đúng (1 điểm).",
       r'''import numpy as np


def sigmoid(z): return np.where(z >= 0, 1 / (1 + np.exp(-z)), np.exp(z) / (1 + np.exp(z)))


def forward(X, p):
    z1 = X @ p["W1"] + p["b1"]; a1 = np.maximum(0, z1)
    z2 = a1 @ p["W2"] + p["b2"]; a2 = sigmoid(z2)
    return z1, a1, z2, a2


def loss(X, y, p):
    a2 = np.clip(forward(X, p)[3], 1e-12, 1 - 1e-12)
    return float(-np.mean(y * np.log(a2) + (1 - y) * np.log(1 - a2)))


def backward(X, y, p):
    z1, a1, z2, a2 = forward(X, p); n = len(X)
    d2 = (a2 - y) / n
    g = {"W2": a1.T @ d2, "b2": d2.sum(axis=0)}
    d1 = (d2 @ p["W2"].T) * (z1 > 0)
    g["W1"] = X.T @ d1; g["b1"] = d1.sum(axis=0)
    return g


if __name__ == "__main__":
    rng = np.random.default_rng(20)
    p = {"W1": 0.1 * rng.normal(size=(3, 4)), "b1": 0.1 * rng.normal(size=4), "W2": 0.1 * rng.normal(size=(4, 1)), "b2": 0.1 * rng.normal(size=1)}
    X = rng.normal(size=(20, 3)); y = (rng.random((20, 1)) < 0.5).astype(float)
    g = backward(X, y, p); h = 1e-6; so_kiem = 0
    for ten, M in p.items():
        for idx in np.ndindex(M.shape):
            goc = M[idx]
            M[idx] = goc + h; lp = loss(X, y, p); M[idx] = goc - h; lm = loss(X, y, p); M[idx] = goc
            so = (lp - lm) / (2 * h)
            assert abs(so - g[ten][idx]) / max(abs(so), 1e-8) < 1e-5, (ten, idx, so, g[ten][idx])
            so_kiem += 1
    print(f"đã kiểm {so_kiem} phần tử gradient")
    print("OK")
'''),
    ],
    ["Vì sao cần hàm kích hoạt phi tuyến giữa các lớp?",
     "Lớp đầu ra dùng kích hoạt nào cho phân loại nhiều lớp?",
     "Lan truyền ngược dựa trên quy tắc nào của giải tích?"]),

lesson("K5", 14, "6.036 Week 6: Lab và Homework về mạng nơ-ron", 4,
    "Làm Week 6 Lab và Homework, huấn luyện mạng một lớp ẩn bằng gradient descent trên XOR và trên dữ liệu vòng tròn, quan sát ảnh hưởng của số nơ-ron ẩn và khởi tạo.",
    ["Mạng một lớp ẩn giải được XOR mà không cần đặc trưng tay",
     "Khởi tạo toàn 0 làm các nơ-ron ẩn giống hệt nhau",
     "Số nơ-ron ẩn tăng thì khớp tốt hơn nhưng dễ overfit",
     "Theo dõi mất mát huấn luyện và validation mỗi epoch"],
    hw("week6_homework", 6, "Week 6 Lab và Homework trên Open Learning Library, làm sau bài 13."),
    [notes("neural_networks.html", "6: Neural Networks", "Mục 6.6 Training",
           "Vòng lặp huấn luyện và cách theo dõi.")],
    [("6.036 Week 6 Lab và Homework", OLL + "week6_homework", "Toàn bộ, chấm tự động, cần đăng nhập")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Vì sao khởi tạo mọi trọng số bằng 0 khiến mạng một lớp ẩn không học được gì hơn một nơ-ron? (b) Mạng có 1 nơ-ron ẩn có giải được XOR không? 2 nơ-ron thì sao? (c) Mất mát huấn luyện giảm về gần 0 nhưng validation tăng: nên đổi gì trong ba thứ: số nơ-ron ẩn, số epoch, λ? (d) Vì sao dùng NLL với sigmoid thay vì MSE cho phân loại?",
       "Đối xứng: các nơ-ron ẩn nhận cùng gradient nên luôn bằng nhau. XOR cần ít nhất 2 nơ-ron ẩn.",
       "(a) Mọi nơ-ron ẩn tính cùng giá trị và nhận cùng gradient, nên mãi giống nhau; mạng tương đương một nơ-ron. (b) 1 nơ-ron ẩn: không, vì đầu ra là hàm đơn điệu của một tổ hợp tuyến tính; 2 nơ-ron ReLU: được. (c) Giảm số nơ-ron ẩn, dừng sớm, hoặc tăng λ; cả ba đều hợp lệ. (d) NLL cho gradient (σ − y) không bị triệt tiêu khi σ bão hoà, và là mất mát đúng với mô hình xác suất Bernoulli.",
       "Mỗi câu 2,5 điểm."),
    ex("van_dung", "code",
       "Huấn luyện mạng một lớp ẩn ReLU (dùng backward của bài 13) trên XOR với 2, 4 nơ-ron ẩn, GD toàn tập, η = 0,5, 3 000 bước, khởi tạo ngẫu nhiên nhỏ; chạy 5 seed. Báo số seed đạt độ chính xác 100% cho mỗi kích thước. Rồi chứng minh khởi tạo 0 thất bại: độ chính xác dừng ở 50% hoặc 75% với mọi seed.",
       "XOR chỉ 4 điểm nên đôi khi mắc kẹt ở cực tiểu cục bộ với 2 nơ-ron; 4 nơ-ron ổn hơn. Khởi tạo 0 cho W¹ bằng 0 và b¹ bằng 0.",
       "Bước 1: hàm huan_luyen(X, y, h, seed, khoi_tao_0). Bước 2: vòng seed và h. Bước 3: assert 4 nơ-ron đạt ≥ 4/5 seed; khởi tạo 0 không seed nào đạt 100%.",
       "Vòng huấn luyện đúng (4 điểm). Thí nghiệm theo kích thước và seed (3 điểm). Thí nghiệm khởi tạo 0 (3 điểm).",
       r'''import numpy as np


def sigmoid(z): return np.where(z >= 0, 1 / (1 + np.exp(-z)), np.exp(z) / (1 + np.exp(z)))


def forward(X, p):
    z1 = X @ p["W1"] + p["b1"]; a1 = np.maximum(0, z1); a2 = sigmoid(a1 @ p["W2"] + p["b2"]); return z1, a1, a2


def buoc(X, y, p, eta):
    z1, a1, a2 = forward(X, p); n = len(X); d2 = (a2 - y) / n
    d1 = (d2 @ p["W2"].T) * (z1 > 0)
    p["W2"] -= eta * a1.T @ d2; p["b2"] -= eta * d2.sum(axis=0)
    p["W1"] -= eta * X.T @ d1; p["b1"] -= eta * d1.sum(axis=0)


def huan_luyen(X, y, h, seed, khoi_tao_0=False, eta=0.5, so_buoc=3000):
    rng = np.random.default_rng(seed); s = 0.0 if khoi_tao_0 else 0.5
    p = {"W1": s * rng.normal(size=(2, h)), "b1": np.zeros(h), "W2": s * rng.normal(size=(h, 1)), "b2": np.zeros(1)}
    for _ in range(so_buoc):
        buoc(X, y, p, eta)
    return float(np.mean((forward(X, p)[2] > 0.5) == y))


if __name__ == "__main__":
    X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float); y = np.array([[0], [1], [1], [0]], dtype=float)
    for h in (2, 4):
        dat = sum(huan_luyen(X, y, h, s) == 1.0 for s in range(5))
        print(f"{h} nơ-ron ẩn: {dat}/5 seed đạt 100%")
        if h == 4:
            assert dat >= 4
    dat0 = sum(huan_luyen(X, y, 4, s, khoi_tao_0=True) == 1.0 for s in range(5))
    print(f"khởi tạo 0: {dat0}/5 seed đạt 100%")
    assert dat0 == 0
    print("OK")
'''),
    ex("mo_rong", "code",
       "Trên dữ liệu vòng tròn có 10% nhiễu nhãn (300 huấn luyện, 1 000 validation), huấn luyện mạng một lớp ẩn với h = 2, 8, 64 nơ-ron trong 2 000 bước, ghi NLL huấn luyện và validation mỗi 200 bước. Báo h nào có NLL validation thấp nhất, và với h = 64 cho biết bước nào NLL validation nhỏ nhất (điểm dừng sớm). Kiểm: NLL huấn luyện của h = 64 thấp nhất trong ba; điểm dừng sớm của h = 64 nhỏ hơn 2 000 hoặc bằng nếu chưa overfit, in rõ.",
       "Dùng cùng mã huấn luyện, thêm ghi nhận NLL ở các mốc. NLL dùng clip để tránh log 0.",
       "Bước 1: sinh dữ liệu. Bước 2: hàm huấn luyện trả về lịch sử (bước, NLL tr, NLL va). Bước 3: so sánh và in. Bước 4: assert theo đề.",
       "Ghi lịch sử hai mất mát (3 điểm). So ba kích thước (3 điểm). Xác định điểm dừng sớm và nhận xét (4 điểm).",
       r'''import numpy as np


def sigmoid(z): return np.where(z >= 0, 1 / (1 + np.exp(-z)), np.exp(z) / (1 + np.exp(z)))


def nll(a, y):
    a = np.clip(a, 1e-9, 1 - 1e-9); return float(-np.mean(y * np.log(a) + (1 - y) * np.log(1 - a)))


def sinh(rng, n):
    X = rng.random((n, 2)) * 2 - 1
    y = ((X ** 2).sum(axis=1) < 0.6).astype(float)
    lat = rng.random(n) < 0.1; y[lat] = 1 - y[lat]
    return X, y[:, None]


def huan_luyen(Xtr, ytr, Xva, yva, h, seed=0, eta=0.5, so_buoc=2000):
    rng = np.random.default_rng(seed)
    p = {"W1": rng.normal(size=(2, h)) / np.sqrt(2), "b1": np.zeros(h), "W2": rng.normal(size=(h, 1)) / np.sqrt(h), "b2": np.zeros(1)}
    lich_su = []
    for t in range(1, so_buoc + 1):
        z1 = Xtr @ p["W1"] + p["b1"]; a1 = np.maximum(0, z1); a2 = sigmoid(a1 @ p["W2"] + p["b2"])
        d2 = (a2 - ytr) / len(Xtr); d1 = (d2 @ p["W2"].T) * (z1 > 0)
        p["W2"] -= eta * a1.T @ d2; p["b2"] -= eta * d2.sum(axis=0); p["W1"] -= eta * Xtr.T @ d1; p["b1"] -= eta * d1.sum(axis=0)
        if t % 200 == 0:
            va = sigmoid(np.maximum(0, Xva @ p["W1"] + p["b1"]) @ p["W2"] + p["b2"])
            lich_su.append((t, nll(a2, ytr), nll(va, yva)))
    return lich_su


if __name__ == "__main__":
    rng = np.random.default_rng(21)
    Xtr, ytr = sinh(rng, 300); Xva, yva = sinh(rng, 1000)
    kq = {h: huan_luyen(Xtr, ytr, Xva, yva, h) for h in (2, 8, 64)}
    for h, ls in kq.items():
        print(f"h={h}: NLL tr cuối {ls[-1][1]:.3f}, NLL va nhỏ nhất {min(l[2] for l in ls):.3f} tại bước {min(ls, key=lambda l: l[2])[0]}")
    tot_nhat = min(kq, key=lambda h: min(l[2] for l in kq[h]))
    print("h tốt nhất theo validation:", tot_nhat)
    assert kq[64][-1][1] <= min(kq[2][-1][1], kq[8][-1][1])
    dung_som = min(kq[64], key=lambda l: l[2])[0]
    print("điểm dừng sớm của h=64:", dung_som, "(chưa overfit trong 2000 bước)" if dung_som == 2000 else "")
    print("OK")
'''),
    ],
    ["Vì sao khởi tạo trọng số bằng 0 là sai?",
     "Dừng sớm dựa vào đường cong nào?",
     "Số nơ-ron ẩn ảnh hưởng gì tới hai loại lỗi?"]),
]
