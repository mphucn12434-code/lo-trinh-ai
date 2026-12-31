import numpy as np


def perceptron(X, y, T=100, them_offset=True):
    Xb = np.hstack([X, np.ones((len(X), 1))]) if them_offset else X
    w = np.zeros(Xb.shape[1]); cap_nhat = 0
    for luot in range(T):
        sai = False
        for xi, yi in zip(Xb, y):
            if yi * (w @ xi) <= 0:
                w = w + yi * xi; cap_nhat += 1; sai = True
        if not sai:
            break
    if them_offset:
        return w[:-1], w[-1], cap_nhat, luot + 1
    return w, 0.0, cap_nhat, luot + 1


if __name__ == "__main__":
    X = np.array([[1, 2], [-1, 1], [2, -1]], dtype=float); y = np.array([1, -1, 1])
    th, th0, cn, _ = perceptron(X, y, them_offset=False)
    assert np.allclose(th, [2, 1]) and cn == 2
    rng = np.random.default_rng(6)
    Xl = rng.random((100, 2)) * 2 - 1
    yl = np.where(Xl[:, 1] - 0.7 * Xl[:, 0] - 0.1 > 0, 1, -1)
    th, th0, cn, luot = perceptron(Xl, yl, T=500)
    assert np.all(np.where(Xl @ th + th0 > 0, 1, -1) == yl) and luot < 500
    print(f"cập nhật {cn} lần, {luot} lượt")
    print("OK")
