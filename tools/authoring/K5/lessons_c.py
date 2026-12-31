from common import lesson, ex, fr, src
from lessons_a import oll, hw, notes, OLL, OPENED

MLCC = "https://developers.google.com/machine-learning/crash-course/"
PMLCC = "Google for Developers, Machine Learning Crash Course"


def mlcc(slug, title, part, note=""):
    return src(f"ML Crash Course: {title}", PMLCC, MLCC + slug, part,
               OPENED + ": module đọc được toàn bộ không cần tài khoản; có bài kiểm tra Test your knowledge chấm ngay trên trang. " + note)


LESSONS = [
lesson("K5", 15, "6.036 Week 7: Làm cho mạng nơ-ron chạy được", 4.5,
    "Huấn luyện mạng ổn định hơn bằng mini-batch, bước học thích nghi (momentum, Adadelta, Adam), và regularization (weight decay, dừng sớm, dropout, batch normalization).",
    ["Mini-batch cân bằng giữa nhiễu của SGD và chi phí của GD",
     "Momentum và running average làm mượt hướng đi",
     "Adam kết hợp momentum và tỉ lệ theo độ lớn gradient",
     "Weight decay tương đương ridge cho mạng",
     "Dropout và batch normalization là regularization theo cấu trúc"],
    oll("neural_networks_2", "Week 7: Making NN's Work", "Toàn bộ mục Making NN's Work: 10 video từ brief review of layers and backprop đến regularization by batch normalization.", "S4l7XuMVxwA"),
    [notes("neural_network_appendix.html", "Appendix B: Optimizing Neural Networks", "Mục B.1 Momentum and adaptive learning rates (running averages, momentum, Adadelta, Adam)",
           "Công thức đầy đủ của các bộ tối ưu để cài."),
     notes("neural_networks.html", "6: Neural Networks", "Mục 6.7 và 6.8",
           "Batches, adaptive learning rates và ba kiểu regularization.")],
    [("6.036 Week 7 Exercises", OLL + "week7_homework", "Week 7 Exercises, cần đăng nhập")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Momentum với hệ số 0,9 nhớ gradient của khoảng bao nhiêu bước gần nhất (giải thích bằng running average)? (b) Adam dùng hai running average của gì, và vì sao cần hiệu chỉnh chệch ở các bước đầu? (c) Weight decay λ‖W‖² ảnh hưởng gradient thế nào? (d) Dropout tắt nơ-ron lúc huấn luyện; lúc dự đoán làm gì để kết quả nhất quán?",
       "Running average với hệ số γ có thời gian nhớ hiệu dụng khoảng 1/(1 − γ) bước.",
       "(a) Khoảng 10 bước, vì 1/(1 − 0,9) = 10. (b) Trung bình của gradient (momentum) và của bình phương gradient (tỉ lệ bước); các trung bình khởi tạo 0 nên bị kéo về 0 ở đầu, chia cho (1 − βᵗ) để sửa. (c) Thêm 2λW vào gradient, mỗi bước kéo W về 0 một tỉ lệ nhỏ. (d) Không tắt nơ-ron nữa và nhân đầu ra với xác suất giữ (hoặc chia trong lúc huấn luyện, inverted dropout).",
       "Mỗi câu 2,5 điểm."),
    ex("van_dung", "code",
       "Cài ba bộ tối ưu dưới dạng hàm cập nhật cùng giao diện: sgd, momentum (γ = 0,9), adam (β₁ = 0,9, β₂ = 0,999, ε = 1e-8, có hiệu chỉnh chệch). Thử trên hàm bậc hai lệch f(x, y) = x² + 50y² từ (5, 5) với 300 bước: so khoảng cách tới nghiệm sau 300 bước với η = 0,01 cho sgd và momentum, η = 0,1 cho adam. Adam và momentum phải tới gần hơn sgd.",
       "Momentum: v ← γv + g; θ ← θ − ηv. Adam: m ← β₁m + (1−β₁)g; v ← β₂v + (1−β₂)g²; m̂ = m/(1−β₁ᵗ); v̂ = v/(1−β₂ᵗ); θ ← θ − η m̂/(√v̂ + ε).",
       "Bước 1: ba lớp hoặc closure giữ trạng thái. Bước 2: vòng 300 bước cho mỗi bộ. Bước 3: in khoảng cách, assert.",
       "Ba bộ tối ưu đúng công thức (5 điểm). Hiệu chỉnh chệch của Adam (2 điểm). Thí nghiệm và kết luận (3 điểm).",
       r'''import numpy as np

f = lambda p: p[0] ** 2 + 50 * p[1] ** 2
grad = lambda p: np.array([2 * p[0], 100 * p[1]])


class SGD:
    def __init__(self, eta): self.eta = eta
    def step(self, p, g): return p - self.eta * g


class Momentum:
    def __init__(self, eta, gamma=0.9): self.eta, self.gamma, self.v = eta, gamma, 0
    def step(self, p, g):
        self.v = self.gamma * self.v + g; return p - self.eta * self.v


class Adam:
    def __init__(self, eta, b1=0.9, b2=0.999, eps=1e-8): self.eta, self.b1, self.b2, self.eps, self.m, self.v, self.t = eta, b1, b2, eps, 0, 0, 0
    def step(self, p, g):
        self.t += 1
        self.m = self.b1 * self.m + (1 - self.b1) * g; self.v = self.b2 * self.v + (1 - self.b2) * g ** 2
        m_hat = self.m / (1 - self.b1 ** self.t); v_hat = self.v / (1 - self.b2 ** self.t)
        return p - self.eta * m_hat / (np.sqrt(v_hat) + self.eps)


def chay(opt, buoc=300):
    p = np.array([5.0, 5.0])
    for _ in range(buoc):
        p = opt.step(p, grad(p))
    return float(np.linalg.norm(p))


if __name__ == "__main__":
    kq = {"sgd": chay(SGD(0.01)), "momentum": chay(Momentum(0.01)), "adam": chay(Adam(0.1))}
    print({k: round(v, 4) for k, v in kq.items()})
    assert kq["momentum"] < kq["sgd"] and kq["adam"] < kq["sgd"]
    print("OK")
'''),
    ex("mo_rong", "code",
       "Thêm weight decay và inverted dropout vào mạng một lớp ẩn của bài 14 (dữ liệu vòng tròn nhiễu, h = 64). So ba cấu hình sau 2 000 bước Adam (η = 0,01): không regularization; weight decay λ = 1e-3; dropout p_giữ = 0,8 ở lớp ẩn. Báo NLL validation cuối của mỗi cấu hình; ít nhất một cấu hình regularization phải không tệ hơn cấu hình không regularization quá 0,01, và khoảng cách NLL huấn luyện với validation của nó phải nhỏ hơn.",
       "Inverted dropout: mặt nạ Bernoulli(p_giữ) nhân với a¹ rồi chia p_giữ lúc huấn luyện; lúc đánh giá không dùng mặt nạ. Weight decay cộng 2λW vào gradient của W¹ và W².",
       "Bước 1: hàm huấn luyện với tham số lam và p_giu, Adam cho từng tham số. Bước 2: ba cấu hình. Bước 3: in và assert.",
       "Weight decay đúng (3 điểm). Inverted dropout đúng cả hai pha (4 điểm). So sánh và kết luận (3 điểm).",
       r'''import numpy as np


def sigmoid(z): return np.where(z >= 0, 1 / (1 + np.exp(-z)), np.exp(z) / (1 + np.exp(z)))
def nll(a, y):
    a = np.clip(a, 1e-9, 1 - 1e-9); return float(-np.mean(y * np.log(a) + (1 - y) * np.log(1 - a)))


def sinh(rng, n):
    X = rng.random((n, 2)) * 2 - 1; y = ((X ** 2).sum(axis=1) < 0.6).astype(float)
    lat = rng.random(n) < 0.1; y[lat] = 1 - y[lat]; return X, y[:, None]


def huan_luyen(Xtr, ytr, Xva, yva, h=64, lam=0.0, p_giu=1.0, eta=0.01, buoc=2000, seed=0):
    rng = np.random.default_rng(seed)
    p = {"W1": rng.normal(size=(2, h)) / np.sqrt(2), "b1": np.zeros(h), "W2": rng.normal(size=(h, 1)) / np.sqrt(h), "b2": np.zeros(1)}
    m = {k: np.zeros_like(v) for k, v in p.items()}; v = {k: np.zeros_like(x) for k, x in p.items()}
    for t in range(1, buoc + 1):
        z1 = Xtr @ p["W1"] + p["b1"]; a1 = np.maximum(0, z1)
        mask = (rng.random(a1.shape) < p_giu) / p_giu if p_giu < 1 else 1.0
        a1d = a1 * mask
        a2 = sigmoid(a1d @ p["W2"] + p["b2"])
        d2 = (a2 - ytr) / len(Xtr); d1 = (d2 @ p["W2"].T) * mask * (z1 > 0)
        g = {"W2": a1d.T @ d2 + 2 * lam * p["W2"], "b2": d2.sum(axis=0), "W1": Xtr.T @ d1 + 2 * lam * p["W1"], "b1": d1.sum(axis=0)}
        for k in p:
            m[k] = 0.9 * m[k] + 0.1 * g[k]; v[k] = 0.999 * v[k] + 0.001 * g[k] ** 2
            p[k] -= eta * (m[k] / (1 - 0.9 ** t)) / (np.sqrt(v[k] / (1 - 0.999 ** t)) + 1e-8)
    du = lambda X: sigmoid(np.maximum(0, X @ p["W1"] + p["b1"]) @ p["W2"] + p["b2"])
    return nll(du(Xtr), ytr), nll(du(Xva), yva)


if __name__ == "__main__":
    rng = np.random.default_rng(22)
    Xtr, ytr = sinh(rng, 300); Xva, yva = sinh(rng, 1000)
    kq = {"không": huan_luyen(Xtr, ytr, Xva, yva), "weight decay": huan_luyen(Xtr, ytr, Xva, yva, lam=1e-3), "dropout": huan_luyen(Xtr, ytr, Xva, yva, p_giu=0.8)}
    for k, (tr, va) in kq.items():
        print(f"{k}: NLL tr {tr:.3f}, va {va:.3f}, khoảng cách {va - tr:.3f}")
    tr0, va0 = kq["không"]
    assert any(va <= va0 + 0.01 and (va - tr) < (va0 - tr0) for k, (tr, va) in kq.items() if k != "không")
    print("OK")
'''),
    ],
    ["Adam khác SGD thường ở hai điểm nào?",
     "Weight decay liên hệ với ridge thế nào?",
     "Dropout lúc dự đoán khác lúc huấn luyện ra sao?"]),

