import numpy as np


def sinh(rng, n):
    X = rng.random((n, 2)) * 2 - 1
    y = np.where(X[:, 1] - 0.5 * X[:, 0] > 0, 1, -1)
    lat = rng.random(n) < 0.08; y[lat] = -y[lat]
    return np.hstack([X, np.ones((n, 1))]), y


def perceptron(Xb, y, T):
    w = np.zeros(Xb.shape[1])
    for _ in range(T):
        for xi, yi in zip(Xb, y):
            if yi * (w @ xi) <= 0:
                w = w + yi * xi
    return w


def averaged_perceptron(Xb, y, T):
    w = np.zeros(Xb.shape[1]); tong = np.zeros_like(w)
    for _ in range(T):
        for xi, yi in zip(Xb, y):
            if yi * (w @ xi) <= 0:
                w = w + yi * xi
            tong += w
    return tong / (T * len(Xb))


def loi(w, Xb, y):
    return float(np.mean(np.where(Xb @ w > 0, 1, -1) != y))


if __name__ == "__main__":
    rng = np.random.default_rng(8)
    thang = 0
    for _ in range(10):
        Xtr, ytr = sinh(rng, 150); Xte, yte = sinh(rng, 2000)
        e1 = loi(perceptron(Xtr, ytr, 50), Xte, yte)
        e2 = loi(averaged_perceptron(Xtr, ytr, 50), Xte, yte)
        thang += e2 < e1
    print(f"averaged thắng {thang}/10")
    assert thang >= 6
    print("OK")
