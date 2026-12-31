from common import lesson, ex, fr
from lessons_a import s191, lab, oll, notes, OLL, GH, NOTES

LESSONS = [
lesson("K6", 6, "6.S191 Software Lab 1: Deep Learning in Python; Music Generation", 5,
    "Làm trọn Lab 1 trên Colab: phần 1 làm quen PyTorch, phần 2 huấn luyện mô hình sinh nhạc dạng ký hiệu ABC bằng RNN; hiểu lấy mẫu với nhiệt độ và cách đánh giá mô hình sinh.",
    ["Nhạc ABC là văn bản nên sinh nhạc là mô hình ngôn ngữ ký tự",
     "Vòng huấn luyện với batch cắt từ chuỗi dài",
     "Lấy mẫu với nhiệt độ: thấp thì lặp, cao thì loạn",
     "Đánh giá mô hình sinh bằng mất mát và bằng nghe thử",
     "Lưu checkpoint và tiếp tục huấn luyện"],
    lab(1, "Deep Learning in Python; Music Generation", "Cả hai notebook PT_Part1_Intro và PT_Part2_Music_Generation (hoặc bản TF). Làm từng ô TODO, so với thư mục solutions sau khi tự làm."),
    [fr("6.S191 Lecture 2 slide", "https://introtodeeplearning.com/2026/slides/6S191_MIT_DeepLearning_L2.pdf", "Các slide về RNN và sinh chuỗi",
        "Lý thuyết cho phần 2 của lab.")],
    [("6.S191 Lab 1", GH + "/tree/master/lab1", "Các ô TODO trong hai notebook; thư mục solutions có bản hoàn chỉnh")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Vì sao sinh nhạc ở Lab 1 lại là bài toán mô hình ngôn ngữ ký tự? (b) Khi cắt chuỗi dài thành batch (seq_length, batch_size), nhãn của mỗi vị trí là gì? (c) Lấy mẫu với nhiệt độ 0,2 và 2,0 cho ra khác nhau thế nào, và nhiệt độ là gì về mặt toán? (d) Mất mát huấn luyện giảm đều nhưng bản nhạc sinh ra nghe tệ; nêu hai lý do có thể.",
       "Nhiệt độ chia logits trước softmax. Mất mát thấp đo dự đoán ký tự tiếp theo, không đo cấu trúc dài.",
       "(a) Bản nhạc ABC là chuỗi ký tự; mô hình học phân phối ký tự tiếp theo rồi lấy mẫu. (b) Ký tự ngay sau: nhãn là chuỗi dịch một bước. (c) 0,2: gần như argmax, lặp lại mẫu phổ biến; 2,0: phân phối phẳng, nhiều ký tự sai cú pháp; nhiệt độ T chia logits: softmax(z/T). (d) Overfit học thuộc đoạn ngắn; mất mát theo ký tự không bắt được cấu trúc câu nhạc dài; nhiệt độ lấy mẫu chưa phù hợp.",
       "Mỗi câu 2,5 điểm."),
    ex("van_dung", "code",
       "Không cần Colab: tạo một ngôn ngữ nhạc giả đơn giản (các nốt A đến G với độ dài 1, 2, 4 và dấu gạch nhịp sau mỗi 4 phách) sinh ngẫu nhiên theo quy tắc, huấn luyện LSTM ký tự dự đoán ký tự tiếp theo, rồi viết hàm kiem_cu_phap đếm tỉ lệ nhịp hợp lệ (đủ 4 phách giữa hai gạch) trong 20 chuỗi sinh ra. Kiểm: tỉ lệ nhịp hợp lệ của mô hình đã huấn luyện cao hơn hẳn chuỗi ký tự ngẫu nhiên cùng bảng chữ.",
       "Quy tắc sinh dữ liệu phải đơn giản để mô hình nhỏ học được: nốt là chữ cái, số sau nốt là độ dài. Sinh 200 ký tự mỗi chuỗi với nhiệt độ 0,7.",
       "Bước 1: hàm sinh dữ liệu đúng quy tắc, 20 000 ký tự. Bước 2: LSTM 128 ẩn, huấn luyện 250 bước. Bước 3: hàm kiểm cú pháp. Bước 4: so với ngẫu nhiên.",
       "Dữ liệu có quy tắc rõ và trình kiểm cú pháp đúng (4 điểm). Mô hình và lấy mẫu với nhiệt độ (3 điểm). So sánh có số liệu (3 điểm).",
       r'''import numpy as np
import torch
from torch import nn

torch.manual_seed(10); torch.set_num_threads(2)
NOT = "ABCDEFG"


def sinh_du_lieu(rng, so_nhip):
    ra = []
    for _ in range(so_nhip):
        con = 4; nhip = ""
        while con > 0:
            d = int(rng.choice([x for x in (1, 2, 4) if x <= con])); nhip += rng.choice(list(NOT)) + str(d); con -= d
        ra.append(nhip)
    return "|".join(ra) + "|"


def kiem_cu_phap(chuoi):
    nhips = chuoi.split("|")[1:-1]; hop_le = 0
    for n in nhips:
        tong, i, ok = 0, 0, True
        while i < len(n):
            if n[i] in NOT and i + 1 < len(n) and n[i + 1] in "124":
                tong += int(n[i + 1]); i += 2
            else:
                ok = False; break
        hop_le += ok and tong == 4
    return hop_le / max(len(nhips), 1), len(nhips)


class LM(nn.Module):
    def __init__(self, V):
        super().__init__(); self.emb = nn.Embedding(V, 16); self.lstm = nn.LSTM(16, 128, batch_first=True); self.out = nn.Linear(128, V)

    def forward(self, x, h=None):
        o, h = self.lstm(self.emb(x), h); return self.out(o), h


if __name__ == "__main__":
    rng = np.random.default_rng(10); van = sinh_du_lieu(rng, 4000)
    chars = sorted(set(van)); idx = {c: i for i, c in enumerate(chars)}; data = torch.tensor([idx[c] for c in van]); V = len(chars); L = 48
    m = LM(V); opt = torch.optim.Adam(m.parameters(), lr=0.005); lf = nn.CrossEntropyLoss(); gen = torch.Generator().manual_seed(10)
    for _ in range(250):
        s = torch.randint(0, len(data) - L - 1, (32,), generator=gen); x = torch.stack([data[i:i + L] for i in s]); y = torch.stack([data[i + 1:i + L + 1] for i in s])
        opt.zero_grad(); lf(m(x)[0].reshape(-1, V), y.reshape(-1)).backward(); opt.step()

    def sinh(n=200, nhiet=0.7):
        m.eval(); x = torch.tensor([[idx["|"]]]); h = None; ra = "|"
        with torch.no_grad():
            for _ in range(n):
                lg, h = m(x, h); c = torch.multinomial(torch.softmax(lg[0, -1] / nhiet, 0), 1); ra += chars[c]; x = c[None]
        return ra

    ti_le_mo_hinh = np.mean([kiem_cu_phap(sinh())[0] for _ in range(20)])
    ti_le_ngau_nhien = np.mean([kiem_cu_phap("|" + "".join(rng.choice(chars, 200)))[0] for _ in range(20)])
    print(f"nhịp hợp lệ: mô hình {ti_le_mo_hinh:.2f}, ngẫu nhiên {ti_le_ngau_nhien:.2f}; mẫu: {sinh(60)}")
    assert ti_le_mo_hinh > 0.6 and ti_le_mo_hinh > ti_le_ngau_nhien + 0.4
    print("OK")
'''),
    ex("mo_rong", "code",
       "Khảo sát nhiệt độ: với mô hình của bài tập 2 (huấn luyện lại trong tệp), sinh 20 chuỗi ở mỗi nhiệt độ 0,3; 0,7; 1,0; 1,5; 2,0 và đo hai chỉ số: tỉ lệ nhịp hợp lệ và độ đa dạng (số nhịp khác nhau chia tổng số nhịp). Kiểm: tỉ lệ hợp lệ giảm khi nhiệt độ tăng (so 0,3 với 2,0); độ đa dạng tăng (so 0,3 với 1,5). Thêm cơ chế lưu và nạp checkpoint bằng torch.save và load_state_dict, kiểm mô hình nạp lại cho cùng logits.",
       "Dùng cùng mã sinh dữ liệu và kiểm cú pháp. Độ đa dạng tính trên các nhịp hợp lệ hoặc toàn bộ, ghi rõ.",
       "Bước 1: huấn luyện như bài 2. Bước 2: vòng nhiệt độ, hai chỉ số. Bước 3: checkpoint vào thư mục tạm, nạp vào mô hình mới, so logits trên một batch.",
       "Hai chỉ số theo nhiệt độ (4 điểm). Hai kiểm tra chiều biến thiên (3 điểm). Checkpoint lưu nạp đúng (3 điểm).",
       r'''import tempfile
from pathlib import Path
import numpy as np
import torch
from torch import nn

torch.manual_seed(11); torch.set_num_threads(2)
NOT = "ABCDEFG"


def sinh_du_lieu(rng, so_nhip):
    ra = []
    for _ in range(so_nhip):
        con = 4; nhip = ""
        while con > 0:
            d = int(rng.choice([x for x in (1, 2, 4) if x <= con])); nhip += rng.choice(list(NOT)) + str(d); con -= d
        ra.append(nhip)
    return "|".join(ra) + "|"


def nhip_hop_le(n):
    tong, i = 0, 0
    while i < len(n):
        if n[i] in NOT and i + 1 < len(n) and n[i + 1] in "124":
            tong += int(n[i + 1]); i += 2
        else:
            return False
    return tong == 4


class LM(nn.Module):
    def __init__(self, V):
        super().__init__(); self.emb = nn.Embedding(V, 16); self.lstm = nn.LSTM(16, 128, batch_first=True); self.out = nn.Linear(128, V)

    def forward(self, x, h=None):
        o, h = self.lstm(self.emb(x), h); return self.out(o), h


if __name__ == "__main__":
    rng = np.random.default_rng(11); van = sinh_du_lieu(rng, 4000)
    chars = sorted(set(van)); idx = {c: i for i, c in enumerate(chars)}; data = torch.tensor([idx[c] for c in van]); V = len(chars); L = 48
    m = LM(V); opt = torch.optim.Adam(m.parameters(), lr=0.005); lf = nn.CrossEntropyLoss(); gen = torch.Generator().manual_seed(11)
    for _ in range(250):
        s = torch.randint(0, len(data) - L - 1, (32,), generator=gen); x = torch.stack([data[i:i + L] for i in s]); y = torch.stack([data[i + 1:i + L + 1] for i in s])
        opt.zero_grad(); lf(m(x)[0].reshape(-1, V), y.reshape(-1)).backward(); opt.step()

    def sinh(nhiet, n=200):
        m.eval(); x = torch.tensor([[idx["|"]]]); h = None; ra = "|"
        with torch.no_grad():
            for _ in range(n):
                lg, h = m(x, h); c = torch.multinomial(torch.softmax(lg[0, -1] / nhiet, 0), 1); ra += chars[c]; x = c[None]
        return ra

    bang = {}
    for nhiet in (0.3, 0.7, 1.0, 1.5, 2.0):
        nhips = [n for _ in range(20) for n in sinh(nhiet).split("|")[1:-1]]
        bang[nhiet] = (np.mean([nhip_hop_le(n) for n in nhips]), len(set(nhips)) / len(nhips))
        print(f"T={nhiet}: hợp lệ {bang[nhiet][0]:.2f}, đa dạng {bang[nhiet][1]:.2f}")
    assert bang[0.3][0] > bang[2.0][0] and bang[1.5][1] > bang[0.3][1]
    duong = Path(tempfile.mkdtemp()) / "ckpt.pt"; torch.save({"state": m.state_dict(), "chars": chars}, duong)
    ck = torch.load(duong); m2 = LM(len(ck["chars"])); m2.load_state_dict(ck["state"]); m2.eval()
    with torch.no_grad():
        assert torch.allclose(m(x)[0], m2(x)[0])
    print("OK")
'''),
    ],
    ["Mô hình sinh nhạc ở Lab 1 học phân phối của gì?",
     "Nhiệt độ ảnh hưởng gì tới lấy mẫu?",
     "Vì sao mất mát thấp chưa bảo đảm bản nhạc hay?"]),