lesson("K5", 16, "6.036 Week 7: Homework và tổng kết phần 6.036", 4,
    "Làm Week 7 Homework, so sánh toàn bộ các mô hình đã học trên cùng một bộ dữ liệu, viết bản tóm tắt một trang các công thức chính.",
    ["Cùng dữ liệu, so perceptron, logistic, mạng nơ-ron bằng validation",
     "Mô hình đơn giản trước, phức tạp sau",
     "Ghi lại siêu tham số và seed để lặp lại được",
     "Bản tóm tắt công thức là tài liệu ôn thi"],
    hw("week7_homework", 7, "Week 7 Homework trên Open Learning Library, làm sau bài 15."),
    [notes("nutshell.html", "Appendix C: Supervised learning in a nutshell", "Toàn bộ phụ lục",
           "Bản tóm tắt chính thức để đối chiếu với bản tóm tắt tự viết.")],
    [("6.036 Week 7 Homework", OLL + "week7_homework", "Toàn bộ, chấm tự động, cần đăng nhập")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Viết bản tóm tắt một trang (bằng lời của bạn) gồm: với mỗi mô hình perceptron, hồi quy logistic, hồi quy tuyến tính (OLS, ridge), mạng một lớp ẩn: giả thuyết, hàm mất mát, thuật toán học, siêu tham số, khi nào dùng. Thêm một bảng ba cột: vấn đề (overfit, không hội tụ, lỗi cấu trúc cao) và cách xử lý.",
       "Mỗi mô hình 4 đến 5 dòng. Bảng vấn đề lấy từ các bài 8, 10, 11, 14, 15.",
       "Mẫu dòng: Hồi quy logistic: h = σ(θ·x + θ₀); mất mát NLL + λ‖θ‖²; GD hoặc SGD; siêu tham số η, λ, số bước; dùng khi cần xác suất và biên tuyến tính. Bảng: overfit → thêm dữ liệu, tăng λ, giảm bậc hoặc số nơ-ron, dừng sớm, dropout; không hội tụ → giảm η, chuẩn hoá đặc trưng, đổi sang Adam; lỗi cấu trúc cao → thêm đặc trưng, tăng bậc, thêm lớp ẩn.",
       "Bốn mô hình đủ 5 mục (6 điểm). Bảng vấn đề đúng và đủ ba hàng (3 điểm). Viết bằng lời mình, không chép (1 điểm)."),
    ex("van_dung", "code",
       "Trên một bộ dữ liệu phân loại 2 chiều phi tuyến có nhiễu (600 điểm, chia 400/200), chạy bốn mô hình đã cài: perceptron với đặc trưng bậc 3, hồi quy logistic với đặc trưng bậc 3 và λ chọn từ {1e-3, 1e-2, 1e-1}, mạng một lớp ẩn h = 16 với Adam, và baseline đoán lớp đa số. In bảng độ chính xác validation; mọi mô hình học phải thắng baseline; ghi rõ seed và siêu tham số đã dùng trong một dict in ra.",
       "Dùng lại mã các bài trước; logistic chọn λ trên một phần của tập huấn luyện (tách 300/100) rồi huấn luyện lại trên 400.",
       "Bước 1: dữ liệu. Bước 2: bốn mô hình. Bước 3: bảng và dict cấu hình. Bước 4: assert thắng baseline.",
       "Bốn mô hình chạy đúng quy trình (5 điểm). Chọn λ không dùng validation cuối (2 điểm). Bảng, cấu hình và assert (3 điểm).",
       r'''from itertools import combinations_with_replacement
import numpy as np

SEED = 23


def sigmoid(z): return np.where(z >= 0, 1 / (1 + np.exp(-z)), np.exp(z) / (1 + np.exp(z)))


def co_so(X, bac):
    return np.column_stack([np.prod(X[:, list(cs)], axis=1) if cs else np.ones(len(X)) for b in range(bac + 1) for cs in combinations_with_replacement(range(2), b)])


def perceptron(P, y, T=50):
    w = np.zeros(P.shape[1])
    for _ in range(T):
        for xi, yi in zip(P, y):
            if yi * (w @ xi) <= 0:
                w = w + yi * xi
    return lambda Q: np.where(Q @ w > 0, 1, -1)


def logistic(P, y01, lam, eta=0.3, buoc=1500):
    th = np.zeros(P.shape[1])
    for _ in range(buoc):
        th -= eta * (P.T @ (sigmoid(P @ th) - y01) / len(P) + 2 * lam * th)
    return lambda Q: np.where(sigmoid(Q @ th) > 0.5, 1, -1)


def mang(X, y01, h=16, eta=0.01, buoc=1500):
    rng = np.random.default_rng(SEED)
    p = {"W1": rng.normal(size=(2, h)) / np.sqrt(2), "b1": np.zeros(h), "W2": rng.normal(size=(h, 1)) / np.sqrt(h), "b2": np.zeros(1)}
    m = {k: 0 for k in p}; v = {k: 0 for k in p}; Y = y01[:, None]
    for t in range(1, buoc + 1):
        z1 = X @ p["W1"] + p["b1"]; a1 = np.maximum(0, z1); a2 = sigmoid(a1 @ p["W2"] + p["b2"])
        d2 = (a2 - Y) / len(X); d1 = (d2 @ p["W2"].T) * (z1 > 0)
        g = {"W2": a1.T @ d2, "b2": d2.sum(0), "W1": X.T @ d1, "b1": d1.sum(0)}
        for k in p:
            m[k] = 0.9 * m[k] + 0.1 * g[k]; v[k] = 0.999 * v[k] + 0.001 * g[k] ** 2
            p[k] -= eta * (m[k] / (1 - 0.9 ** t)) / (np.sqrt(v[k] / (1 - 0.999 ** t)) + 1e-8)
    return lambda Q: np.where(sigmoid(np.maximum(0, Q @ p["W1"] + p["b1"]) @ p["W2"] + p["b2"])[:, 0] > 0.5, 1, -1)


if __name__ == "__main__":
    rng = np.random.default_rng(SEED)
    X = rng.random((600, 2)) * 2 - 1; y = np.where(np.sin(3 * X[:, 0]) > X[:, 1], 1, -1)
    lat = rng.random(600) < 0.1; y[lat] = -y[lat]
    Xtr, ytr, Xva, yva = X[:400], y[:400], X[400:], y[400:]
    Ptr, Pva = co_so(Xtr, 3), co_so(Xva, 3); mu, sd = Ptr[:, 1:].mean(0), Ptr[:, 1:].std(0)
    Ptr[:, 1:] = (Ptr[:, 1:] - mu) / sd; Pva[:, 1:] = (Pva[:, 1:] - mu) / sd
    acc = lambda h, Q, t: float(np.mean(h(Q) == t))
    lams = [1e-3, 1e-2, 1e-1]
    lam = max(lams, key=lambda l: acc(logistic(Ptr[:300], (ytr[:300] + 1) / 2, l), Ptr[300:], ytr[300:]))
    bang = {"baseline đa số": float(np.mean(yva == (1 if (ytr == 1).sum() >= 200 else -1))),
            "perceptron bậc 3": acc(perceptron(Ptr, ytr), Pva, yva),
            f"logistic bậc 3 λ={lam}": acc(logistic(Ptr, (ytr + 1) / 2, lam), Pva, yva),
            "mạng h=16": acc(mang(Xtr, (ytr + 1) / 2), Xva, yva)}
    print(bang); print({"seed": SEED, "bac": 3, "lams": lams, "h": 16, "eta_mang": 0.01, "buoc": 1500})
    assert all(v > bang["baseline đa số"] for k, v in bang.items() if k != "baseline đa số")
    print("OK")
'''),
    ex("mo_rong", "ly_thuyet",
       "Đọc Appendix C của course notes và đối chiếu với bản tóm tắt bạn viết ở bài tập 1: liệt kê ba điểm bản của bạn thiếu hoặc sai, sửa lại. Sau đó trả lời: trong hackathon 48 giờ với bộ dữ liệu bảng 5 000 dòng, bạn thử mô hình theo thứ tự nào và dành bao nhiêu thời gian cho mỗi bước (đặc trưng, mô hình, đánh giá, demo)?",
       "Thứ tự hợp lý: baseline, mô hình tuyến tính có regularization, rồi mới mạng; dành nhiều thời gian cho đặc trưng và đánh giá hơn là chỉnh mạng.",
       "Mẫu: thiếu phần phân biệt lỗi cấu trúc và ước lượng; sai công thức gradient ridge; thiếu điều kiện dừng. Kế hoạch: 4 giờ làm sạch và đặc trưng, 2 giờ baseline và logistic với CV, 4 giờ thử mạng hoặc cây (K6, R7), 2 giờ đánh giá và viết lại, phần còn lại cho app K4 và demo K8.",
       "Ba điểm đối chiếu cụ thể (5 điểm). Kế hoạch có thứ tự và thời lượng hợp lý, ưu tiên mô hình đơn giản trước (5 điểm)."),
    ],
    ["Vì sao thử mô hình đơn giản trước?",
     "Siêu tham số nào xuất hiện ở hầu hết mô hình?",
     "Bản tóm tắt cần những mục gì cho mỗi mô hình?"]),

