from common import lesson, ex, fr, src
from lessons_a import s191, lab, GH, OPENED

LESSONS = [
lesson("K6", 11, "6.S191 Lecture 5: Deep Reinforcement Learning", 3.5,
    "Nối RL dạng bảng của 6.036 với học sâu: Q-network, policy gradient (REINFORCE), lợi thế và baseline; cài REINFORCE bằng PyTorch trên môi trường tự viết.",
    ["Q-learning sâu xấp xỉ Q bằng mạng, cần replay và mạng đích",
     "Policy gradient tối ưu trực tiếp chính sách ngẫu nhiên",
     "REINFORCE: gradient của log π nhân với lợi nhuận",
     "Baseline giảm phương sai mà không làm chệch",
     "Khám phá đến từ tính ngẫu nhiên của chính sách"],
    s191(5, "Deep Reinforcement Learning", "1ij3dweHu-0", "Toàn bộ video Lecture 5 và slide L5."),
    [fr("6.390 notes, Chapter 12: Reinforcement Learning", "https://introml.mit.edu/notes/reinforcement_learning.html", "Mục về Q-learning với xấp xỉ hàm",
        "Cầu nối giữa Q dạng bảng và Q-network.")],
    [("6.S191 Lecture 5 slide", "https://introtodeeplearning.com/2026/slides/6S191_MIT_DeepLearning_L5.pdf", "Đọc lại các slide về policy gradient trước khi làm bài tập")],
    [
    ex("nhan_biet", "tinh_toan",
       "(a) Viết công thức ước lượng gradient REINFORCE cho một tập (episode) gồm T bước. (b) Vì sao trừ baseline b không phụ thuộc hành động không làm chệch ước lượng (nêu ý chứng minh bằng kỳ vọng của ∇log π)? (c) Một chính sách softmax trên 2 hành động với logits (1, 0) chọn hành động 1 với xác suất bao nhiêu; nếu tập đó được thưởng cao, gradient đẩy logit nào lên? (d) Vì sao Q-learning sâu cần replay buffer?",
       "E_a~π[∇log π(a)] = Σ ∇π(a) = ∇Σπ(a) = ∇1 = 0. Softmax(1, 0) = (e/(e+1), 1/(e+1)).",
       "(a) ∇J ≈ Σ_t ∇log π(a_t|s_t) G_t với G_t là lợi nhuận từ t. (b) E[b ∇log π] = b Σ_a π ∇log π = b Σ ∇π = b ∇(Σπ) = 0 nên trừ b không đổi kỳ vọng, chỉ giảm phương sai. (c) e/(e+1) ≈ 0,731; thưởng cao thì tăng log π của hành động đã chọn, tức logit 1 lên. (d) Phá tương quan giữa các mẫu liên tiếp và tái dùng dữ liệu, giúp huấn luyện mạng ổn định hơn.",
       "(a) đúng (2 điểm). (b) chứng minh ý chính (4 điểm). (c) và (d) đúng (4 điểm)."),
    ex("van_dung", "code",
       "Viết môi trường đơn giản không cần thư viện ngoài: xe trên trục số từ vị trí ngẫu nhiên trong [−1, 1], hành động trái hoặc phải di chuyển 0,1 kèm nhiễu, thưởng +1 khi vào đoạn [−0,05; 0,05] (kết thúc), −0,01 mỗi bước, tối đa 50 bước. Cài REINFORCE với chính sách softmax trên trạng thái (vị trí), baseline là trung bình lợi nhuận chạy. Kiểm: tỉ lệ thành công trong 200 tập đánh giá sau huấn luyện trên 0,9 và cao hơn trước huấn luyện.",
       "Chính sách: Linear(1, 16), Tanh, Linear(16, 2), softmax; lấy mẫu bằng torch.distributions.Categorical; mất mát là −Σ log π(a_t) (G_t − b).",
       "Bước 1: lớp môi trường với reset và step. Bước 2: chính sách và vòng REINFORCE 400 tập, γ = 0,99. Bước 3: đánh giá tham lam trước và sau.",
       "Môi trường đúng đặc tả (3 điểm). REINFORCE với baseline đúng (5 điểm). Đánh giá trước sau (2 điểm).",
       r'''import numpy as np
import torch
from torch import nn

torch.manual_seed(18); torch.set_num_threads(2)


class Xe:
    def __init__(self, rng): self.rng = rng

    def reset(self):
        self.x = float(self.rng.uniform(-1, 1)); self.t = 0; return self.x

    def step(self, a):
        self.x += (0.1 if a == 1 else -0.1) + float(self.rng.normal(0, 0.02)); self.t += 1
        xong = abs(self.x) <= 0.05; return self.x, (1.0 if xong else -0.01), xong or self.t >= 50


def chay(env, pi, tham_lam, gen=None):
    s = env.reset(); log_ps, rs = [], []; xong = False
    while not xong:
        logits = pi(torch.tensor([[s]], dtype=torch.float32))
        if tham_lam:
            a = int(logits.argmax())
        else:
            dist = torch.distributions.Categorical(logits=logits); a_t = dist.sample(); log_ps.append(dist.log_prob(a_t)); a = int(a_t)
        s, r, xong = env.step(a); rs.append(r)
    return log_ps, rs


def danh_gia(env, pi, n=200):
    return float(np.mean([chay(env, pi, True)[1][-1] == 1.0 for _ in range(n)]))


if __name__ == "__main__":
    rng = np.random.default_rng(18); env = Xe(rng)
    pi = nn.Sequential(nn.Linear(1, 16), nn.Tanh(), nn.Linear(16, 2)); opt = torch.optim.Adam(pi.parameters(), lr=0.02)
    truoc = danh_gia(env, pi); baseline = 0.0
    for ep in range(400):
        log_ps, rs = chay(env, pi, False)
        G = []; g = 0.0
        for r in reversed(rs):
            g = r + 0.99 * g; G.append(g)
        G = torch.tensor(G[::-1]); baseline = 0.9 * baseline + 0.1 * G[0].item()
        opt.zero_grad(); (-(torch.stack(log_ps).squeeze() * (G - baseline)).sum()).backward(); opt.step()
    sau = danh_gia(env, pi)
    print(f"tỉ lệ thành công: trước {truoc:.2f}, sau {sau:.2f}")
    assert sau > 0.9 and sau > truoc
    print("OK")
'''),
    ex("mo_rong", "code",
       "Cài Q-learning sâu tối giản cho cùng môi trường xe: Q-network Linear(1,32) ReLU Linear(32,2), replay buffer 5 000 chuyển tiếp, mạng đích cập nhật mỗi 100 bước, epsilon-greedy giảm dần, mất mát Huber. Đánh giá mỗi 50 tập và giữ lại bản mạng tốt nhất (DQN hay dao động, bản cuối có thể kém bản tốt nhất). Kiểm: tỉ lệ thành công của bản tốt nhất trên 0,9; in cả bản cuối và tập đầu tiên đạt 0,9 để so với REINFORCE của bài tập 2.",
       "Mục tiêu: r + γ max Q_đích(s') (1 − xong). Lấy mẫu batch 64 từ buffer sau khi có 500 chuyển tiếp.",
       "Bước 1: tái dùng môi trường. Bước 2: vòng tương tác và cập nhật. Bước 3: đánh giá mỗi 50 tập, lưu state_dict tốt nhất, ghi tập đầu tiên đạt 0,9. Bước 4: assert trên bản tốt nhất; in bản cuối để thấy dao động.",
       "Replay buffer và mạng đích đúng (4 điểm). Cập nhật Q với Huber và mặt nạ kết thúc (3 điểm). Giữ bản tốt nhất, đánh giá và so sánh (3 điểm).",
       r'''import random
from collections import deque
import numpy as np
import torch
from torch import nn

torch.manual_seed(19); random.seed(19); torch.set_num_threads(2)


class Xe:
    def __init__(self, rng): self.rng = rng

    def reset(self):
        self.x = float(self.rng.uniform(-1, 1)); self.t = 0; return self.x

    def step(self, a):
        self.x += (0.1 if a == 1 else -0.1) + float(self.rng.normal(0, 0.02)); self.t += 1
        xong = abs(self.x) <= 0.05; return self.x, (1.0 if xong else -0.01), xong or self.t >= 50


def danh_gia(env, q, n=200):
    ok = 0
    for _ in range(n):
        s = env.reset(); xong = False
        while not xong:
            with torch.no_grad():
                a = int(q(torch.tensor([[s]])).argmax())
            s, r, xong = env.step(a)
        ok += r == 1.0
    return ok / n


if __name__ == "__main__":
    rng = np.random.default_rng(19); env = Xe(rng)
    q = nn.Sequential(nn.Linear(1, 32), nn.ReLU(), nn.Linear(32, 2)); q_dich = nn.Sequential(nn.Linear(1, 32), nn.ReLU(), nn.Linear(32, 2)); q_dich.load_state_dict(q.state_dict())
    opt = torch.optim.Adam(q.parameters(), lr=0.001); buf = deque(maxlen=5000); huber = nn.SmoothL1Loss(); buoc = 0; dat_tu = None; tot = (0.0, None)
    for ep in range(600):
        s = env.reset(); xong = False; eps = max(0.05, 1 - ep / 300)
        while not xong:
            a = random.randrange(2) if random.random() < eps else int(q(torch.tensor([[s]])).argmax())
            s2, r, xong = env.step(a); buf.append((s, a, r, s2, float(xong and r == 1.0))); s = s2; buoc += 1
            if len(buf) >= 500:
                b = random.sample(buf, 64); S, A, R, S2, D = (torch.tensor(x, dtype=torch.float32) for x in zip(*b))
                with torch.no_grad():
                    muc_tieu = R + 0.99 * q_dich(S2[:, None]).max(1).values * (1 - D)
                opt.zero_grad(); huber(q(S[:, None]).gather(1, A.long()[:, None]).squeeze(1), muc_tieu).backward(); opt.step()
            if buoc % 100 == 0:
                q_dich.load_state_dict(q.state_dict())
        if ep % 50 == 49:
            diem = danh_gia(env, q, 100)
            if diem > tot[0]:
                tot = (diem, {k: v.clone() for k, v in q.state_dict().items()})
            if dat_tu is None and diem >= 0.9:
                dat_tu = ep + 1
    cuoi = danh_gia(env, q); q.load_state_dict(tot[1]); tot_nhat = danh_gia(env, q)
    print(f"DQN: bản cuối {cuoi:.2f}, bản tốt nhất {tot_nhat:.2f}; đạt 0,9 từ tập {dat_tu} (REINFORCE bài 2 dùng 400 tập)")
    assert tot_nhat > 0.9
    print("OK")
'''),
    ],
    ["REINFORCE cập nhật chính sách theo tín hiệu gì?",
     "Baseline giúp gì và không làm hỏng gì?",
     "Replay buffer và mạng đích giải quyết vấn đề nào?"]),

lesson("K6", 12, "6.S191 Lecture 6: New Frontiers", 3,
    "Nhận diện các giới hạn của học sâu được nêu trong bài giảng (dữ liệu, tổng quát hoá, độ không chắc chắn, đối kháng) và các hướng mới; thực hành đo độ không chắc chắn và tạo ví dụ đối kháng trên mạng của mình.",
    ["Mạng có thể tự tin sai trên dữ liệu ngoài phân phối",
     "Ensemble và dropout lúc dự đoán ước lượng độ không chắc chắn",
     "Ví dụ đối kháng: nhiễu nhỏ đổi dự đoán",
     "Ghi lại các hướng mới mà bài giảng năm nay nêu"],
    s191(6, "New Frontiers", "ev7cLSd-ySE", "Toàn bộ video Lecture 6 và slide L6. Ghi ra ba giới hạn và ba hướng mới mà bài giảng nêu, kèm số slide.",
         "Nội dung mục New Frontiers thay đổi theo năm; ba ý cần học bên dưới là chủ đề để tự kiểm, không phải tóm tắt bài giảng."),
    [fr("6.S191 Lecture 6 slide", "https://introtodeeplearning.com/2026/slides/6S191_MIT_DeepLearning_L6.pdf", "Toàn bộ slide",
        "Để đối chiếu các giới hạn và hướng mới đã ghi.")],
    [("6.S191 Lecture 6", "https://introtodeeplearning.com/2026/index.html", "Không có bài tập kèm; làm bài tập tự soạn bên dưới")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Sau khi xem Lecture 6, lập bảng hai cột: cột trái ba giới hạn của học sâu mà bài giảng nêu (ghi số slide), cột phải mỗi giới hạn một ví dụ từ các sản phẩm K4, K5 của bạn hoặc từ cuộc thi bạn nhắm tới. Thêm một đoạn ngắn: hướng mới nào trong bài giảng bạn muốn thử trong R7 hoặc K7 và vì sao.",
       "Nếu một giới hạn không áp dụng cho sản phẩm của bạn, ghi rõ vì sao thay vì bịa ví dụ.",
       "Mẫu: giới hạn về dữ liệu (cần nhiều dữ liệu có nhãn) → sản phẩm K5 chỉ có vài nghìn hàng; giới hạn tổng quát hoá ngoài phân phối → app K4 nhận ảnh từ điện thoại khác với ảnh huấn luyện; độ không chắc chắn → mô hình xếp loại không báo khi gặp hồ sơ lạ. Hướng muốn thử: học với ít nhãn hoặc tinh chỉnh mô hình có sẵn trong K7.",
       "Ba giới hạn có số slide và ví dụ gắn với sản phẩm thật (7 điểm). Hướng mới có lý do (3 điểm)."),
    ex("van_dung", "code",
       "Đo độ không chắc chắn bằng deep ensemble: huấn luyện 5 mạng MLP với seed khác nhau trên dữ liệu phân loại 2 chiều chỉ phủ vùng [−1, 1]² với biên hình sin (x₂ > 0,5·sin 3x₁), là biên không ngoại suy được một cách hiển nhiên. Trên lưới điểm trải tới [−3, 3]², tính (a) xác suất trung bình của ensemble và (b) độ bất đồng (độ lệch chuẩn của xác suất giữa 5 mạng). Kiểm: độ bất đồng trung bình ở vùng ngoài phân phối (|x| > 2) lớn hơn ở vùng trong phân phối ít nhất 2 lần; một mạng đơn vẫn cho xác suất rất tự tin (gần 0 hoặc 1) ở vùng ngoài trên 50% điểm.",
       "Ensemble: list 5 mô hình, dự đoán rồi stack. Vùng ngoài: điểm có max(|x₁|, |x₂|) > 2.",
       "Bước 1: dữ liệu trong [−1, 1]². Bước 2: 5 mạng huấn luyện 300 bước. Bước 3: lưới và hai thống kê. Bước 4: assert.",
       "Ensemble đúng (3 điểm). Hai thống kê trong và ngoài phân phối (4 điểm). Chỉ ra mạng đơn tự tin sai (3 điểm).",
       r'''import numpy as np
import torch
from torch import nn

torch.set_num_threads(2)


def mang(seed):
    torch.manual_seed(seed); return nn.Sequential(nn.Linear(2, 32), nn.ReLU(), nn.Linear(32, 32), nn.ReLU(), nn.Linear(32, 1))


if __name__ == "__main__":
    rng = np.random.default_rng(20)
    X = torch.tensor(rng.uniform(-1, 1, (600, 2)), dtype=torch.float32); y = ((X[:, 1] > 0.5 * torch.sin(3 * X[:, 0])).float())[:, None]
    models = []
    for seed in range(5):
        m = mang(seed); opt = torch.optim.Adam(m.parameters(), lr=0.01); lf = nn.BCEWithLogitsLoss()
        for _ in range(300):
            opt.zero_grad(); lf(m(X), y).backward(); opt.step()
        models.append(m.eval())
    g = torch.tensor(np.stack(np.meshgrid(np.linspace(-3, 3, 61), np.linspace(-3, 3, 61)), -1).reshape(-1, 2), dtype=torch.float32)
    with torch.no_grad():
        P = torch.stack([torch.sigmoid(m(g))[:, 0] for m in models])
    bat_dong = P.std(0).numpy(); ngoai = (g.abs().max(1).values > 2).numpy(); trong = (g.abs().max(1).values <= 1).numpy()
    tu_tin_don = np.mean((P[0].numpy()[ngoai] < 0.05) | (P[0].numpy()[ngoai] > 0.95))
    print(f"bất đồng: trong {bat_dong[trong].mean():.3f}, ngoài {bat_dong[ngoai].mean():.3f}; mạng đơn tự tin ở vùng ngoài: {tu_tin_don:.2f}")
    assert bat_dong[ngoai].mean() > 2 * bat_dong[trong].mean() and tu_tin_don > 0.5
    print("OK")
'''),
    ex("mo_rong", "code",
       "Tạo ví dụ đối kháng bằng FGSM cho CNN phân loại vuông và chữ L của bài 3: với ảnh được phân loại đúng, cộng ε·sign(∇ₓ loss) với ε = 0,3 (ảnh trong [0, 1] cộng nhiễu; thử trước ε = 0,1 để thấy CNN này khá bền với nhiễu nhỏ). Kiểm: độ chính xác trên ảnh đối kháng giảm ít nhất 30 điểm phần trăm so với ảnh gốc, trong khi nhiễu ngẫu nhiên cùng biên độ ε giảm dưới 10 điểm. Sau đó huấn luyện đối kháng (trộn ảnh FGSM vào mỗi batch) và kiểm độ chính xác trên ảnh đối kháng tăng lên.",
       "requires_grad_ trên ảnh, lấy grad theo đầu vào. Huấn luyện đối kháng: mỗi batch sinh FGSM từ mô hình hiện tại rồi huấn luyện trên cả hai.",
       "Bước 1: dữ liệu và CNN như bài 3. Bước 2: hàm fgsm. Bước 3: ba độ chính xác: gốc, đối kháng, nhiễu ngẫu nhiên. Bước 4: huấn luyện đối kháng và đo lại.",
       "FGSM đúng (4 điểm). So với nhiễu ngẫu nhiên (2 điểm). Huấn luyện đối kháng có cải thiện (4 điểm).",
       r'''import numpy as np
import torch
from torch import nn

torch.manual_seed(21); torch.set_num_threads(2)


def ve(rng, n):
    X = np.zeros((n, 1, 16, 16), dtype=np.float32); y = rng.integers(0, 2, n)
    for i in range(n):
        s = rng.integers(6, 9); r, c = rng.integers(2, 14 - s + 1, 2)
        if y[i] == 0:
            X[i, 0, r:r + s, c:c + s] = 1
        else:
            X[i, 0, r:r + s, c] = 1; X[i, 0, r + s - 1, c:c + s] = 1
    X += 0.1 * rng.normal(size=X.shape).astype(np.float32)
    return torch.tensor(X), torch.tensor(y)


def cnn():
    return nn.Sequential(nn.Conv2d(1, 8, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2), nn.Conv2d(8, 16, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2), nn.Flatten(), nn.Linear(256, 2))


def fgsm(m, X, y, eps):
    X = X.clone().requires_grad_(True); nn.CrossEntropyLoss()(m(X), y).backward()
    return (X + eps * X.grad.sign()).detach()


def acc(m, X, y):
    m.eval()
    with torch.no_grad():
        return (m(X).argmax(1) == y).float().mean().item()


def huan_luyen(m, X, y, doi_khang, epochs=10, eps=0.3):
    opt = torch.optim.Adam(m.parameters(), lr=0.003); lf = nn.CrossEntropyLoss()
    for _ in range(epochs):
        perm = torch.randperm(len(X))
        for i in range(0, len(X), 64):
            b = perm[i:i + 64]; xb, yb = X[b], y[b]
            if doi_khang:
                m.eval(); xb = torch.cat([xb, fgsm(m, xb, yb, eps)]); yb = torch.cat([yb, yb])
            m.train(); opt.zero_grad(); lf(m(xb), yb).backward(); opt.step()
    return m


if __name__ == "__main__":
    rng = np.random.default_rng(21); Xtr, ytr = ve(rng, 1500); Xte, yte = ve(rng, 600); eps = 0.3
    m = huan_luyen(cnn(), Xtr, ytr, False)
    goc = acc(m, Xte, yte); m.eval(); X_adv = fgsm(m, Xte, yte, eps); adv = acc(m, X_adv, yte)
    ngau = acc(m, Xte + eps * torch.sign(torch.randn_like(Xte)), yte)
    print(f"gốc {goc:.2f}, FGSM {adv:.2f}, nhiễu ngẫu nhiên {ngau:.2f}")
    assert goc - adv >= 0.3 and goc - ngau < 0.1
    torch.manual_seed(21); m2 = huan_luyen(cnn(), Xtr, ytr, True); m2.eval()
    adv2 = acc(m2, fgsm(m2, Xte, yte, eps), yte)
    print(f"sau huấn luyện đối kháng: FGSM {adv2:.2f}")
    assert adv2 > adv + 0.15
    print("OK")
'''),
    ],
    ["Mạng đơn thể hiện độ không chắc chắn kém ở đâu?",
     "Ensemble ước lượng độ không chắc chắn bằng cách nào?",
     "Ví dụ đối kháng khác nhiễu ngẫu nhiên thế nào?"]),

