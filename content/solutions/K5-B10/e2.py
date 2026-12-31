from itertools import combinations_with_replacement
import numpy as np


def sigmoid(z):
    return np.where(z >= 0, 1 / (1 + np.exp(-z)), np.exp(z) / (1 + np.exp(z)))


def co_so(X, bac):
    cot = [np.prod(X[:, list(cs)], axis=1) for b in range(1, bac + 1) for cs in combinations_with_replacement(range(X.shape[1]), b)]
    return np.column_stack(cot)


def nll(th, th0, X, y, lam):
    p = np.clip(sigmoid(X @ th + th0), 1e-12, 1 - 1e-12)
    return float(-np.mean(y * np.log(p) + (1 - y) * np.log(1 - p)) + lam * th @ th)


def huan_luyen(X, y, lam, eta=0.3, buoc=1500):
    th = np.zeros(X.shape[1]); th0 = 0.0
    for _ in range(buoc):
        d = sigmoid(X @ th + th0) - y
        th -= eta * (X.T @ d / len(X) + 2 * lam * th); th0 -= eta * d.mean()
    return th, th0


if __name__ == "__main__":
    rng = np.random.default_rng(14)
    X = rng.random((480, 2)) * 2 - 1
    y = ((X[:, 0] ** 2 + X[:, 1] ** 2 < 0.5) ^ (rng.random(480) < 0.15)).astype(float)
    Ptr, Pva = co_so(X[:80], 5), co_so(X[80:], 5)
    mu, sd = Ptr.mean(axis=0), Ptr.std(axis=0) + 1e-12
    Ptr, Pva = (Ptr - mu) / sd, (Pva - mu) / sd
    ytr, yva = y[:80], y[80:]
    lams = [0, 1e-4, 1e-3, 1e-2, 1e-1, 1]
    bang = []
    for lam in lams:
        th, th0 = huan_luyen(Ptr, ytr, lam)
        bang.append((lam, nll(th, th0, Ptr, ytr, 0), nll(th, th0, Pva, yva, 0), float(np.mean((sigmoid(Pva @ th + th0) > 0.5) == yva))))
        print("λ=%g: NLL tr %.3f, NLL va %.3f, acc va %.3f" % bang[-1])
    tr = [b[1] for b in bang]
    assert all(tr[i] <= tr[i + 1] + 1e-9 for i in range(len(tr) - 1))
    chon = min(bang, key=lambda b: b[2])[0]
    print("chọn λ =", chon)
    assert chon not in (0, 1)
    print("OK")