lesson("K5", 17, "ML Crash Course: Linear Regression", 4,
    "Ôn hồi quy tuyến tính theo cách trình bày của Google: mất mát L1, L2, gradient descent, siêu tham số learning rate, batch size, epoch; làm bài tập lập trình của module.",
    ["Mất mát MAE và MSE khác nhau ở cách phạt điểm ngoại lai",
     "Learning rate, batch size và epoch là siêu tham số",
     "Đường cong mất mát hội tụ khi phẳng dần",
     "Bài tập lập trình dùng notebook Colab với Keras"],
    mlcc("linear-regression", "Linear regression", "Toàn bộ module 80 phút: Linear regression, Loss, hai Interactive exercise, Gradient descent, Hyperparameters, Programming exercise, Test your knowledge.",
         "Programming exercise mở bằng Google Colab (cần tài khoản Google để lưu, chạy được không cần lưu). Phần toán đã học ở bài 11, 12; bài này tập trung vào thuật ngữ và thực hành."),
    [notes("regression.html", "2: Regression", "Mục 2.2 và 2.3",
           "Đối chiếu thuật ngữ của Google với ký hiệu 6.036.")],
    [("ML Crash Course: Linear regression, Programming exercise", MLCC + "linear-regression/programming-exercise", "Notebook Colab của module; có đáp án gợi ý trong notebook"),
     ("ML Crash Course: Linear regression, Test your knowledge", MLCC + "linear-regression/test-your-knowledge", "Bài kiểm tra chấm trên trang")],
    [
    ex("nhan_biet", "tinh_toan",
       "Dự đoán và nhãn của 5 chuyến xe: dự đoán (10, 12, 8, 15, 20), nhãn (11, 12, 9, 10, 40). (a) Tính MAE và MSE. (b) Bỏ chuyến cuối (ngoại lai), tính lại; mất mát nào đổi nhiều hơn và vì sao? (c) Nếu đơn vị nhãn là nghìn đồng, đơn vị của MSE và RMSE là gì?",
       "MSE bình phương sai số nên điểm lệch 20 đóng góp 400.",
       "(a) Sai số: 1, 0, 1, 5, 20. MAE = 27/5 = 5,4; MSE = (1 + 0 + 1 + 25 + 400)/5 = 85,4. (b) MAE = 7/4 = 1,75; MSE = 27/4 = 6,75; MSE đổi nhiều hơn (giảm gần 13 lần) vì bình phương khuếch đại ngoại lai. (c) MSE: nghìn đồng bình phương; RMSE: nghìn đồng.",
       "(a) đúng (4 điểm). (b) đúng và giải thích (4 điểm). (c) đúng (2 điểm)."),
    ex("van_dung", "code",
       "Viết hàm huấn luyện hồi quy tuyến tính bằng mini-batch gradient descent nhận learning_rate, batch_size, epochs và trả về lịch sử MSE theo epoch. Trên 1 000 điểm có nhiễu, chạy ba cấu hình: (lr 0,01; batch 32; 30 epoch), (lr 0,3; batch 32; 30 epoch), (lr 0,01; batch 1000; 30 epoch). Nhận xét cấu hình nào hội tụ, cấu hình nào phân kỳ hoặc chậm, bằng số liệu từ lịch sử.",
       "Phân kỳ: MSE epoch cuối lớn hơn epoch đầu hoặc là inf. Chậm: MSE cuối còn lớn hơn nhiều so với nhiễu σ².",
       "Bước 1: hàm huấn luyện trả lịch sử. Bước 2: ba cấu hình. Bước 3: assert cấu hình 1 hội tụ gần σ²; cấu hình 2 phân kỳ hoặc tệ hơn cấu hình 1; cấu hình 3 chậm hơn cấu hình 1 (MSE cuối lớn hơn).",
       "Hàm với ba siêu tham số (4 điểm). Lịch sử MSE theo epoch (2 điểm). Ba nhận xét có số liệu (4 điểm).",
       r'''import numpy as np


def huan_luyen(X, y, learning_rate, batch_size, epochs, seed=0):
    rng = np.random.default_rng(seed); Xb = np.hstack([X, np.ones((len(X), 1))]); th = np.zeros(Xb.shape[1]); ls = []
    for _ in range(epochs):
        idx = rng.permutation(len(X))
        for i in range(0, len(X), batch_size):
            b = idx[i:i + batch_size]
            th -= learning_rate * 2 * Xb[b].T @ (Xb[b] @ th - y[b]) / len(b)
        ls.append(float(np.mean((Xb @ th - y) ** 2)))
    return ls


if __name__ == "__main__":
    rng = np.random.default_rng(24)
    X = rng.normal(size=(1000, 3)) * np.array([1, 3, 0.5]); y = X @ np.array([2, -1, 4]) + 5 + 0.5 * rng.normal(size=1000)
    a = huan_luyen(X, y, 0.01, 32, 30); b = huan_luyen(X, y, 0.3, 32, 30); c = huan_luyen(X, y, 0.01, 1000, 30)
    print(f"lr0.01/b32: {a[-1]:.3f} | lr0.3/b32: {b[-1] if np.isfinite(b[-1]) else 'inf'} | lr0.01/b1000: {c[-1]:.3f}")
    assert a[-1] < 0.4
    assert (not np.isfinite(b[-1])) or b[-1] > a[-1]
    assert c[-1] > a[-1]
    print("OK")
'''),
    ex("mo_rong", "code",
       "So sánh MAE và MSE khi dữ liệu có ngoại lai: 500 điểm hồi quy một biến, thêm 10 điểm ngoại lai với nhãn cộng 50. Khớp đường thẳng bằng (a) OLS (tối ưu MSE) và (b) gradient descent trên MAE (gradient là dấu của sai số). So hệ số góc của hai đường với hệ số thật; đường MAE phải gần hệ số thật hơn.",
       "Gradient của MAE theo θ: (1/n) Σ sign(θ·x + θ₀ − y) x. Dùng η nhỏ và nhiều bước, hoặc giảm dần.",
       "Bước 1: dữ liệu và ngoại lai. Bước 2: OLS bằng lstsq. Bước 3: GD trên MAE 5 000 bước. Bước 4: so |góc − góc thật|.",
       "Hai cách khớp đúng (5 điểm). Ngoại lai được đưa vào đúng cách (2 điểm). So sánh và kết luận về tính bền (3 điểm).",
       r'''import numpy as np

if __name__ == "__main__":
    rng = np.random.default_rng(25)
    x = rng.random(500) * 10; y = 3 * x + 2 + rng.normal(size=500)
    x = np.concatenate([x, rng.random(10) * 10]); y = np.concatenate([y, 3 * x[-10:] + 2 + 50])
    Xb = np.column_stack([x, np.ones_like(x)])
    ols = np.linalg.lstsq(Xb, y, rcond=None)[0]
    th = np.zeros(2)
    for t in range(1, 5001):
        th -= (0.05 / np.sqrt(t)) * Xb.T @ np.sign(Xb @ th - y) / len(y)
    print(f"góc thật 3 | OLS {ols[0]:.3f} | MAE {th[0]:.3f}")
    assert abs(th[0] - 3) < abs(ols[0] - 3)
    print("OK")
'''),
    ],
    ["MAE và MSE phản ứng với ngoại lai khác nhau thế nào?",
     "Ba siêu tham số của gradient descent trong module là gì?",
     "Dấu hiệu learning rate quá lớn trên đường cong mất mát?"]),

