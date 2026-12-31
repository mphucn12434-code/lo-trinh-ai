import numpy as np
import torch
from torch import nn
from torch.utils.data import DataLoader, TensorDataset

torch.manual_seed(0); torch.set_num_threads(2)


def sinh(rng, n):
    X = rng.random((n, 2)) * 2 - 1; y = ((X ** 2).sum(axis=1) < 0.6).astype(float)
    lat = rng.random(n) < 0.05; y[lat] = 1 - y[lat]
    return torch.tensor(X, dtype=torch.float64), torch.tensor(y, dtype=torch.float64)[:, None]


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    Xtr, ytr = sinh(rng, 800); Xva, yva = sinh(rng, 1000)
    model = nn.Sequential(nn.Linear(2, 32), nn.ReLU(), nn.Linear(32, 1)).double()
    loss_fn = nn.BCEWithLogitsLoss(); opt = torch.optim.Adam(model.parameters(), lr=0.01)
    loader = DataLoader(TensorDataset(Xtr, ytr), batch_size=32, shuffle=True)
    for epoch in range(30):
        for xb, yb in loader:
            opt.zero_grad(); loss = loss_fn(model(xb), yb); loss.backward(); opt.step()
    with torch.no_grad():
        acc = ((model(Xva) > 0).double() == yva).double().mean().item()
    print(f"độ chính xác validation {acc:.3f}")
    assert acc > 0.9
    W = model[0].weight; model.zero_grad(); loss_fn(model(Xtr), ytr).backward(); g = W.grad[0, 0].item()
    h = 1e-6
    with torch.no_grad():
        W[0, 0] += h; lp = loss_fn(model(Xtr), ytr).item(); W[0, 0] -= 2 * h; lm = loss_fn(model(Xtr), ytr).item(); W[0, 0] += h
    so = (lp - lm) / (2 * h)
    assert abs(so - g) / max(abs(so), 1e-8) < 1e-3, (so, g)
    print("OK")
