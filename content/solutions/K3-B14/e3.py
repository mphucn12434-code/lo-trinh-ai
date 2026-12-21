import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.colors as mcolors
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns


def ve_bao_cao(df, duong_dan):
    sns.set_theme(style="whitegrid", palette="colorblind")
    thu_tu = sorted(df["tram"].unique())
    fig, axes = plt.subplots(1, 3, figsize=(15, 4))
    sns.lineplot(data=df, x="ngay", y="nhiet", hue="tram", hue_order=thu_tu, ax=axes[0])
    axes[0].set(title="Nhiệt độ thay đổi thế nào trong tháng?", xlabel="Ngày", ylabel="Nhiệt độ (°C)")
    sns.scatterplot(data=df, x="nhiet", y="do_am", hue="tram", hue_order=thu_tu, ax=axes[1])
    axes[1].set(title="Nóng hơn thì ẩm hơn hay khô hơn?", xlabel="Nhiệt độ (°C)", ylabel="Độ ẩm (%)")
    sns.histplot(data=df, x="nhiet", hue="tram", hue_order=thu_tu, bins=15, ax=axes[2])
    axes[2].set(title="Trạm nào dao động nhiệt nhiều hơn?", xlabel="Nhiệt độ (°C)", ylabel="Số ngày")
    fig.tight_layout()
    fig.savefig(duong_dan, dpi=120)
    return fig


if __name__ == "__main__":
    rng = np.random.default_rng(30)
    ngay = np.arange(1, 31)
    hang = []
    for tram, nen, bien_do in (("Đà Lạt", 18, 1.5), ("Hà Nội", 29, 3.5)):
        nhiet = nen + bien_do * rng.normal(0, 1, 30)
        do_am = 95 - 1.2 * nhiet + rng.normal(0, 3, 30)
        hang.append(pd.DataFrame({"ngay": ngay, "nhiet": nhiet, "do_am": do_am, "tram": tram}))
    df = pd.concat(hang, ignore_index=True)

    fig = ve_bao_cao(df, "bao-cao.png")
    axes = fig.axes
    assert len(axes) == 3
    for ax in axes:
        assert ax.get_title().endswith("?") and ax.get_xlabel() and ax.get_ylabel()
    duong = [line for line in axes[0].lines if len(line.get_xdata()) == 30]
    assert len(duong) == 2
    mau_duong = mcolors.to_rgb(duong[0].get_color())
    mau_bang = sns.color_palette("colorblind")[0]
    assert all(abs(a - b) < 1e-6 for a, b in zip(mau_duong, mau_bang))      # trạm thứ nhất dùng màu đầu của bảng colorblind
    mau_diem = axes[1].collections[0].get_facecolors()
    assert any(all(abs(a - b) < 1e-6 for a, b in zip(m[:3], mau_bang)) for m in mau_diem)
    assert os.path.getsize("bao-cao.png") > 0
    print("OK")
