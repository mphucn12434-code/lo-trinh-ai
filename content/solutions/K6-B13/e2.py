import math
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
