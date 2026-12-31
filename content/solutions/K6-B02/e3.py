import numpy as np
import torch
from torch import nn

torch.manual_seed(3); torch.set_num_threads(2)


def ve(rng, n, vung):
    X = np.zeros((n, 1, 16, 16), dtype=np.float32); y = rng.integers(0, 2, n)
    for i in range(n):
        s = rng.integers(5, 8); r, c = rng.integers(vung[0], vung[1] - s + 1, 2)
        if y[i] == 0:
            X[i, 0, r:r + s, c:c + s] = 1
        else:
            X[i, 0, r + s // 2, c:c + s] = 1; X[i, 0, r:r + s, c + s // 2] = 1
    X += 0.2 * rng.normal(size=X.shape).astype(np.float32)
    return torch.tensor(X), torch.tensor(y)


def huan_luyen(model, X, y, epochs=15):
    opt = torch.optim.Adam(model.parameters(), lr=0.003); loss_fn = nn.CrossEntropyLoss()
    for _ in range(epochs):
        perm = torch.randperm(len(X))
        for i in range(0, len(X), 64):
            b = perm[i:i + 64]; opt.zero_grad(); loss_fn(model(X[b]), y[b]).backward(); opt.step()
    return model


if __name__ == "__main__":
    rng = np.random.default_rng(3)
    Xtr, ytr = ve(rng, 1500, (4, 12)); Xte, yte = ve(rng, 1000, (0, 16))
    dense = nn.Sequential(nn.Flatten(), nn.Linear(256, 64), nn.ReLU(), nn.Linear(64, 2))
    cnn = nn.Sequential(nn.Conv2d(1, 8, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2), nn.Conv2d(8, 16, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2), nn.Flatten(), nn.Linear(16 * 4 * 4, 2))
    kq = {}
    for ten, m in (("dense", dense), ("cnn", cnn)):
        huan_luyen(m, Xtr, ytr, epochs=25); m.eval()
        with torch.no_grad():
            kq[ten] = ((m(Xte).argmax(1) == yte).float().mean().item(), sum(p.numel() for p in m.parameters()))
    print({k: (round(a, 3), n) for k, (a, n) in kq.items()})
    assert kq["cnn"][0] > kq["dense"][0] and kq["cnn"][0] > 0.8
    print("OK")
