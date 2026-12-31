import numpy as np


def them_1(X):
    return np.hstack([X, np.ones((len(X), 1))])


def ols(X, y):
    Xb = them_1(X)
    return np.linalg.solve(Xb.T @ Xb, Xb.T @ y)


def ridge(X, y, lam):
    Xb = them_1(X); I = np.eye(Xb.shape[1]); I[-1, -1] = 0
    return np.linalg.solve(Xb.T @ Xb + lam * len(X) * I, Xb.T @ y)


def gd_hoi_quy(X, y, eta=0.1, buoc=5000):
    Xb = them_1(X); th = np.zeros(Xb.shape[1])
    for _ in range(buoc):
        th -= eta * 2 * Xb.T @ (Xb @ th - y) / len(X)
    return th


if __name__ == "__main__":
    rng = np.random.default_rng(16)
    X = rng.normal(size=(200, 3)); th_that = np.array([1.5, -2.0, 0.5]); y = X @ th_that + 1 + 0.3 * rng.normal(size=200)
    a, b = ols(X, y), gd_hoi_quy(X, y)
    assert np.allclose(a, b, atol=1e-3) and np.allclose(a[:3], th_that, atol=0.15)
    X4 = np.hstack([X, (X[:, 0] + X[:, 1])[:, None]])
    Xb = them_1(X4)
    suy_bien = False
    try:
        th4 = ols(X4, y); suy_bien = np.linalg.cond(Xb.T @ Xb) > 1e10
    except np.linalg.LinAlgError:
        suy_bien = True
    assert suy_bien
    r = ridge(X4, y, 0.01); assert np.all(np.isfinite(r)) and np.linalg.norm(r) < 10
    chuan = [np.linalg.norm(ridge(X, y, lam)[:3]) for lam in (0, 0.1, 1, 10)]
    assert all(chuan[i] >= chuan[i + 1] - 1e-9 for i in range(3)), chuan
    print("OK")
