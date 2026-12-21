import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np


def r_binh_phuong(y, y_du_doan):
    du = y - y_du_doan
    return 1 - np.sum(du ** 2) / np.sum((y - y.mean()) ** 2)


if __name__ == "__main__":
    rng = np.random.default_rng(10)
    t = np.arange(0, 2.0, 0.2)
    h = 1.5 + 9 * t - 4.9 * t ** 2 + rng.normal(0, 0.05, t.size)

    bac1 = np.polyfit(t, h, 1)
    bac2 = np.polyfit(t, h, 2)
    du1 = h - np.polyval(bac1, t)
    du2 = h - np.polyval(bac2, t)
    r2_1, r2_2 = r_binh_phuong(h, np.polyval(bac1, t)), r_binh_phuong(h, np.polyval(bac2, t))
    g = -2 * bac2[0]
    print(f"R² bậc 1 = {r2_1:.3f}, R² bậc 2 = {r2_2:.4f}, g ước lượng = {g:.2f} m/s²")
    assert r2_2 > 0.99 and r2_1 < r2_2 - 0.1
    assert 9.3 < g < 10.3
    assert du1[0] < 0 and du1[-1] < 0 and du1[len(t) // 2] > 0       # phần dư bậc 1 có dạng vòm
    assert np.abs(du2).max() < 0.2

    fig, (tren, duoi) = plt.subplots(2, 1, sharex=True, figsize=(6, 6))
    tm = np.linspace(0, 1.8, 100)
    tren.plot(t, h, "o", label="Đo")
    tren.plot(tm, np.polyval(bac1, tm), "--", label="Bậc 1")
    tren.plot(tm, np.polyval(bac2, tm), "-", label="Bậc 2")
    tren.set_ylabel("Độ cao (m)")
    tren.set_title("Ném thẳng đứng: dữ liệu và hai mô hình")
    tren.legend()
    duoi.axhline(0, linewidth=0.8)
    duoi.plot(t, du1, "s--", label="Phần dư bậc 1")
    duoi.plot(t, du2, "o-", label="Phần dư bậc 2")
    duoi.set_xlabel("Thời gian (s)")
    duoi.set_ylabel("Phần dư (m)")
    duoi.legend()
    fig.savefig("nem-thang-dung.png", dpi=120)
    print("OK")