lesson("K6", 13, "6.S191 Software Lab 3: Fine-Tune an LLM", 5,
    "Làm Lab 3 trên Colab: tinh chỉnh một mô hình ngôn ngữ có sẵn bằng LoRA, đánh giá bằng mô hình khác; hiểu vì sao tinh chỉnh tham số hiệu quả (PEFT) phù hợp với GPU nhỏ.",
    ["Tinh chỉnh toàn bộ tốn bộ nhớ gấp nhiều lần tham số",
     "LoRA thêm hai ma trận hạng thấp vào lớp tuyến tính, đóng băng gốc",
     "Số tham số huấn luyện giảm hàng trăm lần",
     "Đánh giá mô hình ngôn ngữ bằng mô hình chấm hoặc bộ test",
     "Chuẩn bị dữ liệu tinh chỉnh: cặp chỉ dẫn và trả lời"],
    lab(3, "Fine-Tune an LLM", "Notebook LLM_Finetuning.ipynb. Cần GPU trên Colab; đọc README của lab về mô hình và dữ liệu được dùng trước khi chạy."),
    [fr("Hugging Face PEFT docs: LoRA", "https://huggingface.co/docs/peft/main/en/conceptual_guides/lora", "Mục LoRA conceptual guide",
        "Công thức và siêu tham số r, alpha của LoRA; dùng lại ở K7.")],
    [("6.S191 Lab 3", GH + "/tree/master/lab3", "Các ô TODO trong notebook; thư mục solutions có bản hoàn chỉnh")],
    [
    ex("nhan_biet", "tinh_toan",
       "Một lớp tuyến tính 4 096 × 4 096. (a) Số tham số của lớp. (b) LoRA hạng r = 8 thêm bao nhiêu tham số huấn luyện và bằng bao nhiêu phần trăm? (c) Với mô hình 1 tỷ tham số float16 (2 byte), tinh chỉnh toàn bộ bằng Adam cần xấp xỉ bao nhiêu GB cho tham số, gradient và hai trạng thái Adam (float32)? So với RTX 5070 12 GB. (d) LoRA tiết kiệm phần nào trong (c)?",
       "LoRA: W + BA với B (d×r), A (r×d). Adam giữ hai trạng thái float32 cho mỗi tham số huấn luyện.",
       "(a) 16 777 216. (b) 2 × 4 096 × 8 = 65 536, khoảng 0,39%. (c) Tham số 2 GB; gradient 2 GB (fp16) hoặc 4 GB (fp32); hai trạng thái Adam 8 GB; tổng 12 đến 14 GB chưa kể kích hoạt, vượt 12 GB. (d) Gradient và trạng thái Adam chỉ cho tham số LoRA (vài chục MB); còn lại là trọng số gốc đóng băng 2 GB, vừa GPU 12 GB.",
       "(a) và (b) đúng (4 điểm). (c) ước lượng hợp lý có nêu giả định (4 điểm). (d) đúng (2 điểm)."),
    ex("van_dung", "code",
       "Cài lớp LoRALinear bọc một nn.Linear đã đóng băng: y = Wx + b + (α/r)·B(Ax), A khởi tạo ngẫu nhiên nhỏ, B khởi tạo 0. Kiểm: (a) lúc đầu đầu ra bằng đúng lớp gốc; (b) chỉ A và B có requires_grad; (c) áp vào transformer ký tự của bài 5 đã huấn luyện trên văn bản 1, tinh chỉnh LoRA trên văn bản 2 (văn phong khác) với r = 4: mất mát trên văn bản 2 giảm, số tham số huấn luyện dưới 5% tổng; (d) hàm merge trả về lớp Linear thường với W + (α/r)BA cho cùng đầu ra.",
       "Thay các nn.Linear trong khối attention và MLP bằng LoRALinear qua duyệt named_modules. Đóng băng toàn bộ trước, rồi bật grad cho A, B.",
       "Bước 1: lớp LoRALinear và merge. Bước 2: huấn luyện mô hình gốc trên văn bản 1 (100 bước). Bước 3: bọc LoRA, đếm tham số, tinh chỉnh 100 bước trên văn bản 2. Bước 4: kiểm bốn điều.",
       "LoRALinear đúng với khởi tạo B = 0 (3 điểm). Đóng băng đúng và đếm tham số (3 điểm). Tinh chỉnh có hiệu quả và merge đúng (4 điểm).",
       r'''import math
import torch
from torch import nn

torch.manual_seed(22); torch.set_num_threads(2); torch.backends.mha.set_fastpath_enabled(False)   # đường chạy nhanh làm lệch số khi đóng băng tham số
VAN1 = ("đội rồng làm bảng điểm cho lớp. đội hổ làm bot nhắc lịch học. mỗi đội có ba thành viên và một mentor. ") * 6
VAN2 = ("kính gửi ban tổ chức, nhóm chúng tôi xin nộp sản phẩm đúng hạn. trân trọng cảm ơn ban giám khảo. ") * 6
chars = sorted(set(VAN1 + VAN2)); idx = {c: i for i, c in enumerate(chars)}; V = len(chars); L = 32


class LoRALinear(nn.Module):
    def __init__(self, goc, r=4, alpha=8):
        super().__init__(); self.goc = goc; self.goc.requires_grad_(False); self.scale = alpha / r
        self.A = nn.Parameter(torch.randn(r, goc.in_features) * 0.01); self.B = nn.Parameter(torch.zeros(goc.out_features, r))

    @property
    def weight(self):      # TransformerEncoderLayer đọc thuộc tính này để chọn đường chạy nhanh
        return self.goc.weight

    @property
    def bias(self):
        return self.goc.bias

    def forward(self, x):
        return self.goc(x) + self.scale * (x @ self.A.T @ self.B.T)

    def merge(self):
        lop = nn.Linear(self.goc.in_features, self.goc.out_features)
        with torch.no_grad():
            lop.weight.copy_(self.goc.weight + self.scale * self.B @ self.A); lop.bias.copy_(self.goc.bias)
        return lop


class GPTNho(nn.Module):
    def __init__(self, d=64):
        super().__init__(); self.emb = nn.Embedding(V, d); self.pos = nn.Embedding(L, d)
        self.khoi = nn.ModuleList([nn.TransformerEncoderLayer(d, 4, 128, dropout=0.0, batch_first=True, norm_first=True) for _ in range(2)])
        self.ln = nn.LayerNorm(d); self.out = nn.Linear(d, V)

    def forward(self, x):
        T = x.shape[1]; h = self.emb(x) + self.pos(torch.arange(T)); mask = nn.Transformer.generate_square_subsequent_mask(T)
        for k in self.khoi:
            h = k(h, src_mask=mask, is_causal=True)
        return self.out(self.ln(h))


def batch(van, gen, n=32):
    data = torch.tensor([idx[c] for c in van]); s = torch.randint(0, len(data) - L - 1, (n,), generator=gen)
    return torch.stack([data[i:i + L] for i in s]), torch.stack([data[i + 1:i + L + 1] for i in s])


def huan_luyen(m, van, buoc, lr, gen):
    opt = torch.optim.AdamW([p for p in m.parameters() if p.requires_grad], lr=lr); lf = nn.CrossEntropyLoss()
    for _ in range(buoc):
        x, y = batch(van, gen); opt.zero_grad(); loss = lf(m(x).reshape(-1, V), y.reshape(-1)); loss.backward(); opt.step()
    return loss.item()


def mat_mat(m, van, gen):
    m.eval(); x, y = batch(van, gen, 64)
    with torch.no_grad():
        return nn.CrossEntropyLoss()(m(x).reshape(-1, V), y.reshape(-1)).item()


if __name__ == "__main__":
    gen = torch.Generator().manual_seed(22); m = GPTNho(); huan_luyen(m, VAN1, 100, 0.003, gen)
    truoc = mat_mat(m, VAN2, gen); x0, _ = batch(VAN2, gen, 4); m.eval(); ra_goc = m(x0).detach()
    m.requires_grad_(False)
    for khoi in m.khoi:
        khoi.linear1 = LoRALinear(khoi.linear1); khoi.linear2 = LoRALinear(khoi.linear2)
    assert torch.allclose(m(x0), ra_goc, atol=1e-6), "LoRA lúc đầu phải không đổi đầu ra"
    hl = [n for n, p in m.named_parameters() if p.requires_grad]; assert all(n.endswith((".A", ".B")) for n in hl) and hl
    so_hl = sum(p.numel() for p in m.parameters() if p.requires_grad); tong = sum(p.numel() for p in m.parameters())
    huan_luyen(m, VAN2, 100, 0.01, gen); sau = mat_mat(m, VAN2, gen)
    print(f"tham số huấn luyện {so_hl}/{tong} ({100 * so_hl / tong:.1f}%); mất mát văn bản 2: trước {truoc:.2f}, sau {sau:.2f}")
    assert so_hl / tong < 0.05 and sau < truoc - 0.3
    m.eval(); ra_lora = m(x0).detach()
    for khoi in m.khoi:
        khoi.linear1 = khoi.linear1.merge(); khoi.linear2 = khoi.linear2.merge()
    assert torch.allclose(m(x0), ra_lora, atol=1e-5)
    print("OK")
'''),
    ex("mo_rong", "ly_thuyet",
       "Thiết kế bộ dữ liệu tinh chỉnh cho một trợ lý trả lời câu hỏi về quy chế hackathon của trường: (1) nguồn văn bản gốc và giấy phép; (2) 5 ví dụ cặp chỉ dẫn và trả lời viết tay (tiếng Việt), trong đó ít nhất một ví dụ mô hình phải từ chối vì ngoài phạm vi; (3) cách tách train và eval để không rò rỉ; (4) cách chấm: bộ test tự động (khớp đáp án) cộng chấm bằng mô hình khác theo rubric 3 tiêu chí; (5) rủi ro: ảo giác, lộ thông tin cá nhân trong dữ liệu.",
       "Ví dụ từ chối giúp mô hình không bịa khi không có thông tin. Eval phải là câu hỏi diễn đạt khác với train.",
       "Mẫu: nguồn là quy chế do ban tổ chức công bố (xin phép dùng); 5 cặp: hạn nộp, số thành viên tối đa, có được dùng mô hình có sẵn không, tiêu chí chấm, và một câu hỏi về học bổng (ngoài phạm vi, trả lời không có thông tin); tách theo chủ đề; chấm tự động 20 câu có đáp án chuẩn cộng mô hình chấm theo đúng, đủ, không bịa; rủi ro liệt kê kèm cách giảm (lọc PII, yêu cầu trích dẫn điều khoản).",
       "Năm mục đủ (5 điểm). Có ví dụ từ chối (2 điểm). Cách chấm hai tầng và rủi ro cụ thể (3 điểm)."),
    ],
    ["LoRA thêm gì vào lớp tuyến tính và đóng băng gì?",
     "Vì sao tinh chỉnh toàn bộ tốn bộ nhớ hơn số tham số nhiều lần?",
     "Đánh giá mô hình ngôn ngữ sau tinh chỉnh bằng cách nào?"]),

