import numpy as np
import pandas as pd


def chia_theo_thoi_gian(df, cot, ti_le=(0.7, 0.15, 0.15)):
    df = df.sort_values(cot).reset_index(drop=True); n = len(df)
    a, b = int(n * ti_le[0]), int(n * (ti_le[0] + ti_le[1]))
    return df.iloc[:a], df.iloc[a:b], df.iloc[b:]


def downsample_upweight(X, y, ti_le_giu_am, rng):
    am = np.where(y == 0)[0]; duong = np.where(y == 1)[0]
    giu = rng.choice(am, int(len(am) * ti_le_giu_am), replace=False)
    idx = np.concatenate([duong, giu]); w = np.where(y[idx] == 0, len(am) / len(giu), 1.0)
    return X[idx], y[idx], w


if __name__ == "__main__":
    rng = np.random.default_rng(33)
    df = pd.DataFrame({"ngay": pd.date_range("2025-01-01", periods=730, freq="D")[rng.permutation(730)], "x": rng.normal(size=730)})
    tr, va, te = chia_theo_thoi_gian(df, "ngay")
    assert tr["ngay"].max() < va["ngay"].min() < va["ngay"].max() < te["ngay"].min() and len(tr) == 510
    X = rng.normal(size=(10000, 3)); y = (rng.random(10000) < 0.005).astype(int)
    X2, y2, w = downsample_upweight(X, y, 0.1, rng)
    assert abs(w[y2 == 0].sum() - (y == 0).sum()) < 1e-6 and y2.mean() > y.mean() * 5
    print(f"tỉ lệ dương: trước {y.mean():.4f}, sau {y2.mean():.4f}; tổng trọng số âm {w[y2 == 0].sum():.0f}")
    print("OK")
