import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.collections
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

if __name__ == "__main__":
    rng = np.random.default_rng(14)
    gio = rng.uniform(2, 20, 60)
    df = pd.DataFrame({
        "gio_hoc": gio,
        "diem": np.clip(4 + 0.25 * gio + rng.normal(0, 0.8, 60), 0, 10),
        "nhom": rng.choice(["học nhóm", "học một mình"], 60),
    })
    r = df.gio_hoc.corr(df.diem)
    print(f"hệ số tương quan: {r:.2f}")
    assert 0.7 < r < 0.95
    assert abs(r - np.corrcoef(df.gio_hoc, df.diem)[0, 1]) < 1e-12      # kiểm chéo bằng numpy

    fig, ax = plt.subplots(figsize=(7, 4.5))
    sns.scatterplot(data=df, x="gio_hoc", y="diem", hue="nhom", ax=ax)
    sns.regplot(data=df, x="gio_hoc", y="diem", scatter=False, ax=ax)
    ax.set_xlabel("Giờ tự học mỗi tuần")
    ax.set_ylabel("Điểm thi")
    ax.set_title("Điểm thi theo giờ tự học")
    fig.savefig("gio-hoc-diem.png", dpi=120)

    so_diem = sum(len(c.get_offsets()) for c in ax.collections if isinstance(c, matplotlib.collections.PathCollection))
    assert so_diem == 60
    assert len(ax.lines) >= 1 and ax.get_legend() is not None
    assert os.path.getsize("gio-hoc-diem.png") > 0
    print("OK")
