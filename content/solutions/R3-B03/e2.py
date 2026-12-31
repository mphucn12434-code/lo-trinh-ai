import numpy as np
from sklearn.linear_model import LogisticRegression

rng = np.random.default_rng(7); n = 5000
nhom = rng.choice(["A", "B"], n, p=[0.6, 0.4])
thu_nhap = np.where(nhom == "A", rng.normal(15, 4, n), rng.normal(11, 4, n)).clip(3, 40)      # triệu/tháng
no_hien_co = rng.exponential(5, n)
p_vo_no = 1 / (1 + np.exp(-( -1.5 - 0.15 * thu_nhap + 0.12 * no_hien_co + 1.0)))             # cùng công thức cho hai nhóm
vo_no = (rng.random(n) < p_vo_no).astype(int)
X = np.c_[thu_nhap, no_hien_co]


def chi_so(du_doan_vo_no, nhom, vo_no):
    kq = {}
    for g in ("A", "B"):
        m = nhom == g; chap = ~du_doan_vo_no[m].astype(bool); tra = vo_no[m] == 0
        kq[g] = {"chap_thuan": chap.mean(), "sai_am": (~chap & tra).sum() / tra.sum(), "sai_duong": (chap & ~tra).sum() / (~tra).sum()}
    return kq


def loi_nhuan(du_doan_vo_no, vo_no, lai=0.12, mat=1.0):
    chap = ~du_doan_vo_no.astype(bool); return float((chap & (vo_no == 0)).sum() * lai - (chap & (vo_no == 1)).sum() * mat)


if __name__ == "__main__":
    clf = LogisticRegression().fit(X, vo_no); p = clf.predict_proba(X)[:, 1]
    chung = (p > 0.3).astype(int); ks = chi_so(chung, nhom, vo_no); ln_chung = loi_nhuan(chung, vo_no)
    print("ngưỡng chung 0,3:", {g: {k: round(v, 3) for k, v in d.items()} for g, d in ks.items()}, f"lợi nhuận {ln_chung:.0f}")
    tot = None
    for tB in np.arange(0.3, 0.6, 0.01):
        rieng = np.where(nhom == "B", p > tB, p > 0.3).astype(int); k = chi_so(rieng, nhom, vo_no)
        if abs(k["A"]["sai_am"] - k["B"]["sai_am"]) < 0.02:
            tot = (tB, k, loi_nhuan(rieng, vo_no)); break
    assert ks["B"]["sai_am"] > ks["A"]["sai_am"] + 0.05 and tot is not None
    print(f"ngưỡng riêng nhóm B = {tot[0]:.2f}: sai âm A {tot[1]['A']['sai_am']:.3f}, B {tot[1]['B']['sai_am']:.3f}; lợi nhuận {tot[2]:.0f} (so với {ln_chung:.0f})")
    print("Kết luận: cùng mô hình, nhóm thu nhập thấp bị từ chối oan nhiều hơn; cân bằng sai âm bằng ngưỡng riêng làm đổi lợi nhuận kỳ vọng; việc có được dùng ngưỡng riêng theo nhóm hay không là câu hỏi pháp lý, không chỉ kỹ thuật; cần người xem xét và quyền khiếu nại.")
    print("OK")
