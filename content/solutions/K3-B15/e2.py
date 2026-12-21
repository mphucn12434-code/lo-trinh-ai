import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

if __name__ == "__main__":
    rng = np.random.default_rng(1961)
    nam = np.arange(1961, 2021)
    lech = 0.018 * (nam - 1961) - 0.3 + rng.normal(0, 0.1, nam.size)
    chuoi = pd.Series(lech, index=nam)

    truot = chuoi.rolling(10).mean()
    assert truot.notna().sum() == 51

    goc, chan = np.polyfit(nam, lech, 1)
    moi_thap_ky = goc * 10
    assert 0.15 < moi_thap_ky < 0.21

    boot = []
    for _ in range(1000):
        i = rng.integers(0, nam.size, nam.size)
        boot.append(np.polyfit(nam[i], lech[i], 1)[0] * 10)
    duoi, tren = np.percentile(boot, [2.5, 97.5])
    print(f"xu hướng {moi_thap_ky:.3f} độ/thập kỷ, khoảng 95% bootstrap [{duoi:.3f}; {tren:.3f}]")
    assert duoi < 0.18 < tren
    assert tren - duoi < 0.10

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.plot(nam, lech, "o", markersize=3, label="Độ lệch từng năm")
    ax.plot(nam, truot, label="Trung bình trượt 10 năm")
    ax.plot(nam, goc * nam + chan, "--", label=f"Xu hướng {moi_thap_ky:.2f} °C mỗi thập kỷ")
    ax.set_xlabel("Năm")
    ax.set_ylabel("Độ lệch nhiệt độ (°C)")
    ax.set_title("Chuỗi giả lập 1961–2020")
    ax.legend()
    fig.savefig("xu-huong.png", dpi=120)
    assert len(ax.lines) == 3 and os.path.getsize("xu-huong.png") > 0
    print("OK")
