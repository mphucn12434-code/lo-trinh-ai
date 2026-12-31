from itertools import combinations_with_replacement
import numpy as np


def co_so_da_thuc(X, bac):
    cot = []
    for b in range(bac + 1):
        for chi_so in combinations_with_replacement(range(X.shape[1]), b):
            cot.append(np.prod(X[:, list(chi_so)], axis=1) if chi_so else np.ones(len(X)))
    return np.column_stack(cot)


def perceptron(Phi, y, T=100):
    w = np.zeros(Phi.shape[1])
    for luot in range(T):
        sai = False
        for xi, yi in zip(Phi, y):
            if yi * (w @ xi) <= 0:
                w = w + yi * xi; sai = True
        if not sai:
            return w, True
    return w, False


if __name__ == "__main__":
    X = np.array([[0, 0], [0, 1], [1, 0], [1, 1]], dtype=float); y = np.array([-1, 1, 1, -1])
    assert co_so_da_thuc(X, 2).shape == (4, 6)
    assert perceptron(co_so_da_thuc(X, 1), y)[1] is False
    w, hoi_tu = perceptron(co_so_da_thuc(X, 2), y)
    assert hoi_tu and np.all(np.where(co_so_da_thuc(X, 2) @ w > 0, 1, -1) == y)
    rng = np.random.default_rng(10)
    Xc = rng.random((200, 2)) * 2 - 1; yc = np.where((Xc ** 2).sum(axis=1) < 0.5, 1, -1)
    loi = {}
    for bac in (1, 2, 3):
        Phi = co_so_da_thuc(Xc, bac); w, _ = perceptron(Phi, yc, T=200)
        loi[bac] = float(np.mean(np.where(Phi @ w > 0, 1, -1) != yc))
    print("lỗi huấn luyện theo bậc:", loi)
    assert loi[2] < loi[1] - 0.1 and loi[3] < loi[1] - 0.1
    print("OK")