lesson("K6", 7, "6.S191 Lecture 4: Deep Generative Modeling", 4,
    "Hiểu autoencoder, variational autoencoder (không gian ẩn, reparameterization, KL) và GAN ở mức ý tưởng; cài autoencoder và VAE nhỏ bằng PyTorch.",
    ["Autoencoder nén rồi tái tạo, học biểu diễn không giám sát",
     "VAE: encoder cho μ và σ, lấy mẫu z, decoder tái tạo",
     "Mất mát VAE gồm tái tạo và KL kéo về chuẩn tắc",
     "Reparameterization để lan truyền ngược qua phép lấy mẫu",
     "GAN: generator và discriminator chơi trò đối kháng"],
    s191(4, "Deep Generative Modeling", "R8V8CbuxryI", "Toàn bộ video Lecture 4 và slide L4."),
    [notes("representation.html", "8: Representation Learning", "Mục về autoencoder",
           "Cách 6.390 trình bày autoencoder trong khung học biểu diễn.")],
    [("6.S191 Software Lab 2, Part 2: Debiasing", GH + "/tree/master/lab2", "Notebook dùng VAE, làm ở bài 8")],
    [
    ex("nhan_biet", "tinh_toan",
       "(a) Viết công thức KL giữa N(μ, σ²) và N(0, 1) cho một chiều; tính với μ = 1, σ = 0,5. (b) Reparameterization z = μ + σ·ε giải quyết vấn đề gì khi lan truyền ngược? (c) Nếu bỏ số hạng KL, không gian ẩn của VAE có xu hướng gì và vì sao sinh mẫu mới sẽ kém? (d) Trong GAN, discriminator đạt 50% chính xác nghĩa là gì?",
       "KL = ½(μ² + σ² − 1 − ln σ²). Lấy mẫu trực tiếp từ N(μ, σ²) không có gradient theo μ, σ.",
       "(a) KL = ½(μ² + σ² − 1 − ln σ²) = ½(1 + 0,25 − 1 − ln 0,25) = ½(0,25 + 1,386) ≈ 0,818. (b) Tách ngẫu nhiên vào ε độc lập với tham số nên gradient đi qua μ và σ được. (c) Encoder đẩy σ về 0 và μ rải xa nhau; không gian ẩn có lỗ hổng, lấy z từ N(0, I) rơi vào vùng decoder chưa thấy. (d) Không phân biệt được thật giả, generator đã khớp phân phối (hoặc discriminator yếu).",
       "(a) công thức và số (4 điểm). (b), (c), (d) mỗi 2 điểm."),
    ex("van_dung", "code",
       "Cài autoencoder cho dữ liệu nằm gần một đường cong 1 chiều không khép kín trong không gian 10 chiều (t trong [0, π], toạ độ là sin và cos của các bội của t, cộng nhiễu). Encoder 10→16→1, decoder 1→16→10. Kiểm: MSE tái tạo trên tập kiểm tra nhỏ hơn nhiều so với PCA một thành phần (sklearn PCA); biến ẩn học được giữ được t: hai điểm có z gần nhau thì t gần nhau (trung vị |Δt| giữa mỗi điểm và láng giềng gần nhất theo z nhỏ hơn 0,2, so với chọn láng giềng ngẫu nhiên khoảng 1).",
       "Dữ liệu phi tuyến trong 10 chiều nên PCA một chiều kém. Biến ẩn không nhất thiết đơn điệu theo t (có thể gấp), nên kiểm bằng láng giềng theo z thay vì tương quan. Đường cong phải không khép kín.",
       "Bước 1: sinh dữ liệu. Bước 2: AE huấn luyện 400 bước Adam. Bước 3: PCA so sánh. Bước 4: với mỗi điểm kiểm tra, tìm điểm có z gần nhất và tính |Δt|.",
       "AE đúng kiến trúc và huấn luyện (4 điểm). So với PCA (3 điểm). Kiểm biến ẩn giữ t bằng láng giềng (3 điểm).",
       r'''import numpy as np
import torch
from sklearn.decomposition import PCA
from torch import nn

torch.manual_seed(12); torch.set_num_threads(2)


def sinh(rng, n):
    t = rng.random(n) * np.pi
    X = np.column_stack([np.sin(k * t) if k % 2 else np.cos(k * t) for k in range(1, 11)]) + 0.05 * rng.normal(size=(n, 10))
    return t, torch.tensor(X, dtype=torch.float32)


if __name__ == "__main__":
    rng = np.random.default_rng(12); ttr, Xtr = sinh(rng, 2000); tte, Xte = sinh(rng, 500)
    enc = nn.Sequential(nn.Linear(10, 16), nn.Tanh(), nn.Linear(16, 1)); dec = nn.Sequential(nn.Linear(1, 16), nn.Tanh(), nn.Linear(16, 10))
    opt = torch.optim.Adam(list(enc.parameters()) + list(dec.parameters()), lr=0.01)
    for _ in range(400):
        opt.zero_grad(); loss = ((dec(enc(Xtr)) - Xtr) ** 2).mean(); loss.backward(); opt.step()
    with torch.no_grad():
        mse_ae = ((dec(enc(Xte)) - Xte) ** 2).mean().item(); z = enc(Xte)[:, 0].numpy()
    pca = PCA(1).fit(Xtr.numpy()); mse_pca = ((pca.inverse_transform(pca.transform(Xte.numpy())) - Xte.numpy()) ** 2).mean()
    d = np.abs(z[:, None] - z[None, :]); np.fill_diagonal(d, np.inf); lang_gieng = d.argmin(1)
    dt = np.median(np.abs(tte - tte[lang_gieng])); dt_ngau_nhien = np.median(np.abs(tte - tte[rng.permutation(len(tte))]))
    print(f"MSE: AE {mse_ae:.4f}, PCA 1 chiều {mse_pca:.4f}; trung vị |Δt| láng giềng theo z {dt:.3f} (ngẫu nhiên {dt_ngau_nhien:.2f})")
    assert mse_ae < mse_pca / 3 and dt < 0.2 and dt < dt_ngau_nhien / 4
    print("OK")
'''),
    ex("mo_rong", "code",
       "Cài VAE trên dữ liệu 2 chiều hình hai cụm (mixture of Gaussians) với không gian ẩn 2 chiều, mất mát tái tạo MSE cộng β·KL. Kiểm: (a) với β = 1, phân phối của z trên dữ liệu có trung bình gần 0 và độ lệch gần 1 mỗi chiều (chênh dưới 0,3); (b) mẫu sinh từ z ~ N(0, I) qua decoder có phân phối gần dữ liệu thật: khoảng cách trung bình từ mỗi mẫu sinh tới điểm thật gần nhất nhỏ hơn 0,5; (c) với β = 0 (autoencoder thuần), độ lệch của z khác 1 nhiều hơn.",
       "KL theo công thức bài tập 1 cộng trên các chiều, trung bình theo batch. Reparameterization với torch.randn_like.",
       "Bước 1: dữ liệu hai cụm. Bước 2: lớp VAE với encode trả μ, logσ². Bước 3: huấn luyện với β = 1 và β = 0. Bước 4: ba kiểm tra.",
       "VAE với reparameterization và KL đúng (5 điểm). Kiểm phân phối z và mẫu sinh (3 điểm). So β = 0 (2 điểm).",
       r'''import numpy as np
import torch
from torch import nn

torch.manual_seed(13); torch.set_num_threads(2)


class VAE(nn.Module):
    def __init__(self):
        super().__init__(); self.enc = nn.Sequential(nn.Linear(2, 32), nn.ReLU(), nn.Linear(32, 4)); self.dec = nn.Sequential(nn.Linear(2, 32), nn.ReLU(), nn.Linear(32, 2))

    def forward(self, x):
        mu, logvar = self.enc(x).chunk(2, dim=1); z = mu + torch.exp(0.5 * logvar) * torch.randn_like(mu)
        return self.dec(z), mu, logvar


def huan_luyen(X, beta, buoc=1500):
    torch.manual_seed(13); m = VAE(); opt = torch.optim.Adam(m.parameters(), lr=0.005)
    for _ in range(buoc):
        xh, mu, logvar = m(X); kl = 0.5 * (mu ** 2 + logvar.exp() - 1 - logvar).sum(1).mean()
        opt.zero_grad(); (((xh - X) ** 2).sum(1).mean() + beta * kl).backward(); opt.step()
    return m


if __name__ == "__main__":
    rng = np.random.default_rng(13)
    X = torch.tensor(np.vstack([rng.normal([-2, 0], 0.4, (1000, 2)), rng.normal([2, 0], 0.4, (1000, 2))]), dtype=torch.float32)
    m1 = huan_luyen(X, 1.0); m0 = huan_luyen(X, 0.0)
    with torch.no_grad():
        _, mu1, lv1 = m1(X); z1 = mu1 + torch.exp(0.5 * lv1) * torch.randn_like(mu1)
        _, mu0, lv0 = m0(X); z0 = mu0 + torch.exp(0.5 * lv0) * torch.randn_like(mu0)
        sinh = m1.dec(torch.randn(500, 2)); d = torch.cdist(sinh, X).min(1).values.mean().item()
    print(f"β=1: mean z {z1.mean(0).numpy().round(2)}, std z {z1.std(0).numpy().round(2)}; β=0: std z {z0.std(0).numpy().round(2)}; khoảng cách mẫu sinh {d:.3f}")
    assert z1.mean(0).abs().max() < 0.3 and (z1.std(0) - 1).abs().max() < 0.3 and d < 0.5
    assert (z0.std(0) - 1).abs().max() > (z1.std(0) - 1).abs().max()
    print("OK")
'''),
    ],
    ["Autoencoder và VAE khác nhau ở không gian ẩn thế nào?",
     "Số hạng KL trong VAE làm nhiệm vụ gì?",
     "Reparameterization cần thiết vì sao?"]),

