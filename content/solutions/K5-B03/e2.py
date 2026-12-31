import numpy as np


def loss_01(h, X, y):
    return float(np.mean(np.array([h(x) for x in X]) != y))


def loss_binh_phuong(h, X, y):
    return float(np.mean((np.array([h(x) for x in X]) - y) ** 2))


if __name__ == "__main__":
    X = np.array([[0, 0], [1, 0], [0, 1], [1, 1], [2, 0], [0, 2], [2, 2], [3, 1]], dtype=float)
    y = np.array([-1, 1, -1, 1, 1, -1, 1, 1])
    h1 = lambda x: 1 if x[0] - x[1] > 0 else -1          # sai ở (1,1), (2,2): 2/8
    h2 = lambda x: 1 if x[0] - 0.5 > 0 else -1           # đúng cả 8 điểm: 0/8
    assert loss_01(h1, X, y) == 2 / 8 and loss_01(h2, X, y) == 0
    Xr = np.array([[0.0], [1.0], [2.0], [3.0], [4.0], [5.0]])
    yr = np.array([1.0, 3.0, 5.0, 7.0, 9.0, 11.0])
    h3 = lambda x: 2 * x[0]                                 # lệch 1 ở mọi điểm: 1
    h4 = lambda x: 2 * x[0] + 1                             # khớp hoàn toàn: 0
    assert loss_binh_phuong(h3, Xr, yr) == 1.0 and loss_binh_phuong(h4, Xr, yr) == 0.0
    print("OK")
