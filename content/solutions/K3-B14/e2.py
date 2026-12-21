import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns

if __name__ == "__main__":
    rng = np.random.default_rng(95)
    a = rng.normal(120, 15, 500)
    b = np.where(rng.random(500) < 0.9, rng.normal(90, 10, 500), rng.normal(300, 30, 500))
    df = pd.DataFrame({"ban": ["A"] * 500 + ["B"] * 500, "ms": np.concatenate([a, b])})

    tom_tat = df.groupby("ban")["ms"].agg(trung_binh="mean", trung_vi="median", p95=lambda s: s.quantile(0.95))
    print(tom_tat.round(1))
    assert tom_tat.loc["B", "trung_vi"] < tom_tat.loc["A", "trung_vi"] - 20
    assert tom_tat.loc["B", "trung_binh"] < tom_tat.loc["A", "trung_binh"]
    assert tom_tat.loc["B", "p95"] > tom_tat.loc["A", "p95"] + 100

    fig, (trai, phai) = plt.subplots(1, 2, figsize=(11, 4))
    sns.histplot(data=df, x="ms", hue="ban", bins=40, ax=trai)
    trai.set_title("Histogram thời gian phản hồi")
    trai.set_xlabel("Thời gian phản hồi (ms)")
    trai.set_ylabel("Số yêu cầu")
    sns.kdeplot(data=df, x="ms", hue="ban", ax=phai)
    phai.set_title("Mật độ ước lượng (KDE)")
    phai.set_xlabel("Thời gian phản hồi (ms)")
    fig.tight_layout()
    fig.savefig("phan-hoi.png", dpi=120)
    assert len(trai.patches) > 0 and len(phai.lines) == 2
    assert os.path.getsize("phan-hoi.png") > 0
    print("OK")
