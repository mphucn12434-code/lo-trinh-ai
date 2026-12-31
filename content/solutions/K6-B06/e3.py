import tempfile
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