lesson("K5", 18, "ML Crash Course: Logistic Regression", 3.5,
    "Ôn hồi quy logistic theo cách trình bày của Google: sigmoid, log loss, regularization và dừng sớm, rồi làm bài kiểm tra của module.",
    ["Sigmoid đưa đầu ra tuyến tính về khoảng (0, 1)",
     "Log loss là tên khác của NLL",
     "Regularization L2 và dừng sớm chống trọng số lớn vô hạn",
     "Đầu ra là xác suất, cần ngưỡng để thành nhãn"],
    mlcc("logistic-regression", "Logistic regression", "Toàn bộ module 35 phút: Calculating a probability, Loss and regularization, Test your knowledge."),
    [notes("classification.html", "4: Classification", "Mục 4.3",
           "Đối chiếu với trình bày của 6.036.")],
    [("ML Crash Course: Logistic regression, Test your knowledge", MLCC + "logistic-regression/test-your-knowledge", "Bài kiểm tra chấm trên trang")],
    [
    ex("nhan_biet", "tinh_toan",
       "Mô hình có z = 0,8·x₁ − 1,2·x₂ + 0,3. (a) Với x = (2, 1) tính xác suất lớp dương. (b) Tìm x₂ để xác suất đúng 0,5 khi x₁ = 2. (c) Log loss của dự đoán 0,9 khi nhãn 1 và khi nhãn 0; dự đoán 0,5 khi nhãn 1. (d) Vì sao log loss của dự đoán 1,0 khi nhãn 0 là vô hạn, và cách thư viện xử lý?",
       "Xác suất 0,5 khi z = 0. Log loss = −[y ln p + (1 − y) ln(1 − p)].",
       "(a) z = 1,6 − 1,2 + 0,3 = 0,7; σ(0,7) ≈ 0,668. (b) 0,8·2 − 1,2x₂ + 0,3 = 0 → x₂ = 1,9/1,2 ≈ 1,583. (c) −ln 0,9 ≈ 0,105; −ln 0,1 ≈ 2,303; −ln 0,5 ≈ 0,693. (d) ln 0 = −∞; thư viện kẹp p vào [ε, 1 − ε].",
       "(a) và (b) đúng (4 điểm). (c) ba giá trị (3 điểm). (d) đúng (3 điểm)."),
    ex("van_dung", "code",
       "Dùng sklearn.linear_model.LogisticRegression trên dữ liệu 2 chiều: (a) với C rất lớn (ít regularization) và C = 0,01, so norm của coef_; (b) chứng minh trên dữ liệu tách được hoàn toàn, norm hệ số tăng khi C tăng (thử C = 1, 100, 10 000); (c) so predict_proba với sigmoid(coef·x + intercept) tự tính, khớp đến 1e-9.",
       "sklearn dùng C = 1/λ. predict_proba trả về cột thứ hai là xác suất lớp 1.",
       "Bước 1: dữ liệu có nhiễu cho (a), dữ liệu tách được cho (b). Bước 2: khớp và so norm. Bước 3: tự tính sigmoid và so.",
       "Hiểu C ngược với λ qua thí nghiệm (4 điểm). Norm tăng trên dữ liệu tách được (3 điểm). Khớp predict_proba với công thức (3 điểm).",
       r'''import numpy as np
from sklearn.linear_model import LogisticRegression

if __name__ == "__main__":
    rng = np.random.default_rng(26)
    X = rng.normal(size=(500, 2)); y = (X[:, 0] + X[:, 1] + 0.5 * rng.normal(size=500) > 0).astype(int)
    n_lon = np.linalg.norm(LogisticRegression(C=1e6).fit(X, y).coef_); n_nho = np.linalg.norm(LogisticRegression(C=0.01).fit(X, y).coef_)
    assert n_nho < n_lon
    y_tach = (X[:, 0] + X[:, 1] > 0).astype(int)
    norms = [np.linalg.norm(LogisticRegression(C=c, max_iter=5000).fit(X, y_tach).coef_) for c in (1, 100, 10000)]
    assert norms[0] < norms[1] < norms[2], norms
    m = LogisticRegression(C=1.0).fit(X, y)
    p_tay = 1 / (1 + np.exp(-(X @ m.coef_[0] + m.intercept_[0])))
    assert np.allclose(p_tay, m.predict_proba(X)[:, 1], atol=1e-9)
    print(f"norm: C lớn {n_lon:.2f}, C nhỏ {n_nho:.2f}; dữ liệu tách được: {[round(n, 1) for n in norms]}")
    print("OK")
'''),
    ex("mo_rong", "code",
       "Cài dừng sớm cho hồi quy logistic bằng GD tự viết trên dữ liệu tách được: theo dõi log loss validation mỗi 50 bước, dừng khi không cải thiện 5 lần liên tiếp, trả về θ tại bước tốt nhất. So với chạy đủ 10 000 bước không dừng: norm θ nhỏ hơn và log loss validation không tệ hơn.",
       "Giữ bản sao θ tốt nhất. Dữ liệu tách được làm log loss huấn luyện giảm mãi nhưng validation có nhiễu sẽ chạm đáy.",
       "Bước 1: dữ liệu tách được ở huấn luyện, validation có 5% nhãn lật. Bước 2: vòng GD với kiểm tra mỗi 50 bước và bộ đếm kiên nhẫn. Bước 3: so hai cách.",
       "Dừng sớm đúng logic kiên nhẫn (5 điểm). Trả về θ tốt nhất, không phải θ cuối (2 điểm). So sánh hai tiêu chí (3 điểm).",
       r'''import numpy as np


def sigmoid(z): return np.where(z >= 0, 1 / (1 + np.exp(-z)), np.exp(z) / (1 + np.exp(z)))
def logloss(th, X, y):
    p = np.clip(sigmoid(X @ th), 1e-12, 1 - 1e-12); return float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p)))


def gd(Xtr, ytr, Xva, yva, buoc=10000, eta=0.5, dung_som=True, kien_nhan=5):
    th = np.zeros(Xtr.shape[1]); tot = (np.inf, th.copy()); xau = 0
    for t in range(1, buoc + 1):
        th -= eta * Xtr.T @ (sigmoid(Xtr @ th) - ytr) / len(Xtr)
        if t % 50 == 0:
            l = logloss(th, Xva, yva)
            if l < tot[0] - 1e-6:
                tot = (l, th.copy()); xau = 0
            else:
                xau += 1
                if dung_som and xau >= kien_nhan:
                    return tot[1], t
    return (tot[1] if dung_som else th), buoc


if __name__ == "__main__":
    rng = np.random.default_rng(27)
    X = np.hstack([rng.normal(size=(600, 2)), np.ones((600, 1))]); y = (X[:, 0] + X[:, 1] > 0).astype(float)
    Xtr, ytr = X[:300], y[:300]; Xva, yva = X[300:], y[300:].copy()
    lat = rng.random(300) < 0.05; yva[lat] = 1 - yva[lat]
    th_ds, t_ds = gd(Xtr, ytr, Xva, yva); th_full, _ = gd(Xtr, ytr, Xva, yva, dung_som=False)
    print(f"dừng sớm tại bước {t_ds}: ‖θ‖={np.linalg.norm(th_ds):.2f}, logloss va {logloss(th_ds, Xva, yva):.3f} | đủ bước: ‖θ‖={np.linalg.norm(th_full):.2f}, logloss va {logloss(th_full, Xva, yva):.3f}")
    assert np.linalg.norm(th_ds) < np.linalg.norm(th_full) and logloss(th_ds, Xva, yva) <= logloss(th_full, Xva, yva) + 1e-9
    print("OK")
'''),
    ],
    ["Log loss và NLL liên hệ thế nào?",
     "Trong sklearn, C lớn nghĩa là gì?",
     "Dừng sớm dựa vào tập nào?"]),

