import numpy as np


def sinh(rng, n):
    X = rng.random((n, 2)) * 2 - 1
    y = np.where(X[:, 1] - 0.5 * X[:, 0] > 0, 1, -1)
    lat = rng.random(n) < 0.08; y[lat] = -y[lat]
    return np.hstack([X, np.ones((n, 1))]), y


def perceptron(Xb, y, T=30):
    w = np.zeros(Xb.shape[1])
    for _ in range(T):
        for xi, yi in zip(Xb, y):
            if yi * (w @ xi) <= 0:
                w = w + yi * xi
    return w


def averaged(Xb, y, T=30):
    w = np.zeros(Xb.shape[1]); tong = np.zeros_like(w)
    for _ in range(T):
        for xi, yi in zip(Xb, y):
            if yi * (w @ xi) <= 0:
                w = w + yi * xi
            tong += w
    return tong / (T * len(Xb))


def loi(w, Xb, y):
    return float(np.mean(np.where(Xb @ w > 0, 1, -1) != y))


def cross_validate(hoc, X, y, k, rng):
    chi_so = rng.permutation(len(X))
    folds = np.array_split(chi_so, k)
    tong = 0.0
    for i in range(k):
        val = folds[i]; tr = np.concatenate([folds[j] for j in range(k) if j != i])
        tong += loi(hoc(X[tr], y[tr]), X[val], y[val])
    return tong / k


if __name__ == "__main__":
    rng = np.random.default_rng(9)
    X, y = sinh(rng, 100); Xte, yte = sinh(rng, 2000)
    cv = {"perceptron": cross_validate(perceptron, X, y, 5, np.random.default_rng(0)),
          "averaged": cross_validate(averaged, X, y, 5, np.random.default_rng(0))}
    chon = min(cv, key=cv.get)
    te = {"perceptron": loi(perceptron(X, y), Xte, yte), "averaged": loi(averaged(X, y), Xte, yte)}
    print("CV:", cv, "| chọn:", chon, "| kiểm tra độc lập:", te)
    assert te[chon] <= min(te.values()) + 0.02
    print("OK")
