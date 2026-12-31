import numpy as np


def sigmoid(z): return np.where(z >= 0, 1 / (1 + np.exp(-z)), np.exp(z) / (1 + np.exp(z)))


def forward(X, p):
    z1 = X @ p["W1"] + p["b1"]; a1 = np.maximum(0, z1)
    z2 = a1 @ p["W2"] + p["b2"]; a2 = sigmoid(z2)
    return z1, a1, z2, a2


def loss(X, y, p):
    a2 = np.clip(forward(X, p)[3], 1e-12, 1 - 1e-12)
    return float(-np.mean(y * np.log(a2) + (1 - y) * np.log(1 - a2)))


def backward(X, y, p):
    z1, a1, z2, a2 = forward(X, p); n = len(X)
    d2 = (a2 - y) / n
    g = {"W2": a1.T @ d2, "b2": d2.sum(axis=0)}
    d1 = (d2 @ p["W2"].T) * (z1 > 0)
    g["W1"] = X.T @ d1; g["b1"] = d1.sum(axis=0)
    return g


if __name__ == "__main__":
    rng = np.random.default_rng(20)
    p = {"W1": 0.1 * rng.normal(size=(3, 4)), "b1": 0.1 * rng.normal(size=4), "W2": 0.1 * rng.normal(size=(4, 1)), "b2": 0.1 * rng.normal(size=1)}
    X = rng.normal(size=(20, 3)); y = (rng.random((20, 1)) < 0.5).astype(float)
    g = backward(X, y, p); h = 1e-6; so_kiem = 0
    for ten, M in p.items():
        for idx in np.ndindex(M.shape):
            goc = M[idx]
            M[idx] = goc + h; lp = loss(X, y, p); M[idx] = goc - h; lm = loss(X, y, p); M[idx] = goc
            so = (lp - lm) / (2 * h)
            assert abs(so - g[ten][idx]) / max(abs(so), 1e-8) < 1e-5, (ten, idx, so, g[ten][idx])
            so_kiem += 1
    print(f"đã kiểm {so_kiem} phần tử gradient")
    print("OK")
