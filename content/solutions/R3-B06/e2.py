import numpy as np
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

rng = np.random.default_rng(5); n = 4000
TEN = ["thu_nhap", "tuoi", "no_hien_co", "so_the", "tham_nien", "tra_hoa_don_dung_han", "on_dinh_thu_nhap"]
X = np.c_[rng.normal(12, 4, n), rng.integers(20, 60, n), rng.exponential(4, n), rng.integers(0, 4, n), rng.exponential(3, n), rng.beta(5, 2, n), rng.beta(4, 2, n)]
logit = -1.0 - 0.12 * X[:, 0] + 0.15 * X[:, 2] - 0.1 * X[:, 4] - 2.5 * (X[:, 5] - 0.7) - 1.5 * (X[:, 6] - 0.65)
vo_no = (rng.random(n) < 1 / (1 + np.exp(-logit))).astype(int)


def the_diem(pipe, ten):
    sc, lr = pipe.named_steps["standardscaler"], pipe.named_steps["logisticregression"]
    return {t: {"he_so": float(w), "trung_binh": float(m), "do_lech": float(s)} for t, w, m, s in zip(ten, lr.coef_[0], sc.mean_, sc.scale_)}


def giai_thich(the, ho_so, ten):
    dong_gop = {t: the[t]["he_so"] * (v - the[t]["trung_binh"]) / the[t]["do_lech"] for t, v in zip(ten, ho_so)}
    top = sorted(dong_gop.items(), key=lambda kv: -abs(kv[1]))[:3]
    return [(t, "tăng rủi ro" if d > 0 else "giảm rủi ro", round(d, 2)) for t, d in top]


if __name__ == "__main__":
    Xtr, Xte, ytr, yte = train_test_split(X, vo_no, test_size=0.3, random_state=0)
    cu = make_pipeline(StandardScaler(), LogisticRegression()).fit(Xtr[:, :5], ytr); moi = make_pipeline(StandardScaler(), LogisticRegression()).fit(Xtr, ytr)
    auc_cu, auc_moi = roc_auc_score(yte, cu.predict_proba(Xte[:, :5])[:, 1]), roc_auc_score(yte, moi.predict_proba(Xte)[:, 1])
    print(f"AUC truyền thống {auc_cu:.3f}, có dữ liệu thay thế {auc_moi:.3f}")
    the = the_diem(moi, TEN); ho_so = [8, 24, 12, 1, 0.5, 0.2, 0.3]; gt = giai_thich(the, ho_so, TEN); print("từ chối vì:", gt)
    assert auc_moi > auc_cu + 0.02 and {t for t, _, _ in gt} >= {"tra_hoa_don_dung_han"} and all(c == "tăng rủi ro" for _, c, _ in gt)
    print("OK")
