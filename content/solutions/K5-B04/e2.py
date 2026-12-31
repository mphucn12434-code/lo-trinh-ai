import numpy as np


def sinh(rng, n):
    X = rng.random((n, 2)) * 2 - 1
    y = np.where(X[:, 1] > 0.5 * X[:, 0] + 0.2, 1, -1)
    return X, y


def loi(theta, theta0, X, y):
    return float(np.mean(np.where(X @ theta + theta0 > 0, 1, -1) != y))


def hoc_ngau_nhien(X, y, k, rng):
    tot = None
    for _ in range(k):
        th = rng.normal(size=X.shape[1]); th0 = rng.uniform(-1, 1)
        e = loi(th, th0, X, y)
        if tot is None or e < tot[0]:
            tot = (e, th, th0)
    return tot[1], tot[2]


if __name__ == "__main__":
    rng = np.random.default_rng(4)
    Xtr, ytr = sinh(rng, 60); Xte, yte = sinh(rng, 1000)
    truoc = 1.0
    for k in (1, 10, 100, 1000):
        th, th0 = hoc_ngau_nhien(Xtr, ytr, k, np.random.default_rng(10))
        e_tr, e_te = loi(th, th0, Xtr, ytr), loi(th, th0, Xte, yte)
        print(f"k={k:5d}: huấn luyện {e_tr:.3f}, kiểm tra {e_te:.3f}")
        assert e_tr <= truoc; truoc = e_tr
    assert e_te < 0.1
    print("OK")
