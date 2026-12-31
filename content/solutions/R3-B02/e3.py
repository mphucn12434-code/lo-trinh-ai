import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, average_precision_score, precision_recall_curve, recall_score
from sklearn.model_selection import train_test_split
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

rng = np.random.default_rng(3); n = 20_000; gian_lan = rng.random(n) < 0.005
so_tien = np.where(gian_lan, rng.lognormal(8.5, 1.0, n), rng.lognormal(6.0, 1.2, n))
gio = np.where(gian_lan, rng.choice(24, n, p=np.r_[np.full(6, 0.1), np.full(18, 0.4 / 18)]), rng.integers(0, 24, n))
khoang_cach = np.where(gian_lan, rng.exponential(300, n), rng.exponential(10, n))
so_gd_10p = np.where(gian_lan, rng.poisson(4, n), rng.poisson(0.3, n))
thiet_bi_moi = np.where(gian_lan, rng.random(n) < 0.7, rng.random(n) < 0.05).astype(int)
X = np.c_[np.log1p(so_tien), gio, np.log1p(khoang_cach), so_gd_10p, thiet_bi_moi]; y = gian_lan.astype(int)

if __name__ == "__main__":
    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.3, random_state=0, stratify=y)
    mo_hinh = {"logistic": LogisticRegression(max_iter=2000, class_weight="balanced"), "rừng": RandomForestClassifier(200, class_weight="balanced", random_state=0)}
    fig, ax = plt.subplots()
    for ten, m in mo_hinh.items():
        m.fit(Xtr, ytr); p = m.predict_proba(Xte)[:, 1]; pr, rc, th = precision_recall_curve(yte, p); ap = average_precision_score(yte, p)
        i = np.argmax(rc[:-1] >= 0.8) if False else np.where(rc[:-1] >= 0.8)[0][-1]; print(f"{ten}: accuracy {accuracy_score(yte, m.predict(Xte)):.4f}, PR-AUC {ap:.2f}, tại recall≥0,8: precision {pr[i]:.2f}, ngưỡng {th[i]:.2f}")
        ax.plot(rc, pr, label=f"{ten} (AP {ap:.2f})")
    ax.set_xlabel("Recall"); ax.set_ylabel("Precision"); ax.set_title("Đường precision-recall trên dữ liệu gian lận 0,5%"); ax.legend(); fig.savefig("pr_gian_lan.png", dpi=100)
    ngay_tho = np.zeros_like(yte); print(f"luôn đoán 'không gian lận': accuracy {accuracy_score(yte, ngay_tho):.4f}, recall {recall_score(yte, ngay_tho):.2f}")
    assert accuracy_score(yte, ngay_tho) >= 0.99 and recall_score(yte, ngay_tho) == 0
    print("OK")
