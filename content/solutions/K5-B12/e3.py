import numpy as np


def co_so(t, bac):
    return np.column_stack([t ** k for k in range(bac + 1)])


def ridge(P, y, lam):
    I = np.eye(P.shape[1]); I[0, 0] = 0
    return np.linalg.solve(P.T @ P / len(P) + lam * I, P.T @ y / len(P))


def mse(th, P, y):
    return float(np.mean((P @ th - y) ** 2))


def cv_chon_lambda(P, y, lams, k, rng):
    folds = np.array_split(rng.permutation(len(P)), k)
    diem = {}
    for lam in lams:
        tong = 0
        for i in range(k):
            va = folds[i]; tr = np.concatenate([folds[j] for j in range(k) if j != i])
            tong += mse(ridge(P[tr], y[tr], lam), P[va], y[va])
        diem[lam] = tong / k
    return min(diem, key=diem.get), diem


if __name__ == "__main__":
    rng = np.random.default_rng(19)
    nam = np.arange(1920, 2020); t = (nam - 1920) / 100
    y = -0.2 + 0.3 * t + 1.1 * t ** 2 + 0.12 * rng.normal(size=len(t))
    idx = rng.permutation(len(t)); tr, te = idx[:80], idx[80:]
    Ptr, Pte = co_so(t[tr], 3), co_so(t[te], 3)
    lams = [0, 1e-3, 1e-2, 1e-1, 1]
    lam, diem = cv_chon_lambda(Ptr, y[tr], lams, 5, rng)
    th = ridge(Ptr, y[tr], lam)
    m = mse(th, Pte, y[te]); r2 = 1 - m * len(te) / np.sum((y[te] - y[te].mean()) ** 2)
    print(f"λ chọn = {lam}, MSE test {m:.4f}, R² test {r2:.3f}")
    xau = max(lams, key=lambda l: mse(ridge(Ptr, y[tr], l), Pte, y[te]))
    assert r2 > 0.8 and m <= mse(ridge(Ptr, y[tr], xau), Pte, y[te])
    print("OK")
