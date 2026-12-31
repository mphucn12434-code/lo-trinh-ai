from common import lesson, ex, fr, src

OPENED = "Mở ngày 31/12/2026"
S191 = "https://introtodeeplearning.com/2026/index.html"
S191_P = "MIT 6.S191 Introduction to Deep Learning (bản 2026, Alexander Amini và cộng sự), trang khoá học công khai"
S191_NOTE = (OPENED + ": trang 2026 có video YouTube và slide PDF cho 6 bài giảng; trang 2027 (introtodeeplearning.com) ghi slide và video coming soon, "
             "lịch 04–08/01/2027, nên dùng bản 2026. Mã lab ở GitHub MITDeepLearning/introtodeeplearning, giấy phép MIT, chạy trên Google Colab (cần tài khoản Google).")
GH = "https://github.com/MITDeepLearning/introtodeeplearning"
OLL = "https://openlearninglibrary.mit.edu/courses/course-v1:MITx+6.036+1T2019/jump_to/block-v1:MITx+6.036+1T2019+type@sequential+block@"
P036 = "MIT Open Learning Library, 6.036 Introduction to Machine Learning"
OLL_NOTE = (OPENED + ": trang xem được không cần đăng nhập, có video bài giảng YouTube nhúng và ghi chú; "
            "Exercises, Lab, Homework cần tài khoản Open Learning Library miễn phí và enroll.")
NOTES = "https://introml.mit.edu/notes/"
PNOTES = "MIT 6.390 course notes, CC BY-NC-SA 4.0"


def s191(n, title, yt, part, extra=""):
    return src(f"6.S191 Lecture {n}: {title}", S191_P, S191, part, S191_NOTE + " " + extra, youtube_id=yt)


def lab(n, title, part):
    return src(f"6.S191 Software Lab {n}: {title}", S191_P, GH + f"/tree/master/lab{n}", part,
               OPENED + ": thư mục lab trên GitHub (đọc qua git clone vì trang web chặn công cụ đọc); notebook mở bằng nút Run in Colab, có bản PyTorch (PT_) và TensorFlow (TF_) cho lab 1 và 2, lab 3 chỉ có bản PyTorch. Cần tài khoản Google để chạy Colab với GPU miễn phí.",
               requires_account=True)


def oll(block, title, yt, part):
    return src(f"6.036 {title}", P036, OLL + block, part, OLL_NOTE, youtube_id=yt)


def notes(slug, ch, part, why):
    return fr(f"6.390 notes, Chapter {ch}", NOTES + slug, part, why)


