import numpy as np
import pandas as pd


def scaling_tuyen_tinh(x, lo, hi): return (x - lo) / (hi - lo)
def z_score(x, mu, sigma): return (x - mu) / sigma
def log_scaling(x): return np.log1p(x)
def clipping(x, lo, hi): return np.clip(x, lo, hi)


if __name__ == "__main__":
    rng = np.random.default_rng(30)
    df = pd.DataFrame({"tuoi": rng.integers(17, 31, 1000), "luot_xem": rng.lognormal(5, 2, 1000).round(),
                       "diem": rng.uniform(0, 10, 1000).round(1), "nhiet_do": rng.normal(27, 4, 1000)})
    df.loc[rng.choice(1000, 10, replace=False), "diem"] = 100
    tr = df.iloc[:800]; mu, sd = tr["nhiet_do"].mean(), tr["nhiet_do"].std()
    ra = pd.DataFrame({"tuoi": scaling_tuyen_tinh(df["tuoi"], 17, 30), "luot_xem": log_scaling(df["luot_xem"]),
                       "diem": scaling_tuyen_tinh(clipping(df["diem"], 0, 10), 0, 10), "nhiet_do": z_score(df["nhiet_do"], mu, sd)})
    assert ra["luot_xem"].skew() < df["luot_xem"].skew() / 5
    assert clipping(df["diem"], 0, 10).max() == 10 and ra["diem"].max() == 1
    assert abs(ra["nhiet_do"].iloc[:800].mean()) < 1e-9
    print(f"skew lượt xem: trước {df['luot_xem'].skew():.1f}, sau log {ra['luot_xem'].skew():.2f}")
    print("OK")