lesson("K5", 19, "ML Crash Course: Classification, ma trận nhầm lẫn, ROC và AUC", 4,
    "Chọn ngưỡng và đọc các chỉ số phân loại: accuracy, precision, recall, F1, ROC, AUC, prediction bias; mở rộng sang nhiều lớp.",
    ["Ma trận nhầm lẫn: TP, FP, FN, TN theo một ngưỡng",
     "Accuracy gây hiểu nhầm khi lớp lệch",
     "Precision và recall đánh đổi theo ngưỡng",
     "ROC vẽ TPR theo FPR, AUC không phụ thuộc ngưỡng",
     "Prediction bias so trung bình dự đoán với tỉ lệ nhãn"],
    mlcc("classification", "Classification", "Toàn bộ module 70 phút: Thresholds and the confusion matrix, Accuracy recall precision, ROC and AUC, Prediction bias, Multi-class classification, Programming exercise, Test your knowledge."),
    [fr("scikit-learn docs: Metrics and scoring, Classification metrics", "https://scikit-learn.org/stable/modules/model_evaluation.html#classification-metrics",
        "Mục Confusion matrix, Precision recall and F-measures, Receiver operating characteristic",
        "Hàm có sẵn để đối chiếu với kết quả tự tính.")],
    [("ML Crash Course: Classification, Programming exercise", MLCC + "classification/programming-exercise", "Notebook Colab của module"),
     ("ML Crash Course: Classification, Test your knowledge", MLCC + "classification/test-your-knowledge", "Bài kiểm tra chấm trên trang")],
    [
    ex("nhan_biet", "tinh_toan",
       "Bộ lọc bài nộp vi phạm trên 1 000 bài, trong đó 50 bài vi phạm thật. Mô hình gắn cờ 60 bài, trong đó 40 bài vi phạm thật. (a) Lập ma trận nhầm lẫn. (b) Tính accuracy, precision, recall, F1. (c) Mô hình luôn trả không vi phạm có accuracy bao nhiêu; kết luận gì về accuracy? (d) Nếu hạ ngưỡng để gắn cờ 120 bài trong đó 48 vi phạm thật, precision và recall đổi thế nào?",
       "TP = 40, FP = 20, FN = 10, TN = 930. F1 là trung bình điều hoà của precision và recall.",
       "(a) TP 40, FP 20, FN 10, TN 930. (b) Accuracy 970/1000 = 0,97; precision 40/60 ≈ 0,667; recall 40/50 = 0,8; F1 = 2·0,667·0,8/(1,467) ≈ 0,727. (c) 950/1000 = 0,95, gần bằng mô hình thật; accuracy vô dụng khi lớp lệch. (d) Precision 48/120 = 0,4 giảm, recall 48/50 = 0,96 tăng.",
       "(a) và (b) đúng (5 điểm). (c) kết luận đúng (2 điểm). (d) đúng chiều và số (3 điểm)."),
    ex("van_dung", "code",
       "Viết ma_tran_nham_lan(y, p, nguong), precision_recall_f1(y, p, nguong) và roc_auc(y, p) bằng numpy (ROC bằng cách quét mọi ngưỡng là các điểm số duy nhất; AUC bằng quy tắc hình thang). So với sklearn.metrics trên dữ liệu ngẫu nhiên 2 000 điểm: khớp đến 1e-9. Thêm hàm prediction_bias(y, p) = mean(p) − mean(y).",
       "FPR = FP/(FP+TN), TPR = TP/(TP+FN). Sắp điểm số giảm dần, thêm điểm (0,0) và (1,1).",
       "Bước 1: ba hàm. Bước 2: điểm số ngẫu nhiên tương quan với nhãn. Bước 3: so với confusion_matrix, precision_score, recall_score, f1_score, roc_auc_score.",
       "Ma trận và ba chỉ số đúng (3 điểm). ROC và AUC hình thang đúng (5 điểm). Prediction bias (2 điểm).",
       r'''import numpy as np
from sklearn.metrics import confusion_matrix, f1_score, precision_score, recall_score, roc_auc_score


def ma_tran_nham_lan(y, p, nguong):
    d = p >= nguong
    return {"TP": int(np.sum(d & (y == 1))), "FP": int(np.sum(d & (y == 0))), "FN": int(np.sum(~d & (y == 1))), "TN": int(np.sum(~d & (y == 0)))}


def precision_recall_f1(y, p, nguong):
    m = ma_tran_nham_lan(y, p, nguong)
    pr = m["TP"] / max(m["TP"] + m["FP"], 1); rc = m["TP"] / max(m["TP"] + m["FN"], 1)
    return pr, rc, (2 * pr * rc / (pr + rc) if pr + rc else 0.0)


def roc_auc(y, p):
    nguongs = np.concatenate([[np.inf], np.unique(p)[::-1]])
    P, N = (y == 1).sum(), (y == 0).sum(); fpr, tpr = [], []
    for t in nguongs:
        d = p >= t; tpr.append(np.sum(d & (y == 1)) / P); fpr.append(np.sum(d & (y == 0)) / N)
    fpr, tpr = np.array(fpr), np.array(tpr)
    return fpr, tpr, float(np.sum((fpr[1:] - fpr[:-1]) * (tpr[1:] + tpr[:-1]) / 2))


def prediction_bias(y, p):
    return float(p.mean() - y.mean())


if __name__ == "__main__":
    rng = np.random.default_rng(28)
    y = (rng.random(2000) < 0.3).astype(int); p = np.clip(0.3 * y + 0.3 + 0.25 * rng.normal(size=2000), 0, 1)
    m = ma_tran_nham_lan(y, p, 0.5); cm = confusion_matrix(y, p >= 0.5)
    assert (m["TN"], m["FP"], m["FN"], m["TP"]) == tuple(cm.ravel())
    pr, rc, f1 = precision_recall_f1(y, p, 0.5)
    assert abs(pr - precision_score(y, p >= 0.5)) < 1e-9 and abs(rc - recall_score(y, p >= 0.5)) < 1e-9 and abs(f1 - f1_score(y, p >= 0.5)) < 1e-9
    _, _, auc = roc_auc(y, p)
    assert abs(auc - roc_auc_score(y, p)) < 1e-9, (auc, roc_auc_score(y, p))
    print(f"precision {pr:.3f}, recall {rc:.3f}, F1 {f1:.3f}, AUC {auc:.3f}, bias {prediction_bias(y, p):+.3f}")
    print("OK")
'''),
    ex("mo_rong", "code",
       "Phân loại nhiều lớp theo kiểu one-vs-rest: với 3 lớp, huấn luyện 3 bộ logistic (sklearn) mỗi bộ phân biệt một lớp với phần còn lại, dự đoán lớp có điểm số cao nhất. So độ chính xác với LogisticRegression đa lớp của sklearn trên cùng dữ liệu; tính ma trận nhầm lẫn 3×3 và chỉ ra cặp lớp hay nhầm nhất.",
       "decision_function của mỗi bộ cho điểm số; argmax theo cột. Cặp nhầm nhất là ô ngoài đường chéo lớn nhất.",
       "Bước 1: dữ liệu 3 cụm chồng lấn. Bước 2: ba bộ OvR tự ghép. Bước 3: so với mô hình đa lớp. Bước 4: ma trận và cặp nhầm.",
       "OvR tự ghép đúng (4 điểm). So sánh với đa lớp sklearn, chênh dưới 0,03 (3 điểm). Ma trận 3×3 và cặp nhầm (3 điểm).",
       r'''import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import confusion_matrix

if __name__ == "__main__":
    rng = np.random.default_rng(29)
    tam = np.array([[0, 0], [2.5, 0], [1.2, 2.0]])
    X = np.vstack([tam[k] + rng.normal(size=(300, 2)) for k in range(3)]); y = np.repeat([0, 1, 2], 300)
    idx = rng.permutation(900); tr, te = idx[:600], idx[600:]
    diem = np.column_stack([LogisticRegression().fit(X[tr], (y[tr] == k).astype(int)).decision_function(X[te]) for k in range(3)])
    du_ovr = diem.argmax(axis=1)
    du_da = LogisticRegression().fit(X[tr], y[tr]).predict(X[te])
    acc_ovr, acc_da = np.mean(du_ovr == y[te]), np.mean(du_da == y[te])
    cm = confusion_matrix(y[te], du_ovr)
    off = cm.copy(); np.fill_diagonal(off, 0); i, j = np.unravel_index(off.argmax(), off.shape)
    print(f"OvR {acc_ovr:.3f}, đa lớp sklearn {acc_da:.3f}; nhầm nhiều nhất: lớp {i} bị đoán thành {j} ({off[i, j]} lần)")
    print(cm)
    assert abs(acc_ovr - acc_da) < 0.03
    print("OK")
'''),
    ],
    ["Khi nào accuracy gây hiểu nhầm?",
     "AUC đo điều gì mà không cần ngưỡng?",
     "One-vs-rest dự đoán lớp bằng cách nào?"]),

