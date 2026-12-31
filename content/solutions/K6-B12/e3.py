import numpy as np
import torch
from torch import nn

torch.manual_seed(21); torch.set_num_threads(2)


def ve(rng, n):
    X = np.zeros((n, 1, 16, 16), dtype=np.float32); y = rng.integers(0, 2, n)
    for i in range(n):
        s = rng.integers(6, 9); r, c = rng.integers(2, 14 - s + 1, 2)
        if y[i] == 0:
            X[i, 0, r:r + s, c:c + s] = 1
        else:
            X[i, 0, r:r + s, c] = 1; X[i, 0, r + s - 1, c:c + s] = 1
    X += 0.1 * rng.normal(size=X.shape).astype(np.float32)
    return torch.tensor(X), torch.tensor(y)


def cnn():
    return nn.Sequential(nn.Conv2d(1, 8, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2), nn.Conv2d(8, 16, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2), nn.Flatten(), nn.Linear(256, 2))


def fgsm(m, X, y, eps):
    X = X.clone().requires_grad_(True); nn.CrossEntropyLoss()(m(X), y).backward()
    return (X + eps * X.grad.sign()).detach()


def acc(m, X, y):
    m.eval()
    with torch.no_grad():
        return (m(X).argmax(1) == y).float().mean().item()


def huan_luyen(m, X, y, doi_khang, epochs=10, eps=0.3):
    opt = torch.optim.Adam(m.parameters(), lr=0.003); lf = nn.CrossEntropyLoss()
    for _ in range(epochs):
        perm = torch.randperm(len(X))
        for i in range(0, len(X), 64):
            b = perm[i:i + 64]; xb, yb = X[b], y[b]
            if doi_khang:
                m.eval(); xb = torch.cat([xb, fgsm(m, xb, yb, eps)]); yb = torch.cat([yb, yb])
            m.train(); opt.zero_grad(); lf(m(xb), yb).backward(); opt.step()
    return m


if __name__ == "__main__":
    rng = np.random.default_rng(21); Xtr, ytr = ve(rng, 1500); Xte, yte = ve(rng, 600); eps = 0.3
    m = huan_luyen(cnn(), Xtr, ytr, False)
    goc = acc(m, Xte, yte); m.eval(); X_adv = fgsm(m, Xte, yte, eps); adv = acc(m, X_adv, yte)
    ngau = acc(m, Xte + eps * torch.sign(torch.randn_like(Xte)), yte)
    print(f"gốc {goc:.2f}, FGSM {adv:.2f}, nhiễu ngẫu nhiên {ngau:.2f}")
    assert goc - adv >= 0.3 and goc - ngau < 0.1
    torch.manual_seed(21); m2 = huan_luyen(cnn(), Xtr, ytr, True); m2.eval()
    adv2 = acc(m2, fgsm(m2, Xte, yte, eps), yte)
    print(f"sau huấn luyện đối kháng: FGSM {adv2:.2f}")
    assert adv2 > adv + 0.15
    print("OK")