LESSONS = [
lesson("K6", 1, "6.S191 Lecture 1: Intro to Deep Learning", 4,
    "Nối lại kiến thức mạng nơ-ron của K5 với cách trình bày của 6.S191: perceptron, mạng nhiều lớp, mất mát, tối ưu bằng SGD và Adam, overfitting và regularization; chuyển sang viết mạng bằng PyTorch.",
    ["Perceptron, lớp dày đặc và mạng nhiều lớp trong ký hiệu của khoá",
     "Mất mát cross-entropy và MSE, tối ưu bằng gradient descent",
     "Learning rate thích nghi, mini-batch, regularization",
     "nn.Module, autograd và vòng huấn luyện PyTorch"],
    s191(1, "Intro to Deep Learning", "II4giR4vOOo", "Toàn bộ video Lecture 1 và slide L1 (link PDF trên trang). Sau đó đọc phần Part 1 của Software Lab 1 (bản PT) để quen cú pháp PyTorch.",
         "Video này cũng là video giới thiệu đặt trên trang chủ."),
    [fr("PyTorch docs: Learn the Basics", "https://pytorch.org/tutorials/beginner/basics/intro.html", "Các mục Tensors, Datasets, Build Model, Autograd, Optimization",
        "Tài liệu chính thức để tra cú pháp khi làm bài tập; lab 1 phần 1 dùng cùng các khái niệm.")],
    [("6.S191 Software Lab 1, Part 1: Intro", GH + "/tree/master/lab1", "Notebook PT_Part1_Intro.ipynb trên Colab; thư mục solutions có bản lời giải")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Đối chiếu thuật ngữ giữa 6.036 (K5) và 6.S191: với mỗi khái niệm sau, ghi tên gọi ở hai khoá và công thức: (a) đơn vị tính toán cơ bản; (b) hàm mất mát cho phân loại nhị phân; (c) bước cập nhật tham số; (d) kỹ thuật chống overfit bằng tắt ngẫu nhiên nơ-ron; (e) cách chọn learning rate. Nêu một điểm 6.S191 nhấn mạnh mà K5 chưa nói tới.",
       "6.S191 nhấn mạnh vòng lặp thực hành: forward, loss, backward, step; và việc dùng GPU.",
       "(a) Perceptron/nơ-ron: z = w·x + b, a = g(z). (b) NLL ở 6.036, binary cross-entropy ở 6.S191, cùng công thức. (c) θ ← θ − η∇L. (d) Dropout. (e) Thử nhiều giá trị, dùng bộ tối ưu thích nghi như Adam. Điểm mới: viết mạng bằng framework với autograd, huấn luyện trên GPU, và chia batch bằng DataLoader.",
       "Năm đối chiếu đúng (7 điểm). Điểm mới hợp lý (3 điểm)."),
    ex("van_dung", "code",
       "Viết lại mạng một lớp ẩn của K5 bằng PyTorch: nn.Sequential(Linear, ReLU, Linear), mất mát BCEWithLogitsLoss, bộ tối ưu Adam, DataLoader với batch 32, huấn luyện 30 epoch trên dữ liệu vòng tròn 2 chiều có nhiễu. Kiểm: độ chính xác validation trên 0,9; gradient của một tham số do autograd tính khớp với sai phân hữu hạn (sai số tương đối dưới 1e-3, dùng float64).",
       "torch.manual_seed cố định. Sai phân: sửa một phần tử của weight bằng torch.no_grad(), tính lại loss.",
       "Bước 1: dữ liệu bằng numpy, chuyển sang tensor float64. Bước 2: mô hình double(). Bước 3: vòng huấn luyện chuẩn. Bước 4: kiểm độ chính xác và sai phân một phần tử.",
       "Mô hình, mất mát, bộ tối ưu, DataLoader đúng (4 điểm). Vòng huấn luyện đúng thứ tự zero_grad, backward, step (3 điểm). Kiểm autograd bằng sai phân (3 điểm).",
       r'''import numpy as np
import torch
from torch import nn
from torch.utils.data import DataLoader, TensorDataset

torch.manual_seed(0); torch.set_num_threads(2)


def sinh(rng, n):
    X = rng.random((n, 2)) * 2 - 1; y = ((X ** 2).sum(axis=1) < 0.6).astype(float)
    lat = rng.random(n) < 0.05; y[lat] = 1 - y[lat]
    return torch.tensor(X, dtype=torch.float64), torch.tensor(y, dtype=torch.float64)[:, None]


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    Xtr, ytr = sinh(rng, 800); Xva, yva = sinh(rng, 1000)
    model = nn.Sequential(nn.Linear(2, 32), nn.ReLU(), nn.Linear(32, 1)).double()
    loss_fn = nn.BCEWithLogitsLoss(); opt = torch.optim.Adam(model.parameters(), lr=0.01)
    loader = DataLoader(TensorDataset(Xtr, ytr), batch_size=32, shuffle=True)
    for epoch in range(30):
        for xb, yb in loader:
            opt.zero_grad(); loss = loss_fn(model(xb), yb); loss.backward(); opt.step()
    with torch.no_grad():
        acc = ((model(Xva) > 0).double() == yva).double().mean().item()
    print(f"độ chính xác validation {acc:.3f}")
    assert acc > 0.9
    W = model[0].weight; model.zero_grad(); loss_fn(model(Xtr), ytr).backward(); g = W.grad[0, 0].item()
    h = 1e-6
    with torch.no_grad():
        W[0, 0] += h; lp = loss_fn(model(Xtr), ytr).item(); W[0, 0] -= 2 * h; lm = loss_fn(model(Xtr), ytr).item(); W[0, 0] += h
    so = (lp - lm) / (2 * h)
    assert abs(so - g) / max(abs(so), 1e-8) < 1e-3, (so, g)
    print("OK")
'''),
    ex("mo_rong", "code",
       "Viết hàm huấn luyện tổng quát train(model, loader_tr, loader_va, epochs, lr, weight_decay, patience) có dừng sớm theo mất mát validation và trả về lịch sử; dùng nó để so hai cấu hình trên dữ liệu vòng tròn với mạng quá lớn (3 lớp ẩn 128): không regularization và weight_decay 1e-3 với dropout 0,3. Kiểm: cả hai đạt độ chính xác trên 0,8; cấu hình có regularization có mất mát validation không tệ hơn cấu hình kia (chênh dưới 0,02). Ghi nhận thêm khoảng cách train-validation của hai bên, không bắt buộc nhỏ hơn vì với dữ liệu nhiễu khoảng cách chủ yếu do nhiễu.",
       "model.train() và model.eval() để dropout bật tắt đúng pha. weight_decay là tham số của Adam.",
       "Bước 1: hàm train với patience. Bước 2: hai mô hình. Bước 3: so sánh và assert.",
       "Hàm train tổng quát với dừng sớm và hai pha train/eval (5 điểm). Hai cấu hình đúng (2 điểm). So sánh và kết luận (3 điểm).",
       r'''import numpy as np
import torch
from torch import nn
from torch.utils.data import DataLoader, TensorDataset

torch.manual_seed(1); torch.set_num_threads(2)


def sinh(rng, n):
    X = rng.random((n, 2)) * 2 - 1; y = ((X ** 2).sum(axis=1) < 0.6).astype(np.float32)
    lat = rng.random(n) < 0.10; y[lat] = 1 - y[lat]
    return torch.tensor(X, dtype=torch.float32), torch.tensor(y)[:, None]


def danh_gia(model, loader, loss_fn):
    model.eval(); tong, dung, n = 0.0, 0, 0
    with torch.no_grad():
        for xb, yb in loader:
            out = model(xb); tong += loss_fn(out, yb).item() * len(xb); dung += ((out > 0).float() == yb).sum().item(); n += len(xb)
    return tong / n, dung / n


def train(model, loader_tr, loader_va, epochs=200, lr=0.003, weight_decay=0.0, patience=15):
    loss_fn = nn.BCEWithLogitsLoss(); opt = torch.optim.Adam(model.parameters(), lr=lr, weight_decay=weight_decay)
    lich_su, tot, xau, tot_state = [], np.inf, 0, None
    for e in range(epochs):
        model.train()
        for xb, yb in loader_tr:
            opt.zero_grad(); loss_fn(model(xb), yb).backward(); opt.step()
        ltr, atr = danh_gia(model, loader_tr, loss_fn); lva, ava = danh_gia(model, loader_va, loss_fn)
        lich_su.append((ltr, lva, atr, ava))
        if lva < tot - 1e-4:
            tot, xau, tot_state = lva, 0, {k: v.clone() for k, v in model.state_dict().items()}
        else:
            xau += 1
            if xau >= patience:
                break
    model.load_state_dict(tot_state)
    return lich_su


def mang(dropout):
    lop = []
    for i, o in ((2, 128), (128, 128), (128, 128)):
        lop += [nn.Linear(i, o), nn.ReLU()] + ([nn.Dropout(dropout)] if dropout else [])
    return nn.Sequential(*lop, nn.Linear(128, 1))


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    Xtr, ytr = sinh(rng, 300); Xva, yva = sinh(rng, 1000)
    ltr = DataLoader(TensorDataset(Xtr, ytr), batch_size=32, shuffle=True); lva = DataLoader(TensorDataset(Xva, yva), batch_size=256)
    torch.manual_seed(1); h0 = train(mang(0.0), ltr, lva)
    torch.manual_seed(1); h1 = train(mang(0.3), ltr, lva, weight_decay=1e-3)
    kc0 = h0[-1][1] - h0[-1][0]; kc1 = h1[-1][1] - h1[-1][0]
    print(f"không reg: {len(h0)} epoch, acc va {h0[-1][3]:.3f}, khoảng cách {kc0:.3f} | có reg: {len(h1)} epoch, acc va {h1[-1][3]:.3f}, khoảng cách {kc1:.3f}")
    assert h0[-1][3] > 0.8 and h1[-1][3] > 0.8 and h1[-1][1] <= h0[-1][1] + 0.02
    print("OK")
'''),
    ],
    ["Vòng huấn luyện PyTorch gồm bốn bước nào theo thứ tự?",
     "Vì sao phải gọi model.eval() khi đánh giá?",
     "Autograd thay thế bước nào bạn đã làm tay ở K5?"],
    prereq=[]),