lesson("K5", 20, "ML Crash Course: Làm việc với dữ liệu số", 4,
    "Chuẩn bị đặc trưng số: vector đặc trưng, chuẩn hoá (linear scaling, Z-score, log, clipping), binning, làm sạch dữ liệu, và đánh giá chất lượng đặc trưng.",
    ["Mô hình chỉ nhìn thấy vector đặc trưng, không nhìn dữ liệu thô",
     "Bốn cách chuẩn hoá: scaling tuyến tính, Z-score, log, clipping",
     "Binning biến số thành nhóm khi quan hệ không tuyến tính",
     "Làm sạch: thiếu, trùng, sai nhãn, ngoại lai",
     "Đặc trưng tốt: có nghĩa, xuất hiện đủ, ổn định theo thời gian"],
    mlcc("numerical-data", "Working with numerical data", "Toàn bộ module 85 phút: feature vectors, First steps, Programming exercises, Normalization, Binning, Scrubbing, Qualities of good numerical features, Polynomial transforms, Test your knowledge."),
    [fr("pandas docs: Working with missing data", "https://pandas.pydata.org/docs/user_guide/missing_data.html", "Mục Calculations with missing data và Filling missing values",
        "Công cụ cho bước làm sạch trong bài tập.")],
    [("ML Crash Course: Working with numerical data, Programming exercises", MLCC + "numerical-data/programming-exercises", "Hai notebook Colab của module"),
     ("ML Crash Course: Working with numerical data, Test your knowledge", MLCC + "numerical-data/test-your-knowledge", "Bài kiểm tra chấm trên trang")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Với mỗi đặc trưng, chọn cách chuẩn hoá và giải thích: (a) tuổi sinh viên 17 đến 30, phân bố gần đều; (b) số lượt xem video, từ 0 tới hàng triệu, đa số dưới 1 000; (c) điểm thi 0 đến 10 với vài giá trị nhập sai 100; (d) nhiệt độ ngày, phân bố gần chuẩn. Nêu một trường hợp binning hợp hơn chuẩn hoá.",
       "Phân bố lệch mạnh (power law) thì log; có vài giá trị sai cực lớn thì clipping; gần chuẩn thì Z-score; đều trong khoảng rõ thì scaling tuyến tính.",
       "(a) Scaling tuyến tính về [0, 1] hoặc [−1, 1]. (b) Log scaling vì phân bố đuôi dài. (c) Clipping về 10 (hoặc coi là lỗi nhập và sửa) rồi scaling. (d) Z-score. Binning: vĩ độ của nhà khi dự đoán giá, vì quan hệ với giá không tuyến tính theo vĩ độ.",
       "Bốn lựa chọn đúng kèm lý do (8 điểm). Ví dụ binning hợp lý (2 điểm)."),
    ex("van_dung", "code",
       "Viết bốn hàm chuẩn hoá: scaling_tuyen_tinh(x, lo, hi), z_score(x, mu, sigma), log_scaling(x), clipping(x, lo, hi), mỗi hàm học tham số từ tập huấn luyện khi cần. Tạo DataFrame 1 000 hàng với các cột tuổi, lượt xem (lognormal), điểm (có 1% giá trị 100), nhiệt độ; áp đúng cách của bài tập 1; kiểm: lượt xem sau log có độ lệch (skew) nhỏ hơn trước rõ rệt; điểm sau clipping tối đa 10; Z-score của nhiệt độ huấn luyện có trung bình 0.",
       "Skew tính bằng pandas Series.skew(). log1p để tránh log 0.",
       "Bước 1: bốn hàm. Bước 2: DataFrame giả lập. Bước 3: áp và assert.",
       "Bốn hàm đúng (4 điểm). Tham số học từ huấn luyện (2 điểm). Ba kiểm tra (4 điểm).",
       r'''import numpy as np
import pandas as pd


def scaling_tuyen_tinh(x, lo, hi): return (x - lo) / (hi - lo)
def z_score(x, mu, sigma): return (x - mu) / sigma
def log_scaling(x): return np.log1p(x)
def clipping(x, lo, hi): return np.clip(x, lo, hi)


if __name__ == "__main__":
    rng = np.random.default_rng(30)
    df = pd.DataFrame({"tuoi": rng.integers(17, 31, 1000), "luot_xem": rng.lognormal(5, 2, 1000).round(),
                       "diem": rng.uniform(0, 10, 1000).round(1), "nhiet_do": rng.normal(27, 4, 1000)})
    df.loc[rng.choice(1000, 10, replace=False), "diem"] = 100
    tr = df.iloc[:800]; mu, sd = tr["nhiet_do"].mean(), tr["nhiet_do"].std()
    ra = pd.DataFrame({"tuoi": scaling_tuyen_tinh(df["tuoi"], 17, 30), "luot_xem": log_scaling(df["luot_xem"]),
                       "diem": scaling_tuyen_tinh(clipping(df["diem"], 0, 10), 0, 10), "nhiet_do": z_score(df["nhiet_do"], mu, sd)})
    assert ra["luot_xem"].skew() < df["luot_xem"].skew() / 5
    assert clipping(df["diem"], 0, 10).max() == 10 and ra["diem"].max() == 1
    assert abs(ra["nhiet_do"].iloc[:800].mean()) < 1e-9
    print(f"skew lượt xem: trước {df['luot_xem'].skew():.1f}, sau log {ra['luot_xem'].skew():.2f}")
    print("OK")
'''),
    ex("mo_rong", "code",
       "Viết hàm lam_sach(df) cho bảng điểm thi: xoá hàng trùng hoàn toàn, đánh dấu và loại hàng có điểm ngoài [0, 10], điền điểm thiếu bằng trung vị của cùng môn (học từ tập huấn luyện), báo cáo số hàng bị loại theo từng lý do. Rồi viết hàm binning_diem chia điểm thành các bin 2 điểm một và trả về one-hot. Kiểm trên bảng có 3 hàng trùng, 2 hàng điểm 15, 5 hàng thiếu.",
       "groupby('mon')['diem'].median() trên tập huấn luyện rồi map. pd.cut với bins [0,2,4,6,8,10] và include_lowest.",
       "Bước 1: tạo bảng có lỗi. Bước 2: lam_sach trả về (df_sach, bao_cao). Bước 3: binning_diem. Bước 4: assert số hàng và báo cáo.",
       "Ba bước làm sạch đúng thứ tự (4 điểm). Trung vị học từ huấn luyện (2 điểm). Báo cáo số loại theo lý do và binning one-hot (4 điểm).",
       r'''import numpy as np
import pandas as pd


def lam_sach(df, trung_vi_theo_mon):
    bao_cao = {}
    n0 = len(df); df = df.drop_duplicates(); bao_cao["trung"] = n0 - len(df)
    ngoai = (df["diem"] < 0) | (df["diem"] > 10)
    bao_cao["ngoai_khoang"] = int(ngoai.sum()); df = df[~ngoai].copy()
    thieu = df["diem"].isna(); bao_cao["dien_thieu"] = int(thieu.sum())
    df.loc[thieu, "diem"] = df.loc[thieu, "mon"].map(trung_vi_theo_mon)
    return df.reset_index(drop=True), bao_cao


def binning_diem(diem):
    bins = pd.cut(diem, bins=[0, 2, 4, 6, 8, 10], include_lowest=True, labels=["0-2", "2-4", "4-6", "6-8", "8-10"])
    return pd.get_dummies(bins, dtype=int)


if __name__ == "__main__":
    rng = np.random.default_rng(31)
    df = pd.DataFrame({"ma_sv": np.arange(100), "mon": rng.choice(["GT1", "VL1"], 100), "diem": rng.uniform(0, 10, 100).round(1)})
    df.loc[[5, 6, 7, 8, 9], "diem"] = np.nan
    df.loc[[20, 21], "diem"] = 15
    df = pd.concat([df, df.iloc[[0, 1, 2]]], ignore_index=True)
    tv = df.iloc[:80].dropna().query("0 <= diem <= 10").groupby("mon")["diem"].median()
    sach, bc = lam_sach(df, tv)
    assert bc == {"trung": 3, "ngoai_khoang": 2, "dien_thieu": 5} and len(sach) == 98 and sach["diem"].isna().sum() == 0
    oh = binning_diem(sach["diem"])
    assert oh.shape == (98, 5) and (oh.sum(axis=1) == 1).all()
    print(bc); print("OK")
'''),
    ],
    ["Log scaling hợp với phân bố nào?",
     "Khi nào binning tốt hơn giữ số thô?",
     "Ba loại lỗi dữ liệu cần làm sạch là gì?"]),

