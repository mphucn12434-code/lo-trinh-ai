import numpy as np
import torch
from torch import nn
from torch.utils.data import DataLoader, TensorDataset

torch.manual_seed(1); torch.set_num_threads(2)


def sinh(rng, n):
    X = rng.random((n, 2)) * 2 - 1; y = ((X ** 2).sum(axis=1) < 0.6).astype(np.float32)
    lat = rng.random(n) < 0.10; y[lat] = 1 - y[lat]
    return torch.tensor(X, dtype=torch.float32), torch.tensor(y)[:, None]


def danh_gia(model, loader, loss_fn):
    model.eval(); tong, dung, n = 0.0, 0, 0
    with torch.no_grad():
        for xb, yb in loader:
            out = model(xb); tong += loss_fn(out, yb).item() * len(xb); dung += ((out > 0).float() == yb).sum().item(); n += len(xb)
    return tong / n, dung / n


def train(model, loader_tr, loader_va, epochs=200, lr=0.003, weight_decay=0.0, patience=15):
    loss_fn = nn.BCEWithLogitsLoss(); opt = torch.optim.Adam(model.parameters(), lr=lr, weight_decay=weight_decay)
    lich_su, tot, xau, tot_state = [], np.inf, 0, None
    for e in range(epochs):
        model.train()
        for xb, yb in loader_tr:
            opt.zero_grad(); loss_fn(model(xb), yb).backward(); opt.step()
        ltr, atr = danh_gia(model, loader_tr, loss_fn); lva, ava = danh_gia(model, loader_va, loss_fn)
        lich_su.append((ltr, lva, atr, ava))
        if lva < tot - 1e-4:
            tot, xau, tot_state = lva, 0, {k: v.clone() for k, v in model.state_dict().items()}
        else:
            xau += 1
            if xau >= patience:
                break
    model.load_state_dict(tot_state)
    return lich_su


def mang(dropout):
    lop = []
    for i, o in ((2, 128), (128, 128), (128, 128)):
        lop += [nn.Linear(i, o), nn.ReLU()] + ([nn.Dropout(dropout)] if dropout else [])
    return nn.Sequential(*lop, nn.Linear(128, 1))


if __name__ == "__main__":
    rng = np.random.default_rng(1)
    Xtr, ytr = sinh(rng, 300); Xva, yva = sinh(rng, 1000)
    ltr = DataLoader(TensorDataset(Xtr, ytr), batch_size=32, shuffle=True); lva = DataLoader(TensorDataset(Xva, yva), batch_size=256)
    torch.manual_seed(1); h0 = train(mang(0.0), ltr, lva)
    torch.manual_seed(1); h1 = train(mang(0.3), ltr, lva, weight_decay=1e-3)
    kc0 = h0[-1][1] - h0[-1][0]; kc1 = h1[-1][1] - h1[-1][0]
    print(f"không reg: {len(h0)} epoch, acc va {h0[-1][3]:.3f}, khoảng cách {kc0:.3f} | có reg: {len(h1)} epoch, acc va {h1[-1][3]:.3f}, khoảng cách {kc1:.3f}")
    assert h0[-1][3] > 0.8 and h1[-1][3] > 0.8 and h1[-1][1] <= h0[-1][1] + 0.02
    print("OK")
