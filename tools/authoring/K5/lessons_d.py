from common import lesson, ex, fr, src
from lessons_a import notes
from lessons_c import mlcc, MLCC

LESSONS = [
lesson("K5", 22, "ML Crash Course: Bộ dữ liệu, tổng quát hoá và overfitting", 4,
    "Đánh giá chất lượng bộ dữ liệu và nhãn, xử lý lớp lệch, chia train/validation/test đúng cách, đọc đường cong mất mát và dùng L2 regularization.",
    ["Nhãn trực tiếp và nhãn gián tiếp, nhãn do người gán",
     "Lớp lệch: downsampling và upweighting",
     "Chia tập theo thời gian khi dữ liệu có thứ tự thời gian",
     "Overfit: mất mát huấn luyện giảm, validation tăng",
     "L2 regularization và learning rate ảnh hưởng đường cong"],
    mlcc("overfitting", "Datasets, generalization, and overfitting", "Toàn bộ module 105 phút: Data characteristics, Labels, Imbalanced datasets, Dividing the original dataset, Transforming data, Generalization, Overfitting, Model complexity, L2 regularization, Interpreting loss curves, Test your knowledge."),
    [notes("regression.html", "2: Regression", "Mục 2.8 Evaluating learning algorithms",
           "Đối chiếu với cách 6.036 trình bày validation và cross-validation.")],
    [("ML Crash Course: Datasets, generalization, and overfitting, Test your knowledge", MLCC + "overfitting/test-your-knowledge", "Bài kiểm tra chấm trên trang")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Dữ liệu là log truy cập web theo ngày trong 2 năm; vì sao chia ngẫu nhiên train/test là sai và nên chia thế nào? (b) Lớp dương 0,5%; nếu downsample lớp âm còn 10% thì phải làm gì với trọng số để xác suất dự đoán không lệch? (c) Mô tả bốn hình dạng đường cong mất mát trong module và chẩn đoán từng hình. (d) Dữ liệu test bị rò vào train qua bước chuẩn hoá; hậu quả gì?",
       "Chia theo thời gian: train là quá khứ, test là tương lai. Upweight lớp âm bằng hệ số 10.",
       "(a) Các ngày gần nhau tương quan, chia ngẫu nhiên cho test quá lạc quan; chia theo mốc thời gian. (b) Upweight các ví dụ âm còn lại với hệ số 10 để tổng trọng số như ban đầu. (c) Dao động mạnh: learning rate lớn hoặc batch quá nhỏ; nhảy đột ngột: dữ liệu lỗi hoặc NaN; test tách khỏi train và tăng: overfit; cả hai cao và phẳng: underfit hoặc learning rate quá nhỏ. (d) Điểm số test quá lạc quan vì tham số chuẩn hoá đã nhìn thấy test; phải fit trên train rồi transform test.",
       "Mỗi câu 2,5 điểm; (c) cần ít nhất ba hình dạng."),
    ex("van_dung", "code",
       "Viết chia_theo_thoi_gian(df, cot_thoi_gian, ti_le) trả về train, validation, test theo thứ tự thời gian, và kiểm rằng mọi mốc thời gian của train nhỏ hơn validation nhỏ hơn test. Rồi cài downsample_upweight(X, y, ti_le_giu_am) trả về X, y, trọng số; kiểm tổng trọng số lớp âm sau bằng số lớp âm trước, và tỉ lệ lớp dương trong tập mới cao hơn.",
       "Sắp theo thời gian rồi cắt theo tỉ lệ. Trọng số của ví dụ âm giữ lại là số âm ban đầu chia số âm giữ lại (xấp xỉ 1/ti_le_giu_am, nhưng khớp đúng tổng khi làm tròn).",
       "Bước 1: hàm chia. Bước 2: hàm downsample với rng. Bước 3: dữ liệu 10 000 hàng, 0,5% dương. Bước 4: assert.",
       "Chia theo thời gian đúng (4 điểm). Downsample và upweight đúng tổng trọng số (4 điểm). Kiểm tỉ lệ (2 điểm).",
       r'''import numpy as np
import pandas as pd


def chia_theo_thoi_gian(df, cot, ti_le=(0.7, 0.15, 0.15)):
    df = df.sort_values(cot).reset_index(drop=True); n = len(df)
    a, b = int(n * ti_le[0]), int(n * (ti_le[0] + ti_le[1]))
    return df.iloc[:a], df.iloc[a:b], df.iloc[b:]


def downsample_upweight(X, y, ti_le_giu_am, rng):
    am = np.where(y == 0)[0]; duong = np.where(y == 1)[0]
    giu = rng.choice(am, int(len(am) * ti_le_giu_am), replace=False)
    idx = np.concatenate([duong, giu]); w = np.where(y[idx] == 0, len(am) / len(giu), 1.0)
    return X[idx], y[idx], w


if __name__ == "__main__":
    rng = np.random.default_rng(33)
    df = pd.DataFrame({"ngay": pd.date_range("2025-01-01", periods=730, freq="D")[rng.permutation(730)], "x": rng.normal(size=730)})
    tr, va, te = chia_theo_thoi_gian(df, "ngay")
    assert tr["ngay"].max() < va["ngay"].min() < va["ngay"].max() < te["ngay"].min() and len(tr) == 510
    X = rng.normal(size=(10000, 3)); y = (rng.random(10000) < 0.005).astype(int)
    X2, y2, w = downsample_upweight(X, y, 0.1, rng)
    assert abs(w[y2 == 0].sum() - (y == 0).sum()) < 1e-6 and y2.mean() > y.mean() * 5
    print(f"tỉ lệ dương: trước {y.mean():.4f}, sau {y2.mean():.4f}; tổng trọng số âm {w[y2 == 0].sum():.0f}")
    print("OK")
'''),
    ex("mo_rong", "code",
       "Tái hiện bốn đường cong mất mát của module bằng hồi quy logistic GD tự viết trên đặc trưng đa thức bậc 8: (1) learning rate quá lớn gây dao động; (2) một batch chứa NaN gây nhảy đột ngột (mô phỏng bằng cách chèn NaN và xem mất mát thành NaN); (3) overfit với λ = 0: validation tăng trong khi train giảm; (4) cùng cấu hình với λ = 0,01 thì khoảng cách train với validation nhỏ hơn. Kiểm từng hiện tượng bằng số liệu.",
       "Dao động: đếm số lần mất mát tăng so với bước trước lớn hơn 30% số bước. NaN lan truyền ra mọi tham số.",
       "Bước 1: dữ liệu nhỏ (60 điểm) nhiễu, cơ sở bậc 8 chuẩn hoá. Bước 2: hàm huấn luyện ghi lịch sử train và validation. Bước 3: bốn cấu hình và assert.",
       "Bốn hiện tượng tái hiện được (6 điểm). Tiêu chí kiểm định lượng (3 điểm). Mã gọn, dùng chung một hàm (1 điểm).",
       r'''from itertools import combinations_with_replacement
import numpy as np


def sigmoid(z): return np.where(z >= 0, 1 / (1 + np.exp(-z)), np.exp(z) / (1 + np.exp(z)))
def ll(th, X, y):
    p = np.clip(sigmoid(X @ th), 1e-12, 1 - 1e-12); return float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p)))


def co_so(X, bac):
    return np.column_stack([np.prod(X[:, list(cs)], axis=1) for b in range(1, bac + 1) for cs in combinations_with_replacement(range(2), b)])


def huan_luyen(Xtr, ytr, Xva, yva, eta, lam, buoc=1500, nan_tai=None):
    th = np.zeros(Xtr.shape[1]); ls = []
    for t in range(buoc):
        X = Xtr.copy()
        if nan_tai is not None and t == nan_tai:
            X[0, 0] = np.nan
        th -= eta * (X.T @ (sigmoid(X @ th) - ytr) / len(X) + 2 * lam * th)
        ls.append((ll(th, Xtr, ytr), ll(th, Xva, yva)))
    return np.array(ls)


if __name__ == "__main__":
    rng = np.random.default_rng(34)
    X = rng.random((460, 2)) * 2 - 1; y = ((X[:, 0] ** 2 + X[:, 1] ** 2 < 0.5) ^ (rng.random(460) < 0.2)).astype(float)
    Ptr, Pva = co_so(X[:60], 8), co_so(X[60:], 8); mu, sd = Ptr.mean(0), Ptr.std(0) + 1e-12
    Ptr, Pva = np.hstack([(Ptr - mu) / sd, np.ones((60, 1))]), np.hstack([(Pva - mu) / sd, np.ones((400, 1))])
    ytr, yva = y[:60], y[60:]
    dao_dong = huan_luyen(Ptr, ytr, Pva, yva, eta=30.0, lam=0)[:, 0]
    assert np.mean(np.diff(dao_dong) > 0) > 0.3, "learning rate lớn phải gây dao động"
    nan = huan_luyen(Ptr, ytr, Pva, yva, eta=0.3, lam=0, nan_tai=200)
    assert np.isfinite(nan[199, 0]) and np.isnan(nan[200:, 0]).all(), "NaN phải lan từ bước 200"
    over = huan_luyen(Ptr, ytr, Pva, yva, eta=0.3, lam=0)
    assert over[-1, 0] < over[100, 0] and over[-1, 1] > over[:, 1].min() + 0.02, "λ=0 phải overfit"
    reg = huan_luyen(Ptr, ytr, Pva, yva, eta=0.3, lam=0.01)
    assert (reg[-1, 1] - reg[-1, 0]) < (over[-1, 1] - over[-1, 0]), "λ>0 phải thu hẹp khoảng cách"
    print(f"overfit: train {over[-1,0]:.3f}, va {over[-1,1]:.3f} | λ=0.01: train {reg[-1,0]:.3f}, va {reg[-1,1]:.3f}")
    print("OK")
'''),
    ],
    ["Khi nào phải chia tập theo thời gian?",
     "Downsample xong vì sao phải upweight?",
     "Đường cong validation tách khỏi train nói lên điều gì?"]),

