import pandas as pd

if __name__ == "__main__":
    do = pd.DataFrame({
        "tram": ["HN"] * 4 + ["DN"] * 4,
        "thang": [1, 4, 7, 10] * 2,
        "nhiet": [17.2, 24.6, 30.1, 25.3, 21.5, 26.8, 30.4, 26.1],
        "mua": [22, 90, 250, 120, 85, 30, 90, 610],
    })
    hang_ba = do.iloc[2]
    assert (hang_ba["tram"], hang_ba["thang"], hang_ba["nhiet"]) == ("HN", 7, 30.1)

    nong_kho = do[(do.nhiet > 30) & (do.mua < 100)]
    assert len(nong_kho) == 1 and nong_kho.iloc[0]["tram"] == "DN"

    he_thu = do.loc[do.thang.isin([7, 10]), ["tram", "mua"]]
    assert he_thu.shape == (4, 2) and he_thu["mua"].tolist() == [250, 120, 90, 610]

    do["nhiet_f"] = do.nhiet * 9 / 5 + 32
    assert round(do.loc[0, "nhiet_f"], 2) == 62.96
    print(do)
    print("OK")
