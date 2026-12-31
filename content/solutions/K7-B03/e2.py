import torch
from torch import nn

torch.manual_seed(2)


def mat_na_padding(attention_mask):
    return attention_mask == 0      # True tại vị trí đệm, đúng quy ước key_padding_mask


if __name__ == "__main__":
    d, T = 16, 6; mha = nn.MultiheadAttention(d, 4, batch_first=True).eval(); x = torch.randn(1, T, d)
    causal = torch.triu(torch.ones(T, T, dtype=torch.bool), 1)
    with torch.no_grad():
        y = mha(x, x, x, attn_mask=causal, need_weights=False)[0]
        x2 = x.clone(); x2[0, 4:] += 3; y2 = mha(x2, x2, x2, attn_mask=causal, need_weights=False)[0]
        assert torch.allclose(y[0, :4], y2[0, :4], atol=1e-6) and not torch.allclose(y[0, 4:], y2[0, 4:])
        e = mha(x, x, x, need_weights=False)[0]; e2 = mha(x2, x2, x2, need_weights=False)[0]
        assert not torch.allclose(e[0, 0], e2[0, 0], atol=1e-6)
        am = torch.tensor([[1, 1, 1, 1, 0, 0]]); p = mha(x, x, x, key_padding_mask=mat_na_padding(am), need_weights=False)[0]
        x3 = x.clone(); x3[0, 4:] = torch.randn(2, d); p2 = mha(x3, x3, x3, key_padding_mask=mat_na_padding(am), need_weights=False)[0]
        assert torch.allclose(p[0, :4], p2[0, :4], atol=1e-6)
    print("decoder (nhân quả): token trước không thấy token sau; encoder: mọi token thấy nhau; padding mask: token đệm bị bỏ qua")
    print("OK")
