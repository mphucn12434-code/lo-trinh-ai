import math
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
