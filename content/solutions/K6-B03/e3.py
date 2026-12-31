import copy
import numpy as np
import torch
from torch import nn

torch.manual_seed(5); torch.set_num_threads(2)


def ve(rng, n, cap):
    X = np.zeros((n, 1, 16, 16), dtype=np.float32); y = rng.integers(0, 2, n)
    for i in range(n):
        s = rng.integers(6, 9); r, c = rng.integers(1, 15 - s + 1, 2); hinh = cap[y[i]]
        if hinh == "vuong":
            X[i, 0, r:r + s, c:c + s] = 1
        elif hinh == "L":
            X[i, 0, r:r + s, c] = 1; X[i, 0, r + s - 1, c:c + s] = 1
        elif hinh == "T":
            X[i, 0, r, c:c + s] = 1; X[i, 0, r:r + s, c + s // 2] = 1
        else:
            for d in range(s):
                X[i, 0, r + d, c + (s - 1 - d) // 2:c + s - (s - 1 - d) // 2] = 1
    X += 0.2 * rng.normal(size=X.shape).astype(np.float32)
    return torch.tensor(X), torch.tensor(y)


def dac_trung():
    return nn.Sequential(nn.Conv2d(1, 8, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2), nn.Conv2d(8, 16, 3, padding=1), nn.ReLU(), nn.MaxPool2d(2), nn.Flatten())


def huan_luyen(model, X, y, epochs, lr, chi_tham_so=None):
    ps = chi_tham_so if chi_tham_so is not None else model.parameters()
    opt = torch.optim.Adam(ps, lr=lr); loss_fn = nn.CrossEntropyLoss()
    for _ in range(epochs):
        perm = torch.randperm(len(X))
        for i in range(0, len(X), 32):
            b = perm[i:i + 32]; opt.zero_grad(); loss_fn(model(X[b]), y[b]).backward(); opt.step()
    return model


def acc(model, X, y):
    model.eval()
    with torch.no_grad():
        return (model(X).argmax(1) == y).float().mean().item()


if __name__ == "__main__":
    rng = np.random.default_rng(5)
    Xs, ys = ve(rng, 1500, ("vuong", "L")); Xd, yd = ve(rng, 100, ("tam_giac", "T")); Xdt, ydt = ve(rng, 1000, ("tam_giac", "T"))
    nguon = nn.Sequential(dac_trung(), nn.Linear(256, 2)); huan_luyen(nguon, Xs, ys, 12, 0.003)
    torch.manual_seed(5); tu_dau = huan_luyen(nn.Sequential(dac_trung(), nn.Linear(256, 2)), Xd, yd, 30, 0.003)
    dong_bang = nn.Sequential(copy.deepcopy(nguon[0]), nn.Linear(256, 2)); dong_bang[0].requires_grad_(False)
    huan_luyen(dong_bang, Xd, yd, 30, 0.003, chi_tham_so=dong_bang[1].parameters())
    tinh_chinh = nn.Sequential(copy.deepcopy(nguon[0]), nn.Linear(256, 2)); huan_luyen(tinh_chinh, Xd, yd, 30, 0.0005)
    kq = {"từ đầu": acc(tu_dau, Xdt, ydt), "đóng băng": acc(dong_bang, Xdt, ydt), "tinh chỉnh": acc(tinh_chinh, Xdt, ydt)}
    print({k: round(v, 3) for k, v in kq.items()})
    assert max(kq["đóng băng"], kq["tinh chỉnh"]) > kq["từ đầu"]
    print("OK")