lesson("K6", 8, "6.S191 Software Lab 2: Facial Detection Systems và giảm thiên lệch", 5,
    "Làm Lab 2 trên Colab: CNN phân loại ảnh và VAE để phát hiện, giảm thiên lệch trong dữ liệu khuôn mặt; hiểu ý tưởng lấy mẫu lại theo mật độ không gian ẩn.",
    ["CNN phân loại ảnh thật với DataLoader và GPU",
     "Thiên lệch do nhóm thiếu đại diện trong tập huấn luyện",
     "VAE ước lượng mật độ trong không gian ẩn",
     "Lấy mẫu lại ưu tiên vùng hiếm để cân bằng",
     "Đánh giá theo nhóm trước và sau khi giảm thiên lệch"],
    lab(2, "Facial Detection Systems", "Cả hai notebook PT_Part1_MNIST và PT_Part2_Debiasing. Đọc bài báo Mitigating Algorithmic Bias (link trên trang khoá) ở mức ý tưởng trước khi làm phần 2."),
    [fr("6.S191: Uncovering and Mitigating Algorithmic Bias (bài báo kèm lab)", "https://introtodeeplearning.com/2026/AAAI_MitigatingAlgorithmicBias.pdf", "Mục giới thiệu và phương pháp",
        "Ý tưởng DB-VAE mà lab cài đặt.")],
    [("6.S191 Lab 2", GH + "/tree/master/lab2", "Các ô TODO trong hai notebook; thư mục solutions có bản hoàn chỉnh")],
    [
    ex("nhan_biet", "ly_thuyet",
       "(a) Tập huấn luyện khuôn mặt có 90% một nhóm da sáng, mô hình đạt 98% chung nhưng kém ở nhóm hiếm; đây là loại thiên lệch nào theo K5 bài 26? (b) Vì sao mật độ trong không gian ẩn của VAE giúp tìm vùng thiếu đại diện mà không cần nhãn nhóm? (c) Lấy mẫu lại theo xác suất tỉ lệ nghịch với mật độ thì ảnh hiếm được thấy nhiều hơn; rủi ro của việc này? (d) Sau khi giảm thiên lệch, nên báo chỉ số gì?",
       "Mật độ thấp ở vùng ẩn nghĩa là ít ảnh có đặc điểm đó. Lấy mẫu lại quá tay thì overfit ảnh hiếm.",
       "(a) Selection bias hoặc thiếu đại diện trong dữ liệu (historical bias nếu dữ liệu gốc đã lệch). (b) VAE học biểu diễn nén của ảnh; vùng ẩn thưa tương ứng với kiểu ảnh ít gặp, nên tự phát hiện nhóm hiếm theo đặc điểm ảnh, không cần nhãn nhóm. (c) Overfit vài ảnh hiếm được lặp nhiều; hoặc tăng ảnh nhiễu, lỗi nhãn ở vùng thưa. (d) Độ chính xác hoặc recall theo từng nhóm, kèm khoảng chênh giữa nhóm cao nhất và thấp nhất, trước và sau.",
       "Mỗi câu 2,5 điểm."),
    ex("van_dung", "code",
       "Mô phỏng thiên lệch và cách lấy mẫu lại bằng mật độ ẩn trên dữ liệu 2 chiều: lớp dương gồm hai cụm, một cụm chiếm 95% và một cụm hiếm 5% nằm sát cụm âm (nên dễ bị bỏ qua); lớp âm một cụm. Huấn luyện hồi quy logistic phi tuyến (MLP nhỏ) và đo recall trên cụm hiếm. Rồi ước lượng mật độ bằng histogram 2 chiều trên không gian đặc trưng (thay cho VAE), lấy mẫu lại với trọng số tỉ lệ nghịch với mật độ, huấn luyện lại và đo lại. Recall cụm hiếm phải tăng, độ chính xác chung không giảm quá 0,03.",
       "Histogram 2D bằng np.histogram2d; trọng số mẫu = 1/(mật độ ô + ε), chuẩn hoá rồi rng.choice có hoàn lại.",
       "Bước 1: dữ liệu ba cụm. Bước 2: MLP sklearn hoặc torch, đo recall theo cụm. Bước 3: lấy mẫu lại. Bước 4: so sánh.",
       "Dữ liệu lệch và đo theo cụm (3 điểm). Lấy mẫu lại theo mật độ (4 điểm). So sánh hai tiêu chí (3 điểm).",
       r'''import warnings
import numpy as np
from sklearn.exceptions import ConvergenceWarning
from sklearn.neural_network import MLPClassifier

warnings.filterwarnings("ignore", category=ConvergenceWarning)


def sinh(rng, n):
    n_hiem = int(0.05 * n); n_pho = n - n_hiem
    Xp = np.vstack([rng.normal([2, 2], 0.6, (n_pho, 2)), rng.normal([-3, -1], 0.4, (n_hiem, 2))])   # cụm hiếm nằm sát cụm âm
    Xa = rng.normal([-1, -1], 0.9, (n, 2))
    X = np.vstack([Xp, Xa]); y = np.r_[np.ones(n), np.zeros(n)]; cum = np.r_[np.zeros(n_pho), np.ones(n_hiem), np.full(n, 2)]
    return X, y, cum


def danh_gia(m, X, y, cum):
    du = m.predict(X); return float(np.mean(du == y)), float(np.mean(du[cum == 1] == 1))


if __name__ == "__main__":
    rng = np.random.default_rng(14)
    Xtr, ytr, ctr = sinh(rng, 2000); Xte, yte, cte = sinh(rng, 2000)
    m0 = MLPClassifier((8,), max_iter=300, random_state=0).fit(Xtr, ytr); acc0, rec0 = danh_gia(m0, Xte, yte, cte)
    H, xe, ye = np.histogram2d(Xtr[:, 0], Xtr[:, 1], bins=12)
    ix = np.clip(np.digitize(Xtr[:, 0], xe) - 1, 0, 11); iy = np.clip(np.digitize(Xtr[:, 1], ye) - 1, 0, 11)
    w = 1 / (H[ix, iy] + 1); w /= w.sum()
    chon = rng.choice(len(Xtr), len(Xtr), replace=True, p=w)
    m1 = MLPClassifier((8,), max_iter=300, random_state=0).fit(Xtr[chon], ytr[chon]); acc1, rec1 = danh_gia(m1, Xte, yte, cte)
    print(f"trước: acc {acc0:.3f}, recall cụm hiếm {rec0:.2f} | sau lấy mẫu lại: acc {acc1:.3f}, recall cụm hiếm {rec1:.2f}")
    assert rec1 > rec0 and acc1 >= acc0 - 0.03
    print("OK")
'''),
    ex("mo_rong", "code",
       "Thay histogram bằng VAE của bài 7 để ước lượng mật độ: huấn luyện VAE trên toàn bộ đặc trưng (không dùng nhãn), ước lượng mật độ của mỗi điểm bằng histogram trên μ trong không gian ẩn 2 chiều, rồi lấy mẫu lại và huấn luyện lại bộ phân loại như bài tập 2. So recall cụm hiếm trước và sau; và kiểm rằng trung bình mật độ ẩn của cụm hiếm thấp hơn của cụm phổ biến (VAE thật sự phát hiện vùng hiếm).",
       "Dùng μ của encoder làm toạ độ ẩn. Histogram trên μ với 12 bin mỗi chiều.",
       "Bước 1: dữ liệu như bài 2. Bước 2: VAE 2 chiều huấn luyện 800 bước. Bước 3: mật độ theo μ, kiểm cụm hiếm có mật độ thấp. Bước 4: lấy mẫu lại và so recall.",
       "VAE không dùng nhãn (3 điểm). Mật độ ẩn thấp ở cụm hiếm được kiểm (4 điểm). Lấy mẫu lại và so sánh (3 điểm).",
       r'''import warnings
import numpy as np
import torch
from sklearn.exceptions import ConvergenceWarning
from sklearn.neural_network import MLPClassifier
from torch import nn

warnings.filterwarnings("ignore", category=ConvergenceWarning); torch.manual_seed(15); torch.set_num_threads(2)


def sinh(rng, n):
    n_hiem = int(0.05 * n); n_pho = n - n_hiem
    X = np.vstack([rng.normal([2, 2], 0.6, (n_pho, 2)), rng.normal([-3, -1], 0.4, (n_hiem, 2)), rng.normal([-1, -1], 0.9, (n, 2))])
    return X, np.r_[np.ones(n), np.zeros(n)], np.r_[np.zeros(n_pho), np.ones(n_hiem), np.full(n, 2)]


class VAE(nn.Module):
    def __init__(self):
        super().__init__(); self.enc = nn.Sequential(nn.Linear(2, 32), nn.ReLU(), nn.Linear(32, 4)); self.dec = nn.Sequential(nn.Linear(2, 32), nn.ReLU(), nn.Linear(32, 2))

    def forward(self, x):
        mu, logvar = self.enc(x).chunk(2, 1); z = mu + torch.exp(0.5 * logvar) * torch.randn_like(mu); return self.dec(z), mu, logvar


if __name__ == "__main__":
    rng = np.random.default_rng(15); Xtr, ytr, ctr = sinh(rng, 2000); Xte, yte, cte = sinh(rng, 2000)
    Xs = (Xtr - Xtr.mean(0)) / Xtr.std(0); Xt = torch.tensor(Xs, dtype=torch.float32)
    vae = VAE(); opt = torch.optim.Adam(vae.parameters(), lr=0.005)
    for _ in range(800):
        xh, mu, lv = vae(Xt); kl = 0.5 * (mu ** 2 + lv.exp() - 1 - lv).sum(1).mean()
        opt.zero_grad(); (((xh - Xt) ** 2).sum(1).mean() + kl).backward(); opt.step()
    with torch.no_grad():
        mu = vae.enc(Xt).chunk(2, 1)[0].numpy()
    H, xe, ye = np.histogram2d(mu[:, 0], mu[:, 1], bins=12)
    ix = np.clip(np.digitize(mu[:, 0], xe) - 1, 0, 11); iy = np.clip(np.digitize(mu[:, 1], ye) - 1, 0, 11); mat_do = H[ix, iy]
    assert mat_do[ctr == 1].mean() < mat_do[ctr == 0].mean() / 2, (mat_do[ctr == 1].mean(), mat_do[ctr == 0].mean())
    rec = lambda m: float(np.mean(m.predict(Xte)[cte == 1] == 1))
    m0 = MLPClassifier((8,), max_iter=300, random_state=0).fit(Xtr, ytr)
    w = 1 / (mat_do + 1); w /= w.sum(); chon = rng.choice(len(Xtr), len(Xtr), p=w)
    m1 = MLPClassifier((8,), max_iter=300, random_state=0).fit(Xtr[chon], ytr[chon])
    print(f"mật độ ẩn: cụm hiếm {mat_do[ctr == 1].mean():.1f}, cụm phổ biến {mat_do[ctr == 0].mean():.1f}; recall cụm hiếm trước {rec(m0):.2f}, sau {rec(m1):.2f}")
    assert rec(m1) > rec(m0)
    print("OK")
'''),
    ],
    ["Vì sao VAE giúp phát hiện nhóm hiếm mà không cần nhãn nhóm?",
     "Lấy mẫu lại theo mật độ có rủi ro gì?",
     "Chỉ số nào cần báo sau khi giảm thiên lệch?"]),