lesson("K5", 23, "ML Crash Course: Neural Networks và phân loại nhiều lớp", 4.5,
    "Ôn mạng nơ-ron theo cách trình bày của Google, làm bài tập tương tác, dùng softmax cho nhiều lớp, và huấn luyện bằng sklearn MLPClassifier để so với mạng tự viết.",
    ["Lớp ẩn và hàm kích hoạt tạo phi tuyến",
     "Backpropagation: gradient biến mất, bùng nổ, ReLU chết",
     "Softmax cho một nhãn trong nhiều lớp, sigmoid cho multi-label",
     "MLPClassifier của sklearn và các siêu tham số chính"],
    mlcc("neural-networks", "Neural networks", "Toàn bộ module 75 phút: Nodes and hidden layers, Activation functions, Training using backpropagation, Interactive exercises, Multi-class classification, Test your knowledge."),
    [fr("scikit-learn docs: Neural network models (supervised)", "https://scikit-learn.org/stable/modules/neural_networks_supervised.html",
        "Mục Classification và Tips on Practical Use",
        "MLPClassifier dùng trong bài tập; mục Tips nói về chuẩn hoá đầu vào và chọn alpha.")],
    [("ML Crash Course: Neural networks, Interactive exercises", MLCC + "neural-networks/interactive-exercises", "Bài tập tương tác trên trang"),
     ("ML Crash Course: Neural networks, Test your knowledge", MLCC + "neural-networks/test-your-knowledge", "Bài kiểm tra chấm trên trang")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Vì sao gradient có thể biến mất ở mạng sâu dùng sigmoid và ReLU giúp gì? (b) ReLU chết là gì và cách giảm? (c) Bài toán gán một bài nộp vào đúng một trong 5 hạng mục dùng softmax hay 5 sigmoid? Bài toán gắn nhiều thẻ thì sao? (d) Trong softmax, nếu cộng cùng một hằng số vào mọi logit thì xác suất đổi không? Hệ quả cho ổn định số?",
       "Đạo hàm sigmoid tối đa 0,25; nhân nhiều lớp thì tiến về 0. Softmax bất biến với dịch chuyển.",
       "(a) Đạo hàm sigmoid ≤ 0,25, qua nhiều lớp tích nhỏ dần; ReLU có đạo hàm 1 khi dương nên không co. (b) Nơ-ron có tiền kích hoạt luôn âm nên gradient 0 mãi; giảm learning rate, dùng leaky ReLU, khởi tạo tốt. (c) Một trong 5: softmax; nhiều thẻ: 5 sigmoid độc lập. (d) Không đổi; nên trừ max logit trước khi exp để tránh tràn số.",
       "Mỗi câu 2,5 điểm."),
    ex("van_dung", "code",
       "Cài softmax và cross-entropy nhiều lớp với gradient (logits − one_hot)/n, kiểm gradient bằng sai phân hữu hạn trên một lớp tuyến tính softmax (multinomial logistic regression) cho 3 lớp. Huấn luyện bằng GD trên dữ liệu 3 cụm, độ chính xác trên 0,85; so với LogisticRegression đa lớp của sklearn chênh dưới 0,03.",
       "Cross-entropy trung bình: −mean(log p[đúng]). Gradient theo W: Xᵀ(P − Y)/n, theo b: mean(P − Y).",
       "Bước 1: softmax ổn định, loss, grad. Bước 2: kiểm sai phân vài phần tử. Bước 3: GD 1 000 bước. Bước 4: so sánh.",
       "Softmax và cross-entropy đúng (3 điểm). Gradient qua kiểm sai phân (4 điểm). Huấn luyện và so sánh (3 điểm).",
       r'''import numpy as np
from sklearn.linear_model import LogisticRegression


def softmax(Z):
    E = np.exp(Z - Z.max(axis=1, keepdims=True)); return E / E.sum(axis=1, keepdims=True)


def loss(W, b, X, Y):
    P = softmax(X @ W + b); return float(-np.mean(np.log(np.clip(P[np.arange(len(X)), Y.argmax(1)], 1e-12, None))))


def grad(W, b, X, Y):
    D = (softmax(X @ W + b) - Y) / len(X); return X.T @ D, D.sum(axis=0)


if __name__ == "__main__":
    rng = np.random.default_rng(35)
    tam = np.array([[0, 0], [3, 0], [1.5, 2.5]])
    X = np.vstack([tam[k] + rng.normal(size=(300, 2)) for k in range(3)]); y = np.repeat([0, 1, 2], 300); Y = np.eye(3)[y]
    W = 0.1 * rng.normal(size=(2, 3)); b = np.zeros(3); gW, gb = grad(W, b, X[:40], Y[:40]); h = 1e-6
    for (i, j) in [(0, 0), (1, 2), (0, 1)]:
        W[i, j] += h; lp = loss(W, b, X[:40], Y[:40]); W[i, j] -= 2 * h; lm = loss(W, b, X[:40], Y[:40]); W[i, j] += h
        assert abs((lp - lm) / (2 * h) - gW[i, j]) < 1e-6
    idx = rng.permutation(900); tr, te = idx[:600], idx[600:]
    W = np.zeros((2, 3)); b = np.zeros(3)
    for _ in range(1000):
        gW, gb = grad(W, b, X[tr], Y[tr]); W -= 0.5 * gW; b -= 0.5 * gb
    acc = np.mean(softmax(X[te] @ W + b).argmax(1) == y[te])
    acc_sk = np.mean(LogisticRegression().fit(X[tr], y[tr]).predict(X[te]) == y[te])
    print(f"softmax tự viết {acc:.3f}, sklearn {acc_sk:.3f}")
    assert acc > 0.85 and abs(acc - acc_sk) < 0.03
    print("OK")
'''),
    ex("mo_rong", "code",
       "Dùng sklearn MLPClassifier trên dữ liệu hình xoắn ốc 3 lớp (sinh bằng công thức). So (a) không chuẩn hoá đầu vào với có chuẩn hoá (StandardScaler fit trên train); (b) hidden_layer_sizes (8,), (32,), (32, 32); (c) alpha 1e-4 và 1e-1. Báo độ chính xác test từng cấu hình; cấu hình tốt nhất phải trên 0,9; giải thích một dòng vì sao mô hình tuyến tính không làm được bài này.",
       "Xoắn ốc: r = t, góc = 4t + 2πk/3, thêm nhiễu nhỏ. max_iter đủ lớn (2000) và random_state cố định.",
       "Bước 1: sinh xoắn ốc. Bước 2: pipeline scaler và MLP. Bước 3: vòng cấu hình. Bước 4: assert và in.",
       "Dữ liệu xoắn ốc đúng (2 điểm). Lưới cấu hình với pipeline chuẩn hoá đúng cách (5 điểm). Báo cáo và giải thích (3 điểm).",
       r'''import warnings
import numpy as np
from sklearn.exceptions import ConvergenceWarning
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

warnings.filterwarnings("ignore", category=ConvergenceWarning)


def xoan_oc(rng, n_moi_lop=300):
    X, y = [], []
    for k in range(3):
        t = np.linspace(0.2, 1, n_moi_lop); goc = 4 * t + 2 * np.pi * k / 3 + 0.15 * rng.normal(size=n_moi_lop)
        X.append(np.column_stack([t * np.cos(goc), t * np.sin(goc)]) * np.array([1, 50])); y += [k] * n_moi_lop
    return np.vstack(X), np.array(y)


if __name__ == "__main__":
    rng = np.random.default_rng(36)
    X, y = xoan_oc(rng); idx = rng.permutation(len(X)); tr, te = idx[:600], idx[600:]
    kq = {}
    for chuan in (False, True):
        for hl in ((8,), (32,), (32, 32)):
            for alpha in (1e-4, 1e-1):
                mlp = MLPClassifier(hidden_layer_sizes=hl, alpha=alpha, max_iter=2000, random_state=0)
                m = make_pipeline(StandardScaler(), mlp) if chuan else mlp
                kq[(chuan, hl, alpha)] = float(np.mean(m.fit(X[tr], y[tr]).predict(X[te]) == y[te]))
    tot = max(kq, key=kq.get)
    for k, v in sorted(kq.items(), key=lambda kv: -kv[1])[:5]:
        print(k, round(v, 3))
    tuyen_tinh = np.mean(LogisticRegression(max_iter=2000).fit(X[tr], y[tr]).predict(X[te]) == y[te])
    print(f"tốt nhất {tot}: {kq[tot]:.3f}; tuyến tính {tuyen_tinh:.3f} (biên giữa các lớp cong nên siêu phẳng không tách được)")
    assert kq[tot] > 0.9 and kq[tot] > tuyen_tinh + 0.2
    print("OK")
'''),
    ],
    ["Vì sao ReLU phổ biến hơn sigmoid ở lớp ẩn?",
     "Softmax và nhiều sigmoid dùng cho hai kiểu bài toán nào?",
     "Vì sao phải chuẩn hoá đầu vào cho MLP?"]),

