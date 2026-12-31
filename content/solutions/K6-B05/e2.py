import math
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
