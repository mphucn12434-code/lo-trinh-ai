from itertools import combinations_with_replacement
import numpy as np


def sigmoid(z): return np.where(z >= 0, 1 / (1 + np.exp(-z)), np.exp(z) / (1 + np.exp(z)))
def ll(th, X, y):
    p = np.clip(sigmoid(X @ th), 1e-12, 1 - 1e-12); return float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p)))


def co_so(X, bac):
    return np.column_stack([np.prod(X[:, list(cs)], axis=1) for b in range(1, bac + 1) for cs in combinations_with_replacement(range(2), b)])


def huan_luyen(Xtr, ytr, Xva, yva, eta, lam, buoc=1500, nan_tai=None):
    th = np.zeros(Xtr.shape[1]); ls = []
    for t in range(buoc):
        X = Xtr.copy()
        if nan_tai is not None and t == nan_tai:
            X[0, 0] = np.nan
        th -= eta * (X.T @ (sigmoid(X @ th) - ytr) / len(X) + 2 * lam * th)
        ls.append((ll(th, Xtr, ytr), ll(th, Xva, yva)))
    return np.array(ls)


if __name__ == "__main__":
    rng = np.random.default_rng(34)
    X = rng.random((460, 2)) * 2 - 1; y = ((X[:, 0] ** 2 + X[:, 1] ** 2 < 0.5) ^ (rng.random(460) < 0.2)).astype(float)
    Ptr, Pva = co_so(X[:60], 8), co_so(X[60:], 8); mu, sd = Ptr.mean(0), Ptr.std(0) + 1e-12
    Ptr, Pva = np.hstack([(Ptr - mu) / sd, np.ones((60, 1))]), np.hstack([(Pva - mu) / sd, np.ones((400, 1))])
    ytr, yva = y[:60], y[60:]
    dao_dong = huan_luyen(Ptr, ytr, Pva, yva, eta=30.0, lam=0)[:, 0]
    assert np.mean(np.diff(dao_dong) > 0) > 0.3, "learning rate lớn phải gây dao động"
    nan = huan_luyen(Ptr, ytr, Pva, yva, eta=0.3, lam=0, nan_tai=200)
    assert np.isfinite(nan[199, 0]) and np.isnan(nan[200:, 0]).all(), "NaN phải lan từ bước 200"
    over = huan_luyen(Ptr, ytr, Pva, yva, eta=0.3, lam=0)
    assert over[-1, 0] < over[100, 0] and over[-1, 1] > over[:, 1].min() + 0.02, "λ=0 phải overfit"
    reg = huan_luyen(Ptr, ytr, Pva, yva, eta=0.3, lam=0.01)
    assert (reg[-1, 1] - reg[-1, 0]) < (over[-1, 1] - over[-1, 0]), "λ>0 phải thu hẹp khoảng cách"
    print(f"overfit: train {over[-1,0]:.3f}, va {over[-1,1]:.3f} | λ=0.01: train {reg[-1,0]:.3f}, va {reg[-1,1]:.3f}")
    print("OK")