lesson("K5", 24, "ML Crash Course: Embeddings", 3.5,
    "Hiểu embedding là biểu diễn dày đặc học được của dữ liệu phân loại, đo khoảng cách trong không gian embedding, và học một embedding nhỏ bằng phân rã ma trận.",
    ["One-hot thưa và không mang nghĩa, embedding dày và có khoảng cách",
     "Khoảng cách cosine và Euclid giữa embedding",
     "Embedding học cùng mạng hoặc từ phân rã ma trận",
     "Số chiều embedding là siêu tham số"],
    mlcc("embeddings", "Embeddings", "Toàn bộ module 45 phút: Embedding space and static embeddings, Interactive exercises, Obtaining embeddings, Test your knowledge."),
    [notes("representation.html", "8: Representation Learning", "Phần mở đầu chương",
           "Cách 6.390 đặt embedding trong bức tranh học biểu diễn.")],
    [("ML Crash Course: Embeddings, Interactive exercises", MLCC + "embeddings/interactive-exercises", "Bài tập tương tác trên trang"),
     ("ML Crash Course: Embeddings, Test your knowledge", MLCC + "embeddings/test-your-knowledge", "Bài kiểm tra chấm trên trang")],
    [
    ex("nhan_biet", "tinh_toan",
       "Ba embedding 3 chiều: phở (0,9; 0,1; 0,2), bún chả (0,8; 0,2; 0,3), ô tô (0,1; 0,9; 0,7). (a) Tính độ tương tự cosine giữa phở và bún chả, phở và ô tô. (b) Tính khoảng cách Euclid tương ứng. (c) Nếu nhân vector phở với 3, cosine với bún chả đổi không, Euclid đổi không? (d) Vì sao embedding 50 chiều cho 100 000 từ gọn hơn one-hot nhưng vẫn giữ được thông tin?",
       "Cosine = a·b/(‖a‖‖b‖). Cosine bất biến theo độ dài vector.",
       "(a) phở·bún chả = 0,72 + 0,02 + 0,06 = 0,80; ‖phở‖ ≈ 0,927, ‖bún chả‖ ≈ 0,877; cosine ≈ 0,984. phở·ô tô = 0,09 + 0,09 + 0,14 = 0,32; ‖ô tô‖ ≈ 1,158; cosine ≈ 0,298. (b) Euclid phở–bún chả = √(0,01 + 0,01 + 0,01) ≈ 0,173; phở–ô tô = √(0,64 + 0,64 + 0,25) ≈ 1,237. (c) Cosine không đổi, Euclid đổi. (d) 100 000 × 50 = 5 triệu số thay vì ma trận 100 000 chiều thưa; các chiều học được mã hoá quan hệ nên từ gần nghĩa gần nhau.",
       "(a) và (b) đúng (6 điểm). (c) đúng (2 điểm). (d) đúng ý (2 điểm)."),
    ex("van_dung", "code",
       "Cài cosine_similarity(A, B) vector hoá và hàm lang_gieng(ten, E, k) trả về k mục gần nhất. Tạo embedding giả cho 8 môn học bằng cách đặt tay 3 chiều có nghĩa (toán, lập trình, vật lý), kiểm: 3 láng giềng gần nhất của Giải tích gồm Đại số tuyến tính; vector Giải tích nhân 10 không đổi kết quả; so với sklearn.metrics.pairwise.cosine_similarity khớp 1e-9.",
       "Chuẩn hoá từng hàng về độ dài 1 rồi nhân ma trận. Loại chính mục đó khỏi láng giềng.",
       "Bước 1: hàm cosine theo ma trận. Bước 2: bảng embedding 8 môn. Bước 3: láng giềng. Bước 4: ba kiểm tra.",
       "Cosine vector hoá đúng (4 điểm). Láng giềng loại chính nó (2 điểm). Ba kiểm tra (4 điểm).",
       r'''import numpy as np
from sklearn.metrics.pairwise import cosine_similarity as sk_cos


def cosine_similarity(A, B):
    An = A / np.linalg.norm(A, axis=1, keepdims=True); Bn = B / np.linalg.norm(B, axis=1, keepdims=True)
    return An @ Bn.T


def lang_gieng(ten, E, ten_muc, k=3):
    i = ten_muc.index(ten); s = cosine_similarity(E[i:i + 1], E)[0]; s[i] = -np.inf
    return [ten_muc[j] for j in np.argsort(-s)[:k]]


if __name__ == "__main__":
    ten = ["Giải tích", "Đại số tuyến tính", "Xác suất", "Nhập môn lập trình", "Cấu trúc dữ liệu", "Vật lý 1", "Cơ học", "Học máy"]
    E = np.array([[0.9, 0.1, 0.2], [0.95, 0.15, 0.1], [0.8, 0.3, 0.1], [0.1, 0.9, 0.0], [0.2, 0.95, 0.05], [0.4, 0.1, 0.9], [0.3, 0.05, 0.95], [0.6, 0.7, 0.1]], dtype=float)
    lg = lang_gieng("Giải tích", E, ten)
    assert "Đại số tuyến tính" in lg and "Vật lý 1" not in lg, lg
    E2 = E.copy(); E2[0] *= 10
    assert lang_gieng("Giải tích", E2, ten) == lg
    assert np.allclose(cosine_similarity(E, E), sk_cos(E), atol=1e-9)
    print("láng giềng của Giải tích:", lg)
    print("OK")
'''),
    ex("mo_rong", "code",
       "Học embedding từ dữ liệu: ma trận sinh viên × môn (40 × 12) ghi điểm, thiếu 40% ô. Học embedding d = 3 cho sinh viên (U) và môn (V) bằng gradient descent trên MSE của các ô đã biết với regularization nhỏ. Kiểm: MSE trên ô ẩn (giữ lại 10% ô biết làm validation) nhỏ hơn MSE của dự đoán bằng trung bình toàn cục; và embedding môn gom đúng hai nhóm môn (toán và lập trình) theo cosine.",
       "Dự đoán = U[i]·V[j] + b. Gradient: với ô (i, j) sai số e = dự đoán − điểm: dU[i] += e V[j] + λU[i], dV[j] += e U[i] + λV[j]. Sinh dữ liệu từ hai nhóm năng lực.",
       "Bước 1: sinh điểm từ năng lực ẩn 2 chiều của sinh viên và nhóm môn. Bước 2: che ô. Bước 3: SGD 60 epoch. Bước 4: so MSE và kiểm nhóm bằng cosine trung bình trong nhóm lớn hơn giữa nhóm.",
       "Mô hình phân rã và SGD đúng (5 điểm). Validation trên ô ẩn (2 điểm). Kiểm cấu trúc nhóm bằng cosine (3 điểm).",
       r'''import numpy as np

if __name__ == "__main__":
    rng = np.random.default_rng(37)
    n_sv, n_mon, d = 40, 12, 3
    nang_luc = rng.normal(size=(n_sv, 2)); nhom_mon = np.array([0] * 6 + [1] * 6)
    diem_that = 6 + 1.5 * nang_luc[:, nhom_mon] + 0.3 * rng.normal(size=(n_sv, n_mon))
    biet = rng.random((n_sv, n_mon)) < 0.6
    cap = np.argwhere(biet); rng.shuffle(cap); n_va = len(cap) // 10; va, tr = cap[:n_va], cap[n_va:]
    U = 0.1 * rng.normal(size=(n_sv, d)); V = 0.1 * rng.normal(size=(n_mon, d)); b = diem_that[tuple(tr.T)].mean(); lam, eta = 0.02, 0.02
    for _ in range(60):
        for i, j in tr[rng.permutation(len(tr))]:
            e = U[i] @ V[j] + b - diem_that[i, j]
            U[i] -= eta * (e * V[j] + lam * U[i]); V[j] -= eta * (e * U[i] + lam * V[j])
    du = U @ V.T + b
    mse_va = np.mean((du[tuple(va.T)] - diem_that[tuple(va.T)]) ** 2); mse_tb = np.mean((b - diem_that[tuple(va.T)]) ** 2)
    Vn = V / np.linalg.norm(V, axis=1, keepdims=True); C = Vn @ Vn.T
    trong = np.mean([C[i, j] for i in range(12) for j in range(12) if i != j and nhom_mon[i] == nhom_mon[j]])
    giua = np.mean([C[i, j] for i in range(12) for j in range(12) if nhom_mon[i] != nhom_mon[j]])
    print(f"MSE ô ẩn: embedding {mse_va:.3f}, trung bình {mse_tb:.3f}; cosine trong nhóm {trong:.2f}, giữa nhóm {giua:.2f}")
    assert mse_va < mse_tb / 2 and trong > giua + 0.3
    print("OK")
'''),
    ],
    ["Embedding khác one-hot ở hai điểm nào?",
     "Vì sao cosine hay dùng hơn Euclid cho embedding?",
     "Embedding học được từ đâu?"]),

