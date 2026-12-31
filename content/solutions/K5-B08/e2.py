from itertools import combinations_with_replacement
import numpy as np


def co_so_da_thuc(X, bac):
    cot = []
    for b in range(bac + 1):
        for cs in combinations_with_replacement(range(X.shape[1]), b):
            cot.append(np.prod(X[:, list(cs)], axis=1) if cs else np.ones(len(X)))
    return np.column_stack(cot)


def perceptron(Phi, y, T=50):
    w = np.zeros(Phi.shape[1])
    for _ in range(T):
        for xi, yi in zip(Phi, y):
            if yi * (w @ xi) <= 0:
                w = w + yi * xi
    return w


def loi(w, Phi, y):
    return float(np.mean(np.where(Phi @ w > 0, 1, -1) != y))


if __name__ == "__main__":
    rng = np.random.default_rng(11)
    X = rng.random((300, 2)) * 2 - 1
    y = np.where(X[:, 0] ** 2 - X[:, 1] > 0, 1, -1)
    lat = rng.random(300) < 0.15; y[lat] = -y[lat]
    Xtr, ytr, Xva, yva = X[:200], y[:200], X[200:], y[200:]
    bang = {}
    for bac in (1, 2, 6):
        w = perceptron(co_so_da_thuc(Xtr, bac), ytr)
        bang[bac] = (loi(w, co_so_da_thuc(Xtr, bac), ytr), loi(w, co_so_da_thuc(Xva, bac), yva))
        print(f"bậc {bac}: huấn luyện {bang[bac][0]:.3f}, validation {bang[bac][1]:.3f}")
    chon = min(bang, key=lambda b: bang[b][1])
    print("chọn bậc", chon)
    assert bang[1][1] > bang[2][1] and bang[1][1] > bang[6][1]
    print("OK")