lesson("K5", 21, "ML Crash Course: Làm việc với dữ liệu phân loại", 3.5,
    "Mã hoá đặc trưng phân loại: từ vựng và one-hot, xử lý từ ngoài từ vựng và từ vựng lớn, feature cross, và làm bài tập feature cross.",
    ["Từ vựng ánh xạ giá trị sang chỉ số, one-hot sang vector thưa",
     "Giá trị hiếm gom vào OOV",
     "Từ vựng lớn thì dùng embedding thay one-hot",
     "Feature cross tạo đặc trưng tích để mô hình tuyến tính học phi tuyến",
     "Một hàng có thể thuộc nhiều nhãn: multi-hot"],
    mlcc("categorical-data", "Working with categorical data", "Toàn bộ module 50 phút: Vocabulary and one-hot encoding, Common issues, Feature crosses, Feature cross exercises, Test your knowledge."),
    [fr("pandas docs: get_dummies", "https://pandas.pydata.org/docs/reference/api/pandas.get_dummies.html", "Tham số columns, dummy_na, dtype",
        "Hàm one-hot sẵn có để đối chiếu với bản tự viết.")],
    [("ML Crash Course: Working with categorical data, Feature cross exercises", MLCC + "categorical-data/feature-cross-exercises", "Bài tập trên trang"),
     ("ML Crash Course: Working with categorical data, Test your knowledge", MLCC + "categorical-data/test-your-knowledge", "Bài kiểm tra chấm trên trang")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Cột quận có 12 giá trị trong huấn luyện; khi dự đoán gặp quận mới thì vector one-hot là gì và cần làm gì lúc xây từ vựng? (b) Cột tên trường có 2 000 giá trị, 1 800 giá trị chỉ xuất hiện 1 lần; nên làm gì? (c) Feature cross giữa quận (12) và loại nhà (4) tạo bao nhiêu đặc trưng, và vì sao hữu ích cho mô hình tuyến tính? (d) Một bài nộp có thể gắn nhiều thẻ (AI, web, mobile); mã hoá thế nào?",
       "OOV là chỉ số dành riêng cho giá trị ngoài từ vựng. Cross cho phép trọng số riêng cho từng cặp.",
       "(a) Toàn 0 nếu không có OOV; nên dành một chỉ số OOV và huấn luyện có vài ví dụ OOV. (b) Gom giá trị hiếm vào OOV hoặc dùng embedding; one-hot 2 000 chiều thưa và không học được gì từ giá trị xuất hiện một lần. (c) 48 đặc trưng; mô hình tuyến tính có thể gán trọng số riêng cho tổ hợp quận và loại nhà, tức học tương tác. (d) Multi-hot: vector độ dài bằng số thẻ, có nhiều số 1.",
       "Mỗi câu 2,5 điểm."),
    ex("van_dung", "code",
       "Viết lớp TuVung với fit(gia_tri, toi_thieu) giữ các giá trị xuất hiện từ toi_thieu lần trở lên, dành chỉ số 0 cho OOV; transform trả về chỉ số; one_hot trả về ma trận. Kiểm: giá trị hiếm và giá trị mới đều về OOV; ma trận one-hot khớp pd.get_dummies trên các giá trị trong từ vựng; multi_hot cho list thẻ.",
       "Đếm bằng collections.Counter. Khi so với get_dummies, so trên cột của các giá trị có trong từ vựng.",
       "Bước 1: lớp TuVung. Bước 2: dữ liệu với vài giá trị hiếm. Bước 3: kiểm ba điều kiện. Bước 4: multi_hot.",
       "Từ vựng với ngưỡng và OOV (4 điểm). One-hot khớp pandas (3 điểm). Multi-hot (3 điểm).",
       r'''from collections import Counter
import numpy as np
import pandas as pd


class TuVung:
    def fit(self, gia_tri, toi_thieu=2):
        dem = Counter(gia_tri)
        self.tu = ["<OOV>"] + sorted(v for v, c in dem.items() if c >= toi_thieu)
        self.chi_so = {v: i for i, v in enumerate(self.tu)}
        return self

    def transform(self, gia_tri):
        return np.array([self.chi_so.get(v, 0) for v in gia_tri])

    def one_hot(self, gia_tri):
        M = np.zeros((len(gia_tri), len(self.tu)), dtype=int); M[np.arange(len(gia_tri)), self.transform(gia_tri)] = 1; return M

    def multi_hot(self, danh_sach):
        M = np.zeros((len(danh_sach), len(self.tu)), dtype=int)
        for r, ds in enumerate(danh_sach):
            for v in ds:
                M[r, self.chi_so.get(v, 0)] = 1
        return M


if __name__ == "__main__":
    quan = ["Hai Bà Trưng"] * 5 + ["Đống Đa"] * 4 + ["Cầu Giấy"] * 3 + ["Sóc Sơn"]
    tv = TuVung().fit(quan, toi_thieu=2)
    assert tv.tu == ["<OOV>", "Cầu Giấy", "Hai Bà Trưng", "Đống Đa"]
    assert tv.transform(["Sóc Sơn", "Hoàn Kiếm", "Đống Đa"]).tolist() == [0, 0, 3]
    trong = [q for q in quan if q != "Sóc Sơn"]
    gd = pd.get_dummies(pd.Series(trong), dtype=int)[["Cầu Giấy", "Hai Bà Trưng", "Đống Đa"]].to_numpy()
    assert np.array_equal(tv.one_hot(trong)[:, 1:], gd)
    the = TuVung().fit(["ai", "ai", "web", "web", "mobile", "mobile", "khac"], toi_thieu=2)
    mh = the.multi_hot([["ai", "web"], ["mobile"], ["khac", "ai"]])
    assert mh.tolist() == [[0, 1, 0, 1], [0, 0, 1, 0], [1, 1, 0, 0]]
    print("OK")
'''),
    ex("mo_rong", "code",
       "Chứng minh lợi ích của feature cross: dữ liệu giá nhà giả lập với quận (3 giá trị) và loại nhà (2 giá trị), trong đó hiệu ứng của loại nhà khác nhau theo quận (tương tác). Khớp hồi quy tuyến tính với (a) one-hot hai cột riêng, (b) thêm one-hot của cross quận×loại. So MSE validation; (b) phải thấp hơn rõ. Sau đó in trọng số cross để chỉ ra cặp nào được cộng thêm nhiều nhất.",
       "Cross bằng cách ghép chuỗi quận + '|' + loại rồi one-hot. Dùng lstsq.",
       "Bước 1: bảng tương tác 3×2 với giá trị khác nhau, cộng nhiễu. Bước 2: hai ma trận đặc trưng. Bước 3: lstsq và MSE validation. Bước 4: assert và in cặp lớn nhất.",
       "Dữ liệu có tương tác thật (2 điểm). Hai mô hình đúng (4 điểm). So sánh và đọc trọng số (4 điểm).",
       r'''import numpy as np
import pandas as pd

if __name__ == "__main__":
    rng = np.random.default_rng(32)
    quan = rng.choice(["A", "B", "C"], 1200); loai = rng.choice(["chung_cu", "nha_dat"], 1200)
    tuong_tac = {("A", "chung_cu"): 30, ("A", "nha_dat"): 60, ("B", "chung_cu"): 45, ("B", "nha_dat"): 40, ("C", "chung_cu"): 20, ("C", "nha_dat"): 80}
    gia = np.array([tuong_tac[(q, l)] for q, l in zip(quan, loai)]) + rng.normal(0, 3, 1200)
    df = pd.DataFrame({"quan": quan, "loai": loai}); df["cross"] = df["quan"] + "|" + df["loai"]
    Xa = pd.get_dummies(df[["quan", "loai"]], dtype=float).to_numpy(); Xa = np.hstack([Xa, np.ones((1200, 1))])
    cross = pd.get_dummies(df["cross"], dtype=float); Xb = np.hstack([Xa, cross.to_numpy()])
    tr, va = slice(0, 900), slice(900, 1200)
    mse = lambda X: float(np.mean((X[va] @ np.linalg.lstsq(X[tr], gia[tr], rcond=None)[0] - gia[va]) ** 2))
    ma, mb = mse(Xa), mse(Xb)
    th_b = np.linalg.lstsq(Xb[tr], gia[tr], rcond=None)[0][Xa.shape[1]:]
    print(f"MSE không cross {ma:.1f}, có cross {mb:.1f}; cặp được cộng nhiều nhất: {cross.columns[np.argmax(th_b)]}")
    assert mb < ma / 3
    print("OK")
'''),
    ],
    ["OOV dùng để làm gì?",
     "Khi nào one-hot không còn phù hợp?",
     "Feature cross giúp mô hình tuyến tính học được gì?"]),
]