lesson("K5", 25, "ML Crash Course: Hệ thống ML trong sản xuất", 3,
    "Phân biệt huấn luyện tĩnh và động, suy luận tĩnh và động, quyết định biến đổi dữ liệu ở đâu, kiểm thử trước khi triển khai và giám sát pipeline.",
    ["Huấn luyện tĩnh một lần và động theo dữ liệu mới",
     "Suy luận tĩnh (tính trước) và động (theo yêu cầu)",
     "Biến đổi dữ liệu lúc huấn luyện phải giống lúc suy luận",
     "Kiểm thử dữ liệu, mô hình và hạ tầng trước triển khai",
     "Giám sát lệch phân phối và chất lượng dự đoán"],
    mlcc("production-ml-systems", "Production ML systems", "Toàn bộ module: Static vs. dynamic training, Static vs. dynamic inference, When to transform data, Deployment testing, Monitoring pipelines, Questions to ask, Test your knowledge.",
         "Trang ghi hai con số thời lượng khác nhau (70 và 80 phút) ở hai chỗ."),
    [fr("FastAPI Tutorial: Testing", "https://fastapi.tiangolo.com/tutorial/testing/", "Mục Using TestClient",
        "Mô hình K5 sẽ gắn vào API K4; kiểm thử endpoint dự đoán bằng cách này.")],
    [("ML Crash Course: Production ML systems, Test your knowledge", MLCC + "production-ml-systems/test-your-knowledge", "Bài kiểm tra chấm trên trang")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Cho ba hệ thống: (1) gợi ý bài học tiếp theo trên web khoá học này; (2) phát hiện gian lận thẻ theo từng giao dịch; (3) dự báo số đăng ký hackathon theo tuần. Với mỗi hệ: chọn huấn luyện tĩnh hay động, suy luận tĩnh hay động, và nêu một chỉ số cần giám sát sau triển khai. Giải thích ngắn.",
       "Gian lận đổi nhanh và cần quyết định tức thời. Dự báo tuần có thể tính trước.",
       "(1) Huấn luyện tĩnh (cập nhật hàng tuần), suy luận có thể tĩnh (tính trước cho mỗi người) vì số người ít; giám sát tỉ lệ bấm vào gợi ý. (2) Huấn luyện động hoặc rất thường xuyên, suy luận động theo giao dịch; giám sát tỉ lệ cảnh báo và độ trễ. (3) Huấn luyện tĩnh, suy luận tĩnh (bảng tính trước mỗi tuần); giám sát sai số dự báo so với thực tế.",
       "Mỗi hệ thống 3 điểm cho ba lựa chọn có lý do; 1 điểm cho giám sát phù hợp."),
    ex("van_dung", "code",
       "Viết hàm kiem_lech_phan_phoi(tham_chieu, hien_tai) cho một đặc trưng số: dùng kiểm định Kolmogorov–Smirnov hai mẫu (scipy.stats.ks_2samp) và trả về thống kê, p-value và cờ cảnh báo khi p < 0,01. Mô phỏng: tuần 1 đến 4 cùng phân phối với tham chiếu (không cảnh báo), tuần 5 lệch trung bình 0,5 độ lệch chuẩn (cảnh báo). Thêm kiểm tra schema: cột thiếu hoặc kiểu đổi phải báo lỗi trước khi dự đoán.",
       "ks_2samp(a, b).pvalue. Schema: so tập cột và dtype của DataFrame với mẫu đã lưu.",
       "Bước 1: hàm lệch phân phối. Bước 2: hàm kiem_schema(df, schema). Bước 3: mô phỏng 5 tuần. Bước 4: assert.",
       "KS test đúng và cờ cảnh báo (4 điểm). Kiểm schema (3 điểm). Mô phỏng đúng hành vi (3 điểm).",
       r'''import numpy as np
import pandas as pd
from scipy.stats import ks_2samp


def kiem_lech_phan_phoi(tham_chieu, hien_tai, nguong=0.01):
    kq = ks_2samp(tham_chieu, hien_tai)
    return {"thong_ke": float(kq.statistic), "p": float(kq.pvalue), "canh_bao": bool(kq.pvalue < nguong)}


def kiem_schema(df, schema):
    loi = [f"thiếu cột {c}" for c in schema if c not in df.columns]
    loi += [f"cột {c} kiểu {df[c].dtype}, cần {t}" for c, t in schema.items() if c in df.columns and str(df[c].dtype) != t]
    return loi


if __name__ == "__main__":
    rng = np.random.default_rng(38)
    tham_chieu = rng.normal(size=5000)
    cb = [kiem_lech_phan_phoi(tham_chieu, rng.normal(size=1000))["canh_bao"] for _ in range(4)]
    cb.append(kiem_lech_phan_phoi(tham_chieu, rng.normal(0.5, 1, 1000))["canh_bao"])
    print("cảnh báo theo tuần:", cb)
    assert cb == [False, False, False, False, True]
    schema = {"tuoi": "int64", "diem": "float64"}
    assert kiem_schema(pd.DataFrame({"tuoi": [20], "diem": [7.5]}), schema) == []
    loi = kiem_schema(pd.DataFrame({"tuoi": ["20"]}), schema)
    assert loi[0] == "thiếu cột diem" and loi[1].startswith("cột tuoi kiểu") and loi[1].endswith("cần int64"), loi
    print("OK")
'''),
    ex("mo_rong", "code",
       "Minh hoạ lỗi lệch huấn luyện và suy luận (training-serving skew): huấn luyện hồi quy logistic trên đặc trưng đã chuẩn hoá bằng StandardScaler; lúc suy luận (a) quên chuẩn hoá, (b) chuẩn hoá bằng scaler fit lại trên dữ liệu suy luận có phân phối khác, (c) dùng đúng scaler đã lưu. So độ chính xác ba cách. Đóng gói đúng cách bằng sklearn Pipeline và lưu bằng joblib, nạp lại và kiểm dự đoán giống hệt.",
       "Pipeline(StandardScaler, LogisticRegression) lưu cả hai bước; joblib.dump và joblib.load.",
       "Bước 1: dữ liệu với thang đo lớn. Bước 2: ba cách suy luận. Bước 3: Pipeline, dump vào thư mục tạm, load, so predict.",
       "Ba cách và kết quả đúng chiều (5 điểm). Pipeline và joblib (3 điểm). Kiểm dự đoán giống hệt sau nạp (2 điểm).",
       r'''import tempfile
from pathlib import Path
import joblib
import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

if __name__ == "__main__":
    rng = np.random.default_rng(39)
    X = rng.normal(size=(2000, 2)) * np.array([1, 500]) + np.array([0, 3000]); y = ((X[:, 0] + (X[:, 1] - 3000) / 500) > 0).astype(int)
    Xtr, ytr, Xte, yte = X[:1500], y[:1500], X[1500:], y[1500:]
    sc = StandardScaler().fit(Xtr); m = LogisticRegression().fit(sc.transform(Xtr), ytr)
    acc = lambda Z: float(np.mean(m.predict(Z) == yte))
    Xte_lech = Xte + np.array([2, 1000])      # dữ liệu suy luận có phân phối khác
    yte_lech = ((Xte_lech[:, 0] + (Xte_lech[:, 1] - 3000) / 500) > 0).astype(int)
    a = acc(Xte); b = float(np.mean(m.predict(StandardScaler().fit_transform(Xte_lech)) == yte_lech)); c = float(np.mean(m.predict(sc.transform(Xte_lech)) == yte_lech))
    print(f"quên chuẩn hoá {a:.3f} | fit lại scaler trên dữ liệu suy luận {b:.3f} | dùng scaler đã lưu {c:.3f}")
    assert c > a and c > b and c > 0.95
    pipe = Pipeline([("scaler", StandardScaler()), ("lr", LogisticRegression())]).fit(Xtr, ytr)
    duong = Path(tempfile.mkdtemp()) / "mo_hinh.joblib"; joblib.dump(pipe, duong)
    nap = joblib.load(duong)
    assert np.array_equal(nap.predict(Xte_lech), pipe.predict(Xte_lech)) and abs(np.mean(nap.predict(Xte_lech) == yte_lech) - c) < 1e-9
    print("OK")
'''),
    ],
    ["Suy luận tĩnh hợp với bài toán nào?",
     "Training-serving skew sinh ra từ đâu?",
     "Cần giám sát gì sau khi triển khai mô hình?"]),

