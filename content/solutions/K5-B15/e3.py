import numpy as np


def sigmoid(z): return np.where(z >= 0, 1 / (1 + np.exp(-z)), np.exp(z) / (1 + np.exp(z)))
def nll(a, y):
    a = np.clip(a, 1e-9, 1 - 1e-9); return float(-np.mean(y * np.log(a) + (1 - y) * np.log(1 - a)))


def sinh(rng, n):
    X = rng.random((n, 2)) * 2 - 1; y = ((X ** 2).sum(axis=1) < 0.6).astype(float)
    lat = rng.random(n) < 0.1; y[lat] = 1 - y[lat]; return X, y[:, None]


def huan_luyen(Xtr, ytr, Xva, yva, h=64, lam=0.0, p_giu=1.0, eta=0.01, buoc=2000, seed=0):
    rng = np.random.default_rng(seed)
    p = {"W1": rng.normal(size=(2, h)) / np.sqrt(2), "b1": np.zeros(h), "W2": rng.normal(size=(h, 1)) / np.sqrt(h), "b2": np.zeros(1)}
    m = {k: np.zeros_like(v) for k, v in p.items()}; v = {k: np.zeros_like(x) for k, x in p.items()}
    for t in range(1, buoc + 1):
        z1 = Xtr @ p["W1"] + p["b1"]; a1 = np.maximum(0, z1)
        mask = (rng.random(a1.shape) < p_giu) / p_giu if p_giu < 1 else 1.0
        a1d = a1 * mask
        a2 = sigmoid(a1d @ p["W2"] + p["b2"])
        d2 = (a2 - ytr) / len(Xtr); d1 = (d2 @ p["W2"].T) * mask * (z1 > 0)
        g = {"W2": a1d.T @ d2 + 2 * lam * p["W2"], "b2": d2.sum(axis=0), "W1": Xtr.T @ d1 + 2 * lam * p["W1"], "b1": d1.sum(axis=0)}
        for k in p:
            m[k] = 0.9 * m[k] + 0.1 * g[k]; v[k] = 0.999 * v[k] + 0.001 * g[k] ** 2
            p[k] -= eta * (m[k] / (1 - 0.9 ** t)) / (np.sqrt(v[k] / (1 - 0.999 ** t)) + 1e-8)
    du = lambda X: sigmoid(np.maximum(0, X @ p["W1"] + p["b1"]) @ p["W2"] + p["b2"])
    return nll(du(Xtr), ytr), nll(du(Xva), yva)


if __name__ == "__main__":
    rng = np.random.default_rng(22)
    Xtr, ytr = sinh(rng, 300); Xva, yva = sinh(rng, 1000)
    kq = {"không": huan_luyen(Xtr, ytr, Xva, yva), "weight decay": huan_luyen(Xtr, ytr, Xva, yva, lam=1e-3), "dropout": huan_luyen(Xtr, ytr, Xva, yva, p_giu=0.8)}
    for k, (tr, va) in kq.items():
        print(f"{k}: NLL tr {tr:.3f}, va {va:.3f}, khoảng cách {va - tr:.3f}")
    tr0, va0 = kq["không"]
    assert any(va <= va0 + 0.01 and (va - tr) < (va0 - tr0) for k, (tr, va) in kq.items() if k != "không")
    print("OK")
