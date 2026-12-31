import numpy as np
from scipy.optimize import brentq
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

S, ALPHA, SIGMA = 1361.0, 0.3, 5.67e-8
T_e = (S * (1 - ALPHA) / (4 * SIGMA)) ** 0.25


def T_s(eps):
    return (T_e ** 4 / (1 - eps / 2)) ** 0.25


if __name__ == "__main__":
    eps = np.linspace(0, 1, 101); Ts = T_s(eps)
    fig, ax = plt.subplots(); ax.plot(eps, Ts); ax.set_xlabel("ε (độ hấp thụ hồng ngoại của khí quyển)"); ax.set_ylabel("T bề mặt (K)"); ax.set_title("Mô hình một lớp: nhiệt độ bề mặt tăng theo hấp thụ"); fig.savefig("mot_lop.png", dpi=100)
    eps_288 = brentq(lambda e: T_s(e) - 288, 0, 1); dT = (T_s(eps_288 + 0.005) - T_s(eps_288 - 0.005)) / 0.01
    print(f"T_e = {T_e:.1f} K; ε cho 288 K = {eps_288:.3f}; dT/dε ≈ {dT:.1f} K trên một đơn vị ε, tức +0,01 ε ≈ {dT * 0.01:.2f} K")
    assert abs(T_e - 255) < 1 and 0.7 < eps_288 < 0.85 and dT > 0
    print("OK")
