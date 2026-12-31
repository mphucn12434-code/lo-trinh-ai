import numpy as np


def sigmoid(z): return np.where(z >= 0, 1 / (1 + np.exp(-z)), np.exp(z) / (1 + np.exp(z)))


def nll(a, y):
    a = np.clip(a, 1e-9, 1 - 1e-9); return float(-np.mean(y * np.log(a) + (1 - y) * np.log(1 - a)))


def sinh(rng, n):
    X = rng.random((n, 2)) * 2 - 1
    y = ((X ** 2).sum(axis=1) < 0.6).astype(float)
    lat = rng.random(n) < 0.1; y[lat] = 1 - y[lat]
    return X, y[:, None]


def huan_luyen(Xtr, ytr, Xva, yva, h, seed=0, eta=0.5, so_buoc=2000):
    rng = np.random.default_rng(seed)
    p = {"W1": rng.normal(size=(2, h)) / np.sqrt(2), "b1": np.zeros(h), "W2": rng.normal(size=(h, 1)) / np.sqrt(h), "b2": np.zeros(1)}
    lich_su = []
    for t in range(1, so_buoc + 1):
        z1 = Xtr @ p["W1"] + p["b1"]; a1 = np.maximum(0, z1); a2 = sigmoid(a1 @ p["W2"] + p["b2"])
        d2 = (a2 - ytr) / len(Xtr); d1 = (d2 @ p["W2"].T) * (z1 > 0)
        p["W2"] -= eta * a1.T @ d2; p["b2"] -= eta * d2.sum(axis=0); p["W1"] -= eta * Xtr.T @ d1; p["b1"] -= eta * d1.sum(axis=0)
        if t % 200 == 0:
            va = sigmoid(np.maximum(0, Xva @ p["W1"] + p["b1"]) @ p["W2"] + p["b2"])
            lich_su.append((t, nll(a2, ytr), nll(va, yva)))
    return lich_su


if __name__ == "__main__":
    rng = np.random.default_rng(21)
    Xtr, ytr = sinh(rng, 300); Xva, yva = sinh(rng, 1000)
    kq = {h: huan_luyen(Xtr, ytr, Xva, yva, h) for h in (2, 8, 64)}
    for h, ls in kq.items():
        print(f"h={h}: NLL tr cuối {ls[-1][1]:.3f}, NLL va nhỏ nhất {min(l[2] for l in ls):.3f} tại bước {min(ls, key=lambda l: l[2])[0]}")
    tot_nhat = min(kq, key=lambda h: min(l[2] for l in kq[h]))
    print("h tốt nhất theo validation:", tot_nhat)
    assert kq[64][-1][1] <= min(kq[2][-1][1], kq[8][-1][1])
    dung_som = min(kq[64], key=lambda l: l[2])[0]
    print("điểm dừng sớm của h=64:", dung_som, "(chưa overfit trong 2000 bước)" if dung_som == 2000 else "")
    print("OK")
