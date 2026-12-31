import numpy as np


def them_1(X):
    return np.hstack([X, np.ones((len(X), 1))])


def ridge_dong(X, y, lam):
    Xb = them_1(X); I = np.eye(Xb.shape[1]); I[-1, -1] = 0
    return np.linalg.solve(Xb.T @ Xb / len(X) + lam * I, Xb.T @ y / len(X))


def muc_tieu(th, Xb, y, lam):
    return float(np.mean((Xb @ th - y) ** 2) + lam * th[:-1] @ th[:-1])


def sgd_ridge(X, y, lam, eta0=0.05, epoch=30, batch=32, rng=None):
    rng = rng or np.random.default_rng(0)
    Xb = them_1(X); th = np.zeros(Xb.shape[1]); mask = np.ones_like(th); mask[-1] = 0; t = 0
    for e in range(epoch):
        for i in range(0, len(X), batch):
            idx = rng.permutation(len(X))[i:i + batch] if i == 0 else idx_all[i:i + batch]
            if i == 0:
                idx_all = rng.permutation(len(X)); idx = idx_all[:batch]
            g = 2 * Xb[idx].T @ (Xb[idx] @ th - y[idx]) / len(idx) + 2 * lam * th * mask
            th -= eta0 / (1 + t / 100) * g; t += 1
        if e % 10 == 9:
            print(f"epoch {e + 1}: mục tiêu {muc_tieu(th, Xb, y, lam):.4f}")
    return th


if __name__ == "__main__":
    rng = np.random.default_rng(18)
    X = rng.normal(size=(2000, 4)); y = X @ np.array([2, -1, 0.5, 3]) + 0.7 + 0.5 * rng.normal(size=2000)
    dong = ridge_dong(X, y, 0.01)
    sgd = sgd_ridge(X, y, 0.01, rng=rng)
    print("sai khác", np.linalg.norm(sgd - dong))
    assert np.linalg.norm(sgd - dong) < 0.05
    print("OK")
