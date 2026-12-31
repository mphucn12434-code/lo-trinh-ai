import numpy as np
from scipy import stats, integrate
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

SIGMA, NGUONG = 1.5, 38.0


def p_vuot(mu):
    return stats.norm.sf(NGUONG, mu, SIGMA)


def ky_vong_thiet_hai(mu):
    f = lambda t: (t - NGUONG) ** 2 * stats.norm.pdf(t, mu, SIGMA)
    return integrate.quad(f, NGUONG, mu + 8 * SIGMA)[0]


if __name__ == "__main__":
    mus = np.arange(33, 36.01, 0.5); p = np.array([p_vuot(m) for m in mus]); d = np.array([ky_vong_thiet_hai(m) for m in mus])
    fig, ax = plt.subplots(1, 2, figsize=(9, 3.5)); ax[0].plot(mus, p * 100, marker="o"); ax[0].set_xlabel("μ (°C)"); ax[0].set_ylabel("P(T > 38 °C) %"); ax[1].plot(mus, d, marker="o"); ax[1].set_xlabel("μ (°C)"); ax[1].set_ylabel("Kỳ vọng thiệt hại (đơn vị)")
    fig.suptitle("Đuôi phân bố: xác suất và thiệt hại tăng phi tuyến khi trung bình dịch"); fig.tight_layout(); fig.savefig("duoi_phan_bo.png", dpi=100)
    for m, pp, dd in zip(mus, p, d):
        print(f"μ={m:.1f}: P={pp:.3f}, thiệt hại={dd:.3f}")
    assert p_vuot(35) / p_vuot(34) > 2 and ky_vong_thiet_hai(35) / ky_vong_thiet_hai(34) > 2
    print("OK")
