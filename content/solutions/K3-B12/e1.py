import pandas as pd

if __name__ == "__main__":
    nop = pd.DataFrame({"doi": list("AABBBC"), "vong": [1, 2, 1, 2, 3, 1], "diem": [62, 75, 80, 71, 88, 55]})
    tong_hop = nop.groupby("doi")["diem"].agg(["mean", "count", "max"])
    xep = tong_hop.sort_values("mean", ascending=False)
    print(xep)
    assert tong_hop.loc["A"].tolist() == [68.5, 2, 75]
    assert round(tong_hop.loc["B", "mean"], 2) == 79.67 and tong_hop.loc["B", "max"] == 88
    assert xep.index.tolist() == ["B", "A", "C"]
    assert tong_hop["max"].idxmax() == "B"
    assert tong_hop["count"].sum() == len(nop)
    print("OK")
