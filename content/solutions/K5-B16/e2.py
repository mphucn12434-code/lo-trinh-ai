from itertools import combinations_with_replacement
import numpy as np

SEED = 23


def sigmoid(z): return np.where(z >= 0, 1 / (1 + np.exp(-z)), np.exp(z) / (1 + np.exp(z)))


def co_so(X, bac):
    return np.column_stack([np.prod(X[:, list(cs)], axis=1) if cs else np.ones(len(X)) for b in range(bac + 1) for cs in combinations_with_replacement(range(2), b)])


def perceptron(P, y, T=50):
    w = np.zeros(P.shape[1])
    for _ in range(T):
        for xi, yi in zip(P, y):
            if yi * (w @ xi) <= 0:
                w = w + yi * xi
    return lambda Q: np.where(Q @ w > 0, 1, -1)


def logistic(P, y01, lam, eta=0.3, buoc=1500):
    th = np.zeros(P.shape[1])
    for _ in range(buoc):
        th -= eta * (P.T @ (sigmoid(P @ th) - y01) / len(P) + 2 * lam * th)
    return lambda Q: np.where(sigmoid(Q @ th) > 0.5, 1, -1)


def mang(X, y01, h=16, eta=0.01, buoc=1500):
    rng = np.random.default_rng(SEED)
    p = {"W1": rng.normal(size=(2, h)) / np.sqrt(2), "b1": np.zeros(h), "W2": rng.normal(size=(h, 1)) / np.sqrt(h), "b2": np.zeros(1)}
    m = {k: 0 for k in p}; v = {k: 0 for k in p}; Y = y01[:, None]
    for t in range(1, buoc + 1):
        z1 = X @ p["W1"] + p["b1"]; a1 = np.maximum(0, z1); a2 = sigmoid(a1 @ p["W2"] + p["b2"])
        d2 = (a2 - Y) / len(X); d1 = (d2 @ p["W2"].T) * (z1 > 0)
        g = {"W2": a1.T @ d2, "b2": d2.sum(0), "W1": X.T @ d1, "b1": d1.sum(0)}
        for k in p:
            m[k] = 0.9 * m[k] + 0.1 * g[k]; v[k] = 0.999 * v[k] + 0.001 * g[k] ** 2
            p[k] -= eta * (m[k] / (1 - 0.9 ** t)) / (np.sqrt(v[k] / (1 - 0.999 ** t)) + 1e-8)
    return lambda Q: np.where(sigmoid(np.maximum(0, Q @ p["W1"] + p["b1"]) @ p["W2"] + p["b2"])[:, 0] > 0.5, 1, -1)


if __name__ == "__main__":
    rng = np.random.default_rng(SEED)
    X = rng.random((600, 2)) * 2 - 1; y = np.where(np.sin(3 * X[:, 0]) > X[:, 1], 1, -1)
    lat = rng.random(600) < 0.1; y[lat] = -y[lat]
    Xtr, ytr, Xva, yva = X[:400], y[:400], X[400:], y[400:]
    Ptr, Pva = co_so(Xtr, 3), co_so(Xva, 3); mu, sd = Ptr[:, 1:].mean(0), Ptr[:, 1:].std(0)
    Ptr[:, 1:] = (Ptr[:, 1:] - mu) / sd; Pva[:, 1:] = (Pva[:, 1:] - mu) / sd
    acc = lambda h, Q, t: float(np.mean(h(Q) == t))
    lams = [1e-3, 1e-2, 1e-1]
    lam = max(lams, key=lambda l: acc(logistic(Ptr[:300], (ytr[:300] + 1) / 2, l), Ptr[300:], ytr[300:]))
    bang = {"baseline đa số": float(np.mean(yva == (1 if (ytr == 1).sum() >= 200 else -1))),
            "perceptron bậc 3": acc(perceptron(Ptr, ytr), Pva, yva),
            f"logistic bậc 3 λ={lam}": acc(logistic(Ptr, (ytr + 1) / 2, lam), Pva, yva),
            "mạng h=16": acc(mang(Xtr, (ytr + 1) / 2), Xva, yva)}
    print(bang); print({"seed": SEED, "bac": 3, "lams": lams, "h": 16, "eta_mang": 0.01, "buoc": 1500})
    assert all(v > bang["baseline đa số"] for k, v in bang.items() if k != "baseline đa số")
    print("OK")
