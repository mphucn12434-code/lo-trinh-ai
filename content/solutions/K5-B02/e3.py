import numpy as np
from scipy.integrate import quad


def ky_vong_phuong_sai(f, a, b):
    tong, _ = quad(f, a, b)
    ex, _ = quad(lambda x: x * f(x), a, b)
    ex2, _ = quad(lambda x: x * x * f(x), a, b)
    return tong, ex, ex2 - ex ** 2


if __name__ == "__main__":
    tong, e, v = ky_vong_phuong_sai(lambda x: 2 * x, 0, 1)
    assert abs(tong - 1) < 1e-9 and abs(e - 2 / 3) < 1e-9 and abs(v - 1 / 18) < 1e-9
    rng = np.random.default_rng(2)
    x = np.sqrt(rng.random(200_000))
    assert abs(x.mean() - e) < 0.01 and abs(x.var() - v) < 0.01
    print(f"E={e:.4f}, Var={v:.4f}, mô phỏng {x.mean():.4f}, {x.var():.4f}")
    print("OK")
