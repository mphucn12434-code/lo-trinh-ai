import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns

if __name__ == "__main__":
    mua = pd.DataFrame({
        "tram": ["HN"] * 4 + ["DN"] * 4 + ["HCM"] * 4,
        "quy": [1, 2, 3, 4] * 3,
        "mm": [90, 480, 870, 160, 230, 200, 560, 1250, 40, 520, 870, 480],
    })
    tong = mua.groupby("tram", as_index=False)["mm"].sum()
    bang = mua.pivot(index="tram", columns="quy", values="mm")
    assert bang.shape == (3, 4)

    fig, (trai, phai) = plt.subplots(1, 2, figsize=(11, 4))
    sns.barplot(data=tong, x="tram", y="mm", ax=trai)
    trai.set_title("Tổng lượng mưa năm")
    trai.set_xlabel("Trạm")
    trai.set_ylabel("Lượng mưa (mm)")
    sns.heatmap(bang, annot=True, fmt="d", ax=phai)
    phai.set_title("Lượng mưa theo quý (mm)")
    fig.tight_layout()
    fig.savefig("mua.png", dpi=120)

    cao = sorted(round(p.get_height()) for p in trai.patches if p.get_height() > 0)
    assert cao == sorted(tong["mm"].tolist()) == [1600, 1910, 2240]
    assert len(phai.texts) == 12                      # 12 ô đều có số
    assert os.path.getsize("mua.png") > 0
    print(tong)
    print("OK")