lesson("K6", 9, "6.036 Week 9: Máy trạng thái và quá trình quyết định Markov", 3.5,
    "Mô hình hoá bài toán tuần tự bằng máy trạng thái và MDP: trạng thái, hành động, hàm chuyển, phần thưởng, chính sách, hàm giá trị; cài value iteration trên lưới.",
    ["Máy trạng thái là nền của RNN và của MDP",
     "MDP: S, A, T, R, γ và chính sách π",
     "Hàm giá trị hữu hạn và vô hạn chiều",
     "Value iteration hội tụ về V* khi γ < 1",
     "Chính sách tối ưu lấy argmax theo Q"],
    oll("state_machines", "Week 9: State Machines and Markov Decision Processes", "tocmxrAmfAs", "Toàn bộ mục Sequential models: 11 video từ state machines đến Grid world example demos và các trang ghi chú."),
    [notes("mdp.html", "11: Markov Decision Processes", "Toàn bộ chương",
           "Định nghĩa và thuật toán value iteration theo ký hiệu của khoá.")],
    [("6.036 Week 9 Exercises, Lab, Homework", OLL + "week9_homework", "Cần đăng nhập Open Learning Library")],
    [
    ex("nhan_biet", "tinh_toan",
       "MDP hai trạng thái A, B; hành động ở và đi. Ở A: ở → A với thưởng 1; đi → B với xác suất 0,8 (thưởng 0) hoặc ở lại A với 0,2 (thưởng 0). Ở B: ở → B thưởng 3; đi → A thưởng 0. γ = 0,9. (a) Với chính sách luôn ở, tính V(A) và V(B). (b) Chạy hai vòng value iteration từ V = 0, ghi V sau mỗi vòng. (c) Chính sách tối ưu ở A là gì và vì sao dù đi mất thưởng tức thời?",
       "V^π(s) = R + γ Σ T V^π(s'). Value iteration: V(s) ← max_a [R(s,a) + γ Σ T(s,a,s') V(s')].",
       "(a) Luôn ở: V(A) = 1/(1 − 0,9) = 10; V(B) = 3/0,1 = 30. (b) Vòng 1: V(A) = max(1, 0) = 1; V(B) = max(3, 0) = 3. Vòng 2: V(A) = max(1 + 0,9·1, 0 + 0,9(0,8·3 + 0,2·1)) = max(1,9; 2,34) = 2,34; V(B) = max(3 + 2,7; 0 + 0,9·1) = 5,7. (c) Đi: bỏ thưởng 1 lúc này để tới B thu 3 mỗi bước; V*(A) qua đi ≈ 0,9(0,8·V*(B) + 0,2·V*(A)) lớn hơn 10.",
       "(a) đúng (3 điểm). (b) đúng hai vòng (4 điểm). (c) đúng với lý do (3 điểm)."),
    ex("van_dung", "code",
       "Cài value iteration cho lưới 5×5 có ô đích thưởng +10 (kết thúc), ô hố −10 (kết thúc), các bước khác −0,1; hành động lên xuống trái phải với 80% đi đúng hướng và 10% trượt sang mỗi bên; va tường thì đứng yên. γ = 0,95, dừng khi thay đổi lớn nhất dưới 1e-6. Trả về V và chính sách tham lam. Kiểm: V(đích) = 0 (trạng thái kết thúc), V tăng khi tới gần đích, chính sách ở ô cạnh đích chỉ về đích, số vòng lặp hữu hạn.",
       "Biểu diễn T bằng hàm trả về list (xác suất, trạng thái mới). Trạng thái kết thúc có V = 0 và không cập nhật.",
       "Bước 1: hàm buoc(s, a) cho trạng thái mới có xử lý tường. Bước 2: hàm chuyen(s, a) trả phân phối. Bước 3: value iteration. Bước 4: kiểm.",
       "Mô hình chuyển có trượt và tường (3 điểm). Value iteration đúng với điều kiện dừng (4 điểm). Ba kiểm tra (3 điểm).",
       r'''import numpy as np

N = 5; DICH = (0, 4); HO = (1, 3); GAMMA = 0.95
HUONG = {"len": (-1, 0), "xuong": (1, 0), "trai": (0, -1), "phai": (0, 1)}
BEN = {"len": ("trai", "phai"), "xuong": ("trai", "phai"), "trai": ("len", "xuong"), "phai": ("len", "xuong")}


def buoc(s, a):
    r, c = s; dr, dc = HUONG[a]; r2, c2 = r + dr, c + dc
    return (r2, c2) if 0 <= r2 < N and 0 <= c2 < N else s


def chuyen(s, a):
    return [(0.8, buoc(s, a)), (0.1, buoc(s, BEN[a][0])), (0.1, buoc(s, BEN[a][1]))]


def thuong(s2):
    return 10.0 if s2 == DICH else -10.0 if s2 == HO else -0.1


def value_iteration(eps=1e-6):
    V = np.zeros((N, N)); vong = 0
    while True:
        V_moi = V.copy()
        for r in range(N):
            for c in range(N):
                if (r, c) in (DICH, HO):
                    continue
                V_moi[r, c] = max(sum(p * (thuong(s2) + GAMMA * V[s2]) for p, s2 in chuyen((r, c), a)) for a in HUONG)
        vong += 1
        if np.abs(V_moi - V).max() < eps:
            return V_moi, vong
        V = V_moi


def chinh_sach(V):
    pi = {}
    for r in range(N):
        for c in range(N):
            if (r, c) not in (DICH, HO):
                pi[(r, c)] = max(HUONG, key=lambda a: sum(p * (thuong(s2) + GAMMA * V[s2]) for p, s2 in chuyen((r, c), a)))
    return pi


if __name__ == "__main__":
    V, vong = value_iteration(); pi = chinh_sach(V)
    print(np.round(V, 2)); print("vòng lặp:", vong)
    assert V[DICH] == 0 and V[0, 3] > V[0, 2] > V[0, 1] and pi[(0, 3)] == "phai" and vong < 1000
    print("OK")
'''),
    ex("mo_rong", "code",
       "Cài policy evaluation (giải hệ tuyến tính V = R + γ T V cho một chính sách cố định) và policy iteration trên cùng lưới của bài tập 2; kiểm policy iteration cho cùng V* với value iteration (sai khác dưới 1e-4) và số vòng cải thiện chính sách nhỏ hơn số vòng của value iteration. So sánh thời gian chạy.",
       "Đánh số trạng thái, lập ma trận T_π (25×25) và vector R_π; trạng thái kết thúc có hàng đơn vị và thưởng 0. Giải bằng np.linalg.solve.",
       "Bước 1: tái dùng mô hình. Bước 2: policy_evaluation(pi) giải hệ. Bước 3: policy_iteration lặp đánh giá và cải thiện đến khi chính sách không đổi. Bước 4: so với value iteration.",
       "Policy evaluation bằng hệ tuyến tính đúng (4 điểm). Policy iteration hội tụ về cùng V* (4 điểm). So vòng và thời gian (2 điểm).",
       r'''import time
import numpy as np

N = 5; DICH = (0, 4); HO = (1, 3); GAMMA = 0.95
HUONG = {"len": (-1, 0), "xuong": (1, 0), "trai": (0, -1), "phai": (0, 1)}
BEN = {"len": ("trai", "phai"), "xuong": ("trai", "phai"), "trai": ("len", "xuong"), "phai": ("len", "xuong")}
S = [(r, c) for r in range(N) for c in range(N)]; ID = {s: i for i, s in enumerate(S)}


def buoc(s, a):
    r, c = s; dr, dc = HUONG[a]; r2, c2 = r + dr, c + dc
    return (r2, c2) if 0 <= r2 < N and 0 <= c2 < N else s


def chuyen(s, a):
    return [(0.8, buoc(s, a)), (0.1, buoc(s, BEN[a][0])), (0.1, buoc(s, BEN[a][1]))]


def thuong(s2):
    return 10.0 if s2 == DICH else -10.0 if s2 == HO else -0.1


def q(V, s, a):
    return sum(p * (thuong(s2) + GAMMA * V[ID[s2]]) for p, s2 in chuyen(s, a))


def value_iteration(eps=1e-8):
    V = np.zeros(len(S)); vong = 0
    while True:
        V2 = np.array([0.0 if s in (DICH, HO) else max(q(V, s, a) for a in HUONG) for s in S]); vong += 1
        if np.abs(V2 - V).max() < eps:
            return V2, vong
        V = V2


def policy_evaluation(pi):
    T = np.zeros((len(S), len(S))); R = np.zeros(len(S))
    for s in S:
        i = ID[s]
        if s in (DICH, HO):
            T[i, i] = 1; continue
        for p, s2 in chuyen(s, pi[s]):
            T[i, ID[s2]] += p; R[i] += p * thuong(s2)
    return np.linalg.solve(np.eye(len(S)) - GAMMA * T, R)


def policy_iteration():
    pi = {s: "len" for s in S}; vong = 0
    while True:
        V = policy_evaluation(pi); vong += 1
        pi2 = {s: (pi[s] if s in (DICH, HO) else max(HUONG, key=lambda a: q(V, s, a))) for s in S}
        if pi2 == pi:
            return V, pi, vong
        pi = pi2


if __name__ == "__main__":
    t = time.perf_counter(); Vvi, vong_vi = value_iteration(); t_vi = time.perf_counter() - t
    t = time.perf_counter(); Vpi, pi, vong_pi = policy_iteration(); t_pi = time.perf_counter() - t
    print(f"value iteration: {vong_vi} vòng, {t_vi:.3f}s | policy iteration: {vong_pi} vòng, {t_pi:.3f}s | sai khác V {np.abs(Vvi - Vpi).max():.2e}")
    assert np.abs(Vvi - Vpi).max() < 1e-4 and vong_pi < vong_vi
    print("OK")
'''),
    ],
    ["MDP gồm năm thành phần nào?",
     "Value iteration dừng khi nào và vì sao hội tụ?",
     "Chính sách tối ưu suy ra từ V* bằng cách nào?"]),

