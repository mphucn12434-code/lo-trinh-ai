import numpy as np


def co_so(x, bac):
    return np.column_stack([x ** k for k in range(bac + 1)])


def sinh(rng, n):
    x = rng.random(n)
    return x, np.sin(2 * np.pi * x) + 0.1 * rng.normal(size=n)


def khop(x, y, bac):
    P = co_so(x, bac)
    return np.linalg.lstsq(P, y, rcond=None)[0]


def mse(th, x, y, bac):
    return float(np.mean((co_so(x, bac) @ th - y) ** 2))


if __name__ == "__main__":
    rng = np.random.default_rng(17)
    xb, yb = sinh(rng, 100_000); xt, yt = sinh(rng, 100_000)
    kq = {}
    for bac in (1, 5):
        cau_truc = mse(khop(xb, yb, bac), xt, yt, bac)
        uoc_luong = np.mean([mse(khop(*sinh(rng, 20), bac), xt, yt, bac) for _ in range(200)]) - cau_truc
        kq[bac] = (cau_truc, uoc_luong)
        print(f"bậc {bac}: lỗi cấu trúc {cau_truc:.4f}, lỗi ước lượng {uoc_luong:.4f}")
    assert kq[1][0] > kq[5][0] and kq[5][1] > kq[1][1] and kq[5][0] >= 0.01 - 1e-3
    print("OK")
