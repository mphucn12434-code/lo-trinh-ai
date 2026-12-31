import numpy as np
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