lesson("K6", 2, "6.036 Week 8: Mạng tích chập", 4.5,
    "Hiểu phép tích chập một và hai chiều, lớp tích chập, max pooling, kiến trúc CNN điển hình và cách lan truyền ngược qua chúng; cài tích chập bằng numpy rồi đối chiếu với PyTorch.",
    ["Bộ lọc trượt chia sẻ trọng số trên toàn ảnh",
     "Kích thước đầu ra theo kernel, stride, padding",
     "Nhiều kênh vào và nhiều bộ lọc ra",
     "Max pooling giảm kích thước và tăng bất biến dịch",
     "Số tham số của CNN ít hơn lớp dày đặc cùng đầu vào"],
    oll("convolutional_neural_networks", "Week 8: Convolutional Neural Networks", "hm7lfUg3obs", "Toàn bộ mục Convolutional Neural Networks: 8 video từ intro đến backprop and gradient descent và các trang ghi chú."),
    [notes("convolutional_neural_networks.html", "7: Convolutional Neural Networks", "Toàn bộ chương",
           "Công thức kích thước và số tham số để đối chiếu.")],
    [("6.036 Week 8 Exercises, Lab, Homework", OLL + "week8_homework", "Cần đăng nhập Open Learning Library")],
    [
    ex("nhan_biet", "tinh_toan",
       "Ảnh xám 28×28, một lớp tích chập 8 bộ lọc 5×5, stride 1, không padding, rồi max pooling 2×2 stride 2, rồi lớp tích chập 16 bộ lọc 3×3 stride 1 padding 1, rồi flatten và lớp dày đặc ra 10 lớp. (a) Kích thước sau mỗi lớp. (b) Số tham số của từng lớp (kể cả bias). (c) Nếu thay toàn bộ bằng một lớp dày đặc từ 784 vào 10 lớp ẩn thì bao nhiêu tham số; so sánh.",
       "Kích thước ra = (vào − kernel + 2·padding)/stride + 1. Tham số conv = (kernel² × kênh vào + 1) × số bộ lọc.",
       "(a) 28×28×1 → 24×24×8 → 12×12×8 → 12×12×16 → 2 304 → 10. (b) Conv1: (25 + 1) × 8 = 208; pooling 0; conv2: (9 × 8 + 1) × 16 = 1 168; dense: 2 304 × 10 + 10 = 23 050. (c) 784 × 10 + 10 = 7 850 cho một lớp ẩn 10; CNN có 24 426 tham số nhưng phần lớn ở lớp dày đặc cuối; hai lớp conv chỉ 1 376 tham số mà trích đặc trưng cục bộ trên toàn ảnh.",
       "(a) đúng cả chuỗi (4 điểm). (b) đúng từng lớp (4 điểm). (c) so sánh có ý (2 điểm)."),
    ex("van_dung", "code",
       "Cài conv2d_numpy(X, W, b, stride, padding) cho đầu vào (N, C, H, W) và bộ lọc (F, C, k, k) bằng vòng lặp trên vị trí (chấp nhận chậm), và maxpool2d_numpy(X, k). So kết quả với torch.nn.functional.conv2d và max_pool2d trên tensor ngẫu nhiên nhỏ, sai khác dưới 1e-5. Kiểm công thức kích thước ở bài tập 1.",
       "Padding bằng np.pad trên hai trục cuối. Với mỗi vị trí (i, j), lấy khối X[:, :, i*s:i*s+k, j*s:j*s+k] và tính tensordot với W.",
       "Bước 1: hai hàm numpy. Bước 2: tensor ngẫu nhiên N=2, C=3, H=W=7, F=4, k=3. Bước 3: so với torch. Bước 4: kiểm kích thước 28 → 24 → 12.",
       "conv2d đúng với stride và padding (5 điểm). maxpool đúng (2 điểm). Khớp torch và kiểm kích thước (3 điểm).",
       r'''import numpy as np
import torch
import torch.nn.functional as F


def conv2d_numpy(X, W, b, stride=1, padding=0):
    N, C, H, Wd = X.shape; Fo, _, k, _ = W.shape
    Xp = np.pad(X, ((0, 0), (0, 0), (padding, padding), (padding, padding)))
    Ho = (H - k + 2 * padding) // stride + 1; Wo = (Wd - k + 2 * padding) // stride + 1
    out = np.zeros((N, Fo, Ho, Wo))
    for i in range(Ho):
        for j in range(Wo):
            khoi = Xp[:, :, i * stride:i * stride + k, j * stride:j * stride + k]
            out[:, :, i, j] = np.tensordot(khoi, W, axes=([1, 2, 3], [1, 2, 3])) + b
    return out


def maxpool2d_numpy(X, k):
    N, C, H, Wd = X.shape; Ho, Wo = H // k, Wd // k
    return X[:, :, :Ho * k, :Wo * k].reshape(N, C, Ho, k, Wo, k).max(axis=(3, 5))


if __name__ == "__main__":
    rng = np.random.default_rng(2)
    X = rng.normal(size=(2, 3, 7, 7)); W = rng.normal(size=(4, 3, 3, 3)); b = rng.normal(size=4)
    for s, p in ((1, 0), (2, 1)):
        mine = conv2d_numpy(X, W, b, s, p)
        ref = F.conv2d(torch.tensor(X), torch.tensor(W), torch.tensor(b), stride=s, padding=p).numpy()
        assert mine.shape == ref.shape and np.abs(mine - ref).max() < 1e-5, (s, p)
    mp = maxpool2d_numpy(X, 2); assert np.allclose(mp, F.max_pool2d(torch.tensor(X), 2).numpy())
    anh = rng.normal(size=(1, 1, 28, 28))
    c1 = conv2d_numpy(anh, rng.normal(size=(8, 1, 5, 5)), np.zeros(8)); assert c1.shape == (1, 8, 24, 24)
    assert maxpool2d_numpy(c1, 2).shape == (1, 8, 12, 12)
    print("OK")
'''),
    ex("mo_rong", "code",
       "Sinh bộ dữ liệu ảnh 16×16 gồm hai lớp: hình vuông đặc và hình chữ thập, vị trí và kích thước ngẫu nhiên, thêm nhiễu. Huấn luyện bằng PyTorch (a) một mạng dày đặc 256→64→2 và (b) một CNN nhỏ (conv 8 bộ lọc 3×3, ReLU, maxpool, conv 16, ReLU, maxpool, dense). So độ chính xác trên tập kiểm tra có dịch chuyển hình nhiều hơn tập huấn luyện; CNN phải thắng. Đếm số tham số của hai mạng.",
       "Tập huấn luyện đặt hình ở vùng giữa, tập kiểm tra đặt ở mọi vị trí để thử bất biến dịch. Số tham số: sum(p.numel()).",
       "Bước 1: hàm vẽ vuông và chữ thập. Bước 2: hai mô hình. Bước 3: huấn luyện 15 epoch Adam. Bước 4: so độ chính xác và in tham số.",
       "Dữ liệu tổng hợp đúng với dịch chuyển khác nhau (3 điểm). Hai mô hình đúng (3 điểm). So sánh có số tham số và kết luận về bất biến dịch (4 điểm).",
       r'''import numpy as np
import torch
from torch import nn

torch.manual_seed(3); torch.set_num_threads(2)


def ve(rng, n, vung):
    X = np.zeros((n, 1, 16, 16), dtype=np.float32); y = rng.integers(0, 2, n)
    for i in range(n):
        s = rng.integers(5, 8); r, c = rng.integers(vung[0], vung[1] - s + 1, 2)
        if y[i] == 0:
            X[i, 0, r:r + s, c:c + s] = 1
        else:
            X[i, 0, r + s // 2, c:c + s] = 1; X[i, 0, r:r + s, c + s // 2] = 1
    X += 0.2 * rng.normal(size=X.shape).astype(np.float32)
    return torch.tensor(X), torch.tensor(y)


def huan_luyen(model, X, y, epochs=15):
    opt = torch.optim.Adam(model.parameters(), lr=0.003); loss_fn = nn.CrossEntropyLoss()
    for _ in range(epochs):
        perm = torch.randperm(len(X))
        for i in range(0, len(X), 64):
            b = perm[i:i + 64]; opt.zero_grad(); loss_fn(model(X[b]), y[b]).backward(); opt.step()
    return model


if __name__ == "__main__":
    rng = np.random.default_rng(3)
    Xtr, ytr = ve(rng, 1500, (4, 12)); Xte, yte = ve(rng, 1000, (0, 16))
    dense = nn.Sequential(nn.Flatten(), nn.Linear(256, 64), nn.ReLU(), nn.Linear(64, 2))
    cnn = nn.Sequential(nn.Conv2d(1, 8, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2), nn.Conv2d(8, 16, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2), nn.Flatten(), nn.Linear(16 * 4 * 4, 2))
    kq = {}
    for ten, m in (("dense", dense), ("cnn", cnn)):
        huan_luyen(m, Xtr, ytr, epochs=25); m.eval()
        with torch.no_grad():
            kq[ten] = ((m(Xte).argmax(1) == yte).float().mean().item(), sum(p.numel() for p in m.parameters()))
    print({k: (round(a, 3), n) for k, (a, n) in kq.items()})
    assert kq["cnn"][0] > kq["dense"][0] and kq["cnn"][0] > 0.8
    print("OK")
'''),
    ],
    ["Vì sao CNN ít tham số hơn mạng dày đặc trên ảnh?",
     "Padding và stride ảnh hưởng kích thước đầu ra thế nào?",
     "Max pooling đem lại tính chất gì?"]),

