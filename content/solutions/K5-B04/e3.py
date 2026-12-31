import numpy as np


def sinh(rng, n):
    X = rng.random((n, 2)) * 2 - 1
    return X, np.where(X[:, 1] > 0.5 * X[:, 0] + 0.2, 1, -1)


def loi(theta, theta0, X, y):
    return float(np.mean(np.where(X @ theta + theta0 > 0, 1, -1) != y))


def ngau_nhien(X, y, k, rng):
    tot = None
    for _ in range(k):
        th = rng.normal(size=2); th0 = rng.uniform(-1, 1); e = loi(th, th0, X, y)
        if tot is None or e < tot[0]:
            tot = (e, th, th0)
    return tot[1], tot[2]


def trong_tam(X, y):
    mp, mm = X[y == 1].mean(axis=0), X[y == -1].mean(axis=0)
    th = mp - mm
    return th, -th @ (mp + mm) / 2


if __name__ == "__main__":
    rng = np.random.default_rng(5)
    e_nn, e_tt = [], []
    for _ in range(50):
        Xtr, ytr = sinh(rng, 60); Xte, yte = sinh(rng, 1000)
        e_nn.append(loi(*ngau_nhien(Xtr, ytr, 200, rng), Xte, yte))
        e_tt.append(loi(*trong_tam(Xtr, ytr), Xte, yte))
    e_nn, e_tt = np.array(e_nn), np.array(e_tt)
    print(f"ngẫu nhiên k=200: {e_nn.mean():.3f} ± {e_nn.std():.3f}; trọng tâm: {e_tt.mean():.3f} ± {e_tt.std():.3f}")
    print("tốt hơn:", "trọng tâm" if e_tt.mean() < e_nn.mean() else "ngẫu nhiên")
    assert e_nn.mean() < 0.15 and e_tt.mean() < 0.15
    print("OK")
