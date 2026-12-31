import numpy as np
import torch
from torch import nn

torch.manual_seed(4); torch.set_num_threads(2)


def ve(rng, n):
    X = np.zeros((n, 1, 16, 16), dtype=np.float32); y = rng.integers(0, 2, n)
    for i in range(n):
        s = rng.integers(6, 9); r, c = rng.integers(2, 14 - s + 1, 2)
        if y[i] == 0:
            X[i, 0, r:r + s, c:c + s] = 1
        else:
            X[i, 0, r:r + s, c] = 1; X[i, 0, r + s - 1, c:c + s] = 1      # chữ L, chỉ một hướng
    X += 0.2 * rng.normal(size=X.shape).astype(np.float32)
    return torch.tensor(X), torch.tensor(y)


def augment(xb, gen):
    k = int(torch.randint(0, 4, (1,), generator=gen)); xb = torch.rot90(xb, k, dims=(2, 3))
    if torch.rand(1, generator=gen) < 0.5:
        xb = torch.flip(xb, dims=(3,))
    return xb


def cnn():
    return nn.Sequential(nn.Conv2d(1, 8, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2), nn.Conv2d(8, 16, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2), nn.Flatten(), nn.Linear(256, 2))


def huan_luyen(model, X, y, aug, epochs=12):
    gen = torch.Generator().manual_seed(0); opt = torch.optim.Adam(model.parameters(), lr=0.003); loss_fn = nn.CrossEntropyLoss()
    for _ in range(epochs):
        perm = torch.randperm(len(X))
        for i in range(0, len(X), 64):
            b = perm[i:i + 64]; xb = augment(X[b], gen) if aug else X[b]
            opt.zero_grad(); loss_fn(model(xb), y[b]).backward(); opt.step()
    return model


if __name__ == "__main__":
    rng = np.random.default_rng(4)
    Xtr, ytr = ve(rng, 1500); Xte, yte = ve(rng, 1000)
    gen = torch.Generator().manual_seed(99)
    Xte = torch.cat([augment(Xte[i:i + 1], gen) for i in range(len(Xte))])
    kq = {}
    for ten, aug in (("không aug", False), ("có aug", True)):
        torch.manual_seed(4); m = huan_luyen(cnn(), Xtr, ytr, aug).eval()
        with torch.no_grad():
            kq[ten] = (m(Xte).argmax(1) == yte).float().mean().item()
    print({k: round(v, 3) for k, v in kq.items()})
    assert kq["có aug"] >= kq["không aug"] and kq["có aug"] > 0.9
    print("OK")