lesson("K5", 26, "ML Crash Course: ML Fairness", 2.5,
    "Nhận ra các loại thiên lệch trong dữ liệu và mô hình, đo demographic parity và equality of opportunity, và nêu cách giảm thiên lệch.",
    ["Thiên lệch từ dữ liệu: lịch sử, chọn mẫu, báo cáo, tự động hoá",
     "Đánh giá theo từng nhóm thay vì chỉ số gộp",
     "Demographic parity so tỉ lệ dự đoán dương giữa nhóm",
     "Equality of opportunity so recall giữa nhóm",
     "Hai tiêu chí thường không đồng thời thoả"],
    mlcc("fairness", "Fairness", "Toàn bộ module 110 phút: Types of bias, Identifying bias, Mitigating bias, Evaluating for bias, Demographic parity, Equality of opportunity, Counterfactual fairness, Programming exercise, Test your knowledge."),
    [fr("scikit-learn docs: Metrics and scoring", "https://scikit-learn.org/stable/modules/model_evaluation.html", "Mục Classification metrics",
        "Các hàm tính recall theo nhóm dùng trong bài tập.")],
    [("ML Crash Course: Fairness, Programming exercise", MLCC + "fairness/programming-exercise", "Notebook Colab của module"),
     ("ML Crash Course: Fairness, Test your knowledge", MLCC + "fairness/test-your-knowledge", "Bài kiểm tra chấm trên trang")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Mô hình xét duyệt hồ sơ học bổng được huấn luyện trên quyết định 10 năm qua. (a) Nêu hai loại thiên lệch có thể có trong dữ liệu này theo module. (b) Mô hình có accuracy 90% chung nhưng recall 95% ở nhóm thành phố và 70% ở nhóm nông thôn; tiêu chí nào bị vi phạm? (c) Nếu ép tỉ lệ được duyệt bằng nhau giữa hai nhóm thì đạt tiêu chí nào và có thể vi phạm tiêu chí nào? (d) Nêu hai cách giảm thiên lệch ở bước dữ liệu.",
       "Dữ liệu lịch sử phản ánh quyết định cũ của con người. Demographic parity và equality of opportunity thường xung đột khi tỉ lệ đủ điều kiện khác nhau giữa nhóm.",
       "(a) Historical bias (quyết định cũ có thành kiến) và selection bias (chỉ có hồ sơ từng nộp). (b) Equality of opportunity: recall khác nhau giữa nhóm. (c) Đạt demographic parity; có thể vi phạm equality of opportunity nếu tỉ lệ đủ điều kiện thật khác nhau. (d) Thu thêm dữ liệu nhóm thiếu đại diện; cân lại trọng số hoặc lấy mẫu lại; kiểm nhãn do người gán theo nhóm.",
       "Mỗi câu 2,5 điểm."),
    ex("van_dung", "code",
       "Viết hàm bao_cao_cong_bang(y, du_doan, nhom) trả về theo từng nhóm: tỉ lệ dự đoán dương, recall, FPR; và hai chênh lệch: demographic parity gap (hiệu tỉ lệ dương lớn nhất) và equal opportunity gap (hiệu recall lớn nhất). Mô phỏng một mô hình có ngưỡng chung trên hai nhóm có phân phối điểm số khác nhau; báo cáo và kiểm gap > 0,1. Sau đó chọn ngưỡng riêng từng nhóm để recall bằng nhau (sai khác < 0,02) và báo lại.",
       "Chọn ngưỡng riêng: với mỗi nhóm, ngưỡng là phân vị của điểm số các mẫu dương sao cho recall đạt mục tiêu 0,8.",
       "Bước 1: hàm báo cáo dùng pandas groupby hoặc numpy. Bước 2: mô phỏng hai nhóm, nhóm B điểm số thấp hơn. Bước 3: ngưỡng chung, gap lớn. Bước 4: ngưỡng theo nhóm, recall gần nhau.",
       "Báo cáo theo nhóm đúng ba chỉ số (4 điểm). Hai gap đúng (2 điểm). Cân recall bằng ngưỡng riêng (4 điểm).",
       r'''import numpy as np


def bao_cao_cong_bang(y, du, nhom):
    kq = {}
    for g in np.unique(nhom):
        m = nhom == g; yy, dd = y[m], du[m]
        kq[g] = {"ti_le_duong": float(dd.mean()), "recall": float(dd[yy == 1].mean()), "fpr": float(dd[yy == 0].mean())}
    tl = [v["ti_le_duong"] for v in kq.values()]; rc = [v["recall"] for v in kq.values()]
    return kq, max(tl) - min(tl), max(rc) - min(rc)


if __name__ == "__main__":
    rng = np.random.default_rng(40)
    n = 4000; nhom = np.array(["A"] * 2000 + ["B"] * 2000); y = (rng.random(n) < 0.4).astype(int)
    diem = np.clip(0.3 * y + 0.35 + 0.2 * rng.normal(size=n) - 0.15 * (nhom == "B"), 0, 1)
    bc, dp, eo = bao_cao_cong_bang(y, (diem >= 0.5).astype(int), nhom)
    print("ngưỡng chung:", {g: {k: round(v, 2) for k, v in d.items()} for g, d in bc.items()}, f"DP gap {dp:.2f}, EO gap {eo:.2f}")
    assert eo > 0.1
    du = np.zeros(n, dtype=int)
    for g in ("A", "B"):
        m = nhom == g; ng = np.quantile(diem[m & (y == 1)], 0.2); du[m] = diem[m] >= ng
    bc2, dp2, eo2 = bao_cao_cong_bang(y, du, nhom)
    print("ngưỡng riêng:", {g: {k: round(v, 2) for k, v in d.items()} for g, d in bc2.items()}, f"DP gap {dp2:.2f}, EO gap {eo2:.2f}")
    assert eo2 < 0.02
    print("OK")
'''),
    ex("mo_rong", "ly_thuyet",
       "Viết đoạn đánh giá công bằng (khoảng 300 từ) cho sản phẩm K5 của bạn: nhóm nào có thể bị ảnh hưởng, dữ liệu thiếu đại diện ở đâu, tiêu chí công bằng bạn chọn và vì sao, chỉ số sẽ báo trong README theo từng nhóm, và một quyết định bạn sẵn sàng đánh đổi độ chính xác để lấy công bằng.",
       "Chọn tiêu chí theo hậu quả của sai sót: bỏ sót người đủ điều kiện nặng hơn hay duyệt nhầm nặng hơn.",
       "Mẫu: sản phẩm dự đoán nguy cơ rớt môn; nhóm theo giới, trường cấp ba, khu vực; dữ liệu ít sinh viên quốc tế; chọn equality of opportunity vì bỏ sót sinh viên cần hỗ trợ là lỗi nặng hơn; báo recall và FPR theo nhóm; chấp nhận giảm accuracy 2 điểm để cân recall.",
       "Xác định nhóm và dữ liệu thiếu (3 điểm). Chọn tiêu chí có lý do gắn với hậu quả (4 điểm). Chỉ số theo nhóm và một đánh đổi cụ thể (3 điểm)."),
    ],
    ["Vì sao phải đánh giá theo từng nhóm?",
     "Demographic parity và equality of opportunity khác nhau thế nào?",
     "Thiên lệch lịch sử đi vào mô hình bằng đường nào?"]),

