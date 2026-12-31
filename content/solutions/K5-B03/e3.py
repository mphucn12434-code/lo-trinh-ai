import numpy as np


def sinh(rng, n):
    X = rng.random((n, 2)) * 2
    y = np.where(X.sum(axis=1) > 1, 1, -1)
    lat = rng.random(n) < 0.1
    y[lat] = -y[lat]
    return X, y


def du_doan_ghi_nho(Xtr, ytr, X):
    d = ((X[:, None, :] - Xtr[None, :, :]) ** 2).sum(axis=2)
    return ytr[d.argmin(axis=1)]


if __name__ == "__main__":
    rng = np.random.default_rng(3)
    Xtr, ytr = sinh(rng, 30)
    Xte, yte = sinh(rng, 2000)
    loi_tr = np.mean(du_doan_ghi_nho(Xtr, ytr, Xtr) != ytr)
    loi_te = np.mean(du_doan_ghi_nho(Xtr, ytr, Xte) != yte)
    tuyen_tinh = np.where(Xte.sum(axis=1) > 1, 1, -1)
    loi_tt = np.mean(tuyen_tinh != yte)
    print(f"ghi nhớ: huấn luyện {loi_tr:.3f}, kiểm tra {loi_te:.3f}; tuyến tính đúng: kiểm tra {loi_tt:.3f}")
    assert loi_tr == 0 and loi_te > loi_tt and abs(loi_tt - 0.1) < 0.03
    print("OK")
