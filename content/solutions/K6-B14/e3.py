import copy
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
