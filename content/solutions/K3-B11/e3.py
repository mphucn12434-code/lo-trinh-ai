import pandas as pd

if __name__ == "__main__":
    do = pd.DataFrame({
        "tram": ["HN"] * 4 + ["DN"] * 4,
        "thang": [1, 4, 7, 10] * 2,
        "nhiet": [17.2, 24.6, 30.1, 25.3, 21.5, 26.8, 30.4, 26.1],
        "mua": [22, 90, 250, 120, 85, 30, 90, 610],
    })
    tom_tat = do.nhiet.describe()
    assert round(tom_tat["mean"], 2) == 25.25 and round(tom_tat["std"], 2) == 4.35
    assert do.tram.value_counts().to_dict() == {"HN": 4, "DN": 4}

    tb = do.nhiet.mean()
    do["nhiet_lech"] = do.nhiet.map(lambda v: v - tb)
    assert abs(do.nhiet_lech.sum()) < 1e-9

    def phan_loai(hang):
        if hang["nhiet"] >= 28:
            return "nóng ẩm" if hang["mua"] >= 200 else "nóng khô"
        return "khác"

    do["nhan"] = do.apply(phan_loai, axis="columns")
    assert do["nhan"].tolist() == ["khác", "khác", "nóng ẩm", "khác", "khác", "khác", "nóng khô", "khác"]

    i = do.mua.idxmax()
    assert i == 7 and (do.loc[i, "tram"], do.loc[i, "thang"]) == ("DN", 10)
    print(do)
    print("OK")