lesson("K6", 14, "Sản phẩm K6: tinh chỉnh một mô hình nhỏ trên RTX 5070", 5,
    "Hoàn thành một lần tinh chỉnh thật trên GPU của mình: chọn mô hình nhỏ có sẵn và dữ liệu có giấy phép, huấn luyện với mixed precision và checkpoint, đo chất lượng và tốc độ suy luận, viết báo cáo.",
    ["Chọn mô hình vừa 12 GB VRAM: LoRA hoặc mô hình nhỏ",
     "Mixed precision và gradient accumulation",
     "Checkpoint, tiếp tục huấn luyện, seed",
     "Đo chất lượng trước và sau, đo độ trễ suy luận",
     "Báo cáo trung thực cả thất bại"],
    src("Tổng hợp từ 6.S191 Lab 3 và các bài K6", "Tài liệu của chính module này", GH + "/tree/master/lab3",
        "Dùng notebook Lab 3 làm khung, chuyển sang chạy trên máy cá nhân có RTX 5070 (Windows 11, nên dùng WSL theo ghi chú K2).",
        OPENED + ": repo GitHub công khai, giấy phép MIT.", requires_account=False),
    [fr("PyTorch docs: Automatic Mixed Precision", "https://pytorch.org/docs/stable/amp.html", "Mục torch.autocast và GradScaler",
        "Giảm bộ nhớ và tăng tốc trên GPU có tensor core."),
     fr("PyTorch docs: Saving and Loading Models", "https://pytorch.org/tutorials/beginner/saving_loading_models.html", "Mục Saving and Loading a General Checkpoint",
        "Checkpoint gồm cả optimizer để tiếp tục huấn luyện.")],
    [("6.S191 Lab 3", GH + "/tree/master/lab3", "Làm lại trên máy cá nhân thay vì Colab")],
    [
    ex("nhan_biet", "ly_thuyet",
       "Viết kế hoạch sản phẩm K6 một trang: (1) mô hình chọn (tên, số tham số, giấy phép) và vì sao vừa 12 GB; (2) dữ liệu (nguồn, giấy phép, số mẫu, cách tách); (3) cấu hình: LoRA hay toàn bộ, batch, accumulation, precision, số bước; (4) thước đo chất lượng trước và sau, và cách đo độ trễ suy luận; (5) kế hoạch dự phòng nếu hết bộ nhớ (ba cách).",
       "Hết bộ nhớ: giảm batch và tăng accumulation, giảm độ dài chuỗi, dùng LoRA hạng nhỏ hơn hoặc gradient checkpointing.",
       "Mẫu: mô hình ngôn ngữ cỡ nhỏ dưới 2 tỷ tham số với giấy phép cho phép; dữ liệu là 500 cặp hỏi đáp tự viết về quy chế thi cộng dữ liệu mở tiếng Việt có giấy phép; LoRA r = 8, batch 4, accumulation 8, bf16, 300 bước; chất lượng đo bằng 50 câu test và mô hình chấm; độ trễ đo trung vị trên 100 câu; dự phòng ba cách như gợi ý.",
       "Năm mục đủ và nhất quán với 12 GB (6 điểm). Thước đo trước sau rõ (2 điểm). Dự phòng ba cách (2 điểm)."),
    ex("van_dung", "code",
       "Viết khung huấn luyện dùng lại được: hàm train_loop(model, data, steps, accumulation, use_amp, ckpt_dir) có gradient accumulation, autocast và GradScaler khi có CUDA (tự tắt trên CPU), lưu checkpoint gồm model, optimizer, step, seed mỗi N bước, và hàm resume nạp lại rồi chạy tiếp cho kết quả giống hệt chạy liền (so tham số cuối). Kiểm trên CPU với transformer ký tự nhỏ: huấn luyện 40 bước liền so với 20 bước, lưu, nạp, 20 bước nữa; tham số khớp đến 1e-6.",
       "Để hai lần chạy giống hệt, sinh batch từ Generator có trạng thái lưu trong checkpoint (gen.get_state()). GradScaler chỉ bật khi use_amp và cuda.",
       "Bước 1: mô hình nhỏ và hàm batch dùng generator. Bước 2: train_loop với accumulation và checkpoint. Bước 3: resume. Bước 4: so sánh hai cách.",
       "Accumulation đúng (chia loss, step mỗi k batch) (3 điểm). AMP bật tắt theo thiết bị (2 điểm). Checkpoint gồm optimizer và trạng thái generator, resume khớp (5 điểm).",
       r'''import tempfile
from pathlib import Path
import torch
from torch import nn

torch.set_num_threads(2)
VAN = ("đội rồng làm bảng điểm cho lớp. đội hổ làm bot nhắc lịch học. mỗi đội có ba thành viên và một mentor. ") * 6
chars = sorted(set(VAN)); idx = {c: i for i, c in enumerate(chars)}; data = torch.tensor([idx[c] for c in VAN]); V = len(chars); L = 24
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"


class LM(nn.Module):
    def __init__(self):
        super().__init__(); torch.manual_seed(0); self.emb = nn.Embedding(V, 32); self.lstm = nn.LSTM(32, 64, batch_first=True); self.out = nn.Linear(64, V)

    def forward(self, x):
        return self.out(self.lstm(self.emb(x))[0])


def batch(gen, n=16):
    s = torch.randint(0, len(data) - L - 1, (n,), generator=gen)
    return torch.stack([data[i:i + L] for i in s]).to(DEVICE), torch.stack([data[i + 1:i + L + 1] for i in s]).to(DEVICE)


def luu(ckpt_dir, model, opt, gen, step):
    torch.save({"model": model.state_dict(), "opt": opt.state_dict(), "gen": gen.get_state(), "step": step, "seed": 0}, Path(ckpt_dir) / "ckpt.pt")


def train_loop(model, steps, accumulation=4, use_amp=True, ckpt_dir=None, luu_moi=20, trang_thai=None):
    opt = torch.optim.AdamW(model.parameters(), lr=0.003); gen = torch.Generator().manual_seed(0); step0 = 0
    if trang_thai:
        model.load_state_dict(trang_thai["model"]); opt.load_state_dict(trang_thai["opt"]); gen.set_state(trang_thai["gen"]); step0 = trang_thai["step"]
    amp = use_amp and DEVICE == "cuda"; scaler = torch.amp.GradScaler(enabled=amp); lf = nn.CrossEntropyLoss()
    for step in range(step0 + 1, steps + 1):
        for _ in range(accumulation):
            x, y = batch(gen)
            with torch.autocast(device_type=DEVICE, dtype=torch.bfloat16, enabled=amp):
                loss = lf(model(x).reshape(-1, V), y.reshape(-1)) / accumulation
            scaler.scale(loss).backward()
        scaler.step(opt); scaler.update(); opt.zero_grad()
        if ckpt_dir and step % luu_moi == 0:
            luu(ckpt_dir, model, opt, gen, step)
    return model


def resume(ckpt_dir, steps):
    tt = torch.load(Path(ckpt_dir) / "ckpt.pt"); m = LM().to(DEVICE); return train_loop(m, steps, ckpt_dir=None, trang_thai=tt)


if __name__ == "__main__":
    d = tempfile.mkdtemp()
    lien = train_loop(LM().to(DEVICE), 40)
    train_loop(LM().to(DEVICE), 20, ckpt_dir=d, luu_moi=20)
    noi = resume(d, 40)
    sai = max((a - b).abs().max().item() for a, b in zip(lien.parameters(), noi.parameters()))
    print(f"thiết bị {DEVICE}; sai khác tham số giữa chạy liền và nạp lại: {sai:.2e}")
    assert sai < 1e-6
    print("OK")
'''),
    ex("mo_rong", "code",
       "Viết bộ đo cho báo cáo: hàm do_do_tre(model, dau_vao, n=100) trả về trung vị, p90 và throughput (mẫu/giây) với warm-up 10 lần và đồng bộ CUDA nếu có; hàm so_sanh_truoc_sau(model_truoc, model_sau, test) trả về bảng mất mát và một chỉ số tác vụ (ví dụ độ chính xác ký tự tiếp theo). Áp dụng cho mô hình ký tự trước và sau khi huấn luyện; in bảng Markdown để dán vào README. Kiểm: mô hình sau tốt hơn trước ở cả hai chỉ số; p90 ≥ trung vị.",
       "Đo thời gian bằng time.perf_counter; torch.cuda.synchronize() khi có GPU. Bảng Markdown là chuỗi có dòng tiêu đề và dòng gạch.",
       "Bước 1: hai hàm đo. Bước 2: mô hình trước (chưa huấn luyện) và sau (huấn luyện 150 bước). Bước 3: bảng và assert.",
       "Đo độ trễ có warm-up và đồng bộ (4 điểm). So sánh hai chỉ số (3 điểm). Bảng Markdown và kiểm (3 điểm).",
       r'''import copy
import time
import numpy as np
import torch
from torch import nn

torch.manual_seed(23); torch.set_num_threads(2)
VAN = ("đội rồng làm bảng điểm cho lớp. đội hổ làm bot nhắc lịch học. mỗi đội có ba thành viên và một mentor. ") * 6
chars = sorted(set(VAN)); idx = {c: i for i, c in enumerate(chars)}; data = torch.tensor([idx[c] for c in VAN]); V = len(chars); L = 24
DEVICE = "cuda" if torch.cuda.is_available() else "cpu"


class LM(nn.Module):
    def __init__(self):
        super().__init__(); self.emb = nn.Embedding(V, 32); self.lstm = nn.LSTM(32, 64, batch_first=True); self.out = nn.Linear(64, V)

    def forward(self, x):
        return self.out(self.lstm(self.emb(x))[0])


def batch(gen, n=32):
    s = torch.randint(0, len(data) - L - 1, (n,), generator=gen)
    return torch.stack([data[i:i + L] for i in s]).to(DEVICE), torch.stack([data[i + 1:i + L + 1] for i in s]).to(DEVICE)


def do_do_tre(model, dau_vao, n=100):
    model.eval(); sync = torch.cuda.synchronize if DEVICE == "cuda" else (lambda: None)
    with torch.no_grad():
        for _ in range(10):
            model(dau_vao)
        sync(); t = []
        for _ in range(n):
            a = time.perf_counter(); model(dau_vao); sync(); t.append(time.perf_counter() - a)
    t = np.array(t); return {"trung_vi_ms": 1000 * np.median(t), "p90_ms": 1000 * np.percentile(t, 90), "mau_moi_giay": len(dau_vao) / np.median(t)}


def so_sanh_truoc_sau(m_truoc, m_sau, x, y):
    kq = {}
    for ten, m in (("trước", m_truoc), ("sau", m_sau)):
        m.eval()
        with torch.no_grad():
            lg = m(x); kq[ten] = (nn.CrossEntropyLoss()(lg.reshape(-1, V), y.reshape(-1)).item(), (lg.argmax(-1) == y).float().mean().item())
    return kq


def bang_markdown(kq, do_tre):
    dong = ["| Mô hình | Mất mát | Độ chính xác ký tự | Trung vị ms | p90 ms |", "| --- | --- | --- | --- | --- |"]
    for ten in ("trước", "sau"):
        dong.append(f"| {ten} | {kq[ten][0]:.3f} | {kq[ten][1]:.3f} | {do_tre[ten]['trung_vi_ms']:.2f} | {do_tre[ten]['p90_ms']:.2f} |")
    return "\n".join(dong)


if __name__ == "__main__":
    gen = torch.Generator().manual_seed(23); truoc = LM().to(DEVICE); sau = copy.deepcopy(truoc)
    opt = torch.optim.AdamW(sau.parameters(), lr=0.005); lf = nn.CrossEntropyLoss()
    for _ in range(150):
        x, y = batch(gen); opt.zero_grad(); lf(sau(x).reshape(-1, V), y.reshape(-1)).backward(); opt.step()
    xt, yt = batch(gen, 64); kq = so_sanh_truoc_sau(truoc, sau, xt, yt); do_tre = {"trước": do_do_tre(truoc, xt), "sau": do_do_tre(sau, xt)}
    print(bang_markdown(kq, do_tre))
    assert kq["sau"][0] < kq["trước"][0] and kq["sau"][1] > kq["trước"][1] and all(d["p90_ms"] >= d["trung_vi_ms"] for d in do_tre.values())
    print("OK")
'''),
    ],
    ["Gradient accumulation thay thế gì và không thay thế gì?",
     "Checkpoint cần chứa những gì để tiếp tục huấn luyện giống hệt?",
     "Báo cáo tinh chỉnh cần những số liệu nào?"]),
]