lesson("K6", 3, "6.S191 Lecture 3: Deep Computer Vision", 4,
    "Nhìn thị giác máy tính qua CNN: trích đặc trưng theo tầng, phân loại ảnh, phát hiện và phân đoạn ở mức ý tưởng; thực hành phân loại ảnh với augmentation và transfer learning ở mức khái niệm.",
    ["Tầng thấp học cạnh, tầng cao học bộ phận và vật thể",
     "Augmentation tăng dữ liệu bằng biến đổi giữ nhãn",
     "Transfer learning: tái dùng tầng đặc trưng đã huấn luyện",
     "Phát hiện (bounding box) và phân đoạn (từng pixel) khác phân loại",
     "Batch normalization và residual connection giúp mạng sâu"],
    s191(3, "Deep Computer Vision", "pqIcoskUuWs", "Toàn bộ video Lecture 3 và slide L3. Đọc Part 1 (MNIST) của Software Lab 2 để thấy CNN trong mã."),
    [fr("PyTorch docs: torchvision.transforms v2", "https://pytorch.org/vision/stable/transforms.html", "Mục Getting started with transforms v2",
        "Các phép augmentation sẵn có khi làm với ảnh thật trên Colab.")],
    [("6.S191 Software Lab 2, Part 1: MNIST", GH + "/tree/master/lab2", "Notebook PT_Part1_MNIST.ipynb trên Colab")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Vì sao lật ngang là augmentation hợp lệ cho ảnh mèo nhưng không hợp lệ cho ảnh chữ số? (b) Transfer learning từ một mạng đã huấn luyện trên ảnh tự nhiên sang ảnh X-quang: tầng nào nên giữ, tầng nào nên huấn luyện lại, vì sao? (c) Phân loại, phát hiện, phân đoạn khác nhau ở đầu ra thế nào? (d) Residual connection giải quyết khó khăn gì khi mạng rất sâu?",
       "Augmentation phải giữ nhãn. Tầng thấp học đặc trưng chung (cạnh, kết cấu).",
       "(a) Mèo lật vẫn là mèo; chữ số lật có thể thành ký hiệu khác hoặc không còn là chữ số đó. (b) Giữ các tầng đầu (cạnh, kết cấu chung), huấn luyện lại các tầng cuối và lớp phân loại vì đặc trưng cấp cao khác miền; nếu dữ liệu đủ nhiều có thể tinh chỉnh toàn bộ với learning rate nhỏ. (c) Phân loại: một nhãn cho ảnh; phát hiện: danh sách hộp kèm nhãn; phân đoạn: nhãn cho từng pixel. (d) Gradient biến mất và khó tối ưu khi quá sâu; đường tắt cho phép học phần dư và truyền gradient trực tiếp.",
       "Mỗi câu 2,5 điểm."),
    ex("van_dung", "code",
       "Trên bộ ảnh vuông và chữ thập của bài 2 (hoặc sinh lại), thêm augmentation xoay 90 độ và lật khi huấn luyện CNN; tập kiểm tra gồm hình đã xoay lật ngẫu nhiên. So độ chính xác có và không augmentation; có augmentation phải cao hơn hoặc bằng. Cài augmentation bằng torch.rot90 và torch.flip theo batch, không dùng torchvision.",
       "Áp augmentation ngẫu nhiên cho từng batch trong vòng huấn luyện; tập kiểm tra áp một lần cố định với seed.",
       "Bước 1: tái dùng hàm vẽ; biến hình chữ thập thành chữ L (không đối xứng xoay) để augmentation có tác dụng. Bước 2: hàm augment(xb). Bước 3: hai lần huấn luyện. Bước 4: so sánh.",
       "Augmentation đúng và chỉ trên tập huấn luyện (4 điểm). Tập kiểm tra biến đổi cố định (2 điểm). So sánh hai cấu hình (4 điểm).",
       r'''import numpy as np
import torch
from torch import nn

torch.manual_seed(4); torch.set_num_threads(2)


def ve(rng, n):
    X = np.zeros((n, 1, 16, 16), dtype=np.float32); y = rng.integers(0, 2, n)
    for i in range(n):
        s = rng.integers(6, 9); r, c = rng.integers(2, 14 - s + 1, 2)
        if y[i] == 0:
            X[i, 0, r:r + s, c:c + s] = 1
        else:
            X[i, 0, r:r + s, c] = 1; X[i, 0, r + s - 1, c:c + s] = 1      # chữ L, chỉ một hướng
    X += 0.2 * rng.normal(size=X.shape).astype(np.float32)
    return torch.tensor(X), torch.tensor(y)


def augment(xb, gen):
    k = int(torch.randint(0, 4, (1,), generator=gen)); xb = torch.rot90(xb, k, dims=(2, 3))
    if torch.rand(1, generator=gen) < 0.5:
        xb = torch.flip(xb, dims=(3,))
    return xb


def cnn():
    return nn.Sequential(nn.Conv2d(1, 8, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2), nn.Conv2d(8, 16, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2), nn.Flatten(), nn.Linear(256, 2))


def huan_luyen(model, X, y, aug, epochs=12):
    gen = torch.Generator().manual_seed(0); opt = torch.optim.Adam(model.parameters(), lr=0.003); loss_fn = nn.CrossEntropyLoss()
    for _ in range(epochs):
        perm = torch.randperm(len(X))
        for i in range(0, len(X), 64):
            b = perm[i:i + 64]; xb = augment(X[b], gen) if aug else X[b]
            opt.zero_grad(); loss_fn(model(xb), y[b]).backward(); opt.step()
    return model


if __name__ == "__main__":
    rng = np.random.default_rng(4)
    Xtr, ytr = ve(rng, 1500); Xte, yte = ve(rng, 1000)
    gen = torch.Generator().manual_seed(99)
    Xte = torch.cat([augment(Xte[i:i + 1], gen) for i in range(len(Xte))])
    kq = {}
    for ten, aug in (("không aug", False), ("có aug", True)):
        torch.manual_seed(4); m = huan_luyen(cnn(), Xtr, ytr, aug).eval()
        with torch.no_grad():
            kq[ten] = (m(Xte).argmax(1) == yte).float().mean().item()
    print({k: round(v, 3) for k, v in kq.items()})
    assert kq["có aug"] >= kq["không aug"] and kq["có aug"] > 0.9
    print("OK")
'''),
    ex("mo_rong", "code",
       "Mô phỏng transfer learning: huấn luyện CNN trên bài toán nguồn (vuông và chữ L, 1 500 ảnh) rồi dùng cho bài toán đích có ít dữ liệu (100 ảnh: tam giác và chữ T). So ba cách: (a) huấn luyện từ đầu trên 100 ảnh; (b) đóng băng phần conv của mạng nguồn, chỉ huấn luyện lớp dense mới; (c) tinh chỉnh toàn bộ với learning rate nhỏ. Báo độ chính xác trên 1 000 ảnh đích; (b) hoặc (c) phải tốt hơn (a).",
       "Đóng băng: requires_grad_(False) cho các tham số conv. Lớp dense mới thay cho lớp cuối.",
       "Bước 1: hai hàm vẽ. Bước 2: huấn luyện nguồn. Bước 3: ba cách trên đích với cùng số epoch. Bước 4: so sánh.",
       "Mạng nguồn và tách phần đặc trưng (3 điểm). Ba cách đúng kỹ thuật (4 điểm). So sánh và kết luận (3 điểm).",
       r'''import copy
import numpy as np
import torch
from torch import nn

torch.manual_seed(5); torch.set_num_threads(2)


def ve(rng, n, cap):
    X = np.zeros((n, 1, 16, 16), dtype=np.float32); y = rng.integers(0, 2, n)
    for i in range(n):
        s = rng.integers(6, 9); r, c = rng.integers(1, 15 - s + 1, 2); hinh = cap[y[i]]
        if hinh == "vuong":
            X[i, 0, r:r + s, c:c + s] = 1
        elif hinh == "L":
            X[i, 0, r:r + s, c] = 1; X[i, 0, r + s - 1, c:c + s] = 1
        elif hinh == "T":
            X[i, 0, r, c:c + s] = 1; X[i, 0, r:r + s, c + s // 2] = 1
        else:
            for d in range(s):
                X[i, 0, r + d, c + (s - 1 - d) // 2:c + s - (s - 1 - d) // 2] = 1
    X += 0.2 * rng.normal(size=X.shape).astype(np.float32)
    return torch.tensor(X), torch.tensor(y)


def dac_trung():
    return nn.Sequential(nn.Conv2d(1, 8, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2), nn.Conv2d(8, 16, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2), nn.Flatten())


def huan_luyen(model, X, y, epochs, lr, chi_tham_so=None):
    ps = chi_tham_so if chi_tham_so is not None else model.parameters()
    opt = torch.optim.Adam(ps, lr=lr); loss_fn = nn.CrossEntropyLoss()
    for _ in range(epochs):
        perm = torch.randperm(len(X))
        for i in range(0, len(X), 32):
            b = perm[i:i + 32]; opt.zero_grad(); loss_fn(model(X[b]), y[b]).backward(); opt.step()
    return model


def acc(model, X, y):
    model.eval()
    with torch.no_grad():
        return (model(X).argmax(1) == y).float().mean().item()


if __name__ == "__main__":
    rng = np.random.default_rng(5)
    Xs, ys = ve(rng, 1500, ("vuong", "L")); Xd, yd = ve(rng, 100, ("tam_giac", "T")); Xdt, ydt = ve(rng, 1000, ("tam_giac", "T"))
    nguon = nn.Sequential(dac_trung(), nn.Linear(256, 2)); huan_luyen(nguon, Xs, ys, 12, 0.003)
    torch.manual_seed(5); tu_dau = huan_luyen(nn.Sequential(dac_trung(), nn.Linear(256, 2)), Xd, yd, 30, 0.003)
    dong_bang = nn.Sequential(copy.deepcopy(nguon[0]), nn.Linear(256, 2)); dong_bang[0].requires_grad_(False)
    huan_luyen(dong_bang, Xd, yd, 30, 0.003, chi_tham_so=dong_bang[1].parameters())
    tinh_chinh = nn.Sequential(copy.deepcopy(nguon[0]), nn.Linear(256, 2)); huan_luyen(tinh_chinh, Xd, yd, 30, 0.0005)
    kq = {"từ đầu": acc(tu_dau, Xdt, ydt), "đóng băng": acc(dong_bang, Xdt, ydt), "tinh chỉnh": acc(tinh_chinh, Xdt, ydt)}
    print({k: round(v, 3) for k, v in kq.items()})
    assert max(kq["đóng băng"], kq["tinh chỉnh"]) > kq["từ đầu"]
    print("OK")
'''),
    ],
    ["Augmentation nào là hợp lệ phụ thuộc vào gì?",
     "Transfer learning giữ lại phần nào của mạng?",
     "Phân đoạn khác phát hiện ở đầu ra thế nào?"]),