lesson("K5", 27, "Sản phẩm K5: mô hình có tập validation, gắn vào app K4", 5,
    "Hoàn thành một mô hình học máy trên dữ liệu thật với quy trình đúng (tách tập, chọn siêu tham số bằng validation, báo cáo trên test), lưu bằng joblib và phục vụ qua API hoặc trang Streamlit của K4.",
    ["Tách test trước mọi lựa chọn, chọn siêu tham số bằng validation",
     "Báo baseline, chỉ số theo nhóm, và giới hạn",
     "Pipeline gồm cả tiền xử lý để tránh skew",
     "Endpoint dự đoán có kiểm dữ liệu vào và test"],
    src("Tổng hợp từ 6.036 và ML Crash Course", "Tài liệu của chính module này", MLCC + "overfitting/dividing-datasets",
        "Đọc lại mục Dividing the original dataset trước khi bắt đầu; dùng các bài 4, 10, 12, 19, 22, 25, 26 làm danh sách kiểm.",
        "Trang mở ngày 31/12/2026."),
    [fr("FastAPI Tutorial: Testing", "https://fastapi.tiangolo.com/tutorial/testing/", "Mục Using TestClient",
        "Kiểm endpoint dự đoán."),
     fr("Streamlit docs: Advanced concepts", "https://docs.streamlit.io/get-started/fundamentals/advanced-concepts", "Mục Caching",
        "Nạp mô hình một lần bằng st.cache_resource.")],
    [("ML Crash Course: Dividing the original dataset", MLCC + "overfitting/dividing-datasets", "Đọc lại và tự kiểm quy trình chia tập")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Viết kế hoạch một trang cho sản phẩm K5: (1) bài toán và nhãn lấy từ đâu (ưu tiên bộ dữ liệu K3 hoặc dữ liệu mở có giấy phép); (2) baseline; (3) các mô hình sẽ thử theo thứ tự; (4) cách chia tập và lý do; (5) chỉ số chính và chỉ số theo nhóm; (6) cách gắn vào app K4 (endpoint hay trang); (7) rủi ro và giới hạn.",
       "Nếu dữ liệu có thời gian thì chia theo thời gian. Baseline cho phân loại là lớp đa số, cho hồi quy là trung bình.",
       "Mẫu: dự đoán nhiệt độ bất thường năm sau từ chuỗi GISTEMP (hồi quy), baseline là giá trị năm trước, thử ridge rồi MLP nhỏ, chia theo thời gian 70/15/15, chỉ số MAE kèm khoảng, không có nhóm nhạy cảm nên bỏ qua chỉ số nhóm và ghi rõ, gắn thành trang Streamlit với slider năm, rủi ro là ngoại suy ngoài miền dữ liệu.",
       "Bảy mục đủ (5 điểm). Chia tập và baseline hợp lý (3 điểm). Rủi ro nêu cụ thể (2 điểm)."),
    ex("van_dung", "code",
       "Viết pipeline đầy đủ trên dữ liệu phân loại giả lập có cột số, cột phân loại và cột thời gian: chia theo thời gian 70/15/15; ColumnTransformer với StandardScaler cho số và OneHotEncoder(handle_unknown=\"ignore\") cho phân loại; so LogisticRegression và MLPClassifier bằng validation (F1); chọn, huấn luyện lại trên train+validation, báo F1 và AUC trên test cùng baseline đa số; lưu joblib. Kiểm: mọi bước chỉ fit trên dữ liệu được phép; mô hình chọn thắng baseline.",
       "Pipeline(ColumnTransformer, model). Baseline F1 của lớp đa số thường là 0 nếu lớp đa số là 0; dùng accuracy baseline và AUC 0,5 để so.",
       "Bước 1: dữ liệu 3 000 hàng. Bước 2: chia theo thời gian. Bước 3: hai pipeline, F1 validation. Bước 4: huấn luyện lại, báo test, dump.",
       "Tiền xử lý trong Pipeline (3 điểm). Chọn bằng validation rồi báo test (4 điểm). Baseline và lưu mô hình (3 điểm).",
       r'''import tempfile
import warnings
from pathlib import Path
import joblib
import numpy as np
import pandas as pd
from sklearn.compose import ColumnTransformer
from sklearn.exceptions import ConvergenceWarning
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import f1_score, roc_auc_score
from sklearn.neural_network import MLPClassifier
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

warnings.filterwarnings("ignore", category=ConvergenceWarning)

if __name__ == "__main__":
    rng = np.random.default_rng(41); n = 3000
    df = pd.DataFrame({"ngay": pd.date_range("2025-01-01", periods=n, freq="h"), "so_commit": rng.poisson(8, n), "dong_readme": rng.integers(0, 300, n),
                       "truong": rng.choice(["HUCE", "BKHN", "NEU", "FTU"], n), "co_video": rng.choice(["co", "khong"], n)})
    diem_an = 0.08 * df["so_commit"] + 0.004 * df["dong_readme"] + 0.6 * (df["co_video"] == "co") + 0.3 * (df["truong"] == "BKHN") + rng.normal(0, 0.5, n)
    df["vao_chung_ket"] = (diem_an > np.quantile(diem_an, 0.7)).astype(int)
    df = df.sort_values("ngay"); a, b = int(0.7 * n), int(0.85 * n); tr, va, te = df.iloc[:a], df.iloc[a:b], df.iloc[b:]
    so, loai, nhan = ["so_commit", "dong_readme"], ["truong", "co_video"], "vao_chung_ket"
    tien_xu_ly = lambda: ColumnTransformer([("so", StandardScaler(), so), ("loai", OneHotEncoder(handle_unknown="ignore"), loai)])
    ung_vien = {"logistic": LogisticRegression(max_iter=1000), "mlp": MLPClassifier(hidden_layer_sizes=(16,), max_iter=800, random_state=0)}
    f1_va = {}
    for ten, m in ung_vien.items():
        p = Pipeline([("tien_xu_ly", tien_xu_ly()), ("model", m)]).fit(tr[so + loai], tr[nhan])
        f1_va[ten] = f1_score(va[nhan], p.predict(va[so + loai]))
    chon = max(f1_va, key=f1_va.get)
    cuoi = Pipeline([("tien_xu_ly", tien_xu_ly()), ("model", ung_vien[chon])]).fit(pd.concat([tr, va])[so + loai], pd.concat([tr, va])[nhan])
    f1_te = f1_score(te[nhan], cuoi.predict(te[so + loai])); auc_te = roc_auc_score(te[nhan], cuoi.predict_proba(te[so + loai])[:, 1])
    acc_base = max(te[nhan].mean(), 1 - te[nhan].mean()); acc_te = float(np.mean(cuoi.predict(te[so + loai]) == te[nhan]))
    print(f"validation F1 {f1_va}; chọn {chon}; test F1 {f1_te:.3f}, AUC {auc_te:.3f}, accuracy {acc_te:.3f} (baseline đa số {acc_base:.3f})")
    assert acc_te > acc_base and auc_te > 0.7
    duong = Path(tempfile.mkdtemp()) / "k5_model.joblib"; joblib.dump(cuoi, duong)
    assert np.array_equal(joblib.load(duong).predict(te[so + loai]), cuoi.predict(te[so + loai]))
    print("OK")
'''),
    ex("mo_rong", "code",
       "Gắn mô hình vào API K4: endpoint POST /du-doan nhận mô hình Pydantic với các cột đầu vào (có ràng buộc), nạp pipeline joblib một lần lúc khởi động (lifespan), trả về xác suất và nhãn theo ngưỡng cấu hình được qua tham số truy vấn; GET /mo-hinh trả về metadata (tên, ngày huấn luyện, chỉ số test). Kiểm bằng TestClient: dự đoán hợp lệ; giá trị ngoài ràng buộc 422; trường phân loại lạ vẫn chạy nhờ handle_unknown; ngưỡng 0,9 cho ít nhãn dương hơn ngưỡng 0,3.",
       "Huấn luyện nhanh một pipeline nhỏ trong cùng tệp để có joblib; app.state giữ mô hình. DataFrame một hàng từ body.",
       "Bước 1: huấn luyện và dump. Bước 2: app với lifespan nạp mô hình. Bước 3: hai endpoint. Bước 4: bốn ca kiểm.",
       "Nạp mô hình qua lifespan (2 điểm). Mô hình đầu vào có ràng buộc (2 điểm). Ngưỡng cấu hình được và metadata (3 điểm). Bốn ca kiểm (3 điểm).",
       r'''import tempfile
from contextlib import asynccontextmanager
from pathlib import Path
from typing import Literal
import joblib
import numpy as np
import pandas as pd
from fastapi import FastAPI, Query
from fastapi.testclient import TestClient
from pydantic import BaseModel, Field
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

rng = np.random.default_rng(42); n = 1500
df = pd.DataFrame({"so_commit": rng.poisson(8, n), "dong_readme": rng.integers(0, 300, n), "truong": rng.choice(["HUCE", "BKHN", "NEU"], n), "co_video": rng.choice(["co", "khong"], n)})
y = ((0.08 * df["so_commit"] + 0.004 * df["dong_readme"] + 0.6 * (df["co_video"] == "co") + rng.normal(0, 0.5, n)) > 1.5).astype(int)
pipe = Pipeline([("tx", ColumnTransformer([("so", StandardScaler(), ["so_commit", "dong_readme"]), ("loai", OneHotEncoder(handle_unknown="ignore"), ["truong", "co_video"])])), ("lr", LogisticRegression())]).fit(df, y)
DUONG = Path(tempfile.mkdtemp()) / "k5_model.joblib"; joblib.dump({"pipeline": pipe, "meta": {"ten": "logistic-k5", "huan_luyen_ngay": "2027-10-15", "test_auc": 0.84}}, DUONG)


class HoSo(BaseModel):
    so_commit: int = Field(ge=0, le=10000)
    dong_readme: int = Field(ge=0, le=100000)
    truong: str = Field(min_length=1, max_length=50)
    co_video: Literal["co", "khong"]


@asynccontextmanager
async def lifespan(app: FastAPI):
    goi = joblib.load(DUONG); app.state.pipeline = goi["pipeline"]; app.state.meta = goi["meta"]
    yield


app = FastAPI(lifespan=lifespan)


@app.get("/mo-hinh")
def mo_hinh():
    return app.state.meta


@app.post("/du-doan")
def du_doan(ho_so: HoSo, nguong: float = Query(0.5, ge=0, le=1)):
    p = float(app.state.pipeline.predict_proba(pd.DataFrame([ho_so.model_dump()]))[0, 1])
    return {"xac_suat": round(p, 4), "nhan": int(p >= nguong), "nguong": nguong}


if __name__ == "__main__":
    with TestClient(app) as c:
        assert c.get("/mo-hinh").json()["ten"] == "logistic-k5"
        tot = {"so_commit": 30, "dong_readme": 250, "truong": "HUCE", "co_video": "co"}
        r = c.post("/du-doan", json=tot); assert r.status_code == 200 and 0 <= r.json()["xac_suat"] <= 1
        assert c.post("/du-doan", json={**tot, "so_commit": -1}).status_code == 422
        assert c.post("/du-doan", json={**tot, "co_video": "maybe"}).status_code == 422
        assert c.post("/du-doan", json={**tot, "truong": "Trường Lạ"}).status_code == 200
        X = [{"so_commit": int(a), "dong_readme": int(b), "truong": "HUCE", "co_video": v} for a, b, v in zip(rng.poisson(8, 200), rng.integers(0, 300, 200), rng.choice(["co", "khong"], 200))]
        d9 = sum(c.post("/du-doan", params={"nguong": 0.9}, json=h).json()["nhan"] for h in X); d3 = sum(c.post("/du-doan", params={"nguong": 0.3}, json=h).json()["nhan"] for h in X)
        assert d9 < d3
    print("OK")
'''),
    ],
    ["Vì sao huấn luyện lại trên train+validation sau khi chọn siêu tham số?",
     "Những gì phải nằm trong pipeline đã lưu?",
     "Endpoint dự đoán cần kiểm gì ở đầu vào?"]),
]
