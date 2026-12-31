import warnings
import numpy as np
from sklearn.exceptions import ConvergenceWarning
from sklearn.neural_network import MLPClassifier

warnings.filterwarnings("ignore", category=ConvergenceWarning)


def sinh(rng, n):
    n_hiem = int(0.05 * n); n_pho = n - n_hiem
    Xp = np.vstack([rng.normal([2, 2], 0.6, (n_pho, 2)), rng.normal([-3, -1], 0.4, (n_hiem, 2))])   # cụm hiếm nằm sát cụm âm
    Xa = rng.normal([-1, -1], 0.9, (n, 2))
    X = np.vstack([Xp, Xa]); y = np.r_[np.ones(n), np.zeros(n)]; cum = np.r_[np.zeros(n_pho), np.ones(n_hiem), np.full(n, 2)]
    return X, y, cum


def danh_gia(m, X, y, cum):
    du = m.predict(X); return float(np.mean(du == y)), float(np.mean(du[cum == 1] == 1))


if __name__ == "__main__":
    rng = np.random.default_rng(14)
    Xtr, ytr, ctr = sinh(rng, 2000); Xte, yte, cte = sinh(rng, 2000)
    m0 = MLPClassifier((8,), max_iter=300, random_state=0).fit(Xtr, ytr); acc0, rec0 = danh_gia(m0, Xte, yte, cte)
    H, xe, ye = np.histogram2d(Xtr[:, 0], Xtr[:, 1], bins=12)
    ix = np.clip(np.digitize(Xtr[:, 0], xe) - 1, 0, 11); iy = np.clip(np.digitize(Xtr[:, 1], ye) - 1, 0, 11)
    w = 1 / (H[ix, iy] + 1); w /= w.sum()
    chon = rng.choice(len(Xtr), len(Xtr), replace=True, p=w)
    m1 = MLPClassifier((8,), max_iter=300, random_state=0).fit(Xtr[chon], ytr[chon]); acc1, rec1 = danh_gia(m1, Xte, yte, cte)
    print(f"trước: acc {acc0:.3f}, recall cụm hiếm {rec0:.2f} | sau lấy mẫu lại: acc {acc1:.3f}, recall cụm hiếm {rec1:.2f}")
    assert rec1 > rec0 and acc1 >= acc0 - 0.03
    print("OK")