lesson("K6", 10, "6.036 Week 10: Học tăng cường", 3.5,
    "Học khi không biết mô hình chuyển: bandit nhiều tay, học dựa mô hình, Q-learning với epsilon-greedy, và kết hợp mạng nơ-ron với Q-learning ở mức ý tưởng.",
    ["RL khác MDP ở chỗ T và R không biết trước",
     "Khai thác và khám phá: epsilon-greedy, UCB",
     "Q-learning cập nhật Q(s,a) theo mục tiêu r + γ max Q(s',·)",
     "Học dựa mô hình: ước lượng T, R rồi value iteration",
     "Hàm Q xấp xỉ bằng mạng khi trạng thái nhiều"],
    oll("reinforcement_learning", "Week 10: Reinforcement Learning", "RD8c9atplDU", "Toàn bộ mục Reinforcement learning: 9 video từ Introduction đến Reinforcement learning demos và các trang ghi chú."),
    [notes("reinforcement_learning.html", "12: Reinforcement Learning", "Toàn bộ chương",
           "Thuật toán Q-learning và bandit theo ký hiệu của khoá.")],
    [("6.036 Week 10 Exercises, Lab, Homework", OLL + "week10_homework", "Cần đăng nhập Open Learning Library")],
    [
    ex("nhan_biet", "tinh_toan",
       "Q-learning với α = 0,5, γ = 0,9, mọi Q ban đầu bằng 0. Tác tử ở s₁ chọn a, nhận r = 2, tới s₂ có Q(s₂, ·) = (1, 3). (a) Tính Q(s₁, a) mới. (b) Lặp lại cùng chuyển tiếp một lần nữa, Q(s₁, a) bằng bao nhiêu? (c) Với epsilon-greedy ε = 0,1 và 4 hành động, xác suất chọn hành động tốt nhất là bao nhiêu? (d) Vì sao ε nên giảm dần theo thời gian?",
       "Q ← Q + α[r + γ max Q(s',·) − Q]. Epsilon-greedy: với xác suất ε chọn đều ngẫu nhiên trong mọi hành động.",
       "(a) Mục tiêu 2 + 0,9·3 = 4,7; Q = 0 + 0,5(4,7 − 0) = 2,35. (b) Q = 2,35 + 0,5(4,7 − 2,35) = 3,525. (c) 0,9 + 0,1/4 = 0,925. (d) Đầu cần khám phá để ước lượng Q; về sau Q đã tốt thì khám phá nhiều chỉ làm mất phần thưởng.",
       "(a) và (b) đúng (5 điểm). (c) đúng (2 điểm). (d) đúng (3 điểm)."),
    ex("van_dung", "code",
       "Cài bandit 5 tay với phần thưởng Bernoulli có xác suất khác nhau; so ba chiến lược trong 5 000 bước, lặp 50 lần: tham lam thuần (ε = 0), epsilon-greedy ε = 0,1, và UCB1. Báo tổng phần thưởng trung bình và tỉ lệ chọn tay tốt nhất ở 1 000 bước cuối. Kiểm: epsilon-greedy và UCB tốt hơn tham lam thuần; UCB chọn tay tốt nhất ở cuối nhiều hơn 0,9.",
       "UCB1: chọn argmax [Q(a) + sqrt(2 ln t / n(a))], mỗi tay kéo một lần lúc đầu. Tham lam thuần với Q khởi tạo 0 dễ kẹt.",
       "Bước 1: hàm chạy chiến lược trả về chuỗi tay đã chọn và thưởng. Bước 2: vòng 50 lần. Bước 3: thống kê và assert.",
       "Ba chiến lược đúng (5 điểm). Lặp và thống kê (3 điểm). Kiểm hai điều kiện (2 điểm).",
       r'''import numpy as np

P = np.array([0.3, 0.5, 0.65, 0.4, 0.2]); TOT = int(P.argmax())


def chay(chien_luoc, rng, T=5000, eps=0.1):
    n = np.zeros(5); Q = np.zeros(5); chon = np.zeros(T, dtype=int); thuong = np.zeros(T)
    for t in range(T):
        if chien_luoc == "ucb" and t < 5:
            a = t
        elif chien_luoc == "ucb":
            a = int(np.argmax(Q + np.sqrt(2 * np.log(t + 1) / n)))
        elif chien_luoc == "eps" and rng.random() < eps:
            a = int(rng.integers(5))
        else:
            a = int(np.argmax(Q))
        r = float(rng.random() < P[a]); n[a] += 1; Q[a] += (r - Q[a]) / n[a]; chon[t] = a; thuong[t] = r
    return chon, thuong


if __name__ == "__main__":
    rng = np.random.default_rng(16); kq = {}
    for cl in ("tham_lam", "eps", "ucb"):
        tong, ti_le = [], []
        for _ in range(50):
            chon, thuong = chay(cl, rng); tong.append(thuong.sum()); ti_le.append(np.mean(chon[-1000:] == TOT))
        kq[cl] = (np.mean(tong), np.mean(ti_le))
        print(f"{cl}: thưởng {kq[cl][0]:.0f}, tỉ lệ chọn tay tốt ở cuối {kq[cl][1]:.2f}")
    assert kq["eps"][0] > kq["tham_lam"][0] and kq["ucb"][0] > kq["tham_lam"][0] and kq["ucb"][1] > 0.9
    print("OK")
'''),
    ex("mo_rong", "code",
       "Cài Q-learning dạng bảng cho lưới 5×5 của bài 9 (tác tử không biết T và R, chỉ tương tác), epsilon-greedy với ε giảm từ 1 về 0,05, α = 0,1, γ = 0,95, 3 000 tập. Kiểm: chính sách tham lam theo Q học được trùng chính sách tối ưu từ value iteration ở ít nhất 70% ô không kết thúc (các ô xa đích có Q gần bằng nhau giữa hai hướng nên không khớp hết); phần thưởng trung bình 200 tập cuối cao hơn 200 tập đầu.",
       "Môi trường: hàm step(s, a) lấy mẫu từ chuyen và trả (s', r, kết thúc). Giới hạn 100 bước mỗi tập.",
       "Bước 1: môi trường và value iteration tham chiếu. Bước 2: Q-learning. Bước 3: so chính sách và phần thưởng.",
       "Môi trường lấy mẫu đúng (2 điểm). Q-learning với ε giảm dần (4 điểm). So với chính sách tối ưu và đường học (4 điểm).",
       r'''import numpy as np

N = 5; DICH = (0, 4); HO = (1, 3); GAMMA = 0.95
HUONG = ["len", "xuong", "trai", "phai"]; DELTA = {"len": (-1, 0), "xuong": (1, 0), "trai": (0, -1), "phai": (0, 1)}
BEN = {"len": ("trai", "phai"), "xuong": ("trai", "phai"), "trai": ("len", "xuong"), "phai": ("len", "xuong")}


def buoc(s, a):
    r, c = s; dr, dc = DELTA[a]; r2, c2 = r + dr, c + dc
    return (r2, c2) if 0 <= r2 < N and 0 <= c2 < N else s


def chuyen(s, a):
    return [(0.8, buoc(s, a)), (0.1, buoc(s, BEN[a][0])), (0.1, buoc(s, BEN[a][1]))]


def thuong(s2):
    return 10.0 if s2 == DICH else -10.0 if s2 == HO else -0.1


def step(s, a, rng):
    ps, ss = zip(*chuyen(s, a)); s2 = ss[rng.choice(3, p=ps)]; return s2, thuong(s2), s2 in (DICH, HO)


def value_iteration():
    V = np.zeros((N, N))
    for _ in range(500):
        V2 = V.copy()
        for r in range(N):
            for c in range(N):
                if (r, c) not in (DICH, HO):
                    V2[r, c] = max(sum(p * (thuong(s2) + GAMMA * V[s2]) for p, s2 in chuyen((r, c), a)) for a in HUONG)
        V = V2
    return {s: max(HUONG, key=lambda a: sum(p * (thuong(s2) + GAMMA * V[s2]) for p, s2 in chuyen(s, a))) for s in [(r, c) for r in range(N) for c in range(N)] if s not in (DICH, HO)}


if __name__ == "__main__":
    rng = np.random.default_rng(17); Q = np.zeros((N, N, 4)); tong = []
    for ep in range(3000):
        eps = max(0.05, 1 - ep / 1500); s = (4, 0); r_tong = 0
        for _ in range(100):
            a = int(rng.integers(4)) if rng.random() < eps else int(np.argmax(Q[s]))
            s2, r, het = step(s, HUONG[a], rng)
            muc_tieu = r + (0 if het else GAMMA * Q[s2].max()); Q[s][a] += 0.1 * (muc_tieu - Q[s][a]); s = s2; r_tong += r
            if het:
                break
        tong.append(r_tong)
    toi_uu = value_iteration(); hoc = {s: HUONG[int(np.argmax(Q[s]))] for s in toi_uu}
    khop = np.mean([hoc[s] == toi_uu[s] for s in toi_uu])
    print(f"khớp chính sách tối ưu {khop:.2f}; thưởng 200 tập đầu {np.mean(tong[:200]):.2f}, 200 tập cuối {np.mean(tong[-200:]):.2f}")
    assert khop >= 0.7 and np.mean(tong[-200:]) > np.mean(tong[:200])
    print("OK")
'''),
    ],
    ["RL khác lập kế hoạch trên MDP ở điểm nào?",
     "Q-learning cập nhật theo mục tiêu gì?",
     "Vì sao cần khám phá và khi nào giảm khám phá?"]),
]
