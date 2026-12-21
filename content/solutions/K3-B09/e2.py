import random

import numpy as np


def khop_duong_thang(x, y):
    """Bình phương tối thiểu cho y = a*x + b. Trả về (a, b)."""
    n = len(x)
    x_tb = sum(x) / n
    y_tb = sum(y) / n
    tu = sum((xi - x_tb) * (yi - y_tb) for xi, yi in zip(x, y))
    mau = sum((xi - x_tb) ** 2 for xi in x)
    a = tu / mau
    return a, y_tb - a * x_tb


def tong_binh_phuong_du(x, y, a, b):
    return sum((yi - (a * xi + b)) ** 2 for xi, yi in zip(x, y))


if __name__ == "__main__":
    rng = random.Random(9)
    for _ in range(50):
        n = rng.randint(3, 30)
        x = [rng.uniform(-10, 10) for _ in range(n)]
        y = [2.5 * xi - 1 + rng.gauss(0, 2) for xi in x]
        a, b = khop_duong_thang(x, y)
        a_np, b_np = np.polyfit(x, y, 1)
        assert abs(a - a_np) < 1e-9 and abs(b - b_np) < 1e-9
        goc = tong_binh_phuong_du(x, y, a, b)
        for da in (-0.01, 0.01):
            for db in (-0.01, 0.01):
                assert tong_binh_phuong_du(x, y, a + da, b + db) > goc
    print(f"ví dụ cuối: a = {a:.3f}, b = {b:.3f}")
    print("OK")
