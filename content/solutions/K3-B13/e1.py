import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

if __name__ == "__main__":
    nhiet = pd.DataFrame({
        "HN": [17, 18, 21, 25, 28, 30, 30, 29, 28, 25, 22, 18],
        "DN": [22, 23, 25, 27, 29, 30, 30, 30, 28, 26, 25, 22],
    }, index=pd.Index(range(1, 13), name="thang"))

    fig, ax = plt.subplots(figsize=(8, 4))
    sns.lineplot(data=nhiet, ax=ax)
    ax.set_title("Nhiệt độ trung bình tháng ở hai trạm")
    ax.set_xlabel("Tháng")
    ax.set_ylabel("Nhiệt độ (°C)")
    fig.savefig("nhiet.png", dpi=120)

    duong = [line for line in ax.lines if len(line.get_xdata()) == 12]
    assert len(duong) == 2
    assert list(duong[0].get_xdata()) == list(range(1, 13))
    assert ax.get_title() and ax.get_xlabel() == "Tháng" and ax.get_ylabel()
    assert os.path.getsize("nhiet.png") > 0
    print("OK")
