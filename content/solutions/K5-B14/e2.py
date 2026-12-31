import numpy as np


def sigmoid(z): return np.where(z >= 0, 1 / (1 + np.exp(-z)), np.exp(z) / (1 + np.exp(z)))


def forward(X, p):
    z1 = X @ p["W1"] + p["b1"]; a1 = np.maximum(0, z1); a2 = sigmoid(a1 @ p["W2"] + p["b2"]); return z1, a1, a2


def buoc(X, y, p, eta):
    z1, a1, a2 = forward(X, p); n = len(X); d2 = (a2 - y) / n
    d1 = (d2 @ p["W2"].T) * (z1 > 0)
    p["W2"] -= eta * a1.T @ d2; p["b2"] -= eta * d2.sum(axis=0)
    p["W1"] -= eta * X.T @ d1; p["b1"] -= eta * d1.sum(axis=0)


def huan_luyen(X, y, h, seed, khoi_tao_0=False, eta=0.5, so_buoc=3000):
    rng = np.random.default_rng(seed); s = 0.0 if khoi_tao_0 else 0.5
    p = {"W1": s * rng.normal(size=(2, h)), "b1": np.zeros(h), "W2": s * rng.normal(size=(h, 1)), "b2": np.zeros(1)}
    for _ in range(so_buoc):
        buoc(X, y, p, eta)
    return float(np.mean((forward(X, p)[2] > 0.5) == y))


if __name__ == "__main__":
    X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float); y = np.array([[0], [1], [1], [0]], dtype=float)
    for h in (2, 4):
        dat = sum(huan_luyen(X, y, h, s) == 1.0 for s in range(5))
        print(f"{h} nơ-ron ẩn: {dat}/5 seed đạt 100%")
        if h == 4:
            assert dat >= 4
    dat0 = sum(huan_luyen(X, y, 4, s, khoi_tao_0=True) == 1.0 for s in range(5))
    print(f"khởi tạo 0: {dat0}/5 seed đạt 100%")
    assert dat0 == 0
    print("OK")