lesson("K6", 4, "6.036 Week 11: Mạng hồi quy", 4.5,
    "Mô hình RNN cho chuỗi, lan truyền ngược theo thời gian, huấn luyện mô hình ngôn ngữ ở mức ký tự, và cơ chế cổng của LSTM.",
    ["Trạng thái ẩn tóm tắt quá khứ, trọng số chia sẻ qua thời gian",
     "Sequence-to-sequence và các dạng vào ra",
     "BPTT: trải mạng theo thời gian rồi lan truyền ngược",
     "Gradient biến mất hoặc bùng nổ theo độ dài chuỗi",
     "Cổng của LSTM giữ thông tin dài hạn"],
    oll("rnn", "Week 11: Recurrent Neural Networks", "BIZRv1goajo", "Toàn bộ mục Recurrent Neural Networks: 7 video từ Recurrent neural network model đến gating mechanisms and LSTM và các trang ghi chú."),
    [fr("PyTorch docs: nn.RNN, nn.LSTM", "https://pytorch.org/docs/stable/generated/torch.nn.LSTM.html", "Mô tả đầu vào, đầu ra và hình dạng tensor",
        "Tra hình dạng (seq, batch, feature) khi cài bài tập.")],
    [("6.036 Week 11 Exercises, Lab, Homework", OLL + "week11_homework", "Cần đăng nhập Open Learning Library")],
    [
    ex("nhan_biet", "tinh_toan",
       "RNN một chiều với trạng thái vô hướng h_t = tanh(w h_{t−1} + u x_t), h_0 = 0, w = 0,5, u = 1. Chuỗi vào x = (1, 0, −1). (a) Tính h_1, h_2, h_3 (làm tròn 3 chữ số). (b) Viết biểu thức ∂h_3/∂h_1 theo w và các đạo hàm tanh; với chuỗi dài T, đại lượng này chứa thừa số gì lặp lại T−1 lần, và hệ quả là gì khi |w| < 1 hay > 1? (c) LSTM giải quyết việc đó bằng cấu trúc nào?",
       "∂h_t/∂h_{t−1} = w (1 − h_t²). Tích của nhiều số nhỏ hơn 1 tiến về 0.",
       "(a) h_1 = tanh(1) ≈ 0,762; h_2 = tanh(0,381) ≈ 0,364; h_3 = tanh(0,182 − 1) = tanh(−0,818) ≈ −0,674. (b) ∂h_3/∂h_1 = w(1 − h_3²) · w(1 − h_2²); với T bước là tích T−1 thừa số dạng w(1 − h²); |w| < 1 thì gradient biến mất, |w| > 1 có thể bùng nổ. (c) Ô nhớ với đường cộng (không nhân lặp qua tanh) và các cổng quên, vào, ra điều khiển bằng sigmoid.",
       "(a) đúng (3 điểm). (b) biểu thức và hai hệ quả (5 điểm). (c) đúng (2 điểm)."),
    ex("van_dung", "code",
       "Cài RNN đơn giản bằng numpy với forward và BPTT cho bài toán tính parity (chẵn lẻ) của chuỗi bit độ dài 6: h_t = tanh(W_h h_{t−1} + W_x x_t + b), đầu ra sigmoid tại bước cuối, mất mát BCE. Kiểm gradient BPTT bằng sai phân hữu hạn trên vài phần tử (sai số tương đối dưới 1e-5). Sau đó kiểm cùng kiến trúc bằng torch.nn.RNN và autograd cho cùng mất mát trên cùng tham số.",
       "Lưu h_t của mọi bước; lan truyền ngược từ t = T về 1, cộng dồn gradient của W_h, W_x, b. Để so với torch, nạp cùng trọng số vào nn.RNN (weight_hh_l0, weight_ih_l0, bias) và đặt bias_hh bằng 0.",
       "Bước 1: forward lưu h. Bước 2: backward. Bước 3: kiểm sai phân. Bước 4: torch RNN với cùng trọng số, so mất mát.",
       "Forward và BPTT đúng (5 điểm). Kiểm sai phân (3 điểm). Khớp torch (2 điểm).",
       r'''import numpy as np
import torch
from torch import nn

H, T = 8, 6


def forward(X, p):
    N = X.shape[0]; hs = [np.zeros((N, H))]
    for t in range(T):
        hs.append(np.tanh(hs[-1] @ p["Wh"].T + X[:, t:t + 1] @ p["Wx"].T + p["b"]))
    z = hs[-1] @ p["Wo"].T + p["bo"]; a = 1 / (1 + np.exp(-z))
    return hs, a


def loss(X, y, p):
    a = np.clip(forward(X, p)[1], 1e-12, 1 - 1e-12); return float(-np.mean(y * np.log(a) + (1 - y) * np.log(1 - a)))


def backward(X, y, p):
    N = X.shape[0]; hs, a = forward(X, p); g = {k: np.zeros_like(v) for k, v in p.items()}
    dz = (a - y) / N; g["Wo"] = dz.T @ hs[-1]; g["bo"] = dz.sum(0)
    dh = dz @ p["Wo"]
    for t in range(T, 0, -1):
        dpre = dh * (1 - hs[t] ** 2)
        g["Wh"] += dpre.T @ hs[t - 1]; g["Wx"] += dpre.T @ X[:, t - 1:t]; g["b"] += dpre.sum(0)
        dh = dpre @ p["Wh"]
    return g


if __name__ == "__main__":
    rng = np.random.default_rng(6)
    X = rng.integers(0, 2, (32, T)).astype(float); y = (X.sum(1) % 2)[:, None]
    p = {"Wh": 0.3 * rng.normal(size=(H, H)), "Wx": 0.3 * rng.normal(size=(H, 1)), "b": np.zeros(H), "Wo": 0.3 * rng.normal(size=(1, H)), "bo": np.zeros(1)}
    g = backward(X, y, p); h = 1e-6
    for ten, idx in (("Wh", (1, 2)), ("Wx", (3, 0)), ("b", (4,)), ("Wo", (0, 5))):
        goc = p[ten][idx]; p[ten][idx] = goc + h; lp = loss(X, y, p); p[ten][idx] = goc - h; lm = loss(X, y, p); p[ten][idx] = goc
        so = (lp - lm) / (2 * h); assert abs(so - g[ten][idx]) / max(abs(so), 1e-8) < 1e-5, (ten, so, g[ten][idx])
    rnn = nn.RNN(1, H, batch_first=True).double(); out = nn.Linear(H, 1).double()
    with torch.no_grad():
        rnn.weight_hh_l0.copy_(torch.tensor(p["Wh"])); rnn.weight_ih_l0.copy_(torch.tensor(p["Wx"])); rnn.bias_ih_l0.copy_(torch.tensor(p["b"])); rnn.bias_hh_l0.zero_()
        out.weight.copy_(torch.tensor(p["Wo"])); out.bias.copy_(torch.tensor(p["bo"]))
    hseq, _ = rnn(torch.tensor(X)[:, :, None]); l_t = nn.BCEWithLogitsLoss()(out(hseq[:, -1]), torch.tensor(y))
    assert abs(l_t.item() - loss(X, y, p)) < 1e-9
    print("OK")
'''),
    ex("mo_rong", "code",
       "Huấn luyện mô hình ngôn ngữ mức ký tự bằng nn.LSTM trên một đoạn văn tiếng Việt ngắn tự viết (khoảng 600 ký tự, lặp lại vài lần để đủ dữ liệu): dự đoán ký tự tiếp theo, mất mát cross-entropy. Sau huấn luyện, (a) perplexity trên chính đoạn văn phải giảm rõ so với ban đầu; (b) sinh 80 ký tự từ một mồi và in ra; (c) so với nn.RNN cùng kích thước, LSTM đạt mất mát thấp hơn hoặc bằng sau cùng số bước.",
       "Perplexity = exp(cross-entropy trung bình). Sinh bằng lấy mẫu theo softmax với nhiệt độ 0,8. Dùng embedding ký tự.",
       "Bước 1: từ điển ký tự, chuỗi chỉ số. Bước 2: mô hình Embedding, LSTM, Linear. Bước 3: huấn luyện 150 bước với cửa sổ 40 ký tự. Bước 4: perplexity, sinh, so với RNN.",
       "Mô hình ngôn ngữ ký tự đúng (4 điểm). Perplexity và sinh văn bản (3 điểm). So sánh LSTM và RNN (3 điểm).",
       r'''import torch
from torch import nn

torch.manual_seed(7); torch.set_num_threads(2)
VAN = ("đội rồng làm bảng điểm cho lớp. đội hổ làm bot nhắc lịch học. đội phượng làm bản đồ phòng thi. "
       "mỗi đội có ba thành viên và một mentor. ban giám khảo chấm theo ý tưởng, kỹ thuật, demo và trình bày. ") * 4
chars = sorted(set(VAN)); idx = {c: i for i, c in enumerate(chars)}
data = torch.tensor([idx[c] for c in VAN]); V = len(chars); L = 40


class LM(nn.Module):
    def __init__(self, loai):
        super().__init__(); self.emb = nn.Embedding(V, 32)
        self.rnn = (nn.LSTM if loai == "lstm" else nn.RNN)(32, 96, batch_first=True); self.out = nn.Linear(96, V)

    def forward(self, x, h=None):
        o, h = self.rnn(self.emb(x), h); return self.out(o), h


def batch(gen, n=32):
    s = torch.randint(0, len(data) - L - 1, (n,), generator=gen)
    return torch.stack([data[i:i + L] for i in s]), torch.stack([data[i + 1:i + L + 1] for i in s])


def huan_luyen(loai, buoc=150):
    torch.manual_seed(7); gen = torch.Generator().manual_seed(7); m = LM(loai); opt = torch.optim.Adam(m.parameters(), lr=0.005); lf = nn.CrossEntropyLoss()
    x, y = batch(gen); dau = lf(m(x)[0].reshape(-1, V), y.reshape(-1)).item()
    for _ in range(buoc):
        x, y = batch(gen); opt.zero_grad(); loss = lf(m(x)[0].reshape(-1, V), y.reshape(-1)); loss.backward(); nn.utils.clip_grad_norm_(m.parameters(), 1.0); opt.step()
    return m, dau, loss.item()


def sinh(m, moi, n=80, nhiet=0.8):
    m.eval(); x = torch.tensor([[idx[c] for c in moi]]); h = None; ra = moi
    with torch.no_grad():
        for _ in range(n):
            logits, h = m(x, h); p = torch.softmax(logits[0, -1] / nhiet, 0); c = torch.multinomial(p, 1); ra += chars[c]; x = c[None]
    return ra


if __name__ == "__main__":
    lstm, dau, cuoi = huan_luyen("lstm"); rnn, _, cuoi_rnn = huan_luyen("rnn")
    import math
    print(f"perplexity LSTM: đầu {math.exp(dau):.1f}, cuối {math.exp(cuoi):.2f}; RNN cuối {math.exp(cuoi_rnn):.2f}")
    print("sinh:", sinh(lstm, "đội "))
    assert math.exp(cuoi) < math.exp(dau) / 3 and cuoi <= cuoi_rnn + 0.05
    print("OK")
'''),
    ],
    ["Trọng số của RNN được chia sẻ theo chiều nào?",
     "Vì sao gradient biến mất theo độ dài chuỗi?",
     "LSTM khác RNN thường ở cấu trúc nào?"]),

