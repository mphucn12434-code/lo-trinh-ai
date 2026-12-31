import numpy as np
import pandas as pd


def lam_sach(df, trung_vi_theo_mon):
    bao_cao = {}
    n0 = len(df); df = df.drop_duplicates(); bao_cao["trung"] = n0 - len(df)
    ngoai = (df["diem"] < 0) | (df["diem"] > 10)
    bao_cao["ngoai_khoang"] = int(ngoai.sum()); df = df[~ngoai].copy()
    thieu = df["diem"].isna(); bao_cao["dien_thieu"] = int(thieu.sum())
    df.loc[thieu, "diem"] = df.loc[thieu, "mon"].map(trung_vi_theo_mon)
    return df.reset_index(drop=True), bao_cao


def binning_diem(diem):
    bins = pd.cut(diem, bins=[0, 2, 4, 6, 8, 10], include_lowest=True, labels=["0-2", "2-4", "4-6", "6-8", "8-10"])
    return pd.get_dummies(bins, dtype=int)


if __name__ == "__main__":
    rng = np.random.default_rng(31)
    df = pd.DataFrame({"ma_sv": np.arange(100), "mon": rng.choice(["GT1", "VL1"], 100), "diem": rng.uniform(0, 10, 100).round(1)})
    df.loc[[5, 6, 7, 8, 9], "diem"] = np.nan
    df.loc[[20, 21], "diem"] = 15
    df = pd.concat([df, df.iloc[[0, 1, 2]]], ignore_index=True)
    tv = df.iloc[:80].dropna().query("0 <= diem <= 10").groupby("mon")["diem"].median()
    sach, bc = lam_sach(df, tv)
    assert bc == {"trung": 3, "ngoai_khoang": 2, "dien_thieu": 5} and len(sach) == 98 and sach["diem"].isna().sum() == 0
    oh = binning_diem(sach["diem"])
    assert oh.shape == (98, 5) and (oh.sum(axis=1) == 1).all()
    print(bc); print("OK")
