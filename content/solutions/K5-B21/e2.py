from collections import Counter
import numpy as np
import pandas as pd


class TuVung:
    def fit(self, gia_tri, toi_thieu=2):
        dem = Counter(gia_tri)
        self.tu = ["<OOV>"] + sorted(v for v, c in dem.items() if c >= toi_thieu)
        self.chi_so = {v: i for i, v in enumerate(self.tu)}
        return self

    def transform(self, gia_tri):
        return np.array([self.chi_so.get(v, 0) for v in gia_tri])

    def one_hot(self, gia_tri):
        M = np.zeros((len(gia_tri), len(self.tu)), dtype=int); M[np.arange(len(gia_tri)), self.transform(gia_tri)] = 1; return M

    def multi_hot(self, danh_sach):
        M = np.zeros((len(danh_sach), len(self.tu)), dtype=int)
        for r, ds in enumerate(danh_sach):
            for v in ds:
                M[r, self.chi_so.get(v, 0)] = 1
        return M


if __name__ == "__main__":
    quan = ["Hai Bà Trưng"] * 5 + ["Đống Đa"] * 4 + ["Cầu Giấy"] * 3 + ["Sóc Sơn"]
    tv = TuVung().fit(quan, toi_thieu=2)
    assert tv.tu == ["<OOV>", "Cầu Giấy", "Hai Bà Trưng", "Đống Đa"]
    assert tv.transform(["Sóc Sơn", "Hoàn Kiếm", "Đống Đa"]).tolist() == [0, 0, 3]
    trong = [q for q in quan if q != "Sóc Sơn"]
    gd = pd.get_dummies(pd.Series(trong), dtype=int)[["Cầu Giấy", "Hai Bà Trưng", "Đống Đa"]].to_numpy()
    assert np.array_equal(tv.one_hot(trong)[:, 1:], gd)
    the = TuVung().fit(["ai", "ai", "web", "web", "mobile", "mobile", "khac"], toi_thieu=2)
    mh = the.multi_hot([["ai", "web"], ["mobile"], ["khac", "ai"]])
    assert mh.tolist() == [[0, 1, 0, 1], [0, 0, 1, 0], [1, 1, 0, 0]]
    print("OK")
