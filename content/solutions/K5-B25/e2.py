import numpy as np
import pandas as pd
from scipy.stats import ks_2samp


def kiem_lech_phan_phoi(tham_chieu, hien_tai, nguong=0.01):
    kq = ks_2samp(tham_chieu, hien_tai)
    return {"thong_ke": float(kq.statistic), "p": float(kq.pvalue), "canh_bao": bool(kq.pvalue < nguong)}


def kiem_schema(df, schema):
    loi = [f"thiếu cột {c}" for c in schema if c not in df.columns]
    loi += [f"cột {c} kiểu {df[c].dtype}, cần {t}" for c, t in schema.items() if c in df.columns and str(df[c].dtype) != t]
    return loi


if __name__ == "__main__":
    rng = np.random.default_rng(38)
    tham_chieu = rng.normal(size=5000)
    cb = [kiem_lech_phan_phoi(tham_chieu, rng.normal(size=1000))["canh_bao"] for _ in range(4)]
    cb.append(kiem_lech_phan_phoi(tham_chieu, rng.normal(0.5, 1, 1000))["canh_bao"])
    print("cảnh báo theo tuần:", cb)
    assert cb == [False, False, False, False, True]
    schema = {"tuoi": "int64", "diem": "float64"}
    assert kiem_schema(pd.DataFrame({"tuoi": [20], "diem": [7.5]}), schema) == []
    loi = kiem_schema(pd.DataFrame({"tuoi": ["20"]}), schema)
    assert loi[0] == "thiếu cột diem" and loi[1].startswith("cột tuoi kiểu") and loi[1].endswith("cần int64"), loi
    print("OK")