lesson("K6", 5, "6.S191 Lecture 2: Deep Sequence Modeling", 4,
    "Từ RNN tới attention và transformer: hạn chế của RNN, self-attention với query, key, value, positional encoding, và vì sao transformer thay thế RNN trong ngôn ngữ.",
    ["Mô hình chuỗi cần: thứ tự, độ dài thay đổi, phụ thuộc xa, chia sẻ tham số",
     "Self-attention tính trọng số giữa mọi cặp vị trí",
     "Query, key, value và softmax trên tích vô hướng chia √d",
     "Positional encoding đưa thứ tự vào attention",
     "Multi-head attention nhìn nhiều quan hệ cùng lúc"],
    s191(2, "Deep Sequence Modeling", "d02VkQ9MP44", "Toàn bộ video Lecture 2 và slide L2, chú ý nửa sau về attention."),
    [fr("6.390 notes, Chapter 9: Transformers", NOTES + "transformers.html", "Toàn bộ chương",
        "Công thức attention và kiến trúc transformer theo ký hiệu của MIT.")],
    [("6.S191 Software Lab 1, Part 2: Music Generation", GH + "/tree/master/lab1", "Notebook PT_Part2_Music_Generation.ipynb, làm ở bài 6")],
    [
    ex("nhan_biet", "tinh_toan",
       "Ba token với vector query, key, value 2 chiều: q₁ = (1, 0), k₁ = (1, 0), v₁ = (1, 2); q₂ = (0, 1), k₂ = (0, 1), v₂ = (3, 4); q₃ = (1, 1), k₃ = (1, 1), v₃ = (5, 6). (a) Tính ma trận điểm số QKᵀ/√2. (b) Tính trọng số attention của token 3 (softmax hàng 3, làm tròn 3 chữ số). (c) Tính đầu ra của token 3. (d) Nếu đổi chỗ token 1 và 2 trong chuỗi, đầu ra của token 3 đổi không; điều đó cho thấy cần gì?",
       "softmax(a, b, c) = e^a/(e^a + e^b + e^c)... Attention không có thứ tự nếu không có positional encoding.",
       "(a) Hàng 3: q₃·k = (1, 1, 2)/√2 ≈ (0,707; 0,707; 1,414). (b) e^0,707 ≈ 2,028; e^1,414 ≈ 4,113; tổng 8,169; trọng số ≈ (0,248; 0,248; 0,504). (c) 0,248(1, 2) + 0,248(3, 4) + 0,504(5, 6) ≈ (3,51; 4,51). (d) Không đổi vì tổng có trọng số không phụ thuộc thứ tự; vì thế cần positional encoding.",
       "(a) hàng 3 đúng (3 điểm). (b) và (c) đúng (5 điểm). (d) đúng (2 điểm)."),
    ex("van_dung", "code",
       "Cài scaled dot-product attention và multi-head attention bằng torch thuần (không dùng nn.MultiheadAttention), có mặt nạ nhân quả tuỳ chọn. Kiểm: (a) với mặt nạ nhân quả, đầu ra tại vị trí t không đổi khi thay đổi đầu vào ở vị trí sau t; (b) không mặt nạ, hoán vị thứ tự đầu vào làm hoán vị đầu ra tương ứng (bất biến hoán vị); (c) tổng trọng số mỗi hàng bằng 1; (d) so với nn.MultiheadAttention khi nạp cùng trọng số, sai khác dưới 1e-5.",
       "Mặt nạ: điền −inf vào vị trí j > i trước softmax. nn.MultiheadAttention gộp Wq, Wk, Wv vào in_proj_weight theo thứ tự q, k, v.",
       "Bước 1: hàm attention(Q, K, V, mask). Bước 2: lớp MHA tự viết với Wq, Wk, Wv, Wo. Bước 3: bốn kiểm tra.",
       "Attention và MHA đúng (4 điểm). Mặt nạ nhân quả đúng (2 điểm). Bất biến hoán vị và tổng hàng (2 điểm). Khớp torch (2 điểm).",
       r'''import math
import torch
from torch import nn

torch.manual_seed(8)


def attention(Q, K, V, causal=False):
    s = Q @ K.transpose(-2, -1) / math.sqrt(Q.shape[-1])
    if causal:
        T = Q.shape[-2]; s = s.masked_fill(torch.triu(torch.ones(T, T, dtype=torch.bool), 1), float("-inf"))
    w = torch.softmax(s, dim=-1); return w @ V, w


class MHA(nn.Module):
    def __init__(self, d, h):
        super().__init__(); self.h, self.dk = h, d // h
        self.Wq, self.Wk, self.Wv, self.Wo = (nn.Linear(d, d) for _ in range(4))

    def forward(self, x, causal=False):
        B, T, d = x.shape; tach = lambda z: z.view(B, T, self.h, self.dk).transpose(1, 2)
        o, _ = attention(tach(self.Wq(x)), tach(self.Wk(x)), tach(self.Wv(x)), causal)
        return self.Wo(o.transpose(1, 2).reshape(B, T, d))


if __name__ == "__main__":
    d, h, T = 16, 4, 6; m = MHA(d, h); x = torch.randn(1, T, d)
    y = m(x, causal=True); x2 = x.clone(); x2[0, 4:] += 5.0; y2 = m(x2, causal=True)
    assert torch.allclose(y[0, :4], y2[0, :4], atol=1e-6) and not torch.allclose(y[0, 4:], y2[0, 4:])
    perm = torch.randperm(T); assert torch.allclose(m(x)[0, perm], m(x[:, perm])[0], atol=1e-6)
    _, w = attention(torch.randn(2, T, 8), torch.randn(2, T, 8), torch.randn(2, T, 8)); assert torch.allclose(w.sum(-1), torch.ones(2, T))
    ref = nn.MultiheadAttention(d, h, batch_first=True)
    with torch.no_grad():
        ref.in_proj_weight.copy_(torch.cat([m.Wq.weight, m.Wk.weight, m.Wv.weight])); ref.in_proj_bias.copy_(torch.cat([m.Wq.bias, m.Wk.bias, m.Wv.bias]))
        ref.out_proj.weight.copy_(m.Wo.weight); ref.out_proj.bias.copy_(m.Wo.bias)
        assert torch.allclose(m(x), ref(x, x, x, need_weights=False)[0], atol=1e-5)
    print("OK")
'''),
    ex("mo_rong", "code",
       "Dựng một transformer decoder nhỏ (embedding + positional embedding học được, 2 khối gồm MHA nhân quả và MLP với residual và LayerNorm) và huấn luyện làm mô hình ngôn ngữ ký tự trên cùng đoạn văn của bài 4. In 80 ký tự sinh ra. Kiểm: perplexity trên đoạn huấn luyện dưới 1,5; trên một câu mới cùng văn phong, perplexity của mô hình đã huấn luyện thấp hơn mô hình chưa huấn luyện. In thêm perplexity khi bỏ positional embedding và nhận xét (trên văn bản lặp đã thuộc lòng, chênh lệch có thể rất nhỏ; đừng kết luận vội).",
       "Dùng nn.TransformerEncoderLayer với mặt nạ nhân quả (is_causal hoặc mask) để gọn, hoặc MHA tự viết của bài tập 2. LayerNorm trước hay sau đều được, ghi rõ.",
       "Bước 1: lớp GPTNho(dung_pos). Bước 2: huấn luyện 150 bước như bài 4. Bước 3: perplexity trên đoạn huấn luyện và câu mới, so với mô hình chưa huấn luyện. Bước 4: sinh; in cả bản không positional embedding.",
       "Kiến trúc đúng với residual và LayerNorm (4 điểm). Mặt nạ nhân quả (2 điểm). Perplexity trên câu mới so với mô hình chưa huấn luyện, sinh văn bản, nhận xét về positional embedding (4 điểm).",
       r'''import math
import torch
from torch import nn

torch.manual_seed(9); torch.set_num_threads(2)
VAN = ("đội rồng làm bảng điểm cho lớp. đội hổ làm bot nhắc lịch học. đội phượng làm bản đồ phòng thi. "
       "mỗi đội có ba thành viên và một mentor. ban giám khảo chấm theo ý tưởng, kỹ thuật, demo và trình bày. ") * 4
chars = sorted(set(VAN)); idx = {c: i for i, c in enumerate(chars)}; data = torch.tensor([idx[c] for c in VAN]); V = len(chars); L = 40


class GPTNho(nn.Module):
    def __init__(self, dung_pos=True, d=64):
        super().__init__(); self.dung_pos = dung_pos; self.emb = nn.Embedding(V, d); self.pos = nn.Embedding(L, d)
        self.khoi = nn.ModuleList([nn.TransformerEncoderLayer(d, 4, 128, dropout=0.0, batch_first=True, norm_first=True) for _ in range(2)])
        self.ln = nn.LayerNorm(d); self.out = nn.Linear(d, V)

    def forward(self, x):
        T = x.shape[1]; h = self.emb(x)
        if self.dung_pos:
            h = h + self.pos(torch.arange(T))
        mask = nn.Transformer.generate_square_subsequent_mask(T)
        for k in self.khoi:
            h = k(h, src_mask=mask, is_causal=True)
        return self.out(self.ln(h))


def batch(gen, n=32):
    s = torch.randint(0, len(data) - L - 1, (n,), generator=gen)
    return torch.stack([data[i:i + L] for i in s]), torch.stack([data[i + 1:i + L + 1] for i in s])


def ppl(m, van):
    m.eval(); x = torch.tensor([[idx.get(c, 0) for c in van]])
    with torch.no_grad():
        return math.exp(nn.CrossEntropyLoss()(m(x[:, :-1][:, -L:] if x.shape[1] - 1 > L else x[:, :-1]).reshape(-1, V), x[:, 1:][:, -L:].reshape(-1) if x.shape[1] - 1 > L else x[:, 1:].reshape(-1)).item())


def huan_luyen(dung_pos, buoc=150):
    torch.manual_seed(9); gen = torch.Generator().manual_seed(9); m = GPTNho(dung_pos); opt = torch.optim.AdamW(m.parameters(), lr=0.003); lf = nn.CrossEntropyLoss()
    if buoc == 0:
        return m, float("nan")
    for _ in range(buoc):
        x, y = batch(gen); opt.zero_grad(); loss = lf(m(x).reshape(-1, V), y.reshape(-1)); loss.backward(); nn.utils.clip_grad_norm_(m.parameters(), 1.0); opt.step()
    return m, loss.item()


def sinh(m, moi, n=80):
    m.eval(); x = torch.tensor([[idx[c] for c in moi]])
    with torch.no_grad():
        for _ in range(n):
            p = torch.softmax(m(x[:, -L:])[0, -1] / 0.8, 0); x = torch.cat([x, torch.multinomial(p, 1)[None]], 1)
    return "".join(chars[i] for i in x[0])


if __name__ == "__main__":
    m, l_pos = huan_luyen(True); _, l_khong = huan_luyen(False); chua, _ = huan_luyen(True, buoc=0)
    cau_moi = "đội hổ làm bản đồ phòng thi cho lớp. mỗi đội có một mentor."
    print(f"perplexity cuối: có pos {math.exp(l_pos):.2f}, không pos {math.exp(l_khong):.2f} (văn bản lặp đã thuộc, chênh lệch nhỏ)")
    print(f"câu mới: chưa huấn luyện {ppl(chua, cau_moi):.1f}, đã huấn luyện {ppl(m, cau_moi):.2f}")
    print("sinh:", sinh(m, "đội "))
    assert math.exp(l_pos) < 1.5 and ppl(m, cau_moi) < ppl(chua, cau_moi)
    print("OK")
'''),
    ],
    ["Self-attention khác RNN ở cách truy cập quá khứ thế nào?",
     "Vì sao chia điểm số cho √d?",
     "Không có positional encoding thì attention thiếu gì?"]),
]
