import numpy as np


def gd(f, grad, x0, eta, eps=1e-10, max_iter=10000):
    x = np.array(x0, dtype=float); fx = f(x); duong = [x.copy()]
    for t in range(1, max_iter + 1):
        x = x - eta * grad(x); duong.append(x.copy())
        fx_moi = f(x)
        if abs(fx_moi - fx) < eps:
            return x, t, duong
        fx = fx_moi
    return x, max_iter, duong


if __name__ == "__main__":
    f1 = lambda x: (x[0] - 3) ** 2 + 1; g1 = lambda x: np.array([2 * (x[0] - 3)])
    x, t, _ = gd(f1, g1, [0.0], 0.1)
    assert abs(x[0] - 3) < 1e-4
    x_pk, _, _ = gd(f1, g1, [0.0], 1.1, max_iter=20)
    assert f1(x_pk) > f1(np.array([0.0]))
    f2 = lambda v: v[0] ** 2 + 10 * v[1] ** 2; g2 = lambda v: np.array([2 * v[0], 20 * v[1]])
    x, t, duong = gd(f2, g2, [5.0, 5.0], 0.05, eps=1e-14)
    assert np.allclose(x, 0, atol=1e-3)
    duong = np.array(duong)
    buoc_x = int(np.argmax(np.abs(duong[:, 0]) < 1e-3)); buoc_y = int(np.argmax(np.abs(duong[:, 1]) < 1e-3))
    print(f"trục x cần {buoc_x} bước, trục y cần {buoc_y} bước")
    assert buoc_x > buoc_y
    print("OK")
