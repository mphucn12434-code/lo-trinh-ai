import pandas as pd

BANG = """Year,Jan,Feb,Mar,Apr,May,Jun,Jul,Aug,Sep,Oct,Nov,Dec
2021,0.85,0.85,0.85,0.85,0.85,0.85,0.85,0.85,0.85,0.85,0.85,0.85
2022,0.90,0.88,1.05,0.83,0.84,0.92,0.94,0.95,0.89,0.96,0.72,0.80
2023,0.87,0.97,1.20,1.00,0.93,1.08,1.19,1.19,1.48,1.34,1.42,***
2024,1.22,1.44,1.39,1.31,1.16,1.24,1.20,1.30,***,***,***,***
"""

if __name__ == "__main__":
    with open("bang-thang.csv", "w", encoding="utf-8") as f:
        f.write(BANG)
    rong = pd.read_csv("bang-thang.csv", na_values="***")
    assert all(pd.api.types.is_float_dtype(rong[c]) for c in rong.columns[1:])

    dai = rong.melt(id_vars="Year", var_name="thang", value_name="lech").rename(columns={"Year": "nam"})
    assert dai.shape == (48, 3)
    assert dai["lech"].isna().sum() == 5

    nam = dai.groupby("nam")["lech"].agg(["count", "mean"])
    du = nam[nam["count"] >= 10]
    print(nam.round(3))
    assert du.index.tolist() == [2021, 2022, 2023]
    assert nam.loc[2024, "count"] == 8
    assert abs(du.loc[2021, "mean"] - 0.85) < 1e-9
    tb_2023 = (0.87 + 0.97 + 1.20 + 1.00 + 0.93 + 1.08 + 1.19 + 1.19 + 1.48 + 1.34 + 1.42) / 11
    assert abs(du.loc[2023, "mean"] - tb_2023) < 1e-9
    print("OK")
