import numpy as np


def bao_cao_cong_bang(y, du, nhom):
    kq = {}
    for g in np.unique(nhom):
        m = nhom == g; yy, dd = y[m], du[m]
        kq[g] = {"ti_le_duong": float(dd.mean()), "recall": float(dd[yy == 1].mean()), "fpr": float(dd[yy == 0].mean())}
    tl = [v["ti_le_duong"] for v in kq.values()]; rc = [v["recall"] for v in kq.values()]
    return kq, max(tl) - min(tl), max(rc) - min(rc)


if __name__ == "__main__":
    rng = np.random.default_rng(40)
    n = 4000; nhom = np.array(["A"] * 2000 + ["B"] * 2000); y = (rng.random(n) < 0.4).astype(int)
    diem = np.clip(0.3 * y + 0.35 + 0.2 * rng.normal(size=n) - 0.15 * (nhom == "B"), 0, 1)
    bc, dp, eo = bao_cao_cong_bang(y, (diem >= 0.5).astype(int), nhom)
    print("ngưỡng chung:", {g: {k: round(v, 2) for k, v in d.items()} for g, d in bc.items()}, f"DP gap {dp:.2f}, EO gap {eo:.2f}")
    assert eo > 0.1
    du = np.zeros(n, dtype=int)
    for g in ("A", "B"):
        m = nhom == g; ng = np.quantile(diem[m & (y == 1)], 0.2); du[m] = diem[m] >= ng
    bc2, dp2, eo2 = bao_cao_cong_bang(y, du, nhom)
    print("ngưỡng riêng:", {g: {k: round(v, 2) for k, v in d.items()} for g, d in bc2.items()}, f"DP gap {dp2:.2f}, EO gap {eo2:.2f}")
    assert eo2 < 0.02
    print("OK")
