import torch
from transformers import GPT2Config, GPT2LMHeadModel

torch.manual_seed(0); torch.set_num_threads(2)
VAN = ("đội rồng làm bảng điểm cho lớp. đội hổ làm bot nhắc lịch học. mỗi đội có ba thành viên và một mentor. ") * 6
chars = sorted(set(VAN)); idx = {c: i for i, c in enumerate(chars)}; V = len(chars); L = 32
data = torch.tensor([idx[c] for c in VAN])


def giai_ma(model, moi, n, cach, nhiet=1.0, k=5, gen=None):
    x = torch.tensor([[idx[c] for c in moi]])
    for _ in range(n):
        with torch.no_grad():
            logits = model(x[:, -L:]).logits[0, -1]
        if cach == "greedy":
            c = logits.argmax()
        elif cach == "nhiet":
            c = torch.multinomial(torch.softmax(logits / nhiet, 0), 1, generator=gen)[0]
        else:
            top = torch.topk(logits, k); c = top.indices[torch.multinomial(torch.softmax(top.values / nhiet, 0), 1, generator=gen)[0]]
        x = torch.cat([x, c.view(1, 1)], 1)
    return "".join(chars[i] for i in x[0])


if __name__ == "__main__":
    d, n_layer = 64, 2
    cfg = GPT2Config(vocab_size=V, n_positions=L, n_embd=d, n_layer=n_layer, n_head=4, bos_token_id=0, eos_token_id=0)
    model = GPT2LMHeadModel(cfg); opt = torch.optim.AdamW(model.parameters(), lr=0.003); gen = torch.Generator().manual_seed(0)
    for _ in range(200):
        s = torch.randint(0, len(data) - L - 1, (32,), generator=gen); x = torch.stack([data[i:i + L] for i in s])
        opt.zero_grad(); model(x, labels=x).loss.backward(); opt.step()
    model.eval()
    g1, g2 = giai_ma(model, "đội ", 40, "greedy"), giai_ma(model, "đội ", 40, "greedy"); assert g1 == g2
    assert giai_ma(model, "đội ", 40, "nhiet", nhiet=0.01, gen=torch.Generator().manual_seed(1)) == g1
    assert giai_ma(model, "đội ", 40, "topk", k=1, gen=torch.Generator().manual_seed(1)) == g1
    uoc = V * d + L * d + n_layer * 12 * d * d; thuc = model.num_parameters()
    print(f"greedy: {g1}\nước lượng {uoc}, thực {thuc}, lệch {100 * abs(thuc - uoc) / thuc:.1f}%")
    assert abs(thuc - uoc) / thuc < 0.05
    print("OK")
