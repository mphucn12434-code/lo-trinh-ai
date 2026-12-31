import torch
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
