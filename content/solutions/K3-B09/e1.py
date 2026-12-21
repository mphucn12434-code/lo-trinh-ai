import numpy as np


def r_binh_phuong(y, y_du_doan):
    y = np.asarray(y, dtype=float)
    du = y - np.asarray(y_du_doan, dtype=float)
    return 1 - np.sum(du ** 2) / np.sum((y - y.mean()) ** 2)


if __name__ == "__main__":
    m = np.array([0.1, 0.2, 0.3, 0.4, 0.5])
    x = np.array([0.031, 0.058, 0.092, 0.119, 0.151])
    F = m * 9.81
    a, b = np.polyfit(F, x, 1)
    k = 1 / a
    r2 = r_binh_phuong(x, np.polyval([a, b], F))
    print(f"a = {a:.4f} m/N, b = {b:.4f} m, k = {k:.1f} N/m, R² = {r2:.4f}")
    assert abs(a - 0.0307) < 0.0002 and abs(b) < 0.001
    assert 32 < k < 33
    assert 0.998 < r2 < 1
    print("OK")
