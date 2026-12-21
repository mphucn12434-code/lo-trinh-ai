import math
import random

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

HUONG = [(1, 0), (-1, 0), (0, 1), (0, -1)]


def rms(so_buoc, so_lan, rng):
    tong = 0
    for _ in range(so_lan):
        x = y = 0
        for dx, dy in rng.choices(HUONG, k=so_buoc):
            x += dx
            y += dy
        tong += x * x + y * y
    return math.sqrt(tong / so_lan)


if __name__ == "__main__":
    rng = random.Random(11)
    buoc = [10, 30, 100, 300, 1000]
    gia_tri = [rms(n, 400, rng) for n in buoc]
    for n, r in zip(buoc, gia_tri):
        print(f"n = {n:>4}: RMS {r:6.2f}, căn n {math.sqrt(n):6.2f}")
        assert abs(r - math.sqrt(n)) / math.sqrt(n) < 0.10
    he_so_goc, he_so_chan = np.polyfit(np.log(buoc), np.log(gia_tri), 1)
    print(f"hệ số góc log-log: {he_so_goc:.3f}")
    assert 0.45 < he_so_goc < 0.55

    fig, ax = plt.subplots()
    ax.plot(buoc, gia_tri, "o-", label="Mô phỏng (400 lần mỗi mức)")
    ax.plot(buoc, [math.sqrt(n) for n in buoc], "--", label="Căn của số bước")
    ax.set_xlabel("Số bước")
    ax.set_ylabel("RMS khoảng cách tới gốc")
    ax.set_title("Random walk: khoảng cách tăng theo căn số bước")
    ax.legend()
    fig.savefig("random-walk.png", dpi=120)
    assert ax.get_xlabel() and ax.get_ylabel() and ax.get_title() and ax.get_legend() is not None
    print("OK")
